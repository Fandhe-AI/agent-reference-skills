---
source: https://github.com/aws/api-models-aws/blob/5f67801665323ce243c208079783ed895324e99a/models/elasticache/service/2015-02-02/elasticache-2015-02-02.json
---

# Amazon ElastiCache operations (elasticache) (part 3/4)

## Signature / Usage

Operations of `elasticache` (sdkId `ElastiCache`, protocol `awsQuery`), from the Smithy model. Nested types link to `shapes-N.md`.

## Options / Props

### `DescribeEngineDefaultParameters`

- Returns the default engine and system parameter information for the specified cache engine.
- HTTP: `POST /` with `Action=DescribeEngineDefaultParameters`
- CLI: `aws elasticache describe-engine-default-parameters`
- boto3: `describe_engine_default_parameters` (client `elasticache`)
- IAM actions: `elasticache:DescribeEngineDefaultParameters`
- Paginated: inputToken `Marker`, outputToken `EngineDefaults.Marker`, items `EngineDefaults.Parameters`, pageSize `MaxRecords`

Request (`DescribeEngineDefaultParametersMessage`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `CacheParameterGroupFamily` | string | yes |  | The name of the cache parameter group family.<br>Valid values are: `memcached1.4` \| `memcached1.5` \| `memcached1.6` \| `redis2.6` \| `redis2.8` \| `redis3.2` \| `redis4.0` \| `redis5.0` \| `redis6.x` \| `redis6.2` \| `redis7` |
| `MaxRecords` | integer | no |  | The maximum number of records to include in the response. If more records exist than the specified `MaxRecords` value, a marker is included in the response so that the remaining results can be retrieved.<br>Default: 100<br>Constraints: minimum 20; maximum 100. |
| `Marker` | string | no |  | An optional marker returned from a prior request. Use this marker for pagination of results from this operation. If this parameter is specified, the response includes only records beyond the marker, up to the value specified by `MaxRecords`. |

Response (`DescribeEngineDefaultParametersResult`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `EngineDefaults` | [EngineDefaults](shapes-1.md#enginedefaults) |  |  |

Errors: [`InvalidParameterCombinationException`](shapes-1.md#invalidparametercombinationexception), [`InvalidParameterValueException`](shapes-1.md#invalidparametervalueexception)

Example from the model (`smithy.api#examples` of `DescribeEngineDefaultParameters`, lines 7634-8241 of the model file, verbatim): DescribeEngineDefaultParameters

```json
          {
            "title": "DescribeEngineDefaultParameters",
            "documentation": "Returns the default engine and system parameter information for the specified cache engine.",
            "input": {
              "CacheParameterGroupFamily": "redis2.8",
              "MaxRecords": 25
            },
            "output": {
              "EngineDefaults": {
                "Marker": "bWluLXNsYXZlcy10by13cml0ZQ==",
                "CacheParameterGroupFamily": "redis2.8",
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
                  }
                ],
                "CacheNodeTypeSpecificParameters": [
                  {
                    "Description": "Slave client output buffer hard limit in bytes.",
                    "DataType": "integer",
                    "ChangeType": "immediate",
                    "AllowedValues": "0-",
                    "Source": "system",
                    "IsModifiable": false,
                    "CacheNodeTypeSpecificValues": [
                      {
                        "Value": "650117120",
                        "CacheNodeType": "cache.c1.xlarge"
                      },
                      {
                        "Value": "702545920",
                        "CacheNodeType": "cache.m1.large"
                      },
                      {
                        "Value": "309329920",
                        "CacheNodeType": "cache.m1.medium"
                      },
                      {
                        "Value": "94371840",
                        "CacheNodeType": "cache.m1.small"
                      },
                      {
                        "Value": "1488977920",
                        "CacheNodeType": "cache.m1.xlarge"
                      },
                      {
                        "Value": "3502243840",
                        "CacheNodeType": "cache.m2.2xlarge"
                      },
                      {
                        "Value": "7088373760",
                        "CacheNodeType": "cache.m2.4xlarge"
                      },
                      {
                        "Value": "1709178880",
                        "CacheNodeType": "cache.m2.xlarge"
                      },
                      {
                        "Value": "2998927360",
                        "CacheNodeType": "cache.m3.2xlarge"
                      },
                      {
                        "Value": "650117120",
                        "CacheNodeType": "cache.m3.large"
                      },
                      {
                        "Value": "309329920",
                        "CacheNodeType": "cache.m3.medium"
                      },
                      {
                        "Value": "1426063360",
                        "CacheNodeType": "cache.m3.xlarge"
                      },
                      {
                        "Value": "16604761424",
                        "CacheNodeType": "cache.m4.10xlarge"
                      },
                      {
                        "Value": "3188912636",
                        "CacheNodeType": "cache.m4.2xlarge"
                      },
                      {
                        "Value": "6525729063",
                        "CacheNodeType": "cache.m4.4xlarge"
                      },
                      {
                        "Value": "689259315",
                        "CacheNodeType": "cache.m4.large"
                      },
                      {
                        "Value": "1532850176",
                        "CacheNodeType": "cache.m4.xlarge"
                      },
                      {
                        "Value": "6081740800",
                        "CacheNodeType": "cache.r3.2xlarge"
                      },
                      {
                        "Value": "12268339200",
                        "CacheNodeType": "cache.r3.4xlarge"
                      },
                      {
                        "Value": "24536678400",
                        "CacheNodeType": "cache.r3.8xlarge"
                      },
                      {
                        "Value": "1468006400",
                        "CacheNodeType": "cache.r3.large"
                      },
                      {
                        "Value": "3040870400",
                        "CacheNodeType": "cache.r3.xlarge"
                      },
                      {
                        "Value": "14260633",
                        "CacheNodeType": "cache.t1.micro"
                      },
                      {
                        "Value": "346134937",
                        "CacheNodeType": "cache.t2.medium"
                      },
                      {
                        "Value": "58195968",
                        "CacheNodeType": "cache.t2.micro"
                      },
                      {
                        "Value": "166513868",
                        "CacheNodeType": "cache.t2.small"
                      }
                    ],
                    "ParameterName": "client-output-buffer-limit-slave-hard-limit",
                    "MinimumEngineVersion": "2.8.6"
                  },
                  {
                    "Description": "Slave client output buffer soft limit in bytes.",
                    "DataType": "integer",
                    "ChangeType": "immediate",
                    "AllowedValues": "0-",
                    "Source": "system",
                    "IsModifiable": false,
                    "CacheNodeTypeSpecificValues": [
                      {
                        "Value": "650117120",
                        "CacheNodeType": "cache.c1.xlarge"
                      },
                      {
                        "Value": "702545920",
                        "CacheNodeType": "cache.m1.large"
                      },
                      {
                        "Value": "309329920",
                        "CacheNodeType": "cache.m1.medium"
                      },
                      {
                        "Value": "94371840",
                        "CacheNodeType": "cache.m1.small"
                      },
                      {
                        "Value": "1488977920",
                        "CacheNodeType": "cache.m1.xlarge"
                      },
                      {
                        "Value": "3502243840",
                        "CacheNodeType": "cache.m2.2xlarge"
                      },
                      {
                        "Value": "7088373760",
                        "CacheNodeType": "cache.m2.4xlarge"
                      },
                      {
                        "Value": "1709178880",
                        "CacheNodeType": "cache.m2.xlarge"
                      },
                      {
                        "Value": "2998927360",
                        "CacheNodeType": "cache.m3.2xlarge"
                      },
                      {
                        "Value": "650117120",
                        "CacheNodeType": "cache.m3.large"
                      },
                      {
                        "Value": "309329920",
                        "CacheNodeType": "cache.m3.medium"
                      },
                      {
                        "Value": "1426063360",
                        "CacheNodeType": "cache.m3.xlarge"
                      },
                      {
                        "Value": "16604761424",
                        "CacheNodeType": "cache.m4.10xlarge"
                      },
                      {
                        "Value": "3188912636",
                        "CacheNodeType": "cache.m4.2xlarge"
                      },
                      {
                        "Value": "6525729063",
                        "CacheNodeType": "cache.m4.4xlarge"
                      },
                      {
                        "Value": "689259315",
                        "CacheNodeType": "cache.m4.large"
                      },
                      {
                        "Value": "1532850176",
                        "CacheNodeType": "cache.m4.xlarge"
                      },
                      {
                        "Value": "6081740800",
                        "CacheNodeType": "cache.r3.2xlarge"
                      },
                      {
                        "Value": "12268339200",
                        "CacheNodeType": "cache.r3.4xlarge"
                      },
                      {
                        "Value": "24536678400",
                        "CacheNodeType": "cache.r3.8xlarge"
                      },
                      {
                        "Value": "1468006400",
                        "CacheNodeType": "cache.r3.large"
                      },
                      {
                        "Value": "3040870400",
                        "CacheNodeType": "cache.r3.xlarge"
                      },
                      {
                        "Value": "14260633",
                        "CacheNodeType": "cache.t1.micro"
                      },
                      {
                        "Value": "346134937",
                        "CacheNodeType": "cache.t2.medium"
                      },
                      {
                        "Value": "58195968",
                        "CacheNodeType": "cache.t2.micro"
                      },
                      {
                        "Value": "166513868",
                        "CacheNodeType": "cache.t2.small"
                      }
                    ],
                    "ParameterName": "client-output-buffer-limit-slave-soft-limit",
                    "MinimumEngineVersion": "2.8.6"
                  },
                  {
                    "Description": "The maximum configurable amount of memory to use to store items, in bytes.",
                    "DataType": "integer",
                    "ChangeType": "immediate",
                    "AllowedValues": "0-",
                    "Source": "system",
                    "IsModifiable": false,
                    "CacheNodeTypeSpecificValues": [
                      {
                        "Value": "6501171200",
                        "CacheNodeType": "cache.c1.xlarge"
                      },
                      {
                        "Value": "7025459200",
                        "CacheNodeType": "cache.m1.large"
                      },
                      {
                        "Value": "3093299200",
                        "CacheNodeType": "cache.m1.medium"
                      },
                      {
                        "Value": "943718400",
                        "CacheNodeType": "cache.m1.small"
                      },
                      {
                        "Value": "14889779200",
                        "CacheNodeType": "cache.m1.xlarge"
                      },
                      {
                        "Value": "35022438400",
                        "CacheNodeType": "cache.m2.2xlarge"
                      },
                      {
                        "Value": "70883737600",
                        "CacheNodeType": "cache.m2.4xlarge"
                      },
                      {
                        "Value": "17091788800",
                        "CacheNodeType": "cache.m2.xlarge"
                      },
                      {
                        "Value": "29989273600",
                        "CacheNodeType": "cache.m3.2xlarge"
                      },
                      {
                        "Value": "6501171200",
                        "CacheNodeType": "cache.m3.large"
                      },
                      {
                        "Value": "2988441600",
                        "CacheNodeType": "cache.m3.medium"
                      },
                      {
                        "Value": "14260633600",
                        "CacheNodeType": "cache.m3.xlarge"
                      },
                      {
                        "Value": "166047614239",
                        "CacheNodeType": "cache.m4.10xlarge"
                      },
                      {
                        "Value": "31889126359",
                        "CacheNodeType": "cache.m4.2xlarge"
                      },
                      {
                        "Value": "65257290629",
                        "CacheNodeType": "cache.m4.4xlarge"
                      },
                      {
                        "Value": "6892593152",
                        "CacheNodeType": "cache.m4.large"
                      },
                      {
                        "Value": "15328501760",
                        "CacheNodeType": "cache.m4.xlarge"
                      },
                      {
                        "Value": "62495129600",
                        "CacheNodeType": "cache.r3.2xlarge"
                      },
                      {
                        "Value": "126458265600",
                        "CacheNodeType": "cache.r3.4xlarge"
                      },
                      {
                        "Value": "254384537600",
                        "CacheNodeType": "cache.r3.8xlarge"
                      },
                      {
                        "Value": "14470348800",
                        "CacheNodeType": "cache.r3.large"
                      },
                      {
                        "Value": "30513561600",
                        "CacheNodeType": "cache.r3.xlarge"
                      },
                      {
                        "Value": "142606336",
                        "CacheNodeType": "cache.t1.micro"
                      },
                      {
                        "Value": "3461349376",
                        "CacheNodeType": "cache.t2.medium"
                      },
                      {
                        "Value": "581959680",
                        "CacheNodeType": "cache.t2.micro"
                      },
                      {
                        "Value": "1665138688",
                        "CacheNodeType": "cache.t2.small"
                      }
                    ],
                    "ParameterName": "maxmemory",
                    "MinimumEngineVersion": "2.8.6"
                  }
                ]
              }
            }
          }
```

### `DescribeEvents`

- Returns events related to clusters, cache security groups, and cache parameter groups. You can obtain events specific to a particular cluster, cache security group, or cache parameter group by providing the name as a parameter.<br>By default, only the events occurring within the last hour are returned; however, you can retrieve up to 14 days' worth of events if necessary.
- HTTP: `POST /` with `Action=DescribeEvents`
- CLI: `aws elasticache describe-events`
- boto3: `describe_events` (client `elasticache`)
- IAM actions: `elasticache:DescribeEvents`
- Paginated: inputToken `Marker`, outputToken `Marker`, items `Events`, pageSize `MaxRecords`

Request (`DescribeEventsMessage`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `SourceIdentifier` | string | no |  | The identifier of the event source for which events are returned. If not specified, all sources are included in the response. |
| `SourceType` | [SourceType](shapes-2.md#sourcetype) | no |  | The event source to retrieve events for. If no value is specified, all events are returned. |
| `StartTime` | timestamp | no |  | The beginning of the time interval to retrieve events for, specified in ISO 8601 format.<br>Example: 2017-03-30T07:03:49.555Z |
| `EndTime` | timestamp | no |  | The end of the time interval for which to retrieve events, specified in ISO 8601 format.<br>Example: 2017-03-30T07:03:49.555Z |
| `Duration` | integer | no |  | The number of minutes worth of events to retrieve. |
| `MaxRecords` | integer | no |  | The maximum number of records to include in the response. If more records exist than the specified `MaxRecords` value, a marker is included in the response so that the remaining results can be retrieved.<br>Default: 100<br>Constraints: minimum 20; maximum 100. |
| `Marker` | string | no |  | An optional marker returned from a prior request. Use this marker for pagination of results from this operation. If this parameter is specified, the response includes only records beyond the marker, up to the value specified by `MaxRecords`. |

Response (`EventsMessage`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `Marker` | string |  | Provides an identifier to allow retrieval of paginated results. |
| `Events` | list<[Event](shapes-2.md#event)> |  | A list of events. Each element in the list contains detailed information about one event. |

Errors: [`InvalidParameterCombinationException`](shapes-1.md#invalidparametercombinationexception), [`InvalidParameterValueException`](shapes-1.md#invalidparametervalueexception)

Example from the model (`smithy.api#examples` of `DescribeEvents`, lines 8310-8352 of the model file, verbatim): DescribeEvents

```json
          {
            "title": "DescribeEvents",
            "documentation": "Describes all the cache-cluster events for the past 120 minutes.",
            "input": {
              "SourceType": "cache-cluster",
              "Duration": 360
            },
            "output": {
              "Marker": "",
              "Events": [
                {
                  "Date": "2016-12-22T16:27:56.088Z",
                  "Message": "Added cache node 0001 in availability zone us-east-1e",
                  "SourceIdentifier": "redis-cluster",
                  "SourceType": "cache-cluster"
                },
                {
                  "Date": "2016-12-22T16:27:56.078Z",
                  "Message": "Cache cluster created",
                  "SourceIdentifier": "redis-cluster",
                  "SourceType": "cache-cluster"
                },
                {
                  "Date": "2016-12-22T16:05:17.326Z",
                  "Message": "Added cache node 0002 in availability zone us-east-1c",
                  "SourceIdentifier": "my-memcached2",
                  "SourceType": "cache-cluster"
                },
                {
                  "Date": "2016-12-22T16:05:17.323Z",
                  "Message": "Added cache node 0001 in availability zone us-east-1e",
                  "SourceIdentifier": "my-memcached2",
                  "SourceType": "cache-cluster"
                },
                {
                  "Date": "2016-12-22T16:05:17.314Z",
                  "Message": "Cache cluster created",
                  "SourceIdentifier": "my-memcached2",
                  "SourceType": "cache-cluster"
                }
              ]
            }
          },
```

Example from the model (`smithy.api#examples` of `DescribeEvents`, lines 8353-8400 of the model file, verbatim): DescribeEvents

```json
          {
            "title": "DescribeEvents",
            "documentation": "Describes all the replication-group events from 3:00P to 5:00P on November 11, 2016.",
            "input": {
              "StartTime": "2016-12-22T15:00:00.000Z"
            },
            "output": {
              "Marker": "",
              "Events": [
                {
                  "Date": "2016-12-22T21:35:46.674Z",
                  "Message": "Snapshot succeeded for snapshot with ID 'cr-bkup' of replication group with ID 'clustered-redis'",
                  "SourceIdentifier": "clustered-redis-0001-001",
                  "SourceType": "cache-cluster"
                },
                {
                  "Date": "2016-12-22T16:27:56.088Z",
                  "Message": "Added cache node 0001 in availability zone us-east-1e",
                  "SourceIdentifier": "redis-cluster",
                  "SourceType": "cache-cluster"
                },
                {
                  "Date": "2016-12-22T16:27:56.078Z",
                  "Message": "Cache cluster created",
                  "SourceIdentifier": "redis-cluster",
                  "SourceType": "cache-cluster"
                },
                {
                  "Date": "2016-12-22T16:05:17.326Z",
                  "Message": "Added cache node 0002 in availability zone us-east-1c",
                  "SourceIdentifier": "my-memcached2",
                  "SourceType": "cache-cluster"
                },
                {
                  "Date": "2016-12-22T16:05:17.323Z",
                  "Message": "Added cache node 0001 in availability zone us-east-1e",
                  "SourceIdentifier": "my-memcached2",
                  "SourceType": "cache-cluster"
                },
                {
                  "Date": "2016-12-22T16:05:17.314Z",
                  "Message": "Cache cluster created",
                  "SourceIdentifier": "my-memcached2",
                  "SourceType": "cache-cluster"
                }
              ]
            }
          }
```

### `DescribeGlobalReplicationGroups`

- Returns information about a particular global replication group. If no identifier is specified, returns information about all Global datastores.
- HTTP: `POST /` with `Action=DescribeGlobalReplicationGroups`
- CLI: `aws elasticache describe-global-replication-groups`
- boto3: `describe_global_replication_groups` (client `elasticache`)
- IAM actions: `elasticache:DescribeGlobalReplicationGroups`
- Paginated: inputToken `Marker`, outputToken `Marker`, items `GlobalReplicationGroups`, pageSize `MaxRecords`

Request (`DescribeGlobalReplicationGroupsMessage`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `GlobalReplicationGroupId` | string | no |  | The name of the Global datastore |
| `MaxRecords` | integer | no |  | The maximum number of records to include in the response. If more records exist than the specified MaxRecords value, a marker is included in the response so that the remaining results can be retrieved. |
| `Marker` | string | no |  | An optional marker returned from a prior request. Use this marker for pagination of results from this operation. If this parameter is specified, the response includes only records beyond the marker, up to the value specified by `MaxRecords`. |
| `ShowMemberInfo` | boolean | no |  | Returns the list of members that comprise the Global datastore. |

Response (`DescribeGlobalReplicationGroupsResult`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `Marker` | string |  | An optional marker returned from a prior request. Use this marker for pagination of results from this operation. If this parameter is specified, the response includes only records beyond the marker, up to the value specified by MaxRecords. > |
| `GlobalReplicationGroups` | list<[GlobalReplicationGroup](shapes-1.md#globalreplicationgroup)> |  | Indicates the slot configuration and global identifier for each slice group. |

Errors: [`GlobalReplicationGroupNotFoundFault`](shapes-1.md#globalreplicationgroupnotfoundfault), [`InvalidParameterCombinationException`](shapes-1.md#invalidparametercombinationexception), [`InvalidParameterValueException`](shapes-1.md#invalidparametervalueexception)

### `DescribeReplicationGroups`

- Returns information about a particular replication group. If no identifier is specified, `DescribeReplicationGroups` returns information about all replication groups.<br>Note:<br>This operation is valid for Valkey or Redis OSS only.
- HTTP: `POST /` with `Action=DescribeReplicationGroups`
- CLI: `aws elasticache describe-replication-groups`
- boto3: `describe_replication_groups` (client `elasticache`)
- IAM actions: `elasticache:DescribeReplicationGroups`
- Paginated: inputToken `Marker`, outputToken `Marker`, items `ReplicationGroups`, pageSize `MaxRecords`

Request (`DescribeReplicationGroupsMessage`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `ReplicationGroupId` | string | no |  | The identifier for the replication group to be described. This parameter is not case sensitive.<br>If you do not specify this parameter, information about all replication groups is returned. |
| `MaxRecords` | integer | no |  | The maximum number of records to include in the response. If more records exist than the specified `MaxRecords` value, a marker is included in the response so that the remaining results can be retrieved.<br>Default: 100<br>Constraints: minimum 20; maximum 100. |
| `Marker` | string | no |  | An optional marker returned from a prior request. Use this marker for pagination of results from this operation. If this parameter is specified, the response includes only records beyond the marker, up to the value specified by `MaxRecords`. |

Response (`ReplicationGroupMessage`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `Marker` | string |  | Provides an identifier to allow retrieval of paginated results. |
| `ReplicationGroups` | list<[ReplicationGroup](shapes-2.md#replicationgroup)> |  | A list of replication groups. Each item in the list contains detailed information about one replication group. |

Errors: [`InvalidParameterCombinationException`](shapes-1.md#invalidparametercombinationexception), [`InvalidParameterValueException`](shapes-1.md#invalidparametervalueexception), [`ReplicationGroupNotFoundFault`](shapes-1.md#replicationgroupnotfoundfault)

Example from the model (`smithy.api#examples` of `DescribeReplicationGroups`, lines 8577-8632 of the model file, verbatim): DescribeReplicationGroups

```json
          {
            "title": "DescribeReplicationGroups",
            "documentation": "Returns information about the replication group myreplgroup.",
            "output": {
              "Marker": "",
              "ReplicationGroups": [
                {
                  "Status": "available",
                  "Description": "Test cluster",
                  "NodeGroups": [
                    {
                      "Status": "available",
                      "NodeGroupId": "0001",
                      "NodeGroupMembers": [
                        {
                          "PreferredAvailabilityZone": "us-east-1e",
                          "CacheNodeId": "0001",
                          "CacheClusterId": "clustered-redis-0001-001"
                        },
                        {
                          "PreferredAvailabilityZone": "us-east-1c",
                          "CacheNodeId": "0001",
                          "CacheClusterId": "clustered-redis-0001-002"
                        }
                      ]
                    },
                    {
                      "Status": "available",
                      "NodeGroupId": "0002",
                      "NodeGroupMembers": [
                        {
                          "PreferredAvailabilityZone": "us-east-1c",
                          "CacheNodeId": "0001",
                          "CacheClusterId": "clustered-redis-0002-001"
                        },
                        {
                          "PreferredAvailabilityZone": "us-east-1b",
                          "CacheNodeId": "0001",
                          "CacheClusterId": "clustered-redis-0002-002"
                        }
                      ]
                    }
                  ],
                  "ReplicationGroupId": "clustered-redis",
                  "AutomaticFailover": "enabled",
                  "MemberClusters": [
                    "clustered-redis-0001-001",
                    "clustered-redis-0001-002",
                    "clustered-redis-0002-001",
                    "clustered-redis-0002-002"
                  ],
                  "PendingModifiedValues": {}
                }
              ]
            }
          }
```

### `DescribeReservedCacheNodes`

- Returns information about reserved cache nodes for this account, or about a specified reserved cache node.
- HTTP: `POST /` with `Action=DescribeReservedCacheNodes`
- CLI: `aws elasticache describe-reserved-cache-nodes`
- boto3: `describe_reserved_cache_nodes` (client `elasticache`)
- IAM actions: `elasticache:DescribeReservedCacheNodes`
- Paginated: inputToken `Marker`, outputToken `Marker`, items `ReservedCacheNodes`, pageSize `MaxRecords`

Request (`DescribeReservedCacheNodesMessage`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `ReservedCacheNodeId` | string | no |  | The reserved cache node identifier filter value. Use this parameter to show only the reservation that matches the specified reservation ID. |
| `ReservedCacheNodesOfferingId` | string | no |  | The offering identifier filter value. Use this parameter to show only purchased reservations matching the specified offering identifier. |
| `CacheNodeType` | string | no |  | The cache node type filter value. Use this parameter to show only those reservations matching the specified cache node type.<br>The following node types are supported by ElastiCache. Generally speaking, the current generation types provide more memory and computational power at lower cost when compared to their equivalent previous generation counterparts.<br>- General purpose:<br>- Current generation:<br>M7g node types: `cache.m7g.large`, `cache.m7g.xlarge`, `cache.m7g.2xlarge`, `cache.m7g.4xlarge`, `cache.m7g.8xlarge`, `cache.m7g.12xlarge`, `cache.m7g.16xlarge`<br>Note:<br>For region availability, see [Supported Node Types](https://docs.aws.amazon.com/AmazonElastiCache/latest/dg/CacheNodes.SupportedTypes.html#CacheNodes.SupportedTypesByRegion)<br>M6g node types (available only for Redis OSS engine version 5.0.6 onward and for Memcached engine version 1.5.16 onward): `cache.m6g.large`, `cache.m6g.xlarge`, `cache.m6g.2xlarge`, `cache.m6g.4xlarge`, `cache.m6g.8xlarge`, `cache.m6g.12xlarge`, `cache.m6g.16xlarge`<br>M5 node types: `cache.m5.large`, `cache.m5.xlarge`, `cache.m5.2xlarge`, `cache.m5.4xlarge`, `cache.m5.12xlarge`, `cache.m5.24xlarge`<br>M4 node types: `cache.m4.large`, `cache.m4.xlarge`, `cache.m4.2xlarge`, `cache.m4.4xlarge`, `cache.m4.10xlarge`<br>T4g node types (available only for Redis OSS engine version 5.0.6 onward and Memcached engine version 1.5.16 onward): `cache.t4g.micro`, `cache.t4g.small`, `cache.t4g.medium`<br>T3 node types: `cache.t3.micro`, `cache.t3.small`, `cache.t3.medium`<br>T2 node types: `cache.t2.micro`, `cache.t2.small`, `cache.t2.medium`<br>- Previous generation: (not recommended. Existing clusters are still supported but creation of new clusters is not supported for these types.)<br>T1 node types: `cache.t1.micro`<br>M1 node types: `cache.m1.small`, `cache.m1.medium`, `cache.m1.large`, `cache.m1.xlarge`<br>M3 node types: `cache.m3.medium`, `cache.m3.large`, `cache.m3.xlarge`, `cache.m3.2xlarge`<br>- Compute optimized:<br>- Previous generation: (not recommended. Existing clusters are still supported but creation of new clusters is not supported for these types.)<br>C1 node types: `cache.c1.xlarge`<br>- Memory optimized:<br>- Current generation:<br>R7g node types: `cache.r7g.large`, `cache.r7g.xlarge`, `cache.r7g.2xlarge`, `cache.r7g.4xlarge`, `cache.r7g.8xlarge`, `cache.r7g.12xlarge`, `cache.r7g.16xlarge`<br>Note:<br>For region availability, see [Supported Node Types](https://docs.aws.amazon.com/AmazonElastiCache/latest/dg/CacheNodes.SupportedTypes.html#CacheNodes.SupportedTypesByRegion)<br>R6g node types (available only for Redis OSS engine version 5.0.6 onward and for Memcached engine version 1.5.16 onward): `cache.r6g.large`, `cache.r6g.xlarge`, `cache.r6g.2xlarge`, `cache.r6g.4xlarge`, `cache.r6g.8xlarge`, `cache.r6g.12xlarge`, `cache.r6g.16xlarge`<br>R5 node types: `cache.r5.large`, `cache.r5.xlarge`, `cache.r5.2xlarge`, `cache.r5.4xlarge`, `cache.r5.12xlarge`, `cache.r5.24xlarge`<br>R4 node types: `cache.r4.large`, `cache.r4.xlarge`, `cache.r4.2xlarge`, `cache.r4.4xlarge`, `cache.r4.8xlarge`, `cache.r4.16xlarge`<br>- Previous generation: (not recommended. Existing clusters are still supported but creation of new clusters is not supported for these types.)<br>M2 node types: `cache.m2.xlarge`, `cache.m2.2xlarge`, `cache.m2.4xlarge`<br>R3 node types: `cache.r3.large`, `cache.r3.xlarge`, `cache.r3.2xlarge`, `cache.r3.4xlarge`, `cache.r3.8xlarge`<br>Additional node type info<br>- All current generation instance types are created in Amazon VPC by default.<br>- Valkey or Redis OSS append-only files (AOF) are not supported for T1 or T2 instances.<br>- Valkey or Redis OSS Multi-AZ with automatic failover is not supported on T1 instances.<br>- The configuration variables `appendonly` and `appendfsync` are not supported on Valkey, or on Redis OSS version 2.8.22 and later. |
| `Duration` | string | no |  | The duration filter value, specified in years or seconds. Use this parameter to show only reservations for this duration.<br>Valid Values: `1 \| 3 \| 31536000 \| 94608000` |
| `ProductDescription` | string | no |  | The product description filter value. Use this parameter to show only those reservations matching the specified product description. |
| `OfferingType` | string | no |  | The offering type filter value. Use this parameter to show only the available offerings matching the specified offering type.<br>Valid values: `"Light Utilization"\|"Medium Utilization"\|"Heavy Utilization"\|"All Upfront"\|"Partial Upfront"\| "No Upfront"` |
| `MaxRecords` | integer | no |  | The maximum number of records to include in the response. If more records exist than the specified `MaxRecords` value, a marker is included in the response so that the remaining results can be retrieved.<br>Default: 100<br>Constraints: minimum 20; maximum 100. |
| `Marker` | string | no |  | An optional marker returned from a prior request. Use this marker for pagination of results from this operation. If this parameter is specified, the response includes only records beyond the marker, up to the value specified by `MaxRecords`. |

Response (`ReservedCacheNodeMessage`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `Marker` | string |  | Provides an identifier to allow retrieval of paginated results. |
| `ReservedCacheNodes` | list<[ReservedCacheNode](shapes-1.md#reservedcachenode)> |  | A list of reserved cache nodes. Each element in the list contains detailed information about one node. |

Errors: [`InvalidParameterCombinationException`](shapes-1.md#invalidparametercombinationexception), [`InvalidParameterValueException`](shapes-1.md#invalidparametervalueexception), [`ReservedCacheNodeNotFoundFault`](shapes-1.md#reservedcachenodenotfoundfault)

Example from the model (`smithy.api#examples` of `DescribeReservedCacheNodes`, lines 8751-8757 of the model file, verbatim): DescribeReservedCacheNodes

```json
          {
            "title": "DescribeReservedCacheNodes",
            "documentation": "Returns information about reserved cache nodes for this account, or about a specified reserved cache node. If the account has no reserved cache nodes, the operation returns an empty list, as shown here.",
            "input": {
              "MaxRecords": 25
            }
          }
```

### `DescribeReservedCacheNodesOfferings`

- Lists available reserved cache node offerings.
- HTTP: `POST /` with `Action=DescribeReservedCacheNodesOfferings`
- CLI: `aws elasticache describe-reserved-cache-nodes-offerings`
- boto3: `describe_reserved_cache_nodes_offerings` (client `elasticache`)
- IAM actions: `elasticache:DescribeReservedCacheNodesOfferings`
- Paginated: inputToken `Marker`, outputToken `Marker`, items `ReservedCacheNodesOfferings`, pageSize `MaxRecords`

Request (`DescribeReservedCacheNodesOfferingsMessage`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `ReservedCacheNodesOfferingId` | string | no |  | The offering identifier filter value. Use this parameter to show only the available offering that matches the specified reservation identifier.<br>Example: `438012d3-4052-4cc7-b2e3-8d3372e0e706` |
| `CacheNodeType` | string | no |  | The cache node type filter value. Use this parameter to show only the available offerings matching the specified cache node type.<br>The following node types are supported by ElastiCache. Generally speaking, the current generation types provide more memory and computational power at lower cost when compared to their equivalent previous generation counterparts.<br>- General purpose:<br>- Current generation:<br>M7g node types: `cache.m7g.large`, `cache.m7g.xlarge`, `cache.m7g.2xlarge`, `cache.m7g.4xlarge`, `cache.m7g.8xlarge`, `cache.m7g.12xlarge`, `cache.m7g.16xlarge`<br>Note:<br>For region availability, see [Supported Node Types](https://docs.aws.amazon.com/AmazonElastiCache/latest/dg/CacheNodes.SupportedTypes.html#CacheNodes.SupportedTypesByRegion)<br>M6g node types (available only for Redis OSS engine version 5.0.6 onward and for Memcached engine version 1.5.16 onward): `cache.m6g.large`, `cache.m6g.xlarge`, `cache.m6g.2xlarge`, `cache.m6g.4xlarge`, `cache.m6g.8xlarge`, `cache.m6g.12xlarge`, `cache.m6g.16xlarge`<br>M5 node types: `cache.m5.large`, `cache.m5.xlarge`, `cache.m5.2xlarge`, `cache.m5.4xlarge`, `cache.m5.12xlarge`, `cache.m5.24xlarge`<br>M4 node types: `cache.m4.large`, `cache.m4.xlarge`, `cache.m4.2xlarge`, `cache.m4.4xlarge`, `cache.m4.10xlarge`<br>T4g node types (available only for Redis OSS engine version 5.0.6 onward and Memcached engine version 1.5.16 onward): `cache.t4g.micro`, `cache.t4g.small`, `cache.t4g.medium`<br>T3 node types: `cache.t3.micro`, `cache.t3.small`, `cache.t3.medium`<br>T2 node types: `cache.t2.micro`, `cache.t2.small`, `cache.t2.medium`<br>- Previous generation: (not recommended. Existing clusters are still supported but creation of new clusters is not supported for these types.)<br>T1 node types: `cache.t1.micro`<br>M1 node types: `cache.m1.small`, `cache.m1.medium`, `cache.m1.large`, `cache.m1.xlarge`<br>M3 node types: `cache.m3.medium`, `cache.m3.large`, `cache.m3.xlarge`, `cache.m3.2xlarge`<br>- Compute optimized:<br>- Previous generation: (not recommended. Existing clusters are still supported but creation of new clusters is not supported for these types.)<br>C1 node types: `cache.c1.xlarge`<br>- Memory optimized:<br>- Current generation:<br>R7g node types: `cache.r7g.large`, `cache.r7g.xlarge`, `cache.r7g.2xlarge`, `cache.r7g.4xlarge`, `cache.r7g.8xlarge`, `cache.r7g.12xlarge`, `cache.r7g.16xlarge`<br>Note:<br>For region availability, see [Supported Node Types](https://docs.aws.amazon.com/AmazonElastiCache/latest/dg/CacheNodes.SupportedTypes.html#CacheNodes.SupportedTypesByRegion)<br>R6g node types (available only for Redis OSS engine version 5.0.6 onward and for Memcached engine version 1.5.16 onward): `cache.r6g.large`, `cache.r6g.xlarge`, `cache.r6g.2xlarge`, `cache.r6g.4xlarge`, `cache.r6g.8xlarge`, `cache.r6g.12xlarge`, `cache.r6g.16xlarge`<br>R5 node types: `cache.r5.large`, `cache.r5.xlarge`, `cache.r5.2xlarge`, `cache.r5.4xlarge`, `cache.r5.12xlarge`, `cache.r5.24xlarge`<br>R4 node types: `cache.r4.large`, `cache.r4.xlarge`, `cache.r4.2xlarge`, `cache.r4.4xlarge`, `cache.r4.8xlarge`, `cache.r4.16xlarge`<br>- Previous generation: (not recommended. Existing clusters are still supported but creation of new clusters is not supported for these types.)<br>M2 node types: `cache.m2.xlarge`, `cache.m2.2xlarge`, `cache.m2.4xlarge`<br>R3 node types: `cache.r3.large`, `cache.r3.xlarge`, `cache.r3.2xlarge`, `cache.r3.4xlarge`, `cache.r3.8xlarge`<br>Additional node type info<br>- All current generation instance types are created in Amazon VPC by default.<br>- Valkey or Redis OSS append-only files (AOF) are not supported for T1 or T2 instances.<br>- Valkey or Redis OSS Multi-AZ with automatic failover is not supported on T1 instances.<br>- The configuration variables `appendonly` and `appendfsync` are not supported on Valkey, or on Redis OSS version 2.8.22 and later. |
| `Duration` | string | no |  | Duration filter value, specified in years or seconds. Use this parameter to show only reservations for a given duration.<br>Valid Values: `1 \| 3 \| 31536000 \| 94608000` |
| `ProductDescription` | string | no |  | The product description filter value. Use this parameter to show only the available offerings matching the specified product description. |
| `OfferingType` | string | no |  | The offering type filter value. Use this parameter to show only the available offerings matching the specified offering type.<br>Valid Values: `"Light Utilization"\|"Medium Utilization"\|"Heavy Utilization" \|"All Upfront"\|"Partial Upfront"\| "No Upfront"` |
| `MaxRecords` | integer | no |  | The maximum number of records to include in the response. If more records exist than the specified `MaxRecords` value, a marker is included in the response so that the remaining results can be retrieved.<br>Default: 100<br>Constraints: minimum 20; maximum 100. |
| `Marker` | string | no |  | An optional marker returned from a prior request. Use this marker for pagination of results from this operation. If this parameter is specified, the response includes only records beyond the marker, up to the value specified by `MaxRecords`. |

Response (`ReservedCacheNodesOfferingMessage`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `Marker` | string |  | Provides an identifier to allow retrieval of paginated results. |
| `ReservedCacheNodesOfferings` | list<[ReservedCacheNodesOffering](shapes-1.md#reservedcachenodesoffering)> |  | A list of reserved cache node offerings. Each element in the list contains detailed information about one offering. |

Errors: [`InvalidParameterCombinationException`](shapes-1.md#invalidparametercombinationexception), [`InvalidParameterValueException`](shapes-1.md#invalidparametervalueexception), [`ReservedCacheNodesOfferingNotFoundFault`](shapes-1.md#reservedcachenodesofferingnotfoundfault)

Example from the model (`smithy.api#examples` of `DescribeReservedCacheNodesOfferings`, lines 8846-8860 of the model file, verbatim): DescribeReseredCacheNodeOfferings

```json
          {
            "title": "DescribeReseredCacheNodeOfferings",
            "documentation": "Lists available reserved cache node offerings for cache.r3.large nodes with a 3 year commitment.",
            "input": {
              "ReservedCacheNodesOfferingId": "",
              "CacheNodeType": "cache.r3.large",
              "Duration": "3",
              "OfferingType": "Light Utilization",
              "MaxRecords": 25
            },
            "output": {
              "Marker": "",
              "ReservedCacheNodesOfferings": []
            }
          },
```

Example from the model (`smithy.api#examples` of `DescribeReservedCacheNodesOfferings`, lines 8861-9127 of the model file, verbatim): DescribeReseredCacheNodeOfferings

```json
          {
            "title": "DescribeReseredCacheNodeOfferings",
            "documentation": "Lists available reserved cache node offerings.",
            "input": {
              "MaxRecords": 20
            },
            "output": {
              "Marker": "1ef01f5b-433f-94ff-a530-61a56bfc8e7a",
              "ReservedCacheNodesOfferings": [
                {
                  "OfferingType": "Medium Utilization",
                  "FixedPrice": 157.0,
                  "ReservedCacheNodesOfferingId": "0167633d-37f6-4222-b872-b1f22eb79ba4",
                  "UsagePrice": 0.017,
                  "RecurringCharges": [],
                  "ProductDescription": "memcached",
                  "Duration": 94608000,
                  "CacheNodeType": "cache.m1.small"
                },
                {
                  "OfferingType": "Heavy Utilization",
                  "FixedPrice": 1248.0,
                  "ReservedCacheNodesOfferingId": "02c04e13-baca-4e71-9ceb-620eed94827d",
                  "UsagePrice": 0.0,
                  "RecurringCharges": [
                    {
                      "RecurringChargeAmount": 0.077,
                      "RecurringChargeFrequency": "Hourly"
                    }
                  ],
                  "ProductDescription": "redis",
                  "Duration": 94608000,
                  "CacheNodeType": "cache.m4.xlarge"
                },
                {
                  "OfferingType": "Medium Utilization",
                  "FixedPrice": 2381.0,
                  "ReservedCacheNodesOfferingId": "02e1755e-76e8-48e3-8d82-820a5726a458",
                  "UsagePrice": 0.276,
                  "RecurringCharges": [],
                  "ProductDescription": "memcached",
                  "Duration": 94608000,
                  "CacheNodeType": "cache.m2.4xlarge"
                },
                {
                  "OfferingType": "Heavy Utilization",
                  "FixedPrice": 188.0,
                  "ReservedCacheNodesOfferingId": "03315215-7b87-421a-a3dd-785021e4113f",
                  "UsagePrice": 0.0,
                  "RecurringCharges": [
                    {
                      "RecurringChargeAmount": 0.013,
                      "RecurringChargeFrequency": "Hourly"
                    }
                  ],
                  "ProductDescription": "redis",
                  "Duration": 94608000,
                  "CacheNodeType": "cache.m1.small"
                },
                {
                  "OfferingType": "Heavy Utilization",
                  "FixedPrice": 6158.0,
                  "ReservedCacheNodesOfferingId": "05ffbb44-2ace-4476-a2a5-8ec99f866fb3",
                  "UsagePrice": 0.0,
                  "RecurringCharges": [
                    {
                      "RecurringChargeAmount": 1.125,
                      "RecurringChargeFrequency": "Hourly"
                    }
                  ],
                  "ProductDescription": "redis",
                  "Duration": 31536000,
                  "CacheNodeType": "cache.m4.10xlarge"
                },
                {
                  "OfferingType": "Medium Utilization",
                  "FixedPrice": 101.0,
                  "ReservedCacheNodesOfferingId": "065c71ae-4a4e-4f1e-bebf-37525f4c6cb2",
                  "UsagePrice": 0.023,
                  "RecurringCharges": [],
                  "ProductDescription": "redis",
                  "Duration": 31536000,
                  "CacheNodeType": "cache.m1.small"
                },
                {
                  "OfferingType": "Medium Utilization",
                  "FixedPrice": 314.0,
                  "ReservedCacheNodesOfferingId": "06774b12-7f5e-48c1-907a-f286c63f327d",
                  "UsagePrice": 0.034,
                  "RecurringCharges": [],
                  "ProductDescription": "memcached",
                  "Duration": 94608000,
                  "CacheNodeType": "cache.m1.medium"
                },
                {
                  "OfferingType": "Light Utilization",
                  "FixedPrice": 163.0,
                  "ReservedCacheNodesOfferingId": "0924ac6b-847f-4761-ba6b-4290b2adf719",
                  "UsagePrice": 0.137,
                  "RecurringCharges": [],
                  "ProductDescription": "memcached",
                  "Duration": 31536000,
                  "CacheNodeType": "cache.m2.xlarge"
                },
                {
                  "OfferingType": "Heavy Utilization",
                  "FixedPrice": 719.0,
                  "ReservedCacheNodesOfferingId": "09eeb126-69b6-4d3f-8f94-ca3510629f53",
                  "UsagePrice": 0.0,
                  "RecurringCharges": [
                    {
                      "RecurringChargeAmount": 0.049,
                      "RecurringChargeFrequency": "Hourly"
                    }
                  ],
                  "ProductDescription": "redis",
                  "Duration": 94608000,
                  "CacheNodeType": "cache.m2.xlarge"
                },
                {
                  "OfferingType": "Heavy Utilization",
                  "FixedPrice": 4132.0,
                  "ReservedCacheNodesOfferingId": "0a516ad8-557f-4310-9dd0-2448c2ff4d62",
                  "UsagePrice": 0.0,
                  "RecurringCharges": [
                    {
                      "RecurringChargeAmount": 0.182,
                      "RecurringChargeFrequency": "Hourly"
                    }
                  ],
                  "ProductDescription": "redis",
                  "Duration": 94608000,
                  "CacheNodeType": "cache.r3.2xlarge"
                },
                {
                  "OfferingType": "Light Utilization",
                  "FixedPrice": 875.0,
                  "ReservedCacheNodesOfferingId": "0b0c1cc5-2177-4150-95d7-c67ec34dcb19",
                  "UsagePrice": 0.363,
                  "RecurringCharges": [],
                  "ProductDescription": "memcached",
                  "Duration": 94608000,
                  "CacheNodeType": "cache.c1.xlarge"
                },
                {
                  "OfferingType": "Heavy Utilization",
                  "FixedPrice": 12483.0,
                  "ReservedCacheNodesOfferingId": "0c2b139b-1cff-43d0-8fba-0c753f9b1950",
                  "UsagePrice": 0.0,
                  "RecurringCharges": [
                    {
                      "RecurringChargeAmount": 0.76,
                      "RecurringChargeFrequency": "Hourly"
                    }
                  ],
                  "ProductDescription": "memcached",
                  "Duration": 94608000,
                  "CacheNodeType": "cache.m4.10xlarge"
                },
                {
                  "OfferingType": "Heavy Utilization",
                  "FixedPrice": 1620.0,
                  "ReservedCacheNodesOfferingId": "0c52115b-38cb-47a2-8dbc-e02e40b6a13f",
                  "UsagePrice": 0.0,
                  "RecurringCharges": [
                    {
                      "RecurringChargeAmount": 0.207,
                      "RecurringChargeFrequency": "Hourly"
                    }
                  ],
                  "ProductDescription": "memcached",
                  "Duration": 31536000,
                  "CacheNodeType": "cache.c1.xlarge"
                },
                {
                  "OfferingType": "Medium Utilization",
                  "FixedPrice": 2381.0,
                  "ReservedCacheNodesOfferingId": "12fcb19c-5416-4e1d-934f-28f1e2cb8599",
                  "UsagePrice": 0.276,
                  "RecurringCharges": [],
                  "ProductDescription": "redis",
                  "Duration": 94608000,
                  "CacheNodeType": "cache.m2.4xlarge"
                },
                {
                  "OfferingType": "Heavy Utilization",
                  "FixedPrice": 616.0,
                  "ReservedCacheNodesOfferingId": "13af20ad-914d-4d8b-9763-fa2e565f3549",
                  "UsagePrice": 0.0,
                  "RecurringCharges": [
                    {
                      "RecurringChargeAmount": 0.112,
                      "RecurringChargeFrequency": "Hourly"
                    }
                  ],
                  "ProductDescription": "memcached",
                  "Duration": 31536000,
                  "CacheNodeType": "cache.m4.xlarge"
                },
                {
                  "OfferingType": "Heavy Utilization",
                  "FixedPrice": 16528.0,
                  "ReservedCacheNodesOfferingId": "14da3d3f-b526-4dbf-b09b-355578b2a576",
                  "UsagePrice": 0.0,
                  "RecurringCharges": [
                    {
                      "RecurringChargeAmount": 0.729,
                      "RecurringChargeFrequency": "Hourly"
                    }
                  ],
                  "ProductDescription": "memcached",
                  "Duration": 94608000,
                  "CacheNodeType": "cache.r3.8xlarge"
                },
                {
                  "OfferingType": "Light Utilization",
                  "FixedPrice": 140.0,
                  "ReservedCacheNodesOfferingId": "15d7018c-71fb-4717-8409-4bdcdca18da7",
                  "UsagePrice": 0.052,
                  "RecurringCharges": [],
                  "ProductDescription": "redis",
                  "Duration": 94608000,
                  "CacheNodeType": "cache.m1.medium"
                },
                {
                  "OfferingType": "Heavy Utilization",
                  "FixedPrice": 4993.0,
                  "ReservedCacheNodesOfferingId": "1ae7ec5f-a76e-49b6-822b-629b1768a13a",
                  "UsagePrice": 0.0,
                  "RecurringCharges": [
                    {
                      "RecurringChargeAmount": 0.304,
                      "RecurringChargeFrequency": "Hourly"
                    }
                  ],
                  "ProductDescription": "memcached",
                  "Duration": 94608000,
                  "CacheNodeType": "cache.m4.4xlarge"
                },
                {
                  "OfferingType": "Heavy Utilization",
                  "FixedPrice": 1772.0,
                  "ReservedCacheNodesOfferingId": "1d31242b-3925-48d1-b882-ce03204e6013",
                  "UsagePrice": 0.0,
                  "RecurringCharges": [
                    {
                      "RecurringChargeAmount": 0.25,
                      "RecurringChargeFrequency": "Hourly"
                    }
                  ],
                  "ProductDescription": "redis",
                  "Duration": 31536000,
                  "CacheNodeType": "cache.m3.2xlarge"
                },
                {
                  "OfferingType": "Medium Utilization",
                  "FixedPrice": 54.0,
                  "ReservedCacheNodesOfferingId": "1ef01f5b-94ff-433f-a530-61a56bfc8e7a",
                  "UsagePrice": 0.008,
                  "RecurringCharges": [],
                  "ProductDescription": "memcached",
                  "Duration": 31536000,
                  "CacheNodeType": "cache.t1.micro"
                }
              ]
            }
          },
```

Example from the model (`smithy.api#examples` of `DescribeReservedCacheNodesOfferings`, lines 9128-9144 of the model file, verbatim): DescribeReseredCacheNodeOfferings

```json
          {
            "title": "DescribeReseredCacheNodeOfferings",
            "documentation": "Lists available reserved cache node offerings.",
            "input": {
              "ReservedCacheNodesOfferingId": "438012d3-4052-4cc7-b2e3-8d3372e0e706",
              "CacheNodeType": "",
              "Duration": "",
              "ProductDescription": "",
              "OfferingType": "",
              "MaxRecords": 25,
              "Marker": ""
            },
            "output": {
              "Marker": "",
              "ReservedCacheNodesOfferings": []
            }
          }
```

### `DescribeServerlessCacheSnapshots`

- Returns information about serverless cache snapshots. By default, this API lists all of the customer’s serverless cache snapshots. It can also describe a single serverless cache snapshot, or the snapshots associated with a particular serverless cache. Available for Valkey, Redis OSS and Serverless Memcached only.
- HTTP: `POST /` with `Action=DescribeServerlessCacheSnapshots`
- CLI: `aws elasticache describe-serverless-cache-snapshots`
- boto3: `describe_serverless_cache_snapshots` (client `elasticache`)
- IAM actions: `elasticache:DescribeServerlessCacheSnapshots`
- Paginated: inputToken `NextToken`, outputToken `NextToken`, items `ServerlessCacheSnapshots`, pageSize `MaxResults`

Request (`DescribeServerlessCacheSnapshotsRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `ServerlessCacheName` | string | no |  | The identifier of serverless cache. If this parameter is specified, only snapshots associated with that specific serverless cache are described. Available for Valkey, Redis OSS and Serverless Memcached only. |
| `ServerlessCacheSnapshotName` | string | no |  | The identifier of the serverless cache’s snapshot. If this parameter is specified, only this snapshot is described. Available for Valkey, Redis OSS and Serverless Memcached only. |
| `SnapshotType` | string | no |  | The type of snapshot that is being described. Available for Valkey, Redis OSS and Serverless Memcached only. |
| `NextToken` | string | no |  | An optional marker returned from a prior request to support pagination of results from this operation. If this parameter is specified, the response includes only records beyond the marker, up to the value specified by max-results. Available for Valkey, Redis OSS and Serverless Memcached only. |
| `MaxResults` | integer | no |  | The maximum number of records to include in the response. If more records exist than the specified max-results value, a market is included in the response so that remaining results can be retrieved. Available for Valkey, Redis OSS and Serverless Memcached only.The default is 50. The Validation Constraints are a maximum of 50. |

Response (`DescribeServerlessCacheSnapshotsResponse`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `NextToken` | string |  | An optional marker returned from a prior request to support pagination of results from this operation. If this parameter is specified, the response includes only records beyond the marker, up to the value specified by max-results. Available for Valkey, Redis OSS and Serverless Memcached only. |
| `ServerlessCacheSnapshots` | list<[ServerlessCacheSnapshot](shapes-1.md#serverlesscachesnapshot)> |  | The serverless caches snapshots associated with a given description request. Available for Valkey, Redis OSS and Serverless Memcached only. |

Errors: [`InvalidParameterCombinationException`](shapes-1.md#invalidparametercombinationexception), [`InvalidParameterValueException`](shapes-1.md#invalidparametervalueexception), [`ServerlessCacheNotFoundFault`](shapes-1.md#serverlesscachenotfoundfault), [`ServerlessCacheSnapshotNotFoundFault`](shapes-2.md#serverlesscachesnapshotnotfoundfault)

### `DescribeServerlessCaches`

- Returns information about a specific serverless cache. If no identifier is specified, then the API returns information on all the serverless caches belonging to this Amazon Web Services account.
- HTTP: `POST /` with `Action=DescribeServerlessCaches`
- CLI: `aws elasticache describe-serverless-caches`
- boto3: `describe_serverless_caches` (client `elasticache`)
- IAM actions: `elasticache:DescribeServerlessCaches`
- Paginated: inputToken `NextToken`, outputToken `NextToken`, items `ServerlessCaches`, pageSize `MaxResults`

Request (`DescribeServerlessCachesRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `ServerlessCacheName` | string | no |  | The identifier for the serverless cache. If this parameter is specified, only information about that specific serverless cache is returned. Default: NULL |
| `MaxResults` | integer | no |  | The maximum number of records in the response. If more records exist than the specified max-records value, the next token is included in the response so that remaining results can be retrieved. The default is 50. |
| `NextToken` | string | no |  | An optional marker returned from a prior request to support pagination of results from this operation. If this parameter is specified, the response includes only records beyond the marker, up to the value specified by MaxResults. |

Response (`DescribeServerlessCachesResponse`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `NextToken` | string |  | An optional marker returned from a prior request to support pagination of results from this operation. If this parameter is specified, the response includes only records beyond the marker, up to the value specified by MaxResults. |
| `ServerlessCaches` | list<[ServerlessCache](shapes-2.md#serverlesscache)> |  | The serverless caches associated with a given description request. |

Errors: [`InvalidParameterCombinationException`](shapes-1.md#invalidparametercombinationexception), [`InvalidParameterValueException`](shapes-1.md#invalidparametervalueexception), [`ServerlessCacheNotFoundFault`](shapes-1.md#serverlesscachenotfoundfault)

### `DescribeServiceUpdates`

- Returns details of the service updates
- HTTP: `POST /` with `Action=DescribeServiceUpdates`
- CLI: `aws elasticache describe-service-updates`
- boto3: `describe_service_updates` (client `elasticache`)
- IAM actions: `elasticache:DescribeServiceUpdates`
- Paginated: inputToken `Marker`, outputToken `Marker`, items `ServiceUpdates`, pageSize `MaxRecords`

Request (`DescribeServiceUpdatesMessage`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `ServiceUpdateName` | string | no |  | The unique ID of the service update |
| `ServiceUpdateStatus` | list<[ServiceUpdateStatus](shapes-2.md#serviceupdatestatus)> | no | length 0..3 | The status of the service update |
| `MaxRecords` | integer | no |  | The maximum number of records to include in the response |
| `Marker` | string | no |  | An optional marker returned from a prior request. Use this marker for pagination of results from this operation. If this parameter is specified, the response includes only records beyond the marker, up to the value specified by `MaxRecords`. |

Response (`ServiceUpdatesMessage`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `Marker` | string |  | An optional marker returned from a prior request. Use this marker for pagination of results from this operation. If this parameter is specified, the response includes only records beyond the marker, up to the value specified by `MaxRecords`. |
| `ServiceUpdates` | list<[ServiceUpdate](shapes-2.md#serviceupdate)> |  | A list of service updates |

Errors: [`InvalidParameterCombinationException`](shapes-1.md#invalidparametercombinationexception), [`InvalidParameterValueException`](shapes-1.md#invalidparametervalueexception), [`ServiceUpdateNotFoundFault`](shapes-2.md#serviceupdatenotfoundfault)

### `DescribeSnapshots`

- Returns information about cluster or replication group snapshots. By default, `DescribeSnapshots` lists all of your snapshots; it can optionally describe a single snapshot, or just the snapshots associated with a particular cache cluster.<br>Note:<br>This operation is valid for Valkey or Redis OSS only.
- HTTP: `POST /` with `Action=DescribeSnapshots`
- CLI: `aws elasticache describe-snapshots`
- boto3: `describe_snapshots` (client `elasticache`)
- IAM actions: `elasticache:DescribeSnapshots`
- Paginated: inputToken `Marker`, outputToken `Marker`, items `Snapshots`, pageSize `MaxRecords`

Request (`DescribeSnapshotsMessage`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `ReplicationGroupId` | string | no |  | A user-supplied replication group identifier. If this parameter is specified, only snapshots associated with that specific replication group are described. |
| `CacheClusterId` | string | no |  | A user-supplied cluster identifier. If this parameter is specified, only snapshots associated with that specific cluster are described. |
| `SnapshotName` | string | no |  | A user-supplied name of the snapshot. If this parameter is specified, only this snapshot are described. |
| `SnapshotSource` | string | no |  | If set to `system`, the output shows snapshots that were automatically created by ElastiCache. If set to `user` the output shows snapshots that were manually created. If omitted, the output shows both automatically and manually created snapshots. |
| `Marker` | string | no |  | An optional marker returned from a prior request. Use this marker for pagination of results from this operation. If this parameter is specified, the response includes only records beyond the marker, up to the value specified by `MaxRecords`. |
| `MaxRecords` | integer | no |  | The maximum number of records to include in the response. If more records exist than the specified `MaxRecords` value, a marker is included in the response so that the remaining results can be retrieved.<br>Default: 50<br>Constraints: minimum 20; maximum 50. |
| `ShowNodeGroupConfig` | boolean | no |  | A Boolean value which if true, the node group (shard) configuration is included in the snapshot description. |

Response (`DescribeSnapshotsListMessage`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `Marker` | string |  | An optional marker returned from a prior request. Use this marker for pagination of results from this operation. If this parameter is specified, the response includes only records beyond the marker, up to the value specified by `MaxRecords`. |
| `Snapshots` | list<[Snapshot](shapes-2.md#snapshot)> |  | A list of snapshots. Each item in the list contains detailed information about one snapshot. |

Errors: [`CacheClusterNotFoundFault`](shapes-1.md#cacheclusternotfoundfault), [`InvalidParameterCombinationException`](shapes-1.md#invalidparametercombinationexception), [`InvalidParameterValueException`](shapes-1.md#invalidparametervalueexception), [`SnapshotNotFoundFault`](shapes-2.md#snapshotnotfoundfault)

Example from the model (`smithy.api#examples` of `DescribeSnapshots`, lines 9456-9495 of the model file, verbatim): DescribeSnapshots

```json
          {
            "title": "DescribeSnapshots",
            "documentation": "Returns information about the snapshot mysnapshot. By default.",
            "input": {
              "SnapshotName": "snapshot-20161212"
            },
            "output": {
              "Marker": "",
              "Snapshots": [
                {
                  "Engine": "redis",
                  "CacheParameterGroupName": "default.redis3.2",
                  "VpcId": "vpc-91280df6",
                  "CacheClusterId": "my-redis5",
                  "SnapshotRetentionLimit": 7,
                  "NumCacheNodes": 1,
                  "SnapshotName": "snapshot-20161212",
                  "CacheClusterCreateTime": "2016-12-21T22:27:12.543Z",
                  "AutoMinorVersionUpgrade": true,
                  "PreferredAvailabilityZone": "us-east-1c",
                  "SnapshotStatus": "available",
                  "SnapshotSource": "manual",
                  "SnapshotWindow": "10:00-11:00",
                  "EngineVersion": "3.2.4",
                  "NodeSnapshots": [
                    {
                      "CacheSize": "3 MB",
                      "SnapshotCreateTime": "2016-12-21T22:30:26Z",
                      "CacheNodeId": "0001",
                      "CacheNodeCreateTime": "2016-12-21T22:27:12.543Z"
                    }
                  ],
                  "CacheSubnetGroupName": "default",
                  "Port": 6379,
                  "PreferredMaintenanceWindow": "fri:05:30-fri:06:30",
                  "CacheNodeType": "cache.m3.large"
                }
              ]
            }
          }
```

### `DescribeUpdateActions`

- Returns details of the update actions
- HTTP: `POST /` with `Action=DescribeUpdateActions`
- CLI: `aws elasticache describe-update-actions`
- boto3: `describe_update_actions` (client `elasticache`)
- IAM actions: `elasticache:DescribeUpdateActions`
- Paginated: inputToken `Marker`, outputToken `Marker`, items `UpdateActions`, pageSize `MaxRecords`

Request (`DescribeUpdateActionsMessage`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `ServiceUpdateName` | string | no |  | The unique ID of the service update |
| `ReplicationGroupIds` | list<string> | no | length 0..20 | The replication group IDs |
| `CacheClusterIds` | list<string> | no | length 0..20 | The cache cluster IDs |
| `Engine` | string | no |  | The Elasticache engine to which the update applies. Either Valkey, Redis OSS or Memcached. |
| `ServiceUpdateStatus` | list<[ServiceUpdateStatus](shapes-2.md#serviceupdatestatus)> | no | length 0..3 | The status of the service update |
| `ServiceUpdateTimeRange` | [TimeRangeFilter](shapes-2.md#timerangefilter) | no |  | The range of time specified to search for service updates that are in available status |
| `UpdateActionStatus` | list<[UpdateActionStatus](shapes-2.md#updateactionstatus)> | no | length 0..9 | The status of the update action. |
| `ShowNodeLevelUpdateStatus` | boolean | no |  | Dictates whether to include node level update status in the response |
| `MaxRecords` | integer | no |  | The maximum number of records to include in the response |
| `Marker` | string | no |  | An optional marker returned from a prior request. Use this marker for pagination of results from this operation. If this parameter is specified, the response includes only records beyond the marker, up to the value specified by `MaxRecords`. |

Response (`UpdateActionsMessage`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `Marker` | string |  | An optional marker returned from a prior request. Use this marker for pagination of results from this operation. If this parameter is specified, the response includes only records beyond the marker, up to the value specified by `MaxRecords`. |
| `UpdateActions` | list<[UpdateAction](shapes-2.md#updateaction)> |  | Returns a list of update actions |

Errors: [`InvalidParameterCombinationException`](shapes-1.md#invalidparametercombinationexception), [`InvalidParameterValueException`](shapes-1.md#invalidparametervalueexception)

## Notes

- Source: https://github.com/aws/api-models-aws/blob/5f67801665323ce243c208079783ed895324e99a/models/elasticache/service/2015-02-02/elasticache-2015-02-02.json (api-models-aws commit `5f67801665323ce243c208079783ed895324e99a`, 2026-11-30). Generated from the Smithy JSON AST; descriptions are the model's `smithy.api#documentation` converted from HTML (paragraphs and list items joined with `<br>`).
- Source: https://docs.aws.amazon.com/service-authorization/latest/reference/list_elasticache.html (Service Authorization Reference, retrieved 2026-12-01 as the Markdown twin https://docs.aws.amazon.com/service-authorization/latest/reference/full.md; CC BY-SA 4.0). IAM actions are the "IAM action" entries of the operation in the section "API operations defined by ..."; "not listed" means the documentation does not map the operation.
- Source: https://github.com/boto/botocore/blob/ba3471b9469e977642d72aea8df476b4dd26b2d1/botocore/data/elasticache/2015-02-02/service-2.json (botocore 1.44.15: tag object `5fcd9d76a0711fdd02f93b0a402971921fdc2d9d`, commit `ba3471b9469e977642d72aea8df476b4dd26b2d1`; Apache-2.0). boto3 method names are botocore's `xform_name(operation, "_")` for operations present in that file.
- Not published: none for this service. The Service Authorization Reference JSON is used only for a local cross-check (it states no license); it maps no operation that the documentation leaves unmapped.
- Source: https://docs.aws.amazon.com/cli/latest/reference/elasticache/index.html (AWS CLI v2 command reference 2.42.7, retrieved 2026-12-01). CLI commands are shown only when the reference lists them.

## Related

- [README](README.md)
