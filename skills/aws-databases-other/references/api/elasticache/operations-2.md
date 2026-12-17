---
source: https://github.com/aws/api-models-aws/blob/5f67801665323ce243c208079783ed895324e99a/models/elasticache/service/2015-02-02/elasticache-2015-02-02.json
---

# Amazon ElastiCache operations (elasticache) (part 2/4)

## Signature / Usage

Operations of `elasticache` (sdkId `ElastiCache`, protocol `awsQuery`), from the Smithy model. Nested types link to `shapes-N.md`.

## Options / Props

### `DeleteUserGroup`

- For Valkey engine version 7.2 onwards and Redis OSS 6.0 onwards: Deletes a user group. The user group must first be disassociated from the replication group before it can be deleted. For more information, see [Using Role Based Access Control (RBAC)](http://docs.aws.amazon.com/AmazonElastiCache/latest/dg/Clusters.RBAC.html).
- HTTP: `POST /` with `Action=DeleteUserGroup`
- CLI: `aws elasticache delete-user-group`
- boto3: `delete_user_group` (client `elasticache`)
- IAM actions: `elasticache:DeleteUserGroup`

Request (`DeleteUserGroupMessage`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `UserGroupId` | string | yes |  | The ID of the user group. |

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

Errors: [`InvalidParameterValueException`](shapes-1.md#invalidparametervalueexception), [`InvalidUserGroupStateFault`](shapes-1.md#invalidusergroupstatefault), [`ServiceLinkedRoleNotFoundFault`](shapes-2.md#servicelinkedrolenotfoundfault), [`UserGroupNotFoundFault`](shapes-2.md#usergroupnotfoundfault)

### `DescribeCacheClusters`

- Returns information about all provisioned clusters if no cluster identifier is specified, or about a specific cache cluster if a cluster identifier is supplied.<br>By default, abbreviated information about the clusters is returned. You can use the optional ShowCacheNodeInfo flag to retrieve detailed information about the cache nodes associated with the clusters. These details include the DNS address and port for the cache node endpoint.<br>If the cluster is in the creating state, only cluster-level information is displayed until all of the nodes are successfully provisioned.<br>If the cluster is in the deleting state, only cluster-level information is displayed.<br>If cache nodes are currently being added to the cluster, node endpoint information and creation time for the additional nodes are not displayed until they are completely provisioned. When the cluster state is available, the cluster is ready for use.<br>If cache nodes are currently being removed from the cluster, no endpoint information for the removed nodes is displayed.
- HTTP: `POST /` with `Action=DescribeCacheClusters`
- CLI: `aws elasticache describe-cache-clusters`
- boto3: `describe_cache_clusters` (client `elasticache`)
- IAM actions: `elasticache:DescribeCacheClusters`
- Paginated: inputToken `Marker`, outputToken `Marker`, items `CacheClusters`, pageSize `MaxRecords`

Request (`DescribeCacheClustersMessage`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `CacheClusterId` | string | no |  | The user-supplied cluster identifier. If this parameter is specified, only information about that specific cluster is returned. This parameter isn't case sensitive. |
| `MaxRecords` | integer | no |  | The maximum number of records to include in the response. If more records exist than the specified `MaxRecords` value, a marker is included in the response so that the remaining results can be retrieved.<br>Default: 100<br>Constraints: minimum 20; maximum 100. |
| `Marker` | string | no |  | An optional marker returned from a prior request. Use this marker for pagination of results from this operation. If this parameter is specified, the response includes only records beyond the marker, up to the value specified by `MaxRecords`. |
| `ShowCacheNodeInfo` | boolean | no |  | An optional flag that can be included in the `DescribeCacheCluster` request to retrieve information about the individual cache nodes. |
| `ShowCacheClustersNotInReplicationGroups` | boolean | no |  | An optional flag that can be included in the `DescribeCacheCluster` request to show only nodes (API/CLI: clusters) that are not members of a replication group. In practice, this means Memcached and single node Valkey or Redis OSS clusters. |

Response (`CacheClusterMessage`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `Marker` | string |  | Provides an identifier to allow retrieval of paginated results. |
| `CacheClusters` | list<[CacheCluster](shapes-2.md#cachecluster)> |  | A list of clusters. Each item in the list contains detailed information about one cluster. |

Errors: [`CacheClusterNotFoundFault`](shapes-1.md#cacheclusternotfoundfault), [`InvalidParameterCombinationException`](shapes-1.md#invalidparametercombinationexception), [`InvalidParameterValueException`](shapes-1.md#invalidparametervalueexception)

Example from the model (`smithy.api#examples` of `DescribeCacheClusters`, lines 6403-6463 of the model file, verbatim): DescribeCacheClusters

```json
          {
            "title": "DescribeCacheClusters",
            "documentation": "Lists the details for the cache cluster my-mem-cluster.",
            "input": {
              "CacheClusterId": "my-mem-cluster",
              "ShowCacheNodeInfo": true
            },
            "output": {
              "CacheClusters": [
                {
                  "Engine": "memcached",
                  "CacheNodes": [
                    {
                      "CacheNodeId": "0001",
                      "Endpoint": {
                        "Port": 11211,
                        "Address": "my-mem-cluster.ameaqx.0001.use1.cache.amazonaws.com"
                      },
                      "CacheNodeStatus": "available",
                      "ParameterGroupStatus": "in-sync",
                      "CacheNodeCreateTime": "2016-12-21T21:59:43.794Z",
                      "CustomerAvailabilityZone": "us-east-1b"
                    },
                    {
                      "CacheNodeId": "0002",
                      "Endpoint": {
                        "Port": 11211,
                        "Address": "my-mem-cluster.ameaqx.0002.use1.cache.amazonaws.com"
                      },
                      "CacheNodeStatus": "available",
                      "ParameterGroupStatus": "in-sync",
                      "CacheNodeCreateTime": "2016-12-21T21:59:43.794Z",
                      "CustomerAvailabilityZone": "us-east-1a"
                    }
                  ],
                  "CacheParameterGroup": {
                    "CacheNodeIdsToReboot": [],
                    "CacheParameterGroupName": "default.memcached1.4",
                    "ParameterApplyStatus": "in-sync"
                  },
                  "CacheClusterId": "my-mem-cluster",
                  "PreferredAvailabilityZone": "Multiple",
                  "ConfigurationEndpoint": {
                    "Port": 11211,
                    "Address": "my-mem-cluster.ameaqx.cfg.use1.cache.amazonaws.com"
                  },
                  "CacheSecurityGroups": [],
                  "CacheClusterCreateTime": "2016-12-21T21:59:43.794Z",
                  "AutoMinorVersionUpgrade": true,
                  "CacheClusterStatus": "available",
                  "NumCacheNodes": 2,
                  "ClientDownloadLandingPage": "https://console.aws.amazon.com/elasticache/home#client-download:",
                  "CacheSubnetGroupName": "default",
                  "EngineVersion": "1.4.24",
                  "PendingModifiedValues": {},
                  "PreferredMaintenanceWindow": "wed:06:00-wed:07:00",
                  "CacheNodeType": "cache.t2.medium"
                }
              ]
            }
          },
```

Example from the model (`smithy.api#examples` of `DescribeCacheClusters`, lines 6464-6499 of the model file, verbatim): DescribeCacheClusters

```json
          {
            "title": "DescribeCacheClusters",
            "documentation": "Lists the details for up to 50 cache clusters.",
            "input": {
              "CacheClusterId": "my-mem-cluster"
            },
            "output": {
              "CacheClusters": [
                {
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
                  "CacheClusterStatus": "available",
                  "NumCacheNodes": 2,
                  "ClientDownloadLandingPage": "https://console.aws.amazon.com/elasticache/home#client-download:",
                  "CacheSubnetGroupName": "default",
                  "EngineVersion": "1.4.24",
                  "PendingModifiedValues": {},
                  "PreferredMaintenanceWindow": "wed:06:00-wed:07:00",
                  "CacheNodeType": "cache.t2.medium"
                }
              ]
            }
          }
```

### `DescribeCacheEngineVersions`

- Returns a list of the available cache engines and their versions.
- HTTP: `POST /` with `Action=DescribeCacheEngineVersions`
- CLI: `aws elasticache describe-cache-engine-versions`
- boto3: `describe_cache_engine_versions` (client `elasticache`)
- IAM actions: `elasticache:DescribeCacheEngineVersions`
- Paginated: inputToken `Marker`, outputToken `Marker`, items `CacheEngineVersions`, pageSize `MaxRecords`

Request (`DescribeCacheEngineVersionsMessage`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Engine` | string | no |  | The cache engine to return. Valid values: `memcached` \| `redis` |
| `EngineVersion` | string | no |  | The cache engine version to return.<br>Example: `1.4.14` |
| `CacheParameterGroupFamily` | string | no |  | The name of a specific cache parameter group family to return details for.<br>Valid values are: `memcached1.4` \| `memcached1.5` \| `memcached1.6` \| `redis2.6` \| `redis2.8` \| `redis3.2` \| `redis4.0` \| `redis5.0` \| `redis6.x` \| `redis6.2` \| `redis7` \| `valkey7`<br>Constraints:<br>- Must be 1 to 255 alphanumeric characters<br>- First character must be a letter<br>- Cannot end with a hyphen or contain two consecutive hyphens |
| `MaxRecords` | integer | no |  | The maximum number of records to include in the response. If more records exist than the specified `MaxRecords` value, a marker is included in the response so that the remaining results can be retrieved.<br>Default: 100<br>Constraints: minimum 20; maximum 100. |
| `Marker` | string | no |  | An optional marker returned from a prior request. Use this marker for pagination of results from this operation. If this parameter is specified, the response includes only records beyond the marker, up to the value specified by `MaxRecords`. |
| `DefaultOnly` | boolean | no |  | If `true`, specifies that only the default version of the specified engine or engine and major version combination is to be returned. |

Response (`CacheEngineVersionMessage`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `Marker` | string |  | Provides an identifier to allow retrieval of paginated results. |
| `CacheEngineVersions` | list<[CacheEngineVersion](shapes-1.md#cacheengineversion)> |  | A list of cache engine version details. Each element in the list contains detailed information about one cache engine version. |

Example from the model (`smithy.api#examples` of `DescribeCacheEngineVersions`, lines 6702-6793 of the model file, verbatim): DescribeCacheEngineVersions

```json
          {
            "title": "DescribeCacheEngineVersions",
            "documentation": "Lists the details for up to 25 Memcached and Redis cache engine versions.",
            "output": {
              "CacheEngineVersions": [
                {
                  "Engine": "memcached",
                  "CacheEngineDescription": "memcached",
                  "CacheEngineVersionDescription": "memcached version 1.4.14",
                  "CacheParameterGroupFamily": "memcached1.4",
                  "EngineVersion": "1.4.14"
                },
                {
                  "Engine": "memcached",
                  "CacheEngineDescription": "memcached",
                  "CacheEngineVersionDescription": "memcached version 1.4.24",
                  "CacheParameterGroupFamily": "memcached1.4",
                  "EngineVersion": "1.4.24"
                },
                {
                  "Engine": "memcached",
                  "CacheEngineDescription": "memcached",
                  "CacheEngineVersionDescription": "memcached version 1.4.33",
                  "CacheParameterGroupFamily": "memcached1.4",
                  "EngineVersion": "1.4.33"
                },
                {
                  "Engine": "memcached",
                  "CacheEngineDescription": "memcached",
                  "CacheEngineVersionDescription": "memcached version 1.4.5",
                  "CacheParameterGroupFamily": "memcached1.4",
                  "EngineVersion": "1.4.5"
                },
                {
                  "Engine": "redis",
                  "CacheEngineDescription": "Redis",
                  "CacheEngineVersionDescription": "redis version 2.6.13",
                  "CacheParameterGroupFamily": "redis2.6",
                  "EngineVersion": "2.6.13"
                },
                {
                  "Engine": "redis",
                  "CacheEngineDescription": "Redis",
                  "CacheEngineVersionDescription": "redis version 2.8.19",
                  "CacheParameterGroupFamily": "redis2.8",
                  "EngineVersion": "2.8.19"
                },
                {
                  "Engine": "redis",
                  "CacheEngineDescription": "Redis",
                  "CacheEngineVersionDescription": "redis version 2.8.21",
                  "CacheParameterGroupFamily": "redis2.8",
                  "EngineVersion": "2.8.21"
                },
                {
                  "Engine": "redis",
                  "CacheEngineDescription": "Redis",
                  "CacheEngineVersionDescription": "redis version 2.8.22 R5",
                  "CacheParameterGroupFamily": "redis2.8",
                  "EngineVersion": "2.8.22"
                },
                {
                  "Engine": "redis",
                  "CacheEngineDescription": "Redis",
                  "CacheEngineVersionDescription": "redis version 2.8.23 R4",
                  "CacheParameterGroupFamily": "redis2.8",
                  "EngineVersion": "2.8.23"
                },
                {
                  "Engine": "redis",
                  "CacheEngineDescription": "Redis",
                  "CacheEngineVersionDescription": "redis version 2.8.24 R3",
                  "CacheParameterGroupFamily": "redis2.8",
                  "EngineVersion": "2.8.24"
                },
                {
                  "Engine": "redis",
                  "CacheEngineDescription": "Redis",
                  "CacheEngineVersionDescription": "redis version 2.8.6",
                  "CacheParameterGroupFamily": "redis2.8",
                  "EngineVersion": "2.8.6"
                },
                {
                  "Engine": "redis",
                  "CacheEngineDescription": "Redis",
                  "CacheEngineVersionDescription": "redis version 3.2.4",
                  "CacheParameterGroupFamily": "redis3.2",
                  "EngineVersion": "3.2.4"
                }
              ]
            }
          },
```

Example from the model (`smithy.api#examples` of `DescribeCacheEngineVersions`, lines 6794-6863 of the model file, verbatim): DescribeCacheEngineVersions

```json
          {
            "title": "DescribeCacheEngineVersions",
            "documentation": "Lists the details for up to 50 Redis cache engine versions.",
            "input": {
              "Engine": "redis",
              "MaxRecords": 50,
              "DefaultOnly": false
            },
            "output": {
              "Marker": "",
              "CacheEngineVersions": [
                {
                  "Engine": "redis",
                  "CacheEngineDescription": "Redis",
                  "CacheEngineVersionDescription": "redis version 2.6.13",
                  "CacheParameterGroupFamily": "redis2.6",
                  "EngineVersion": "2.6.13"
                },
                {
                  "Engine": "redis",
                  "CacheEngineDescription": "Redis",
                  "CacheEngineVersionDescription": "redis version 2.8.19",
                  "CacheParameterGroupFamily": "redis2.8",
                  "EngineVersion": "2.8.19"
                },
                {
                  "Engine": "redis",
                  "CacheEngineDescription": "Redis",
                  "CacheEngineVersionDescription": "redis version 2.8.21",
                  "CacheParameterGroupFamily": "redis2.8",
                  "EngineVersion": "2.8.21"
                },
                {
                  "Engine": "redis",
                  "CacheEngineDescription": "Redis",
                  "CacheEngineVersionDescription": "redis version 2.8.22 R5",
                  "CacheParameterGroupFamily": "redis2.8",
                  "EngineVersion": "2.8.22"
                },
                {
                  "Engine": "redis",
                  "CacheEngineDescription": "Redis",
                  "CacheEngineVersionDescription": "redis version 2.8.23 R4",
                  "CacheParameterGroupFamily": "redis2.8",
                  "EngineVersion": "2.8.23"
                },
                {
                  "Engine": "redis",
                  "CacheEngineDescription": "Redis",
                  "CacheEngineVersionDescription": "redis version 2.8.24 R3",
                  "CacheParameterGroupFamily": "redis2.8",
                  "EngineVersion": "2.8.24"
                },
                {
                  "Engine": "redis",
                  "CacheEngineDescription": "Redis",
                  "CacheEngineVersionDescription": "redis version 2.8.6",
                  "CacheParameterGroupFamily": "redis2.8",
                  "EngineVersion": "2.8.6"
                },
                {
                  "Engine": "redis",
                  "CacheEngineDescription": "Redis",
                  "CacheEngineVersionDescription": "redis version 3.2.4",
                  "CacheParameterGroupFamily": "redis3.2",
                  "EngineVersion": "3.2.4"
                }
              ]
            }
          }
```

### `DescribeCacheParameterGroups`

- Returns a list of cache parameter group descriptions. If a cache parameter group name is specified, the list contains only the descriptions for that group.
- HTTP: `POST /` with `Action=DescribeCacheParameterGroups`
- CLI: `aws elasticache describe-cache-parameter-groups`
- boto3: `describe_cache_parameter_groups` (client `elasticache`)
- IAM actions: `elasticache:DescribeCacheParameterGroups`
- Paginated: inputToken `Marker`, outputToken `Marker`, items `CacheParameterGroups`, pageSize `MaxRecords`

Request (`DescribeCacheParameterGroupsMessage`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `CacheParameterGroupName` | string | no |  | The name of a specific cache parameter group to return details for. |
| `MaxRecords` | integer | no |  | The maximum number of records to include in the response. If more records exist than the specified `MaxRecords` value, a marker is included in the response so that the remaining results can be retrieved.<br>Default: 100<br>Constraints: minimum 20; maximum 100. |
| `Marker` | string | no |  | An optional marker returned from a prior request. Use this marker for pagination of results from this operation. If this parameter is specified, the response includes only records beyond the marker, up to the value specified by `MaxRecords`. |

Response (`CacheParameterGroupsMessage`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `Marker` | string |  | Provides an identifier to allow retrieval of paginated results. |
| `CacheParameterGroups` | list<[CacheParameterGroup](shapes-1.md#cacheparametergroup)> |  | A list of cache parameter groups. Each element in the list contains detailed information about one cache parameter group. |

Errors: [`CacheParameterGroupNotFoundFault`](shapes-1.md#cacheparametergroupnotfoundfault), [`InvalidParameterCombinationException`](shapes-1.md#invalidparametercombinationexception), [`InvalidParameterValueException`](shapes-1.md#invalidparametervalueexception)

Example from the model (`smithy.api#examples` of `DescribeCacheParameterGroups`, lines 6940-6955 of the model file, verbatim): DescribeCacheParameterGroups

```json
          {
            "title": "DescribeCacheParameterGroups",
            "documentation": "Returns a list of cache parameter group descriptions. If a cache parameter group name is specified, the list contains only the descriptions for that group.",
            "input": {
              "CacheParameterGroupName": "custom-mem1-4"
            },
            "output": {
              "CacheParameterGroups": [
                {
                  "CacheParameterGroupName": "custom-mem1-4",
                  "CacheParameterGroupFamily": "memcached1.4",
                  "Description": "Custom memcache param group"
                }
              ]
            }
          }
```

### `DescribeCacheParameters`

- Returns the detailed parameter list for a particular cache parameter group.
- HTTP: `POST /` with `Action=DescribeCacheParameters`
- CLI: `aws elasticache describe-cache-parameters`
- boto3: `describe_cache_parameters` (client `elasticache`)
- IAM actions: `elasticache:DescribeCacheParameters`
- Paginated: inputToken `Marker`, outputToken `Marker`, items `Parameters`, pageSize `MaxRecords`

Request (`DescribeCacheParametersMessage`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `CacheParameterGroupName` | string | yes |  | The name of a specific cache parameter group to return details for. |
| `Source` | string | no |  | The parameter types to return.<br>Valid values: `user` \| `system` \| `engine-default` |
| `MaxRecords` | integer | no |  | The maximum number of records to include in the response. If more records exist than the specified `MaxRecords` value, a marker is included in the response so that the remaining results can be retrieved.<br>Default: 100<br>Constraints: minimum 20; maximum 100. |
| `Marker` | string | no |  | An optional marker returned from a prior request. Use this marker for pagination of results from this operation. If this parameter is specified, the response includes only records beyond the marker, up to the value specified by `MaxRecords`. |

Response (`CacheParameterGroupDetails`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `Marker` | string |  | Provides an identifier to allow retrieval of paginated results. |
| `Parameters` | list<[Parameter](shapes-1.md#parameter)> |  | A list of Parameter instances. |
| `CacheNodeTypeSpecificParameters` | list<[CacheNodeTypeSpecificParameter](shapes-1.md#cachenodetypespecificparameter)> |  | A list of parameters specific to a particular cache node type. Each element in the list contains detailed information about one parameter. |

Errors: [`CacheParameterGroupNotFoundFault`](shapes-1.md#cacheparametergroupnotfoundfault), [`InvalidParameterCombinationException`](shapes-1.md#invalidparametercombinationexception), [`InvalidParameterValueException`](shapes-1.md#invalidparametervalueexception)

Example from the model (`smithy.api#examples` of `DescribeCacheParameters`, lines 7014-7410 of the model file, verbatim): DescribeCacheParameters

```json
          {
            "title": "DescribeCacheParameters",
            "documentation": "Lists up to 100 user parameter values for the parameter group custom.redis2.8.",
            "input": {
              "CacheParameterGroupName": "custom-redis2-8",
              "Source": "user",
              "MaxRecords": 100
            },
            "output": {
              "Marker": "",
              "Parameters": [
                {
                  "Description": "Apply rehashing or not.",
                  "DataType": "string",
                  "ChangeType": "requires-reboot",
                  "IsModifiable": true,
                  "AllowedValues": "yes,no",
                  "Source": "system",
                  "ParameterValue": "yes",
                  "ParameterName": "activerehashing",
                  "MinimumEngineVersion": "2.8.6"
                },
                {
                  "Description": "fsync policy for AOF persistence",
                  "DataType": "string",
                  "ChangeType": "immediate",
                  "IsModifiable": true,
                  "AllowedValues": "always,everysec,no",
                  "Source": "system",
                  "ParameterValue": "everysec",
                  "ParameterName": "appendfsync",
                  "MinimumEngineVersion": "2.8.6"
                },
                {
                  "Description": "Enable Redis persistence.",
                  "DataType": "string",
                  "ChangeType": "immediate",
                  "IsModifiable": true,
                  "AllowedValues": "yes,no",
                  "Source": "system",
                  "ParameterValue": "no",
                  "ParameterName": "appendonly",
                  "MinimumEngineVersion": "2.8.6"
                },
                {
                  "Description": "Normal client output buffer hard limit in bytes.",
                  "DataType": "integer",
                  "ChangeType": "immediate",
                  "IsModifiable": true,
                  "AllowedValues": "0-",
                  "Source": "system",
                  "ParameterValue": "0",
                  "ParameterName": "client-output-buffer-limit-normal-hard-limit",
                  "MinimumEngineVersion": "2.8.6"
                },
                {
                  "Description": "Normal client output buffer soft limit in bytes.",
                  "DataType": "integer",
                  "ChangeType": "immediate",
                  "IsModifiable": true,
                  "AllowedValues": "0-",
                  "Source": "system",
                  "ParameterValue": "0",
                  "ParameterName": "client-output-buffer-limit-normal-soft-limit",
                  "MinimumEngineVersion": "2.8.6"
                },
                {
                  "Description": "Normal client output buffer soft limit in seconds.",
                  "DataType": "integer",
                  "ChangeType": "immediate",
                  "IsModifiable": true,
                  "AllowedValues": "0-",
                  "Source": "system",
                  "ParameterValue": "0",
                  "ParameterName": "client-output-buffer-limit-normal-soft-seconds",
                  "MinimumEngineVersion": "2.8.6"
                },
                {
                  "Description": "Pubsub client output buffer hard limit in bytes.",
                  "DataType": "integer",
                  "ChangeType": "immediate",
                  "IsModifiable": true,
                  "AllowedValues": "0-",
                  "Source": "system",
                  "ParameterValue": "33554432",
                  "ParameterName": "client-output-buffer-limit-pubsub-hard-limit",
                  "MinimumEngineVersion": "2.8.6"
                },
                {
                  "Description": "Pubsub client output buffer soft limit in bytes.",
                  "DataType": "integer",
                  "ChangeType": "immediate",
                  "IsModifiable": true,
                  "AllowedValues": "0-",
                  "Source": "system",
                  "ParameterValue": "8388608",
                  "ParameterName": "client-output-buffer-limit-pubsub-soft-limit",
                  "MinimumEngineVersion": "2.8.6"
                },
                {
                  "Description": "Pubsub client output buffer soft limit in seconds.",
                  "DataType": "integer",
                  "ChangeType": "immediate",
                  "IsModifiable": true,
                  "AllowedValues": "0-",
                  "Source": "system",
                  "ParameterValue": "60",
                  "ParameterName": "client-output-buffer-limit-pubsub-soft-seconds",
                  "MinimumEngineVersion": "2.8.6"
                },
                {
                  "Description": "Slave client output buffer soft limit in seconds.",
                  "DataType": "integer",
                  "ChangeType": "immediate",
                  "IsModifiable": false,
                  "AllowedValues": "0-",
                  "Source": "system",
                  "ParameterValue": "60",
                  "ParameterName": "client-output-buffer-limit-slave-soft-seconds",
                  "MinimumEngineVersion": "2.8.6"
                },
                {
                  "Description": "If enabled, clients who attempt to write to a read-only slave will be disconnected. Applicable to 2.8.23 and higher.",
                  "DataType": "string",
                  "ChangeType": "immediate",
                  "IsModifiable": true,
                  "AllowedValues": "yes,no",
                  "Source": "system",
                  "ParameterValue": "yes",
                  "ParameterName": "close-on-slave-write",
                  "MinimumEngineVersion": "2.8.23"
                },
                {
                  "Description": "Set the number of databases.",
                  "DataType": "integer",
                  "ChangeType": "requires-reboot",
                  "IsModifiable": true,
                  "AllowedValues": "1-1200000",
                  "Source": "system",
                  "ParameterValue": "16",
                  "ParameterName": "databases",
                  "MinimumEngineVersion": "2.8.6"
                },
                {
                  "Description": "The maximum number of hash entries in order for the dataset to be compressed.",
                  "DataType": "integer",
                  "ChangeType": "immediate",
                  "IsModifiable": true,
                  "AllowedValues": "0-",
                  "Source": "system",
                  "ParameterValue": "512",
                  "ParameterName": "hash-max-ziplist-entries",
                  "MinimumEngineVersion": "2.8.6"
                },
                {
                  "Description": "The threshold of biggest hash entries in order for the dataset to be compressed.",
                  "DataType": "integer",
                  "ChangeType": "immediate",
                  "IsModifiable": true,
                  "AllowedValues": "0-",
                  "Source": "system",
                  "ParameterValue": "64",
                  "ParameterName": "hash-max-ziplist-value",
                  "MinimumEngineVersion": "2.8.6"
                },
                {
                  "Description": "The maximum number of list entries in order for the dataset to be compressed.",
                  "DataType": "integer",
                  "ChangeType": "immediate",
                  "IsModifiable": true,
                  "AllowedValues": "0-",
                  "Source": "system",
                  "ParameterValue": "512",
                  "ParameterName": "list-max-ziplist-entries",
                  "MinimumEngineVersion": "2.8.6"
                },
                {
                  "Description": "The threshold of biggest list entries in order for the dataset to be compressed.",
                  "DataType": "integer",
                  "ChangeType": "immediate",
                  "IsModifiable": true,
                  "AllowedValues": "0-",
                  "Source": "system",
                  "ParameterValue": "64",
                  "ParameterName": "list-max-ziplist-value",
                  "MinimumEngineVersion": "2.8.6"
                },
                {
                  "Description": "Max execution time of a Lua script in milliseconds. 0 for unlimited execution without warnings.",
                  "DataType": "integer",
                  "ChangeType": "immediate",
                  "IsModifiable": false,
                  "AllowedValues": "5000",
                  "Source": "system",
                  "ParameterValue": "5000",
                  "ParameterName": "lua-time-limit",
                  "MinimumEngineVersion": "2.8.6"
                },
                {
                  "Description": "The maximum number of Redis clients.",
                  "DataType": "integer",
                  "ChangeType": "requires-reboot",
                  "IsModifiable": false,
                  "AllowedValues": "1-65000",
                  "Source": "system",
                  "ParameterValue": "65000",
                  "ParameterName": "maxclients",
                  "MinimumEngineVersion": "2.8.6"
                },
                {
                  "Description": "Max memory policy.",
                  "DataType": "string",
                  "ChangeType": "immediate",
                  "IsModifiable": true,
                  "AllowedValues": "volatile-lru,allkeys-lru,volatile-random,allkeys-random,volatile-ttl,noeviction",
                  "Source": "system",
                  "ParameterValue": "volatile-lru",
                  "ParameterName": "maxmemory-policy",
                  "MinimumEngineVersion": "2.8.6"
                },
                {
                  "Description": "Max memory samples.",
                  "DataType": "integer",
                  "ChangeType": "immediate",
                  "IsModifiable": true,
                  "AllowedValues": "1-",
                  "Source": "system",
                  "ParameterValue": "3",
                  "ParameterName": "maxmemory-samples",
                  "MinimumEngineVersion": "2.8.6"
                },
                {
                  "Description": "Maximum number of seconds within which the master must receive a ping from a slave to take writes. Use this parameter together with min-slaves-to-write to regulate when the master stops accepting writes. Setting this value to 0 means the master always takes writes.",
                  "DataType": "integer",
                  "ChangeType": "immediate",
                  "IsModifiable": true,
                  "AllowedValues": "0-",
                  "Source": "system",
                  "ParameterValue": "10",
                  "ParameterName": "min-slaves-max-lag",
                  "MinimumEngineVersion": "2.8.6"
                },
                {
                  "Description": "Number of slaves that must be connected in order for master to take writes. Use this parameter together with min-slaves-max-lag to regulate when the master stops accepting writes. Setting this to 0 means the master always takes writes.",
                  "DataType": "integer",
                  "ChangeType": "immediate",
                  "IsModifiable": true,
                  "AllowedValues": "0-",
                  "Source": "system",
                  "ParameterValue": "0",
                  "ParameterName": "min-slaves-to-write",
                  "MinimumEngineVersion": "2.8.6"
                },
                {
                  "Description": "The keyspace events for Redis to notify Pub/Sub clients about. By default all notifications are disabled",
                  "DataType": "string",
                  "ChangeType": "immediate",
                  "Source": "system",
                  "IsModifiable": true,
                  "ParameterName": "notify-keyspace-events",
                  "MinimumEngineVersion": "2.8.6"
                },
                {
                  "Description": "The replication backlog size in bytes for PSYNC. This is the size of the buffer which accumulates slave data when slave is disconnected for some time, so that when slave reconnects again, only transfer the portion of data which the slave missed. Minimum value is 16K.",
                  "DataType": "integer",
                  "ChangeType": "immediate",
                  "IsModifiable": true,
                  "AllowedValues": "16384-",
                  "Source": "system",
                  "ParameterValue": "1048576",
                  "ParameterName": "repl-backlog-size",
                  "MinimumEngineVersion": "2.8.6"
                },
                {
                  "Description": "The amount of time in seconds after the master no longer have any slaves connected for the master to free the replication backlog. A value of 0 means to never release the backlog.",
                  "DataType": "integer",
                  "ChangeType": "immediate",
                  "IsModifiable": true,
                  "AllowedValues": "0-",
                  "Source": "system",
                  "ParameterValue": "3600",
                  "ParameterName": "repl-backlog-ttl",
                  "MinimumEngineVersion": "2.8.6"
                },
                {
                  "Description": "The timeout in seconds for bulk transfer I/O during sync and master timeout from the perspective of the slave, and slave timeout from the perspective of the master.",
                  "DataType": "integer",
                  "ChangeType": "immediate",
                  "IsModifiable": true,
                  "AllowedValues": "11-",
                  "Source": "system",
                  "ParameterValue": "60",
                  "ParameterName": "repl-timeout",
                  "MinimumEngineVersion": "2.8.6"
                },
                {
                  "Description": "The amount of memory reserved for non-cache memory usage, in bytes. You may want to increase this parameter for nodes with read replicas, AOF enabled, etc, to reduce swap usage.",
                  "DataType": "integer",
                  "ChangeType": "immediate",
                  "IsModifiable": true,
                  "AllowedValues": "0-",
                  "Source": "system",
                  "ParameterValue": "0",
                  "ParameterName": "reserved-memory",
                  "MinimumEngineVersion": "2.8.6"
                },
                {
                  "Description": "The limit in the size of the set in order for the dataset to be compressed.",
                  "DataType": "integer",
                  "ChangeType": "immediate",
                  "IsModifiable": true,
                  "AllowedValues": "0-",
                  "Source": "system",
                  "ParameterValue": "512",
                  "ParameterName": "set-max-intset-entries",
                  "MinimumEngineVersion": "2.8.6"
                },
                {
                  "Description": "Configures if chaining of slaves is allowed",
                  "DataType": "string",
                  "ChangeType": "immediate",
                  "IsModifiable": false,
                  "AllowedValues": "yes,no",
                  "Source": "system",
                  "ParameterValue": "no",
                  "ParameterName": "slave-allow-chaining",
                  "MinimumEngineVersion": "2.8.6"
                },
                {
                  "Description": "The execution time, in microseconds, to exceed in order for the command to get logged. Note that a negative number disables the slow log, while a value of zero forces the logging of every command.",
                  "DataType": "integer",
                  "ChangeType": "immediate",
                  "IsModifiable": true,
                  "AllowedValues": "-",
                  "Source": "system",
                  "ParameterValue": "10000",
                  "ParameterName": "slowlog-log-slower-than",
                  "MinimumEngineVersion": "2.8.6"
                },
                {
                  "Description": "The length of the slow log. There is no limit to this length. Just be aware that it will consume memory. You can reclaim memory used by the slow log with SLOWLOG RESET.",
                  "DataType": "integer",
                  "ChangeType": "immediate",
                  "IsModifiable": true,
                  "AllowedValues": "0-",
                  "Source": "system",
                  "ParameterValue": "128",
                  "ParameterName": "slowlog-max-len",
                  "MinimumEngineVersion": "2.8.6"
                },
                {
                  "Description": "If non-zero, send ACKs every given number of seconds.",
                  "DataType": "integer",
                  "ChangeType": "immediate",
                  "IsModifiable": true,
                  "AllowedValues": "0-",
                  "Source": "system",
                  "ParameterValue": "0",
                  "ParameterName": "tcp-keepalive",
                  "MinimumEngineVersion": "2.8.6"
                },
                {
                  "Description": "Close connection if client is idle for a given number of seconds, or never if 0.",
                  "DataType": "integer",
                  "ChangeType": "immediate",
                  "IsModifiable": true,
                  "AllowedValues": "0,20-",
                  "Source": "system",
                  "ParameterValue": "0",
                  "ParameterName": "timeout",
                  "MinimumEngineVersion": "2.8.6"
                },
                {
                  "Description": "The maximum number of sorted set entries in order for the dataset to be compressed.",
                  "DataType": "integer",
                  "ChangeType": "immediate",
                  "IsModifiable": true,
                  "AllowedValues": "0-",
                  "Source": "system",
                  "ParameterValue": "128",
                  "ParameterName": "zset-max-ziplist-entries",
                  "MinimumEngineVersion": "2.8.6"
                },
                {
                  "Description": "The threshold of biggest sorted set entries in order for the dataset to be compressed.",
                  "DataType": "integer",
                  "ChangeType": "immediate",
                  "IsModifiable": true,
                  "AllowedValues": "0-",
                  "Source": "system",
                  "ParameterValue": "64",
                  "ParameterName": "zset-max-ziplist-value",
                  "MinimumEngineVersion": "2.8.6"
                }
              ]
            }
          }
```

### `DescribeCacheSecurityGroups`

- Returns a list of cache security group descriptions. If a cache security group name is specified, the list contains only the description of that group. This applicable only when you have ElastiCache in Classic setup
- HTTP: `POST /` with `Action=DescribeCacheSecurityGroups`
- CLI: `aws elasticache describe-cache-security-groups`
- boto3: `describe_cache_security_groups` (client `elasticache`)
- IAM actions: `elasticache:DescribeCacheSecurityGroups`
- Paginated: inputToken `Marker`, outputToken `Marker`, items `CacheSecurityGroups`, pageSize `MaxRecords`

Request (`DescribeCacheSecurityGroupsMessage`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `CacheSecurityGroupName` | string | no |  | The name of the cache security group to return details for. |
| `MaxRecords` | integer | no |  | The maximum number of records to include in the response. If more records exist than the specified `MaxRecords` value, a marker is included in the response so that the remaining results can be retrieved.<br>Default: 100<br>Constraints: minimum 20; maximum 100. |
| `Marker` | string | no |  | An optional marker returned from a prior request. Use this marker for pagination of results from this operation. If this parameter is specified, the response includes only records beyond the marker, up to the value specified by `MaxRecords`. |

Response (`CacheSecurityGroupMessage`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `Marker` | string |  | Provides an identifier to allow retrieval of paginated results. |
| `CacheSecurityGroups` | list<[CacheSecurityGroup](shapes-1.md#cachesecuritygroup)> |  | A list of cache security groups. Each element in the list contains detailed information about one group. |

Errors: [`CacheSecurityGroupNotFoundFault`](shapes-1.md#cachesecuritygroupnotfoundfault), [`InvalidParameterCombinationException`](shapes-1.md#invalidparametercombinationexception), [`InvalidParameterValueException`](shapes-1.md#invalidparametervalueexception)

Example from the model (`smithy.api#examples` of `DescribeCacheSecurityGroups`, lines 7477-7483 of the model file, verbatim): DescribeCacheSecurityGroups

```json
          {
            "title": "DescribeCacheSecurityGroups",
            "documentation": "Returns a list of cache security group descriptions. If a cache security group name is specified, the list contains only the description of that group.",
            "input": {
              "CacheSecurityGroupName": "my-sec-group"
            }
          }
```

### `DescribeCacheSubnetGroups`

- Returns a list of cache subnet group descriptions. If a subnet group name is specified, the list contains only the description of that group. This is applicable only when you have ElastiCache in VPC setup. All ElastiCache clusters now launch in VPC by default.
- HTTP: `POST /` with `Action=DescribeCacheSubnetGroups`
- CLI: `aws elasticache describe-cache-subnet-groups`
- boto3: `describe_cache_subnet_groups` (client `elasticache`)
- IAM actions: `elasticache:DescribeCacheSubnetGroups`
- Paginated: inputToken `Marker`, outputToken `Marker`, items `CacheSubnetGroups`, pageSize `MaxRecords`

Request (`DescribeCacheSubnetGroupsMessage`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `CacheSubnetGroupName` | string | no |  | The name of the cache subnet group to return details for. |
| `MaxRecords` | integer | no |  | The maximum number of records to include in the response. If more records exist than the specified `MaxRecords` value, a marker is included in the response so that the remaining results can be retrieved.<br>Default: 100<br>Constraints: minimum 20; maximum 100. |
| `Marker` | string | no |  | An optional marker returned from a prior request. Use this marker for pagination of results from this operation. If this parameter is specified, the response includes only records beyond the marker, up to the value specified by `MaxRecords`. |

Response (`CacheSubnetGroupMessage`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `Marker` | string |  | Provides an identifier to allow retrieval of paginated results. |
| `CacheSubnetGroups` | list<[CacheSubnetGroup](shapes-2.md#cachesubnetgroup)> |  | A list of cache subnet groups. Each element in the list contains detailed information about one group. |

Errors: [`CacheSubnetGroupNotFoundFault`](shapes-1.md#cachesubnetgroupnotfoundfault)

Example from the model (`smithy.api#examples` of `DescribeCacheSubnetGroups`, lines 7536-7578 of the model file, verbatim): DescribeCacheSubnetGroups

```json
          {
            "title": "DescribeCacheSubnetGroups",
            "documentation": "Describes up to 25 cache subnet groups.",
            "input": {
              "MaxRecords": 25
            },
            "output": {
              "Marker": "",
              "CacheSubnetGroups": [
                {
                  "VpcId": "vpc-91280df6",
                  "CacheSubnetGroupDescription": "Default CacheSubnetGroup",
                  "Subnets": [
                    {
                      "SubnetIdentifier": "subnet-1a2b3c4d",
                      "SubnetAvailabilityZone": {
                        "Name": "us-east-1a"
                      }
                    },
                    {
                      "SubnetIdentifier": "subnet-a1b2c3d4",
                      "SubnetAvailabilityZone": {
                        "Name": "us-east-1c"
                      }
                    },
                    {
                      "SubnetIdentifier": "subnet-abcd1234",
                      "SubnetAvailabilityZone": {
                        "Name": "us-east-1e"
                      }
                    },
                    {
                      "SubnetIdentifier": "subnet-1234abcd",
                      "SubnetAvailabilityZone": {
                        "Name": "us-east-1b"
                      }
                    }
                  ],
                  "CacheSubnetGroupName": "default"
                }
              ]
            }
          }
```

## Notes

- Source: https://github.com/aws/api-models-aws/blob/5f67801665323ce243c208079783ed895324e99a/models/elasticache/service/2015-02-02/elasticache-2015-02-02.json (api-models-aws commit `5f67801665323ce243c208079783ed895324e99a`, 2026-11-30). Generated from the Smithy JSON AST; descriptions are the model's `smithy.api#documentation` converted from HTML (paragraphs and list items joined with `<br>`).
- Source: https://docs.aws.amazon.com/service-authorization/latest/reference/list_elasticache.html (Service Authorization Reference, retrieved 2026-12-01 as the Markdown twin https://docs.aws.amazon.com/service-authorization/latest/reference/full.md; CC BY-SA 4.0). IAM actions are the "IAM action" entries of the operation in the section "API operations defined by ..."; "not listed" means the documentation does not map the operation.
- Source: https://github.com/boto/botocore/blob/ba3471b9469e977642d72aea8df476b4dd26b2d1/botocore/data/elasticache/2015-02-02/service-2.json (botocore 1.44.15: tag object `5fcd9d76a0711fdd02f93b0a402971921fdc2d9d`, commit `ba3471b9469e977642d72aea8df476b4dd26b2d1`; Apache-2.0). boto3 method names are botocore's `xform_name(operation, "_")` for operations present in that file.
- Not published: none for this service. The Service Authorization Reference JSON is used only for a local cross-check (it states no license); it maps no operation that the documentation leaves unmapped.
- Source: https://docs.aws.amazon.com/cli/latest/reference/elasticache/index.html (AWS CLI v2 command reference 2.42.7, retrieved 2026-12-01). CLI commands are shown only when the reference lists them.

## Related

- [README](README.md)
