---
source: https://dataflow.googleapis.com/$discovery/rest?version=v1b3
---

# Dataflow API message schemas (dataflow) (part 2/2)

## Signature / Usage

Message types referenced by the methods listed under `references/rest/dataflow/`.

### `Sink`

- A sink that records can be encoded and written to.
- Version: v1b3

### `Snapshot`

- Represents a snapshot of a job.
- Version: v1b3

### `SnapshotJobRequest`

- Request to create a snapshot of a job.
- Version: v1b3

### `Source`

- A source that records can be read and decoded from.
- Version: v1b3

### `SourceFork`

- DEPRECATED in favor of DynamicSourceSplit.
- Version: v1b3

### `SourceGetMetadataRequest`

- A request to compute the SourceMetadata of a Source.
- Version: v1b3

### `SourceGetMetadataResponse`

- The result of a SourceGetMetadataOperation.
- Version: v1b3

### `SourceMetadata`

- Metadata about a Source useful for automatically optimizing and tuning the pipeline, etc.
- Version: v1b3

### `SourceOperationRequest`

- A work item that represents the different operations that can be performed on a user-defined Source specification.
- Version: v1b3

### `SourceOperationResponse`

- The result of a SourceOperationRequest, specified in ReportWorkItemStatusRequest.source_operation when the work item is completed.
- Version: v1b3

### `SourceSplitOptions`

- Hints for splitting a Source into bundles (parts for parallel processing) using SourceSplitRequest.
- Version: v1b3

### `SourceSplitRequest`

- Represents the operation to split a high-level Source specification into bundles (parts for parallel processing). At a high level, splitting of a source into bundles happens as follows: SourceSplitRequest is applied to the source. If it returns SOURCE_SPLIT_OUTCOME_USE_CURRENT, no further splitting happens and the source is used "as is". Otherwise, splitting is applied recursively to each produced DerivedSource. As an optimization, for any Source, if its does_not_need_splitting is true, the framework assumes that splitting this source would return SOURCE_SPLIT_OUTCOME_USE_CURRENT, and doesn't initiate a SourceSplitRequest. This applies both to the initial source being split and to bundles produced from it.
- Version: v1b3

### `SourceSplitResponse`

- The response to a SourceSplitRequest.
- Version: v1b3

### `SourceSplitShard`

- DEPRECATED in favor of DerivedSource.
- Version: v1b3

### `SpannerIODetails`

- Metadata for a Spanner connector used by the job.
- Version: v1b3

### `SplitInt64`

- A representation of an int64, n, that is immune to precision loss when encoded in JSON.
- Version: v1b3

### `Stack`

- A structuredstacktrace for a process running on the worker.
- Version: v1b3

### `StageExecutionDetails`

- Information about the workers and work items within a stage.
- Version: v1b3

### `StageSource`

- Description of an input or output of an execution stage.
- Version: v1b3

### `StageSummary`

- Information about a particular execution stage of a job.
- Version: v1b3

### `StateFamilyConfig`

- State family configuration.
- Version: v1b3

### `Status`

