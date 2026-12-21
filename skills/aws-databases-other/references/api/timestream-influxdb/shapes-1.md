---
source: https://github.com/aws/api-models-aws/blob/5f67801665323ce243c208079783ed895324e99a/models/timestream-influxdb/service/2023-01-27/timestream-influxdb-2023-01-27.json
---

# Timestream InfluxDB data types (timestream-influxdb)

## Signature / Usage

Structures, unions, enums and errors referenced by the operations of `timestream-influxdb`.

Snippet taken from https://github.com/aws/api-models-aws/blob/5f67801665323ce243c208079783ed895324e99a/models/timestream-influxdb/service/2023-01-27/timestream-influxdb-2023-01-27.json#L1017-L1027 (shape `ClusterDeploymentType`, lines 1017-1027 of the model file, verbatim):

```json
    "com.amazonaws.timestreaminfluxdb#ClusterDeploymentType": {
      "type": "enum",
      "members": {
        "MULTI_NODE_READ_REPLICAS": {
          "target": "smithy.api#Unit",
          "traits": {
            "smithy.api#enumValue": "MULTI_NODE_READ_REPLICAS"
          }
        }
      }
    },
```

## Options / Props

### AccessDeniedException

- Kind: structure (error, client, HTTP 403)
- You do not have sufficient access to perform this action.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `message` | string | yes |  |  |

### AutomatedDbBackupType

- Kind: enum

| Value | Description |
|---|---|
| `HOURLY` |  |
| `DAILY` |  |
| `WEEKLY` |  |
| `MONTHLY` |  |
| `CUSTOM_SCHEDULE` |  |
| `CONTINUOUS` |  |

### ClusterConfiguration

- Kind: structure
- Configuration for node modes in the DbCluster.<br>Deprecated. Use deploymentConfiguration to define the cluster topology instead.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `ingestQueryInstances` | integer | no |  | The number of instances in the DbCluster which can both ingest and query. |
| `queryOnlyInstances` | integer | no |  | The number of instances in the DbCluster which can only query. |
| `dedicatedCompactor` | boolean | no |  | Indicates if the compactor instance is a standalone instance or not. |

### ClusterDeploymentType

- Kind: enum

| Value | Description |
|---|---|
| `MULTI_NODE_READ_REPLICAS` |  |

### ClusterStatus

- Kind: enum

| Value | Description |
|---|---|
| `CREATING` |  |
| `UPDATING` |  |
| `DELETING` |  |
| `AVAILABLE` |  |
| `FAILED` |  |
| `DELETED` |  |
| `MAINTENANCE` |  |
| `UPDATING_INSTANCE_TYPE` |  |
| `REBOOTING` |  |
| `REBOOT_FAILED` |  |
| `PARTIALLY_AVAILABLE` |  |
| `RESTORING` |  |
| `RESTORE_FAILED` |  |

### ConflictException

- Kind: structure (error, client, HTTP 409)
- The request conflicts with an existing resource in Timestream for InfluxDB.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `message` | string | yes |  |  |
| `resourceId` | string | yes |  | The identifier for the Timestream for InfluxDB resource associated with the request. |
| `resourceType` | string | yes |  | The type of Timestream for InfluxDB resource associated with the request. |

### DataFusionRuntimeType

- Kind: enum

| Value | Description |
|---|---|
| `multi-thread` |  |
| `multi-thread-alt` |  |

### DbBackupConfiguration

