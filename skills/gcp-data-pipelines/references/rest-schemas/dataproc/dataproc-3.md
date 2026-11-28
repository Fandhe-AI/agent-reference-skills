---
source: https://dataproc.googleapis.com/$discovery/rest?version=v1
---

# Cloud Dataproc API message schemas (dataproc) (part 3/3)

## Signature / Usage

Message types referenced by the methods listed under `references/rest/dataproc/`.

### `TaskQuantileMetrics`

- Version: v1

### `TaskResourceRequest`

- Resources used per task created by the application.
- Version: v1

### `TemplateParameter`

- A configurable parameter that replaces one or more fields in the template. Parameterizable fields: - Labels - File uris - Job properties - Job arguments - Script variables - Main class (in HadoopJob and SparkJob) - Zone (in ClusterSelector)
- Version: v1

### `TerminateSessionRequest`

- A request to terminate an interactive session.
- Version: v1

### `TestIamPermissionsRequest`

- Request message for TestIamPermissions method.
- Version: v1

### `TestIamPermissionsResponse`

- Response message for TestIamPermissions method.
- Version: v1

### `TrinoJob`

- A Dataproc job for running Trino (https://trino.io/) queries. IMPORTANT: The Dataproc Trino Optional Component (https://cloud.google.com/dataproc/docs/concepts/components/trino) must be enabled when the cluster is created to submit a Trino job to the cluster.
- Version: v1

### `UsageMetrics`

- Usage metrics represent approximate total resources consumed by a workload.
- Version: v1

### `UsageSnapshot`

- The usage snapshot represents the resources consumed by a workload at a specified time.
- Version: v1

### `ValueInfo`

- Annotatated property value.
- Version: v1

### `ValueValidation`

- Validation based on a list of allowed values.
- Version: v1

### `VirtualClusterConfig`

- The cluster config for a cluster that does not directly control the underlying compute resources, such as a GKE cluster (https://cloud.google.com/dataproc/docs/guides/dpgke/dataproc-gke-overview).
- Version: v1

### `VirtualClusterOperationMetadata`

- Metadata describing the VirtualCluster operation.
- Version: v1

### `WorkflowGraph`

- The workflow graph.
- Version: v1

### `WorkflowMetadata`

- A Dataproc workflow template resource.
- Version: v1

### `WorkflowNode`

- The workflow node.
- Version: v1

### `WorkflowTemplate`

- A Dataproc workflow template resource.
- Version: v1

### `WorkflowTemplatePlacement`

- Specifies workflow execution target.Either managed_cluster or cluster_selector is required.
- Version: v1

### `WriteSessionSparkApplicationContextRequest`

- Write Spark Application data to internal storage systems
- Version: v1

### `WriteSessionSparkApplicationContextResponse`

- Response returned as an acknowledgement of receipt of data.
- Version: v1
- Fields: none in the Discovery document (REST JSON form: `{}`)

### `WriteSparkApplicationContextRequest`

- Write Spark Application data to internal storage systems
- Version: v1

### `WriteSparkApplicationContextResponse`

- Response returned as an acknowledgement of receipt of data.
- Version: v1
- Fields: none in the Discovery document (REST JSON form: `{}`)

### `YarnApplication`

- A YARN application created by a job. Application information is a subset of org.apache.hadoop.yarn.proto.YarnProtos.ApplicationReportProto.Beta Feature: This report is available for testing purposes only. It may be changed before final release.
- Version: v1

### Shape of `TaskQuantileMetrics`

Generated from the Discovery schema (not in the official docs); values show each field type:

```json
{
  "diskBytesSpilled": "Quantiles",
  "durationMillis": "Quantiles",
  "executorCpuTimeNanos": "Quantiles",
  "executorDeserializeCpuTimeNanos": "Quantiles",
  "executorDeserializeTimeMillis": "Quantiles",
  "executorRunTimeMillis": "Quantiles",
  "gettingResultTimeMillis": "Quantiles",
  "inputMetrics": "InputQuantileMetrics",
  "jvmGcTimeMillis": "Quantiles",
  "memoryBytesSpilled": "Quantiles",
  "outputMetrics": "OutputQuantileMetrics",
  "peakExecutionMemoryBytes": "Quantiles",
  "resultSerializationTimeMillis": "Quantiles",
  "resultSize": "Quantiles",
  "schedulerDelayMillis": "Quantiles",
  "shuffleReadMetrics": "ShuffleReadQuantileMetrics",
  "shuffleWriteMetrics": "ShuffleWriteQuantileMetrics"
}
```

### Example `TaskQuantileMetrics` value

Generated from the field types (not in the official docs): a JSON value that matches the table, with empty strings, `0` (`1` where the description allows only positive values), `false`, empty arrays and objects (a nested object is left empty, so its required fields are not shown), and for an enum its first value other than `*_UNSPECIFIED` and deprecated values. int64 values are JSON strings, as in the Discovery `format`. It shows the JSON shape only; it is not a request to send as is (fill in the values the method needs, and omit output-only fields in requests).

```json
{
  "diskBytesSpilled": {},
  "durationMillis": {},
  "executorCpuTimeNanos": {},
  "executorDeserializeCpuTimeNanos": {},
  "executorDeserializeTimeMillis": {},
  "executorRunTimeMillis": {},
  "gettingResultTimeMillis": {},
  "inputMetrics": {},
  "jvmGcTimeMillis": {},
  "memoryBytesSpilled": {},
  "outputMetrics": {},
  "peakExecutionMemoryBytes": {},
  "resultSerializationTimeMillis": {},
  "resultSize": {},
  "schedulerDelayMillis": {},
  "shuffleReadMetrics": {},
  "shuffleWriteMetrics": {}
}
```

## Options / Props

### `TaskQuantileMetrics` fields

| Field | Type | Description |
|---|---|---|
| `diskBytesSpilled` | Quantiles | — |
| `durationMillis` | Quantiles | — |
| `executorCpuTimeNanos` | Quantiles | — |
| `executorDeserializeCpuTimeNanos` | Quantiles | — |
| `executorDeserializeTimeMillis` | Quantiles | — |
| `executorRunTimeMillis` | Quantiles | — |
| `gettingResultTimeMillis` | Quantiles | — |
| `inputMetrics` | InputQuantileMetrics | — |
| `jvmGcTimeMillis` | Quantiles | — |
| `memoryBytesSpilled` | Quantiles | — |
| `outputMetrics` | OutputQuantileMetrics | — |
| `peakExecutionMemoryBytes` | Quantiles | — |
| `resultSerializationTimeMillis` | Quantiles | — |
| `resultSize` | Quantiles | — |
| `schedulerDelayMillis` | Quantiles | — |
| `shuffleReadMetrics` | ShuffleReadQuantileMetrics | — |
| `shuffleWriteMetrics` | ShuffleWriteQuantileMetrics | — |

### `TaskResourceRequest` fields

| Field | Type | Description |
|---|---|---|
| `amount` | number (double) | — |
| `resourceName` | string | — |

### `TemplateParameter` fields

| Field | Type | Description |
|---|---|---|
| `description` | string | Optional. Brief description of the parameter. Must not exceed 1024 characters. |
| `fields` | `array<string>` | Required. Paths to all fields that the parameter replaces. A field is allowed to appear in at most one parameter's list of field paths.A field path is similar in syntax to a google.protobuf.FieldMask. For example, a field path that references the zone field of a workflow template's cluster selector would be specified as placement.clusterSelector.zone.Also, field paths can reference fields using the following syntax: Values in maps can be referenced by key (brackets restored from the source proto; see Notes): labels\['key'\] placement.clusterSelector.clusterLabels\['key'\] placement.managedCluster.labels\['key'\] placement.clusterSelector.clusterLabels\['key'\] jobs\['step-id'\].labels\['key'\] Jobs in the jobs list can be referenced by step-id: jobs\['step-id'\].hadoopJob.mainJarFileUri jobs\['step-id'\].hiveJob.queryFileUri jobs\['step-id'\].pySparkJob.mainPythonFileUri jobs\['step-id'\].hadoopJob.jarFileUris\[0\] jobs\['step-id'\].hadoopJob.archiveUris\[0\] jobs\['step-id'\].hadoopJob.fileUris\[0\] jobs\['step-id'\].pySparkJob.pythonFileUris\[0\] Items in repeated fields can be referenced by a zero-based index: jobs\['step-id'\].sparkJob.args\[0\] Other examples: jobs\['step-id'\].hadoopJob.properties\['key'\] jobs\['step-id'\].hadoopJob.args\[0\] jobs\['step-id'\].hiveJob.scriptVariables\['key'\] jobs\['step-id'\].hadoopJob.mainJarFileUri placement.clusterSelector.zoneIt may not be possible to parameterize maps and repeated fields in their entirety since only individual map values and individual items in repeated fields can be referenced. For example, the following field paths are invalid: placement.clusterSelector.clusterLabels jobs\['step-id'\].sparkJob.args |
| `name` | string | Required. Parameter name. The parameter name is used as the key, and paired with the parameter value, which are passed to the template when the template is instantiated. The name must contain only capital letters (A-Z), numbers (0-9), and underscores (\_), and must not start with a number. The maximum length is 40 characters. |
| `validation` | ParameterValidation | Optional. Validation rules to be applied to this parameter's value. |

### `TerminateSessionRequest` fields

| Field | Type | Description |
|---|---|---|
| `requestId` | string | Optional. A unique ID used to identify the request. If the service receives two TerminateSessionRequest (https://cloud.google.com/dataproc/docs/reference/rpc/google.cloud.dataproc.v1#google.cloud.dataproc.v1.TerminateSessionRequest)s with the same ID, the second request is ignored.Recommendation: Set this value to a UUID (https://en.wikipedia.org/wiki/Universally_unique_identifier).The value must contain only letters (a-z, A-Z), numbers (0-9), underscores (\_), and hyphens (-). The maximum length is 40 characters. |

### `TestIamPermissionsRequest` fields

| Field | Type | Description |
|---|---|---|
| `permissions` | `array<string>` | The set of permissions to check for the resource. Permissions with wildcards (such as \* or storage.\*) are not allowed. For more information see IAM Overview (https://cloud.google.com/iam/docs/overview#permissions). |

### `TestIamPermissionsResponse` fields

| Field | Type | Description |
|---|---|---|
| `permissions` | `array<string>` | A subset of TestPermissionsRequest.permissions that the caller is allowed. |

### `TrinoJob` fields

| Field | Type | Description |
|---|---|---|
| `clientTags` | `array<string>` | Optional. Trino client tags to attach to this query |
| `continueOnFailure` | boolean | Optional. Whether to continue executing queries if a query fails. The default value is false. Setting to true can be useful when executing independent parallel queries. |
| `loggingConfig` | LoggingConfig | Optional. The runtime log config for job execution. |
| `outputFormat` | string | Optional. The format in which query output will be displayed. See the Trino documentation for supported output formats |
| `properties` | `map<string, string>` | Optional. A mapping of property names to values. Used to set Trino session properties (https://trino.io/docs/current/sql/set-session.html) Equivalent to using the --session flag in the Trino CLI |
| `queryFileUri` | string | The HCFS URI of the script that contains SQL queries. |
| `queryList` | QueryList | A list of queries. |

### `UsageMetrics` fields

| Field | Type | Description |
|---|---|---|
| `acceleratorType` | string | Optional. Accelerator type being used, if any Deprecated: This field is only used in runtime versions below 3.0. |
| `milliAcceleratorSeconds` | string (int64) | Optional. Accelerator usage in (milliAccelerator x seconds) (see Dataproc Serverless pricing (https://cloud.google.com/dataproc-serverless/pricing)). Deprecated: This field is only used in runtime versions below 3.0. |
| `milliAcceleratorSecondsA10040` | string (int64) | Optional. A100-40 accelerator usage in (milliAccelerator x seconds) (see Dataproc Serverless pricing (https://cloud.google.com/dataproc-serverless/pricing)). |
| `milliAcceleratorSecondsA10080` | string (int64) | Optional. A100-80 accelerator usage in (milliAccelerator x seconds) (see Dataproc Serverless pricing (https://cloud.google.com/dataproc-serverless/pricing)). |
| `milliAcceleratorSecondsL4` | string (int64) | Optional. L4 accelerator usage in (milliAccelerator x seconds) (see Dataproc Serverless pricing (https://cloud.google.com/dataproc-serverless/pricing)). |
| `milliDcuSeconds` | string (int64) | Optional. DCU (Dataproc Compute Units) usage in (milliDCU x seconds) (see Dataproc Serverless pricing (https://cloud.google.com/dataproc-serverless/pricing)). |
| `shuffleStorageGbSeconds` | string (int64) | Optional. Shuffle storage usage in (GB x seconds) (see Dataproc Serverless pricing (https://cloud.google.com/dataproc-serverless/pricing)). |
| `updateTime` | string (google-datetime) | Optional. The timestamp of the usage metrics. |

### `UsageSnapshot` fields

| Field | Type | Description |
|---|---|---|
| `acceleratorType` | string | Optional. Accelerator type being used, if any Deprecated: This field is only used in runtime versions below 3.0. |
| `milliAccelerator` | string (int64) | Optional. Milli (one-thousandth) accelerator. (see Dataproc Serverless pricing (https://cloud.google.com/dataproc-serverless/pricing)) Deprecated: This field is only used in runtime versions below 3.0. |
| `milliAcceleratorA10040` | string (int64) | Optional. Milli (one-thousandth) accelerator for A100-40 accelerators. (see Dataproc Serverless pricing (https://cloud.google.com/dataproc-serverless/pricing)) |
| `milliAcceleratorA10080` | string (int64) | Optional. Milli (one-thousandth) accelerator for A100-80 accelerators. (see Dataproc Serverless pricing (https://cloud.google.com/dataproc-serverless/pricing)) |
| `milliAcceleratorL4` | string (int64) | Optional. Milli (one-thousandth) accelerator for L4 accelerators. (see Dataproc Serverless pricing (https://cloud.google.com/dataproc-serverless/pricing)) |
| `milliDcu` | string (int64) | Optional. Milli (one-thousandth) Dataproc Compute Units (DCUs) (see Dataproc Serverless pricing (https://cloud.google.com/dataproc-serverless/pricing)). |
| `milliDcuPremium` | string (int64) | Optional. Milli (one-thousandth) Dataproc Compute Units (DCUs) charged at premium tier (see Dataproc Serverless pricing (https://cloud.google.com/dataproc-serverless/pricing)). |
| `shuffleStorageGb` | string (int64) | Optional. Shuffle Storage in gigabytes (GB). (see Dataproc Serverless pricing (https://cloud.google.com/dataproc-serverless/pricing)) |
| `shuffleStorageGbPremium` | string (int64) | Optional. Shuffle Storage in gigabytes (GB) charged at premium tier. (see Dataproc Serverless pricing (https://cloud.google.com/dataproc-serverless/pricing)) |
| `snapshotTime` | string (google-datetime) | Optional. The timestamp of the usage snapshot. |

### `ValueInfo` fields

| Field | Type | Description |
|---|---|---|
| `annotation` | string | Annotation, comment or explanation why the property was set. |
| `overriddenValue` | string | Optional. Value which was replaced by the corresponding component. |
| `value` | string | Property value. |

### `ValueValidation` fields

| Field | Type | Description |
|---|---|---|
| `values` | `array<string>` | Required. List of allowed values for the parameter. |

### `VirtualClusterConfig` fields

| Field | Type | Description |
|---|---|---|
| `auxiliaryServicesConfig` | AuxiliaryServicesConfig | Optional. Configuration of auxiliary services used by this cluster. |
| `kubernetesClusterConfig` | KubernetesClusterConfig | Required. The configuration for running the cluster on Kubernetes. |
| `stagingBucket` | string | Optional. A Cloud Storage bucket used to stage job dependencies, config files, and job driver console output. If you do not specify a staging bucket, the service will determine a Cloud Storage location (US, ASIA, or EU) for your cluster's staging bucket according to the Compute Engine zone where your cluster is deployed, and then create and manage this project-level, per-location bucket (see staging and temp buckets (https://cloud.google.com/dataproc/docs/concepts/configuring-clusters/staging-bucket)). This field requires a Cloud Storage bucket name, not a gs://... URI to a Cloud Storage bucket. |

### `VirtualClusterOperationMetadata` fields

| Field | Type | Description |
|---|---|---|
| `createTime` | string (google-datetime) | Output only. The time when the operation was created. |
| `description` | string | Output only. Short description of the operation. |
| `doneTime` | string (google-datetime) | Output only. The time when the operation finished. |
| `labels` | `map<string, string>` | Output only. Labels associated with the operation. |
| `operationType` | string enum | Output only. The operation type. Values: `VIRTUAL_CLUSTER_OPERATION_TYPE_UNSPECIFIED`, `CREATE`, `UPDATE`, `DELETE`. |
| `virtualCluster` | string | Output only. Name of the virtual cluster for the operation. |
| `virtualClusterUuid` | string | Output only. VirtualCluster UUID for the operation. |
| `warnings` | `array<string>` | Output only. Warnings encountered during operation execution. |

### `WorkflowGraph` fields

| Field | Type | Description |
|---|---|---|
| `nodes` | `array<WorkflowNode>` | Output only. The workflow nodes. |

### `WorkflowMetadata` fields

| Field | Type | Description |
|---|---|---|
| `clusterName` | string | Output only. The name of the target cluster. |
| `clusterUuid` | string | Output only. The UUID of target cluster. |
| `createCluster` | ClusterOperation | Output only. The create cluster operation metadata. |
| `dagEndTime` | string (google-datetime) | Output only. DAG end time, only set for workflows with dag_timeout when DAG ends. |
| `dagStartTime` | string (google-datetime) | Output only. DAG start time, only set for workflows with dag_timeout when DAG begins. |
| `dagTimeout` | string (google-duration) | Output only. The timeout duration for the DAG of jobs, expressed in seconds (see JSON representation of duration (https://developers.google.com/protocol-buffers/docs/proto3#json)). |
| `deleteCluster` | ClusterOperation | Output only. The delete cluster operation metadata. |
| `endTime` | string (google-datetime) | Output only. Workflow end time. |
| `graph` | WorkflowGraph | Output only. The workflow graph. |
| `parameters` | `map<string, string>` | Map from parameter names to values that were used for those parameters. |
| `startTime` | string (google-datetime) | Output only. Workflow start time. |
| `state` | string enum | Output only. The workflow state. Values: `UNKNOWN`, `PENDING`, `RUNNING`, `DONE`. |
| `template` | string | Output only. The resource name of the workflow template as described in https://cloud.google.com/apis/design/resource_names. For projects.regions.workflowTemplates, the resource name of the template has the following format: projects/{project_id}/regions/{region}/workflowTemplates/{template_id} For projects.locations.workflowTemplates, the resource name of the template has the following format: projects/{project_id}/locations/{location}/workflowTemplates/{template_id} |
| `version` | integer (int32) | Output only. The version of template at the time of workflow instantiation. |

### `WorkflowNode` fields

| Field | Type | Description |
|---|---|---|
| `error` | string | Output only. The error detail. |
| `jobId` | string | Output only. The job id; populated after the node enters RUNNING state. |
| `prerequisiteStepIds` | `array<string>` | Output only. Node's prerequisite nodes. |
| `state` | string enum | Output only. The node state. Values: `NODE_STATE_UNSPECIFIED`, `BLOCKED`, `RUNNABLE`, `RUNNING`, `COMPLETED`, `FAILED`. |
| `stepId` | string | Output only. The name of the node. |

### `WorkflowTemplate` fields

| Field | Type | Description |
|---|---|---|
| `createTime` | string (google-datetime) | Output only. The time template was created. |
| `dagTimeout` | string (google-duration) | Optional. Timeout duration for the DAG of jobs, expressed in seconds (see JSON representation of duration (https://developers.google.com/protocol-buffers/docs/proto3#json)). The timeout duration must be from 10 minutes ("600s") to 24 hours ("86400s"). The timer begins when the first job is submitted. If the workflow is running at the end of the timeout period, any remaining jobs are cancelled, the workflow is ended, and if the workflow was running on a managed cluster, the cluster is deleted. |
| `encryptionConfig` | GoogleCloudDataprocV1WorkflowTemplateEncryptionConfig | Optional. Encryption settings for encrypting workflow template job arguments. |
| `id` | string | — |
| `jobs` | `array<OrderedJob>` | Required. The Directed Acyclic Graph of Jobs to submit. |
| `labels` | `map<string, string>` | Optional. The labels to associate with this template. These labels will be propagated to all jobs and clusters created by the workflow instance.Label keys must contain 1 to 63 characters, and must conform to RFC 1035 (https://www.ietf.org/rfc/rfc1035.txt).Label values may be empty, but, if present, must contain 1 to 63 characters, and must conform to RFC 1035 (https://www.ietf.org/rfc/rfc1035.txt).No more than 32 labels can be associated with a template. |
| `name` | string | Output only. The resource name of the workflow template, as described in https://cloud.google.com/apis/design/resource_names. For projects.regions.workflowTemplates, the resource name of the template has the following format: projects/{project_id}/regions/{region}/workflowTemplates/{template_id} For projects.locations.workflowTemplates, the resource name of the template has the following format: projects/{project_id}/locations/{location}/workflowTemplates/{template_id} |
| `parameters` | `array<TemplateParameter>` | Optional. Template parameters whose values are substituted into the template. Values for parameters must be provided when the template is instantiated. |
| `placement` | WorkflowTemplatePlacement | Required. WorkflowTemplate scheduling information. |
| `updateTime` | string (google-datetime) | Output only. The time template was last updated. |
| `version` | integer (int32) | Optional. Used to perform a consistent read-modify-write.This field should be left blank for a CreateWorkflowTemplate request. It is required for an UpdateWorkflowTemplate request, and must match the current server version. A typical update template flow would fetch the current template with a GetWorkflowTemplate request, which will return the current template with the version field filled in with the current server version. The user updates other fields in the template, then returns it as part of the UpdateWorkflowTemplate request. |

### `WorkflowTemplatePlacement` fields

| Field | Type | Description |
|---|---|---|
| `clusterSelector` | ClusterSelector | Optional. A selector that chooses target cluster for jobs based on metadata.The selector is evaluated at the time each job is submitted. |
| `managedCluster` | ManagedCluster | A cluster that is managed by the workflow. |

### `WriteSessionSparkApplicationContextRequest` fields

| Field | Type | Description |
|---|---|---|
| `parent` | string | Required. Parent (Batch) resource reference. |
| `sparkWrapperObjects` | `array<SparkWrapperObject>` | Required. The batch of spark application context objects sent for ingestion. |

### `WriteSparkApplicationContextRequest` fields

| Field | Type | Description |
|---|---|---|
| `parent` | string | Required. Parent (Batch) resource reference. |
| `sparkWrapperObjects` | `array<SparkWrapperObject>` | — |

### `YarnApplication` fields

| Field | Type | Description |
|---|---|---|
| `memoryMbSeconds` | string (int64) | Optional. The cumulative memory usage of the application for a job, measured in mb-seconds. |
| `name` | string | Required. The application name. |
| `progress` | number (float) | Required. The numerical progress of the application, from 1 to 100. |
| `state` | string enum | Required. The application state. Values: `STATE_UNSPECIFIED`, `NEW`, `NEW_SAVING`, `SUBMITTED`, `ACCEPTED`, `RUNNING`, `FINISHED`, `FAILED`, `KILLED`. |
| `trackingUrl` | string | Optional. The HTTP URL of the ApplicationMaster, HistoryServer, or TimelineServer that provides application-specific information. The URL uses the internal hostname, and requires a proxy server for resolution and, possibly, access. |
| `vcoreSeconds` | string (int64) | Optional. The cumulative CPU time consumed by the application for a job, measured in vcore-seconds. |

## Notes

- Generated from the Discovery document(s) v1 of `dataproc` (retrieved 2026-11-14; byte-identical to `googleapiclient/discovery_cache/documents/dataproc.<version>.json` in google-api-python-client v2.202.0, commit `ff24987`, use these pinned files for type lookups: v1 (revision 20261023) https://github.com/googleapis/google-api-python-client/blob/ff2498706a01b02e92e687e892d14c84772c5107/googleapiclient/discovery_cache/documents/dataproc.v1.json); a type with the same fields in several versions shows the preferred version; a type whose fields differ between versions is listed once per version (the preferred version's heading has no suffix, the other versions' headings have the suffix `(version)`), and each type's `Version` line names the document it was taken from. A `$ref` resolves to the definition of the same version.
- Corrected from the source proto: in the `fields` description of `TemplateParameter` the Discovery document lost the square brackets of the field path syntax (shown as `labels'key'`, `jobs'step-id'.hadoopJob.jarFileUris0` and `jobs'step-id'.sparkJob.args0`); the proto comment reads `labels['key']`, `jobs['step-id'].hadoopJob.jarFileUris[0]` and `jobs['step-id'].sparkJob.args[0]`, and the table writes every path of that description with the brackets (`google/cloud/dataproc/v1/workflow_templates.proto`, https://github.com/googleapis/googleapis/blob/97f6460c3558c1435d7fd001a9251f8df058ae2f/google/cloud/dataproc/v1/workflow_templates.proto, commit `97f6460`, retrieved 2026-11-28).
- Deprecated: `UsageMetrics.acceleratorType` (its Discovery description). The Discovery document states no replacement.
- Deprecated: `UsageMetrics.milliAcceleratorSeconds` (its Discovery description). The Discovery document states no replacement.
- Deprecated: `UsageSnapshot.acceleratorType` (its Discovery description). The Discovery document states no replacement.
- Deprecated: `UsageSnapshot.milliAccelerator` (its Discovery description). The Discovery document states no replacement.
- Source: https://dataproc.googleapis.com/$discovery/rest?version=v1 (https://developers.google.com/discovery)

## Related

- [README.md](./README.md)
