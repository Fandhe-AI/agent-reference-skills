---
source: https://datapipelines.googleapis.com/$discovery/rest?version=v1
---

# Data pipelines API message schemas (datapipelines)

## Signature / Usage

Message types referenced by the methods listed under `references/rest/datapipelines/`.

### `GoogleCloudDatapipelinesV1DataflowJobDetails`

- Pipeline job details specific to the Dataflow API. This is encapsulated here to allow for more executors to store their specific details separately.
- Version: v1

### `GoogleCloudDatapipelinesV1FlexTemplateRuntimeEnvironment`

- The environment values to be set at runtime for a Flex Template.
- Version: v1

### `GoogleCloudDatapipelinesV1Job`

- Definition of the job information maintained by the pipeline. Fields in this entity are retrieved from the executor API (e.g. Dataflow API).
- Version: v1

### `GoogleCloudDatapipelinesV1LaunchFlexTemplateParameter`

- Launch Flex Template parameter.
- Version: v1

### `GoogleCloudDatapipelinesV1LaunchFlexTemplateRequest`

- A request to launch a Dataflow job from a Flex Template.
- Version: v1

### `GoogleCloudDatapipelinesV1LaunchTemplateParameters`

- Parameters to provide to the template being launched.
- Version: v1

### `GoogleCloudDatapipelinesV1LaunchTemplateRequest`

- A request to launch a template.
- Version: v1

### `GoogleCloudDatapipelinesV1ListJobsResponse`

- Response message for ListJobs
- Version: v1

### `GoogleCloudDatapipelinesV1ListPipelinesResponse`

- Response message for ListPipelines.
- Version: v1

### `GoogleCloudDatapipelinesV1Pipeline`

- The main pipeline entity and all the necessary metadata for launching and managing linked jobs.
- Version: v1

### `GoogleCloudDatapipelinesV1RunPipelineRequest`

- Request message for RunPipeline
- Version: v1
- Fields: none in the Discovery document (REST JSON form: `{}`)

### `GoogleCloudDatapipelinesV1RunPipelineResponse`

- Response message for RunPipeline
- Version: v1

### `GoogleCloudDatapipelinesV1RuntimeEnvironment`

- The environment values to set at runtime.
- Version: v1

### `GoogleCloudDatapipelinesV1ScheduleSpec`

- Details of the schedule the pipeline runs on.
- Version: v1

### `GoogleCloudDatapipelinesV1SdkVersion`

- The version of the SDK used to run the job.
- Version: v1

### `GoogleCloudDatapipelinesV1StopPipelineRequest`

- Request message for StopPipeline.
- Version: v1
- Fields: none in the Discovery document (REST JSON form: `{}`)

### `GoogleCloudDatapipelinesV1Workload`

- Workload details for creating the pipeline jobs.
- Version: v1

### `GoogleProtobufEmpty`

- A generic empty message that you can re-use to avoid defining duplicated empty messages in your APIs. A typical example is to use it as the request or the response type of an API method. For instance: service Foo { rpc Bar(google.protobuf.Empty) returns (google.protobuf.Empty); }
- Version: v1
- Fields: none in the Discovery document (REST JSON form: `{}`)

### `GoogleRpcStatus`

