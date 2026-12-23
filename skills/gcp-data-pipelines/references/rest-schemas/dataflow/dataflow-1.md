---
source: https://dataflow.googleapis.com/$discovery/rest?version=v1b3
---

# Dataflow API message schemas (dataflow) (part 1/2)

## Signature / Usage

Message types referenced by the methods listed under `references/rest/dataflow/`.

### `ApproximateProgress`

- Obsolete in favor of ApproximateReportedProgress and ApproximateSplitRequest.
- Version: v1b3

### `ApproximateReportedProgress`

- A progress measurement of a WorkItem by a worker.
- Version: v1b3

### `ApproximateSplitRequest`

- A suggestion by the service to the worker to dynamically split the WorkItem.
- Version: v1b3

### `AutoscalingEvent`

- A structured message reporting an autoscaling decision made by the Dataflow service.
- Version: v1b3

### `AutoscalingSchedule`

- A schedule for autoscaling.
- Version: v1b3

### `AutoscalingSettings`

- Settings for WorkerPool autoscaling.
- Version: v1b3

### `Base2Exponent`

- Exponential buckets where the growth factor between buckets is `2**(2**-scale)`. e.g. for `scale=1` growth factor is `2**(2**(-1))=sqrt(2)`. `n` buckets will have the following boundaries. - 0th: \[0, gf) - i in \[1, n-1\]: \[gf^(i), gf^(i+1))
- Version: v1b3

### `BigQueryIODetails`

- Metadata for a BigQuery connector used by the job.
- Version: v1b3

### `BigTableIODetails`

- Metadata for a Cloud Bigtable connector used by the job.
- Version: v1b3

### `BoundedTrie`

- The message type used for encoding metrics of type bounded trie.
- Version: v1b3

### `BoundedTrieNode`

- A single node in a BoundedTrie.
- Version: v1b3

### `BucketOptions`

- `BucketOptions` describes the bucket boundaries used in the histogram.
- Version: v1b3

### `CPUTime`

- Modeled after information exposed by /proc/stat.
- Version: v1b3

### `ComponentSource`

- Description of an interstitial value between transforms in an execution stage.
- Version: v1b3

### `ComponentTransform`

- Description of a transform executed as part of an execution stage.
- Version: v1b3

### `ComputationTopology`

- All configuration data for a particular Computation.
- Version: v1b3

### `ConcatPosition`

- A position that encapsulates an inner position and an index for the inner position. A ConcatPosition can be used by a reader of a source that encapsulates a set of other sources.
- Version: v1b3

### `ConfigStoreSetting`

- A ConfigStoreSetting resource.
- Version: v1b3

### `ConfigStoreSettingValue`

- Represents a dynamically typed value.
- Version: v1b3

### `ContainerSpec`

- Container Spec.
- Version: v1b3

### `CounterMetadata`

- CounterMetadata includes all static non-name non-value counter attributes.
- Version: v1b3

### `CounterStructuredName`

- Identifies a counter within a per-job namespace. Counters whose structured names are the same get merged into a single value for the job.
- Version: v1b3

### `CounterStructuredNameAndMetadata`

- A single message which encapsulates structured name and metadata for a given counter.
- Version: v1b3

### `CounterUpdate`

- An update to a Counter sent from a worker. Next ID: 17
- Version: v1b3

### `CreateJobFromTemplateRequest`

- A request to create a Cloud Dataflow job from a template.
- Version: v1b3

### `CustomSourceLocation`

- Identifies the location of a custom souce.
- Version: v1b3

### `DataDiskAssignment`

- Data disk assignment for a given VM instance.
- Version: v1b3

### `DataSamplingConfig`

- Configuration options for sampling elements.
- Version: v1b3

### `DataSamplingReport`

- Contains per-worker telemetry about the data sampling feature.
- Version: v1b3

### `DataflowGaugeValue`

- The gauge value of a metric.
- Version: v1b3

### `DataflowHistogramValue`

- Summary statistics for a population of values. HistogramValue contains a sequence of buckets and gives a count of values that fall into each bucket. Bucket boundares are defined by a formula and bucket widths are either fixed or exponentially increasing.
- Version: v1b3

### `DatastoreIODetails`

- Metadata for a Datastore connector used by the job.
- Version: v1b3

### `DebugOptions`

- Describes any options that have an effect on the debugging of pipelines.
- Version: v1b3

### `DeleteSnapshotResponse`

- Response from deleting a snapshot.
- Version: v1b3
- Fields: none in the Discovery document (REST JSON form: `{}`)

### `DerivedSource`

- Specification of one of the bundles produced as a result of splitting a Source (e.g. when executing a SourceSplitRequest, or when splitting an active task using WorkItemStatus.dynamic_source_split), relative to the source being split.
- Version: v1b3

### `Disk`

- Describes the data disk used by a workflow job.
- Version: v1b3

### `DisplayData`

- Data provided with a pipeline or transform to provide descriptive info.
- Version: v1b3

### `DistributionUpdate`

- A metric value representing a distribution.
- Version: v1b3

### `DynamicSourceSplit`

- When a task splits using WorkItemStatus.dynamic_source_split, this message describes the two parts of the split relative to the description of the current task's input.
- Version: v1b3

### `Empty`

- A generic empty message that you can re-use to avoid defining duplicated empty messages in your APIs. A typical example is to use it as the request or the response type of an API method. For instance: service Foo { rpc Bar(google.protobuf.Empty) returns (google.protobuf.Empty); }
- Version: v1b3
- Fields: none in the Discovery document (REST JSON form: `{}`)

### `Environment`

- Describes the environment in which a Dataflow Job runs.
- Version: v1b3

### `ExecutionStageState`

- A message describing the state of a particular execution stage.
- Version: v1b3

### `ExecutionStageSummary`

- Description of the composing transforms, names/ids, and input/outputs of a stage of execution. Some composing transforms and sources may have been generated by the Dataflow service during execution planning.
- Version: v1b3

### `FailedLocation`