- Kind: structure
- Specifies the configuration for an automated backup schedule.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `type` | [AutomatedDbBackupType](shapes-1.md#automateddbbackuptype) | yes |  | The type of automated backup schedule. Valid values are HOURLY, DAILY, WEEKLY, MONTHLY, CUSTOM_SCHEDULE, and CONTINUOUS. |
| `retentionDays` | integer | yes | range 1..365 | The number of days to retain automated backups. Valid values are 1 to 365. |
| `enabled` | boolean | yes |  | Specifies whether this backup configuration is enabled. |
| `customSchedule` | string | no | length 9..256; pattern `^cron\(\S+ \S+ \S+ \S+ \S+ \S+\)$` | A custom cron schedule expression for the backup. Required when type is CUSTOM_SCHEDULE. |

### DbBackupConfigurationOutput

- Kind: structure
- Contains the configuration and status for an automated backup schedule.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `type` | [AutomatedDbBackupType](shapes-1.md#automateddbbackuptype) | yes |  | The type of automated backup schedule. |
| `retentionDays` | integer | yes | range 1..365 | The number of days automated backups are retained. |
| `enabled` | boolean | yes |  | Indicates whether this backup configuration is enabled. |
| `customSchedule` | string | no | length 9..256; pattern `^cron\(\S+ \S+ \S+ \S+ \S+ \S+\)$` | The custom cron schedule expression for the backup, if applicable. |
| `nextAutomatedBackupTime` | timestamp | no |  | The next scheduled time for an automated backup to be taken. |

### DbBackupStatus

- Kind: enum

| Value | Description |
|---|---|
| `IN_PROGRESS` |  |
| `COMPLETED` |  |
| `FAILED` |  |
| `DELETING` |  |
| `DELETED` |  |

### DbBackupSummary

- Kind: structure
- Contains a summary of a Timestream for InfluxDB backup.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `id` | string | yes | length 3..64; pattern `^[a-zA-Z0-9]+$` | Service-generated unique identifier of the backup. |
| `name` | string | no | length 3..40; pattern `^[a-zA-Z][a-zA-Z0-9]*(-[a-zA-Z0-9]+)*$` | The customer-provided name of the backup. |
| `arn` | string | yes | length 1..1011; pattern `^arn:aws[a-z\-]*:timestream\-influxdb:[a-z0-9\-]+:[0-9]{12}:(db\-instance\|db\-cluster\|db\-parameter\-group\|db\-backup)/[a-zA-Z0-9]{3,64}$` | The Amazon Resource Name (ARN) of the backup. |
| `status` | [DbBackupStatus](shapes-1.md#dbbackupstatus) | no |  | The status of the backup. Valid values are IN_PROGRESS, COMPLETED, FAILED, DELETING, and DELETED. |
| `createdAt` | timestamp | no |  | The time when the backup was created. |
| `expiresAfter` | string | no | pattern `^\d{4}-\d{2}-\d{2}$` | The date after which the backup will be automatically deleted. |
| `dbResourceId` | string | no | length 3..64; pattern `^[a-zA-Z0-9]+$` | The identifier of the DB resource that the backup was created from. |
| `type` | [DbBackupType](shapes-1.md#dbbackuptype) | no |  | The type of backup. Valid values are HOURLY, DAILY, WEEKLY, MONTHLY, CUSTOM_SCHEDULE, ON_DEMAND, and CONTINUOUS. |
| `engineType` | [EngineType](shapes-1.md#enginetype) | no |  | The engine type of the resource that the backup was created from. |
| `deploymentType` | [ResourceDeploymentType](shapes-1.md#resourcedeploymenttype) | no |  | The deployment type of the resource that the backup was created from. |
| `kmsKeyId` | string | no | length 1..2048; pattern `^[a-zA-Z0-9:/_\-]+$` | The Amazon Web Services KMS key ARN used for encryption of the resource at the time of backup. |

### DbBackupType

- Kind: enum

| Value | Description |
|---|---|
| `HOURLY` |  |
| `DAILY` |  |
| `WEEKLY` |  |
| `MONTHLY` |  |
| `CUSTOM_SCHEDULE` |  |
| `ON_DEMAND` |  |
| `CONTINUOUS` |  |

### DbClusterSummary

- Kind: structure
- Describes a summary of a Timestream for InfluxDB cluster.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `id` | string | yes | length 3..64; pattern `^[a-zA-Z0-9]+$` | Service-generated unique identifier of the DB cluster to retrieve. |
| `name` | string | yes | length 3..40; pattern `^[a-zA-z][a-zA-Z0-9]*(-[a-zA-Z0-9]+)*$` | Customer supplied name of the Timestream for InfluxDB cluster. |
| `arn` | string | yes | length 1..1011; pattern `^arn:aws[a-z\-]*:timestream\-influxdb:[a-z0-9\-]+:[0-9]{12}:(db\-instance\|db\-cluster\|db\-parameter\-group\|db\-backup)/[a-zA-Z0-9]{3,64}$` | The Amazon Resource Name (ARN) of the DB cluster. |
| `status` | [ClusterStatus](shapes-1.md#clusterstatus) | no |  | The status of the DB cluster. |
| `endpoint` | string | no |  | The endpoint used to connect to the Timestream for InfluxDB cluster for write and read operations. |
| `readerEndpoint` | string | no |  | The endpoint used to connect to the Timestream for InfluxDB cluster for read-only operations. |
| `port` | integer | no | range 1024..65535 | The port number on which InfluxDB accepts connections. |
| `deploymentType` | [ClusterDeploymentType](shapes-1.md#clusterdeploymenttype) | no |  | Deployment type of the DB cluster |
| `dbInstanceType` | [DbInstanceType](shapes-1.md#dbinstancetype) | no |  | The Timestream for InfluxDB DB instance type that InfluxDB runs on. |
| `networkType` | [NetworkType](shapes-1.md#networktype) | no |  | Specifies whether the network type of the Timestream for InfluxDB Cluster is IPv4, which can communicate over IPv4 protocol only, or DUAL, which can communicate over both IPv4 and IPv6 protocols. |
| `dbStorageType` | [DbStorageType](shapes-1.md#dbstoragetype) | no |  | The Timestream for InfluxDB DB storage type that InfluxDB stores data on. |
| `allocatedStorage` | integer | no | range 20..15360 | The amount of storage allocated for your DB storage type (in gibibytes). |
| `engineType` | [EngineType](shapes-1.md#enginetype) | no |  | The engine type of your DB cluster. |

### DbInstanceForClusterSummary

- Kind: structure
- Contains a summary of a DB instance belonging to a DB cluster.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `id` | string | yes | length 3..64; pattern `^[a-zA-Z0-9]+$` | The service-generated unique identifier of the DB instance. |
| `name` | string | yes | length 3..40; pattern `^[a-zA-Z][a-zA-Z0-9]*(-[a-zA-Z0-9]+)*$` | A service-generated name for the DB instance based on the customer-supplied name for the DB cluster. |
| `arn` | string | yes | length 1..1011; pattern `^arn:aws[a-z\-]*:timestream\-influxdb:[a-z0-9\-]+:[0-9]{12}:(db\-instance\|db\-cluster\|db\-parameter\-group\|db\-backup)/[a-zA-Z0-9]{3,64}$` | The Amazon Resource Name (ARN) of the DB instance. |
| `status` | [Status](shapes-1.md#status) | no |  | The status of the DB instance. |
| `endpoint` | string | no |  | The endpoint used to connect to InfluxDB. The default InfluxDB port is 8086. |
| `port` | integer | no | range 1024..65535 | The port number on which InfluxDB accepts connections. |
| `networkType` | [NetworkType](shapes-1.md#networktype) | no |  | Specifies whether the network type of the Timestream for InfluxDB instance is IPv4, which can communicate over IPv4 protocol only, or DUAL, which can communicate over both IPv4 and IPv6 protocols. |
| `dbInstanceType` | [DbInstanceType](shapes-1.md#dbinstancetype) | no |  | The Timestream for InfluxDB instance type to run InfluxDB on. |
| `dbStorageType` | [DbStorageType](shapes-1.md#dbstoragetype) | no |  | The storage type for your DB instance. |
| `allocatedStorage` | integer | no | range 20..15360 | The amount of storage allocated for your DB storage type in GiB (gibibytes). |
| `deploymentType` | [DeploymentType](shapes-1.md#deploymenttype) | no |  | Specifies the deployment type if applicable. |
| `instanceMode` | [InstanceMode](shapes-1.md#instancemode) | no |  | Specifies the DB instance's role in the cluster. |
| `instanceModes` | list<[InstanceMode](shapes-1.md#instancemode)> | no | length 1..4 | Specifies the DB instance's roles in the cluster. |

### DbInstanceSummary

- Kind: structure
- Contains a summary of a DB instance.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `id` | string | yes | length 3..64; pattern `^[a-zA-Z0-9]+$` | The service-generated unique identifier of the DB instance. |
| `name` | string | yes | length 3..40; pattern `^[a-zA-Z][a-zA-Z0-9]*(-[a-zA-Z0-9]+)*$` | This customer-supplied name uniquely identifies the DB instance when interacting with the Amazon Timestream for InfluxDB API and CLI commands. |
| `arn` | string | yes | length 1..1011; pattern `^arn:aws[a-z\-]*:timestream\-influxdb:[a-z0-9\-]+:[0-9]{12}:(db\-instance\|db\-cluster\|db\-parameter\-group\|db\-backup)/[a-zA-Z0-9]{3,64}$` | The Amazon Resource Name (ARN) of the DB instance. |
| `status` | [Status](shapes-1.md#status) | no |  | The status of the DB instance. |
| `endpoint` | string | no |  | The endpoint used to connect to InfluxDB. The default InfluxDB port is 8086. |
| `port` | integer | no | range 1024..65535 | The port number on which InfluxDB accepts connections. |
| `networkType` | [NetworkType](shapes-1.md#networktype) | no |  | Specifies whether the networkType of the Timestream for InfluxDB instance is IPV4, which can communicate over IPv4 protocol only, or DUAL, which can communicate over both IPv4 and IPv6 protocols. |
| `dbInstanceType` | [DbInstanceType](shapes-1.md#dbinstancetype) | no |  | The Timestream for InfluxDB instance type to run InfluxDB on. |
| `dbStorageType` | [DbStorageType](shapes-1.md#dbstoragetype) | no |  | The storage type for your DB instance. |
| `allocatedStorage` | integer | no | range 20..15360 | The amount of storage to allocate for your DbStorageType in GiB (gibibytes). |
| `deploymentType` | [DeploymentType](shapes-1.md#deploymenttype) | no |  | Single-Instance or with a MultiAZ Standby for High availability. |

### DbInstanceType

- Kind: enum

| Value | Description |
|---|---|
| `db.influx.medium` |  |
| `db.influx.large` |  |
| `db.influx.xlarge` |  |
| `db.influx.2xlarge` |  |
| `db.influx.4xlarge` |  |
| `db.influx.8xlarge` |  |
| `db.influx.12xlarge` |  |
| `db.influx.16xlarge` |  |
| `db.influx.24xlarge` |  |

### DbParameterGroupSummary

- Kind: structure
- Contains a summary of a DB parameter group.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `id` | string | yes | length 3..64; pattern `^[a-zA-Z0-9]+$` | A service-generated unique identifier. |
| `name` | string | yes | length 3..64; pattern `^[a-zA-Z][a-zA-Z0-9]*(-[a-zA-Z0-9]+)*$` | This customer-supplied name uniquely identifies the parameter group. |
| `arn` | string | yes | length 1..1011; pattern `^arn:aws[a-z\-]*:timestream\-influxdb:[a-z0-9\-]+:[0-9]{12}:(db\-instance\|db\-cluster\|db\-parameter\-group\|db\-backup)/[a-zA-Z0-9]{3,64}$` | The Amazon Resource Name (ARN) of the DB parameter group. |
| `description` | string | no |  | A description of the DB parameter group. |

### DbStorageType

- Kind: enum

| Value | Description |
|---|---|
| `InfluxIOIncludedT1` |  |
| `InfluxIOIncludedT2` |  |
| `InfluxIOIncludedT3` |  |

### DeploymentConfiguration

- Kind: union
- Defines the compute topology of a Timestream for InfluxDB cluster as a set of node groups for a specific database engine. For InfluxDB 3 Enterprise, use the InfluxDBv3Enterprise member to allocate compute per function: ingest, query, compaction, and processing.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `InfluxDBv3Enterprise` | [InfluxDBv3EnterpriseDeploymentConfiguration](shapes-1.md#influxdbv3enterprisedeploymentconfiguration) | no |  | The deployment configuration for an InfluxDB 3 Enterprise cluster. |

### DeploymentType

- Kind: enum

| Value | Description |
|---|---|
| `SINGLE_AZ` |  |
| `WITH_MULTIAZ_STANDBY` |  |

### Duration

- Kind: structure
- Duration for InfluxDB parameters in Timestream for InfluxDB.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `durationType` | [DurationType](shapes-1.md#durationtype) | yes |  | The type of duration for InfluxDB parameters. |
| `value` | long | yes | range 0.. | The value of duration for InfluxDB parameters. |

### DurationType

- Kind: enum

| Value | Description |
|---|---|
| `hours` |  |
| `minutes` |  |
| `seconds` |  |
| `milliseconds` |  |
| `days` |  |

### EngineType

- Kind: enum

| Value | Description |
|---|---|
| `INFLUXDB_V2` |  |
| `INFLUXDB_V3_CORE` |  |
| `INFLUXDB_V3_ENTERPRISE` |  |

### FailoverMode

- Kind: enum

| Value | Description |
|---|---|
| `AUTOMATIC` |  |
| `NO_FAILOVER` |  |

### InfluxDBv2Parameters

- Kind: structure
- All the customer-modifiable InfluxDB v2 parameters in Timestream for InfluxDB.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `fluxLogEnabled` | boolean | no |  | Include option to show detailed logs for Flux queries.<br>Default: false |
| `logLevel` | [LogLevel](shapes-1.md#loglevel) | no |  | Log output level. InfluxDB outputs log entries with severity levels greater than or equal to the level specified.<br>Default: info |
| `noTasks` | boolean | no |  | Disable the task scheduler. If problematic tasks prevent InfluxDB from starting, use this option to start InfluxDB without scheduling or executing tasks.<br>Default: false |
| `queryConcurrency` | integer | no | range 0..256 | Number of queries allowed to execute concurrently. Setting to 0 allows an unlimited number of concurrent queries.<br>Default: 0 |
| `queryQueueSize` | integer | no | range 0..256 | Maximum number of queries allowed in execution queue. When queue limit is reached, new queries are rejected. Setting to 0 allows an unlimited number of queries in the queue.<br>Default: 0 |
| `tracingType` | [TracingType](shapes-1.md#tracingtype) | no |  | Enable tracing in InfluxDB and specifies the tracing type. Tracing is disabled by default. |
| `metricsDisabled` | boolean | no |  | Disable the HTTP /metrics endpoint which exposes [internal InfluxDB metrics](https://docs.influxdata.com/influxdb/v2/reference/internals/metrics/).<br>Default: false |
| `httpIdleTimeout` | [Duration](shapes-1.md#duration) | no |  | Maximum duration the server should keep established connections alive while waiting for new requests. Set to 0 for no timeout.<br>Default: 3 minutes |
| `httpReadHeaderTimeout` | [Duration](shapes-1.md#duration) | no |  | Maximum duration the server should try to read HTTP headers for new requests. Set to 0 for no timeout.<br>Default: 10 seconds |
| `httpReadTimeout` | [Duration](shapes-1.md#duration) | no |  | Maximum duration the server should try to read the entirety of new requests. Set to 0 for no timeout.<br>Default: 0 |
| `httpWriteTimeout` | [Duration](shapes-1.md#duration) | no |  | Maximum duration the server should spend processing and responding to write requests. Set to 0 for no timeout.<br>Default: 0 |
| `influxqlMaxSelectBuckets` | long | no | range 0..1000000000000 | Maximum number of group by time buckets a SELECT statement can create. 0 allows an unlimited number of buckets.<br>Default: 0 |
| `influxqlMaxSelectPoint` | long | no | range 0..1000000000000 | Maximum number of points a SELECT statement can process. 0 allows an unlimited number of points. InfluxDB checks the point count every second (so queries exceeding the maximum aren’t immediately aborted).<br>Default: 0 |
| `influxqlMaxSelectSeries` | long | no | range 0..1000000000000 | Maximum number of series a SELECT statement can return. 0 allows an unlimited number of series.<br>Default: 0 |
| `pprofDisabled` | boolean | no |  | Disable the /debug/pprof HTTP endpoint. This endpoint provides runtime profiling data and can be helpful when debugging.<br>Default: true |
| `queryInitialMemoryBytes` | long | no | range 0..1000000000000 | Initial bytes of memory allocated for a query.<br>Default: 0 |
| `queryMaxMemoryBytes` | long | no | range 0..1000000000000 | Maximum total bytes of memory allowed for all running queries. When this limit is reached, new queries are rejected. Setting to 0 allows unlimited memory usage.<br>Default: 0 |
| `queryMemoryBytes` | long | no | range 0..1000000000000 | Maximum bytes of memory allowed for a single query. Must be greater or equal to queryInitialMemoryBytes.<br>Default: 0 |
| `sessionLength` | integer | no | range 1..2880 | Specifies the Time to Live (TTL) in minutes for newly created user sessions.<br>Default: 60 |
| `sessionRenewDisabled` | boolean | no |  | Disables automatically extending a user’s session TTL on each request. By default, every request sets the session’s expiration time to five minutes from now. When disabled, sessions expire after the specified [session length](https://docs.influxdata.com/influxdb/v2/reference/config-options/#session-length) and the user is redirected to the login page, even if recently active.<br>Default: false |
| `storageCacheMaxMemorySize` | long | no | range 0..1000000000000 | Maximum size (in bytes) a shard’s cache can reach before it starts rejecting writes. Must be greater than storageCacheSnapShotMemorySize and lower than instance’s total memory capacity. We recommend setting it to below 15% of the total memory capacity.<br>Default: 1073741824 |
| `storageCacheSnapshotMemorySize` | long | no | range 0..1000000000000 | Size (in bytes) at which the storage engine will snapshot the cache and write it to a TSM file to make more memory available. Must not be greater than storageCacheMaxMemorySize.<br>Default: 26214400 |
| `storageCacheSnapshotWriteColdDuration` | [Duration](shapes-1.md#duration) | no |  | Duration at which the storage engine will snapshot the cache and write it to a new TSM file if the shard hasn’t received writes or deletes.<br>Default: 10 minutes |
| `storageCompactFullWriteColdDuration` | [Duration](shapes-1.md#duration) | no |  | Duration at which the storage engine will compact all TSM files in a shard if it hasn't received writes or deletes.<br>Default: 4 hours |
| `storageCompactThroughputBurst` | long | no | range 0..1000000000000 | Rate limit (in bytes per second) that TSM compactions can write to disk.<br>Default: 50331648 |
| `storageMaxConcurrentCompactions` | integer | no | range 0..64 | Maximum number of full and level compactions that can run concurrently. A value of 0 results in 50% of runtime.GOMAXPROCS(0) used at runtime. Any number greater than zero limits compactions to that value. This setting does not apply to cache snapshotting.<br>Default: 0 |
| `storageMaxIndexLogFileSize` | long | no | range 0..1000000000000 | Size (in bytes) at which an index write-ahead log (WAL) file will compact into an index file. Lower sizes will cause log files to be compacted more quickly and result in lower heap usage at the expense of write throughput.<br>Default: 1048576 |
| `storageNoValidateFieldSize` | boolean | no |  | Skip field size validation on incoming write requests.<br>Default: false |
| `storageRetentionCheckInterval` | [Duration](shapes-1.md#duration) | no |  | Interval of retention policy enforcement checks. Must be greater than 0.<br>Default: 30 minutes |
| `storageSeriesFileMaxConcurrentSnapshotCompactions` | integer | no | range 0..64 | Maximum number of snapshot compactions that can run concurrently across all series partitions in a database.<br>Default: 0 |
| `storageSeriesIdSetCacheSize` | long | no | range 0..1000000000000 | Size of the internal cache used in the TSI index to store previously calculated series results. Cached results are returned quickly rather than needing to be recalculated when a subsequent query with the same tag key/value predicate is executed. Setting this value to 0 will disable the cache and may decrease query performance.<br>Default: 100 |
| `storageWalMaxConcurrentWrites` | integer | no | range 0..256 | Maximum number writes to the WAL directory to attempt at the same time. Setting this value to 0 results in number of processing units available x2.<br>Default: 0 |
| `storageWalMaxWriteDelay` | [Duration](shapes-1.md#duration) | no |  | Maximum amount of time a write request to the WAL directory will wait when the [maximum number of concurrent active writes to the WAL directory has been met](https://docs.influxdata.com/influxdb/v2/reference/config-options/#storage-wal-max-concurrent-writes). Set to 0 to disable the timeout.<br>Default: 10 minutes |
| `uiDisabled` | boolean | no |  | Disable the InfluxDB user interface (UI). The UI is enabled by default.<br>Default: false |

### InfluxDBv3CoreParameters

- Kind: structure
- All the customer-modifiable InfluxDB v3 Core parameters in Timestream for InfluxDB.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `queryFileLimit` | integer | no | range 0..1024 | Limits the number of Parquet files a query can access. If a query attempts to read more than this limit, InfluxDB 3 returns an error.<br>Default: 432 |
| `queryLogSize` | integer | no | range 1..10000 | Defines the size of the query log. Up to this many queries remain in the log before older queries are evicted to make room for new ones.<br>Default: 1000 |
| `logFilter` | string | no | length 0..1024 | Sets the filter directive for logs. |
| `logFormat` | [LogFormats](shapes-1.md#logformats) | no |  | Defines the message format for logs.<br>Default: full |
| `dataFusionNumThreads` | integer | no | range 1..2048 | Sets the maximum number of DataFusion runtime threads to use. |
| `dataFusionRuntimeType` | [DataFusionRuntimeType](shapes-1.md#datafusionruntimetype) | no |  | Specifies the DataFusion tokio runtime type.<br>Default: multi-thread |
| `dataFusionRuntimeDisableLifoSlot` | boolean | no |  | Disables the LIFO slot of the DataFusion runtime. |
| `dataFusionRuntimeEventInterval` | integer | no | range 1..128 | Sets the number of scheduler ticks after which the scheduler of the DataFusion tokio runtime polls for external events–for example: timers, I/O. |
| `dataFusionRuntimeGlobalQueueInterval` | integer | no | range 1..128 | Sets the number of scheduler ticks after which the scheduler of the DataFusion runtime polls the global task queue. |
| `dataFusionRuntimeMaxBlockingThreads` | integer | no | range 1..1024 | Specifies the limit for additional threads spawned by the DataFusion runtime. |
| `dataFusionRuntimeMaxIoEventsPerTick` | integer | no | range 1..4096 | Configures the maximum number of events processed per tick by the tokio DataFusion runtime. |
| `dataFusionRuntimeThreadKeepAlive` | [Duration](shapes-1.md#duration) | no |  | Sets a custom timeout for a thread in the blocking pool of the tokio DataFusion runtime. |
| `dataFusionRuntimeThreadPriority` | integer | no | range -20..19 | Sets the thread priority for tokio DataFusion runtime workers.<br>Default: 10 |
| `dataFusionMaxParquetFanout` | integer | no | range 1..1000000 | When multiple parquet files are required in a sorted way (deduplication for example), specifies the maximum fanout.<br>Default: 1000 |
| `dataFusionUseCachedParquetLoader` | boolean | no |  | Uses a cached parquet loader when reading parquet files from the object store. |
| `dataFusionConfig` | string | no | pattern `^[a-zA-Z0-9_.]+:[^,\s]+(?:,[a-zA-Z0-9_.]+:[^,\s]+)*$` | Provides custom configuration to DataFusion as a comma-separated list of key:value pairs. |
| `maxHttpRequestSize` | long | no | range 1024..16777216 | Specifies the maximum size of HTTP requests.<br>Default: 10485760 |
| `forceSnapshotMemThreshold` | [PercentOrAbsoluteLong](shapes-1.md#percentorabsolutelong) | no |  | Specifies the threshold for the internal memory buffer. Supports either a percentage (portion of available memory) or absolute value in MB–for example: 70% or 100<br>Default: 70% |
| `walSnapshotSize` | integer | no | range 1..10000 | Defines the number of WAL files to attempt to remove in a snapshot. This, multiplied by the interval, determines how often snapshots are taken.<br>Default: 600 |
| `walMaxWriteBufferSize` | integer | no | range 1..1000000 | Specifies the maximum number of write requests that can be buffered before a flush must be executed and succeed.<br>Default: 100000 |
| `snapshottedWalFilesToKeep` | integer | no | range 0..10000 | Specifies the number of snapshotted WAL files to retain in the object store. Flushing the WAL files does not clear the WAL files immediately; they are deleted when the number of snapshotted WAL files exceeds this number.<br>Default: 300 |
| `preemptiveCacheAge` | [Duration](shapes-1.md#duration) | no |  | Specifies the interval to prefetch into the Parquet cache during compaction.<br>Default: 3d |
| `parquetMemCachePrunePercentage` | float | no | range 0..1 | Specifies the percentage of entries to prune during a prune operation on the in-memory Parquet cache.<br>Default: 0.1 |
| `parquetMemCachePruneInterval` | [Duration](shapes-1.md#duration) | no |  | Sets the interval to check if the in-memory Parquet cache needs to be pruned.<br>Default: 1s |
| `disableParquetMemCache` | boolean | no |  | Disables the in-memory Parquet cache. By default, the cache is enabled. |
| `parquetMemCacheQueryPathDuration` | [Duration](shapes-1.md#duration) | no |  | Specifies the time window for caching recent Parquet files in memory.<br>Default: 5h |
| `lastCacheEvictionInterval` | [Duration](shapes-1.md#duration) | no |  | Specifies the interval to evict expired entries from the Last-N-Value cache, expressed as a human-readable duration–for example: 20s, 1m, 1h.<br>Default: 10s |
| `distinctCacheEvictionInterval` | [Duration](shapes-1.md#duration) | no |  | Specifies the interval to evict expired entries from the distinct value cache, expressed as a human-readable duration–for example: 20s, 1m, 1h.<br>Default: 10s |
| `gen1Duration` | [Duration](shapes-1.md#duration) | no |  | Specifies the duration that Parquet files are arranged into. Data timestamps land each row into a file of this duration. Supported durations are 1m, 5m, and 10m. These files are known as “generation 1” files that the compactor in InfluxDB 3 Enterprise can merge into larger generations.<br>Default: 10m |
| `execMemPoolBytes` | [PercentOrAbsoluteLong](shapes-1.md#percentorabsolutelong) | no |  | Specifies the size of memory pool used during query execution. Can be given as absolute value in bytes or as a percentage of the total available memory–for example: 8000000000 or 10%.<br>Default: 20% |
| `parquetMemCacheSize` | [PercentOrAbsoluteLong](shapes-1.md#percentorabsolutelong) | no |  | Specifies the size of the in-memory Parquet cache in megabytes or percentage of total available memory.<br>Default: 20% |
| `walReplayFailOnError` | boolean | no |  | Determines whether WAL replay should fail when encountering errors.<br>Default: false |
| `walReplayConcurrencyLimit` | integer | no | range 1..100 | Concurrency limit during WAL replay. Setting this number too high can lead to OOM. The default is dynamically determined.<br>Default: max(num_cpus, 10) |
| `tableIndexCacheMaxEntries` | integer | no | range 1..1000 | Specifies the maximum number of entries in the table index cache.<br>Default: 1000 |
| `tableIndexCacheConcurrencyLimit` | integer | no | range 1..100 | Limits the concurrency level for table index cache operations.<br>Default: 8 |
| `gen1LookbackDuration` | [Duration](shapes-1.md#duration) | no |  | Specifies how far back to look when creating generation 1 Parquet files.<br>Default: 24h |
| `retentionCheckInterval` | [Duration](shapes-1.md#duration) | no |  | The interval at which retention policies are checked and enforced. Enter as a human-readable time–for example: 30m or 1h.<br>Default: 30m |
| `deleteGracePeriod` | [Duration](shapes-1.md#duration) | no |  | Specifies the grace period before permanently deleting data.<br>Default: 24h |
| `hardDeleteDefaultDuration` | [Duration](shapes-1.md#duration) | no |  | Sets the default duration for hard deletion of data.<br>Default: 90d |
| `pluginRepositoryUrl` | string | no |  | Specifies the URL of the repository that InfluxDB downloads plugins from. |
| `pluginRepositorySecretArn` | string | no | length 20..2048; pattern `^arn:(aws\|aws-cn\|aws-us-gov):secretsmanager:[a-z0-9\-]+:[0-9]{12}:secret:[a-zA-Z0-9/_+=.@\-]+$` | The Amazon Resource Name (ARN) of the Secrets Manager secret that holds your repository access token. |

### InfluxDBv3EnterpriseDeploymentConfiguration

- Kind: structure
- The compute topology for an InfluxDB 3 Enterprise cluster, expressed as a list of node groups.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `nodeGroups` | list<[NodeGroup](shapes-1.md#nodegroup)> | yes | length 1..10 | The node groups that make up the cluster. Across all node groups, the cluster must include 1 to 4 nodes with the INGEST mode, 0 to 14 nodes with the QUERY mode, and exactly one node with the COMPACT mode. |

### InfluxDBv3EnterpriseParameters

- Kind: structure
- All the customer-modifiable InfluxDB v3 Enterprise parameters in Timestream for InfluxDB.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `queryFileLimit` | integer | no | range 0..1024 | Limits the number of Parquet files a query can access. If a query attempts to read more than this limit, InfluxDB 3 returns an error.<br>Default: 432 |
| `queryLogSize` | integer | no | range 1..10000 | Defines the size of the query log. Up to this many queries remain in the log before older queries are evicted to make room for new ones.<br>Default: 1000 |
| `logFilter` | string | no | length 0..1024 | Sets the filter directive for logs. |
| `logFormat` | [LogFormats](shapes-1.md#logformats) | no |  | Defines the message format for logs.<br>Default: full |
| `dataFusionNumThreads` | integer | no | range 1..2048 | Sets the maximum number of DataFusion runtime threads to use. |
| `dataFusionRuntimeType` | [DataFusionRuntimeType](shapes-1.md#datafusionruntimetype) | no |  | Specifies the DataFusion tokio runtime type.<br>Default: multi-thread |
| `dataFusionRuntimeDisableLifoSlot` | boolean | no |  | Disables the LIFO slot of the DataFusion runtime. |
| `dataFusionRuntimeEventInterval` | integer | no | range 1..128 | Sets the number of scheduler ticks after which the scheduler of the DataFusion tokio runtime polls for external events–for example: timers, I/O. |
| `dataFusionRuntimeGlobalQueueInterval` | integer | no | range 1..128 | Sets the number of scheduler ticks after which the scheduler of the DataFusion runtime polls the global task queue. |
| `dataFusionRuntimeMaxBlockingThreads` | integer | no | range 1..1024 | Specifies the limit for additional threads spawned by the DataFusion runtime. |
| `dataFusionRuntimeMaxIoEventsPerTick` | integer | no | range 1..4096 | Configures the maximum number of events processed per tick by the tokio DataFusion runtime. |
| `dataFusionRuntimeThreadKeepAlive` | [Duration](shapes-1.md#duration) | no |  | Sets a custom timeout for a thread in the blocking pool of the tokio DataFusion runtime. |
| `dataFusionRuntimeThreadPriority` | integer | no | range -20..19 | Sets the thread priority for tokio DataFusion runtime workers.<br>Default: 10 |
| `dataFusionMaxParquetFanout` | integer | no | range 1..1000000 | When multiple parquet files are required in a sorted way (deduplication for example), specifies the maximum fanout.<br>Default: 1000 |
| `dataFusionUseCachedParquetLoader` | boolean | no |  | Uses a cached parquet loader when reading parquet files from the object store. |
| `dataFusionConfig` | string | no | pattern `^[a-zA-Z0-9_.]+:[^,\s]+(?:,[a-zA-Z0-9_.]+:[^,\s]+)*$` | Provides custom configuration to DataFusion as a comma-separated list of key:value pairs. |
| `maxHttpRequestSize` | long | no | range 1024..16777216 | Specifies the maximum size of HTTP requests.<br>Default: 10485760 |
| `forceSnapshotMemThreshold` | [PercentOrAbsoluteLong](shapes-1.md#percentorabsolutelong) | no |  | Specifies the threshold for the internal memory buffer. Supports either a percentage (portion of available memory) or absolute value in MB–for example: 70% or 100<br>Default: 70% |
| `walSnapshotSize` | integer | no | range 1..10000 | Defines the number of WAL files to attempt to remove in a snapshot. This, multiplied by the interval, determines how often snapshots are taken.<br>Default: 600 |
| `walMaxWriteBufferSize` | integer | no | range 1..1000000 | Specifies the maximum number of write requests that can be buffered before a flush must be executed and succeed.<br>Default: 100000 |
| `snapshottedWalFilesToKeep` | integer | no | range 0..10000 | Specifies the number of snapshotted WAL files to retain in the object store. Flushing the WAL files does not clear the WAL files immediately; they are deleted when the number of snapshotted WAL files exceeds this number.<br>Default: 300 |
| `preemptiveCacheAge` | [Duration](shapes-1.md#duration) | no |  | Specifies the interval to prefetch into the Parquet cache during compaction.<br>Default: 3d |
| `parquetMemCachePrunePercentage` | float | no | range 0..1 | Specifies the percentage of entries to prune during a prune operation on the in-memory Parquet cache.<br>Default: 0.1 |
| `parquetMemCachePruneInterval` | [Duration](shapes-1.md#duration) | no |  | Sets the interval to check if the in-memory Parquet cache needs to be pruned.<br>Default: 1s |
| `disableParquetMemCache` | boolean | no |  | Disables the in-memory Parquet cache. By default, the cache is enabled. |
| `parquetMemCacheQueryPathDuration` | [Duration](shapes-1.md#duration) | no |  | Specifies the time window for caching recent Parquet files in memory.<br>Default: 5h |
| `lastCacheEvictionInterval` | [Duration](shapes-1.md#duration) | no |  | Specifies the interval to evict expired entries from the Last-N-Value cache, expressed as a human-readable duration–for example: 20s, 1m, 1h.<br>Default: 10s |
| `distinctCacheEvictionInterval` | [Duration](shapes-1.md#duration) | no |  | Specifies the interval to evict expired entries from the distinct value cache, expressed as a human-readable duration–for example: 20s, 1m, 1h.<br>Default: 10s |
| `gen1Duration` | [Duration](shapes-1.md#duration) | no |  | Specifies the duration that Parquet files are arranged into. Data timestamps land each row into a file of this duration. Supported durations are 1m, 5m, and 10m. These files are known as “generation 1” files, which the compactor can merge into larger generations.<br>Default: 10m |
| `execMemPoolBytes` | [PercentOrAbsoluteLong](shapes-1.md#percentorabsolutelong) | no |  | Specifies the size of memory pool used during query execution. Can be given as absolute value in bytes or as a percentage of the total available memory–for example: 8000000000 or 10%.<br>Default: 20% |
| `parquetMemCacheSize` | [PercentOrAbsoluteLong](shapes-1.md#percentorabsolutelong) | no |  | Specifies the size of the in-memory Parquet cache in megabytes or percentage of total available memory.<br>Default: 20% |
| `walReplayFailOnError` | boolean | no |  | Determines whether WAL replay should fail when encountering errors.<br>Default: false |
| `walReplayConcurrencyLimit` | integer | no | range 1..100 | Concurrency limit during WAL replay. Setting this number too high can lead to OOM. The default is dynamically determined.<br>Default: max(num_cpus, 10) |
| `tableIndexCacheMaxEntries` | integer | no | range 1..1000 | Specifies the maximum number of entries in the table index cache.<br>Default: 1000 |
| `tableIndexCacheConcurrencyLimit` | integer | no | range 1..100 | Limits the concurrency level for table index cache operations.<br>Default: 8 |
| `gen1LookbackDuration` | [Duration](shapes-1.md#duration) | no |  | Specifies how far back to look when creating generation 1 Parquet files.<br>Default: 24h |
| `retentionCheckInterval` | [Duration](shapes-1.md#duration) | no |  | The interval at which retention policies are checked and enforced. Enter as a human-readable time–for example: 30m or 1h.<br>Default: 30m |
| `deleteGracePeriod` | [Duration](shapes-1.md#duration) | no |  | Specifies the grace period before permanently deleting data.<br>Default: 24h |
| `hardDeleteDefaultDuration` | [Duration](shapes-1.md#duration) | no |  | Sets the default duration for hard deletion of data.<br>Default: 90d |
| `pluginRepositoryUrl` | string | no |  | Specifies the URL of the repository that InfluxDB downloads plugins from. |
| `pluginRepositorySecretArn` | string | no | length 20..2048; pattern `^arn:(aws\|aws-cn\|aws-us-gov):secretsmanager:[a-z0-9\-]+:[0-9]{12}:secret:[a-zA-Z0-9/_+=.@\-]+$` | The Amazon Resource Name (ARN) of the Secrets Manager secret that holds your repository access token. |
| `ingestQueryInstances` | integer | no | range 1..4; model default `1`; deprecated: Use deploymentConfiguration instead. | Specifies number of instances in the DbCluster which can both ingest and query.<br>Deprecated. Use deploymentConfiguration on CreateDbCluster or UpdateDbCluster to define the cluster topology instead. When you supply a deployment configuration, Timestream for InfluxDB ignores this parameter. |
| `queryOnlyInstances` | integer | no | range 0..10; model default `0`; deprecated: Use deploymentConfiguration instead. | Specifies number of instances in the DbCluster which can only query.<br>Deprecated. Use deploymentConfiguration on CreateDbCluster or UpdateDbCluster to define the cluster topology instead. When you supply a deployment configuration, Timestream for InfluxDB ignores this parameter. |
| `dedicatedCompactor` | boolean | no | model default `false`; deprecated: Use deploymentConfiguration instead. | Specifies if the compactor instance should be a standalone instance or not.<br>Deprecated. Use deploymentConfiguration on CreateDbCluster or UpdateDbCluster to define the cluster topology instead. When you supply a deployment configuration, Timestream for InfluxDB ignores this parameter. |
| `compactionRowLimit` | integer | no | range 1..100000000 | Specifies the soft limit for the number of rows per file that the compactor writes. The compactor may write more rows than this limit.<br>Default: 1000000 |
| `compactionMaxNumFilesPerPlan` | integer | no | range 1..10000 | Sets the maximum number of files included in any compaction plan.<br>Default: 500 |
| `compactionGen2Duration` | [Duration](shapes-1.md#duration) | no |  | Specifies the duration of the first level of compaction (gen2). Later levels of compaction are multiples of this duration. This value should be equal to or greater than the gen1 duration.<br>Default: 20m |
| `compactionMultipliers` | string | no | length 7..16; pattern `^\d+,\d+,\d+,\d+$` | Specifies a comma-separated list of multiples defining the duration of each level of compaction. The number of elements in the list determines the number of compaction levels. The first element specifies the duration of the first level (gen3); subsequent levels are multiples of the previous level.<br>Default: 3,4,6,5 |
| `compactionCleanupWait` | [Duration](shapes-1.md#duration) | no |  | Specifies the amount of time that the compactor waits after finishing a compaction run to delete files marked as needing deletion during that compaction run.<br>Default: 10m |
| `compactionCheckInterval` | [Duration](shapes-1.md#duration) | no |  | Specifies how often the compactor checks for new compaction work to perform.<br>Default: 10s |
| `lastValueCacheDisableFromHistory` | boolean | no |  | Disables populating the last-N-value cache from historical data. If disabled, the cache is still populated with data from the write-ahead log (WAL). |
| `distinctValueCacheDisableFromHistory` | boolean | no |  | Disables populating the distinct value cache from historical data. If disabled, the cache is still populated with data from the write-ahead log (WAL). |
| `replicationInterval` | [Duration](shapes-1.md#duration) | no |  | Specifies the interval at which data replication occurs between cluster nodes.<br>Default: 250ms |
| `catalogSyncInterval` | [Duration](shapes-1.md#duration) | no |  | Defines how often the catalog synchronizes across cluster nodes.<br>Default: 10s |
| `upgradePachaTree` | boolean | no |  | Specifies whether to migrate the cluster from the Parquet storage engine to PachaTree. This action cannot be reversed. To create a new cluster on Parquet, set this to false. |
| `walBufferSize` | long | no | range 1..1073741824 | The maximum size, in bytes, of the in-memory WAL buffer before a flush is triggered regardless of the flush interval. Increase this value if WAL files are flushed before the interval elapses. |
| `snapshotSize` | [PercentOrAbsoluteLong](shapes-1.md#percentorabsolutelong) | no |  | The maximum size of the active snapshot bucket before it is rotated for snapshotting. |
| `snapshotDuration` | [Duration](shapes-1.md#duration) | no |  | The time-based trigger that controls how often the ingester creates snapshots. This value is also used on query nodes as the bucket rotation interval for the replica buffer. |

### InstanceMode

- Kind: enum

| Value | Description |
|---|---|
| `PRIMARY` |  |
| `STANDBY` |  |
| `REPLICA` |  |
| `INGEST` |  |
| `QUERY` |  |
| `COMPACT` |  |
| `PROCESS` |  |

### InternalServerException

- Kind: structure (error, server, HTTP 500)
- The request processing has failed because of an unknown error, exception or failure.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `message` | string | yes |  |  |

### LogDeliveryConfiguration

- Kind: structure
- Configuration for sending InfluxDB engine logs to send to specified S3 bucket.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `s3Configuration` | [S3Configuration](shapes-1.md#s3configuration) | yes |  | Configuration for S3 bucket log delivery. |

### LogFormats

- Kind: enum

| Value | Description |
|---|---|
| `full` |  |

### LogLevel

- Kind: enum

| Value | Description |
|---|---|
| `debug` |  |
| `info` |  |
| `error` |  |

### MaintenanceSchedule

- Kind: structure
- Specifies the maintenance schedule for a DB instance or cluster, defining when maintenance operations such as patching can be performed.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `timezone` | string | yes | length 1..64; pattern `^(UTC\|[A-Za-z_]+/[A-Za-z0-9_]+(/[A-Za-z0-9_]+)?)$` | The IANA timezone identifier for the maintenance window. Format: Region/City or UTC. For example, America/New_York or UTC. |
| `preferredMaintenanceWindow` | string | yes | length 0..19; pattern `^$\|^(Mon\|Tue\|Wed\|Thu\|Fri\|Sat\|Sun):([01]\d\|2[0-3]):[0-5]\d-(Mon\|Tue\|Wed\|Thu\|Fri\|Sat\|Sun):([01]\d\|2[0-3]):[0-5]\d$` | The preferred maintenance window in the format ddd:HH:MM-ddd:HH:MM (UTC). Day must be one of: Mon, Tue, Wed, Thu, Fri, Sat, Sun. For example, Sun:02:00-Sun:06:00. Provide an empty string to let the system choose a window. |

### NetworkType

- Kind: enum

| Value | Description |
|---|---|
| `IPV4` |  |
| `DUAL` |  |

### NodeGroup

- Kind: structure
- A group of one or more nodes in a Timestream for InfluxDB cluster that share the same instance modes and instance type. A cluster's compute topology is defined as a list of node groups.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `instanceModes` | list<[InstanceMode](shapes-1.md#instancemode)> | yes | length 1..4 | The functions that the nodes in this group perform. Provide from 1 to 4 unique modes. Valid modes:<br>- INGEST – Nodes in this mode ingest data. Across all node groups, INGEST nodes must total between 1 and 4.<br>- QUERY – Nodes in this mode query data. Across all node groups, QUERY nodes must total between 0 and 14.<br>- COMPACT – Nodes in this mode compact data. Exactly one node across all node groups must have this mode. If the cluster has more than three non-compaction nodes, place the COMPACT node in its own dedicated node group.<br>- PROCESS – Nodes in this mode process data with the processing engine. |
| `instanceType` | [DbInstanceType](shapes-1.md#dbinstancetype) | yes |  | The Timestream for InfluxDB DB instance type to run InfluxDB on for the nodes in this group. |
| `count` | integer | yes | range 1..13 | The number of nodes in this group. Valid values are 1 to 13. |

### Parameters

- Kind: union
- The parameters that comprise the parameter group.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `InfluxDBv2` | [InfluxDBv2Parameters](shapes-1.md#influxdbv2parameters) | no |  | All the customer-modifiable InfluxDB v2 parameters in Timestream for InfluxDB. |
| `InfluxDBv3Core` | [InfluxDBv3CoreParameters](shapes-1.md#influxdbv3coreparameters) | no |  | All the customer-modifiable InfluxDB v3 Core parameters in Timestream for InfluxDB. |
| `InfluxDBv3Enterprise` | [InfluxDBv3EnterpriseParameters](shapes-1.md#influxdbv3enterpriseparameters) | no |  | All the customer-modifiable InfluxDB v3 Enterprise parameters in Timestream for InfluxDB. |

### PercentOrAbsoluteLong

- Kind: union
- Percent or Absolute Long for InfluxDB parameters

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `percent` | string | no | length 2..4; pattern `^(?:100\|[1-9]?[0-9])%$` | Percent for InfluxDB parameters. |
| `absolute` | long | no | range 0..1610612736000 | Absolute long for InfluxDB parameters. |

### ResourceDeploymentType

- Kind: enum

| Value | Description |
|---|---|
| `SINGLE_AZ` |  |
| `WITH_MULTIAZ_STANDBY` |  |
| `MULTI_NODE_READ_REPLICAS` |  |

### ResourceNotFoundException

- Kind: structure (error, client, HTTP 404)
- The requested resource was not found or does not exist.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `message` | string | yes |  |  |
| `resourceId` | string | yes |  | The identifier for the Timestream for InfluxDB resource associated with the request. |
| `resourceType` | string | yes |  | The type of Timestream for InfluxDB resource associated with the request. |

### ResourceType

- Kind: enum

| Value | Description |
|---|---|
| `DB_INSTANCE` |  |
| `DB_CLUSTER` |  |

### RestoreMode

- Kind: enum

| Value | Description |
|---|---|
| `NEW_RESOURCE` |  |
| `REPLACE_EXISTING` |  |

### RestoreStatus

- Kind: enum

| Value | Description |
|---|---|
| `RESTORING` |  |

### S3Configuration

- Kind: structure
- Configuration for S3 bucket log delivery.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `bucketName` | string | yes | length 3..63; pattern `^[0-9a-z]+[0-9a-z\.\-]*[0-9a-z]+$` | The name of the S3 bucket to deliver logs to. |
| `enabled` | boolean | yes |  | Indicates whether log delivery to the S3 bucket is enabled. |

### ServiceQuotaExceededException

- Kind: structure (error, client, HTTP 402)
- The request exceeds the service quota.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `message` | string | yes |  |  |

### Status

- Kind: enum

| Value | Description |
|---|---|
| `CREATING` |  |
| `AVAILABLE` |  |
| `DELETING` |  |
| `MODIFYING` |  |
| `UPDATING` |  |
| `DELETED` |  |
| `FAILED` |  |
| `UPDATING_DEPLOYMENT_TYPE` |  |
| `UPDATING_INSTANCE_TYPE` |  |
| `MAINTENANCE` |  |
| `REBOOTING` |  |
| `REBOOT_FAILED` |  |
| `RESTORING` |  |
| `RESTORE_FAILED` |  |

### ThrottlingException

- Kind: structure (error, client, HTTP 429)
- The request was denied due to request throttling.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `message` | string | yes |  |  |
| `retryAfterSeconds` | integer | no |  | The number of seconds the caller should wait before retrying. |

### TracingType

- Kind: enum

| Value | Description |
|---|---|
| `log` |  |
| `jaeger` |  |
| `disabled` |  |

### ValidationException

- Kind: structure (error, client, HTTP 400)
- The input fails to satisfy the constraints specified by Timestream for InfluxDB.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `message` | string | yes |  |  |
| `reason` | [ValidationExceptionReason](shapes-1.md#validationexceptionreason) | yes |  | The reason that validation failed. |

### ValidationExceptionReason

- Kind: enum

| Value | Description |
|---|---|
| `FIELD_VALIDATION_FAILED` |  |
| `OTHER` |  |

## Notes

- Source: https://github.com/aws/api-models-aws/blob/5f67801665323ce243c208079783ed895324e99a/models/timestream-influxdb/service/2023-01-27/timestream-influxdb-2023-01-27.json (api-models-aws commit `5f67801665323ce243c208079783ed895324e99a`, 2026-11-30).
- Deprecated: the model description of the data type `ClusterConfiguration` says "Deprecated. Use deploymentConfiguration to define the cluster topology instead.".
- Deprecated: members of the data type `InfluxDBv3EnterpriseParameters`: `ingestQueryInstances` is marked deprecated in the Smithy model (`smithy.api#deprecated`, message "Use deploymentConfiguration instead.", since "2026-09-28"); `queryOnlyInstances` is marked deprecated in the Smithy model (`smithy.api#deprecated`, message "Use deploymentConfiguration instead.", since "2026-09-28"); `dedicatedCompactor` is marked deprecated in the Smithy model (`smithy.api#deprecated`, message "Use deploymentConfiguration instead.", since "2026-09-28").

## Related

- [README](README.md)