- The `Status` type defines a logical error model that is suitable for different programming environments, including REST APIs and RPC APIs. It is used by gRPC (https://github.com/grpc). Each `Status` message contains three pieces of data: error code, error message, and error details. You can find out more about this error model and how to work with it in the API Design Guide (https://cloud.google.com/apis/design/errors).
- Version: v1

### Shape of `GoogleCloudDatapipelinesV1DataflowJobDetails`

Generated from the Discovery schema (not in the official docs); values show each field type:

```json
{
  "currentWorkers": "integer (int32)",
  "resourceInfo": "map<string, number (double)>",
  "sdkVersion": "GoogleCloudDatapipelinesV1SdkVersion"
}
```

### Example `GoogleCloudDatapipelinesV1DataflowJobDetails` value

Generated from the field types (not in the official docs): a JSON value that matches the table, with empty strings, `0` (`1` where the description allows only positive values), `false`, empty arrays and objects (a nested object is left empty, so its required fields are not shown), and for an enum its first value other than `*_UNSPECIFIED` and deprecated values. int64 values are JSON strings, as in the Discovery `format`. It shows the JSON shape only; it is not a request to send as is (fill in the values the method needs, and omit output-only fields in requests).

```json
{
  "currentWorkers": 0,
  "resourceInfo": {},
  "sdkVersion": {}
}
```

## Options / Props

### `GoogleCloudDatapipelinesV1DataflowJobDetails` fields

| Field | Type | Description |
|---|---|---|
| `currentWorkers` | integer (int32) | Output only. The current number of workers used to run the jobs. Only set to a value if the job is still running. |
| `resourceInfo` | `map<string, number (double)>` | Cached version of all the metrics of interest for the job. This value gets stored here when the job is terminated. As long as the job is running, this field is populated from the Dataflow API. |
| `sdkVersion` | GoogleCloudDatapipelinesV1SdkVersion | Output only. The SDK version used to run the job. |

### `GoogleCloudDatapipelinesV1FlexTemplateRuntimeEnvironment` fields

| Field | Type | Description |
|---|---|---|
| `additionalExperiments` | `array<string>` | Additional experiment flags for the job. |
| `additionalUserLabels` | `map<string, string>` | Additional user labels to be specified for the job. Keys and values must follow the restrictions specified in the labeling restrictions (https://cloud.google.com/compute/docs/labeling-resources#restrictions). An object containing a list of key/value pairs. Example: `{ "name": "wrench", "mass": "1kg", "count": "3" }`. |
| `enableStreamingEngine` | boolean | Whether to enable Streaming Engine for the job. |
| `flexrsGoal` | string enum | Set FlexRS goal for the job. https://cloud.google.com/dataflow/docs/guides/flexrs Values: `FLEXRS_UNSPECIFIED`, `FLEXRS_SPEED_OPTIMIZED`, `FLEXRS_COST_OPTIMIZED`. |
| `ipConfiguration` | string enum | Configuration for VM IPs. Values: `WORKER_IP_UNSPECIFIED`, `WORKER_IP_PUBLIC`, `WORKER_IP_PRIVATE`. |
| `kmsKeyName` | string | Name for the Cloud KMS key for the job. Key format is: projects//locations//keyRings//cryptoKeys/ |
| `machineType` | string | The machine type to use for the job. Defaults to the value from the template if not specified. |
| `maxWorkers` | integer (int32) | The maximum number of Compute Engine instances to be made available to your pipeline during execution, from 1 to 1000. |
| `network` | string | Network to which VMs will be assigned. If empty or unspecified, the service will use the network "default". |
| `numWorkers` | integer (int32) | The initial number of Compute Engine instances for the job. |
| `serviceAccountEmail` | string | The email address of the service account to run the job as. |
| `subnetwork` | string | Subnetwork to which VMs will be assigned, if desired. You can specify a subnetwork using either a complete URL or an abbreviated path. Expected to be of the form "https://www.googleapis.com/compute/v1/projects/HOST_PROJECT_ID/regions/REGION/subnetworks/SUBNETWORK" or "regions/REGION/subnetworks/SUBNETWORK". If the subnetwork is located in a Shared VPC network, you must use the complete URL. |
| `tempLocation` | string | The Cloud Storage path to use for temporary files. Must be a valid Cloud Storage URL, beginning with `gs://`. |
| `workerRegion` | string | The Compute Engine region (https://cloud.google.com/compute/docs/regions-zones/regions-zones) in which worker processing should occur, e.g. "us-west1". Mutually exclusive with worker_zone. If neither worker_region nor worker_zone is specified, defaults to the control plane region. |
| `workerZone` | string | The Compute Engine zone (https://cloud.google.com/compute/docs/regions-zones/regions-zones) in which worker processing should occur, e.g. "us-west1-a". Mutually exclusive with worker_region. If neither worker_region nor worker_zone is specified, a zone in the control plane region is chosen based on available capacity. If both `worker_zone` and `zone` are set, `worker_zone` takes precedence. |
| `zone` | string | The Compute Engine availability zone (https://cloud.google.com/compute/docs/regions-zones/regions-zones) for launching worker instances to run your pipeline. In the future, worker_zone will take precedence. |

### `GoogleCloudDatapipelinesV1Job` fields

| Field | Type | Description |
|---|---|---|
| `createTime` | string (google-datetime) | Output only. The time of job creation. |
| `dataflowJobDetails` | GoogleCloudDatapipelinesV1DataflowJobDetails | All the details that are specific to a Dataflow job. |
| `endTime` | string (google-datetime) | Output only. The time of job termination. This is absent if the job is still running. |
| `id` | string | Output only. The internal ID for the job. |
| `name` | string | Required. The fully qualified resource name for the job. |
| `state` | string enum | The current state of the job. Values: `STATE_UNSPECIFIED`, `STATE_PENDING`, `STATE_RUNNING`, `STATE_DONE`, `STATE_FAILED`, `STATE_CANCELLED`. |
| `status` | GoogleRpcStatus | Status capturing any error code or message related to job creation or execution. |

### `GoogleCloudDatapipelinesV1LaunchFlexTemplateParameter` fields

| Field | Type | Description |
|---|---|---|
| `containerSpecGcsPath` | string | Cloud Storage path to a file with a JSON-serialized ContainerSpec as content. |
| `environment` | GoogleCloudDatapipelinesV1FlexTemplateRuntimeEnvironment | The runtime environment for the Flex Template job. |
| `jobName` | string | Required. The job name to use for the created job. For an update job request, the job name should be the same as the existing running job. |
| `launchOptions` | `map<string, string>` | Launch options for this Flex Template job. This is a common set of options across languages and templates. This should not be used to pass job parameters. |
| `parameters` | `map<string, string>` | The parameters for the Flex Template. Example: `{"num_workers":"5"}` |
| `transformNameMappings` | `map<string, string>` | Use this to pass transform name mappings for streaming update jobs. Example: `{"oldTransformName":"newTransformName",...}` |
| `update` | boolean | Set this to true if you are sending a request to update a running streaming job. When set, the job name should be the same as the running job. |

### `GoogleCloudDatapipelinesV1LaunchFlexTemplateRequest` fields

| Field | Type | Description |
|---|---|---|
| `launchParameter` | GoogleCloudDatapipelinesV1LaunchFlexTemplateParameter | Required. Parameter to launch a job from a Flex Template. |
| `location` | string | Required. The regional endpoint (https://cloud.google.com/dataflow/docs/concepts/regional-endpoints) to which to direct the request. For example, `us-central1`, `us-west1`. |
| `projectId` | string | Required. The ID of the Cloud Platform project that the job belongs to. |
| `validateOnly` | boolean | If true, the request is validated but not actually executed. Defaults to false. |

### `GoogleCloudDatapipelinesV1LaunchTemplateParameters` fields

| Field | Type | Description |
|---|---|---|
| `environment` | GoogleCloudDatapipelinesV1RuntimeEnvironment | The runtime environment for the job. |
| `jobName` | string | Required. The job name to use for the created job. |
| `parameters` | `map<string, string>` | The runtime parameters to pass to the job. |
| `transformNameMapping` | `map<string, string>` | Map of transform name prefixes of the job to be replaced to the corresponding name prefixes of the new job. Only applicable when updating a pipeline. |
| `update` | boolean | If set, replace the existing pipeline with the name specified by jobName with this pipeline, preserving state. |

### `GoogleCloudDatapipelinesV1LaunchTemplateRequest` fields

| Field | Type | Description |
|---|---|---|
| `gcsPath` | string | A Cloud Storage path to the template from which to create the job. Must be a valid Cloud Storage URL, beginning with 'gs://'. |
| `launchParameters` | GoogleCloudDatapipelinesV1LaunchTemplateParameters | The parameters of the template to launch. This should be part of the body of the POST request. |
| `location` | string | The regional endpoint (https://cloud.google.com/dataflow/docs/concepts/regional-endpoints) to which to direct the request. |
| `projectId` | string | Required. The ID of the Cloud Platform project that the job belongs to. |
| `validateOnly` | boolean | If true, the request is validated but not actually executed. Defaults to false. |

### `GoogleCloudDatapipelinesV1ListJobsResponse` fields

| Field | Type | Description |
|---|---|---|
| `jobs` | `array<GoogleCloudDatapipelinesV1Job>` | Results that were accessible to the caller. Results are always in descending order of job creation date. |
| `nextPageToken` | string | A token, which can be sent as `page_token` to retrieve the next page. If this field is omitted, there are no subsequent pages. In REST, pass the value as the `pageToken` parameter of the next request to the same method (`page_token` is the proto field name). |

### `GoogleCloudDatapipelinesV1ListPipelinesResponse` fields

| Field | Type | Description |
|---|---|---|
| `nextPageToken` | string | A token, which can be sent as `page_token` to retrieve the next page. If this field is omitted, there are no subsequent pages. In REST, pass the value as the `pageToken` parameter of the next request to the same method (`page_token` is the proto field name). |
| `pipelines` | `array<GoogleCloudDatapipelinesV1Pipeline>` | Results that matched the filter criteria and were accessible to the caller. Results are always in descending order of pipeline creation date. |

### `GoogleCloudDatapipelinesV1Pipeline` fields

| Field | Type | Description |
|---|---|---|
| `createTime` | string (google-datetime) | Output only. Immutable. The timestamp when the pipeline was initially created. Set by the Data Pipelines service. |
| `displayName` | string | Required. The display name of the pipeline. It can contain only letters (\[A-Za-z\]), numbers (\[0-9\]), hyphens (-), and underscores (\_). |
| `jobCount` | integer (int32) | Output only. Number of jobs. |
| `lastUpdateTime` | string (google-datetime) | Output only. Immutable. The timestamp when the pipeline was last modified. Set by the Data Pipelines service. |
| `name` | string | The pipeline name. For example: `projects/PROJECT_ID/locations/LOCATION_ID/pipelines/PIPELINE_ID`. \* `PROJECT_ID` can contain letters (\[A-Za-z\]), numbers (\[0-9\]), hyphens (-), colons (:), and periods (.). For more information, see Identifying projects (https://cloud.google.com/resource-manager/docs/creating-managing-projects#identifying_projects). \* `LOCATION_ID` is the canonical ID for the pipeline's location. The list of available locations can be obtained by calling `google.cloud.location.Locations.ListLocations`. Note that the Data Pipelines service is not available in all regions. It depends on Cloud Scheduler, an App Engine application, so it's only available in App Engine regions (https://cloud.google.com/about/locations#region). \* `PIPELINE_ID` is the ID of the pipeline. Must be unique for the selected project and location. |
| `pipelineSources` | `map<string, string>` | Immutable. The sources of the pipeline (for example, Knowledge Catalog). The keys and values are set by the corresponding sources during pipeline creation. |
| `scheduleInfo` | GoogleCloudDatapipelinesV1ScheduleSpec | Internal scheduling information for a pipeline. If this information is provided, periodic jobs will be created per the schedule. If not, users are responsible for creating jobs externally. |
| `schedulerServiceAccountEmail` | string | Optional. A service account email to be used with the Cloud Scheduler job. If not specified, the default compute engine service account will be used. |
| `state` | string enum | Required. The state of the pipeline. When the pipeline is created, the state is set to 'PIPELINE_STATE_ACTIVE' by default. State changes can be requested by setting the state to stopping, paused, or resuming. State cannot be changed through UpdatePipeline requests. Values: `STATE_UNSPECIFIED`, `STATE_RESUMING`, `STATE_ACTIVE`, `STATE_STOPPING`, `STATE_ARCHIVED`, `STATE_PAUSED`. |
| `type` | string enum | Required. The type of the pipeline. This field affects the scheduling of the pipeline and the type of metrics to show for the pipeline. Values: `PIPELINE_TYPE_UNSPECIFIED`, `PIPELINE_TYPE_BATCH`, `PIPELINE_TYPE_STREAMING`. |
| `workload` | GoogleCloudDatapipelinesV1Workload | Workload information for creating new jobs. |

### `GoogleCloudDatapipelinesV1RunPipelineResponse` fields

| Field | Type | Description |
|---|---|---|
| `job` | GoogleCloudDatapipelinesV1Job | Job that was created as part of RunPipeline operation. |

### `GoogleCloudDatapipelinesV1RuntimeEnvironment` fields

| Field | Type | Description |
|---|---|---|
| `additionalExperiments` | `array<string>` | Additional experiment flags for the job. |
| `additionalUserLabels` | `map<string, string>` | Additional user labels to be specified for the job. Keys and values should follow the restrictions specified in the labeling restrictions (https://cloud.google.com/compute/docs/labeling-resources#restrictions) page. An object containing a list of key/value pairs. Example: { "name": "wrench", "mass": "1kg", "count": "3" }. |
| `bypassTempDirValidation` | boolean | Whether to bypass the safety checks for the job's temporary directory. Use with caution. |
| `enableStreamingEngine` | boolean | Whether to enable Streaming Engine for the job. |
| `ipConfiguration` | string enum | Configuration for VM IPs. Values: `WORKER_IP_UNSPECIFIED`, `WORKER_IP_PUBLIC`, `WORKER_IP_PRIVATE`. |
| `kmsKeyName` | string | Name for the Cloud KMS key for the job. The key format is: projects//locations//keyRings//cryptoKeys/ |
| `machineType` | string | The machine type to use for the job. Defaults to the value from the template if not specified. |
| `maxWorkers` | integer (int32) | The maximum number of Compute Engine instances to be made available to your pipeline during execution, from 1 to 1000. |
| `network` | string | Network to which VMs will be assigned. If empty or unspecified, the service will use the network "default". |
| `numWorkers` | integer (int32) | The initial number of Compute Engine instances for the job. |
| `serviceAccountEmail` | string | The email address of the service account to run the job as. |
| `subnetwork` | string | Subnetwork to which VMs will be assigned, if desired. You can specify a subnetwork using either a complete URL or an abbreviated path. Expected to be of the form "https://www.googleapis.com/compute/v1/projects/HOST_PROJECT_ID/regions/REGION/subnetworks/SUBNETWORK" or "regions/REGION/subnetworks/SUBNETWORK". If the subnetwork is located in a Shared VPC network, you must use the complete URL. |
| `tempLocation` | string | The Cloud Storage path to use for temporary files. Must be a valid Cloud Storage URL, beginning with `gs://`. |
| `workerRegion` | string | The Compute Engine region (https://cloud.google.com/compute/docs/regions-zones/regions-zones) in which worker processing should occur, e.g. "us-west1". Mutually exclusive with worker_zone. If neither worker_region nor worker_zone is specified, default to the control plane's region. |
| `workerZone` | string | The Compute Engine zone (https://cloud.google.com/compute/docs/regions-zones/regions-zones) in which worker processing should occur, e.g. "us-west1-a". Mutually exclusive with worker_region. If neither worker_region nor worker_zone is specified, a zone in the control plane's region is chosen based on available capacity. If both `worker_zone` and `zone` are set, `worker_zone` takes precedence. |
| `zone` | string | The Compute Engine availability zone (https://cloud.google.com/compute/docs/regions-zones/regions-zones) for launching worker instances to run your pipeline. In the future, worker_zone will take precedence. |

### `GoogleCloudDatapipelinesV1ScheduleSpec` fields

| Field | Type | Description |
|---|---|---|
| `nextJobTime` | string (google-datetime) | Output only. When the next Scheduler job is going to run. |
| `schedule` | string | Unix-cron format of the schedule. This information is retrieved from the linked Cloud Scheduler. |
| `timeZone` | string | Timezone ID. This matches the timezone IDs used by the Cloud Scheduler API. If empty, UTC time is assumed. |

### `GoogleCloudDatapipelinesV1SdkVersion` fields

| Field | Type | Description |
|---|---|---|
| `sdkSupportStatus` | string enum | The support status for this SDK version. Values: `UNKNOWN`, `SUPPORTED`, `STALE`, `DEPRECATED`, `UNSUPPORTED`. |
| `version` | string | The version of the SDK used to run the job. |
| `versionDisplayName` | string | A readable string describing the version of the SDK. |

### `GoogleCloudDatapipelinesV1Workload` fields

| Field | Type | Description |
|---|---|---|
| `dataflowFlexTemplateRequest` | GoogleCloudDatapipelinesV1LaunchFlexTemplateRequest | Template information and additional parameters needed to launch a Dataflow job using the flex launch API. |
| `dataflowLaunchTemplateRequest` | GoogleCloudDatapipelinesV1LaunchTemplateRequest | Template information and additional parameters needed to launch a Dataflow job using the standard launch API. |

### `GoogleRpcStatus` fields

| Field | Type | Description |
|---|---|---|
| `code` | integer (int32) | The status code, which should be an enum value of google.rpc.Code. |
| `details` | `array<map<string, any>>` | A list of messages that carry the error details. There is a common set of message types for APIs to use. `google.protobuf.Any` in REST JSON: an object with `@type` (the type URL) and the fields of that message; see Notes. |
| `message` | string | A developer-facing error message, which should be in English. Any user-facing error message should be localized and sent in the google.rpc.Status.details field, or localized by the client. |

## Notes

- Generated from the Discovery document(s) v1 of `datapipelines` (retrieved 2026-11-14; byte-identical to `googleapiclient/discovery_cache/documents/datapipelines.<version>.json` in google-api-python-client v2.202.0, commit `ff24987`, use these pinned files for type lookups: v1 (revision 20260614) https://github.com/googleapis/google-api-python-client/blob/ff2498706a01b02e92e687e892d14c84772c5107/googleapiclient/discovery_cache/documents/datapipelines.v1.json); a type with the same fields in several versions shows the preferred version; a type whose fields differ between versions is listed once per version (the preferred version's heading has no suffix, the other versions' headings have the suffix `(version)`), and each type's `Version` line names the document it was taken from. A `$ref` resolves to the definition of the same version.
- A field marked `google.protobuf.Any` is `map<string, any>` in the Discovery document, whose definition says "Contains field @type with type URL". The protobuf JSON mapping (https://protobuf.dev/programming-guides/json/) writes it as an object with `@type` and the fields of the embedded message; a message with a special JSON form (such as `Duration`) goes in a `value` field next to `@type`.
- Descriptions not marked as corrected are verbatim from Discovery, which drops angle-bracket placeholders of the source comments (on this page: `GoogleCloudDatapipelinesV1FlexTemplateRuntimeEnvironment.kmsKeyName`, `GoogleCloudDatapipelinesV1RuntimeEnvironment.kmsKeyName`): a format such as `projects//locations/global` stands for `projects/{project}/locations/global` (likewise `"@.iam.gserviceaccount.com"` lost the account ID before `@`, and a name format ending in a collection such as `projects/*/locations/*/registrations/` lost its last ID), and an expression such as `... && in labels` lost its left operand (for example `'label_value' in labels`). Check the method or field in the product's REST reference before relying on such a format.
- Source: https://datapipelines.googleapis.com/$discovery/rest?version=v1 (https://developers.google.com/discovery)

## Related

- [README.md](./README.md)