- Indicates which regional endpoint (https://cloud.google.com/dataflow/docs/concepts/regional-endpoints) failed to respond to a request for data.
- Version: v1b3

### `FileIODetails`

- Metadata for a File connector used by the job.
- Version: v1b3

### `FlattenInstruction`

- An instruction that copies its inputs (zero or more) to its (single) output.
- Version: v1b3

### `FlexTemplateRuntimeEnvironment`

- The environment values to be set at runtime for flex template.
- Version: v1b3

### `FloatingPointList`

- A metric value representing a list of floating point numbers.
- Version: v1b3

### `FloatingPointMean`

- A representation of a floating point mean metric contribution.
- Version: v1b3

### `GPUUsage`

- Information about the GPU usage on the worker.
- Version: v1b3

### `GPUUtilization`

- Utilization details about the GPU.
- Version: v1b3

### `GetDebugConfigRequest`

- Request to get updated debug configuration for component.
- Version: v1b3

### `GetDebugConfigResponse`

- Response to a get debug configuration request.
- Version: v1b3

### `GetTemplateResponse`

- The response to a GetTemplate request.
- Version: v1b3

### `GetWorkerStacktracesRequest`

- Request to get worker stacktraces from debug capture.
- Version: v1b3

### `GetWorkerStacktracesResponse`

- Response to get worker stacktraces from debug capture.
- Version: v1b3

### `Histogram`

- Histogram of value counts for a distribution. Buckets have an inclusive lower bound and exclusive upper bound and use "1,2,5 bucketing": The first bucket range is from \[0,1) and all subsequent bucket boundaries are powers of ten multiplied by 1, 2, or 5. Thus, bucket boundaries are 0, 1, 2, 5, 10, 20, 50, 100, 200, 500, 1000, ... Negative values are not supported.
- Version: v1b3

### `HotKeyDebuggingInfo`

- Information useful for debugging a hot key detection.
- Version: v1b3

### `HotKeyDetection`

- Proto describing a hot key detected on a given WorkItem.
- Version: v1b3

### `HotKeyInfo`

- Information about a hot key.
- Version: v1b3

### `InstructionInput`

- An input of an instruction, as a reference to an output of a producer instruction.
- Version: v1b3

### `InstructionOutput`

- An output of an instruction.
- Version: v1b3

### `IntegerGauge`

- A metric value representing temporal values of a variable.
- Version: v1b3

### `IntegerList`

- A metric value representing a list of integers.
- Version: v1b3

### `IntegerMean`

- A representation of an integer mean metric contribution.
- Version: v1b3

### `Job`

- Defines a job to be run by the Cloud Dataflow service. Do not enter confidential information when you supply string values using the API.
- Version: v1b3

### `JobExecutionDetails`

- Information about the execution of a job.
- Version: v1b3

### `JobExecutionInfo`

- Additional information about how a Cloud Dataflow job will be executed that isn't contained in the submitted job.
- Version: v1b3

### `JobExecutionStageInfo`

- Contains information about how a particular google.dataflow.v1beta3.Step will be executed.
- Version: v1b3

### `JobMessage`

- A particular message pertaining to a Dataflow job.
- Version: v1b3

### `JobMetadata`

- Metadata available primarily for filtering jobs. Will be included in the `ListJobs` response and Job `SUMMARY` view.
- Version: v1b3

### `JobMetrics`

- JobMetrics contains a collection of metrics describing the detailed progress of a Dataflow job. Metrics correspond to user-defined and system-defined metrics in the job. For more information, see Dataflow job metrics (https://cloud.google.com/dataflow/docs/guides/using-monitoring-intf). This resource captures only the most recent values of each metric; time-series data can be queried for them (under the same metric names) from Cloud Monitoring.
- Version: v1b3

### `KeyRangeDataDiskAssignment`

- Data disk assignment information for a specific key-range of a sharded computation. Currently we only support UTF-8 character splits to simplify encoding into JSON.
- Version: v1b3

### `KeyRangeLocation`

- Location information for a specific key-range of a sharded computation. Currently we only support UTF-8 character splits to simplify encoding into JSON.
- Version: v1b3

### `LaunchFlexTemplateParameter`

- Launch FlexTemplate Parameter.
- Version: v1b3

### `LaunchFlexTemplateRequest`

- A request to launch a Cloud Dataflow job from a FlexTemplate.
- Version: v1b3

### `LaunchFlexTemplateResponse`

- Response to the request to launch a job from Flex Template.
- Version: v1b3

### `LaunchTemplateParameters`

- Parameters to provide to the template being launched. Note that the metadata in the pipeline code (https://cloud.google.com/dataflow/docs/guides/templates/creating-templates#metadata) determines which runtime parameters are valid.
- Version: v1b3

### `LaunchTemplateResponse`

- Response to the request to launch a template.
- Version: v1b3

### `LeaseWorkItemRequest`

- Request to lease WorkItems.
- Version: v1b3

### `LeaseWorkItemResponse`

- Response to a request to lease WorkItems.
- Version: v1b3

### `Linear`

- Linear buckets with the following boundaries for indices in 0 to n-1. - i in \[0, n-1\]: \[start + (i)\*width, start + (i+1)\*width)
- Version: v1b3

### `ListConfigStoreSettingsResponse`

- Response message for ListConfigStoreSettings.
- Version: v1b3

### `ListJobMessagesResponse`

- Response to a request to list job messages.
- Version: v1b3

### `ListJobsResponse`

- Response to a request to list Cloud Dataflow jobs in a project. This might be a partial response, depending on the page size in the ListJobsRequest. However, if the project does not have any jobs, an instance of ListJobsResponse is not returned and the requests's response body is empty {}.
- Version: v1b3

### `ListSnapshotsResponse`

- List of snapshots.
- Version: v1b3

### `MapTask`

- MapTask consists of an ordered set of instructions, each of which describes one particular low-level operation for the worker to perform in order to accomplish the MapTask's WorkItem. Each instruction must appear in the list before any instructions which depends on its output.
- Version: v1b3

### `MemInfo`

- Information about the memory usage of a worker or a container within a worker.
- Version: v1b3

### `MetricShortId`

- The metric short id is returned to the user alongside an offset into ReportWorkItemStatusRequest
- Version: v1b3

### `MetricStructuredName`

- Identifies a metric, by describing the source which generated the metric.
- Version: v1b3

### `MetricUpdate`

- Describes the state of a metric.
- Version: v1b3

### `MetricValue`

- The value of a metric along with its name and labels.
- Version: v1b3

### `MountedDataDisk`

- Describes mounted data disk.
- Version: v1b3

### `MultiOutputInfo`

- Information about an output of a multi-output DoFn.
- Version: v1b3

### `NameAndKind`

- Basic metadata about a counter.
- Version: v1b3

### `OutlierStats`

- Statistics for the underflow and overflow bucket.
- Version: v1b3

### `Package`

- The packages that must be installed in order for a worker to run the steps of the Cloud Dataflow job that will be assigned to its worker pool. This is the mechanism by which the Cloud Dataflow SDK causes code to be loaded onto the workers. For example, the Cloud Dataflow Java SDK might use this to install jars containing the user's code and all of the various dependencies (libraries, data files, etc.) required in order for that code to run.
- Version: v1b3

### `ParDoInstruction`

- An instruction that does a ParDo operation. Takes one main input and zero or more side inputs, and produces zero or more outputs. Runs user code.
- Version: v1b3

### `ParallelInstruction`

- Describes a particular operation comprising a MapTask.
- Version: v1b3

### `Parameter`

- Structured data associated with this message.
- Version: v1b3

### `ParameterMetadata`

- Metadata for a specific parameter.
- Version: v1b3

### `ParameterMetadataEnumOption`

- ParameterMetadataEnumOption specifies the option shown in the enum form.
- Version: v1b3

### `Parameters`

- The parameters to use for autoscaling when this schedule is active.
- Version: v1b3

### `PartialGroupByKeyInstruction`

- An instruction that does a partial group-by-key. One input and one output.
- Version: v1b3

### `PerStepNamespaceMetrics`

- Metrics for a particular unfused step and namespace. A metric is uniquely identified by the `metrics_namespace`, `original_step`, `metric name` and `metric_labels`.
- Version: v1b3

### `PerWorkerMetrics`

- Per worker metrics.
- Version: v1b3

### `PipelineDescription`

- A descriptive representation of submitted pipeline as well as the executed form. This data is provided by the Dataflow service for ease of visualizing the pipeline and interpreting Dataflow provided metrics.
- Version: v1b3

### `Point`

- A point in the timeseries.
- Version: v1b3

### `Position`

- Position defines a position within a collection of data. The value can be either the end position, a key (used with ordered collections), a byte offset, or a record index.
- Version: v1b3

### `ProgressTimeseries`

- Information about the progress of some component of job execution.
- Version: v1b3

### `PubSubIODetails`

- Metadata for a Pub/Sub connector used by the job.
- Version: v1b3

### `PubsubLocation`

- Identifies a pubsub location to use for transferring data into or out of a streaming Dataflow job.
- Version: v1b3

### `PubsubSnapshotMetadata`

- Represents a Pubsub snapshot.
- Version: v1b3

### `ReadInstruction`

- An instruction that reads records. Takes no inputs, produces one output.
- Version: v1b3

### `ReportWorkItemStatusRequest`

- Request to report the status of WorkItems.
- Version: v1b3

### `ReportWorkItemStatusResponse`

- Response from a request to report the status of WorkItems.
- Version: v1b3

### `ReportedParallelism`

- Represents the level of parallelism in a WorkItem's input, reported by the worker.
- Version: v1b3

### `ResolveConfigStoreSettingRequest`

- Request message for ResolveConfigStoreSetting.
- Version: v1b3
- Fields: none in the Discovery document (REST JSON form: `{}`)

### `ResolveConfigStoreSettingResponse`

- Response message for ResolveConfigStoreSetting.
- Version: v1b3

### `ResourceUtilizationReport`

- Worker metrics exported from workers. This contains resource utilization metrics accumulated from a variety of sources. For more information, see (internal link).
- Version: v1b3

### `ResourceUtilizationReportResponse`

- Service-side response to WorkerMessage reporting resource utilization.
- Version: v1b3
- Fields: none in the Discovery document (REST JSON form: `{}`)

### `RuntimeEnvironment`

- The environment values to set at runtime.
- Version: v1b3

### `RuntimeMetadata`

- RuntimeMetadata describing a runtime environment.
- Version: v1b3

### `RuntimeUpdatableParams`

- Additional job parameters that can only be updated during runtime using the projects.jobs.update method. These fields have no effect when specified during job creation.
- Version: v1b3

### `SDKInfo`

- SDK Information.
- Version: v1b3

### `Sdk`

- A structured representation of an SDK.
- Version: v1b3

### `SdkBug`

- A bug found in the Dataflow SDK.
- Version: v1b3

### `SdkHarnessContainerImage`

- Defines an SDK harness container for executing Dataflow pipelines.
- Version: v1b3

### `SdkVersion`

- The version of the SDK used to run the job.
- Version: v1b3

### `SendDebugCaptureRequest`

- Request to send encoded debug information. Next ID: 8
- Version: v1b3

### `SendDebugCaptureResponse`

- Response to a send capture request. nothing
- Version: v1b3
- Fields: none in the Discovery document (REST JSON form: `{}`)

### `SendWorkerMessagesRequest`

- A request for sending worker messages to the service.
- Version: v1b3

### `SendWorkerMessagesResponse`

- The response to the worker messages.
- Version: v1b3

### `SeqMapTask`

- Describes a particular function to invoke.
- Version: v1b3

### `SeqMapTaskOutputInfo`

- Information about an output of a SeqMapTask.
- Version: v1b3

### `ServiceResources`

- Resources used by the Dataflow Service to run the job.
- Version: v1b3

### `ShellTask`

- A task which consists of a shell command for the worker to execute.
- Version: v1b3

### `SideInputInfo`

- Information about a side input of a DoFn or an input of a SeqDoFn.
- Version: v1b3

### Shape of `ApproximateProgress`

Generated from the Discovery schema (not in the official docs); values show each field type:

```json
{
  "percentComplete": "number (float)",
  "position": "Position",
  "remainingTime": "string (google-duration)"
}
```

### Example `ApproximateProgress` value

Generated from the field types (not in the official docs): a JSON value that matches the table, with empty strings, `0` (`1` where the description allows only positive values), `false`, empty arrays and objects (a nested object is left empty, so its required fields are not shown), and for an enum its first value other than `*_UNSPECIFIED` and deprecated values. int64 values are JSON strings, as in the Discovery `format`. It shows the JSON shape only; it is not a request to send as is (fill in the values the method needs, and omit output-only fields in requests). Deprecated fields are left out (`percentComplete`, `position`, `remainingTime`; see the table and Notes).

```json
{}
```

## Options / Props

### `ApproximateProgress` fields

| Field | Type | Description |
|---|---|---|
| `percentComplete` | number (float) | Obsolete. Deprecated (`deprecated: true` in the Discovery document; see Notes). |
| `position` | Position | Obsolete. Deprecated (`deprecated: true` in the Discovery document; see Notes). |
| `remainingTime` | string (google-duration) | Obsolete. Deprecated (`deprecated: true` in the Discovery document; see Notes). |

### `ApproximateReportedProgress` fields

| Field | Type | Description |
|---|---|---|
| `consumedParallelism` | ReportedParallelism | Total amount of parallelism in the portion of input of this task that has already been consumed and is no longer active. In the first two examples above (see remaining_parallelism), the value should be 29 or 2 respectively. The sum of remaining_parallelism and consumed_parallelism should equal the total amount of parallelism in this work item. If specified, must be finite. |
| `fractionConsumed` | number (double) | Completion as fraction of the input consumed, from 0.0 (beginning, nothing consumed), to 1.0 (end of the input, entire input consumed). |
| `position` | Position | A Position within the work to represent a progress. |
| `remainingParallelism` | ReportedParallelism | Total amount of parallelism in the input of this task that remains, (i.e. can be delegated to this task and any new tasks via dynamic splitting). Always at least 1 for non-finished work items and 0 for finished. "Amount of parallelism" refers to how many non-empty parts of the input can be read in parallel. This does not necessarily equal number of records. An input that can be read in parallel down to the individual records is called "perfectly splittable". An example of non-perfectly parallelizable input is a block-compressed file format where a block of records has to be read as a whole, but different blocks can be read in parallel. Examples: \* If we are processing record #30 (starting at 1) out of 50 in a perfectly splittable 50-record input, this value should be 21 (20 remaining + 1 current). \* If we are reading through block 3 in a block-compressed file consisting of 5 blocks, this value should be 3 (since blocks 4 and 5 can be processed in parallel by new tasks via dynamic splitting and the current task remains processing block 3). \* If we are reading through the last block in a block-compressed file, or reading or processing the last record in a perfectly splittable input, this value should be 1, because apart from the current task, no additional remainder can be split off. |

### `ApproximateSplitRequest` fields

| Field | Type | Description |
|---|---|---|
| `fractionConsumed` | number (double) | A fraction at which to split the work item, from 0.0 (beginning of the input) to 1.0 (end of the input). |
| `fractionOfRemainder` | number (double) | The fraction of the remainder of work to split the work item at, from 0.0 (split at the current position) to 1.0 (end of the input). |
| `position` | Position | A Position at which to split the work item. |

### `AutoscalingEvent` fields

| Field | Type | Description |
|---|---|---|
| `currentNumWorkers` | string (int64) | The current number of workers the job has. |
| `description` | StructuredMessage | A message describing why the system decided to adjust the current number of workers, why it failed, or why the system decided to not make any changes to the number of workers. |
| `eventType` | string enum | The type of autoscaling event to report. Values: `TYPE_UNKNOWN`, `TARGET_NUM_WORKERS_CHANGED`, `CURRENT_NUM_WORKERS_CHANGED`, `ACTUATION_FAILURE`, `NO_CHANGE`. |
| `targetNumWorkers` | string (int64) | The target number of workers the worker pool wants to resize to use. |
| `time` | string (google-datetime) | The time this event was emitted to indicate a new target or current num_workers value. |
| `workerPool` | string | A short and friendly name for the worker pool this event refers to. |

### `AutoscalingSchedule` fields

| Field | Type | Description |
|---|---|---|
| `crontab` | string | Optional. A crontab specification of when this schedule should trigger applying overrides. The overrides will be applied from the trigger time until the specified duration elapses. |
| `duration` | string (google-duration) | Optional. The duration for which the parameter overrides for this schedule will be applied when triggered by the crontab. |
| `name` | string | Optional. The name of the schedule. |
| `parameters` | Parameters | Optional. The parameters to use for autoscaling when this schedule is active. |
| `priority` | string (int64) | Optional. Specifies the priority of the schedule. If two schedules overlap, the one with the higher priority will be used. The higher the value, the higher the priority of the schedule. The value must be non-negative; the lowest priority is `0`, which is the default. |
| `timeZone` | string | Optional. The time zone for the schedule. The value of this field must be a time zone name from the tz database (http://en.wikipedia.org/wiki/Tz_database). The default value is UTC. |
| `updateTime` | string (google-datetime) | Output only. When the customer last updated the schedule. |

### `AutoscalingSettings` fields

| Field | Type | Description |
|---|---|---|
| `algorithm` | string enum | The algorithm to use for autoscaling. Values: `AUTOSCALING_ALGORITHM_UNKNOWN`, `AUTOSCALING_ALGORITHM_NONE`, `AUTOSCALING_ALGORITHM_BASIC`. |
| `maxNumWorkers` | integer (int32) | The maximum number of workers to cap scaling at. |

### `Base2Exponent` fields

| Field | Type | Description |
|---|---|---|
| `numberOfBuckets` | integer (int32) | Must be greater than 0. |
| `scale` | integer (int32) | Must be between -3 and 3. This forces the growth factor of the bucket boundaries to be between `2^(1/8)` and `256`. |

### `BigQueryIODetails` fields

| Field | Type | Description |
|---|---|---|
| `dataset` | string | Dataset accessed in the connection. |
| `projectId` | string | Project accessed in the connection. |
| `query` | string | Query used to access data in the connection. |
| `table` | string | Table accessed in the connection. |

### `BigTableIODetails` fields

| Field | Type | Description |
|---|---|---|
| `instanceId` | string | InstanceId accessed in the connection. |
| `projectId` | string | ProjectId accessed in the connection. |
| `tableId` | string | TableId accessed in the connection. |

### `BoundedTrie` fields

| Field | Type | Description |
|---|---|---|
| `bound` | integer (int32) | The maximum number of elements to store before truncation. |
| `root` | BoundedTrieNode | A compact representation of all the elements in this trie. |
| `singleton` | `array<string>` | A more efficient representation for metrics consisting of a single value. |

### `BoundedTrieNode` fields

| Field | Type | Description |
|---|---|---|
| `children` | `map<string, BoundedTrieNode>` | Children of this node. Must be empty if truncated is true. |
| `truncated` | boolean | Whether this node has been truncated. A truncated leaf represents possibly many children with the same prefix. |

### `BucketOptions` fields

| Field | Type | Description |
|---|---|---|
| `exponential` | Base2Exponent | Bucket boundaries grow exponentially. |
| `linear` | Linear | Bucket boundaries grow linearly. |

### `CPUTime` fields

| Field | Type | Description |
|---|---|---|
| `rate` | number (double) | Average CPU utilization rate (% non-idle cpu / second) since previous sample. |
| `timestamp` | string (google-datetime) | Timestamp of the measurement. |
| `totalMs` | string (uint64) | Total active CPU time across all cores (ie., non-idle) in milliseconds since start-up. |

### `ComponentSource` fields

| Field | Type | Description |
|---|---|---|
| `name` | string | Dataflow service generated name for this source. |
| `originalTransformOrCollection` | string | User name for the original user transform or collection with which this source is most closely associated. |
| `userName` | string | Human-readable name for this transform; may be user or system generated. |

### `ComponentTransform` fields

| Field | Type | Description |
|---|---|---|
| `name` | string | Dataflow service generated name for this source. |
| `originalTransform` | string | User name for the original user transform with which this transform is most closely associated. |
| `userName` | string | Human-readable name for this transform; may be user or system generated. |

### `ComputationTopology` fields

| Field | Type | Description |
|---|---|---|
| `computationId` | string | The ID of the computation. |
| `inputs` | `array<StreamLocation>` | The inputs to the computation. |
| `keyRanges` | `array<KeyRangeLocation>` | The key ranges processed by the computation. |
| `outputs` | `array<StreamLocation>` | The outputs from the computation. |
| `stateFamilies` | `array<StateFamilyConfig>` | The state family values. |
| `systemStageName` | string | The system stage name. |

### `ConcatPosition` fields

| Field | Type | Description |
|---|---|---|
| `index` | integer (int32) | Index of the inner source. |
| `position` | Position | Position within the inner source. |

### `ConfigStoreSetting` fields

| Field | Type | Description |
|---|---|---|
| `name` | string | Identifier. The resource name of the setting. |
| `value` | ConfigStoreSettingValue | Required. The dynamic value of the setting. |

### `ConfigStoreSettingValue` fields

| Field | Type | Description |
|---|---|---|
| `boolValue` | boolean | Represents a boolean value. |
| `stringValue` | string | Represents a string value. |

### `ContainerSpec` fields

| Field | Type | Description |
|---|---|---|
| `defaultEnvironment` | FlexTemplateRuntimeEnvironment | Default runtime environment for the job. |
| `image` | string | Name of the docker container image. E.g., gcr.io/project/some-image |
| `imageRepositoryCertPath` | string | Cloud Storage path to self-signed certificate of private registry. |
| `imageRepositoryPasswordSecretId` | string | Secret Manager secret id for password to authenticate to private registry. |
| `imageRepositoryUsernameSecretId` | string | Secret Manager secret id for username to authenticate to private registry. |
| `metadata` | TemplateMetadata | Metadata describing a template including description and validation rules. |
| `sdkInfo` | SDKInfo | Required. SDK info of the Flex Template. |

### `CounterMetadata` fields

| Field | Type | Description |
|---|---|---|
| `description` | string | Human-readable description of the counter semantics. |
| `kind` | string enum | Counter aggregation kind. Values: `INVALID`, `SUM`, `MAX`, `MIN`, `MEAN`, `OR`, `AND`, `SET`, `DISTRIBUTION`, `LATEST_VALUE`. |
| `otherUnits` | string | A string referring to the unit type. |
| `standardUnits` | string enum | System defined Units, see above enum. Values: `BYTES`, `BYTES_PER_SEC`, `MILLISECONDS`, `MICROSECONDS`, `NANOSECONDS`, `TIMESTAMP_MSEC`, `TIMESTAMP_USEC`, `TIMESTAMP_NSEC`. |

### `CounterStructuredName` fields

| Field | Type | Description |
|---|---|---|
| `componentStepName` | string | Name of the optimized step being executed by the workers. |
| `executionStepName` | string | Name of the stage. An execution step contains multiple component steps. |
| `inputIndex` | integer (int32) | Index of an input collection that's being read from/written to as a side input. The index identifies a step's side inputs starting by 1 (e.g. the first side input has input_index 1, the third has input_index 3). Side inputs are identified by a pair of (original_step_name, input_index). This field helps uniquely identify them. |
| `name` | string | Counter name. Not necessarily globally-unique, but unique within the context of the other fields. Required. |
| `origin` | string enum | One of the standard Origins defined above. Values: `SYSTEM`, `USER`. |
| `originNamespace` | string | A string containing a more specific namespace of the counter's origin. |
| `originalRequestingStepName` | string | The step name requesting an operation, such as GBK. I.e. the ParDo causing a read/write from shuffle to occur, or a read from side inputs. |
| `originalStepName` | string | System generated name of the original step in the user's graph, before optimization. |
| `portion` | string enum | Portion of this counter, either key or value. Values: `ALL`, `KEY`, `VALUE`. |
| `workerId` | string | ID of a particular worker. |

### `CounterStructuredNameAndMetadata` fields

| Field | Type | Description |
|---|---|---|
| `metadata` | CounterMetadata | Metadata associated with a counter |
| `name` | CounterStructuredName | Structured name of the counter. |

### `CounterUpdate` fields

| Field | Type | Description |
|---|---|---|
| `boolean` | boolean | Boolean value for And, Or. |
| `boundedTrie` | BoundedTrie | Bounded trie data |
| `cumulative` | boolean | True if this counter is reported as the total cumulative aggregate value accumulated since the worker started working on this WorkItem. By default this is false, indicating that this counter is reported as a delta. |
| `distribution` | DistributionUpdate | Distribution data |
| `floatingPoint` | number (double) | Floating point value for Sum, Max, Min. |
| `floatingPointList` | FloatingPointList | List of floating point numbers, for Set. |
| `floatingPointMean` | FloatingPointMean | Floating point mean aggregation value for Mean. |
| `integer` | SplitInt64 | Integer value for Sum, Max, Min. |
| `integerGauge` | IntegerGauge | Gauge data |
| `integerList` | IntegerList | List of integers, for Set. |
| `integerMean` | IntegerMean | Integer mean aggregation value for Mean. |
| `internal` | any | Value for internally-defined counters used by the Dataflow service. |
| `nameAndKind` | NameAndKind | Counter name and aggregation type. |
| `shortId` | string (int64) | The service-generated short identifier for this counter. The short_id -> (name, metadata) mapping is constant for the lifetime of a job. |
| `stringList` | StringList | List of strings, for Set. |
| `structuredNameAndMetadata` | CounterStructuredNameAndMetadata | Counter structured name and metadata. |

### `CreateJobFromTemplateRequest` fields

| Field | Type | Description |
|---|---|---|
| `environment` | RuntimeEnvironment | The runtime environment for the job. |
| `gcsPath` | string | Required. A Cloud Storage path to the template from which to create the job. Must be a valid Cloud Storage URL, beginning with `gs://`. |
| `jobName` | string | Required. The job name to use for the created job. |
| `location` | string | The regional endpoint (https://cloud.google.com/dataflow/docs/concepts/regional-endpoints) to which to direct the request. |
| `parameters` | `map<string, string>` | The runtime parameters to pass to the job. |

### `CustomSourceLocation` fields

| Field | Type | Description |
|---|---|---|
| `stateful` | boolean | Whether this source is stateful. |

### `DataDiskAssignment` fields

| Field | Type | Description |
|---|---|---|
| `dataDisks` | `array<string>` | Mounted data disks. The order is important a data disk's 0-based index in this list defines which persistent directory the disk is mounted to, for example the list of { "myproject-1014-104817-4c2-harness-0-disk-0" }, { "myproject-1014-104817-4c2-harness-0-disk-1" }. |
| `vmInstance` | string | VM instance name the data disks mounted to, for example "myproject-1014-104817-4c2-harness-0". |

### `DataSamplingConfig` fields

| Field | Type | Description |
|---|---|---|
| `behaviors` | `array<string enum>` | List of given sampling behaviors to enable. For example, specifying behaviors = \[ALWAYS_ON\] samples in-flight elements but does not sample exceptions. Can be used to specify multiple behaviors like, behaviors = \[ALWAYS_ON, EXCEPTIONS\] for specifying periodic sampling and exception sampling. If DISABLED is in the list, then sampling will be disabled and ignore the other given behaviors. Ordering does not matter. Values: `DATA_SAMPLING_BEHAVIOR_UNSPECIFIED`, `DISABLED`, `ALWAYS_ON`, `EXCEPTIONS`. |

### `DataSamplingReport` fields

| Field | Type | Description |
|---|---|---|
| `bytesWrittenDelta` | string (int64) | Optional. Delta of bytes written to file from previous report. |
| `elementsSampledBytes` | string (int64) | Optional. Delta of bytes sampled from previous report. |
| `elementsSampledCount` | string (int64) | Optional. Delta of number of elements sampled from previous report. |
| `exceptionsSampledCount` | string (int64) | Optional. Delta of number of samples taken from user code exceptions from previous report. |
| `pcollectionsSampledCount` | string (int64) | Optional. Delta of number of PCollections sampled from previous report. |
| `persistenceErrorsCount` | string (int64) | Optional. Delta of errors counts from persisting the samples from previous report. |
| `translationErrorsCount` | string (int64) | Optional. Delta of errors counts from retrieving, or translating the samples from previous report. |

### `DataflowGaugeValue` fields

| Field | Type | Description |
|---|---|---|
| `measuredTime` | string (google-datetime) | The timestamp when the gauge was recorded. |
| `value` | string (int64) | The value of the gauge. |

### `DataflowHistogramValue` fields

| Field | Type | Description |
|---|---|---|
| `bucketCounts` | `array<string (int64)>` | Optional. The number of values in each bucket of the histogram, as described in `bucket_options`. `bucket_counts` should contain N values, where N is the number of buckets specified in `bucket_options`. If `bucket_counts` has fewer than N values, the remaining values are assumed to be 0. |
| `bucketOptions` | BucketOptions | Describes the bucket boundaries used in the histogram. |
| `count` | string (int64) | Number of values recorded in this histogram. |
| `outlierStats` | OutlierStats | Statistics on the values recorded in the histogram that fall out of the bucket boundaries. |

### `DatastoreIODetails` fields

| Field | Type | Description |
|---|---|---|
| `namespace` | string | Namespace used in the connection. |
| `projectId` | string | ProjectId accessed in the connection. |

### `DebugOptions` fields

| Field | Type | Description |
|---|---|---|
| `dataSampling` | DataSamplingConfig | Configuration options for sampling elements from a running pipeline. |
| `enableHotKeyLogging` | boolean | Optional. When true, enables the logging of the literal hot key to the user's Cloud Logging. |

### `DerivedSource` fields

| Field | Type | Description |
|---|---|---|
| `derivationMode` | string enum | What source to base the produced source on (if any). Values: `SOURCE_DERIVATION_MODE_UNKNOWN`, `SOURCE_DERIVATION_MODE_INDEPENDENT`, `SOURCE_DERIVATION_MODE_CHILD_OF_CURRENT`, `SOURCE_DERIVATION_MODE_SIBLING_OF_CURRENT`. |
| `source` | Source | Specification of the source. |

### `Disk` fields

| Field | Type | Description |
|---|---|---|
| `diskType` | string | Disk storage type, as defined by Google Compute Engine. This must be a disk type appropriate to the project and zone in which the workers will run. If unknown or unspecified, the service will attempt to choose a reasonable default. For example, the standard persistent disk type is a resource name typically ending in "pd-standard". If SSD persistent disks are available, the resource name typically ends with "pd-ssd". The actual valid values are defined the Google Compute Engine API, not by the Cloud Dataflow API; consult the Google Compute Engine documentation for more information about determining the set of available disk types for a particular project and zone. Google Compute Engine Disk types are local to a particular project in a particular zone, and so the resource name will typically look something like this: compute.googleapis.com/projects/project-id/zones/zone/diskTypes/pd-standard |
| `mountPoint` | string | Directory in a VM where disk is mounted. |
| `sizeGb` | integer (int32) | Size of disk in GB. If zero or unspecified, the service will attempt to choose a reasonable default. |

### `DisplayData` fields

| Field | Type | Description |
|---|---|---|
| `boolValue` | boolean | Contains value if the data is of a boolean type. |
| `durationValue` | string (google-duration) | Contains value if the data is of duration type. |
| `floatValue` | number (float) | Contains value if the data is of float type. |
| `int64Value` | string (int64) | Contains value if the data is of int64 type. |
| `javaClassValue` | string | Contains value if the data is of java class type. |
| `key` | string | The key identifying the display data. This is intended to be used as a label for the display data when viewed in a dax monitoring system. |
| `label` | string | An optional label to display in a dax UI for the element. |
| `namespace` | string | The namespace for the key. This is usually a class name or programming language namespace (i.e. python module) which defines the display data. This allows a dax monitoring system to specially handle the data and perform custom rendering. |
| `shortStrValue` | string | A possible additional shorter value to display. For example a java_class_name_value of com.mypackage.MyDoFn will be stored with MyDoFn as the short_str_value and com.mypackage.MyDoFn as the java_class_name value. short_str_value can be displayed and java_class_name_value will be displayed as a tooltip. |
| `strValue` | string | Contains value if the data is of string type. |
| `timestampValue` | string (google-datetime) | Contains value if the data is of timestamp type. |
| `url` | string | An optional full URL. |

### `DistributionUpdate` fields

| Field | Type | Description |
|---|---|---|
| `count` | SplitInt64 | The count of the number of elements present in the distribution. |
| `histogram` | Histogram | (Optional) Histogram of value counts for the distribution. |
| `max` | SplitInt64 | The maximum value present in the distribution. |
| `min` | SplitInt64 | The minimum value present in the distribution. |
| `sum` | SplitInt64 | Use an int64 since we'd prefer the added precision. If overflow is a common problem we can detect it and use an additional int64 or a double. |
| `sumOfSquares` | number (double) | Use a double since the sum of squares is likely to overflow int64. |

### `DynamicSourceSplit` fields

| Field | Type | Description |
|---|---|---|
| `primary` | DerivedSource | Primary part (continued to be processed by worker). Specified relative to the previously-current source. Becomes current. |
| `residual` | DerivedSource | Residual part (returned to the pool of work). Specified relative to the previously-current source. |

### `Environment` fields

| Field | Type | Description |
|---|---|---|
| `clusterManagerApiService` | string | The type of cluster manager API to use. If unknown or unspecified, the service will attempt to choose a reasonable default. This should be in the form of the API service name, e.g. "compute.googleapis.com". |
| `dataset` | string | Optional. The dataset for the current project where various workflow related tables are stored. The supported resource type is: Google BigQuery: bigquery.googleapis.com/{dataset} |
| `debugOptions` | DebugOptions | Optional. Any debugging options to be supplied to the job. |
| `experiments` | `array<string>` | The list of experiments to enable. This field should be used for SDK related experiments and not for service related experiments. The proper field for service related experiments is service_options. |
| `flexResourceSchedulingGoal` | string enum | Optional. Which Flexible Resource Scheduling mode to run in. Values: `FLEXRS_UNSPECIFIED`, `FLEXRS_SPEED_OPTIMIZED`, `FLEXRS_COST_OPTIMIZED`. |
| `internalExperiments` | `map<string, any>` | Experimental settings. `google.protobuf.Any` in REST JSON: an object with `@type` (the type URL) and the fields of that message; see Notes. |
| `sdkPipelineOptions` | `map<string, any>` | The Cloud Dataflow SDK pipeline options specified by the user. These options are passed through the service and are used to recreate the SDK pipeline options on the worker in a language agnostic and platform independent way. |
| `serviceAccountEmail` | string | Optional. Identity to run virtual machines as. Defaults to the default account. |
| `serviceKmsKeyName` | string | Optional. If set, contains the Cloud KMS key identifier used to encrypt data at rest, AKA a Customer Managed Encryption Key (CMEK). Format: projects/PROJECT_ID/locations/LOCATION/keyRings/KEY_RING/cryptoKeys/KEY |
| `serviceOptions` | `array<string>` | Optional. The list of service options to enable. This field should be used for service related experiments only. These experiments, when graduating to GA, should be replaced by dedicated fields or become default (i.e. always on). |
| `shuffleMode` | string enum | Output only. The shuffle mode used for the job. Values: `SHUFFLE_MODE_UNSPECIFIED`, `VM_BASED`, `SERVICE_BASED`. |
| `streamingMode` | string enum | Optional. Specifies the Streaming Engine message processing guarantees. Reduces cost and latency but might result in duplicate messages committed to storage. Designed to run simple mapping streaming ETL jobs at the lowest cost. For example, Change Data Capture (CDC) to BigQuery is a canonical use case. For more information, see Set the pipeline streaming mode (https://cloud.google.com/dataflow/docs/guides/streaming-modes). Values: `STREAMING_MODE_UNSPECIFIED`, `STREAMING_MODE_EXACTLY_ONCE`, `STREAMING_MODE_AT_LEAST_ONCE`. |
| `tempStoragePrefix` | string | The prefix of the resources the system should use for temporary storage. The system will append the suffix "/temp-{JOBNAME} to this resource prefix, where {JOBNAME} is the value of the job_name field. The resulting bucket and object prefix is used as the prefix of the resources used to store temporary data needed during the job execution. NOTE: This will override the value in taskrunner_settings. The supported resource type is: Google Cloud Storage: storage.googleapis.com/{bucket}/{object} bucket.storage.googleapis.com/{object} |
| `usePublicIps` | boolean | Optional. True when any worker pool that uses public IPs is present. |
| `useStreamingEngineResourceBasedBilling` | boolean | Output only. Whether the job uses the Streaming Engine resource-based billing model. |
| `userAgent` | `map<string, any>` | Optional. A description of the process that generated the request. |
| `version` | `map<string, any>` | A structure describing which components and their versions of the service are required in order to run the job. |
| `workerPools` | `array<WorkerPool>` | The worker pools. At least one "harness" worker pool must be specified in order for the job to have workers. |
| `workerRegion` | string | Optional. The Compute Engine region (https://cloud.google.com/compute/docs/regions-zones/regions-zones) in which worker processing should occur, e.g. "us-west1". Mutually exclusive with worker_zone. If neither worker_region nor worker_zone is specified, default to the control plane's region. |
| `workerZone` | string | Optional. The Compute Engine zone (https://cloud.google.com/compute/docs/regions-zones/regions-zones) in which worker processing should occur, e.g. "us-west1-a". Mutually exclusive with worker_region. If neither worker_region nor worker_zone is specified, a zone in the control plane's region is chosen based on available capacity. |

### `ExecutionStageState` fields

| Field | Type | Description |
|---|---|---|
| `currentStateTime` | string (google-datetime) | The time at which the stage transitioned to this state. |
| `executionStageName` | string | The name of the execution stage. |
| `executionStageState` | string enum | Executions stage states allow the same set of values as JobState. Values: `JOB_STATE_UNKNOWN`, `JOB_STATE_STOPPED`, `JOB_STATE_RUNNING`, `JOB_STATE_DONE`, `JOB_STATE_FAILED`, `JOB_STATE_CANCELLED`, `JOB_STATE_UPDATED`, `JOB_STATE_DRAINING`, `JOB_STATE_DRAINED`, `JOB_STATE_PENDING`, `JOB_STATE_CANCELLING`, `JOB_STATE_QUEUED`, `JOB_STATE_RESOURCE_CLEANING_UP`, `JOB_STATE_PAUSING`, `JOB_STATE_PAUSED`. |

### `ExecutionStageSummary` fields

| Field | Type | Description |
|---|---|---|
| `componentSource` | `array<ComponentSource>` | Collections produced and consumed by component transforms of this stage. |
| `componentTransform` | `array<ComponentTransform>` | Transforms that comprise this execution stage. |
| `id` | string | Dataflow service generated id for this stage. |
| `inputSource` | `array<StageSource>` | Input sources for this stage. |
| `kind` | string enum | Type of transform this stage is executing. Values: `UNKNOWN_KIND`, `PAR_DO_KIND`, `GROUP_BY_KEY_KIND`, `FLATTEN_KIND`, `READ_KIND`, `WRITE_KIND`, `CONSTANT_KIND`, `SINGLETON_KIND`, `SHUFFLE_KIND`. |
| `name` | string | Dataflow service generated name for this stage. |
| `outputSource` | `array<StageSource>` | Output sources for this stage. |
| `prerequisiteStage` | `array<string>` | Other stages that must complete before this stage can run. |

### `FailedLocation` fields

| Field | Type | Description |
|---|---|---|
| `name` | string | The name of the regional endpoint (https://cloud.google.com/dataflow/docs/concepts/regional-endpoints) that failed to respond. |

### `FileIODetails` fields

| Field | Type | Description |
|---|---|---|
| `filePattern` | string | File Pattern used to access files by the connector. |

### `FlattenInstruction` fields

| Field | Type | Description |
|---|---|---|
| `inputs` | `array<InstructionInput>` | Describes the inputs to the flatten instruction. |

### `FlexTemplateRuntimeEnvironment` fields

| Field | Type | Description |
|---|---|---|
| `additionalExperiments` | `array<string>` | Additional experiment flags for the job. |
| `additionalPipelineOptions` | `array<string>` | Optional. Additional pipeline option flags for the job. |
| `additionalUserLabels` | `map<string, string>` | Additional user labels to be specified for the job. Keys and values must follow the restrictions specified in the labeling restrictions (https://cloud.google.com/compute/docs/labeling-resources#restrictions) page. An object containing a list of "key": value pairs. Example: { "name": "wrench", "mass": "1kg", "count": "3" }. |
| `autoscalingAlgorithm` | string enum | The algorithm to use for autoscaling Values: `AUTOSCALING_ALGORITHM_UNKNOWN`, `AUTOSCALING_ALGORITHM_NONE`, `AUTOSCALING_ALGORITHM_BASIC`. |
| `diskSizeGb` | integer (int32) | Worker disk size, in gigabytes. |
| `dumpHeapOnOom` | boolean | If true, when processing time is spent almost entirely on garbage collection (GC), saves a heap dump before ending the thread or process. If false, ends the thread or process without saving a heap dump. Does not save a heap dump when the Java Virtual Machine (JVM) has an out of memory error during processing. The location of the heap file is either echoed back to the user, or the user is given the opportunity to download the heap file. |
| `enableLauncherVmSerialPortLogging` | boolean | If true serial port logging will be enabled for the launcher VM. |
| `enableStreamingEngine` | boolean | Whether to enable Streaming Engine for the job. |
| `flexrsGoal` | string enum | Set FlexRS goal for the job. https://cloud.google.com/dataflow/docs/guides/flexrs Values: `FLEXRS_UNSPECIFIED`, `FLEXRS_SPEED_OPTIMIZED`, `FLEXRS_COST_OPTIMIZED`. |
| `ipConfiguration` | string enum | Configuration for VM IPs. Values: `WORKER_IP_UNSPECIFIED`, `WORKER_IP_PUBLIC`, `WORKER_IP_PRIVATE`. |
| `kmsKeyName` | string | Name for the Cloud KMS key for the job. Key format is: projects//locations//keyRings//cryptoKeys/ |
| `launcherMachineType` | string | The machine type to use for launching the job. If not set, Dataflow will select a default machine type. |
| `machineType` | string | The machine type to use for the job. Defaults to the value from the template if not specified. |
| `maxWorkers` | integer (int32) | The maximum number of Google Compute Engine instances to be made available to your pipeline during execution, from 1 to 1000. |
| `network` | string | Network to which VMs will be assigned. If empty or unspecified, the service will use the network "default". |
| `numWorkers` | integer (int32) | The initial number of Google Compute Engine instances for the job. |
| `saveHeapDumpsToGcsPath` | string | Cloud Storage bucket (directory) to upload heap dumps to. Enabling this field implies that `dump_heap_on_oom` is set to true. |
| `sdkContainerImage` | string | Docker registry location of container image to use for the 'worker harness. Default is the container for the version of the SDK. Note this field is only valid for portable pipelines. |
| `serviceAccountEmail` | string | The email address of the service account to run the job as. |
| `stagingLocation` | string | The Cloud Storage path for staging local files. Must be a valid Cloud Storage URL, beginning with `gs://`. |
| `streamingMode` | string enum | Optional. Specifies the Streaming Engine message processing guarantees. Reduces cost and latency but might result in duplicate messages committed to storage. Designed to run simple mapping streaming ETL jobs at the lowest cost. For example, Change Data Capture (CDC) to BigQuery is a canonical use case. For more information, see Set the pipeline streaming mode (https://cloud.google.com/dataflow/docs/guides/streaming-modes). Values: `STREAMING_MODE_UNSPECIFIED`, `STREAMING_MODE_EXACTLY_ONCE`, `STREAMING_MODE_AT_LEAST_ONCE`. |
| `subnetwork` | string | Subnetwork to which VMs will be assigned, if desired. You can specify a subnetwork using either a complete URL or an abbreviated path. Expected to be of the form "https://www.googleapis.com/compute/v1/projects/HOST_PROJECT_ID/regions/REGION/subnetworks/SUBNETWORK" or "regions/REGION/subnetworks/SUBNETWORK". If the subnetwork is located in a Shared VPC network, you must use the complete URL. |
| `tempLocation` | string | The Cloud Storage path to use for temporary files. Must be a valid Cloud Storage URL, beginning with `gs://`. |
| `workerRegion` | string | The Compute Engine region (https://cloud.google.com/compute/docs/regions-zones/regions-zones) in which worker processing should occur, e.g. "us-west1". Mutually exclusive with worker_zone. If neither worker_region nor worker_zone is specified, default to the control plane's region. |
| `workerZone` | string | The Compute Engine zone (https://cloud.google.com/compute/docs/regions-zones/regions-zones) in which worker processing should occur, e.g. "us-west1-a". Mutually exclusive with worker_region. If neither worker_region nor worker_zone is specified, a zone in the control plane's region is chosen based on available capacity. If both `worker_zone` and `zone` are set, `worker_zone` takes precedence. |
| `zone` | string | The Compute Engine availability zone (https://cloud.google.com/compute/docs/regions-zones/regions-zones) for launching worker instances to run your pipeline. In the future, worker_zone will take precedence. |

### `FloatingPointList` fields

| Field | Type | Description |
|---|---|---|
| `elements` | `array<number (double)>` | Elements of the list. |

### `FloatingPointMean` fields

| Field | Type | Description |
|---|---|---|
| `count` | SplitInt64 | The number of values being aggregated. |
| `sum` | number (double) | The sum of all values being aggregated. |

### `GPUUsage` fields

| Field | Type | Description |
|---|---|---|
| `timestamp` | string (google-datetime) | Required. Timestamp of the measurement. |
| `utilization` | GPUUtilization | Required. Utilization info about the GPU. |

### `GPUUtilization` fields

| Field | Type | Description |
|---|---|---|
| `rate` | number (double) | Required. GPU utilization rate of any kernel over the last sample period in the range of \[0, 1\]. |

### `GetDebugConfigRequest` fields

| Field | Type | Description |
|---|---|---|
| `componentId` | string | The internal component id for which debug configuration is requested. |
| `location` | string | The regional endpoint (https://cloud.google.com/dataflow/docs/concepts/regional-endpoints) that contains the job specified by job_id. |
| `workerId` | string | The worker id, i.e., VM hostname. |

### `GetDebugConfigResponse` fields

| Field | Type | Description |
|---|---|---|
| `config` | string | The encoded debug configuration for the requested component. |

### `GetTemplateResponse` fields

| Field | Type | Description |
|---|---|---|
| `metadata` | TemplateMetadata | The template metadata describing the template name, available parameters, etc. |
| `runtimeMetadata` | RuntimeMetadata | Describes the runtime metadata with SDKInfo and available parameters. |
| `status` | Status | The status of the get template request. Any problems with the request will be indicated in the error_details. |
| `templateType` | string enum | Template Type. Values: `UNKNOWN`, `LEGACY`, `FLEX`. |

### `GetWorkerStacktracesRequest` fields

| Field | Type | Description |
|---|---|---|
| `endTime` | string (google-datetime) | The end time for the stacktrace query. The returned stacktraces will be a recent stack trace at or shortly before this time. |
| `workerId` | string | The worker for which to get stacktraces. The returned stacktraces will be for the SDK harness running on this worker. |

### `GetWorkerStacktracesResponse` fields

| Field | Type | Description |
|---|---|---|
| `sdks` | `array<Sdk>` | Repeated as unified worker may have multiple SDK processes. |

### `Histogram` fields

| Field | Type | Description |
|---|---|---|
| `bucketCounts` | `array<string (int64)>` | Counts of values in each bucket. For efficiency, prefix and trailing buckets with count = 0 are elided. Buckets can store the full range of values of an unsigned long, with ULLONG_MAX falling into the 59th bucket with range \[1e19, 2e19). |
| `firstBucketOffset` | integer (int32) | Starting index of first stored bucket. The non-inclusive upper-bound of the ith bucket is given by: pow(10,(i-first_bucket_offset)/3) \* (1,2,5)\[(i-first_bucket_offset)%3\] |

### `HotKeyDebuggingInfo` fields

| Field | Type | Description |
|---|---|---|
| `detectedHotKeys` | `map<string, HotKeyInfo>` | Debugging information for each detected hot key. Keyed by a hash of the key. |

### `HotKeyDetection` fields

| Field | Type | Description |
|---|---|---|
| `hotKeyAge` | string (google-duration) | The age of the hot key measured from when it was first detected. |
| `systemName` | string | System-defined name of the step containing this hot key. Unique across the workflow. |
| `userStepName` | string | User-provided name of the step that contains this hot key. |

### `HotKeyInfo` fields

| Field | Type | Description |
|---|---|---|
| `hotKeyAge` | string (google-duration) | The age of the hot key measured from when it was first detected. |
| `key` | string | A detected hot key that is causing limited parallelism. This field will be populated only if the following flag is set to true: "--enable_hot_key_logging". |
| `keyTruncated` | boolean | If true, then the above key is truncated and cannot be deserialized. This occurs if the key above is populated and the key size is >5MB. |

### `InstructionInput` fields

| Field | Type | Description |
|---|---|---|
| `outputNum` | integer (int32) | The output index (origin zero) within the producer. |
| `producerInstructionIndex` | integer (int32) | The index (origin zero) of the parallel instruction that produces the output to be consumed by this input. This index is relative to the list of instructions in this input's instruction's containing MapTask. |

### `InstructionOutput` fields

| Field | Type | Description |
|---|---|---|
| `codec` | `map<string, any>` | The codec to use to encode data being written via this output. |
| `name` | string | The user-provided name of this output. |
| `onlyCountKeyBytes` | boolean | For system-generated byte and mean byte metrics, certain instructions should only report the key size. |
| `onlyCountValueBytes` | boolean | For system-generated byte and mean byte metrics, certain instructions should only report the value size. |
| `originalName` | string | System-defined name for this output in the original workflow graph. Outputs that do not contribute to an original instruction do not set this. |
| `systemName` | string | System-defined name of this output. Unique across the workflow. |

### `IntegerGauge` fields

| Field | Type | Description |
|---|---|---|
| `timestamp` | string (google-datetime) | The time at which this value was measured. Measured as msecs from epoch. |
| `value` | SplitInt64 | The value of the variable represented by this gauge. |

### `IntegerList` fields

| Field | Type | Description |
|---|---|---|
| `elements` | `array<SplitInt64>` | Elements of the list. |

### `IntegerMean` fields

| Field | Type | Description |
|---|---|---|
| `count` | SplitInt64 | The number of values being aggregated. |
| `sum` | SplitInt64 | The sum of all values being aggregated. |

### `Job` fields

| Field | Type | Description |
|---|---|---|
| `autoVmSelectionEnabled` | boolean | Output only. Indicates whether Auto VM Selection (https://cloud.google.com/dataflow/docs/guides/auto-vm-selection) is enabled for the job. Set to `true` on a best-effort basis once any worker pool of the job was created with Auto VM Selection. Populated for `ListJobs` and all `GetJob` views `SUMMARY` and higher. |
| `clientRequestId` | string | The client's unique identifier of the job, re-used across retried attempts. If this field is set, the service will ensure its uniqueness. The request to create a job will fail if the service has knowledge of a previously submitted job with the same client's ID and job name. The caller may use this field to ensure idempotence of job creation across retried attempts to create a job. By default, the field is empty and, in that case, the service ignores it. |
| `createTime` | string (google-datetime) | The timestamp when the job was initially created. Immutable and set by the Cloud Dataflow service. |
| `createdFromSnapshotId` | string | If this is specified, the job's initial state is populated from the given snapshot. |
| `currentState` | string enum | The current state of the job. Jobs are created in the `JOB_STATE_STOPPED` state unless otherwise specified. A job in the `JOB_STATE_RUNNING` state may asynchronously enter a terminal state. After a job has reached a terminal state, no further state updates may be made. This field might be mutated by the Dataflow service; callers cannot mutate it. Values: `JOB_STATE_UNKNOWN`, `JOB_STATE_STOPPED`, `JOB_STATE_RUNNING`, `JOB_STATE_DONE`, `JOB_STATE_FAILED`, `JOB_STATE_CANCELLED`, `JOB_STATE_UPDATED`, `JOB_STATE_DRAINING`, `JOB_STATE_DRAINED`, `JOB_STATE_PENDING`, `JOB_STATE_CANCELLING`, `JOB_STATE_QUEUED`, `JOB_STATE_RESOURCE_CLEANING_UP`, `JOB_STATE_PAUSING`, `JOB_STATE_PAUSED`. |
| `currentStateTime` | string (google-datetime) | The timestamp associated with the current state. |
| `environment` | Environment | Optional. The environment for the job. |
| `executionInfo` | JobExecutionInfo | Deprecated. |
| `id` | string | The unique ID of this job. This field is set by the Dataflow service when the job is created, and is immutable for the life of the job. |
| `jobMetadata` | JobMetadata | This field is populated by the Dataflow service to support filtering jobs by the metadata values provided here. Populated for `ListJobs` and all `GetJob` views `SUMMARY` and higher. |
| `labels` | `map<string, string>` | User-defined labels for this job. The labels map can contain no more than 64 entries. Entries of the labels map are UTF8 strings that comply with the following restrictions: \* Keys must conform to regexp: \[\p{Ll}\p{Lo}\]\[\p{Ll}\p{Lo}\p{N}\_-\]{0,62} (restored from the source proto; see Notes) \* Values must conform to regexp: \[\p{Ll}\p{Lo}\p{N}\_-\]{0,63} \* Both keys and values are additionally constrained to be <= 128 bytes in size. |
| `location` | string | Optional. The regional endpoint (https://cloud.google.com/dataflow/docs/concepts/regional-endpoints) that contains this job. |
| `name` | string | Optional. The user-specified Dataflow job name. Only one active job with a given name can exist in a project within one region at any given time. Jobs in different regions can have the same name. If a caller attempts to create a job with the same name as an active job that already exists, the attempt returns the existing job. The name must match the regular expression `[a-z]([-a-z0-9]{0,1022}[a-z0-9])?` |
| `pausable` | boolean | Output only. Indicates whether the job can be paused. |
| `pipelineDescription` | PipelineDescription | Preliminary field: The format of this data may change at any time. A description of the user pipeline and stages through which it is executed. Created by Cloud Dataflow service. Only retrieved with `JOB_VIEW_DESCRIPTION` or `JOB_VIEW_ALL`. |
| `projectId` | string | The ID of the Google Cloud project that the job belongs to. |
| `replaceJobId` | string | If this job is an update of an existing job, this field is the job ID of the job it replaced. When sending a `CreateJobRequest`, you can update a job by specifying it here. The job named here is stopped, and its intermediate state is transferred to this job. |
| `replacedByJobId` | string | If another job is an update of this job (and thus, this job is in `JOB_STATE_UPDATED`), this field contains the ID of that job. |
| `requestedState` | string enum | The job's requested state. Applies to `UpdateJob` requests. Set `requested_state` with `UpdateJob` requests to switch between the states `JOB_STATE_STOPPED` and `JOB_STATE_RUNNING`. You can also use `UpdateJob` requests to change a job's state from `JOB_STATE_RUNNING` to `JOB_STATE_CANCELLED`, `JOB_STATE_DONE`, or `JOB_STATE_DRAINED`. These states irrevocably terminate the job if it hasn't already reached a terminal state. This field has no effect on `CreateJob` requests. Values: `JOB_STATE_UNKNOWN`, `JOB_STATE_STOPPED`, `JOB_STATE_RUNNING`, `JOB_STATE_DONE`, `JOB_STATE_FAILED`, `JOB_STATE_CANCELLED`, `JOB_STATE_UPDATED`, `JOB_STATE_DRAINING`, `JOB_STATE_DRAINED`, `JOB_STATE_PENDING`, `JOB_STATE_CANCELLING`, `JOB_STATE_QUEUED`, `JOB_STATE_RESOURCE_CLEANING_UP`, `JOB_STATE_PAUSING`, `JOB_STATE_PAUSED`. |
| `runtimeUpdatableParams` | RuntimeUpdatableParams | This field may ONLY be modified at runtime using the projects.jobs.update method to adjust job behavior. This field has no effect when specified at job creation. |
| `satisfiesPzi` | boolean | Output only. Reserved for future use. This field is set only in responses from the server; it is ignored if it is set in any requests. |
| `satisfiesPzs` | boolean | Reserved for future use. This field is set only in responses from the server; it is ignored if it is set in any requests. |
| `serviceResources` | ServiceResources | Output only. Resources used by the Dataflow Service to run the job. |
| `stageStates` | `array<ExecutionStageState>` | This field may be mutated by the Cloud Dataflow service; callers cannot mutate it. |
| `startTime` | string (google-datetime) | The timestamp when the job was started (transitioned to JOB_STATE_PENDING). Flexible resource scheduling jobs are started with some delay after job creation, so start_time is unset before start and is updated when the job is started by the Cloud Dataflow service. For other jobs, start_time always equals to create_time and is immutable and set by the Cloud Dataflow service. |
| `steps` | `array<Step>` | Exactly one of step or steps_location should be specified. The top-level steps that constitute the entire job. Only retrieved with `JOB_VIEW_ALL`. |
| `stepsLocation` | string | The Cloud Storage location where the steps are stored. |
| `tempFiles` | `array<string>` | A set of files the system should be aware of that are used for temporary storage. These temporary files will be removed on job completion. No duplicates are allowed. No file patterns are supported. The supported files are: Google Cloud Storage: storage.googleapis.com/{bucket}/{object} bucket.storage.googleapis.com/{object} |
| `transformNameMapping` | `map<string, string>` | Optional. The map of transform name prefixes of the job to be replaced to the corresponding name prefixes of the new job. |
| `type` | string enum | Optional. The type of Dataflow job. Values: `JOB_TYPE_UNKNOWN`, `JOB_TYPE_BATCH`, `JOB_TYPE_STREAMING`. |

### `JobExecutionDetails` fields

| Field | Type | Description |
|---|---|---|
| `nextPageToken` | string | If present, this response does not contain all requested tasks. To obtain the next page of results, repeat the request with page_token set to this value. |
| `stages` | `array<StageSummary>` | The stages of the job execution. |

### `JobExecutionInfo` fields

| Field | Type | Description |
|---|---|---|
| `stages` | `map<string, JobExecutionStageInfo>` | A mapping from each stage to the information about that stage. |

### `JobExecutionStageInfo` fields

| Field | Type | Description |
|---|---|---|
| `stepName` | `array<string>` | The steps associated with the execution stage. Note that stages may have several steps, and that a given step might be run by more than one stage. |

### `JobMessage` fields

| Field | Type | Description |
|---|---|---|
| `id` | string | Deprecated. |
| `messageImportance` | string enum | Importance level of the message. Values: `JOB_MESSAGE_IMPORTANCE_UNKNOWN`, `JOB_MESSAGE_DEBUG`, `JOB_MESSAGE_DETAILED`, `JOB_MESSAGE_BASIC`, `JOB_MESSAGE_WARNING`, `JOB_MESSAGE_ERROR`. |
| `messageText` | string | The text of the message. |
| `time` | string (google-datetime) | The timestamp of the message. |

### `JobMetadata` fields

| Field | Type | Description |
|---|---|---|
| `bigTableDetails` | `array<BigTableIODetails>` | Identification of a Cloud Bigtable source used in the Dataflow job. |
| `bigqueryDetails` | `array<BigQueryIODetails>` | Identification of a BigQuery source used in the Dataflow job. |
| `datastoreDetails` | `array<DatastoreIODetails>` | Identification of a Datastore source used in the Dataflow job. |
| `fileDetails` | `array<FileIODetails>` | Identification of a File source used in the Dataflow job. |
| `pubsubDetails` | `array<PubSubIODetails>` | Identification of a Pub/Sub source used in the Dataflow job. |
| `sdkVersion` | SdkVersion | The SDK version used to run the job. |
| `spannerDetails` | `array<SpannerIODetails>` | Identification of a Spanner source used in the Dataflow job. |
| `userDisplayProperties` | `map<string, string>` | List of display properties to help UI filter jobs. |

### `JobMetrics` fields

| Field | Type | Description |
|---|---|---|
| `metricTime` | string (google-datetime) | Timestamp as of which metric values are current. |
| `metrics` | `array<MetricUpdate>` | All metrics for this job. |

### `KeyRangeDataDiskAssignment` fields

| Field | Type | Description |
|---|---|---|
| `dataDisk` | string | The name of the data disk where data for this range is stored. This name is local to the Google Cloud Platform project and uniquely identifies the disk within that project, for example "myproject-1014-104817-4c2-harness-0-disk-1". |
| `end` | string | The end (exclusive) of the key range. |
| `start` | string | The start (inclusive) of the key range. |

### `KeyRangeLocation` fields

| Field | Type | Description |
|---|---|---|
| `dataDisk` | string | The name of the data disk where data for this range is stored. This name is local to the Google Cloud Platform project and uniquely identifies the disk within that project, for example "myproject-1014-104817-4c2-harness-0-disk-1". |
| `deliveryEndpoint` | string | The physical location of this range assignment to be used for streaming computation cross-worker message delivery. |
| `deprecatedPersistentDirectory` | string | DEPRECATED. The location of the persistent state for this range, as a persistent directory in the worker local filesystem. |
| `end` | string | The end (exclusive) of the key range. |
| `start` | string | The start (inclusive) of the key range. |

### `LaunchFlexTemplateParameter` fields

| Field | Type | Description |
|---|---|---|
| `containerSpec` | ContainerSpec | Spec about the container image to launch. |
| `containerSpecGcsPath` | string | Cloud Storage path to a file with json serialized ContainerSpec as content. |
| `environment` | FlexTemplateRuntimeEnvironment | The runtime environment for the FlexTemplate job |
| `jobName` | string | Required. The job name to use for the created job. For update job request, job name should be same as the existing running job. |
| `launchOptions` | `map<string, string>` | Launch options for this flex template job. This is a common set of options across languages and templates. This should not be used to pass job parameters. |
| `parameters` | `map<string, string>` | The parameters for FlexTemplate. Ex. {"num_workers":"5"} |
| `transformNameMappings` | `map<string, string>` | Use this to pass transform_name_mappings for streaming update jobs. Ex:{"oldTransformName":"newTransformName",...}' |
| `update` | boolean | Set this to true if you are sending a request to update a running streaming job. When set, the job name should be the same as the running job. |

### `LaunchFlexTemplateRequest` fields

| Field | Type | Description |
|---|---|---|
| `launchParameter` | LaunchFlexTemplateParameter | Required. Parameter to launch a job form Flex Template. |
| `validateOnly` | boolean | If true, the request is validated but not actually executed. Defaults to false. |

### `LaunchFlexTemplateResponse` fields

| Field | Type | Description |
|---|---|---|
| `job` | Job | The job that was launched, if the request was not a dry run and the job was successfully launched. |

### `LaunchTemplateParameters` fields

| Field | Type | Description |
|---|---|---|
| `environment` | RuntimeEnvironment | The runtime environment for the job. |
| `jobName` | string | Required. The job name to use for the created job. The name must match the regular expression `[a-z]([-a-z0-9]{0,1022}[a-z0-9])?` |
| `parameters` | `map<string, string>` | The runtime parameters to pass to the job. |
| `transformNameMapping` | `map<string, string>` | Only applicable when updating a pipeline. Map of transform name prefixes of the job to be replaced to the corresponding name prefixes of the new job. |
| `update` | boolean | If set, replace the existing pipeline with the name specified by jobName with this pipeline, preserving state. |

### `LaunchTemplateResponse` fields

| Field | Type | Description |
|---|---|---|
| `job` | Job | The job that was launched, if the request was not a dry run and the job was successfully launched. |

### `LeaseWorkItemRequest` fields

| Field | Type | Description |
|---|---|---|
| `currentWorkerTime` | string (google-datetime) | The current timestamp at the worker. |
| `location` | string | The regional endpoint (https://cloud.google.com/dataflow/docs/concepts/regional-endpoints) that contains the WorkItem's job. |
| `projectNumber` | string (int64) | Optional. The project number of the project this worker belongs to. |
| `requestedLeaseDuration` | string (google-duration) | The initial lease period. |
| `unifiedWorkerRequest` | `map<string, any>` | Untranslated bag-of-bytes WorkRequest from UnifiedWorker. `google.protobuf.Any` in REST JSON: an object with `@type` (the type URL) and the fields of that message; see Notes. |
| `workItemTypes` | `array<string>` | Filter for WorkItem type. |
| `workerCapabilities` | `array<string>` | Worker capabilities. WorkItems might be limited to workers with specific capabilities. |
| `workerId` | string | Identifies the worker leasing work -- typically the ID of the virtual machine running the worker. |

### `LeaseWorkItemResponse` fields

| Field | Type | Description |
|---|---|---|
| `unifiedWorkerResponse` | `map<string, any>` | Untranslated bag-of-bytes WorkResponse for UnifiedWorker. `google.protobuf.Any` in REST JSON: an object with `@type` (the type URL) and the fields of that message; see Notes. |
| `workItems` | `array<WorkItem>` | A list of the leased WorkItems. |

### `Linear` fields

| Field | Type | Description |
|---|---|---|
| `numberOfBuckets` | integer (int32) | Must be greater than 0. |
| `start` | number (double) | Lower bound of the first bucket. |
| `width` | number (double) | Distance between bucket boundaries. Must be greater than 0. |

### `ListConfigStoreSettingsResponse` fields

| Field | Type | Description |
|---|---|---|
| `configStoreSettings` | `array<ConfigStoreSetting>` | The list of ConfigStoreSettings. |
| `nextPageToken` | string | A token that can be sent as `page_token` to retrieve the next page. In REST, pass the value as the `pageToken` parameter of the next request to the same method (`page_token` is the proto field name). |

### `ListJobMessagesResponse` fields

| Field | Type | Description |
|---|---|---|
| `autoscalingEvents` | `array<AutoscalingEvent>` | Autoscaling events in ascending timestamp order. |
| `jobMessages` | `array<JobMessage>` | Messages in ascending timestamp order. |
| `nextPageToken` | string | The token to obtain the next page of results if there are more. |

### `ListJobsResponse` fields

| Field | Type | Description |
|---|---|---|
| `failedLocation` | `array<FailedLocation>` | Zero or more messages describing the regional endpoints (https://cloud.google.com/dataflow/docs/concepts/regional-endpoints) that failed to respond. |
| `jobs` | `array<Job>` | A subset of the requested job information. |
| `nextPageToken` | string | Set if there may be more results than fit in this response. |

### `ListSnapshotsResponse` fields

| Field | Type | Description |
|---|---|---|
| `snapshots` | `array<Snapshot>` | Returned snapshots. |

### `MapTask` fields

| Field | Type | Description |
|---|---|---|
| `counterPrefix` | string | Counter prefix that can be used to prefix counters. Not currently used in Dataflow. |
| `instructions` | `array<ParallelInstruction>` | The instructions in the MapTask. |
| `stageName` | string | System-defined name of the stage containing this MapTask. Unique across the workflow. |
| `systemName` | string | System-defined name of this MapTask. Unique across the workflow. |

### `MemInfo` fields

| Field | Type | Description |
|---|---|---|
| `currentLimitBytes` | string (uint64) | Instantenous memory limit in bytes. |
| `currentOoms` | string (int64) | Number of Out of Memory (OOM) events recorded since the previous measurement. |
| `currentRssBytes` | string (uint64) | Instantenous memory (RSS) size in bytes. |
| `timestamp` | string (google-datetime) | Timestamp of the measurement. |
| `totalGbMs` | string (uint64) | Total memory (RSS) usage since start up in GB \* ms. |

### `MetricShortId` fields

| Field | Type | Description |
|---|---|---|
| `metricIndex` | integer (int32) | The index of the corresponding metric in the ReportWorkItemStatusRequest. Required. |
| `shortId` | string (int64) | The service-generated short identifier for the metric. |

### `MetricStructuredName` fields

| Field | Type | Description |
|---|---|---|
| `context` | `map<string, string>` | Zero or more labeled fields which identify the part of the job this metric is associated with, such as the name of a step or collection. For example, built-in counters associated with steps will have context\['step'\] = . Counters associated with PCollections in the SDK will have context\['pcollection'\] = . |
| `name` | string | Worker-defined metric name. |
| `origin` | string | Origin (namespace) of metric name. May be blank for user-define metrics; will be "dataflow" for metrics defined by the Dataflow service or SDK. |

### `MetricUpdate` fields

| Field | Type | Description |
|---|---|---|
| `boundedTrie` | any | Worker-computed aggregate value for the "Trie" aggregation kind. The only possible value type is a BoundedTrieNode. Introduced this field to avoid breaking older SDKs when Dataflow service starts to populate the `bounded_trie` field. |
| `cumulative` | boolean | True if this metric is reported as the total cumulative aggregate value accumulated since the worker started working on this WorkItem. By default this is false, indicating that this metric is reported as a delta that is not associated with any WorkItem. |
| `distribution` | any | A struct value describing properties of a distribution of numeric values. |
| `gauge` | any | A struct value describing properties of a Gauge. Metrics of gauge type show the value of a metric across time, and is aggregated based on the newest value. |
| `internal` | any | Worker-computed aggregate value for internal use by the Dataflow service. |
| `kind` | string | Metric aggregation kind. The possible metric aggregation kinds are "Sum", "Max", "Min", "Mean", "Set", "And", "Or", and "Distribution". The specified aggregation kind is case-insensitive. If omitted, this is not an aggregated value but instead a single metric sample value. |
| `meanCount` | any | Worker-computed aggregate value for the "Mean" aggregation kind. This holds the count of the aggregated values and is used in combination with mean_sum above to obtain the actual mean aggregate value. The only possible value type is Long. |
| `meanSum` | any | Worker-computed aggregate value for the "Mean" aggregation kind. This holds the sum of the aggregated values and is used in combination with mean_count below to obtain the actual mean aggregate value. The only possible value types are Long and Double. |
| `name` | MetricStructuredName | Name of the metric. |
| `scalar` | any | Worker-computed aggregate value for aggregation kinds "Sum", "Max", "Min", "And", and "Or". The possible value types are Long, Double, and Boolean. |
| `set` | any | Worker-computed aggregate value for the "Set" aggregation kind. The only possible value type is a list of Values whose type can be Long, Double, String, or BoundedTrie according to the metric's type. All Values in the list must be of the same type. |
| `trie` | any | Worker-computed aggregate value for the "Trie" aggregation kind. The only possible value type is a BoundedTrieNode. |
| `updateTime` | string (google-datetime) | Timestamp associated with the metric value. Optional when workers are reporting work progress; it will be filled in responses from the metrics API. |

### `MetricValue` fields

| Field | Type | Description |
|---|---|---|
| `metric` | string | Base name for this metric. |
| `metricLabels` | `map<string, string>` | Optional. Set of metric labels for this metric. |
| `valueGauge64` | DataflowGaugeValue | Non-cumulative int64 value of this metric. |
| `valueHistogram` | DataflowHistogramValue | Histogram value of this metric. |
| `valueInt64` | string (int64) | Integer value of this metric. |

### `MountedDataDisk` fields

| Field | Type | Description |
|---|---|---|
| `dataDisk` | string | The name of the data disk. This name is local to the Google Cloud Platform project and uniquely identifies the disk within that project, for example "myproject-1014-104817-4c2-harness-0-disk-1". |

### `MultiOutputInfo` fields

| Field | Type | Description |
|---|---|---|
| `tag` | string | The id of the tag the user code will emit to this output by; this should correspond to the tag of some SideInputInfo. |

### `NameAndKind` fields

| Field | Type | Description |
|---|---|---|
| `kind` | string enum | Counter aggregation kind. Values: `INVALID`, `SUM`, `MAX`, `MIN`, `MEAN`, `OR`, `AND`, `SET`, `DISTRIBUTION`, `LATEST_VALUE`. |
| `name` | string | Name of the counter. |

### `OutlierStats` fields

| Field | Type | Description |
|---|---|---|
| `overflowCount` | string (int64) | Number of values that are larger than the upper bound of the largest bucket. |
| `overflowMean` | number (double) | Mean of values in the overflow bucket. |
| `underflowCount` | string (int64) | Number of values that are smaller than the lower bound of the smallest bucket. |
| `underflowMean` | number (double) | Mean of values in the undeflow bucket. |

### `Package` fields

| Field | Type | Description |
|---|---|---|
| `location` | string | The resource to read the package from. The supported resource type is: Google Cloud Storage: storage.googleapis.com/{bucket} bucket.storage.googleapis.com/ |
| `name` | string | The name of the package. |
| `sha256` | string | Optional. The hex-encoded SHA256 checksum of the package. If the checksum is provided, the worker will verify the checksum of the package before using it. If the checksum does not match, the worker will fail to start. |

### `ParDoInstruction` fields

| Field | Type | Description |
|---|---|---|
| `input` | InstructionInput | The input. |
| `multiOutputInfos` | `array<MultiOutputInfo>` | Information about each of the outputs, if user_fn is a MultiDoFn. |
| `numOutputs` | integer (int32) | The number of outputs. |
| `sideInputs` | `array<SideInputInfo>` | Zero or more side inputs. |
| `userFn` | `map<string, any>` | The user function to invoke. |

### `ParallelInstruction` fields

| Field | Type | Description |
|---|---|---|
| `flatten` | FlattenInstruction | Additional information for Flatten instructions. |
| `name` | string | User-provided name of this operation. |
| `originalName` | string | System-defined name for the operation in the original workflow graph. |
| `outputs` | `array<InstructionOutput>` | Describes the outputs of the instruction. |
| `parDo` | ParDoInstruction | Additional information for ParDo instructions. |
| `partialGroupByKey` | PartialGroupByKeyInstruction | Additional information for PartialGroupByKey instructions. |
| `read` | ReadInstruction | Additional information for Read instructions. |
| `systemName` | string | System-defined name of this operation. Unique across the workflow. |
| `write` | WriteInstruction | Additional information for Write instructions. |

### `Parameter` fields

| Field | Type | Description |
|---|---|---|
| `key` | string | Key or name for this parameter. |
| `value` | any | Value for this parameter. |

### `ParameterMetadata` fields

| Field | Type | Description |
|---|---|---|
| `customMetadata` | `map<string, string>` | Optional. Additional metadata for describing this parameter. |
| `defaultValue` | string | Optional. The default values will pre-populate the parameter with the given value from the proto. If default_value is left empty, the parameter will be populated with a default of the relevant type, e.g. false for a boolean. |
| `enumOptions` | `array<ParameterMetadataEnumOption>` | Optional. The options shown when ENUM ParameterType is specified. |
| `groupName` | string | Optional. Specifies a group name for this parameter to be rendered under. Group header text will be rendered exactly as specified in this field. Only considered when parent_name is NOT provided. |
| `helpText` | string | Required. The help text to display for the parameter. |
| `hiddenUi` | boolean | Optional. Whether the parameter should be hidden in the UI. |
| `isOptional` | boolean | Optional. Whether the parameter is optional. Defaults to false. |
| `label` | string | Required. The label to display for the parameter. |
| `name` | string | Required. The name of the parameter. |
| `paramType` | string enum | Optional. The type of the parameter. Used for selecting input picker. Values: `DEFAULT`, `TEXT`, `GCS_READ_BUCKET`, `GCS_WRITE_BUCKET`, `GCS_READ_FILE`, `GCS_WRITE_FILE`, `GCS_READ_FOLDER`, `GCS_WRITE_FOLDER`, `PUBSUB_TOPIC`, `PUBSUB_SUBSCRIPTION`, `BIGQUERY_TABLE`, `JAVASCRIPT_UDF_FILE`, `SERVICE_ACCOUNT`, `MACHINE_TYPE`, `KMS_KEY_NAME`, `WORKER_REGION`, `WORKER_ZONE`, `BOOLEAN`, `ENUM`, `NUMBER`, `KAFKA_TOPIC` (deprecated, see Notes), `KAFKA_READ_TOPIC`, `KAFKA_WRITE_TOPIC`. |
| `parentName` | string | Optional. Specifies the name of the parent parameter. Used in conjunction with 'parent_trigger_values' to make this parameter conditional (will only be rendered conditionally). Should be mappable to a ParameterMetadata.name field. |
| `parentTriggerValues` | `array<string>` | Optional. The value(s) of the 'parent_name' parameter which will trigger this parameter to be shown. If left empty, ANY non-empty value in parent_name will trigger this parameter to be shown. Only considered when this parameter is conditional (when 'parent_name' has been provided). |
| `regexes` | `array<string>` | Optional. Regexes that the parameter must match. |

### `ParameterMetadataEnumOption` fields

| Field | Type | Description |
|---|---|---|
| `description` | string | Optional. The description to display for the enum option. |
| `label` | string | Optional. The label to display for the enum option. |
| `value` | string | Required. The value of the enum option. |

### `Parameters` fields

| Field | Type | Description |
|---|---|---|
| `cpuUtilizationTarget` | number (double) | Optional. The target CPU utilization for this schedule. |
| `latencyTarget` | string | Optional. The target latency for this schedule. |
| `maxWorkerCount` | integer (int32) | Optional. The maximum number of workers for this schedule. |
| `minWorkerCount` | integer (int32) | Optional. The minimum number of workers for this schedule. |

### `PartialGroupByKeyInstruction` fields

| Field | Type | Description |
|---|---|---|
| `input` | InstructionInput | Describes the input to the partial group-by-key instruction. |
| `inputElementCodec` | `map<string, any>` | The codec to use for interpreting an element in the input PTable. |
| `originalCombineValuesInputStoreName` | string | If this instruction includes a combining function this is the name of the intermediate store between the GBK and the CombineValues. |
| `originalCombineValuesStepName` | string | If this instruction includes a combining function, this is the name of the CombineValues instruction lifted into this instruction. |
| `sideInputs` | `array<SideInputInfo>` | Zero or more side inputs. |
| `valueCombiningFn` | `map<string, any>` | The value combining function to invoke. |

### `PerStepNamespaceMetrics` fields

| Field | Type | Description |
|---|---|---|
| `metricValues` | `array<MetricValue>` | Optional. Metrics that are recorded for this namespace and unfused step. |
| `metricsNamespace` | string | The namespace of these metrics on the worker. |
| `originalStep` | string | The original system name of the unfused step that these metrics are reported from. |

### `PerWorkerMetrics` fields

| Field | Type | Description |
|---|---|---|
| `perStepNamespaceMetrics` | `array<PerStepNamespaceMetrics>` | Optional. Metrics for a particular unfused step and namespace. |

### `PipelineDescription` fields

| Field | Type | Description |
|---|---|---|
| `displayData` | `array<DisplayData>` | Pipeline level display data. |
| `executionPipelineStage` | `array<ExecutionStageSummary>` | Description of each stage of execution of the pipeline. |
| `originalPipelineTransform` | `array<TransformSummary>` | Description of each transform in the pipeline and collections between them. |
| `stepNamesHash` | string | A hash value of the submitted pipeline portable graph step names if exists. |

### `Point` fields

| Field | Type | Description |
|---|---|---|
| `time` | string (google-datetime) | The timestamp of the point. |
| `value` | number (double) | The value of the point. |

### `Position` fields

| Field | Type | Description |
|---|---|---|
| `byteOffset` | string (int64) | Position is a byte offset. |
| `concatPosition` | ConcatPosition | CloudPosition is a concat position. |
| `end` | boolean | Position is past all other positions. Also useful for the end position of an unbounded range. |
| `key` | string | Position is a string key, ordered lexicographically. |
| `recordIndex` | string (int64) | Position is a record index. |
| `shufflePosition` | string | CloudPosition is a base64 encoded BatchShufflePosition (with FIXED sharding). |

### `ProgressTimeseries` fields

| Field | Type | Description |
|---|---|---|
| `currentProgress` | number (double) | The current progress of the component, in the range \[0,1\]. |
| `dataPoints` | `array<Point>` | History of progress for the component. Points are sorted by time. |

### `PubSubIODetails` fields

| Field | Type | Description |
|---|---|---|
| `subscription` | string | Subscription used in the connection. |
| `topic` | string | Topic accessed in the connection. |

### `PubsubLocation` fields

| Field | Type | Description |
|---|---|---|
| `dropLateData` | boolean | Indicates whether the pipeline allows late-arriving data. |
| `dynamicDestinations` | boolean | If true, then this location represents dynamic topics. |
| `idLabel` | string | If set, contains a pubsub label from which to extract record ids. If left empty, record deduplication will be strictly best effort. |
| `subscription` | string | A pubsub subscription, in the form of "pubsub.googleapis.com/subscriptions//" |
| `timestampLabel` | string | If set, contains a pubsub label from which to extract record timestamps. If left empty, record timestamps will be generated upon arrival. |
| `topic` | string | A pubsub topic, in the form of "pubsub.googleapis.com/topics//" |
| `trackingSubscription` | string | If set, specifies the pubsub subscription that will be used for tracking custom time timestamps for watermark estimation. |
| `withAttributes` | boolean | If true, then the client has requested to get pubsub attributes. |

### `PubsubSnapshotMetadata` fields

| Field | Type | Description |
|---|---|---|
| `expireTime` | string (google-datetime) | The expire time of the Pubsub snapshot. |
| `snapshotName` | string | The name of the Pubsub snapshot. |
| `topicName` | string | The name of the Pubsub topic. |

### `ReadInstruction` fields

| Field | Type | Description |
|---|---|---|
| `source` | Source | The source to read from. |

### `ReportWorkItemStatusRequest` fields

| Field | Type | Description |
|---|---|---|
| `currentWorkerTime` | string (google-datetime) | The current timestamp at the worker. |
| `location` | string | The regional endpoint (https://cloud.google.com/dataflow/docs/concepts/regional-endpoints) that contains the WorkItem's job. |
| `projectNumber` | string (int64) | Optional. The project number of the project which owns the WorkItem's job. |
| `unifiedWorkerRequest` | `map<string, any>` | Untranslated bag-of-bytes WorkProgressUpdateRequest from UnifiedWorker. `google.protobuf.Any` in REST JSON: an object with `@type` (the type URL) and the fields of that message; see Notes. |
| `workItemStatuses` | `array<WorkItemStatus>` | The order is unimportant, except that the order of the WorkItemServiceState messages in the ReportWorkItemStatusResponse corresponds to the order of WorkItemStatus messages here. |
| `workerId` | string | The ID of the worker reporting the WorkItem status. If this does not match the ID of the worker which the Dataflow service believes currently has the lease on the WorkItem, the report will be dropped (with an error response). |

### `ReportWorkItemStatusResponse` fields

| Field | Type | Description |
|---|---|---|
| `unifiedWorkerResponse` | `map<string, any>` | Untranslated bag-of-bytes WorkProgressUpdateResponse for UnifiedWorker. `google.protobuf.Any` in REST JSON: an object with `@type` (the type URL) and the fields of that message; see Notes. |
| `workItemServiceStates` | `array<WorkItemServiceState>` | A set of messages indicating the service-side state for each WorkItem whose status was reported, in the same order as the WorkItemStatus messages in the ReportWorkItemStatusRequest which resulting in this response. |

### `ReportedParallelism` fields

| Field | Type | Description |
|---|---|---|
| `isInfinite` | boolean | Specifies whether the parallelism is infinite. If true, "value" is ignored. Infinite parallelism means the service will assume that the work item can always be split into more non-empty work items by dynamic splitting. This is a work-around for lack of support for infinity by the current JSON-based Java RPC stack. |
| `value` | number (double) | Specifies the level of parallelism in case it is finite. |

### `ResolveConfigStoreSettingResponse` fields

| Field | Type | Description |
|---|---|---|
| `choices` | `array<ConfigStoreSetting>` | The list of settings that were considered during resolution. |
| `setting` | ConfigStoreSetting | The dry-run setting result. |

### `ResourceUtilizationReport` fields

| Field | Type | Description |
|---|---|---|
| `containers` | `map<string, ResourceUtilizationReport>` | Per container information. Key: container name. |
| `cpuTime` | `array<CPUTime>` | CPU utilization samples. |
| `gpuUsage` | `array<GPUUsage>` | Optional. GPU usage samples. |
| `memoryInfo` | `array<MemInfo>` | Memory utilization samples. |

### `RuntimeEnvironment` fields

| Field | Type | Description |
|---|---|---|
| `additionalExperiments` | `array<string>` | Optional. Additional experiment flags for the job, specified with the `--experiments` option. |
| `additionalPipelineOptions` | `array<string>` | Optional. Additional pipeline option flags for the job. |
| `additionalUserLabels` | `map<string, string>` | Optional. Additional user labels to be specified for the job. Keys and values should follow the restrictions specified in the labeling restrictions (https://cloud.google.com/compute/docs/labeling-resources#restrictions) page. An object containing a list of "key": value pairs. Example: { "name": "wrench", "mass": "1kg", "count": "3" }. |
| `bypassTempDirValidation` | boolean | Optional. Whether to bypass the safety checks for the job's temporary directory. Use with caution. |
| `diskSizeGb` | integer (int32) | Optional. The disk size, in gigabytes, to use on each remote Compute Engine worker instance. |
| `enableStreamingEngine` | boolean | Optional. Whether to enable Streaming Engine for the job. |
| `ipConfiguration` | string enum | Optional. Configuration for VM IPs. Values: `WORKER_IP_UNSPECIFIED`, `WORKER_IP_PUBLIC`, `WORKER_IP_PRIVATE`. |
| `kmsKeyName` | string | Optional. Name for the Cloud KMS key for the job. Key format is: projects//locations//keyRings//cryptoKeys/ |
| `machineType` | string | Optional. The machine type to use for the job. Defaults to the value from the template if not specified. |
| `maxWorkers` | integer (int32) | Optional. The maximum number of Google Compute Engine instances to be made available to your pipeline during execution, from 1 to 1000. The default value is 1. |
| `network` | string | Optional. Network to which VMs will be assigned. If empty or unspecified, the service will use the network "default". |
| `numWorkers` | integer (int32) | Optional. The initial number of Google Compute Engine instances for the job. The default value is 11. |
| `serviceAccountEmail` | string | Optional. The email address of the service account to run the job as. |
| `streamingMode` | string enum | Optional. Specifies the Streaming Engine message processing guarantees. Reduces cost and latency but might result in duplicate messages committed to storage. Designed to run simple mapping streaming ETL jobs at the lowest cost. For example, Change Data Capture (CDC) to BigQuery is a canonical use case. For more information, see Set the pipeline streaming mode (https://cloud.google.com/dataflow/docs/guides/streaming-modes). Values: `STREAMING_MODE_UNSPECIFIED`, `STREAMING_MODE_EXACTLY_ONCE`, `STREAMING_MODE_AT_LEAST_ONCE`. |
| `subnetwork` | string | Optional. Subnetwork to which VMs will be assigned, if desired. You can specify a subnetwork using either a complete URL or an abbreviated path. Expected to be of the form "https://www.googleapis.com/compute/v1/projects/HOST_PROJECT_ID/regions/REGION/subnetworks/SUBNETWORK" or "regions/REGION/subnetworks/SUBNETWORK". If the subnetwork is located in a Shared VPC network, you must use the complete URL. |
| `tempLocation` | string | Required. The Cloud Storage path to use for temporary files. Must be a valid Cloud Storage URL, beginning with `gs://`. |
| `workerRegion` | string | Required. The Compute Engine region (https://cloud.google.com/compute/docs/regions-zones/regions-zones) in which worker processing should occur, e.g. "us-west1". Mutually exclusive with worker_zone. If neither worker_region nor worker_zone is specified, default to the control plane's region. |
| `workerZone` | string | Optional. The Compute Engine zone (https://cloud.google.com/compute/docs/regions-zones/regions-zones) in which worker processing should occur, e.g. "us-west1-a". Mutually exclusive with worker_region. If neither worker_region nor worker_zone is specified, a zone in the control plane's region is chosen based on available capacity. If both `worker_zone` and `zone` are set, `worker_zone` takes precedence. |
| `zone` | string | Optional. The Compute Engine availability zone (https://cloud.google.com/compute/docs/regions-zones/regions-zones) for launching worker instances to run your pipeline. In the future, worker_zone will take precedence. |

### `RuntimeMetadata` fields

| Field | Type | Description |
|---|---|---|
| `parameters` | `array<ParameterMetadata>` | The parameters for the template. |
| `sdkInfo` | SDKInfo | SDK Info for the template. |

### `RuntimeUpdatableParams` fields

| Field | Type | Description |
|---|---|---|
| `acceptableBacklogDuration` | string (google-duration) | Optional. Deprecated: Use `latency_tier` instead. The backlog threshold duration in seconds for autoscaling. Value must be non-negative. REST JSON field name of the replacement (a separate field with its own type; see its row): `latencyTier` (`latency_tier` in the description). |
| `autoscalingTier` | string | Optional. Deprecated: Use `latency_tier` instead. The backlog threshold tier for autoscaling. Value must be one of "low-latency", "medium-latency", or "high-latency". REST JSON field name of the replacement (a separate field with its own type; see its row): `latencyTier` (`latency_tier` in the description). |
| `latencyTier` | string | Optional. The backlog threshold tier for autoscaling. Value must be one of "low-latency", "medium-latency", or "high-latency". |
| `maxNumWorkers` | integer (int32) | The maximum number of workers to cap autoscaling at. This field is currently only supported for Streaming Engine jobs. |
| `minNumWorkers` | integer (int32) | The minimum number of workers to scale down to. This field is currently only supported for Streaming Engine jobs. |
| `schedules` | `array<AutoscalingSchedule>` | Optional. The schedule for autoscaling. |
| `workerUtilizationHint` | number (double) | Target worker utilization, compared against the aggregate utilization of the worker pool by autoscaler, to determine upscaling and downscaling when absent other constraints such as backlog. For more information, see Update an existing pipeline (https://cloud.google.com/dataflow/docs/guides/updating-a-pipeline). |

### `SDKInfo` fields

| Field | Type | Description |
|---|---|---|
| `language` | string enum | Required. The SDK Language. Values: `UNKNOWN`, `JAVA`, `PYTHON`, `GO`, `YAML`. |
| `version` | string | Optional. The SDK version. |

### `Sdk` fields

| Field | Type | Description |
|---|---|---|
| `sdkId` | string | The SDK harness id. |
| `stacks` | `array<Stack>` | The stacktraces for the processes running on the SDK harness. |

### `SdkBug` fields

| Field | Type | Description |
|---|---|---|
| `severity` | string enum | Output only. How severe the SDK bug is. Values: `SEVERITY_UNSPECIFIED`, `NOTICE`, `WARNING`, `SEVERE`. |
| `type` | string enum | Output only. Describes the impact of this SDK bug. Values: `TYPE_UNSPECIFIED`, `GENERAL`, `PERFORMANCE`, `DATALOSS`. |
| `uri` | string | Output only. Link to more information on the bug. |

### `SdkHarnessContainerImage` fields

| Field | Type | Description |
|---|---|---|
| `capabilities` | `array<string>` | The set of capabilities enumerated in the above Environment proto. See also beam_runner_api.proto (https://github.com/apache/beam/blob/master/model/pipeline/src/main/proto/org/apache/beam/model/pipeline/v1/beam_runner_api.proto) |
| `containerImage` | string | A docker container image that resides in Google Container Registry. |
| `environmentId` | string | Environment ID for the Beam runner API proto Environment that corresponds to the current SDK Harness. |
| `useSingleCorePerContainer` | boolean | If true, recommends the Dataflow service to use only one core per SDK container instance with this image. If false (or unset) recommends using more than one core per SDK container instance with this image for efficiency. Note that Dataflow service may choose to override this property if needed. |

### `SdkVersion` fields

| Field | Type | Description |
|---|---|---|
| `bugs` | `array<SdkBug>` | Output only. Known bugs found in this SDK version. |
| `sdkSupportStatus` | string enum | The support status for this SDK version. Values: `UNKNOWN`, `SUPPORTED`, `STALE`, `DEPRECATED`, `UNSUPPORTED`. |
| `version` | string | The version of the SDK used to run the job. |
| `versionDisplayName` | string | A readable string describing the version of the SDK. |

### `SendDebugCaptureRequest` fields

| Field | Type | Description |
|---|---|---|
| `componentId` | string | The internal component id for which debug information is sent. |
| `data` | string | The encoded debug information. |
| `dataFormat` | string enum | Format for the data field above (id=5). Values: `DATA_FORMAT_UNSPECIFIED`, `RAW`, `JSON`, `ZLIB`, `BROTLI`. |
| `location` | string | The regional endpoint (https://cloud.google.com/dataflow/docs/concepts/regional-endpoints) that contains the job specified by job_id. |
| `workerId` | string | The worker id, i.e., VM hostname. |

### `SendWorkerMessagesRequest` fields

| Field | Type | Description |
|---|---|---|
| `location` | string | The regional endpoint (https://cloud.google.com/dataflow/docs/concepts/regional-endpoints) that contains the job. |
| `workerMessages` | `array<WorkerMessage>` | The WorkerMessages to send. |

### `SendWorkerMessagesResponse` fields

| Field | Type | Description |
|---|---|---|
| `workerMessageResponses` | `array<WorkerMessageResponse>` | The servers response to the worker messages. |

### `SeqMapTask` fields

| Field | Type | Description |
|---|---|---|
| `inputs` | `array<SideInputInfo>` | Information about each of the inputs. |
| `name` | string | The user-provided name of the SeqDo operation. |
| `outputInfos` | `array<SeqMapTaskOutputInfo>` | Information about each of the outputs. |
| `stageName` | string | System-defined name of the stage containing the SeqDo operation. Unique across the workflow. |
| `systemName` | string | System-defined name of the SeqDo operation. Unique across the workflow. |
| `userFn` | `map<string, any>` | The user function to invoke. |

### `SeqMapTaskOutputInfo` fields

| Field | Type | Description |
|---|---|---|
| `sink` | Sink | The sink to write the output value to. |
| `tag` | string | The id of the TupleTag the user code will tag the output value by. |

### `ServiceResources` fields

| Field | Type | Description |
|---|---|---|
| `zones` | `array<string>` | Output only. List of Cloud Zones being used by the Dataflow Service for this job. Example: us-central1-c |

### `ShellTask` fields

| Field | Type | Description |
|---|---|---|
| `command` | string | The shell command to run. |
| `exitCode` | integer (int32) | Exit code for the task. |

### `SideInputInfo` fields

| Field | Type | Description |
|---|---|---|
| `kind` | `map<string, any>` | How to interpret the source element(s) as a side input value. |
| `sources` | `array<Source>` | The source(s) to read element(s) from to get the value of this side input. If more than one source, then the elements are taken from the sources, in the specified order if order matters. At least one source is required. |
| `tag` | string | The id of the tag the user code will access this side input by; this should correspond to the tag of some MultiOutputInfo. |

## Notes

- Generated from the Discovery document(s) v1b3 of `dataflow` (retrieved 2026-12-23; byte-identical to `googleapiclient/discovery_cache/documents/dataflow.<version>.json` in google-api-python-client v2.204.1, commit `e891d4c`, use these pinned files for type lookups: v1b3 (revision 20261116) https://github.com/googleapis/google-api-python-client/blob/e891d4cc165f399f9f2619e4ad62095154e634a7/googleapiclient/discovery_cache/documents/dataflow.v1b3.json); a type with the same fields in several versions shows the preferred version; a type whose fields differ between versions is listed once per version (the preferred version's heading has no suffix, the other versions' headings have the suffix `(version)`), and each type's `Version` line names the document it was taken from. A `$ref` resolves to the definition of the same version.
- Deprecated enum values: a value marked "(deprecated)" in a Values list is marked deprecated in the Discovery document (its `enumDeprecated` entry, or an `enumDescriptions` entry that begins with "Deprecated"); where that entry reads "Deprecated: Use `X` instead.", the mark names `X`. Use the named replacement, or a value that is not deprecated, in new requests.
- Corrected from the source proto: the label key regular expression of `Job.labels` lost its bracket expressions in the Discovery document (shown as `\p{Ll}\p{Lo}{0,62}`); the proto comment reads "Keys must conform to regexp:  `[\p{Ll}\p{Lo}][\p{Ll}\p{Lo}\p{N}_-]{0,62}`" (backticks added) (`google/dataflow/v1beta3/jobs.proto`, https://github.com/googleapis/googleapis/blob/97f6460c3558c1435d7fd001a9251f8df058ae2f/google/dataflow/v1beta3/jobs.proto, commit `97f6460`, retrieved 2026-11-28).
- A field marked `google.protobuf.Any` is `map<string, any>` in the Discovery document, whose definition says "Contains field @type with type URL". The protobuf JSON mapping (https://protobuf.dev/programming-guides/json/) writes it as an object with `@type` and the fields of the embedded message; a message with a special JSON form (such as `Duration`) goes in a `value` field next to `@type`.
- Google-internal links in the Discovery descriptions (short links `go/`, `b/`, `cs/`, `google3/` and `yaqs/`, their `http://` forms such as `http://go/...`, and links to Google-internal hosts such as `*.corp.google.com` and `*.googleplex.com`, with or without a scheme) are replaced with `(internal link)`; they are not reachable outside Google.
- Descriptions not marked as corrected are verbatim from Discovery, which drops angle-bracket placeholders of the source comments (on this page: `FlexTemplateRuntimeEnvironment.kmsKeyName`, `RuntimeEnvironment.kmsKeyName`): a format such as `projects//locations/global` stands for `projects/{project}/locations/global` (likewise `"@.iam.gserviceaccount.com"` lost the account ID before `@`, and a name format ending in a collection such as `projects/*/locations/*/registrations/` lost its last ID), and an expression such as `... && in labels` lost its left operand (for example `'label_value' in labels`). Check the method or field in the product's REST reference before relying on such a format.
- Deprecated: `ApproximateProgress.percentComplete` (`deprecated: true` in the Discovery document). The Discovery document states no replacement.
- Deprecated: `ApproximateProgress.position` (`deprecated: true` in the Discovery document). The Discovery document states no replacement.
- Deprecated: `ApproximateProgress.remainingTime` (`deprecated: true` in the Discovery document). The Discovery document states no replacement.
- Deprecated: `Job.executionInfo` (its Discovery description). The Discovery document states no replacement.
- Deprecated: `JobMessage.id` (its Discovery description). The Discovery document states no replacement.
- Deprecated: `KeyRangeLocation.deprecatedPersistentDirectory` (`deprecated: true` in the Discovery document and its description). The Discovery document states no replacement.
- Deprecated: `RuntimeUpdatableParams.acceptableBacklogDuration` (`deprecated: true` in the Discovery document and its description). Replacement or status stated in the description: "Deprecated: Use `latency_tier` instead." REST JSON field name of the replacement (a separate field with its own type; see its row): `latencyTier` (`latency_tier` in the description).
- Deprecated: `RuntimeUpdatableParams.autoscalingTier` (`deprecated: true` in the Discovery document and its description). Replacement or status stated in the description: "Deprecated: Use `latency_tier` instead." REST JSON field name of the replacement (a separate field with its own type; see its row): `latencyTier` (`latency_tier` in the description).
- Source: https://dataflow.googleapis.com/$discovery/rest?version=v1b3 (https://developers.google.com/discovery)

## Related

- [README.md](./README.md)