- The `Status` type defines a logical error model that is suitable for different programming environments, including REST APIs and RPC APIs. It is used by gRPC (https://github.com/grpc). Each `Status` message contains three pieces of data: error code, error message, and error details. You can find out more about this error model and how to work with it in the API Design Guide (https://cloud.google.com/apis/design/errors).
- Version: v1b3

### `Step`

- Defines a particular step within a Cloud Dataflow job. A job consists of multiple steps, each of which performs some specific operation as part of the overall job. Data is typically passed from one step to another as part of the job. \*\*Note:\*\* The properties of this object are not stable and might change. Here's an example of a sequence of steps which together implement a Map-Reduce job: \* Read a collection of data from some source, parsing the collection's elements. \* Validate the elements. \* Apply a user-defined function to map each element to some value and extract an element-specific key value. \* Group elements with the same key into a single element with that key, transforming a multiply-keyed collection into a uniquely-keyed collection. \* Write the elements out to some data sink. Note that the Cloud Dataflow service may be used to run many different types of jobs, not just Map-Reduce.
- Version: v1b3

### `Straggler`

- Information for a straggler.
- Version: v1b3

### `StragglerDebuggingInfo`

- Information useful for debugging a straggler. Each type will provide specialized debugging information relevant for a particular cause. The StragglerDebuggingInfo will be 1:1 mapping to the StragglerCause enum.
- Version: v1b3

### `StragglerInfo`

- Information useful for straggler identification and debugging.
- Version: v1b3

### `StragglerSummary`

- Summarized straggler identification details.
- Version: v1b3

### `StreamLocation`

- Describes a stream of data, either as input to be processed or as output of a streaming Dataflow job.
- Version: v1b3

### `StreamingApplianceSnapshotConfig`

- Streaming appliance snapshot configuration.
- Version: v1b3

### `StreamingComputationConfig`

- Configuration information for a single streaming computation.
- Version: v1b3

### `StreamingComputationRanges`

- Describes full or partial data disk assignment information of the computation ranges.
- Version: v1b3

### `StreamingComputationTask`

- A task which describes what action should be performed for the specified streaming computation ranges.
- Version: v1b3

### `StreamingConfigTask`

- A task that carries configuration information for streaming computations.
- Version: v1b3

### `StreamingOperationalLimits`

- Operational limits imposed on streaming jobs by the backend.
- Version: v1b3

### `StreamingScalingReport`

- Contains per-user worker telemetry used in streaming autoscaling.
- Version: v1b3

### `StreamingScalingReportResponse`

- Contains per-user-worker streaming scaling recommendation from the backend.
- Version: v1b3

### `StreamingSetupTask`

- A task which initializes part of a streaming Dataflow job.
- Version: v1b3

### `StreamingSideInputLocation`

- Identifies the location of a streaming side input.
- Version: v1b3

### `StreamingStageLocation`

- Identifies the location of a streaming computation stage, for stage-to-stage communication.
- Version: v1b3

### `StreamingStragglerInfo`

- Information useful for streaming straggler identification and debugging.
- Version: v1b3

### `StringList`

- A metric value representing a list of strings.
- Version: v1b3

### `StructuredMessage`

- A rich message format, including a human readable string, a key for identifying the message, and structured data associated with the message for programmatic consumption.
- Version: v1b3

### `TaskRunnerSettings`

- Taskrunner configuration settings.
- Version: v1b3

### `TemplateMetadata`

- Metadata describing a template.
- Version: v1b3

### `TopologyConfig`

- Global topology of the streaming Dataflow job, including all computations and their sharded locations.
- Version: v1b3

### `TransformSummary`

- Description of the type, names/ids, and input/outputs for a transform.
- Version: v1b3

### `WorkItem`

- WorkItem represents basic information about a WorkItem to be executed in the cloud.
- Version: v1b3

### `WorkItemDetails`

- Information about an individual work item execution.
- Version: v1b3

### `WorkItemServiceState`

- The Dataflow service's idea of the current state of a WorkItem being processed by a worker.
- Version: v1b3

### `WorkItemStatus`

- Conveys a worker's progress through the work described by a WorkItem.
- Version: v1b3

### `WorkerDetails`

- Information about a worker
- Version: v1b3

### `WorkerHealthReport`

- WorkerHealthReport contains information about the health of a worker. The VM should be identified by the labels attached to the WorkerMessage that this health ping belongs to.
- Version: v1b3

### `WorkerHealthReportResponse`

- WorkerHealthReportResponse contains information returned to the worker in response to a health ping.
- Version: v1b3

### `WorkerLifecycleEvent`

- A report of an event in a worker's lifecycle. The proto contains one event, because the worker is expected to asynchronously send each message immediately after the event. Due to this asynchrony, messages may arrive out of order (or missing), and it is up to the consumer to interpret. The timestamp of the event is in the enclosing WorkerMessage proto.
- Version: v1b3

### `WorkerMessage`

- WorkerMessage provides information to the backend about a worker.
- Version: v1b3

### `WorkerMessageCode`

- A message code is used to report status and error messages to the service. The message codes are intended to be machine readable. The service will take care of translating these into user understandable messages if necessary. Example use cases: 1. Worker processes reporting successful startup. 2. Worker processes reporting specific errors (e.g. package staging failure).
- Version: v1b3

### `WorkerMessageResponse`

- A worker_message response allows the server to pass information to the sender.
- Version: v1b3

### `WorkerPool`

- Describes one particular pool of Cloud Dataflow workers to be instantiated by the Cloud Dataflow service in order to perform the computations required by a job. Note that a workflow job may use multiple pools, in order to match the various computational requirements of the various stages of the job.
- Version: v1b3

### `WorkerSettings`

- Provides data to pass through to the worker harness.
- Version: v1b3

### `WorkerShutdownNotice`

- Shutdown notification from workers. This is to be sent by the shutdown script of the worker VM so that the backend knows that the VM is being shut down.
- Version: v1b3

### `WorkerShutdownNoticeResponse`

- Service-side response to WorkerMessage issuing shutdown notice.
- Version: v1b3
- Fields: none in the Discovery document (REST JSON form: `{}`)

### `WorkerThreadScalingReport`

- Contains information about the thread scaling information of a worker.
- Version: v1b3

### `WorkerThreadScalingReportResponse`

- Contains the thread scaling recommendation for a worker from the backend.
- Version: v1b3

### `WriteInstruction`

- An instruction that writes records. Takes one input, produces no outputs.
- Version: v1b3

### Shape of `Sink`

Generated from the Discovery schema (not in the official docs); values show each field type:

```json
{
  "codec": "map<string, any>",
  "spec": "map<string, any>"
}
```

### Example `Sink` value

Generated from the field types (not in the official docs): a JSON value that matches the table, with empty strings, `0` (`1` where the description allows only positive values), `false`, empty arrays and objects (a nested object is left empty, so its required fields are not shown), and for an enum its first value other than `*_UNSPECIFIED` and deprecated values. int64 values are JSON strings, as in the Discovery `format`. It shows the JSON shape only; it is not a request to send as is (fill in the values the method needs, and omit output-only fields in requests).

```json
{
  "codec": {},
  "spec": {}
}
```

## Options / Props

### `Sink` fields

| Field | Type | Description |
|---|---|---|
| `codec` | `map<string, any>` | The codec to use to encode data written to the sink. |
| `spec` | `map<string, any>` | The sink to write to, plus its parameters. |

### `Snapshot` fields

| Field | Type | Description |
|---|---|---|
| `creationTime` | string (google-datetime) | The time this snapshot was created. |
| `description` | string | User specified description of the snapshot. Maybe empty. |
| `diskSizeBytes` | string (int64) | The disk byte size of the snapshot. Only available for snapshots in READY state. |
| `id` | string | The unique ID of this snapshot. |
| `projectId` | string | The project this snapshot belongs to. |
| `pubsubMetadata` | `array<PubsubSnapshotMetadata>` | Pub/Sub snapshot metadata. |
| `region` | string | Cloud region where this snapshot lives in, e.g., "us-central1". |
| `sourceJobId` | string | The job this snapshot was created from. |
| `state` | string enum | State of the snapshot. Values: `UNKNOWN_SNAPSHOT_STATE`, `PENDING`, `RUNNING`, `READY`, `FAILED`, `DELETED`. |
| `ttl` | string (google-duration) | The time after which this snapshot will be automatically deleted. |

### `SnapshotJobRequest` fields

| Field | Type | Description |
|---|---|---|
| `description` | string | User specified description of the snapshot. Maybe empty. |
| `location` | string | The location that contains this job. |
| `snapshotSources` | boolean | If true, perform snapshots for sources which support this. |
| `ttl` | string (google-duration) | TTL for the snapshot. |

### `Source` fields

| Field | Type | Description |
|---|---|---|
| `baseSpecs` | `array<map<string, any>>` | While splitting, sources may specify the produced bundles as differences against another source, in order to save backend-side memory and allow bigger jobs. For details, see SourceSplitRequest. To support this use case, the full set of parameters of the source is logically obtained by taking the latest explicitly specified value of each parameter in the order: base_specs (later items win), spec (overrides anything in base_specs). |
| `codec` | `map<string, any>` | The codec to use to decode data read from the source. |
| `doesNotNeedSplitting` | boolean | Setting this value to true hints to the framework that the source doesn't need splitting, and using SourceSplitRequest on it would yield SOURCE_SPLIT_OUTCOME_USE_CURRENT. E.g. a file splitter may set this to true when splitting a single file into a set of byte ranges of appropriate size, and set this to false when splitting a filepattern into individual files. However, for efficiency, a file splitter may decide to produce file subranges directly from the filepattern to avoid a splitting round-trip. See SourceSplitRequest for an overview of the splitting process. This field is meaningful only in the Source objects populated by the user (e.g. when filling in a DerivedSource). Source objects supplied by the framework to the user don't have this field populated. |
| `metadata` | SourceMetadata | Optionally, metadata for this source can be supplied right away, avoiding a SourceGetMetadataOperation roundtrip (see SourceOperationRequest). This field is meaningful only in the Source objects populated by the user (e.g. when filling in a DerivedSource). Source objects supplied by the framework to the user don't have this field populated. |
| `spec` | `map<string, any>` | The source to read from, plus its parameters. |

### `SourceFork` fields

| Field | Type | Description |
|---|---|---|
| `primary` | SourceSplitShard | DEPRECATED |
| `primarySource` | DerivedSource | DEPRECATED |
| `residual` | SourceSplitShard | DEPRECATED |
| `residualSource` | DerivedSource | DEPRECATED |

### `SourceGetMetadataRequest` fields

| Field | Type | Description |
|---|---|---|
| `source` | Source | Specification of the source whose metadata should be computed. |

### `SourceGetMetadataResponse` fields

| Field | Type | Description |
|---|---|---|
| `metadata` | SourceMetadata | The computed metadata. |

### `SourceMetadata` fields

| Field | Type | Description |
|---|---|---|
| `estimatedSizeBytes` | string (int64) | An estimate of the total size (in bytes) of the data that would be read from this source. This estimate is in terms of external storage size, before any decompression or other processing done by the reader. |
| `infinite` | boolean | Specifies that the size of this source is known to be infinite (this is a streaming source). |
| `producesSortedKeys` | boolean | Whether this source is known to produce key/value pairs with the (encoded) keys in lexicographically sorted order. |

### `SourceOperationRequest` fields

| Field | Type | Description |
|---|---|---|
| `getMetadata` | SourceGetMetadataRequest | Information about a request to get metadata about a source. |
| `name` | string | User-provided name of the Read instruction for this source. |
| `originalName` | string | System-defined name for the Read instruction for this source in the original workflow graph. |
| `split` | SourceSplitRequest | Information about a request to split a source. |
| `stageName` | string | System-defined name of the stage containing the source operation. Unique across the workflow. |
| `systemName` | string | System-defined name of the Read instruction for this source. Unique across the workflow. |

### `SourceOperationResponse` fields

| Field | Type | Description |
|---|---|---|
| `getMetadata` | SourceGetMetadataResponse | A response to a request to get metadata about a source. |
| `split` | SourceSplitResponse | A response to a request to split a source. |

### `SourceSplitOptions` fields

| Field | Type | Description |
|---|---|---|
| `desiredBundleSizeBytes` | string (int64) | The source should be split into a set of bundles where the estimated size of each is approximately this many bytes. |
| `desiredShardSizeBytes` | string (int64) | DEPRECATED in favor of desired_bundle_size_bytes. REST JSON field name of the replacement (a separate field with its own type; see its row): `desiredBundleSizeBytes` (`desired_bundle_size_bytes` in the description). |

### `SourceSplitRequest` fields

| Field | Type | Description |
|---|---|---|
| `options` | SourceSplitOptions | Hints for tuning the splitting process. |
| `source` | Source | Specification of the source to be split. |

### `SourceSplitResponse` fields

| Field | Type | Description |
|---|---|---|
| `bundles` | `array<DerivedSource>` | If outcome is SPLITTING_HAPPENED, then this is a list of bundles into which the source was split. Otherwise this field is ignored. This list can be empty, which means the source represents an empty input. |
| `outcome` | string enum | Indicates whether splitting happened and produced a list of bundles. If this is USE_CURRENT_SOURCE_AS_IS, the current source should be processed "as is" without splitting. "bundles" is ignored in this case. If this is SPLITTING_HAPPENED, then "bundles" contains a list of bundles into which the source was split. Values: `SOURCE_SPLIT_OUTCOME_UNKNOWN`, `SOURCE_SPLIT_OUTCOME_USE_CURRENT`, `SOURCE_SPLIT_OUTCOME_SPLITTING_HAPPENED`. |
| `shards` | `array<SourceSplitShard>` | DEPRECATED in favor of bundles. |

### `SourceSplitShard` fields

| Field | Type | Description |
|---|---|---|
| `derivationMode` | string enum | DEPRECATED Values: `SOURCE_DERIVATION_MODE_UNKNOWN`, `SOURCE_DERIVATION_MODE_INDEPENDENT`, `SOURCE_DERIVATION_MODE_CHILD_OF_CURRENT`, `SOURCE_DERIVATION_MODE_SIBLING_OF_CURRENT`. |
| `source` | Source | DEPRECATED |

### `SpannerIODetails` fields

| Field | Type | Description |
|---|---|---|
| `databaseId` | string | DatabaseId accessed in the connection. |
| `instanceId` | string | InstanceId accessed in the connection. |
| `projectId` | string | ProjectId accessed in the connection. |

### `SplitInt64` fields

| Field | Type | Description |
|---|---|---|
| `highBits` | integer (int32) | The high order bits, including the sign: n >> 32. |
| `lowBits` | integer (uint32) | The low order bits: n & 0xffffffff. |

### `Stack` fields

| Field | Type | Description |
|---|---|---|
| `stackContent` | string | The raw stack trace. |
| `threadCount` | integer (int32) | With java thread dumps we may get collapsed stacks e.g., N threads in stack "". Instead of having to copy over the same stack trace N times, this int field captures this. |
| `threadName` | string | Thread name. For example, "CommitThread-0,10,main" |
| `threadState` | string | The state of the thread. For example, "WAITING". |
| `timestamp` | string (google-datetime) | Timestamp at which the stack was captured. |

### `StageExecutionDetails` fields

| Field | Type | Description |
|---|---|---|
| `nextPageToken` | string | If present, this response does not contain all requested tasks. To obtain the next page of results, repeat the request with page_token set to this value. |
| `workers` | `array<WorkerDetails>` | Workers that have done work on the stage. |

### `StageSource` fields

| Field | Type | Description |
|---|---|---|
| `name` | string | Dataflow service generated name for this source. |
| `originalTransformOrCollection` | string | User name for the original user transform or collection with which this source is most closely associated. |
| `sizeBytes` | string (int64) | Size of the source, if measurable. |
| `userName` | string | Human-readable name for this source; may be user or system generated. |

### `StageSummary` fields

| Field | Type | Description |
|---|---|---|
| `endTime` | string (google-datetime) | End time of this stage. If the work item is completed, this is the actual end time of the stage. Otherwise, it is the predicted end time. |
| `metrics` | `array<MetricUpdate>` | Metrics for this stage. |
| `progress` | ProgressTimeseries | Progress for this stage. Only applicable to Batch jobs. |
| `stageId` | string | ID of this stage |
| `startTime` | string (google-datetime) | Start time of this stage. |
| `state` | string enum | State of this stage. Values: `EXECUTION_STATE_UNKNOWN`, `EXECUTION_STATE_NOT_STARTED`, `EXECUTION_STATE_RUNNING`, `EXECUTION_STATE_SUCCEEDED`, `EXECUTION_STATE_FAILED`, `EXECUTION_STATE_CANCELLED`. |
| `stragglerSummary` | StragglerSummary | Straggler summary for this stage. |

### `StateFamilyConfig` fields

| Field | Type | Description |
|---|---|---|
| `isRead` | boolean | If true, this family corresponds to a read operation. |
| `stateFamily` | string | The state family value. |

### `Status` fields

| Field | Type | Description |
|---|---|---|
| `code` | integer (int32) | The status code, which should be an enum value of google.rpc.Code. |
| `details` | `array<map<string, any>>` | A list of messages that carry the error details. There is a common set of message types for APIs to use. `google.protobuf.Any` in REST JSON: an object with `@type` (the type URL) and the fields of that message; see Notes. |
| `message` | string | A developer-facing error message, which should be in English. Any user-facing error message should be localized and sent in the google.rpc.Status.details field, or localized by the client. |

### `Step` fields

| Field | Type | Description |
|---|---|---|
| `kind` | string | The kind of step in the Cloud Dataflow job. |
| `name` | string | The name that identifies the step. This must be unique for each step with respect to all other steps in the Cloud Dataflow job. |
| `properties` | `map<string, any>` | Named properties associated with the step. Each kind of predefined step has its own required set of properties. Must be provided on Create. Only retrieved with `JOB_VIEW_ALL`. |

### `Straggler` fields

| Field | Type | Description |
|---|---|---|
| `batchStraggler` | StragglerInfo | Batch straggler identification and debugging information. |
| `streamingStraggler` | StreamingStragglerInfo | Streaming straggler identification and debugging information. |

### `StragglerDebuggingInfo` fields

| Field | Type | Description |
|---|---|---|
| `hotKey` | HotKeyDebuggingInfo | Hot key debugging details. |

### `StragglerInfo` fields

| Field | Type | Description |
|---|---|---|
| `causes` | `map<string, StragglerDebuggingInfo>` | The straggler causes, keyed by the string representation of the StragglerCause enum and contains specialized debugging information for each straggler cause. |
| `startTime` | string (google-datetime) | The time when the work item attempt became a straggler. |

### `StragglerSummary` fields

| Field | Type | Description |
|---|---|---|
| `recentStragglers` | `array<Straggler>` | The most recent stragglers. |
| `stragglerCauseCount` | `map<string, string (int64)>` | Aggregated counts of straggler causes, keyed by the string representation of the StragglerCause enum. |
| `totalStragglerCount` | string (int64) | The total count of stragglers. |

### `StreamLocation` fields

| Field | Type | Description |
|---|---|---|
| `customSourceLocation` | CustomSourceLocation | The stream is a custom source. |
| `pubsubLocation` | PubsubLocation | The stream is a pubsub stream. |
| `sideInputLocation` | StreamingSideInputLocation | The stream is a streaming side input. |
| `streamingStageLocation` | StreamingStageLocation | The stream is part of another computation within the current streaming Dataflow job. |

### `StreamingApplianceSnapshotConfig` fields

| Field | Type | Description |
|---|---|---|
| `importStateEndpoint` | string | Indicates which endpoint is used to import appliance state. |
| `snapshotId` | string | If set, indicates the snapshot id for the snapshot being performed. |

### `StreamingComputationConfig` fields

| Field | Type | Description |
|---|---|---|
| `computationId` | string | Unique identifier for this computation. |
| `instructions` | `array<ParallelInstruction>` | Instructions that comprise the computation. |
| `stageName` | string | Stage name of this computation. |
| `systemName` | string | System defined name for this computation. |
| `transformUserNameToStateFamily` | `map<string, string>` | Map from user name of stateful transforms in this stage to their state family. |

### `StreamingComputationRanges` fields

| Field | Type | Description |
|---|---|---|
| `computationId` | string | The ID of the computation. |
| `rangeAssignments` | `array<KeyRangeDataDiskAssignment>` | Data disk assignments for ranges from this computation. |

### `StreamingComputationTask` fields

| Field | Type | Description |
|---|---|---|
| `computationRanges` | `array<StreamingComputationRanges>` | Contains ranges of a streaming computation this task should apply to. |
| `dataDisks` | `array<MountedDataDisk>` | Describes the set of data disks this task should apply to. |
| `taskType` | string enum | A type of streaming computation task. Values: `STREAMING_COMPUTATION_TASK_UNKNOWN`, `STREAMING_COMPUTATION_TASK_STOP`, `STREAMING_COMPUTATION_TASK_START`. |

### `StreamingConfigTask` fields

| Field | Type | Description |
|---|---|---|
| `commitStreamChunkSizeBytes` | string (int64) | Chunk size for commit streams from the harness to windmill. |
| `getDataStreamChunkSizeBytes` | string (int64) | Chunk size for get data streams from the harness to windmill. |
| `maxWorkItemCommitBytes` | string (int64) | Maximum size for work item commit supported windmill storage layer. |
| `operationalLimits` | StreamingOperationalLimits | Operational limits for the streaming job. Can be used by the worker to validate outputs sent to the backend. |
| `streamingComputationConfigs` | `array<StreamingComputationConfig>` | Set of computation configuration information. |
| `streamingEngineStateTagEncodingVersion` | integer (int32) | Optional. The state tag encoding format version for streaming engine jobs. |
| `userStepToStateFamilyNameMap` | `map<string, string>` | Map from user step names to state families. |
| `userWorkerRunnerV1Settings` | string (byte) | Binary encoded proto to control runtime behavior of the java runner v1 user worker. |
| `userWorkerRunnerV2Settings` | string (byte) | Binary encoded proto to control runtime behavior of the runner v2 user worker. |
| `windmillServiceEndpoint` | string | If present, the worker must use this endpoint to communicate with Windmill Service dispatchers, otherwise the worker must continue to use whatever endpoint it had been using. |
| `windmillServicePort` | string (int64) | If present, the worker must use this port to communicate with Windmill Service dispatchers. Only applicable when windmill_service_endpoint is specified. |

### `StreamingOperationalLimits` fields

| Field | Type | Description |
|---|---|---|
| `maxBagElementBytes` | string (int64) | The maximum size for an element in bag state. |
| `maxGlobalDataBytes` | string (int64) | The maximum size for an element in global data. |
| `maxKeyBytes` | string (int64) | The maximum size allowed for a key. |
| `maxProductionOutputBytes` | string (int64) | The maximum size for a single output element. |
| `maxSortedListElementBytes` | string (int64) | The maximum size for an element in sorted list state. |
| `maxSourceStateBytes` | string (int64) | The maximum size for a source state update. |
| `maxTagBytes` | string (int64) | The maximum size for a state tag. |
| `maxValueBytes` | string (int64) | The maximum size for a value state field. |

### `StreamingScalingReport` fields

| Field | Type | Description |
|---|---|---|
| `activeBundleCount` | integer (int32) | — Deprecated (`deprecated: true` in the Discovery document; see Notes). |
| `activeThreadCount` | integer (int32) | Current acive thread count. |
| `maximumBundleCount` | integer (int32) | Maximum bundle count. |
| `maximumBytes` | string (int64) | Maximum bytes. |
| `maximumBytesCount` | integer (int32) | — Deprecated (`deprecated: true` in the Discovery document; see Notes). |
| `maximumThreadCount` | integer (int32) | Maximum thread count limit. |
| `outstandingBundleCount` | integer (int32) | Current outstanding bundle count. |
| `outstandingBytes` | string (int64) | Current outstanding bytes. |
| `outstandingBytesCount` | integer (int32) | — Deprecated (`deprecated: true` in the Discovery document; see Notes). |

### `StreamingScalingReportResponse` fields

| Field | Type | Description |
|---|---|---|
| `maximumThreadCount` | integer (int32) | Maximum thread count limit; |

### `StreamingSetupTask` fields

| Field | Type | Description |
|---|---|---|
| `drain` | boolean | The user has requested drain. |
| `receiveWorkPort` | integer (int32) | The TCP port on which the worker should listen for messages from other streaming computation workers. |
| `snapshotConfig` | StreamingApplianceSnapshotConfig | Configures streaming appliance snapshot. |
| `streamingComputationTopology` | TopologyConfig | The global topology of the streaming Dataflow job. |
| `workerHarnessPort` | integer (int32) | The TCP port used by the worker to communicate with the Dataflow worker harness. |

### `StreamingSideInputLocation` fields

| Field | Type | Description |
|---|---|---|
| `stateFamily` | string | Identifies the state family where this side input is stored. |
| `tag` | string | Identifies the particular side input within the streaming Dataflow job. |

### `StreamingStageLocation` fields

| Field | Type | Description |
|---|---|---|
| `streamId` | string | Identifies the particular stream within the streaming Dataflow job. |

### `StreamingStragglerInfo` fields

| Field | Type | Description |
|---|---|---|
| `dataWatermarkLag` | string (google-duration) | The event-time watermark lag at the time of the straggler detection. |
| `endTime` | string (google-datetime) | End time of this straggler. |
| `startTime` | string (google-datetime) | Start time of this straggler. |
| `systemWatermarkLag` | string (google-duration) | The system watermark lag at the time of the straggler detection. |
| `workerName` | string | Name of the worker where the straggler was detected. |

### `StringList` fields

| Field | Type | Description |
|---|---|---|
| `elements` | `array<string>` | Elements of the list. |

### `StructuredMessage` fields

| Field | Type | Description |
|---|---|---|
| `messageKey` | string | Identifier for this message type. Used by external systems to internationalize or personalize message. |
| `messageText` | string | Human-readable version of message. |
| `parameters` | `array<Parameter>` | The structured data associated with this message. |

### `TaskRunnerSettings` fields

| Field | Type | Description |
|---|---|---|
| `alsologtostderr` | boolean | Whether to also send taskrunner log info to stderr. |
| `baseTaskDir` | string | The location on the worker for task-specific subdirectories. |
| `baseUrl` | string | The base URL for the taskrunner to use when accessing Google Cloud APIs. When workers access Google Cloud APIs, they logically do so via relative URLs. If this field is specified, it supplies the base URL to use for resolving these relative URLs. The normative algorithm used is defined by RFC 1808, "Relative Uniform Resource Locators". If not specified, the default value is "http://www.googleapis.com/" |
| `commandlinesFileName` | string | The file to store preprocessing commands in. |
| `continueOnException` | boolean | Whether to continue taskrunner if an exception is hit. |
| `dataflowApiVersion` | string | The API version of endpoint, e.g. "v1b3" |
| `harnessCommand` | string | The command to launch the worker harness. |
| `languageHint` | string | The suggested backend language. |
| `logDir` | string | The directory on the VM to store logs. |
| `logToSerialconsole` | boolean | Whether to send taskrunner log info to Google Compute Engine VM serial console. |
| `logUploadLocation` | string | Indicates where to put logs. If this is not specified, the logs will not be uploaded. The supported resource type is: Google Cloud Storage: storage.googleapis.com/{bucket}/{object} bucket.storage.googleapis.com/{object} |
| `oauthScopes` | `array<string>` | The OAuth2 scopes to be requested by the taskrunner in order to access the Cloud Dataflow API. |
| `parallelWorkerSettings` | WorkerSettings | The settings to pass to the parallel worker harness. |
| `streamingWorkerMainClass` | string | The streaming worker main class name. |
| `taskGroup` | string | The UNIX group ID on the worker VM to use for tasks launched by taskrunner; e.g. "wheel". |
| `taskUser` | string | The UNIX user ID on the worker VM to use for tasks launched by taskrunner; e.g. "root". |
| `tempStoragePrefix` | string | The prefix of the resources the taskrunner should use for temporary storage. The supported resource type is: Google Cloud Storage: storage.googleapis.com/{bucket}/{object} bucket.storage.googleapis.com/{object} |
| `vmId` | string | The ID string of the VM. |
| `workflowFileName` | string | The file to store the workflow in. |

### `TemplateMetadata` fields

| Field | Type | Description |
|---|---|---|
| `defaultStreamingMode` | string | Optional. Indicates the default streaming mode for a streaming template. Only valid if both supports_at_least_once and supports_exactly_once are true. Possible values: UNSPECIFIED, EXACTLY_ONCE and AT_LEAST_ONCE |
| `description` | string | Optional. A description of the template. |
| `name` | string | Required. The name of the template. |
| `parameters` | `array<ParameterMetadata>` | The parameters for the template. |
| `streaming` | boolean | Optional. Indicates if the template is streaming or not. |
| `supportsAtLeastOnce` | boolean | Optional. Indicates if the streaming template supports at least once mode. |
| `supportsExactlyOnce` | boolean | Optional. Indicates if the streaming template supports exactly once mode. |
| `yamlDefinition` | string | Optional. For future use. |

### `TopologyConfig` fields

| Field | Type | Description |
|---|---|---|
| `computations` | `array<ComputationTopology>` | The computations associated with a streaming Dataflow job. |
| `dataDiskAssignments` | `array<DataDiskAssignment>` | The disks assigned to a streaming Dataflow job. |
| `forwardingKeyBits` | integer (int32) | The size (in bits) of keys that will be assigned to source messages. |
| `persistentStateVersion` | integer (int32) | Version number for persistent state. |
| `userStageToComputationNameMap` | `map<string, string>` | Maps user stage names to stable computation names. |

### `TransformSummary` fields

| Field | Type | Description |
|---|---|---|
| `displayData` | `array<DisplayData>` | Transform-specific display data. |
| `id` | string | SDK generated id of this transform instance. |
| `inputCollectionName` | `array<string>` | User names for all collection inputs to this transform. |
| `kind` | string enum | Type of transform. Values: `UNKNOWN_KIND`, `PAR_DO_KIND`, `GROUP_BY_KEY_KIND`, `FLATTEN_KIND`, `READ_KIND`, `WRITE_KIND`, `CONSTANT_KIND`, `SINGLETON_KIND`, `SHUFFLE_KIND`. |
| `name` | string | User provided name for this transform instance. |
| `outputCollectionName` | `array<string>` | User names for all collection outputs to this transform. |

### `WorkItem` fields

| Field | Type | Description |
|---|---|---|
| `configuration` | string | Work item-specific configuration as an opaque blob. |
| `id` | string (int64) | Identifies this WorkItem. |
| `initialReportIndex` | string (int64) | The initial index to use when reporting the status of the WorkItem. |
| `jobId` | string | Identifies the workflow job this WorkItem belongs to. |
| `leaseExpireTime` | string (google-datetime) | Time when the lease on this Work will expire. |
| `mapTask` | MapTask | Additional information for MapTask WorkItems. |
| `packages` | `array<Package>` | Any required packages that need to be fetched in order to execute this WorkItem. |
| `projectId` | string | Identifies the cloud project this WorkItem belongs to. |
| `reportStatusInterval` | string (google-duration) | Recommended reporting interval. |
| `seqMapTask` | SeqMapTask | Additional information for SeqMapTask WorkItems. |
| `shellTask` | ShellTask | Additional information for ShellTask WorkItems. |
| `sourceOperationTask` | SourceOperationRequest | Additional information for source operation WorkItems. |
| `streamingComputationTask` | StreamingComputationTask | Additional information for StreamingComputationTask WorkItems. |
| `streamingConfigTask` | StreamingConfigTask | Additional information for StreamingConfigTask WorkItems. |
| `streamingSetupTask` | StreamingSetupTask | Additional information for StreamingSetupTask WorkItems. |

### `WorkItemDetails` fields

| Field | Type | Description |
|---|---|---|
| `attemptId` | string | Attempt ID of this work item |
| `endTime` | string (google-datetime) | End time of this work item attempt. If the work item is completed, this is the actual end time of the work item. Otherwise, it is the predicted end time. |
| `metrics` | `array<MetricUpdate>` | Metrics for this work item. |
| `progress` | ProgressTimeseries | Progress of this work item. |
| `startTime` | string (google-datetime) | Start time of this work item attempt. |
| `state` | string enum | State of this work item. Values: `EXECUTION_STATE_UNKNOWN`, `EXECUTION_STATE_NOT_STARTED`, `EXECUTION_STATE_RUNNING`, `EXECUTION_STATE_SUCCEEDED`, `EXECUTION_STATE_FAILED`, `EXECUTION_STATE_CANCELLED`. |
| `stragglerInfo` | StragglerInfo | Information about straggler detections for this work item. |
| `taskId` | string | Name of this work item. |

### `WorkItemServiceState` fields

| Field | Type | Description |
|---|---|---|
| `completeWorkStatus` | Status | If set, a request to complete the work item with the given status. This will not be set to OK, unless supported by the specific kind of WorkItem. It can be used for the backend to indicate a WorkItem must terminate, e.g., for aborting work. |
| `harnessData` | `map<string, any>` | Other data returned by the service, specific to the particular worker harness. |
| `hotKeyDetection` | HotKeyDetection | A hot key is a symptom of poor data distribution in which there are enough elements mapped to a single key to impact pipeline performance. When present, this field includes metadata associated with any hot key. |
| `leaseExpireTime` | string (google-datetime) | Time at which the current lease will expire. |
| `metricShortId` | `array<MetricShortId>` | The short ids that workers should use in subsequent metric updates. Workers should strive to use short ids whenever possible, but it is ok to request the short_id again if a worker lost track of it (e.g. if the worker is recovering from a crash). NOTE: it is possible that the response may have short ids for a subset of the metrics. |
| `nextReportIndex` | string (int64) | The index value to use for the next report sent by the worker. Note: If the report call fails for whatever reason, the worker should reuse this index for subsequent report attempts. |
| `reportStatusInterval` | string (google-duration) | New recommended reporting interval. |
| `splitRequest` | ApproximateSplitRequest | The progress point in the WorkItem where the Dataflow service suggests that the worker truncate the task. |
| `suggestedStopPoint` | ApproximateProgress | DEPRECATED in favor of split_request. REST JSON field name of the replacement (a separate field with its own type; see its row): `splitRequest` (`split_request` in the description). |
| `suggestedStopPosition` | Position | Obsolete, always empty. Deprecated (`deprecated: true` in the Discovery document; see Notes). |

### `WorkItemStatus` fields

| Field | Type | Description |
|---|---|---|
| `completed` | boolean | True if the WorkItem was completed (successfully or unsuccessfully). |
| `counterUpdates` | `array<CounterUpdate>` | Worker output counters for this WorkItem. |
| `dynamicSourceSplit` | DynamicSourceSplit | See documentation of stop_position. |
| `errors` | `array<Status>` | Specifies errors which occurred during processing. If errors are provided, and completed = true, then the WorkItem is considered to have failed. |
| `metricUpdates` | `array<MetricUpdate>` | DEPRECATED in favor of counter_updates. REST JSON field name of the replacement (a separate field with its own type; see its row): `counterUpdates` (`counter_updates` in the description). |
| `progress` | ApproximateProgress | DEPRECATED in favor of reported_progress. REST JSON field name of the replacement (a separate field with its own type; see its row): `reportedProgress` (`reported_progress` in the description). |
| `reportIndex` | string (int64) | The report index. When a WorkItem is leased, the lease will contain an initial report index. When a WorkItem's status is reported to the system, the report should be sent with that report index, and the response will contain the index the worker should use for the next report. Reports received with unexpected index values will be rejected by the service. In order to preserve idempotency, the worker should not alter the contents of a report, even if the worker must submit the same report multiple times before getting back a response. The worker should not submit a subsequent report until the response for the previous report had been received from the service. |
| `reportedProgress` | ApproximateReportedProgress | The worker's progress through this WorkItem. |
| `requestedLeaseDuration` | string (google-duration) | Amount of time the worker requests for its lease. |
| `sourceFork` | SourceFork | DEPRECATED in favor of dynamic_source_split. REST JSON field name of the replacement (a separate field with its own type; see its row): `dynamicSourceSplit` (`dynamic_source_split` in the description). |
| `sourceOperationResponse` | SourceOperationResponse | If the work item represented a SourceOperationRequest, and the work is completed, contains the result of the operation. |
| `stopPosition` | Position | A worker may split an active map task in two parts, "primary" and "residual", continuing to process the primary part and returning the residual part into the pool of available work. This event is called a "dynamic split" and is critical to the dynamic work rebalancing feature. The two obtained sub-tasks are called "parts" of the split. The parts, if concatenated, must represent the same input as would be read by the current task if the split did not happen. The exact way in which the original task is decomposed into the two parts is specified either as a position demarcating them (stop_position), or explicitly as two DerivedSources, if this task consumes a user-defined source type (dynamic_source_split). The "current" task is adjusted as a result of the split: after a task with range \[A, B) sends a stop_position update at C, its range is considered to be \[A, C), e.g.: \* Progress should be interpreted relative to the new range, e.g. "75% completed" means "75% of \[A, C) completed" \* The worker should interpret proposed_stop_position relative to the new range, e.g. "split at 68%" should be interpreted as "split at 68% of \[A, C)". \* If the worker chooses to split again using stop_position, only stop_positions in \[A, C) will be accepted. \* Etc. dynamic_source_split has similar semantics: e.g., if a task with source S splits using dynamic_source_split into {P, R} (where P and R must be together equivalent to S), then subsequent progress and proposed_stop_position should be interpreted relative to P, and in a potential subsequent dynamic_source_split into {P', R'}, P' and R' must be together equivalent to P, etc. |
| `totalThrottlerWaitTimeSeconds` | number (double) | Total time the worker spent being throttled by external systems. |
| `workItemId` | string | Identifies the WorkItem. |

### `WorkerDetails` fields

| Field | Type | Description |
|---|---|---|
| `workItems` | `array<WorkItemDetails>` | Work items processed by this worker, sorted by time. |
| `workerName` | string | Name of this worker |

### `WorkerHealthReport` fields

| Field | Type | Description |
|---|---|---|
| `msg` | string | Message describing any unusual health reports. |
| `pods` | `array<map<string, any>>` | The pods running on the worker. See: http://kubernetes.io/v1.1/docs/api-reference/v1/definitions.html#\_v1_pod This field is used by the worker to send the status of the indvidual containers running on each worker. |
| `reportInterval` | string (google-duration) | The interval at which the worker is sending health reports. The default value of 0 should be interpreted as the field is not being explicitly set by the worker. |
| `vmBrokenCode` | string | Code to describe a specific reason, if known, that a VM has reported broken state. |
| `vmIsBroken` | boolean | Whether the VM is in a permanently broken state. Broken VMs should be abandoned or deleted ASAP to avoid assigning or completing any work. |
| `vmIsHealthy` | boolean | Whether the VM is currently healthy. |
| `vmStartupTime` | string (google-datetime) | The time the VM was booted. |

### `WorkerHealthReportResponse` fields

| Field | Type | Description |
|---|---|---|
| `reportInterval` | string (google-duration) | A positive value indicates the worker should change its reporting interval to the specified value. The default value of zero means no change in report rate is requested by the server. |

### `WorkerLifecycleEvent` fields

| Field | Type | Description |
|---|---|---|
| `containerStartTime` | string (google-datetime) | The start time of this container. All events will report this so that events can be grouped together across container/VM restarts. |
| `event` | string enum | The event being reported. Values: `UNKNOWN_EVENT`, `OS_START`, `CONTAINER_START`, `NETWORK_UP`, `STAGING_FILES_DOWNLOAD_START`, `STAGING_FILES_DOWNLOAD_FINISH`, `SDK_INSTALL_START`, `SDK_INSTALL_FINISH`. |
| `metadata` | `map<string, string>` | Other stats that can accompany an event. E.g. { "downloaded_bytes" : "123456" } |

### `WorkerMessage` fields

| Field | Type | Description |
|---|---|---|
| `dataSamplingReport` | DataSamplingReport | Optional. Contains metrics related to (internal link). |
| `labels` | `map<string, string>` | Labels are used to group WorkerMessages. For example, a worker_message about a particular container might have the labels: { "JOB_ID": "2015-04-22", "WORKER_ID": "wordcount-vm-2015…" "CONTAINER_TYPE": "worker", "CONTAINER_ID": "ac1234def"} Label tags typically correspond to Label enum values. However, for ease of development other strings can be used as tags. LABEL_UNSPECIFIED should not be used here. |
| `perWorkerMetrics` | PerWorkerMetrics | System defined metrics for this worker. |
| `streamingScalingReport` | StreamingScalingReport | Contains per-user worker telemetry used in streaming autoscaling. |
| `time` | string (google-datetime) | The timestamp of the worker_message. |
| `workerHealthReport` | WorkerHealthReport | The health of a worker. |
| `workerLifecycleEvent` | WorkerLifecycleEvent | Record of worker lifecycle events. |
| `workerMessageCode` | WorkerMessageCode | A worker message code. |
| `workerMetrics` | ResourceUtilizationReport | Resource metrics reported by workers. |
| `workerShutdownNotice` | WorkerShutdownNotice | Shutdown notice by workers. |
| `workerThreadScalingReport` | WorkerThreadScalingReport | Thread scaling information reported by workers. |

### `WorkerMessageCode` fields

| Field | Type | Description |
|---|---|---|
| `code` | string | The code is a string intended for consumption by a machine that identifies the type of message being sent. Examples: 1. "HARNESS_STARTED" might be used to indicate the worker harness has started. 2. "GCS_DOWNLOAD_ERROR" might be used to indicate an error downloading a Cloud Storage file as part of the boot process of one of the worker containers. This is a string and not an enum to make it easy to add new codes without waiting for an API change. |
| `parameters` | `map<string, any>` | Parameters contains specific information about the code. This is a struct to allow parameters of different types. Examples: 1. For a "HARNESS_STARTED" message parameters might provide the name of the worker and additional data like timing information. 2. For a "GCS_DOWNLOAD_ERROR" parameters might contain fields listing the Cloud Storage objects being downloaded and fields containing errors. In general complex data structures should be avoided. If a worker needs to send a specific and complicated data structure then please consider defining a new proto and adding it to the data oneof in WorkerMessageResponse. Conventions: Parameters should only be used for information that isn't typically passed as a label. hostname and other worker identifiers should almost always be passed as labels since they will be included on most messages. |

### `WorkerMessageResponse` fields

| Field | Type | Description |
|---|---|---|
| `streamingScalingReportResponse` | StreamingScalingReportResponse | Service's streaming scaling response for workers. |
| `workerHealthReportResponse` | WorkerHealthReportResponse | The service's response to a worker's health report. |
| `workerMetricsResponse` | ResourceUtilizationReportResponse | Service's response to reporting worker metrics (currently empty). |
| `workerShutdownNoticeResponse` | WorkerShutdownNoticeResponse | Service's response to shutdown notice (currently empty). |
| `workerThreadScalingReportResponse` | WorkerThreadScalingReportResponse | Service's thread scaling recommendation for workers. |

### `WorkerPool` fields

| Field | Type | Description |
|---|---|---|
| `autoscalingSettings` | AutoscalingSettings | Settings for autoscaling of this WorkerPool. |
| `dataDisks` | `array<Disk>` | Data disks that are used by a VM in this workflow. |
| `defaultPackageSet` | string enum | The default package set to install. This allows the service to select a default set of packages which are useful to worker harnesses written in a particular language. Values: `DEFAULT_PACKAGE_SET_UNKNOWN`, `DEFAULT_PACKAGE_SET_NONE`, `DEFAULT_PACKAGE_SET_JAVA`, `DEFAULT_PACKAGE_SET_PYTHON`. |
| `diskProvisionedIops` | string (int64) | Optional. IOPS provisioned for the root disk for VMs. |
| `diskProvisionedThroughputMibps` | string (int64) | Optional. Throughput provisioned for the root disk for VMs. |
| `diskSizeGb` | integer (int32) | Size of root disk for VMs, in GB. If zero or unspecified, the service will attempt to choose a reasonable default. |
| `diskSourceImage` | string | Fully qualified source image for disks. |
| `diskType` | string | Type of root disk for VMs. If empty or unspecified, the service will attempt to choose a reasonable default. |
| `ipConfiguration` | string enum | Configuration for VM IPs. Values: `WORKER_IP_UNSPECIFIED`, `WORKER_IP_PUBLIC`, `WORKER_IP_PRIVATE`. |
| `kind` | string | The kind of the worker pool; currently only `harness` and `shuffle` are supported. |
| `machineType` | string | Machine type (e.g. "n1-standard-1"). If empty or unspecified, the service will attempt to choose a reasonable default. |
| `metadata` | `map<string, string>` | Metadata to set on the Google Compute Engine VMs. |
| `network` | string | Network to which VMs will be assigned. If empty or unspecified, the service will use the network "default". |
| `numThreadsPerWorker` | integer (int32) | The number of threads per worker harness. If empty or unspecified, the service will choose a number of threads (according to the number of cores on the selected machine type for batch, or 1 by convention for streaming). |
| `numWorkers` | integer (int32) | Number of Google Compute Engine workers in this pool needed to execute the job. If zero or unspecified, the service will attempt to choose a reasonable default. |
| `onHostMaintenance` | string | The action to take on host maintenance, as defined by the Google Compute Engine API. |
| `packages` | `array<Package>` | Packages to be installed on workers. |
| `poolArgs` | `map<string, any>` | Extra arguments for this worker pool. `google.protobuf.Any` in REST JSON: an object with `@type` (the type URL) and the fields of that message; see Notes. |
| `sdkHarnessContainerImages` | `array<SdkHarnessContainerImage>` | Set of SDK harness containers needed to execute this pipeline. This will only be set in the Fn API path. For non-cross-language pipelines this should have only one entry. Cross-language pipelines will have two or more entries. |
| `subnetwork` | string | Subnetwork to which VMs will be assigned, if desired. Expected to be of the form "regions/REGION/subnetworks/SUBNETWORK". |
| `taskrunnerSettings` | TaskRunnerSettings | Settings passed through to Google Compute Engine workers when using the standard Dataflow task runner. Users should ignore this field. |
| `teardownPolicy` | string enum | Sets the policy for determining when to turndown worker pool. Allowed values are: `TEARDOWN_ALWAYS`, `TEARDOWN_ON_SUCCESS`, and `TEARDOWN_NEVER`. `TEARDOWN_ALWAYS` means workers are always torn down regardless of whether the job succeeds. `TEARDOWN_ON_SUCCESS` means workers are torn down if the job succeeds. `TEARDOWN_NEVER` means the workers are never torn down. If the workers are not torn down by the service, they will continue to run and use Google Compute Engine VM resources in the user's project until they are explicitly terminated by the user. Because of this, Google recommends using the `TEARDOWN_ALWAYS` policy except for small, manually supervised test jobs. If unknown or unspecified, the service will attempt to choose a reasonable default. Values: `TEARDOWN_POLICY_UNKNOWN`, `TEARDOWN_ALWAYS`, `TEARDOWN_ON_SUCCESS`, `TEARDOWN_NEVER`. |
| `workerHarnessContainerImage` | string | Required. Docker container image that executes the Cloud Dataflow worker harness, residing in Google Container Registry. Deprecated for the Fn API path. Use sdk_harness_container_images instead. |
| `zone` | string | Zone to run the worker pools in. If empty or unspecified, the service will attempt to choose a reasonable default. |

### `WorkerSettings` fields

| Field | Type | Description |
|---|---|---|
| `baseUrl` | string | The base URL for accessing Google Cloud APIs. When workers access Google Cloud APIs, they logically do so via relative URLs. If this field is specified, it supplies the base URL to use for resolving these relative URLs. The normative algorithm used is defined by RFC 1808, "Relative Uniform Resource Locators". If not specified, the default value is "http://www.googleapis.com/" |
| `reportingEnabled` | boolean | Whether to send work progress updates to the service. |
| `servicePath` | string | The Cloud Dataflow service path relative to the root URL, for example, "dataflow/v1b3/projects". |
| `shuffleServicePath` | string | The Shuffle service path relative to the root URL, for example, "shuffle/v1beta1". |
| `tempStoragePrefix` | string | The prefix of the resources the system should use for temporary storage. The supported resource type is: Google Cloud Storage: storage.googleapis.com/{bucket}/{object} bucket.storage.googleapis.com/{object} |
| `workerId` | string | The ID of the worker running this pipeline. |

### `WorkerShutdownNotice` fields

| Field | Type | Description |
|---|---|---|
| `reason` | string | The reason for the worker shutdown. Current possible values are: "UNKNOWN": shutdown reason is unknown. "PREEMPTION": shutdown reason is preemption. Other possible reasons may be added in the future. |

### `WorkerThreadScalingReport` fields

| Field | Type | Description |
|---|---|---|
| `currentThreadCount` | integer (int32) | Current number of active threads in a worker. |

### `WorkerThreadScalingReportResponse` fields

| Field | Type | Description |
|---|---|---|
| `recommendedThreadCount` | integer (int32) | Recommended number of threads for a worker. |

### `WriteInstruction` fields

| Field | Type | Description |
|---|---|---|
| `input` | InstructionInput | The input. |
| `sink` | Sink | The sink to write to. |

## Notes

- Generated from the Discovery document(s) v1b3 of `dataflow` (retrieved 2026-12-23; byte-identical to `googleapiclient/discovery_cache/documents/dataflow.<version>.json` in google-api-python-client v2.204.1, commit `e891d4c`, use these pinned files for type lookups: v1b3 (revision 20261116) https://github.com/googleapis/google-api-python-client/blob/e891d4cc165f399f9f2619e4ad62095154e634a7/googleapiclient/discovery_cache/documents/dataflow.v1b3.json); a type with the same fields in several versions shows the preferred version; a type whose fields differ between versions is listed once per version (the preferred version's heading has no suffix, the other versions' headings have the suffix `(version)`), and each type's `Version` line names the document it was taken from. A `$ref` resolves to the definition of the same version.
- A field marked `google.protobuf.Any` is `map<string, any>` in the Discovery document, whose definition says "Contains field @type with type URL". The protobuf JSON mapping (https://protobuf.dev/programming-guides/json/) writes it as an object with `@type` and the fields of the embedded message; a message with a special JSON form (such as `Duration`) goes in a `value` field next to `@type`.
- Google-internal links in the Discovery descriptions (short links `go/`, `b/`, `cs/`, `google3/` and `yaqs/`, their `http://` forms such as `http://go/...`, and links to Google-internal hosts such as `*.corp.google.com` and `*.googleplex.com`, with or without a scheme) are replaced with `(internal link)`; they are not reachable outside Google.
- A field typed `string (byte)` holds binary data as a base64-encoded string in REST JSON: encode the bytes before sending them, and decode a returned value. Source inconsistency on the alphabet: the Discovery format reference (https://developers.google.com/discovery/v1/type-format, retrieved 2026-11-24) says "A padded, base64-encoded string of bytes, encoded with a URL and filename safe alphabet", while the ProtoJSON format (https://protobuf.dev/programming-guides/json/, retrieved 2026-11-24) says "standard base64 encoding with paddings" and "Either standard or URL-safe base64 encoding with/without paddings are accepted". Neither page is specific to this API, so which alphabet it returns is not confirmed; a decoder should accept both.
- Deprecated: `SourceFork` (the schema; its Discovery description). Replacement or status stated in the description: "DEPRECATED in favor of DynamicSourceSplit."
- Deprecated: `SourceFork.primary` (its Discovery description). The Discovery document states no replacement.
- Deprecated: `SourceFork.primarySource` (its Discovery description). The Discovery document states no replacement.
- Deprecated: `SourceFork.residual` (its Discovery description). The Discovery document states no replacement.
- Deprecated: `SourceFork.residualSource` (its Discovery description). The Discovery document states no replacement.
- Deprecated: `SourceSplitOptions.desiredShardSizeBytes` (`deprecated: true` in the Discovery document and its description). Replacement or status stated in the description: "DEPRECATED in favor of desired_bundle_size_bytes." REST JSON field name of the replacement (a separate field with its own type; see its row): `desiredBundleSizeBytes` (`desired_bundle_size_bytes` in the description).
- Deprecated: `SourceSplitResponse.shards` (`deprecated: true` in the Discovery document and its description). Replacement or status stated in the description: "DEPRECATED in favor of bundles."
- Deprecated: `SourceSplitShard` (the schema; its Discovery description). Replacement or status stated in the description: "DEPRECATED in favor of DerivedSource."
- Deprecated: `SourceSplitShard.derivationMode` (its Discovery description). The Discovery document states no replacement.
- Deprecated: `SourceSplitShard.source` (its Discovery description). The Discovery document states no replacement.
- Deprecated: `StreamingScalingReport.activeBundleCount` (`deprecated: true` in the Discovery document). The Discovery document states no replacement.
- Deprecated: `StreamingScalingReport.maximumBytesCount` (`deprecated: true` in the Discovery document). The Discovery document states no replacement.
- Deprecated: `StreamingScalingReport.outstandingBytesCount` (`deprecated: true` in the Discovery document). The Discovery document states no replacement.
- Deprecated: `WorkItemServiceState.suggestedStopPoint` (`deprecated: true` in the Discovery document and its description). Replacement or status stated in the description: "DEPRECATED in favor of split_request." REST JSON field name of the replacement (a separate field with its own type; see its row): `splitRequest` (`split_request` in the description).
- Deprecated: `WorkItemServiceState.suggestedStopPosition` (`deprecated: true` in the Discovery document). The Discovery document states no replacement.
- Deprecated: `WorkItemStatus.metricUpdates` (`deprecated: true` in the Discovery document and its description). Replacement or status stated in the description: "DEPRECATED in favor of counter_updates." REST JSON field name of the replacement (a separate field with its own type; see its row): `counterUpdates` (`counter_updates` in the description).
- Deprecated: `WorkItemStatus.progress` (`deprecated: true` in the Discovery document and its description). Replacement or status stated in the description: "DEPRECATED in favor of reported_progress." REST JSON field name of the replacement (a separate field with its own type; see its row): `reportedProgress` (`reported_progress` in the description).
- Deprecated: `WorkItemStatus.sourceFork` (`deprecated: true` in the Discovery document and its description). Replacement or status stated in the description: "DEPRECATED in favor of dynamic_source_split." REST JSON field name of the replacement (a separate field with its own type; see its row): `dynamicSourceSplit` (`dynamic_source_split` in the description).
- Source: https://dataflow.googleapis.com/$discovery/rest?version=v1b3 (https://developers.google.com/discovery)

## Related

- [README.md](./README.md)
