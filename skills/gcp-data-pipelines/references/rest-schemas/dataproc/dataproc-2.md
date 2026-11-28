---
source: https://dataproc.googleapis.com/$discovery/rest?version=v1
---

# Cloud Dataproc API message schemas (dataproc) (part 2/3)

## Signature / Usage

Message types referenced by the methods listed under `references/rest/dataproc/`.

### `NodeInitializationAction`

- Specifies an executable to run on a fully configured node and a timeout period for executable completion.
- Version: v1

### `NodePool`

- indicating a list of workers of same type
- Version: v1

### `Operation`

- This resource represents a long-running operation that is the result of a network API call.
- Version: v1

### `OrderedJob`

- A job executed by the workflow.
- Version: v1

### `OutputMetrics`

- Metrics about the data written by the task.
- Version: v1

### `OutputQuantileMetrics`

- Version: v1

### `ParameterValidation`

- Configuration for parameter validation.
- Version: v1

### `PeripheralsConfig`

- Auxiliary services configuration for a workload.
- Version: v1

### `PigJob`

- A Dataproc job for running Apache Pig (https://pig.apache.org/) queries on YARN.
- Version: v1

### `Policy`

- An Identity and Access Management (IAM) policy, which specifies access controls for Google Cloud resources.A Policy is a collection of bindings. A binding binds one or more members, or principals, to a single role. Principals can be user accounts, service accounts, Google groups, and domains (such as G Suite). A role is a named list of permissions; each role can be an IAM predefined role or a user-created custom role.For some types of Google Cloud resources, a binding can also specify a condition, which is a logical expression that allows access to a resource only if the expression evaluates to true. A condition can add constraints based on attributes of the request, the resource, or both. To learn which resources support conditions in their IAM policies, see the IAM documentation (https://cloud.google.com/iam/help/conditions/resource-policies).JSON example: { "bindings": \[ { "role": "roles/resourcemanager.organizationAdmin", "members": \[ "user:mike@example.com", "group:admins@example.com", "domain:google.com", "serviceAccount:my-project-id@appspot.gserviceaccount.com" \] }, { "role": "roles/resourcemanager.organizationViewer", "members": \[ "user:eve@example.com" \], "condition": { "title": "expirable access", "description": "Does not grant access after Sep 2020", "expression": "request.time < timestamp('2020-10-01T00:00:00.000Z')", } } \], "etag": "BwWWja0YfJA=", "version": 3 } YAML example: bindings: - members: - user:mike@example.com - group:admins@example.com - domain:google.com - serviceAccount:my-project-id@appspot.gserviceaccount.com role: roles/resourcemanager.organizationAdmin - members: - user:eve@example.com role: roles/resourcemanager.organizationViewer condition: title: expirable access description: Does not grant access after Sep 2020 expression: request.time < timestamp('2020-10-01T00:00:00.000Z') etag: BwWWja0YfJA= version: 3 For a description of IAM and its features, see the IAM documentation (https://cloud.google.com/iam/docs/).
- Version: v1

### `PoolData`

- Pool Data
- Version: v1

### `PrestoJob`

- A Dataproc job for running Presto (https://prestosql.io/) queries. IMPORTANT: The Dataproc Presto Optional Component (https://cloud.google.com/dataproc/docs/concepts/components/presto) must be enabled when the cluster is created to submit a Presto job to the cluster.
- Version: v1

### `ProcessSummary`

- Process Summary
- Version: v1

### `PropertiesInfo`

- Properties of the workload organized by origin.
- Version: v1

### `ProvisioningModelMix`

- Defines how to create VMs with a mixture of provisioning models.
- Version: v1

### `PyPiRepositoryConfig`

- Configuration for PyPi repository
- Version: v1

### `PySparkBatch`

- A configuration for running an Apache PySpark (https://spark.apache.org/docs/latest/api/python/getting_started/quickstart.html) batch workload.
- Version: v1

### `PySparkJob`

- A Dataproc job for running Apache PySpark (https://spark.apache.org/docs/latest/api/python/index.html#pyspark-overview) applications on YARN.
- Version: v1

### `PySparkNotebookBatch`

- A configuration for running a PySpark Notebook batch workload.
- Version: v1

### `Quantiles`

- Quantile metrics data related to Tasks. Units can be seconds, bytes, milliseconds, etc depending on the message type.
- Version: v1

### `QueryList`

- A list of queries to run on a cluster.
- Version: v1

### `RddDataDistribution`

- Details about RDD usage.
- Version: v1

### `RddOperationCluster`

- A grouping of nodes representing higher level constructs (stage, job etc.).
- Version: v1

### `RddOperationEdge`

- A directed edge representing dependency between two RDDs.
- Version: v1

### `RddOperationGraph`

- Graph representing RDD dependencies. Consists of edges and a root cluster.
- Version: v1

### `RddOperationNode`

- A node in the RDD operation graph. Corresponds to a single RDD.
- Version: v1

### `RddPartitionInfo`

- Information about RDD partitions.
- Version: v1

### `RddStorageInfo`

- Overall data about RDD storage.
- Version: v1

### `RegexValidation`

- Validation based on regular expressions.
- Version: v1

### `RepairClusterRequest`

- A request to repair a cluster.
- Version: v1

### `RepairNodeGroupRequest`

- Version: v1

### `RepositoryConfig`

- Configuration for dependency repositories
- Version: v1

### `ReservationAffinity`

- Reservation Affinity for consuming Zonal reservation.
- Version: v1

### `ResizeNodeGroupRequest`

- A request to resize a node group.
- Version: v1

### `ResourceInformation`

- Version: v1

### `ResourceProfileInfo`

- Resource profile that contains information about all the resources required by executors and tasks.
- Version: v1

### `RuntimeConfig`

- Runtime configuration for a workload.
- Version: v1

### `RuntimeInfo`

- Runtime information about workload execution.
- Version: v1

### `SchedulingConfig`

- Config for scheduling the request to create Compute Engine resources for the cluster, when available.
- Version: v1

### `SearchSessionSparkApplicationExecutorStageSummaryResponse`

- List of Executors associated with a Spark Application Stage.
- Version: v1

### `SearchSessionSparkApplicationExecutorsResponse`

- List of Executors associated with a Spark Application.
- Version: v1

### `SearchSessionSparkApplicationJobsResponse`

- A list of Jobs associated with a Spark Application.
- Version: v1

### `SearchSessionSparkApplicationNativeSqlQueriesResponse`

- List of all Native queries for a Spark Application.
- Version: v1

### `SearchSessionSparkApplicationSqlQueriesResponse`

- List of all queries for a Spark Application.
- Version: v1

### `SearchSessionSparkApplicationStageAttemptTasksResponse`

- List of tasks for a stage of a Spark Application
- Version: v1

### `SearchSessionSparkApplicationStageAttemptsResponse`

- A list of Stage Attempts for a Stage of a Spark Application.
- Version: v1

### `SearchSessionSparkApplicationStagesResponse`

- A list of stages associated with a Spark Application.
- Version: v1

### `SearchSessionSparkApplicationsResponse`

- A list of summary of Spark Applications
- Version: v1

### `SearchSparkApplicationExecutorStageSummaryResponse`

- List of Executors associated with a Spark Application Stage.
- Version: v1

### `SearchSparkApplicationExecutorsResponse`

- List of Executors associated with a Spark Application.
- Version: v1

### `SearchSparkApplicationJobsResponse`

- A list of Jobs associated with a Spark Application.
- Version: v1

### `SearchSparkApplicationNativeSqlQueriesResponse`

- List of all Native SQL queries details for a Spark Application.
- Version: v1

### `SearchSparkApplicationSqlQueriesResponse`

- List of all queries for a Spark Application.
- Version: v1

### `SearchSparkApplicationStageAttemptTasksResponse`

- List of tasks for a stage of a Spark Application
- Version: v1

### `SearchSparkApplicationStageAttemptsResponse`

- A list of Stage Attempts for a Stage of a Spark Application.
- Version: v1

### `SearchSparkApplicationStagesResponse`

- A list of stages associated with a Spark Application.
- Version: v1

### `SearchSparkApplicationsResponse`

- A list of summary of Spark Applications
- Version: v1

### `SecurityConfig`

- Security related configuration, including encryption, Kerberos, etc.
- Version: v1

### `Session`

- A representation of a session.
- Version: v1

### `SessionOperationMetadata`

- Metadata describing the Session operation.
- Version: v1

### `SessionStateHistory`

- Historical state information.
- Version: v1

### `SessionTemplate`

- A representation of a session template.
- Version: v1

### `SetIamPolicyRequest`

- Request message for SetIamPolicy method.
- Version: v1

### `ShieldedInstanceConfig`

- Shielded Instance Config for clusters using Compute Engine Shielded VMs (https://cloud.google.com/security/shielded-cloud/shielded-vm).
- Version: v1

### `ShufflePushReadMetrics`

- Version: v1

### `ShufflePushReadQuantileMetrics`

- Version: v1

### `ShuffleReadMetrics`

- Shuffle data read by the task.
- Version: v1

### `ShuffleReadQuantileMetrics`

- Version: v1

### `ShuffleWriteMetrics`

- Shuffle data written by task.
- Version: v1

### `ShuffleWriteQuantileMetrics`

- Version: v1

### `SinkProgress`

- Version: v1

### `SoftwareConfig`

- Specifies the selection and config of software inside the cluster.
- Version: v1

### `SourceProgress`

- Version: v1

### `SparkApplication`

- A summary of Spark Application
- Version: v1

### `SparkBatch`

- A configuration for running an Apache Spark (https://spark.apache.org/) batch workload.
- Version: v1

### `SparkConnectConfig`

- Spark connect configuration for an interactive session.
- Version: v1
- Fields: none in the Discovery document (REST JSON form: `{}`)

### `SparkConnectExecutionInfo`

- Represents the lifecycle and details of an Execution via Spark Connect
- Version: v1

### `SparkConnectSessionInfo`

- Represents session-level information for Spark Connect
- Version: v1

### `SparkHistoryServerConfig`

- Spark History Server configuration for the workload.
- Version: v1

### `SparkJob`

- A Dataproc job for running Apache Spark (https://spark.apache.org/) applications on YARN.
- Version: v1

### `SparkPlanGraph`

- A graph used for storing information of an executionPlan of DataFrame.
- Version: v1

### `SparkPlanGraphCluster`

- Represents a tree of spark plan.
- Version: v1

### `SparkPlanGraphEdge`

- Represents a directed edge in the spark plan tree from child to parent.
- Version: v1

### `SparkPlanGraphNode`

- Represents a node in the spark plan tree.
- Version: v1

### `SparkPlanGraphNodeWrapper`

- Wrapper user to represent either a node or a cluster.
- Version: v1

### `SparkRBatch`

- A configuration for running an Apache SparkR (https://spark.apache.org/docs/latest/sparkr.html) batch workload.
- Version: v1

### `SparkRJob`

- A Dataproc job for running Apache SparkR (https://spark.apache.org/docs/latest/sparkr.html) applications on YARN.
- Version: v1

### `SparkRuntimeInfo`

- Version: v1

### `SparkSqlBatch`

- A configuration for running Apache Spark SQL (https://spark.apache.org/sql/) queries as a batch workload.
- Version: v1

### `SparkSqlJob`

- A Dataproc job for running Apache Spark SQL (https://spark.apache.org/sql/) queries.
- Version: v1

### `SparkStandaloneAutoscalingConfig`

- Basic autoscaling configurations for Spark Standalone.
- Version: v1

### `SparkWrapperObject`

- Outer message that contains the data obtained from spark listener, packaged with information that is required to process it.
- Version: v1

### `SpeculationStageSummary`

- Details of the speculation task when speculative execution is enabled.
- Version: v1

### `SqlExecutionUiData`

- SQL Execution Data
- Version: v1

### `SqlPlanMetric`

- Metrics related to SQL execution.
- Version: v1

### `StageAttemptTasksSummary`

- Data related to tasks summary for a Spark Stage Attempt
- Version: v1

### `StageData`

- Data corresponding to a stage.
- Version: v1

### `StageInputMetrics`

- Metrics about the input read by the stage.
- Version: v1

### `StageMetrics`

- Stage Level Aggregated Metrics
- Version: v1

### `StageOutputMetrics`

- Metrics about the output written by the stage.
- Version: v1

### `StageShufflePushReadMetrics`

- Version: v1

### `StageShuffleReadMetrics`

- Shuffle data read for the stage.
- Version: v1

### `StageShuffleWriteMetrics`

- Shuffle data written for the stage.
- Version: v1

### `StagesSummary`

- Data related to Stages page summary
- Version: v1

### `StartClusterRequest`

- A request to start a cluster.
- Version: v1

### `StartupConfig`

- Configuration to handle the startup of instances during cluster create and update process.
- Version: v1

### `StateHistory`

- Historical state information.
- Version: v1

### `StateOperatorProgress`

- Version: v1

### `Status`

- The Status type defines a logical error model that is suitable for different programming environments, including REST APIs and RPC APIs. It is used by gRPC (https://github.com/grpc). Each Status message contains three pieces of data: error code, error message, and error details.You can find out more about this error model and how to work with it in the API Design Guide (https://cloud.google.com/apis/design/errors).
- Version: v1

### `StopClusterRequest`

- A request to stop a cluster.
- Version: v1

### `StreamBlockData`

- Stream Block Data.
- Version: v1

### `StreamingQueryData`

- Streaming
- Version: v1

### `StreamingQueryProgress`

- Version: v1

### `SubmitJobRequest`

- A request to submit a job.
- Version: v1

### `SummarizeSessionSparkApplicationExecutorsResponse`

- Consolidated summary of executors for a Spark Application.
- Version: v1

### `SummarizeSessionSparkApplicationJobsResponse`

- Summary of a Spark Application jobs.
- Version: v1

### `SummarizeSessionSparkApplicationStageAttemptTasksResponse`

- Summary of tasks for a Spark Application stage attempt.
- Version: v1

### `SummarizeSessionSparkApplicationStagesResponse`

- Summary of a Spark Application stages.
- Version: v1

### `SummarizeSparkApplicationExecutorsResponse`

- Consolidated summary of executors for a Spark Application.
- Version: v1

### `SummarizeSparkApplicationJobsResponse`

- Summary of a Spark Application jobs.
- Version: v1

### `SummarizeSparkApplicationStageAttemptTasksResponse`

- Summary of tasks for a Spark Application stage attempt.
- Version: v1

### `SummarizeSparkApplicationStagesResponse`

- Summary of a Spark Application stages.
- Version: v1

### `TaskData`

- Data corresponding to tasks created by spark.
- Version: v1

### `TaskMetrics`

- Executor Task Metrics
- Version: v1

### Shape of `NodeInitializationAction`

Generated from the Discovery schema (not in the official docs); values show each field type:

```json
{
  "executableFile": "string",
  "executionTimeout": "string (google-duration)"
}
```

### Example `NodeInitializationAction` value

Generated from the field types (not in the official docs): a JSON value that matches the table, with empty strings, `0` (`1` where the description allows only positive values), `false`, empty arrays and objects (a nested object is left empty, so its required fields are not shown), and for an enum its first value other than `*_UNSPECIFIED` and deprecated values. int64 values are JSON strings, as in the Discovery `format`. It shows the JSON shape only; it is not a request to send as is (fill in the values the method needs, and omit output-only fields in requests). A required string field (`Required.` in its description) takes a placeholder in capitals named after the field, for example `EXECUTABLE_FILE`; replace it with your value.

```json
{
  "executableFile": "EXECUTABLE_FILE",
  "executionTimeout": "0s"
}
```

## Options / Props

### `NodeInitializationAction` fields

| Field | Type | Description |
|---|---|---|
| `executableFile` | string | Required. Cloud Storage URI of executable file. |
| `executionTimeout` | string (google-duration) | Optional. Amount of time executable has to complete. Default is 10 minutes (see JSON representation of Duration (https://developers.google.com/protocol-buffers/docs/proto3#json)).Cluster creation fails with an explanatory error message (the name of the executable that caused the error and the exceeded timeout period) if the executable is not completed at end of the timeout period. |

### `NodePool` fields

| Field | Type | Description |
|---|---|---|
| `id` | string | Required. A unique id of the node pool. Primary and Secondary workers can be specified using special reserved ids PRIMARY_WORKER_POOL and SECONDARY_WORKER_POOL respectively. Aux node pools can be referenced using corresponding pool id. |
| `instanceNames` | `array<string>` | Name of instances to be repaired. These instances must belong to specified node pool. |
| `repairAction` | string enum | Required. Repair action to take on specified resources of the node pool. Values: `REPAIR_ACTION_UNSPECIFIED`, `DELETE`. |

### `Operation` fields

| Field | Type | Description |
|---|---|---|
| `done` | boolean | If the value is false, it means the operation is still in progress. If true, the operation is completed, and either error or response is available. |
| `error` | Status | The error result of the operation in case of failure or cancellation. |
| `metadata` | `map<string, any>` | Service-specific metadata associated with the operation. It typically contains progress information and common metadata such as create time. Some services might not provide such metadata. Any method that returns a long-running operation should document the metadata type, if any. `google.protobuf.Any` in REST JSON: an object with `@type` (the type URL) and the fields of that message; see Notes. |
| `name` | string | The server-assigned name, which is only unique within the same service that originally returns it. If you use the default HTTP mapping, the name should be a resource name ending with operations/{unique_id}. |
| `response` | `map<string, any>` | The normal, successful response of the operation. If the original method returns no data on success, such as Delete, the response is google.protobuf.Empty. If the original method is standard Get/Create/Update, the response should be the resource. For other methods, the response should have the type XxxResponse, where Xxx is the original method name. For example, if the original method name is TakeSnapshot(), the inferred response type is TakeSnapshotResponse. `google.protobuf.Any` in REST JSON: an object with `@type` (the type URL) and the fields of that message; see Notes. |

### `OrderedJob` fields

| Field | Type | Description |
|---|---|---|
| `flinkJob` | FlinkJob | Optional. Job is a Flink job. |
| `hadoopJob` | HadoopJob | Optional. Job is a Hadoop job. |
| `hiveJob` | HiveJob | Optional. Job is a Hive job. |
| `labels` | `map<string, string>` | Optional. The labels to associate with this job.Label keys must be between 1 and 63 characters long, and must conform to the following regular expression: \[\p{Ll}\p{Lo}\]\[\p{Ll}\p{Lo}\p{N}\_-\]{0,62} (restored from the source proto; see Notes) Label values must be between 1 and 63 characters long, and must conform to the following regular expression: \[\p{Ll}\p{Lo}\p{N}\_-\]{0,63} (restored from the source proto; see Notes) No more than 32 labels can be associated with a given job. |
| `pigJob` | PigJob | Optional. Job is a Pig job. |
| `prerequisiteStepIds` | `array<string>` | Optional. The optional list of prerequisite job step_ids. If not specified, the job will start at the beginning of workflow. |
| `prestoJob` | PrestoJob | Optional. Job is a Presto job. |
| `pysparkJob` | PySparkJob | Optional. Job is a PySpark job. |
| `scheduling` | JobScheduling | Optional. Job scheduling configuration. |
| `sparkJob` | SparkJob | Optional. Job is a Spark job. |
| `sparkRJob` | SparkRJob | Optional. Job is a SparkR job. |
| `sparkSqlJob` | SparkSqlJob | Optional. Job is a SparkSql job. |
| `stepId` | string | Required. The step id. The id must be unique among all jobs within the template.The step id is used as prefix for job id, as job goog-dataproc-workflow-step-id label, and in prerequisiteStepIds field from other steps.The id must contain only letters (a-z, A-Z), numbers (0-9), underscores (\_), and hyphens (-). Cannot begin or end with underscore or hyphen. Must consist of between 3 and 50 characters. |
| `trinoJob` | TrinoJob | Optional. Job is a Trino job. |

### `OutputMetrics` fields

| Field | Type | Description |
|---|---|---|
| `bytesWritten` | string (int64) | — |
| `recordsWritten` | string (int64) | — |

### `OutputQuantileMetrics` fields

| Field | Type | Description |
|---|---|---|
| `bytesWritten` | Quantiles | — |
| `recordsWritten` | Quantiles | — |

### `ParameterValidation` fields

| Field | Type | Description |
|---|---|---|
| `regex` | RegexValidation | Validation based on regular expressions. |
| `values` | ValueValidation | Validation based on a list of allowed values. |

### `PeripheralsConfig` fields

| Field | Type | Description |
|---|---|---|
| `metastoreService` | string | Optional. Resource name of an existing Dataproc Metastore service.Example: projects/\[project_id\]/locations/\[region\]/services/\[service_id\] |
| `sparkHistoryServerConfig` | SparkHistoryServerConfig | Optional. The Spark History Server configuration for the workload. |

### `PigJob` fields

| Field | Type | Description |
|---|---|---|
| `continueOnFailure` | boolean | Optional. Whether to continue executing queries if a query fails. The default value is false. Setting to true can be useful when executing independent parallel queries. |
| `jarFileUris` | `array<string>` | Optional. HCFS URIs of jar files to add to the CLASSPATH of the Pig Client and Hadoop MapReduce (MR) tasks. Can contain Pig UDFs. |
| `loggingConfig` | LoggingConfig | Optional. The runtime log config for job execution. |
| `properties` | `map<string, string>` | Optional. A mapping of property names to values, used to configure Pig. Properties that conflict with values set by the Dataproc API might be overwritten. Can include properties set in /etc/hadoop/conf/\*-site.xml, /etc/pig/conf/pig.properties, and classes in user code. |
| `queryFileUri` | string | The HCFS URI of the script that contains the Pig queries. |
| `queryList` | QueryList | A list of queries. |
| `scriptVariables` | `map<string, string>` | Optional. Mapping of query variable names to values (equivalent to the Pig command: name=\[value\]). |

### `Policy` fields

| Field | Type | Description |
|---|---|---|
| `bindings` | `array<Binding>` | Associates a list of members, or principals, with a role. Optionally, may specify a condition that determines how and when the bindings are applied. Each of the bindings must contain at least one principal.The bindings in a Policy can refer to up to 1,500 principals; up to 250 of these principals can be Google groups. Each occurrence of a principal counts towards these limits. For example, if the bindings grant 50 different roles to user:alice@example.com, and not to any other principal, then you can add another 1,450 principals to the bindings in the Policy. |
| `etag` | string (byte) | etag is used for optimistic concurrency control as a way to help prevent simultaneous updates of a policy from overwriting each other. It is strongly suggested that systems make use of the etag in the read-modify-write cycle to perform policy updates in order to avoid race conditions: An etag is returned in the response to getIamPolicy, and systems are expected to put that etag in the request to setIamPolicy to ensure that their change will be applied to the same version of the policy.Important: If you use IAM Conditions, you must include the etag field whenever you call setIamPolicy. If you omit this field, then IAM allows you to overwrite a version 3 policy with a version 1 policy, and all of the conditions in the version 3 policy are lost. |
| `version` | integer (int32) | Specifies the format of the policy.Valid values are 0, 1, and 3. Requests that specify an invalid value are rejected.Any operation that affects conditional role bindings must specify version 3. This requirement applies to the following operations: Getting a policy that includes a conditional role binding Adding a conditional role binding to a policy Changing a conditional role binding in a policy Removing any role binding, with or without a condition, from a policy that includes conditionsImportant: If you use IAM Conditions, you must include the etag field whenever you call setIamPolicy. If you omit this field, then IAM allows you to overwrite a version 3 policy with a version 1 policy, and all of the conditions in the version 3 policy are lost.If a policy does not include any conditions, operations on that policy may specify any valid version or leave the field unset.To learn which resources support conditions in their IAM policies, see the IAM documentation (https://cloud.google.com/iam/help/conditions/resource-policies). |

### `PoolData` fields

| Field | Type | Description |
|---|---|---|
| `name` | string | — |
| `stageIds` | `array<string (int64)>` | — |

### `PrestoJob` fields

| Field | Type | Description |
|---|---|---|
| `clientTags` | `array<string>` | Optional. Presto client tags to attach to this query |
| `continueOnFailure` | boolean | Optional. Whether to continue executing queries if a query fails. The default value is false. Setting to true can be useful when executing independent parallel queries. |
| `loggingConfig` | LoggingConfig | Optional. The runtime log config for job execution. |
| `outputFormat` | string | Optional. The format in which query output will be displayed. See the Presto documentation for supported output formats |
| `properties` | `map<string, string>` | Optional. A mapping of property names to values. Used to set Presto session properties (https://prestodb.io/docs/current/sql/set-session.html) Equivalent to using the --session flag in the Presto CLI |
| `queryFileUri` | string | The HCFS URI of the script that contains SQL queries. |
| `queryList` | QueryList | A list of queries. |

### `ProcessSummary` fields

| Field | Type | Description |
|---|---|---|
| `addTime` | string (google-datetime) | — |
| `hostPort` | string | — |
| `isActive` | boolean | — |
| `processId` | string | — |
| `processLogs` | `map<string, string>` | — |
| `removeTime` | string (google-datetime) | — |
| `totalCores` | integer (int32) | — |

### `PropertiesInfo` fields

| Field | Type | Description |
|---|---|---|
| `autotuningProperties` | `map<string, ValueInfo>` | Output only. Properties set by autotuning engine. |

### `ProvisioningModelMix` fields

| Field | Type | Description |
|---|---|---|
| `standardCapacityBase` | integer (int32) | Optional. The base capacity that will always use Standard VMs to avoid risk of more preemption than the minimum capacity you need. The service will create only standard VMs until it reaches standard_capacity_base, then it will start using standard_capacity_percent_above_base to mix Spot with Standard VMs. eg. If 15 instances are requested and standard_capacity_base is 5, the service will create 5 standard VMs and thenstart mixing spot and standard VMs for remaining 10 instances. |
| `standardCapacityPercentAboveBase` | integer (int32) | Optional. The percentage of target capacity that should use Standard VM. The remaining percentage will use Spot VMs. The percentage applies only to the capacity above standard_capacity_base. eg. If 15 instances are requested and standard_capacity_base is 5 and standard_capacity_percent_above_base is 30, the service will create 5 standard VMs and then start mixing spot and standard VMs for remaining 10 instances. The mix will be 30% standard and 70% spot. |

### `PyPiRepositoryConfig` fields

| Field | Type | Description |
|---|---|---|
| `pypiRepository` | string | Optional. The PyPi repository address. Note: This field is not available for batch workloads. |

### `PySparkBatch` fields

| Field | Type | Description |
|---|---|---|
| `archiveUris` | `array<string>` | Optional. HCFS URIs of archives to be extracted into the working directory of each executor. Supported file types: .jar, .tar, .tar.gz, .tgz, and .zip. |
| `args` | `array<string>` | Optional. The arguments to pass to the driver. Do not include arguments that can be set as batch properties, such as --conf, since a collision can occur that causes an incorrect batch submission. |
| `fileUris` | `array<string>` | Optional. HCFS URIs of files to be placed in the working directory of each executor. |
| `jarFileUris` | `array<string>` | Optional. HCFS URIs of jar files to add to the classpath of the Spark driver and tasks. |
| `mainPythonFileUri` | string | Required. The HCFS URI of the main Python file to use as the Spark driver. Must be a .py file. |
| `pythonFileUris` | `array<string>` | Optional. HCFS file URIs of Python files to pass to the PySpark framework. Supported file types: .py, .egg, and .zip. |

### `PySparkJob` fields

| Field | Type | Description |
|---|---|---|
| `archiveUris` | `array<string>` | Optional. HCFS URIs of archives to be extracted into the working directory of each executor. Supported file types: .jar, .tar, .tar.gz, .tgz, and .zip.Note: Spark applications must be deployed in cluster mode (https://spark.apache.org/docs/latest/cluster-overview.html) for correct environment propagation. |
| `args` | `array<string>` | Optional. The arguments to pass to the driver. Do not include arguments, such as --conf, that can be set as job properties, since a collision may occur that causes an incorrect job submission. |
| `fileUris` | `array<string>` | Optional. HCFS URIs of files to be placed in the working directory of each executor. Useful for naively parallel tasks. |
| `jarFileUris` | `array<string>` | Optional. HCFS URIs of jar files to add to the CLASSPATHs of the Python driver and tasks. |
| `loggingConfig` | LoggingConfig | Optional. The runtime log config for job execution. |
| `mainPythonFileUri` | string | Required. The HCFS URI of the main Python file to use as the driver. Must be a .py file. |
| `properties` | `map<string, string>` | Optional. A mapping of property names to values, used to configure PySpark. Properties that conflict with values set by the Dataproc API might be overwritten. Can include properties set in /etc/spark/conf/spark-defaults.conf and classes in user code. |
| `pythonFileUris` | `array<string>` | Optional. HCFS file URIs of Python files to pass to the PySpark framework. Supported file types: .py, .egg, and .zip. |

### `PySparkNotebookBatch` fields

| Field | Type | Description |
|---|---|---|
| `archiveUris` | `array<string>` | Optional. HCFS URIs of archives to be extracted into the working directory of each executor. Supported file types: .jar, .tar, .tar.gz, .tgz, and .zip. |
| `fileUris` | `array<string>` | Optional. HCFS URIs of files to be placed in the working directory of each executor |
| `jarFileUris` | `array<string>` | Optional. HCFS URIs of jar files to be added to the Spark CLASSPATH. |
| `notebookFileUri` | string | Required. The HCFS URI of the notebook file to execute. |
| `params` | `map<string, string>` | Optional. The parameters to pass to the notebook. |
| `pythonFileUris` | `array<string>` | Optional. HCFS URIs of Python files to pass to the PySpark framework. |

### `Quantiles` fields

| Field | Type | Description |
|---|---|---|
| `count` | string (int64) | — |
| `maximum` | string (int64) | — |
| `minimum` | string (int64) | — |
| `percentile25` | string (int64) | — |
| `percentile50` | string (int64) | — |
| `percentile75` | string (int64) | — |
| `sum` | string (int64) | — |

### `QueryList` fields

| Field | Type | Description |
|---|---|---|
| `queries` | `array<string>` | Required. The queries to execute. You do not need to end a query expression with a semicolon. Multiple queries can be specified in one string by separating each with a semicolon. Here is an example of a Dataproc API snippet that uses a QueryList to specify a HiveJob: "hiveJob": { "queryList": { "queries": \[ "query1", "query2", "query3;query4", \] } } |

### `RddDataDistribution` fields

| Field | Type | Description |
|---|---|---|
| `address` | string | — |
| `diskUsed` | string (int64) | — |
| `memoryRemaining` | string (int64) | — |
| `memoryUsed` | string (int64) | — |
| `offHeapMemoryRemaining` | string (int64) | — |
| `offHeapMemoryUsed` | string (int64) | — |
| `onHeapMemoryRemaining` | string (int64) | — |
| `onHeapMemoryUsed` | string (int64) | — |

### `RddOperationCluster` fields

| Field | Type | Description |
|---|---|---|
| `childClusters` | `array<RddOperationCluster>` | — |
| `childNodes` | `array<RddOperationNode>` | — |
| `name` | string | — |
| `rddClusterId` | string | — |

### `RddOperationEdge` fields

| Field | Type | Description |
|---|---|---|
| `fromId` | integer (int32) | — |
| `toId` | integer (int32) | — |

### `RddOperationGraph` fields

| Field | Type | Description |
|---|---|---|
| `edges` | `array<RddOperationEdge>` | — |
| `incomingEdges` | `array<RddOperationEdge>` | — |
| `outgoingEdges` | `array<RddOperationEdge>` | — |
| `rootCluster` | RddOperationCluster | — |
| `stageId` | string (int64) | — |

### `RddOperationNode` fields

| Field | Type | Description |
|---|---|---|
| `barrier` | boolean | — |
| `cached` | boolean | — |
| `callsite` | string | — |
| `name` | string | — |
| `nodeId` | integer (int32) | — |
| `outputDeterministicLevel` | string enum | — Values: `DETERMINISTIC_LEVEL_UNSPECIFIED`, `DETERMINISTIC_LEVEL_DETERMINATE`, `DETERMINISTIC_LEVEL_UNORDERED`, `DETERMINISTIC_LEVEL_INDETERMINATE`. |

### `RddPartitionInfo` fields

| Field | Type | Description |
|---|---|---|
| `blockName` | string | — |
| `diskUsed` | string (int64) | — |
| `executors` | `array<string>` | — |
| `memoryUsed` | string (int64) | — |
| `storageLevel` | string | — |

### `RddStorageInfo` fields

| Field | Type | Description |
|---|---|---|
| `dataDistribution` | `array<RddDataDistribution>` | — |
| `diskUsed` | string (int64) | — |
| `memoryUsed` | string (int64) | — |
| `name` | string | — |
| `numCachedPartitions` | integer (int32) | — |
| `numPartitions` | integer (int32) | — |
| `partitions` | `array<RddPartitionInfo>` | — |
| `rddStorageId` | integer (int32) | — |
| `storageLevel` | string | — |

### `RegexValidation` fields

| Field | Type | Description |
|---|---|---|
| `regexes` | `array<string>` | Required. RE2 regular expressions used to validate the parameter's value. The value must match the regex in its entirety (substring matches are not sufficient). |

### `RepairClusterRequest` fields

| Field | Type | Description |
|---|---|---|
| `cluster` | ClusterToRepair | Optional. Cluster to be repaired |
| `clusterUuid` | string | Optional. Specifying the cluster_uuid means the RPC will fail (with error NOT_FOUND) if a cluster with the specified UUID does not exist. |
| `dataprocSuperUser` | boolean | Optional. Whether the request is submitted by a super user. If true, IAM will check 'dataproc.clusters.repair' permission instead of 'dataproc.clusters.update' permission. This is to give Dataproc superuser the ability to repair clusters without granting the overly broad update permission. |
| `gracefulDecommissionTimeout` | string (google-duration) | Optional. Timeout for graceful YARN decommissioning. Graceful decommissioning facilitates the removal of cluster nodes without interrupting jobs in progress. The timeout specifies the amount of time to wait for jobs finish before forcefully removing nodes. The default timeout is 0 for forceful decommissioning, and the maximum timeout period is 1 day. (see JSON Mapping—Duration (https://developers.google.com/protocol-buffers/docs/proto3#json)).graceful_decommission_timeout is supported in image versions 1.2+. |
| `nodePools` | `array<NodePool>` | Optional. Node pools and corresponding repair action to be taken. All node pools should be unique in this request. i.e. Multiple entries for the same node pool id are not allowed. |
| `parentOperationId` | string | Optional. operation id of the parent operation sending the repair request |
| `requestId` | string | Optional. A unique ID used to identify the request. If the server receives two RepairClusterRequests with the same ID, the second request is ignored, and the first google.longrunning.Operation created and stored in the backend is returned.Recommendation: Set this value to a UUID (https://en.wikipedia.org/wiki/Universally_unique_identifier).The ID must contain only letters (a-z, A-Z), numbers (0-9), underscores (\_), and hyphens (-). The maximum length is 40 characters. |

### `RepairNodeGroupRequest` fields

| Field | Type | Description |
|---|---|---|
| `instanceNames` | `array<string>` | Required. Name of instances to be repaired. These instances must belong to specified node pool. |
| `repairAction` | string enum | Required. Repair action to take on specified resources of the node pool. Values: `REPAIR_ACTION_UNSPECIFIED`, `REPLACE`. |
| `requestId` | string | Optional. A unique ID used to identify the request. If the server receives two RepairNodeGroupRequest with the same ID, the second request is ignored and the first google.longrunning.Operation created and stored in the backend is returned.Recommendation: Set this value to a UUID (https://en.wikipedia.org/wiki/Universally_unique_identifier).The ID must contain only letters (a-z, A-Z), numbers (0-9), underscores (\_), and hyphens (-). The maximum length is 40 characters. |

### `RepositoryConfig` fields

| Field | Type | Description |
|---|---|---|
| `pypiRepositoryConfig` | PyPiRepositoryConfig | Optional. Configuration for PyPi repository. |

### `ReservationAffinity` fields

| Field | Type | Description |
|---|---|---|
| `consumeReservationType` | string enum | Optional. Type of reservation to consume Values: `TYPE_UNSPECIFIED`, `NO_RESERVATION`, `ANY_RESERVATION`, `SPECIFIC_RESERVATION`. |
| `key` | string | Optional. Corresponds to the label key of reservation resource. |
| `values` | `array<string>` | Optional. Corresponds to the label values of reservation resource. |

### `ResizeNodeGroupRequest` fields

| Field | Type | Description |
|---|---|---|
| `gracefulDecommissionTimeout` | string (google-duration) | Optional. Timeout for graceful YARN decommissioning. Graceful decommissioning (https://cloud.google.com/dataproc/docs/concepts/configuring-clusters/scaling-clusters#graceful_decommissioning) allows the removal of nodes from the Compute Engine node group without interrupting jobs in progress. This timeout specifies how long to wait for jobs in progress to finish before forcefully removing nodes (and potentially interrupting jobs). Default timeout is 0 (for forceful decommission), and the maximum allowed timeout is 1 day. (see JSON representation of Duration (https://developers.google.com/protocol-buffers/docs/proto3#json)).Only supported on Dataproc image versions 1.2 and higher. |
| `parentOperationId` | string | Optional. operation id of the parent operation sending the resize request |
| `requestId` | string | Optional. A unique ID used to identify the request. If the server receives two ResizeNodeGroupRequest (https://cloud.google.com/dataproc/docs/reference/rpc/google.cloud.dataproc.v1#google.cloud.dataproc.v1.ResizeNodeGroupRequests) with the same ID, the second request is ignored and the first google.longrunning.Operation created and stored in the backend is returned.Recommendation: Set this value to a UUID (https://en.wikipedia.org/wiki/Universally_unique_identifier).The ID must contain only letters (a-z, A-Z), numbers (0-9), underscores (\_), and hyphens (-). The maximum length is 40 characters. |
| `size` | integer (int32) | Required. The number of running instances for the node group to maintain. The group adds or removes instances to maintain the number of instances specified by this parameter. |

### `ResourceInformation` fields

| Field | Type | Description |
|---|---|---|
| `addresses` | `array<string>` | — |
| `name` | string | — |

### `ResourceProfileInfo` fields

| Field | Type | Description |
|---|---|---|
| `executorResources` | `map<string, ExecutorResourceRequest>` | — |
| `resourceProfileId` | integer (int32) | — |
| `taskResources` | `map<string, TaskResourceRequest>` | — |

### `RuntimeConfig` fields

| Field | Type | Description |
|---|---|---|
| `autotuningConfig` | AutotuningConfig | Optional. Autotuning configuration of the workload. |
| `cohort` | string | Optional. Cohort identifier. Identifies families of the workloads that have the same shape, for example, daily ETL jobs. |
| `containerImage` | string | Optional. Optional custom container image for the job runtime environment. If not specified, a default container image will be used. |
| `properties` | `map<string, string>` | Optional. A mapping of property names to values, which are used to configure workload execution. |
| `repositoryConfig` | RepositoryConfig | Optional. Dependency repository configuration. |
| `version` | string | Optional. Version of the batch runtime. |

### `RuntimeInfo` fields

| Field | Type | Description |
|---|---|---|
| `approximateUsage` | UsageMetrics | Output only. Approximate workload resource usage, calculated when the workload completes (see Dataproc Serverless pricing (https://cloud.google.com/dataproc-serverless/pricing)).Note: This metric calculation may change in the future, for example, to capture cumulative workload resource consumption during workload execution (see the Dataproc Serverless release notes (https://cloud.google.com/dataproc-serverless/docs/release-notes) for announcements, changes, fixes and other Dataproc developments). |
| `cohortInfo` | CohortInfo | Output only. Information about the cohort that the workload belongs to. |
| `currentUsage` | UsageSnapshot | Output only. Snapshot of current workload resource usage. |
| `diagnosticOutputUri` | string | Output only. A URI pointing to the location of the diagnostics tarball. |
| `endpoints` | `map<string, string>` | Output only. Map of remote access endpoints (such as web interfaces and APIs) to their URIs. |
| `outputUri` | string | Output only. A URI pointing to the location of the stdout and stderr of the workload. |
| `propertiesInfo` | PropertiesInfo | Optional. Properties of the workload organized by origin. |

### `SchedulingConfig` fields

| Field | Type | Description |
|---|---|---|
| `requestedRunDuration` | string (google-duration) | Optional. Required lifetime of the resources, once provisioned. Min 10 mins, Max/Default 7 days . Note that the cluster can still be deleted before reaching this time. This time is a maximum amount of time before the cluster is forcibly deleted. Lower times are more likely to start running sooner. |
| `schedulingTimeout` | string (google-duration) | Optional. How long to wait for worker resources to be allocated before failing the cluster creation request. Max/Default value: 13 days |

### `SearchSessionSparkApplicationExecutorStageSummaryResponse` fields

| Field | Type | Description |
|---|---|---|
| `nextPageToken` | string | This token is included in the response if there are more results to fetch. To fetch additional results, provide this value as the page_token in a subsequent SearchSessionSparkApplicationExecutorStageSummaryRequest. |
| `sparkApplicationStageExecutors` | `array<ExecutorStageSummary>` | Details about executors used by the application stage. |

### `SearchSessionSparkApplicationExecutorsResponse` fields

| Field | Type | Description |
|---|---|---|
| `nextPageToken` | string | This token is included in the response if there are more results to fetch. To fetch additional results, provide this value as the page_token in a subsequent SearchSessionSparkApplicationExecutorsRequest. |
| `sparkApplicationExecutors` | `array<ExecutorSummary>` | Details about executors used by the application. |

### `SearchSessionSparkApplicationJobsResponse` fields

| Field | Type | Description |
|---|---|---|
| `nextPageToken` | string | This token is included in the response if there are more results to fetch. To fetch additional results, provide this value as the page_token in a subsequent SearchSessionSparkApplicationJobsRequest. |
| `sparkApplicationJobs` | `array<JobData>` | Output only. Data corresponding to a spark job. |

### `SearchSessionSparkApplicationNativeSqlQueriesResponse` fields

| Field | Type | Description |
|---|---|---|
| `nextPageToken` | string | This token is included in the response if there are more results to fetch. To fetch additional results, provide this value as the page_token in a subsequent SearchSessionSparkApplicationSqlQueriesRequest. |
| `sparkApplicationNativeSqlQueries` | `array<NativeSqlExecutionUiData>` | Output only. Native SQL Execution Data |

### `SearchSessionSparkApplicationSqlQueriesResponse` fields

| Field | Type | Description |
|---|---|---|
| `nextPageToken` | string | This token is included in the response if there are more results to fetch. To fetch additional results, provide this value as the page_token in a subsequent SearchSessionSparkApplicationSqlQueriesRequest. |
| `sparkApplicationSqlQueries` | `array<SqlExecutionUiData>` | Output only. SQL Execution Data |

### `SearchSessionSparkApplicationStageAttemptTasksResponse` fields

| Field | Type | Description |
|---|---|---|
| `nextPageToken` | string | This token is included in the response if there are more results to fetch. To fetch additional results, provide this value as the page_token in a subsequent SearchSessionSparkApplicationStageAttemptTasksRequest. |
| `sparkApplicationStageAttemptTasks` | `array<TaskData>` | Output only. Data corresponding to tasks created by spark. |

### `SearchSessionSparkApplicationStageAttemptsResponse` fields

| Field | Type | Description |
|---|---|---|
| `nextPageToken` | string | This token is included in the response if there are more results to fetch. To fetch additional results, provide this value as the page_token in a subsequent SearchSessionSparkApplicationStageAttemptsRequest. |
| `sparkApplicationStageAttempts` | `array<StageData>` | Output only. Data corresponding to a stage attempts |

### `SearchSessionSparkApplicationStagesResponse` fields

| Field | Type | Description |
|---|---|---|
| `nextPageToken` | string | This token is included in the response if there are more results to fetch. To fetch additional results, provide this value as the page_token in a subsequent SearchSessionSparkApplicationStages. |
| `sparkApplicationStages` | `array<StageData>` | Output only. Data corresponding to a stage. |

### `SearchSessionSparkApplicationsResponse` fields

| Field | Type | Description |
|---|---|---|
| `nextPageToken` | string | This token is included in the response if there are more results to fetch. To fetch additional results, provide this value as the page_token in a subsequent SearchSessionSparkApplicationsRequest. |
| `sparkApplications` | `array<SparkApplication>` | Output only. High level information corresponding to an application. |

### `SearchSparkApplicationExecutorStageSummaryResponse` fields

| Field | Type | Description |
|---|---|---|
| `nextPageToken` | string | This token is included in the response if there are more results to fetch. To fetch additional results, provide this value as the page_token in a subsequent SearchSparkApplicationExecutorsListRequest. |
| `sparkApplicationStageExecutors` | `array<ExecutorStageSummary>` | Details about executors used by the application stage. |

### `SearchSparkApplicationExecutorsResponse` fields

| Field | Type | Description |
|---|---|---|
| `nextPageToken` | string | This token is included in the response if there are more results to fetch. To fetch additional results, provide this value as the page_token in a subsequent SearchSparkApplicationExecutorsListRequest. |
| `sparkApplicationExecutors` | `array<ExecutorSummary>` | Details about executors used by the application. |

### `SearchSparkApplicationJobsResponse` fields

| Field | Type | Description |
|---|---|---|
| `nextPageToken` | string | This token is included in the response if there are more results to fetch. To fetch additional results, provide this value as the page_token in a subsequent SearchSparkApplicationJobsRequest. |
| `sparkApplicationJobs` | `array<JobData>` | Output only. Data corresponding to a spark job. |

### `SearchSparkApplicationNativeSqlQueriesResponse` fields

| Field | Type | Description |
|---|---|---|
| `nextPageToken` | string | This token is included in the response if there are more results to fetch. To fetch additional results, provide this value as the page_token in a subsequent SearchSparkApplicationNativeSqlQueriesRequest. |
| `sparkApplicationNativeSqlQueries` | `array<NativeSqlExecutionUiData>` | Output only. Native SQL Execution Data |

### `SearchSparkApplicationSqlQueriesResponse` fields

| Field | Type | Description |
|---|---|---|
| `nextPageToken` | string | This token is included in the response if there are more results to fetch. To fetch additional results, provide this value as the page_token in a subsequent SearchSparkApplicationSqlQueriesRequest. |
| `sparkApplicationSqlQueries` | `array<SqlExecutionUiData>` | Output only. SQL Execution Data |

### `SearchSparkApplicationStageAttemptTasksResponse` fields

| Field | Type | Description |
|---|---|---|
| `nextPageToken` | string | This token is included in the response if there are more results to fetch. To fetch additional results, provide this value as the page_token in a subsequent ListSparkApplicationStageAttemptTasksRequest. |
| `sparkApplicationStageAttemptTasks` | `array<TaskData>` | Output only. Data corresponding to tasks created by spark. |

### `SearchSparkApplicationStageAttemptsResponse` fields

| Field | Type | Description |
|---|---|---|
| `nextPageToken` | string | This token is included in the response if there are more results to fetch. To fetch additional results, provide this value as the page_token in a subsequent ListSparkApplicationStageAttemptsRequest. |
| `sparkApplicationStageAttempts` | `array<StageData>` | Output only. Data corresponding to a stage attempts |

### `SearchSparkApplicationStagesResponse` fields

| Field | Type | Description |
|---|---|---|
| `nextPageToken` | string | This token is included in the response if there are more results to fetch. To fetch additional results, provide this value as the page_token in a subsequent SearchSparkApplicationStages. |
| `sparkApplicationStages` | `array<StageData>` | Output only. Data corresponding to a stage. |

### `SearchSparkApplicationsResponse` fields

| Field | Type | Description |
|---|---|---|
| `nextPageToken` | string | This token is included in the response if there are more results to fetch. To fetch additional results, provide this value as the page_token in a subsequent SearchSparkApplicationsRequest. |
| `sparkApplications` | `array<SparkApplication>` | Output only. High level information corresponding to an application. |

### `SecurityConfig` fields

| Field | Type | Description |
|---|---|---|
| `identityConfig` | IdentityConfig | Optional. Identity related configuration, including service account based secure multi-tenancy user mappings. |
| `kerberosConfig` | KerberosConfig | Optional. Kerberos related configuration. |

### `Session` fields

| Field | Type | Description |
|---|---|---|
| `createTime` | string (google-datetime) | Output only. The time when the session was created. |
| `creator` | string | Output only. The email address of the user who created the session. |
| `environmentConfig` | EnvironmentConfig | Optional. Environment configuration for the session execution. |
| `jupyterSession` | JupyterConfig | Optional. Jupyter session config. |
| `labels` | `map<string, string>` | Optional. The labels to associate with the session. Label keys must contain 1 to 63 characters, and must conform to RFC 1035 (https://www.ietf.org/rfc/rfc1035.txt). Label values may be empty, but, if present, must contain 1 to 63 characters, and must conform to RFC 1035 (https://www.ietf.org/rfc/rfc1035.txt). No more than 32 labels can be associated with a session. |
| `name` | string | Identifier. The resource name of the session. |
| `runtimeConfig` | RuntimeConfig | Optional. Runtime configuration for the session execution. |
| `runtimeInfo` | RuntimeInfo | Output only. Runtime information about session execution. |
| `sessionTemplate` | string | Optional. The session template used by the session.Resource names and short template IDs are valid. Examples: \* projects/\[project_id\]/locations/\[dataproc_region\]/sessionTemplates/\[template_id\] \* \[template_id\]The template must be in the same project and Dataproc region as the session. |
| `sparkConnectSession` | SparkConnectConfig | Optional. Spark connect session config. |
| `state` | string enum | Output only. A state of the session. Values: `STATE_UNSPECIFIED`, `CREATING`, `ACTIVE`, `TERMINATING`, `TERMINATED`, `FAILED`. |
| `stateHistory` | `array<SessionStateHistory>` | Output only. Historical state information for the session. |
| `stateMessage` | string | Output only. Session state details, such as the failure description if the state is FAILED. |
| `stateTime` | string (google-datetime) | Output only. The time when the session entered the current state. |
| `user` | string | Optional. The email address of the user who owns the session. |
| `uuid` | string | Output only. A session UUID (Unique Universal Identifier). The service generates this value when it creates the session. |

### `SessionOperationMetadata` fields

| Field | Type | Description |
|---|---|---|
| `createTime` | string (google-datetime) | The time when the operation was created. |
| `description` | string | Short description of the operation. |
| `doneTime` | string (google-datetime) | The time when the operation was finished. |
| `labels` | `map<string, string>` | Labels associated with the operation. |
| `operationType` | string enum | The operation type. Values: `SESSION_OPERATION_TYPE_UNSPECIFIED`, `CREATE`, `TERMINATE`, `DELETE`. |
| `session` | string | Name of the session for the operation. |
| `sessionUuid` | string | Session UUID for the operation. |
| `warnings` | `array<string>` | Warnings encountered during operation execution. |

### `SessionStateHistory` fields

| Field | Type | Description |
|---|---|---|
| `state` | string enum | Output only. The state of the session at this point in the session history. Values: `STATE_UNSPECIFIED`, `CREATING`, `ACTIVE`, `TERMINATING`, `TERMINATED`, `FAILED`. |
| `stateMessage` | string | Output only. Details about the state at this point in the session history. |
| `stateStartTime` | string (google-datetime) | Output only. The time when the session entered the historical state. |

### `SessionTemplate` fields

| Field | Type | Description |
|---|---|---|
| `createTime` | string (google-datetime) | Output only. The time when the template was created. |
| `creator` | string | Output only. The email address of the user who created the template. |
| `description` | string | Optional. Brief description of the template. |
| `displayName` | string | Optional. User-friendly display name for the session template. Can be up to 63 characters. |
| `environmentConfig` | EnvironmentConfig | Optional. Environment configuration for session execution. |
| `jupyterSession` | JupyterConfig | Optional. Jupyter session config. |
| `labels` | `map<string, string>` | Optional. Labels to associate with sessions created using this template. Label keys must contain 1 to 63 characters, and must conform to RFC 1035 (https://www.ietf.org/rfc/rfc1035.txt). Label values can be empty, but, if present, must contain 1 to 63 characters and conform to RFC 1035 (https://www.ietf.org/rfc/rfc1035.txt). No more than 32 labels can be associated with a session. |
| `name` | string | Required. Identifier. The resource name of the session template. |
| `runtimeConfig` | RuntimeConfig | Optional. Runtime configuration for session execution. |
| `sparkConnectSession` | SparkConnectConfig | Optional. Spark connect session config. |
| `updateTime` | string (google-datetime) | Output only. The time the template was last updated. |
| `uuid` | string | Output only. A session template UUID (Unique Universal Identifier). The service generates this value when it creates the session template. |

### `SetIamPolicyRequest` fields

| Field | Type | Description |
|---|---|---|
| `policy` | Policy | REQUIRED: The complete policy to be applied to the resource. The size of the policy is limited to a few 10s of KB. An empty policy is a valid policy but certain Google Cloud services (such as Projects) might reject them. |

### `ShieldedInstanceConfig` fields

| Field | Type | Description |
|---|---|---|
| `enableIntegrityMonitoring` | boolean | Optional. Defines whether instances have integrity monitoring enabled. |
| `enableSecureBoot` | boolean | Optional. Defines whether instances have Secure Boot enabled. |
| `enableVtpm` | boolean | Optional. Defines whether instances have the vTPM enabled. |

### `ShufflePushReadMetrics` fields

| Field | Type | Description |
|---|---|---|
| `corruptMergedBlockChunks` | string (int64) | — |
| `localMergedBlocksFetched` | string (int64) | — |
| `localMergedBytesRead` | string (int64) | — |
| `localMergedChunksFetched` | string (int64) | — |
| `mergedFetchFallbackCount` | string (int64) | — |
| `remoteMergedBlocksFetched` | string (int64) | — |
| `remoteMergedBytesRead` | string (int64) | — |
| `remoteMergedChunksFetched` | string (int64) | — |
| `remoteMergedReqsDuration` | string (int64) | — |

### `ShufflePushReadQuantileMetrics` fields

| Field | Type | Description |
|---|---|---|
| `corruptMergedBlockChunks` | Quantiles | — |
| `localMergedBlocksFetched` | Quantiles | — |
| `localMergedBytesRead` | Quantiles | — |
| `localMergedChunksFetched` | Quantiles | — |
| `mergedFetchFallbackCount` | Quantiles | — |
| `remoteMergedBlocksFetched` | Quantiles | — |
| `remoteMergedBytesRead` | Quantiles | — |
| `remoteMergedChunksFetched` | Quantiles | — |
| `remoteMergedReqsDuration` | Quantiles | — |

### `ShuffleReadMetrics` fields

| Field | Type | Description |
|---|---|---|
| `fetchWaitTimeMillis` | string (int64) | — |
| `localBlocksFetched` | string (int64) | — |
| `localBytesRead` | string (int64) | — |
| `recordsRead` | string (int64) | — |
| `remoteBlocksFetched` | string (int64) | — |
| `remoteBytesRead` | string (int64) | — |
| `remoteBytesReadToDisk` | string (int64) | — |
| `remoteReqsDuration` | string (int64) | — |
| `shufflePushReadMetrics` | ShufflePushReadMetrics | — |

### `ShuffleReadQuantileMetrics` fields

| Field | Type | Description |
|---|---|---|
| `fetchWaitTimeMillis` | Quantiles | — |
| `localBlocksFetched` | Quantiles | — |
| `readBytes` | Quantiles | — |
| `readRecords` | Quantiles | — |
| `remoteBlocksFetched` | Quantiles | — |
| `remoteBytesRead` | Quantiles | — |
| `remoteBytesReadToDisk` | Quantiles | — |
| `remoteReqsDuration` | Quantiles | — |
| `shufflePushReadMetrics` | ShufflePushReadQuantileMetrics | — |
| `totalBlocksFetched` | Quantiles | — |

### `ShuffleWriteMetrics` fields

| Field | Type | Description |
|---|---|---|
| `bytesWritten` | string (int64) | — |
| `recordsWritten` | string (int64) | — |
| `writeTimeNanos` | string (int64) | — |

### `ShuffleWriteQuantileMetrics` fields

| Field | Type | Description |
|---|---|---|
| `writeBytes` | Quantiles | — |
| `writeRecords` | Quantiles | — |
| `writeTimeNanos` | Quantiles | — |

### `SinkProgress` fields

| Field | Type | Description |
|---|---|---|
| `description` | string | — |
| `metrics` | `map<string, string>` | — |
| `numOutputRows` | string (int64) | — |

### `SoftwareConfig` fields

| Field | Type | Description |
|---|---|---|
| `imageVersion` | string | Optional. The version of software inside the cluster. It must be one of the supported Image Versions (https://cloud.google.com/dataproc/docs/concepts/versioning/dataproc-versions#supported-dataproc-image-versions), such as "1.2" (including a subminor version, such as "1.2.29"), or the "preview" version (https://cloud.google.com/dataproc/docs/concepts/versioning/dataproc-versions#other_versions). If unspecified, it defaults to the latest Debian version. |
| `optionalComponents` | `array<string enum>` | Optional. The set of components to activate on the cluster. Values: `COMPONENT_UNSPECIFIED`, `ALLOYDB_CONNECTOR`, `ANACONDA`, `DELTA`, `DOCKER`, `DRUID`, `FLINK`, `HBASE`, `HIVE_WEBHCAT`, `HUDI`, `ICEBERG`, `JUPYTER`, `PIG`, `PRESTO`, `TRINO`, `RANGER`, `SOLR`, `ZEPPELIN`, `ZOOKEEPER`, `JUPYTER_KERNEL_GATEWAY`. |
| `properties` | `map<string, string>` | Optional. The properties to set on daemon config files.Property keys are specified in prefix:property format, for example core:hadoop.tmp.dir. The following are supported prefixes and their mappings: capacity-scheduler: capacity-scheduler.xml core: core-site.xml distcp: distcp-default.xml hdfs: hdfs-site.xml hive: hive-site.xml mapred: mapred-site.xml pig: pig.properties spark: spark-defaults.conf yarn: yarn-site.xmlFor more information, see Cluster properties (https://cloud.google.com/dataproc/docs/concepts/cluster-properties). |

### `SourceProgress` fields

| Field | Type | Description |
|---|---|---|
| `description` | string | — |
| `endOffset` | string | — |
| `inputRowsPerSecond` | number (double) | — |
| `latestOffset` | string | — |
| `metrics` | `map<string, string>` | — |
| `numInputRows` | string (int64) | — |
| `processedRowsPerSecond` | number (double) | — |
| `startOffset` | string | — |

### `SparkApplication` fields

| Field | Type | Description |
|---|---|---|
| `application` | ApplicationInfo | Output only. High level information corresponding to an application. |
| `name` | string | Identifier. Name of the spark application |

### `SparkBatch` fields

| Field | Type | Description |
|---|---|---|
| `archiveUris` | `array<string>` | Optional. HCFS URIs of archives to be extracted into the working directory of each executor. Supported file types: .jar, .tar, .tar.gz, .tgz, and .zip. |
| `args` | `array<string>` | Optional. The arguments to pass to the driver. Do not include arguments that can be set as batch properties, such as --conf, since a collision can occur that causes an incorrect batch submission. |
| `fileUris` | `array<string>` | Optional. HCFS URIs of files to be placed in the working directory of each executor. |
| `jarFileUris` | `array<string>` | Optional. HCFS URIs of jar files to add to the classpath of the Spark driver and tasks. |
| `mainClass` | string | Optional. The name of the driver main class. The jar file that contains the class must be in the classpath or specified in jar_file_uris. |
| `mainJarFileUri` | string | Optional. The HCFS URI of the jar file that contains the main class. |

### `SparkConnectExecutionInfo` fields

| Field | Type | Description |
|---|---|---|
| `closeTimestamp` | string (int64) | Timestamp when the execution was closed. |
| `detail` | string | Detailed information about the execution. |
| `finishTimestamp` | string (int64) | Timestamp when the execution finished. |
| `jobIds` | `array<string>` | Optional. List of job ids associated with the execution. |
| `jobTag` | string | Required. Job tag of the execution. |
| `operationId` | string | Unique identifier for the operation. |
| `sessionId` | string | Required. Session ID, ties the execution to a specific Spark Connect session. |
| `sparkSessionTags` | `array<string>` | Optional. Tags associated with the Spark session. |
| `sqlExecIds` | `array<string>` | Optional. List of sql execution ids associated with the execution. |
| `startTimestamp` | string (int64) | Timestamp when the execution started. |
| `state` | string enum | Output only. Current state of the execution. Values: `EXECUTION_STATE_UNKNOWN`, `EXECUTION_STATE_STARTED`, `EXECUTION_STATE_COMPILED`, `EXECUTION_STATE_READY`, `EXECUTION_STATE_CANCELED`, `EXECUTION_STATE_FAILED`, `EXECUTION_STATE_FINISHED`, `EXECUTION_STATE_CLOSED`. |
| `statement` | string | statement of the execution. |
| `userId` | string | User ID of the user who started the execution. |

### `SparkConnectSessionInfo` fields

| Field | Type | Description |
|---|---|---|
| `finishTimestamp` | string (int64) | Timestamp when the session finished. |
| `sessionId` | string | Required. Session ID of the session. |
| `startTimestamp` | string (int64) | Timestamp when the session started. |
| `totalExecution` | string (int64) | Optional. Total number of executions in the session. |
| `userId` | string | User ID of the user who started the session. |

### `SparkHistoryServerConfig` fields

| Field | Type | Description |
|---|---|---|
| `dataprocCluster` | string | Optional. Resource name of an existing Dataproc Cluster to act as a Spark History Server for the workload.Example: projects/\[project_id\]/regions/\[region\]/clusters/\[cluster_name\] |

### `SparkJob` fields

| Field | Type | Description |
|---|---|---|
| `archiveUris` | `array<string>` | Optional. HCFS URIs of archives to be extracted into the working directory of each executor. Supported file types: .jar, .tar, .tar.gz, .tgz, and .zip. |
| `args` | `array<string>` | Optional. The arguments to pass to the driver. Do not include arguments, such as --conf, that can be set as job properties, since a collision may occur that causes an incorrect job submission. |
| `fileUris` | `array<string>` | Optional. HCFS URIs of files to be placed in the working directory of each executor. Useful for naively parallel tasks. |
| `jarFileUris` | `array<string>` | Optional. HCFS URIs of jar files to add to the CLASSPATHs of the Spark driver and tasks. |
| `loggingConfig` | LoggingConfig | Optional. The runtime log config for job execution. |
| `mainClass` | string | The name of the driver's main class. The jar file that contains the class must be in the default CLASSPATH or specified in SparkJob.jar_file_uris. |
| `mainJarFileUri` | string | The HCFS URI of the jar file that contains the main class. |
| `properties` | `map<string, string>` | Optional. A mapping of property names to values, used to configure Spark. Properties that conflict with values set by the Dataproc API might be overwritten. Can include properties set in /etc/spark/conf/spark-defaults.conf and classes in user code. |

### `SparkPlanGraph` fields

| Field | Type | Description |
|---|---|---|
| `edges` | `array<SparkPlanGraphEdge>` | — |
| `executionId` | string (int64) | — |
| `nodes` | `array<SparkPlanGraphNodeWrapper>` | — |

### `SparkPlanGraphCluster` fields

| Field | Type | Description |
|---|---|---|
| `desc` | string | — |
| `metadata` | `map<string, string>` | Optional. Additional metadata for the spark plan graph cluster. |
| `metrics` | `array<SqlPlanMetric>` | — |
| `name` | string | — |
| `nodes` | `array<SparkPlanGraphNodeWrapper>` | — |
| `sparkPlanGraphClusterId` | string (int64) | — |

### `SparkPlanGraphEdge` fields

| Field | Type | Description |
|---|---|---|
| `fromId` | string (int64) | — |
| `toId` | string (int64) | — |

### `SparkPlanGraphNode` fields

| Field | Type | Description |
|---|---|---|
| `desc` | string | — |
| `metadata` | `map<string, string>` | Optional. Additional metadata for the spark plan graph cluster. |
| `metrics` | `array<SqlPlanMetric>` | — |
| `name` | string | — |
| `sparkPlanGraphNodeId` | string (int64) | — |

### `SparkPlanGraphNodeWrapper` fields

| Field | Type | Description |
|---|---|---|
| `cluster` | SparkPlanGraphCluster | — |
| `node` | SparkPlanGraphNode | — |

### `SparkRBatch` fields

| Field | Type | Description |
|---|---|---|
| `archiveUris` | `array<string>` | Optional. HCFS URIs of archives to be extracted into the working directory of each executor. Supported file types: .jar, .tar, .tar.gz, .tgz, and .zip. |
| `args` | `array<string>` | Optional. The arguments to pass to the Spark driver. Do not include arguments that can be set as batch properties, such as --conf, since a collision can occur that causes an incorrect batch submission. |
| `fileUris` | `array<string>` | Optional. HCFS URIs of files to be placed in the working directory of each executor. |
| `mainRFileUri` | string | Required. The HCFS URI of the main R file to use as the driver. Must be a .R or .r file. |

### `SparkRJob` fields

| Field | Type | Description |
|---|---|---|
| `archiveUris` | `array<string>` | Optional. HCFS URIs of archives to be extracted into the working directory of each executor. Supported file types: .jar, .tar, .tar.gz, .tgz, and .zip. |
| `args` | `array<string>` | Optional. The arguments to pass to the driver. Do not include arguments, such as --conf, that can be set as job properties, since a collision may occur that causes an incorrect job submission. |
| `fileUris` | `array<string>` | Optional. HCFS URIs of files to be placed in the working directory of each executor. Useful for naively parallel tasks. |
| `loggingConfig` | LoggingConfig | Optional. The runtime log config for job execution. |
| `mainRFileUri` | string | Required. The HCFS URI of the main R file to use as the driver. Must be a .R file. |
| `properties` | `map<string, string>` | Optional. A mapping of property names to values, used to configure SparkR. Properties that conflict with values set by the Dataproc API might be overwritten. Can include properties set in /etc/spark/conf/spark-defaults.conf and classes in user code. |

### `SparkRuntimeInfo` fields

| Field | Type | Description |
|---|---|---|
| `javaHome` | string | — |
| `javaVersion` | string | — |
| `scalaVersion` | string | — |

### `SparkSqlBatch` fields

| Field | Type | Description |
|---|---|---|
| `jarFileUris` | `array<string>` | Optional. HCFS URIs of jar files to be added to the Spark CLASSPATH. |
| `queryFileUri` | string | Required. The HCFS URI of the script that contains Spark SQL queries to execute. |
| `queryVariables` | `map<string, string>` | Optional. Mapping of query variable names to values (equivalent to the Spark SQL command: SET name="value";). |

### `SparkSqlJob` fields

| Field | Type | Description |
|---|---|---|
| `jarFileUris` | `array<string>` | Optional. HCFS URIs of jar files to be added to the Spark CLASSPATH. |
| `loggingConfig` | LoggingConfig | Optional. The runtime log config for job execution. |
| `properties` | `map<string, string>` | Optional. A mapping of property names to values, used to configure Spark SQL's SparkConf. Properties that conflict with values set by the Dataproc API might be overwritten. |
| `queryFileUri` | string | The HCFS URI of the script that contains SQL queries. |
| `queryList` | QueryList | A list of queries. |
| `scriptVariables` | `map<string, string>` | Optional. Mapping of query variable names to values (equivalent to the Spark SQL command: SET name="value";). |

### `SparkStandaloneAutoscalingConfig` fields

| Field | Type | Description |
|---|---|---|
| `gracefulDecommissionTimeout` | string (google-duration) | Required. Timeout for Spark graceful decommissioning of spark workers. Specifies the duration to wait for spark worker to complete spark decommissioning tasks before forcefully removing workers. Only applicable to downscaling operations.Bounds: 0s, 1d. |
| `removeOnlyIdleWorkers` | boolean | Optional. Remove only idle workers when scaling down cluster |
| `scaleDownFactor` | number (double) | Required. Fraction of required executors to remove from Spark Serverless clusters. A scale-down factor of 1.0 will result in scaling down so that there are no more executors for the Spark Job.(more aggressive scaling). A scale-down factor closer to 0 will result in a smaller magnitude of scaling donw (less aggressive scaling).Bounds: 0.0, 1.0. |
| `scaleDownMinWorkerFraction` | number (double) | Optional. Minimum scale-down threshold as a fraction of total cluster size before scaling occurs. For example, in a 20-worker cluster, a threshold of 0.1 means the autoscaler must recommend at least a 2 worker scale-down for the cluster to scale. A threshold of 0 means the autoscaler will scale down on any recommended change.Bounds: 0.0, 1.0. Default: 0.0. |
| `scaleUpFactor` | number (double) | Required. Fraction of required workers to add to Spark Standalone clusters. A scale-up factor of 1.0 will result in scaling up so that there are no more required workers for the Spark Job (more aggressive scaling). A scale-up factor closer to 0 will result in a smaller magnitude of scaling up (less aggressive scaling).Bounds: 0.0, 1.0. |
| `scaleUpMinWorkerFraction` | number (double) | Optional. Minimum scale-up threshold as a fraction of total cluster size before scaling occurs. For example, in a 20-worker cluster, a threshold of 0.1 means the autoscaler must recommend at least a 2-worker scale-up for the cluster to scale. A threshold of 0 means the autoscaler will scale up on any recommended change.Bounds: 0.0, 1.0. Default: 0.0. |

### `SparkWrapperObject` fields

| Field | Type | Description |
|---|---|---|
| `appSummary` | AppSummary | — |
| `applicationEnvironmentInfo` | ApplicationEnvironmentInfo | — |
| `applicationId` | string | Application Id created by Spark. |
| `applicationInfo` | ApplicationInfo | — |
| `eventTimestamp` | string (google-datetime) | VM Timestamp associated with the data object. |
| `executorStageSummary` | ExecutorStageSummary | — |
| `executorSummary` | ExecutorSummary | — |
| `jobData` | JobData | — |
| `nativeBuildInfoUiData` | NativeBuildInfoUiData | Native Build Info |
| `nativeSqlExecutionUiData` | NativeSqlExecutionUiData | Native SQL Execution Info |
| `poolData` | PoolData | — |
| `processSummary` | ProcessSummary | — |
| `rddOperationGraph` | RddOperationGraph | — |
| `rddStorageInfo` | RddStorageInfo | — |
| `resourceProfileInfo` | ResourceProfileInfo | — |
| `sparkConnectExecutionInfo` | SparkConnectExecutionInfo | Spark Connect Execution Info |
| `sparkConnectSessionInfo` | SparkConnectSessionInfo | Spark Connect Session Info |
| `sparkPlanGraph` | SparkPlanGraph | — |
| `speculationStageSummary` | SpeculationStageSummary | — |
| `sqlExecutionUiData` | SqlExecutionUiData | — |
| `stageData` | StageData | — |
| `streamBlockData` | StreamBlockData | — |
| `streamingQueryData` | StreamingQueryData | — |
| `streamingQueryProgress` | StreamingQueryProgress | — |
| `taskData` | TaskData | — |

### `SpeculationStageSummary` fields

| Field | Type | Description |
|---|---|---|
| `numActiveTasks` | integer (int32) | — |
| `numCompletedTasks` | integer (int32) | — |
| `numFailedTasks` | integer (int32) | — |
| `numKilledTasks` | integer (int32) | — |
| `numTasks` | integer (int32) | — |
| `stageAttemptId` | integer (int32) | — |
| `stageId` | string (int64) | — |

### `SqlExecutionUiData` fields

| Field | Type | Description |
|---|---|---|
| `completionTime` | string (google-datetime) | — |
| `description` | string | — |
| `details` | string | — |
| `errorMessage` | string | — |
| `executionId` | string (int64) | — |
| `jobs` | `map<string, string enum>` | — |
| `metricValues` | `map<string, string>` | — |
| `metricValuesIsNull` | boolean | — |
| `metrics` | `array<SqlPlanMetric>` | — |
| `modifiedConfigs` | `map<string, string>` | — |
| `physicalPlanDescription` | string | — |
| `rootExecutionId` | string (int64) | — |
| `stages` | `array<string (int64)>` | — |
| `submissionTime` | string (google-datetime) | — |

### `SqlPlanMetric` fields

| Field | Type | Description |
|---|---|---|
| `accumulatorId` | string (int64) | — |
| `metricType` | string | — |
| `name` | string | — |

### `StageAttemptTasksSummary` fields

| Field | Type | Description |
|---|---|---|
| `applicationId` | string | — |
| `numFailedTasks` | integer (int32) | — |
| `numKilledTasks` | integer (int32) | — |
| `numPendingTasks` | integer (int32) | — |
| `numRunningTasks` | integer (int32) | — |
| `numSuccessTasks` | integer (int32) | — |
| `numTasks` | integer (int32) | — |
| `stageAttemptId` | integer (int32) | — |
| `stageId` | string (int64) | — |

### `StageData` fields

| Field | Type | Description |
|---|---|---|
| `accumulatorUpdates` | `array<AccumulableInfo>` | — |
| `completionTime` | string (google-datetime) | — |
| `description` | string | — |
| `details` | string | — |
| `executorMetricsDistributions` | ExecutorMetricsDistributions | — |
| `executorSummary` | `map<string, ExecutorStageSummary>` | — |
| `failureReason` | string | — |
| `firstTaskLaunchedTime` | string (google-datetime) | — |
| `isShufflePushEnabled` | boolean | — |
| `jobIds` | `array<string (int64)>` | — |
| `killedTasksSummary` | `map<string, integer (int32)>` | — |
| `locality` | `map<string, string (int64)>` | — |
| `name` | string | — |
| `numActiveTasks` | integer (int32) | — |
| `numCompleteTasks` | integer (int32) | — |
| `numCompletedIndices` | integer (int32) | — |
| `numFailedTasks` | integer (int32) | — |
| `numKilledTasks` | integer (int32) | — |
| `numTasks` | integer (int32) | — |
| `parentStageIds` | `array<string (int64)>` | — |
| `peakExecutorMetrics` | ExecutorMetrics | — |
| `rddIds` | `array<string (int64)>` | — |
| `resourceProfileId` | integer (int32) | — |
| `schedulingPool` | string | — |
| `shuffleMergersCount` | integer (int32) | — |
| `speculationSummary` | SpeculationStageSummary | — |
| `stageAttemptId` | integer (int32) | — |
| `stageId` | string (int64) | — |
| `stageMetrics` | StageMetrics | — |
| `status` | string enum | — Values: `STAGE_STATUS_UNSPECIFIED`, `STAGE_STATUS_ACTIVE`, `STAGE_STATUS_COMPLETE`, `STAGE_STATUS_FAILED`, `STAGE_STATUS_PENDING`, `STAGE_STATUS_SKIPPED`. |
| `submissionTime` | string (google-datetime) | — |
| `taskQuantileMetrics` | TaskQuantileMetrics | Summary metrics fields. These are included in response only if present in summary_metrics_mask field in request |
| `tasks` | `map<string, TaskData>` | — |

### `StageInputMetrics` fields

| Field | Type | Description |
|---|---|---|
| `bytesRead` | string (int64) | — |
| `recordsRead` | string (int64) | — |

### `StageMetrics` fields

| Field | Type | Description |
|---|---|---|
| `diskBytesSpilled` | string (int64) | — |
| `executorCpuTimeNanos` | string (int64) | — |
| `executorDeserializeCpuTimeNanos` | string (int64) | — |
| `executorDeserializeTimeMillis` | string (int64) | — |
| `executorRunTimeMillis` | string (int64) | — |
| `jvmGcTimeMillis` | string (int64) | — |
| `memoryBytesSpilled` | string (int64) | — |
| `peakExecutionMemoryBytes` | string (int64) | — |
| `resultSerializationTimeMillis` | string (int64) | — |
| `resultSize` | string (int64) | — |
| `stageInputMetrics` | StageInputMetrics | — |
| `stageOutputMetrics` | StageOutputMetrics | — |
| `stageShuffleReadMetrics` | StageShuffleReadMetrics | — |
| `stageShuffleWriteMetrics` | StageShuffleWriteMetrics | — |

### `StageOutputMetrics` fields

| Field | Type | Description |
|---|---|---|
| `bytesWritten` | string (int64) | — |
| `recordsWritten` | string (int64) | — |

### `StageShufflePushReadMetrics` fields

| Field | Type | Description |
|---|---|---|
| `corruptMergedBlockChunks` | string (int64) | — |
| `localMergedBlocksFetched` | string (int64) | — |
| `localMergedBytesRead` | string (int64) | — |
| `localMergedChunksFetched` | string (int64) | — |
| `mergedFetchFallbackCount` | string (int64) | — |
| `remoteMergedBlocksFetched` | string (int64) | — |
| `remoteMergedBytesRead` | string (int64) | — |
| `remoteMergedChunksFetched` | string (int64) | — |
| `remoteMergedReqsDuration` | string (int64) | — |

### `StageShuffleReadMetrics` fields

| Field | Type | Description |
|---|---|---|
| `bytesRead` | string (int64) | — |
| `fetchWaitTimeMillis` | string (int64) | — |
| `localBlocksFetched` | string (int64) | — |
| `localBytesRead` | string (int64) | — |
| `recordsRead` | string (int64) | — |
| `remoteBlocksFetched` | string (int64) | — |
| `remoteBytesRead` | string (int64) | — |
| `remoteBytesReadToDisk` | string (int64) | — |
| `remoteReqsDuration` | string (int64) | — |
| `stageShufflePushReadMetrics` | StageShufflePushReadMetrics | — |

### `StageShuffleWriteMetrics` fields

| Field | Type | Description |
|---|---|---|
| `bytesWritten` | string (int64) | — |
| `recordsWritten` | string (int64) | — |
| `writeTimeNanos` | string (int64) | — |

### `StagesSummary` fields

| Field | Type | Description |
|---|---|---|
| `applicationId` | string | — |
| `numActiveStages` | integer (int32) | — |
| `numCompletedStages` | integer (int32) | — |
| `numFailedStages` | integer (int32) | — |
| `numPendingStages` | integer (int32) | — |
| `numSkippedStages` | integer (int32) | — |

### `StartClusterRequest` fields

| Field | Type | Description |
|---|---|---|
| `clusterUuid` | string | Optional. Specifying the cluster_uuid means the RPC will fail (with error NOT_FOUND) if a cluster with the specified UUID does not exist. |
| `requestId` | string | Optional. A unique ID used to identify the request. If the server receives two StartClusterRequest (https://cloud.google.com/dataproc/docs/reference/rpc/google.cloud.dataproc.v1#google.cloud.dataproc.v1.StartClusterRequest)s with the same id, then the second request will be ignored and the first google.longrunning.Operation created and stored in the backend is returned.Recommendation: Set this value to a UUID (https://en.wikipedia.org/wiki/Universally_unique_identifier).The ID must contain only letters (a-z, A-Z), numbers (0-9), underscores (\_), and hyphens (-). The maximum length is 40 characters. |

### `StartupConfig` fields

| Field | Type | Description |
|---|---|---|
| `requiredRegistrationFraction` | number (double) | Optional. The config setting to enable cluster creation/ updation to be successful only after required_registration_fraction of instances are up and running. This configuration is applicable to only secondary workers for now. The cluster will fail if required_registration_fraction of instances are not available. This will include instance creation, agent registration, and service registration (if enabled). |

### `StateHistory` fields

| Field | Type | Description |
|---|---|---|
| `state` | string enum | Output only. The state of the batch at this point in history. Values: `STATE_UNSPECIFIED`, `PENDING`, `RUNNING`, `CANCELLING`, `CANCELLED`, `SUCCEEDED`, `FAILED`. |
| `stateMessage` | string | Output only. Details about the state at this point in history. |
| `stateStartTime` | string (google-datetime) | Output only. The time when the batch entered the historical state. |

### `StateOperatorProgress` fields

| Field | Type | Description |
|---|---|---|
| `allRemovalsTimeMs` | string (int64) | — |
| `allUpdatesTimeMs` | string (int64) | — |
| `commitTimeMs` | string (int64) | — |
| `customMetrics` | `map<string, string (int64)>` | — |
| `memoryUsedBytes` | string (int64) | — |
| `numRowsDroppedByWatermark` | string (int64) | — |
| `numRowsRemoved` | string (int64) | — |
| `numRowsTotal` | string (int64) | — |
| `numRowsUpdated` | string (int64) | — |
| `numShufflePartitions` | string (int64) | — |
| `numStateStoreInstances` | string (int64) | — |
| `operatorName` | string | — |

### `Status` fields

| Field | Type | Description |
|---|---|---|
| `code` | integer (int32) | The status code, which should be an enum value of google.rpc.Code. |
| `details` | `array<map<string, any>>` | A list of messages that carry the error details. There is a common set of message types for APIs to use. `google.protobuf.Any` in REST JSON: an object with `@type` (the type URL) and the fields of that message; see Notes. |
| `message` | string | A developer-facing error message, which should be in English. Any user-facing error message should be localized and sent in the google.rpc.Status.details field, or localized by the client. |

### `StopClusterRequest` fields

| Field | Type | Description |
|---|---|---|
| `clusterUuid` | string | Optional. Specifying the cluster_uuid means the RPC will fail (with error NOT_FOUND) if a cluster with the specified UUID does not exist. |
| `requestId` | string | Optional. A unique ID used to identify the request. If the server receives two StopClusterRequest (https://cloud.google.com/dataproc/docs/reference/rpc/google.cloud.dataproc.v1#google.cloud.dataproc.v1.StopClusterRequest)s with the same id, then the second request will be ignored and the first google.longrunning.Operation created and stored in the backend is returned.Recommendation: Set this value to a UUID (https://en.wikipedia.org/wiki/Universally_unique_identifier).The ID must contain only letters (a-z, A-Z), numbers (0-9), underscores (\_), and hyphens (-). The maximum length is 40 characters. |

### `StreamBlockData` fields

| Field | Type | Description |
|---|---|---|
| `deserialized` | boolean | — |
| `diskSize` | string (int64) | — |
| `executorId` | string | — |
| `hostPort` | string | — |
| `memSize` | string (int64) | — |
| `name` | string | — |
| `storageLevel` | string | — |
| `useDisk` | boolean | — |
| `useMemory` | boolean | — |

### `StreamingQueryData` fields

| Field | Type | Description |
|---|---|---|
| `endTimestamp` | string (int64) | — |
| `exception` | string | — |
| `isActive` | boolean | — |
| `name` | string | — |
| `runId` | string | — |
| `startTimestamp` | string (int64) | — |
| `streamingQueryId` | string | — |

### `StreamingQueryProgress` fields

| Field | Type | Description |
|---|---|---|
| `batchDuration` | string (int64) | — |
| `batchId` | string (int64) | — |
| `durationMillis` | `map<string, string (int64)>` | — |
| `eventTime` | `map<string, string>` | — |
| `name` | string | — |
| `observedMetrics` | `map<string, string>` | — |
| `runId` | string | — |
| `sink` | SinkProgress | — |
| `sources` | `array<SourceProgress>` | — |
| `stateOperators` | `array<StateOperatorProgress>` | — |
| `streamingQueryProgressId` | string | — |
| `timestamp` | string | — |

### `SubmitJobRequest` fields

| Field | Type | Description |
|---|---|---|
| `job` | Job | Required. The job resource. |
| `requestId` | string | Optional. A unique id used to identify the request. If the server receives two SubmitJobRequest (https://cloud.google.com/dataproc/docs/reference/rpc/google.cloud.dataproc.v1#google.cloud.dataproc.v1.SubmitJobRequest)s with the same id, then the second request will be ignored and the first Job created and stored in the backend is returned.It is recommended to always set this value to a UUID (https://en.wikipedia.org/wiki/Universally_unique_identifier).The id must contain only letters (a-z, A-Z), numbers (0-9), underscores (\_), and hyphens (-). The maximum length is 40 characters. |

### `SummarizeSessionSparkApplicationExecutorsResponse` fields

| Field | Type | Description |
|---|---|---|
| `activeExecutorSummary` | ConsolidatedExecutorSummary | Consolidated summary for active executors. |
| `applicationId` | string | Spark Application Id |
| `deadExecutorSummary` | ConsolidatedExecutorSummary | Consolidated summary for dead executors. |
| `totalExecutorSummary` | ConsolidatedExecutorSummary | Overall consolidated summary for all executors. |

### `SummarizeSessionSparkApplicationJobsResponse` fields

| Field | Type | Description |
|---|---|---|
| `jobsSummary` | JobsSummary | Summary of a Spark Application Jobs |

### `SummarizeSessionSparkApplicationStageAttemptTasksResponse` fields

| Field | Type | Description |
|---|---|---|
| `stageAttemptTasksSummary` | StageAttemptTasksSummary | Summary of tasks for a Spark Application Stage Attempt |

### `SummarizeSessionSparkApplicationStagesResponse` fields

| Field | Type | Description |
|---|---|---|
| `stagesSummary` | StagesSummary | Summary of a Spark Application Stages |

### `SummarizeSparkApplicationExecutorsResponse` fields

| Field | Type | Description |
|---|---|---|
| `activeExecutorSummary` | ConsolidatedExecutorSummary | Consolidated summary for active executors. |
| `applicationId` | string | Spark Application Id |
| `deadExecutorSummary` | ConsolidatedExecutorSummary | Consolidated summary for dead executors. |
| `totalExecutorSummary` | ConsolidatedExecutorSummary | Overall consolidated summary for all executors. |

### `SummarizeSparkApplicationJobsResponse` fields

| Field | Type | Description |
|---|---|---|
| `jobsSummary` | JobsSummary | Summary of a Spark Application Jobs |

### `SummarizeSparkApplicationStageAttemptTasksResponse` fields

| Field | Type | Description |
|---|---|---|
| `stageAttemptTasksSummary` | StageAttemptTasksSummary | Summary of tasks for a Spark Application Stage Attempt |

### `SummarizeSparkApplicationStagesResponse` fields

| Field | Type | Description |
|---|---|---|
| `stagesSummary` | StagesSummary | Summary of a Spark Application Stages |

### `TaskData` fields

| Field | Type | Description |
|---|---|---|
| `accumulatorUpdates` | `array<AccumulableInfo>` | — |
| `attempt` | integer (int32) | — |
| `durationMillis` | string (int64) | — |
| `errorMessage` | string | — |
| `executorId` | string | — |
| `executorLogs` | `map<string, string>` | — |
| `gettingResultTimeMillis` | string (int64) | — |
| `hasMetrics` | boolean | — |
| `host` | string | — |
| `index` | integer (int32) | — |
| `launchTime` | string (google-datetime) | — |
| `partitionId` | integer (int32) | — |
| `resultFetchStart` | string (google-datetime) | — |
| `schedulerDelayMillis` | string (int64) | — |
| `speculative` | boolean | — |
| `stageAttemptId` | integer (int32) | — |
| `stageId` | string (int64) | — |
| `status` | string | — |
| `taskId` | string (int64) | — |
| `taskLocality` | string | — |
| `taskMetrics` | TaskMetrics | — |

### `TaskMetrics` fields

| Field | Type | Description |
|---|---|---|
| `diskBytesSpilled` | string (int64) | — |
| `executorCpuTimeNanos` | string (int64) | — |
| `executorDeserializeCpuTimeNanos` | string (int64) | — |
| `executorDeserializeTimeMillis` | string (int64) | — |
| `executorRunTimeMillis` | string (int64) | — |
| `inputMetrics` | InputMetrics | — |
| `jvmGcTimeMillis` | string (int64) | — |
| `memoryBytesSpilled` | string (int64) | — |
| `outputMetrics` | OutputMetrics | — |
| `peakExecutionMemoryBytes` | string (int64) | — |
| `resultSerializationTimeMillis` | string (int64) | — |
| `resultSize` | string (int64) | — |
| `shuffleReadMetrics` | ShuffleReadMetrics | — |
| `shuffleWriteMetrics` | ShuffleWriteMetrics | — |

## Notes

- Generated from the Discovery document(s) v1 of `dataproc` (retrieved 2026-11-14; byte-identical to `googleapiclient/discovery_cache/documents/dataproc.<version>.json` in google-api-python-client v2.202.0, commit `ff24987`, use these pinned files for type lookups: v1 (revision 20261023) https://github.com/googleapis/google-api-python-client/blob/ff2498706a01b02e92e687e892d14c84772c5107/googleapiclient/discovery_cache/documents/dataproc.v1.json); a type with the same fields in several versions shows the preferred version; a type whose fields differ between versions is listed once per version (the preferred version's heading has no suffix, the other versions' headings have the suffix `(version)`), and each type's `Version` line names the document it was taken from. A `$ref` resolves to the definition of the same version.
- Corrected from the source proto: the label key and value regular expressions of `ManagedCluster.labels` and `OrderedJob.labels` lost their bracket expressions in the Discovery document (shown as `\p{Ll}\p{Lo}{0,62}` and `\p{Ll}\p{Lo}\p{N}_-{0,63}`); the proto comments read `[\p{Ll}\p{Lo}][\p{Ll}\p{Lo}\p{N}_-]{0,62}` and `[\p{Ll}\p{Lo}\p{N}_-]{0,63}` (`google/cloud/dataproc/v1/workflow_templates.proto`, https://github.com/googleapis/googleapis/blob/97f6460c3558c1435d7fd001a9251f8df058ae2f/google/cloud/dataproc/v1/workflow_templates.proto, commit `97f6460`, retrieved 2026-11-28).
- A field marked `google.protobuf.Any` is `map<string, any>` in the Discovery document, whose definition says "Contains field @type with type URL". The protobuf JSON mapping (https://protobuf.dev/programming-guides/json/) writes it as an object with `@type` and the fields of the embedded message; a message with a special JSON form (such as `Duration`) goes in a `value` field next to `@type`.
- A field typed `string (byte)` holds binary data as a base64-encoded string in REST JSON: encode the bytes before sending them, and decode a returned value. Source inconsistency on the alphabet: the Discovery format reference (https://developers.google.com/discovery/v1/type-format, retrieved 2026-11-24) says "A padded, base64-encoded string of bytes, encoded with a URL and filename safe alphabet", while the ProtoJSON format (https://protobuf.dev/programming-guides/json/, retrieved 2026-11-24) says "standard base64 encoding with paddings" and "Either standard or URL-safe base64 encoding with/without paddings are accepted". Neither page is specific to this API, so which alphabet it returns is not confirmed; a decoder should accept both.
- Source: https://dataproc.googleapis.com/$discovery/rest?version=v1 (https://developers.google.com/discovery)

## Related

- [README.md](./README.md)
