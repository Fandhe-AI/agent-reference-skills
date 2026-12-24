---
source: https://dataproc.googleapis.com/$discovery/rest?version=v1
---

# Cloud Dataproc API message schemas (dataproc) (part 1/3)

## Signature / Usage

Message types referenced by the methods listed under `references/rest/dataproc/`.

### `AcceleratorConfig`

- Specifies the type and number of accelerator cards attached to the instances of an instance. See GPUs on Compute Engine (https://cloud.google.com/compute/docs/gpus/).
- Version: v1

### `AccessSessionSparkApplicationEnvironmentInfoResponse`

- Environment details of a Saprk Application.
- Version: v1

### `AccessSessionSparkApplicationJobResponse`

- Details of a particular job associated with Spark Application
- Version: v1

### `AccessSessionSparkApplicationNativeBuildInfoResponse`

- Details of a native build info for a Spark Application
- Version: v1

### `AccessSessionSparkApplicationNativeSqlQueryResponse`

- Details of a native query for a Spark Application
- Version: v1

### `AccessSessionSparkApplicationResponse`

- A summary of Spark Application
- Version: v1

### `AccessSessionSparkApplicationSqlQueryResponse`

- Details of a query for a Spark Application
- Version: v1

### `AccessSessionSparkApplicationSqlSparkPlanGraphResponse`

- SparkPlanGraph for a Spark Application execution limited to maximum 10000 clusters.
- Version: v1

### `AccessSessionSparkApplicationStageAttemptResponse`

- Stage Attempt for a Stage of a Spark Application
- Version: v1

### `AccessSessionSparkApplicationStageRddOperationGraphResponse`

- RDD operation graph for a Spark Application Stage limited to maximum 10000 clusters.
- Version: v1

### `AccessSparkApplicationEnvironmentInfoResponse`

- Environment details of a Saprk Application.
- Version: v1

### `AccessSparkApplicationJobResponse`

- Details of a particular job associated with Spark Application
- Version: v1

### `AccessSparkApplicationNativeBuildInfoResponse`

- Details of Native Build Info for a Spark Application
- Version: v1

### `AccessSparkApplicationNativeSqlQueryResponse`

- Details of a query for a Spark Application
- Version: v1

### `AccessSparkApplicationResponse`

- A summary of Spark Application
- Version: v1

### `AccessSparkApplicationSqlQueryResponse`

- Details of a query for a Spark Application
- Version: v1

### `AccessSparkApplicationSqlSparkPlanGraphResponse`

- SparkPlanGraph for a Spark Application execution limited to maximum 10000 clusters.
- Version: v1

### `AccessSparkApplicationStageAttemptResponse`

- Stage Attempt for a Stage of a Spark Application
- Version: v1

### `AccessSparkApplicationStageRddOperationGraphResponse`

- RDD operation graph for a Spark Application Stage limited to maximum 10000 clusters.
- Version: v1

### `AccumulableInfo`

- Version: v1

### `AnalyzeBatchRequest`

- A request to analyze a batch workload.
- Version: v1

### `AnalyzeOperationMetadata`

- Metadata describing the Analyze operation.
- Version: v1

### `AppSummary`

- Version: v1

### `ApplicationAttemptInfo`

- Specific attempt of an application.
- Version: v1

### `ApplicationEnvironmentInfo`

- Details about the Environment that the application is running in.
- Version: v1

### `ApplicationInfo`

- High level information corresponding to an application.
- Version: v1

### `AttachedDiskConfig`

- Specifies the config of attached disk options for single VM instance.
- Version: v1

### `AttachmentOperationMetadata`

- Metadata describing the Attachment operation.
- Version: v1

### `AuthenticationConfig`

- Authentication configuration for a workload is used to set the default identity for the workload execution. The config specifies the type of identity (service account or user) that will be used by workloads to access resources on the project(s).
- Version: v1

### `AutoscalingConfig`

- Autoscaling Policy config associated with the cluster.
- Version: v1

### `AutoscalingPolicy`

- Describes an autoscaling policy for Dataproc cluster autoscaler.
- Version: v1

### `AutotuningConfig`

- Autotuning configuration of the workload.
- Version: v1

### `AuxiliaryNodeGroup`

- Node group identification and configuration information.
- Version: v1

### `AuxiliaryServicesConfig`

- Auxiliary services configuration for a Cluster.
- Version: v1

### `BasicAutoscalingAlgorithm`

- Basic algorithm for autoscaling.
- Version: v1

### `BasicYarnAutoscalingConfig`

- Basic autoscaling configurations for YARN.
- Version: v1

### `Batch`

- A representation of a batch workload in the service.
- Version: v1

### `BatchOperationMetadata`

- Metadata describing the Batch operation.
- Version: v1

### `Binding`

- Associates members, or principals, with a role.
- Version: v1

### `BuildInfo`

- Native Build Info
- Version: v1

### `CancelJobRequest`

- A request to cancel a job.
- Version: v1
- Fields: none in the Discovery document (REST JSON form: `{}`)

### `Cluster`

- Describes the identifying information, config, and status of a cluster
- Version: v1

### `ClusterConfig`

- The cluster config.
- Version: v1

### `ClusterMetrics`

- Contains cluster daemon metrics, such as HDFS and YARN stats.Beta Feature: This report is available for testing purposes only. It may be changed before final release.
- Version: v1

### `ClusterOperation`

- The cluster operation triggered by a workflow.
- Version: v1

### `ClusterOperationMetadata`

- Metadata describing the operation.
- Version: v1

### `ClusterOperationStatus`

- The status of the operation.
- Version: v1

### `ClusterSelector`

- A selector that chooses target cluster for jobs based on metadata.
- Version: v1

### `ClusterStatus`

- The status of a cluster and its instances.
- Version: v1

### `ClusterToRepair`

- Cluster to be repaired
- Version: v1

### `CohortInfo`

- Information about the cohort that the workload belongs to.
- Version: v1

### `ComputeTuningConfigResponse`

- Response for ComputeTuningConfig RPC.
- Version: v1

### `ConfidentialInstanceConfig`

- Confidential Instance Config for clusters using Confidential VMs (https://cloud.google.com/confidential-computing/confidential-vm/docs)
- Version: v1

### `ConsolidatedExecutorSummary`

- Consolidated summary about executors used by the application.
- Version: v1

### `DataprocMetricConfig`

- Metric config.
- Version: v1

### `DiagnoseClusterRequest`

- A request to collect cluster diagnostic information.
- Version: v1

### `DiagnoseClusterResults`

- The location of diagnostic output.
- Version: v1

### `DiskConfig`

- Specifies the config of boot disk and attached disk options for a group of VM instances.
- Version: v1

### `DriverSchedulingConfig`

- Driver scheduling configuration.
- Version: v1

### `Empty`

- A generic empty message that you can re-use to avoid defining duplicated empty messages in your APIs. A typical example is to use it as the request or the response type of an API method. For instance: service Foo { rpc Bar(google.protobuf.Empty) returns (google.protobuf.Empty); }
- Version: v1
- Fields: none in the Discovery document (REST JSON form: `{}`)

### `EncryptionConfig`

- Encryption settings for the cluster.
- Version: v1

### `EndpointConfig`

- Endpoint config for this cluster
- Version: v1

### `EnvironmentConfig`

- Environment configuration for a workload.
- Version: v1

### `ExecutionConfig`

- Execution configuration for a workload.
- Version: v1

### `ExecutorMetrics`

- Version: v1

### `ExecutorMetricsDistributions`

- Version: v1

### `ExecutorPeakMetricsDistributions`

- Version: v1

### `ExecutorResourceRequest`

- Resources used per executor used by the application.
- Version: v1

### `ExecutorStageSummary`

- Executor resources consumed by a stage.
- Version: v1

### `ExecutorSummary`

- Details about executors used by the application.
- Version: v1

### `Expr`

- Represents a textual expression in the Common Expression Language (CEL) syntax. CEL is a C-like expression language. The syntax and semantics of CEL are documented at https://github.com/google/cel-spec.Example (Comparison): title: "Summary size limit" description: "Determines if a summary is less than 100 chars" expression: "document.summary.size() < 100" Example (Equality): title: "Requestor is owner" description: "Determines if requestor is the document owner" expression: "document.owner == request.auth.claims.email" Example (Logic): title: "Public documents" description: "Determine whether the document should be publicly visible" expression: "document.type != 'private' && document.type != 'internal'" Example (Data Manipulation): title: "Notification string" description: "Create a notification string with a timestamp." expression: "'New message received at ' + string(document.create_time)" The exact variables and functions that may be referenced within an expression are determined by the service that evaluates it. See the service documentation for additional information.
- Version: v1

### `FallbackReason`

- Native SQL Execution Data
- Version: v1

### `FieldVisibility`

- Visibility rules for individual tool parameters (fields). This allows producers to hide specific fields in tools/list and tools/call.
- Version: v1

### `FlexibleInstanceGroupConfig`

- The configuration for High Obtainability (HO) flexible instance groups. Flexible instance group configs serve as the single source of truth for desired state.
- Version: v1

### `FlinkJob`

- A Dataproc job for running Apache Flink applications on YARN.
- Version: v1

### `GceClusterConfig`

- Common config settings for resources of Compute Engine cluster instances, applicable to all instances in the cluster.
- Version: v1

### `GetIamPolicyRequest`

- Request message for GetIamPolicy method.
- Version: v1

### `GetPolicyOptions`

- Encapsulates settings provided to GetIamPolicy.
- Version: v1

### `GkeClusterConfig`

- The cluster's GKE config.
- Version: v1

### `GkeNodeConfig`

- Parameters that describe cluster nodes.
- Version: v1

### `GkeNodePoolAcceleratorConfig`

- A GkeNodeConfigAcceleratorConfig represents a Hardware Accelerator request for a node pool.
- Version: v1

### `GkeNodePoolAutoscalingConfig`

- GkeNodePoolAutoscaling contains information the cluster autoscaler needs to adjust the size of the node pool to the current cluster usage.
- Version: v1

### `GkeNodePoolConfig`

- The configuration of a GKE node pool used by a Dataproc-on-GKE cluster (https://cloud.google.com/dataproc/docs/concepts/jobs/dataproc-gke#create-a-dataproc-on-gke-cluster).
- Version: v1

### `GkeNodePoolTarget`

- GKE node pools that Dataproc workloads run on.
- Version: v1

### `GoogleCloudDataprocV1WorkflowTemplateEncryptionConfig`

- Encryption settings for encrypting workflow template job arguments.
- Version: v1

### `HadoopJob`

- A Dataproc job for running Apache Hadoop MapReduce (https://hadoop.apache.org/docs/current/hadoop-mapreduce-client/hadoop-mapreduce-client-core/MapReduceTutorial.html) jobs on Apache Hadoop YARN (https://hadoop.apache.org/docs/r2.7.1/hadoop-yarn/hadoop-yarn-site/YARN.html).
- Version: v1

### `HiveJob`

- A Dataproc job for running Apache Hive (https://hive.apache.org/) queries on YARN.
- Version: v1

### `IdentityConfig`

- Identity related configuration, including service account based secure multi-tenancy user mappings.
- Version: v1

### `InjectCredentialsRequest`

- A request to inject credentials into a cluster.
- Version: v1

### `InputMetrics`

- Metrics about the input data read by the task.
- Version: v1

### `InputQuantileMetrics`

- Version: v1

### `InstanceFlexibilityPolicy`

- Instance flexibility Policy allowing a mixture of VM shapes and provisioning models.
- Version: v1

### `InstanceGroupAutoscalingPolicyConfig`

- Configuration for the size bounds of an instance group, including its proportional size to other groups.
- Version: v1

### `InstanceGroupConfig`

- The config settings for Compute Engine resources in an instance group, such as a master or worker group.
- Version: v1

### `InstanceReference`

- A reference to a Compute Engine instance.
- Version: v1

### `InstanceSelection`

- Defines machines types and a rank to which the machines types belong.
- Version: v1

### `InstanceSelectionResult`

- Defines a mapping from machine types to the number of VMs that are created with each machine type.
- Version: v1

### `InstantiateWorkflowTemplateRequest`

- A request to instantiate a workflow template.
- Version: v1

### `Interval`

- Represents a time interval, encoded as a Timestamp start (inclusive) and a Timestamp end (exclusive).The start must be less than or equal to the end. When the start equals the end, the interval is empty (matches no time). When both start and end are unspecified, the interval matches any time.
- Version: v1

### `Job`

- A Dataproc job resource.
- Version: v1

### `JobData`

- Data corresponding to a spark job.
- Version: v1

### `JobMetadata`

- Job Operation metadata.
- Version: v1

### `JobPlacement`

- Dataproc job config.
- Version: v1

### `JobReference`

- Encapsulates the full scoping used to reference a job.
- Version: v1

### `JobScheduling`

- Job scheduling options.
- Version: v1

### `JobStatus`

- Dataproc job status.
- Version: v1

### `JobsSummary`

- Data related to Jobs page summary
- Version: v1

### `JupyterConfig`

- Jupyter configuration for an interactive session.
- Version: v1

### `KerberosConfig`

- Specifies Kerberos related configuration.
- Version: v1

### `KubernetesClusterConfig`

- The configuration for running the Dataproc cluster on Kubernetes.
- Version: v1

### `KubernetesSoftwareConfig`

- The software configuration for this Dataproc cluster running on Kubernetes.
- Version: v1

### `LifecycleConfig`

- Specifies the cluster auto-delete schedule configuration.
- Version: v1

### `ListAutoscalingPoliciesResponse`

- A response to a request to list autoscaling policies in a project.
- Version: v1

### `ListBatchesResponse`

- A list of batch workloads.
- Version: v1

### `ListClustersResponse`

- The list of all clusters in a project.
- Version: v1

### `ListJobsResponse`

- A list of jobs in a project.
- Version: v1

### `ListOperationsResponse`

- The response message for Operations.ListOperations.
- Version: v1

### `ListSessionTemplatesResponse`

- A list of session templates.
- Version: v1

### `ListSessionsResponse`

- A list of interactive sessions.
- Version: v1

### `ListWorkflowTemplatesResponse`

- A response to a request to list workflow templates in a project.
- Version: v1

### `LoggingConfig`

- The runtime logging config of the job.
- Version: v1

### `ManagedCluster`

- Cluster that is managed by the workflow.
- Version: v1

### `ManagedGroupConfig`

- Specifies the resources used to actively manage an instance group.
- Version: v1

### `McpToolVisibility`

- Profile describing the visibility restriction of an MCP tool. Key: "google.com/tool.profiles/visibility.restriction"
- Version: v1

### `MemoryMetrics`

- Version: v1

### `MetastoreConfig`

- Specifies a Metastore configuration.
- Version: v1

### `Metric`

- A custom metric.
- Version: v1

### `MultiZoneConfig`

- Configuration for multi-zonal clusters that can create instances across multiple Zones within the Region.
- Version: v1

### `NamespacedGkeDeploymentTarget`

- Deprecated. Used only for the deprecated beta. A full, namespace-isolated deployment target for an existing GKE cluster.
- Version: v1

### `NativeBuildInfoUiData`

- Version: v1

### `NativeSqlExecutionUiData`

- Native SQL Execution Data
- Version: v1

### `NodeGroup`

- Node Group. The NodeGroup resource is not related to the NodeGroupAffinity resource.
- Version: v1

### `NodeGroupAffinity`

- Node Group Affinity for clusters using sole-tenant node groups. The NodeGroupAffinity resource is not related to the NodeGroup resource.
- Version: v1

### `NodeGroupOperationMetadata`

- Metadata describing the node group operation.
- Version: v1

### Shape of `AcceleratorConfig`

Generated from the Discovery schema (not in the official docs); values show each field type:

```json
{
  "acceleratorCount": "integer (int32)",
  "acceleratorTypeUri": "string"
}
```

### Example `AcceleratorConfig` value

Generated from the field types (not in the official docs): a JSON value that matches the table, with empty strings, `0` (`1` where the description allows only positive values), `false`, empty arrays and objects (a nested object is left empty, so its required fields are not shown), and for an enum its first value other than `*_UNSPECIFIED` and deprecated values. int64 values are JSON strings, as in the Discovery `format`. It shows the JSON shape only; it is not a request to send as is (fill in the values the method needs, and omit output-only fields in requests).

```json
{
  "acceleratorCount": 0,
  "acceleratorTypeUri": ""
}
```

## Options / Props

### `AcceleratorConfig` fields

| Field | Type | Description |
|---|---|---|
| `acceleratorCount` | integer (int32) | The number of the accelerator cards of this type exposed to this instance. |
| `acceleratorTypeUri` | string | Full URL, partial URI, or short name of the accelerator type resource to expose to this instance. See Compute Engine AcceleratorTypes (https://cloud.google.com/compute/docs/reference/v1/acceleratorTypes).Examples: https://www.googleapis.com/compute/v1/projects/\[project_id\]/zones/\[zone\]/acceleratorTypes/nvidia-tesla-t4 projects/\[project_id\]/zones/\[zone\]/acceleratorTypes/nvidia-tesla-t4 nvidia-tesla-t4Auto Zone Exception: If you are using Auto Zone Placement (https://cloud.google.com/dataproc/docs/concepts/configuring-clusters/auto-zone#using_auto_zone_placement), you must use the short name of the accelerator type resource, for example, nvidia-tesla-t4. |

### `AccessSessionSparkApplicationEnvironmentInfoResponse` fields

| Field | Type | Description |
|---|---|---|
| `applicationEnvironmentInfo` | ApplicationEnvironmentInfo | Details about the Environment that the application is running in. |

### `AccessSessionSparkApplicationJobResponse` fields

| Field | Type | Description |
|---|---|---|
| `jobData` | JobData | Output only. Data corresponding to a spark job. |

### `AccessSessionSparkApplicationNativeBuildInfoResponse` fields

| Field | Type | Description |
|---|---|---|
| `executionData` | NativeBuildInfoUiData | Native SQL Execution Data |

### `AccessSessionSparkApplicationNativeSqlQueryResponse` fields

| Field | Type | Description |
|---|---|---|
| `executionData` | NativeSqlExecutionUiData | Native SQL Execution Data |

### `AccessSessionSparkApplicationResponse` fields

| Field | Type | Description |
|---|---|---|
| `application` | ApplicationInfo | Output only. High level information corresponding to an application. |

### `AccessSessionSparkApplicationSqlQueryResponse` fields

| Field | Type | Description |
|---|---|---|
| `executionData` | SqlExecutionUiData | SQL Execution Data |

### `AccessSessionSparkApplicationSqlSparkPlanGraphResponse` fields

| Field | Type | Description |
|---|---|---|
| `sparkPlanGraph` | SparkPlanGraph | SparkPlanGraph for a Spark Application execution. |

### `AccessSessionSparkApplicationStageAttemptResponse` fields

| Field | Type | Description |
|---|---|---|
| `stageData` | StageData | Output only. Data corresponding to a stage. |

### `AccessSessionSparkApplicationStageRddOperationGraphResponse` fields

| Field | Type | Description |
|---|---|---|
| `rddOperationGraph` | RddOperationGraph | RDD operation graph for a Spark Application Stage. |

### `AccessSparkApplicationEnvironmentInfoResponse` fields

| Field | Type | Description |
|---|---|---|
| `applicationEnvironmentInfo` | ApplicationEnvironmentInfo | Details about the Environment that the application is running in. |

### `AccessSparkApplicationJobResponse` fields

| Field | Type | Description |
|---|---|---|
| `jobData` | JobData | Output only. Data corresponding to a spark job. |

### `AccessSparkApplicationNativeBuildInfoResponse` fields

| Field | Type | Description |
|---|---|---|
| `buildInfo` | NativeBuildInfoUiData | Native Build Info Data |

### `AccessSparkApplicationNativeSqlQueryResponse` fields

| Field | Type | Description |
|---|---|---|
| `executionData` | NativeSqlExecutionUiData | Native SQL Execution Data |

### `AccessSparkApplicationResponse` fields

| Field | Type | Description |
|---|---|---|
| `application` | ApplicationInfo | Output only. High level information corresponding to an application. |

### `AccessSparkApplicationSqlQueryResponse` fields

| Field | Type | Description |
|---|---|---|
| `executionData` | SqlExecutionUiData | SQL Execution Data |

### `AccessSparkApplicationSqlSparkPlanGraphResponse` fields

| Field | Type | Description |
|---|---|---|
| `sparkPlanGraph` | SparkPlanGraph | SparkPlanGraph for a Spark Application execution. |

### `AccessSparkApplicationStageAttemptResponse` fields

| Field | Type | Description |
|---|---|---|
| `stageData` | StageData | Output only. Data corresponding to a stage. |

### `AccessSparkApplicationStageRddOperationGraphResponse` fields

| Field | Type | Description |
|---|---|---|
| `rddOperationGraph` | RddOperationGraph | RDD operation graph for a Spark Application Stage. |

### `AccumulableInfo` fields

| Field | Type | Description |
|---|---|---|
| `accumullableInfoId` | string (int64) | — |
| `name` | string | — |
| `update` | string | — |
| `value` | string | — |

### `AnalyzeBatchRequest` fields

| Field | Type | Description |
|---|---|---|
| `requestId` | string | Optional. A unique ID used to identify the request. If the service receives two AnalyzeBatchRequest ((internal link))s with the same request_id, the second request is ignored and the Operation that corresponds to the first request created and stored in the backend is returned.Recommendation: Set this value to a UUID (https://en.wikipedia.org/wiki/Universally_unique_identifier).The value must contain only letters (a-z, A-Z), numbers (0-9), underscores (\_), and hyphens (-). The maximum length is 40 characters. |
| `requestorId` | string | Optional. The requestor ID is used to identify if the request comes from a GCA investigation or the old Ask Gemini Experience. Deprecated (`deprecated: true` in the Discovery document; see Notes). |

### `AnalyzeOperationMetadata` fields

| Field | Type | Description |
|---|---|---|
| `analyzedWorkloadName` | string | Output only. name of the workload being analyzed. |
| `analyzedWorkloadType` | string enum | Output only. Type of the workload being analyzed. Values: `WORKLOAD_TYPE_UNSPECIFIED`, `BATCH`. |
| `analyzedWorkloadUuid` | string | Output only. unique identifier of the workload typically generated by control plane. E.g. batch uuid. |
| `createTime` | string (google-datetime) | Output only. The time when the operation was created. |
| `description` | string | Output only. Short description of the operation. |
| `doneTime` | string (google-datetime) | Output only. The time when the operation finished. |
| `labels` | `map<string, string>` | Output only. Labels associated with the operation. |
| `warnings` | `array<string>` | Output only. Warnings encountered during operation execution. |

### `AppSummary` fields

| Field | Type | Description |
|---|---|---|
| `numCompletedJobs` | integer (int32) | — |
| `numCompletedStages` | integer (int32) | — |

### `ApplicationAttemptInfo` fields

| Field | Type | Description |
|---|---|---|
| `appSparkVersion` | string | — |
| `attemptId` | string | — |
| `completed` | boolean | — |
| `durationMillis` | string (int64) | — |
| `endTime` | string (google-datetime) | — |
| `eventLogPath` | string | Output only. The event log path for the application attempt. |
| `lastUpdated` | string (google-datetime) | — |
| `sparkUser` | string | — |
| `startTime` | string (google-datetime) | — |

### `ApplicationEnvironmentInfo` fields

| Field | Type | Description |
|---|---|---|
| `classpathEntries` | `map<string, string>` | — |
| `hadoopProperties` | `map<string, string>` | — |
| `metricsProperties` | `map<string, string>` | — |
| `resourceProfiles` | `array<ResourceProfileInfo>` | — |
| `runtime` | SparkRuntimeInfo | — |
| `sparkProperties` | `map<string, string>` | — |
| `systemProperties` | `map<string, string>` | — |

### `ApplicationInfo` fields

| Field | Type | Description |
|---|---|---|
| `applicationContextIngestionStatus` | string enum | — Values: `APPLICATION_CONTEXT_INGESTION_STATUS_UNSPECIFIED`, `APPLICATION_CONTEXT_INGESTION_STATUS_COMPLETED`. |
| `applicationId` | string | — |
| `attempts` | `array<ApplicationAttemptInfo>` | — |
| `coresGranted` | integer (int32) | — |
| `coresPerExecutor` | integer (int32) | — |
| `maxCores` | integer (int32) | — |
| `memoryPerExecutorMb` | integer (int32) | — |
| `name` | string | — |
| `quantileDataStatus` | string enum | — Values: `QUANTILE_DATA_STATUS_UNSPECIFIED`, `QUANTILE_DATA_STATUS_COMPLETED`, `QUANTILE_DATA_STATUS_FAILED`. |

### `AttachedDiskConfig` fields

| Field | Type | Description |
|---|---|---|
| `diskSizeGb` | integer (int32) | Optional. Disk size in GB. |
| `diskType` | string enum | Optional. Deprecated: Use type instead. Values: `DISK_TYPE_UNSPECIFIED`, `HYPERDISK_BALANCED`, `HYPERDISK_EXTREME`, `HYPERDISK_ML`, `HYPERDISK_THROUGHPUT`. |
| `provisionedIops` | string (int64) | Optional. Indicates how many IOPS to provision for the attached disk. This sets the number of I/O operations per second that the disk can handle. See https://cloud.google.com/compute/docs/disks/hyperdisks#hyperdisk-features |
| `provisionedThroughput` | string (int64) | Optional. Indicates how much throughput to provision for the attached disk. This sets the number of throughput mb per second that the disk can handle. See https://cloud.google.com/compute/docs/disks/hyperdisks#hyperdisk-features |
| `type` | string | Optional. Attached disk type. Currently only supports Hyperdisks. See https://cloud.google.com/compute/docs/disks/hyperdisks. Note: Hyperdisk Balanced High Availability is not supported.Allowed values are: hyperdisk-balanced hyperdisk-extreme hyperdisk-ml hyperdisk-throughput |

### `AttachmentOperationMetadata` fields

| Field | Type | Description |
|---|---|---|
| `attachment` | string | Output only. Name of the attachment for the operation. |
| `attachmentUuid` | string | Output only. Attachment UUID for the operation. |
| `createTime` | string (google-datetime) | Output only. The time when the operation was created. |
| `description` | string | Output only. Short description of the operation. |
| `doneTime` | string (google-datetime) | Output only. The time when the operation finished. |
| `labels` | `map<string, string>` | Output only. Labels associated with the operation. |
| `operationType` | string enum | Output only. The operation type. Values: `ATTACHMENT_OPERATION_TYPE_UNSPECIFIED`, `CREATE`, `UPDATE`, `DELETE`. |
| `warnings` | `array<string>` | Output only. Warnings encountered during operation execution. |

### `AuthenticationConfig` fields

| Field | Type | Description |
|---|---|---|
| `userWorkloadAuthenticationType` | string enum | Optional. Authentication type for the user workload running in containers. Values: `AUTHENTICATION_TYPE_UNSPECIFIED`, `SERVICE_ACCOUNT`, `END_USER_CREDENTIALS`. |

### `AutoscalingConfig` fields

| Field | Type | Description |
|---|---|---|
| `policyUri` | string | Optional. The autoscaling policy used by the cluster.Only resource names including projectid and location (region) are valid. Examples: https://www.googleapis.com/compute/v1/projects/\[project_id\]/locations/\[dataproc_region\]/autoscalingPolicies/\[policy_id\] projects/\[project_id\]/locations/\[dataproc_region\]/autoscalingPolicies/\[policy_id\]Note that the policy must be in the same project and region. |

### `AutoscalingPolicy` fields

| Field | Type | Description |
|---|---|---|
| `basicAlgorithm` | BasicAutoscalingAlgorithm | — |
| `clusterType` | string enum | Optional. The type of the clusters for which this autoscaling policy is to be configured. Values: `CLUSTER_TYPE_UNSPECIFIED`, `STANDARD`, `ZERO_SCALE`. |
| `id` | string | Required. The policy id.The id must contain only letters (a-z, A-Z), numbers (0-9), underscores (\_), and hyphens (-). Cannot begin or end with underscore or hyphen. Must consist of between 3 and 50 characters. |
| `labels` | `map<string, string>` | Optional. The labels to associate with this autoscaling policy. Label keys must contain 1 to 63 characters, and must conform to RFC 1035 (https://www.ietf.org/rfc/rfc1035.txt). Label values may be empty, but, if present, must contain 1 to 63 characters, and must conform to RFC 1035 (https://www.ietf.org/rfc/rfc1035.txt). No more than 32 labels can be associated with an autoscaling policy. |
| `name` | string | Output only. The "resource name" of the autoscaling policy, as described in https://cloud.google.com/apis/design/resource_names. For projects.regions.autoscalingPolicies, the resource name of the policy has the following format: projects/{project_id}/regions/{region}/autoscalingPolicies/{policy_id} For projects.locations.autoscalingPolicies, the resource name of the policy has the following format: projects/{project_id}/locations/{location}/autoscalingPolicies/{policy_id} |
| `secondaryWorkerConfig` | InstanceGroupAutoscalingPolicyConfig | Optional. Describes how the autoscaler will operate for secondary workers. |
| `workerConfig` | InstanceGroupAutoscalingPolicyConfig | Required. Describes how the autoscaler will operate for primary workers. |

### `AutotuningConfig` fields

| Field | Type | Description |
|---|---|---|
| `scenarios` | `array<string enum>` | Optional. Scenarios for which tunings are applied. Values: `SCENARIO_UNSPECIFIED`, `SCALING`, `BROADCAST_HASH_JOIN`, `MEMORY`, `NONE`, `AUTO`. |

### `AuxiliaryNodeGroup` fields

| Field | Type | Description |
|---|---|---|
| `nodeGroup` | NodeGroup | Required. Node group configuration. |
| `nodeGroupId` | string | Optional. A node group ID. Generated if not specified.The ID must contain only letters (a-z, A-Z), numbers (0-9), underscores (\_), and hyphens (-). Cannot begin or end with underscore or hyphen. Must consist of from 3 to 33 characters. |

### `AuxiliaryServicesConfig` fields

| Field | Type | Description |
|---|---|---|
| `metastoreConfig` | MetastoreConfig | Optional. The Hive Metastore configuration for this workload. |
| `sparkHistoryServerConfig` | SparkHistoryServerConfig | Optional. The Spark History Server configuration for the workload. |

### `BasicAutoscalingAlgorithm` fields

| Field | Type | Description |
|---|---|---|
| `cooldownPeriod` | string (google-duration) | Optional. Duration between scaling events. A scaling period starts after the update operation from the previous event has completed.Bounds: 2m, 1d. Default: 2m. |
| `sparkStandaloneConfig` | SparkStandaloneAutoscalingConfig | Optional. Spark Standalone autoscaling configuration |
| `yarnConfig` | BasicYarnAutoscalingConfig | Optional. YARN autoscaling configuration. |

### `BasicYarnAutoscalingConfig` fields

| Field | Type | Description |
|---|---|---|
| `gracefulDecommissionTimeout` | string (google-duration) | Required. Timeout for YARN graceful decommissioning of Node Managers. Specifies the duration to wait for jobs to complete before forcefully removing workers (and potentially interrupting jobs). Only applicable to downscaling operations.Bounds: 0s, 1d. |
| `scaleDownFactor` | number (double) | Required. Fraction of average YARN pending memory in the last cooldown period for which to remove workers. A scale-down factor of 1 will result in scaling down so that there is no available memory remaining after the update (more aggressive scaling). A scale-down factor of 0 disables removing workers, which can be beneficial for autoscaling a single job. See How autoscaling works (https://cloud.google.com/dataproc/docs/concepts/configuring-clusters/autoscaling#how_autoscaling_works) for more information.Bounds: 0.0, 1.0. |
| `scaleDownMinWorkerFraction` | number (double) | Optional. Minimum scale-down threshold as a fraction of total cluster size before scaling occurs. For example, in a 20-worker cluster, a threshold of 0.1 means the autoscaler must recommend at least a 2 worker scale-down for the cluster to scale. A threshold of 0 means the autoscaler will scale down on any recommended change.Bounds: 0.0, 1.0. Default: 0.0. |
| `scaleUpFactor` | number (double) | Required. Fraction of average YARN pending memory in the last cooldown period for which to add workers. A scale-up factor of 1.0 will result in scaling up so that there is no pending memory remaining after the update (more aggressive scaling). A scale-up factor closer to 0 will result in a smaller magnitude of scaling up (less aggressive scaling). See How autoscaling works (https://cloud.google.com/dataproc/docs/concepts/configuring-clusters/autoscaling#how_autoscaling_works) for more information.Bounds: 0.0, 1.0. |
| `scaleUpMinWorkerFraction` | number (double) | Optional. Minimum scale-up threshold as a fraction of total cluster size before scaling occurs. For example, in a 20-worker cluster, a threshold of 0.1 means the autoscaler must recommend at least a 2-worker scale-up for the cluster to scale. A threshold of 0 means the autoscaler will scale up on any recommended change.Bounds: 0.0, 1.0. Default: 0.0. |

### `Batch` fields

| Field | Type | Description |
|---|---|---|
| `createTime` | string (google-datetime) | Output only. The time when the batch was created. |
| `creator` | string | Output only. The email address of the user who created the batch. |
| `environmentConfig` | EnvironmentConfig | Optional. Environment configuration for the batch execution. |
| `labels` | `map<string, string>` | Optional. The labels to associate with this batch. Label keys must contain 1 to 63 characters, and must conform to RFC 1035 (https://www.ietf.org/rfc/rfc1035.txt). Label values may be empty, but, if present, must contain 1 to 63 characters, and must conform to RFC 1035 (https://www.ietf.org/rfc/rfc1035.txt). No more than 32 labels can be associated with a batch. |
| `name` | string | Output only. The resource name of the batch. |
| `operation` | string | Output only. The resource name of the operation associated with this batch. |
| `pysparkBatch` | PySparkBatch | Optional. PySpark batch config. |
| `pysparkNotebookBatch` | PySparkNotebookBatch | Optional. PySpark notebook batch config. |
| `runtimeConfig` | RuntimeConfig | Optional. Runtime configuration for the batch execution. |
| `runtimeInfo` | RuntimeInfo | Output only. Runtime information about batch execution. |
| `sparkBatch` | SparkBatch | Optional. Spark batch config. |
| `sparkRBatch` | SparkRBatch | Optional. SparkR batch config. |
| `sparkSqlBatch` | SparkSqlBatch | Optional. SparkSql batch config. |
| `state` | string enum | Output only. The state of the batch. Values: `STATE_UNSPECIFIED`, `PENDING`, `RUNNING`, `CANCELLING`, `CANCELLED`, `SUCCEEDED`, `FAILED`. |
| `stateHistory` | `array<StateHistory>` | Output only. Historical state information for the batch. |
| `stateMessage` | string | Output only. Batch state details, such as a failure description if the state is FAILED. |
| `stateTime` | string (google-datetime) | Output only. The time when the batch entered a current state. |
| `uuid` | string | Output only. A batch UUID (Unique Universal Identifier). The service generates this value when it creates the batch. |

### `BatchOperationMetadata` fields

| Field | Type | Description |
|---|---|---|
| `batch` | string | Name of the batch for the operation. |
| `batchUuid` | string | Batch UUID for the operation. |
| `createTime` | string (google-datetime) | The time when the operation was created. |
| `description` | string | Short description of the operation. |
| `doneTime` | string (google-datetime) | The time when the operation finished. |
| `labels` | `map<string, string>` | Labels associated with the operation. |
| `operationType` | string enum | The operation type. Values: `BATCH_OPERATION_TYPE_UNSPECIFIED`, `BATCH`. |
| `warnings` | `array<string>` | Warnings encountered during operation execution. |

### `Binding` fields

| Field | Type | Description |
|---|---|---|
| `condition` | Expr | The condition that is associated with this binding.If the condition evaluates to true, then this binding applies to the current request.If the condition evaluates to false, then this binding does not apply to the current request. However, a different role binding might grant the same role to one or more of the principals in this binding.To learn which resources support conditions in their IAM policies, see the IAM documentation (https://cloud.google.com/iam/help/conditions/resource-policies). |
| `members` | `array<string>` | Specifies the principals requesting access for a Google Cloud resource. members can have the following values: allUsers: A special identifier that represents anyone who is on the internet; with or without a Google account. allAuthenticatedUsers: A special identifier that represents anyone who is authenticated with a Google account or a service account. Does not include identities that come from external identity providers (IdPs) through identity federation. user:{emailid}: An email address that represents a specific Google account. For example, alice@example.com . serviceAccount:{emailid}: An email address that represents a Google service account. For example, my-other-app@appspot.gserviceaccount.com. serviceAccount:{projectid}.svc.id.goog\[{namespace}/{kubernetes-sa}\]: An identifier for a Kubernetes service account (https://cloud.google.com/kubernetes-engine/docs/how-to/kubernetes-service-accounts). For example, my-project.svc.id.goog\[my-namespace/my-kubernetes-sa\]. group:{emailid}: An email address that represents a Google group. For example, admins@example.com. domain:{domain}: The G Suite domain (primary) that represents all the users of that domain. For example, google.com or example.com. principal://iam.googleapis.com/locations/global/workforcePools/{pool_id}/subject/{subject_attribute_value}: A single identity in a workforce identity pool. principalSet://iam.googleapis.com/locations/global/workforcePools/{pool_id}/group/{group_id}: All workforce identities in a group. principalSet://iam.googleapis.com/locations/global/workforcePools/{pool_id}/attribute.{attribute_name}/{attribute_value}: All workforce identities with a specific attribute value. principalSet://iam.googleapis.com/locations/global/workforcePools/{pool_id}/\*: All identities in a workforce identity pool. principal://iam.googleapis.com/projects/{project_number}/locations/global/workloadIdentityPools/{pool_id}/subject/{subject_attribute_value}: A single identity in a workload identity pool. principalSet://iam.googleapis.com/projects/{project_number}/locations/global/workloadIdentityPools/{pool_id}/group/{group_id}: A workload identity pool group. principalSet://iam.googleapis.com/projects/{project_number}/locations/global/workloadIdentityPools/{pool_id}/attribute.{attribute_name}/{attribute_value}: All identities in a workload identity pool with a certain attribute. principalSet://iam.googleapis.com/projects/{project_number}/locations/global/workloadIdentityPools/{pool_id}/\*: All identities in a workload identity pool. deleted:user:{emailid}?uid={uniqueid}: An email address (plus unique identifier) representing a user that has been recently deleted. For example, alice@example.com?uid=123456789012345678901. If the user is recovered, this value reverts to user:{emailid} and the recovered user retains the role in the binding. deleted:serviceAccount:{emailid}?uid={uniqueid}: An email address (plus unique identifier) representing a service account that has been recently deleted. For example, my-other-app@appspot.gserviceaccount.com?uid=123456789012345678901. If the service account is undeleted, this value reverts to serviceAccount:{emailid} and the undeleted service account retains the role in the binding. deleted:group:{emailid}?uid={uniqueid}: An email address (plus unique identifier) representing a Google group that has been recently deleted. For example, admins@example.com?uid=123456789012345678901. If the group is recovered, this value reverts to group:{emailid} and the recovered group retains the role in the binding. deleted:principal://iam.googleapis.com/locations/global/workforcePools/{pool_id}/subject/{subject_attribute_value}: Deleted single identity in a workforce identity pool. For example, deleted:principal://iam.googleapis.com/locations/global/workforcePools/my-pool-id/subject/my-subject-attribute-value. |
| `role` | string | Role that is assigned to the list of members, or principals. For example, roles/viewer, roles/editor, or roles/owner.For an overview of the IAM roles and permissions, see the IAM documentation (https://cloud.google.com/iam/docs/roles-overview). For a list of the available pre-defined roles, see here (https://cloud.google.com/iam/docs/understanding-roles). |

### `BuildInfo` fields

| Field | Type | Description |
|---|---|---|
| `buildKey` | string | Optional. Build key. |
| `buildValue` | string | Optional. Build value. |

### `Cluster` fields

| Field | Type | Description |
|---|---|---|
| `clusterName` | string | Required. The cluster name, which must be unique within a project. The name must start with a lowercase letter, and can contain up to 51 lowercase letters, numbers, and hyphens. It cannot end with a hyphen. The name of a deleted cluster can be reused. |
| `clusterUuid` | string | Output only. A cluster UUID (Unique Universal Identifier). The service generates this value when it creates the cluster. |
| `config` | ClusterConfig | Optional. The cluster config for a cluster of Compute Engine Instances. Note that the service may set default values, and values may change when clusters are updated.Exactly one of ClusterConfig or VirtualClusterConfig must be specified. |
| `labels` | `map<string, string>` | Optional. The labels to associate with this cluster. Label keys must contain 1 to 63 characters, and must conform to RFC 1035 (https://www.ietf.org/rfc/rfc1035.txt). Label values may be empty, but, if present, must contain 1 to 63 characters, and must conform to RFC 1035 (https://www.ietf.org/rfc/rfc1035.txt). No more than 32 labels can be associated with a cluster. |
| `metrics` | ClusterMetrics | Output only. Contains cluster daemon metrics such as HDFS and YARN stats.Beta Feature: This report is available for testing purposes only. It may be changed before final release. |
| `projectId` | string | Required. The Google Cloud Platform project ID that the cluster belongs to. |
| `status` | ClusterStatus | Output only. Cluster status. |
| `statusHistory` | `array<ClusterStatus>` | Output only. The previous cluster status. |
| `virtualClusterConfig` | VirtualClusterConfig | Optional. The virtual cluster config is used when creating a cluster that does not directly control the underlying compute resources, for example, when creating a GKE cluster (https://cloud.google.com/dataproc/docs/guides/dpgke/dataproc-gke-overview). the service may set default values, and values may change when clusters are updated. Exactly one of config or virtual_cluster_config must be specified. |

### `ClusterConfig` fields

| Field | Type | Description |
|---|---|---|
| `autoscalingConfig` | AutoscalingConfig | Optional. Autoscaling config for the policy associated with the cluster. Cluster does not autoscale if this field is unset. |
| `auxiliaryNodeGroups` | `array<AuxiliaryNodeGroup>` | Optional. The node group settings. |
| `clusterTier` | string enum | Optional. The cluster tier. Values: `CLUSTER_TIER_UNSPECIFIED`, `CLUSTER_TIER_STANDARD`, `CLUSTER_TIER_PREMIUM`. |
| `clusterType` | string enum | Optional. The type of the cluster. Values: `CLUSTER_TYPE_UNSPECIFIED`, `STANDARD`, `SINGLE_NODE`, `ZERO_SCALE`. |
| `configBucket` | string | Optional. A Cloud Storage bucket used to stage job dependencies, config files, and job driver console output. If you do not specify a staging bucket, the service will determine a Cloud Storage location (US, ASIA, or EU) for your cluster's staging bucket according to the Compute Engine zone where your cluster is deployed, and then create and manage this project-level, per-location bucket (see staging and temp buckets (https://cloud.google.com/dataproc/docs/concepts/configuring-clusters/staging-bucket)). This field requires a Cloud Storage bucket name, not a gs://... URI to a Cloud Storage bucket. |
| `dataprocMetricConfig` | DataprocMetricConfig | Optional. The config for metrics. |
| `diagnosticBucket` | string | Optional. A Cloud Storage bucket used to collect checkpoint diagnostic data (https://cloud.google.com/dataproc/docs/support/diagnose-clusters#checkpoint_diagnostic_data). If you do not specify a diagnostic bucket, The service will use the temp bucket to collect the checkpoint diagnostic data. This field requires a Cloud Storage bucket name, not a gs://... URI to a Cloud Storage bucket. |
| `encryptionConfig` | EncryptionConfig | Optional. Encryption settings for the cluster. |
| `endpointConfig` | EndpointConfig | Optional. Port/endpoint configuration for this cluster |
| `engine` | string enum | Optional. The cluster engine. Values: `ENGINE_UNSPECIFIED`, `DEFAULT`, `LIGHTNING`. |
| `gceClusterConfig` | GceClusterConfig | Optional. The shared Compute Engine config settings for all instances in a cluster. |
| `gkeClusterConfig` | GkeClusterConfig | Optional. BETA. The Kubernetes Engine config for clusters deployed to Kubernetes. These config settings are mutually exclusive with Compute Engine-based options, such as gce_cluster_config, master_config, worker_config, secondary_worker_config, and autoscaling_config. Deprecated (`deprecated: true` in the Discovery document; see Notes). |
| `initializationActions` | `array<NodeInitializationAction>` | Optional. Commands to execute on each node after config is completed. By default, executables are run on master and all worker nodes. You can test a node's role metadata to run an executable on a master or worker node, as shown below using curl (you can also use wget): ROLE=$(curl -H Metadata-Flavor:Google http://metadata/computeMetadata/v1/instance/attributes/dataproc-role) if \[\[ "${ROLE}" == 'Master' \]\]; then ... master specific actions ... else ... worker specific actions ... fi |
| `lifecycleConfig` | LifecycleConfig | Optional. Lifecycle setting for the cluster. |
| `masterConfig` | InstanceGroupConfig | Optional. The Compute Engine config settings for the cluster's master instance. |
| `masterFlexibleConfig` | FlexibleInstanceGroupConfig | Optional. The High Obtainability (HO) config settings for the cluster's master instances.In High Obtainability (HO) mode, flexible configs are the single source of truth for desired cluster configuration across node groups: \* For single-node clusters: master_flexible_config must be specified, and no worker configs should be set. \* For multi-node (standard) clusters: both master_flexible_config and worker_flexible_config must be specified. Mixing standard and flexible configs across node groups is not allowed.Only one of master_config or master_flexible_config can be set. |
| `metastoreConfig` | MetastoreConfig | Optional. Metastore configuration. |
| `schedulingConfig` | SchedulingConfig | Optional. Config for scheduling the resources to be allocated when available. |
| `secondaryWorkerConfig` | InstanceGroupConfig | Optional. The Compute Engine config settings for a cluster's secondary worker instances |
| `secondaryWorkerFlexibleConfig` | FlexibleInstanceGroupConfig | Optional. The High Obtainability (HO) config settings for a cluster's secondary worker instances.In High Obtainability (HO) mode, flexible configs are the single source of truth for desired cluster configuration. num_instances represents the desired capacity of the secondary worker group and is mutable via cluster updates and autoscaling.Only one of secondary_worker_config or secondary_worker_flexible_config can be set.In High Obtainability (HO) mode, secondary workers are optional. If secondary workers are used in an HO cluster, they must be configured using secondary_worker_flexible_config (not secondary_worker_config). |
| `securityConfig` | SecurityConfig | Optional. Security settings for the cluster. |
| `softwareConfig` | SoftwareConfig | Optional. The config settings for cluster software. |
| `tempBucket` | string | Optional. A Cloud Storage bucket used to store ephemeral cluster and jobs data, such as Spark and MapReduce history files. If you do not specify a temp bucket, the service will determine a Cloud Storage location (US, ASIA, or EU) for your cluster's temp bucket according to the Compute Engine zone where your cluster is deployed, and then create and manage this project-level, per-location bucket. The default bucket has a TTL of 90 days, but you can use any TTL (or none) if you specify a bucket (see staging and temp buckets (https://cloud.google.com/dataproc/docs/concepts/configuring-clusters/staging-bucket)). This field requires a Cloud Storage bucket name, not a gs://... URI to a Cloud Storage bucket. |
| `workerConfig` | InstanceGroupConfig | Optional. The Compute Engine config settings for the cluster's worker instances. |
| `workerFlexibleConfig` | FlexibleInstanceGroupConfig | Optional. The High Obtainability (HO) config settings for the cluster's worker instances.In High Obtainability (HO) mode, flexible configs are the single source of truth for desired cluster configuration. num_instances represents the desired capacity of the worker group and is mutable via cluster updates and autoscaling.Only one of worker_config or worker_flexible_config can be set.In High Obtainability (HO) mode, for multi-node (standard) clusters, both master_flexible_config and worker_flexible_config must be specified. Mixing standard and flexible configs across node groups is not allowed. Single-node clusters do not specify worker configs. |

### `ClusterMetrics` fields

| Field | Type | Description |
|---|---|---|
| `hdfsMetrics` | `map<string, string (int64)>` | The HDFS metrics. |
| `yarnMetrics` | `map<string, string (int64)>` | YARN metrics. |

### `ClusterOperation` fields

| Field | Type | Description |
|---|---|---|
| `done` | boolean | Output only. Indicates the operation is done. |
| `error` | string | Output only. Error, if operation failed. |
| `operationId` | string | Output only. The id of the cluster operation. |

### `ClusterOperationMetadata` fields

| Field | Type | Description |
|---|---|---|
| `childOperationIds` | `array<string>` | Output only. Child operation ids |
| `clusterName` | string | Output only. Name of the cluster for the operation. |
| `clusterUuid` | string | Output only. Cluster UUID for the operation. |
| `description` | string | Output only. Short description of operation. |
| `labels` | `map<string, string>` | Output only. Labels associated with the operation |
| `operationType` | string | Output only. The operation type. |
| `status` | ClusterOperationStatus | Output only. Current operation status. |
| `statusHistory` | `array<ClusterOperationStatus>` | Output only. The previous operation status. |
| `warnings` | `array<string>` | Output only. Errors encountered during operation execution. |

### `ClusterOperationStatus` fields

| Field | Type | Description |
|---|---|---|
| `details` | string | Output only. A message containing any operation metadata details. |
| `innerState` | string | Output only. A message containing the detailed operation state. |
| `state` | string enum | Output only. A message containing the operation state. Values: `UNKNOWN`, `PENDING`, `RUNNING`, `DONE`. |
| `stateStartTime` | string (google-datetime) | Output only. The time this state was entered. |

### `ClusterSelector` fields

| Field | Type | Description |
|---|---|---|
| `clusterLabels` | `map<string, string>` | Required. The cluster labels. Cluster must have all labels to match. |
| `zone` | string | Optional. The zone where workflow process executes. This parameter does not affect the selection of the cluster.If unspecified, the zone of the first cluster matching the selector is used. |

### `ClusterStatus` fields

| Field | Type | Description |
|---|---|---|
| `detail` | string | Optional. Details of cluster's state. |
| `state` | string enum | Output only. The cluster's state. Values: `UNKNOWN`, `CREATING`, `RUNNING`, `ERROR`, `ERROR_DUE_TO_UPDATE`, `DELETING`, `UPDATING`, `STOPPING`, `STOPPED`, `STARTING`, `REPAIRING`, `SCHEDULED`. |
| `stateStartTime` | string (google-datetime) | Output only. Time when this state was entered (see JSON representation of Timestamp (https://developers.google.com/protocol-buffers/docs/proto3#json)). |
| `substate` | string enum | Output only. Additional state information that includes status reported by the agent. Values: `UNSPECIFIED`, `UNHEALTHY`, `STALE_STATUS`. |

### `ClusterToRepair` fields

| Field | Type | Description |
|---|---|---|
| `clusterRepairAction` | string enum | Required. Repair action to take on the cluster resource. Values: `CLUSTER_REPAIR_ACTION_UNSPECIFIED`, `REPAIR_ERROR_DUE_TO_UPDATE_CLUSTER`. |

### `CohortInfo` fields

| Field | Type | Description |
|---|---|---|
| `cohort` | string | Output only. Final cohort that was used to tune the workload. |
| `cohortSource` | string enum | Output only. Source of the cohort. Values: `COHORT_SOURCE_UNSPECIFIED`, `USER_PROVIDED`, `AIRFLOW`. |

### `ComputeTuningConfigResponse` fields

| Field | Type | Description |
|---|---|---|
| `recommendedProperties` | `map<string, string>` | Recommended Spark properties for the query (e.g., {"spark.sql.shuffle.partitions": "500"}). |

### `ConfidentialInstanceConfig` fields

| Field | Type | Description |
|---|---|---|
| `confidentialInstanceType` | string enum | Optional. Defines the type of Confidential Compute technology to use. Values: `CONFIDENTIAL_INSTANCE_TYPE_UNSPECIFIED`, `SEV`, `SEV_SNP`, `TDX`. |
| `enableConfidentialCompute` | boolean | Optional. Deprecated: Use 'confidential_instance_type' instead. Defines whether the instance should have confidential compute enabled. REST JSON field name of the replacement (a separate field with its own type; see its row): `confidentialInstanceType` (`confidential_instance_type` in the description). |

### `ConsolidatedExecutorSummary` fields

| Field | Type | Description |
|---|---|---|
| `activeTasks` | integer (int32) | — |
| `completedTasks` | integer (int32) | — |
| `count` | integer (int32) | — |
| `diskUsed` | string (int64) | — |
| `failedTasks` | integer (int32) | — |
| `isExcluded` | integer (int32) | — |
| `maxMemory` | string (int64) | — |
| `memoryMetrics` | MemoryMetrics | — |
| `memoryUsed` | string (int64) | — |
| `rddBlocks` | integer (int32) | — |
| `totalCores` | integer (int32) | — |
| `totalDurationMillis` | string (int64) | — |
| `totalGcTimeMillis` | string (int64) | — |
| `totalInputBytes` | string (int64) | — |
| `totalShuffleRead` | string (int64) | — |
| `totalShuffleWrite` | string (int64) | — |
| `totalTasks` | integer (int32) | — |

### `DataprocMetricConfig` fields

| Field | Type | Description |
|---|---|---|
| `metrics` | `array<Metric>` | Required. Metrics sources to enable. |

### `DiagnoseClusterRequest` fields

| Field | Type | Description |
|---|---|---|
| `diagnosisInterval` | Interval | Optional. Time interval in which diagnosis should be carried out on the cluster. |
| `job` | string | Optional. DEPRECATED Specifies the job on which diagnosis is to be performed. Format: projects/{project}/regions/{region}/jobs/{job} |
| `jobs` | `array<string>` | Optional. Specifies a list of jobs on which diagnosis is to be performed. Format: projects/{project}/regions/{region}/jobs/{job} |
| `tarballAccess` | string enum | Optional. (Optional) The access type to the diagnostic tarball. If not specified, falls back to default access of the bucket Values: `TARBALL_ACCESS_UNSPECIFIED`, `GOOGLE_CLOUD_SUPPORT`, `GOOGLE_DATAPROC_DIAGNOSE`. |
| `tarballGcsDir` | string | Optional. (Optional) The output Cloud Storage directory for the diagnostic tarball. If not specified, a task-specific directory in the cluster's staging bucket will be used. |
| `yarnApplicationId` | string | Optional. DEPRECATED Specifies the yarn application on which diagnosis is to be performed. |
| `yarnApplicationIds` | `array<string>` | Optional. Specifies a list of yarn applications on which diagnosis is to be performed. |

### `DiagnoseClusterResults` fields

| Field | Type | Description |
|---|---|---|
| `outputUri` | string | Output only. The Cloud Storage URI of the diagnostic output. The output report is a plain text file with a summary of collected diagnostics. |

### `DiskConfig` fields

| Field | Type | Description |
|---|---|---|
| `attachedDiskConfigs` | `array<AttachedDiskConfig>` | Optional. A list of attached disk configs for a group of VM instances. |
| `bootDiskProvisionedIops` | string (int64) | Optional. Indicates how many IOPS to provision for the disk. This sets the number of I/O operations per second that the disk can handle. This field is supported only if boot_disk_type is hyperdisk-balanced. |
| `bootDiskProvisionedThroughput` | string (int64) | Optional. Indicates how much throughput to provision for the disk. This sets the number of throughput mb per second that the disk can handle. Values must be greater than or equal to 1. This field is supported only if boot_disk_type is hyperdisk-balanced. |
| `bootDiskSizeGb` | integer (int32) | Optional. Size in GB of the boot disk (default is 500GB). |
| `bootDiskType` | string | Optional. Type of the boot disk (default is pd-standard). Valid values: pd-balanced (Persistent Disk Balanced Solid State Drive), pd-ssd (Persistent Disk Solid State Drive), or pd-standard (Persistent Disk Hard Disk Drive). See Disk types (https://cloud.google.com/compute/docs/disks#disk-types). |
| `localSsdInterface` | string | Optional. Interface type of local SSDs (default is scsi). Valid values: scsi (Small Computer System Interface), nvme (Non-Volatile Memory Express). See local SSD performance (https://cloud.google.com/compute/docs/disks/local-ssd#performance). |
| `numLocalSsds` | integer (int32) | Optional. Number of attached SSDs, from 0 to 8 (default is 0). If SSDs are not attached, the boot disk is used to store runtime logs and HDFS (https://hadoop.apache.org/docs/r1.2.1/hdfs_user_guide.html) data. If one or more SSDs are attached, this runtime bulk data is spread across them, and the boot disk contains only basic config and installed binaries.Note: Local SSD options may vary by machine type and number of vCPUs selected. |

### `DriverSchedulingConfig` fields

| Field | Type | Description |
|---|---|---|
| `memoryMb` | integer (int32) | Required. The amount of memory in MB the driver is requesting. |
| `vcores` | integer (int32) | Required. The number of vCPUs the driver is requesting. |

### `EncryptionConfig` fields

| Field | Type | Description |
|---|---|---|
| `gcePdKmsKeyName` | string | Optional. The Cloud KMS key resource name to use for persistent disk encryption for all instances in the cluster. See Use CMEK with cluster data (https://cloud.google.com/dataproc/docs/concepts/configuring-clusters/customer-managed-encryption#use_cmek_with_cluster_data) for more information. |
| `kmsKey` | string | Optional. The Cloud KMS key resource name to use for cluster persistent disk and job argument encryption. See Use CMEK with cluster data (https://cloud.google.com/dataproc/docs/concepts/configuring-clusters/customer-managed-encryption#use_cmek_with_cluster_data) for more information.When this key resource name is provided, the following job arguments of the following job types submitted to the cluster are encrypted using CMEK: FlinkJob args (https://cloud.google.com/dataproc/docs/reference/rest/v1/FlinkJob) HadoopJob args (https://cloud.google.com/dataproc/docs/reference/rest/v1/HadoopJob) SparkJob args (https://cloud.google.com/dataproc/docs/reference/rest/v1/SparkJob) SparkRJob args (https://cloud.google.com/dataproc/docs/reference/rest/v1/SparkRJob) PySparkJob args (https://cloud.google.com/dataproc/docs/reference/rest/v1/PySparkJob) SparkSqlJob (https://cloud.google.com/dataproc/docs/reference/rest/v1/SparkSqlJob) scriptVariables and queryList.queries HiveJob (https://cloud.google.com/dataproc/docs/reference/rest/v1/HiveJob) scriptVariables and queryList.queries PigJob (https://cloud.google.com/dataproc/docs/reference/rest/v1/PigJob) scriptVariables and queryList.queries PrestoJob (https://cloud.google.com/dataproc/docs/reference/rest/v1/PrestoJob) scriptVariables and queryList.queries |

### `EndpointConfig` fields

| Field | Type | Description |
|---|---|---|
| `enableHttpPortAccess` | boolean | Optional. If true, enable http access to specific ports on the cluster from external sources. Defaults to false. |
| `httpPorts` | `map<string, string>` | Output only. The map of port descriptions to URLs. Will only be populated if enable_http_port_access is true. |

### `EnvironmentConfig` fields

| Field | Type | Description |
|---|---|---|
| `executionConfig` | ExecutionConfig | Optional. Execution configuration for a workload. |
| `peripheralsConfig` | PeripheralsConfig | Optional. Peripherals configuration that workload has access to. |

### `ExecutionConfig` fields

| Field | Type | Description |
|---|---|---|
| `authenticationConfig` | AuthenticationConfig | Optional. Authentication configuration used to set the default identity for the workload execution. The config specifies the type of identity (service account or user) that will be used by workloads to access resources on the project(s). |
| `idleTtl` | string (google-duration) | Optional. Applies to sessions only. The duration to keep the session alive while it's idling. Exceeding this threshold causes the session to terminate. This field cannot be set on a batch workload. Minimum value is 10 minutes; maximum value is 14 days (see JSON representation of Duration (https://developers.google.com/protocol-buffers/docs/proto3#json)). Defaults to 1 hour if not set. If both ttl and idle_ttl are specified for an interactive session, the conditions are treated as OR conditions: the workload will be terminated when it has been idle for idle_ttl or when ttl has been exceeded, whichever occurs first. |
| `kmsKey` | string | Optional. The Cloud KMS key to use for encryption. |
| `networkTags` | `array<string>` | Optional. Tags used for network traffic control. |
| `networkUri` | string | Optional. Network URI to connect workload to. |
| `resourceManagerTags` | `map<string, string>` | Optional. Associates Resource Manager tags with the workload nodes. There is a max limit of 30 tags. Keys and values can be either in numeric format, such as tagKeys/{tag_key_id} and tagValues/{tag_value_id}, or in namespaced format, such as {org_id\|project_id}/{tag_key_short_name} and {tag_value_short_name}. |
| `serviceAccount` | string | Optional. Service account that used to execute workload. |
| `stagingBucket` | string | Optional. A Cloud Storage bucket used to stage workload dependencies, config files, and store workload output and other ephemeral data, such as Spark history files. If you do not specify a staging bucket, Cloud Dataproc will determine a Cloud Storage location according to the region where your workload is running, and then create and manage project-level, per-location staging and temporary buckets. This field requires a Cloud Storage bucket name, not a gs://... URI to a Cloud Storage bucket. |
| `subnetworkUri` | string | Optional. Subnetwork URI to connect workload to. |
| `ttl` | string (google-duration) | Optional. The duration after which the workload will be terminated, specified as the JSON representation for Duration (https://protobuf.dev/programming-guides/proto3/#json). When the workload exceeds this duration, it will be unconditionally terminated without waiting for ongoing work to finish. If ttl is not specified for a batch workload, the workload will be allowed to run until it exits naturally (or run forever without exiting). If ttl is not specified for an interactive session, it defaults to 24 hours. If ttl is not specified for a batch that uses 2.1+ runtime version, it defaults to 4 hours. Minimum value is 10 minutes; maximum value is 14 days. If both ttl and idle_ttl are specified (for an interactive session), the conditions are treated as OR conditions: the workload will be terminated when it has been idle for idle_ttl or when ttl has been exceeded, whichever occurs first. |

### `ExecutorMetrics` fields

| Field | Type | Description |
|---|---|---|
| `metrics` | `map<string, string (int64)>` | — |

### `ExecutorMetricsDistributions` fields

| Field | Type | Description |
|---|---|---|
| `diskBytesSpilled` | `array<number (double)>` | — |
| `failedTasks` | `array<number (double)>` | — |
| `inputBytes` | `array<number (double)>` | — |
| `inputRecords` | `array<number (double)>` | — |
| `killedTasks` | `array<number (double)>` | — |
| `memoryBytesSpilled` | `array<number (double)>` | — |
| `outputBytes` | `array<number (double)>` | — |
| `outputRecords` | `array<number (double)>` | — |
| `peakMemoryMetrics` | ExecutorPeakMetricsDistributions | — |
| `quantiles` | `array<number (double)>` | — |
| `shuffleRead` | `array<number (double)>` | — |
| `shuffleReadRecords` | `array<number (double)>` | — |
| `shuffleWrite` | `array<number (double)>` | — |
| `shuffleWriteRecords` | `array<number (double)>` | — |
| `succeededTasks` | `array<number (double)>` | — |
| `taskTimeMillis` | `array<number (double)>` | — |

### `ExecutorPeakMetricsDistributions` fields

| Field | Type | Description |
|---|---|---|
| `executorMetrics` | `array<ExecutorMetrics>` | — |
| `quantiles` | `array<number (double)>` | — |

### `ExecutorResourceRequest` fields

| Field | Type | Description |
|---|---|---|
| `amount` | string (int64) | — |
| `discoveryScript` | string | — |
| `resourceName` | string | — |
| `vendor` | string | — |

### `ExecutorStageSummary` fields

| Field | Type | Description |
|---|---|---|
| `diskBytesSpilled` | string (int64) | — |
| `executorId` | string | — |
| `failedTasks` | integer (int32) | — |
| `inputBytes` | string (int64) | — |
| `inputRecords` | string (int64) | — |
| `isExcludedForStage` | boolean | — |
| `killedTasks` | integer (int32) | — |
| `memoryBytesSpilled` | string (int64) | — |
| `outputBytes` | string (int64) | — |
| `outputRecords` | string (int64) | — |
| `peakMemoryMetrics` | ExecutorMetrics | — |
| `shuffleRead` | string (int64) | — |
| `shuffleReadRecords` | string (int64) | — |
| `shuffleWrite` | string (int64) | — |
| `shuffleWriteRecords` | string (int64) | — |
| `stageAttemptId` | integer (int32) | — |
| `stageId` | string (int64) | — |
| `succeededTasks` | integer (int32) | — |
| `taskTimeMillis` | string (int64) | — |

### `ExecutorSummary` fields

| Field | Type | Description |
|---|---|---|
| `activeTasks` | integer (int32) | — |
| `addTime` | string (google-datetime) | — |
| `attributes` | `map<string, string>` | — |
| `completedTasks` | integer (int32) | — |
| `diskUsed` | string (int64) | — |
| `excludedInStages` | `array<string (int64)>` | — |
| `executorId` | string | — |
| `executorLogs` | `map<string, string>` | — |
| `failedTasks` | integer (int32) | — |
| `hostPort` | string | — |
| `isActive` | boolean | — |
| `isExcluded` | boolean | — |
| `maxMemory` | string (int64) | — |
| `maxTasks` | integer (int32) | — |
| `memoryMetrics` | MemoryMetrics | — |
| `memoryUsed` | string (int64) | — |
| `peakMemoryMetrics` | ExecutorMetrics | — |
| `rddBlocks` | integer (int32) | — |
| `removeReason` | string | — |
| `removeTime` | string (google-datetime) | — |
| `resourceProfileId` | integer (int32) | — |
| `resources` | `map<string, ResourceInformation>` | — |
| `totalCores` | integer (int32) | — |
| `totalDurationMillis` | string (int64) | — |
| `totalGcTimeMillis` | string (int64) | — |
| `totalInputBytes` | string (int64) | — |
| `totalShuffleRead` | string (int64) | — |
| `totalShuffleWrite` | string (int64) | — |
| `totalTasks` | integer (int32) | — |

### `Expr` fields

| Field | Type | Description |
|---|---|---|
| `description` | string | Optional. Description of the expression. This is a longer text which describes the expression, e.g. when hovered over it in a UI. |
| `expression` | string | Textual representation of an expression in Common Expression Language syntax. |
| `location` | string | Optional. String indicating the location of the expression for error reporting, e.g. a file name and a position in the file. |
| `title` | string | Optional. Title for the expression, i.e. a short string describing its purpose. This can be used e.g. in UIs which allow to enter the expression. |

### `FallbackReason` fields

| Field | Type | Description |
|---|---|---|
| `fallbackNode` | string | Optional. Fallback node information. |
| `fallbackReason` | string | Optional. Fallback to Spark reason. |

### `FieldVisibility` fields

| Field | Type | Description |
|---|---|---|
| `restriction` | string | The visibility restriction labels for this field (comma-separated). |
| `selector` | string | The name of the parameter in the input_schema or output_schema. |

### `FlexibleInstanceGroupConfig` fields

| Field | Type | Description |
|---|---|---|
| `bootDiskSizeGb` | integer (int32) | Optional. The boot disk size in GB. This is a create-time specification and is not currently mutable via update masks. |
| `coreCount` | integer (int32) | Optional. The number of vCPUs per instance. Must be a power of 2 (2, 4, 8, 16, 32). This is a create-time specification and is not currently mutable via update masks. |
| `hardwareClass` | string enum | Optional. The hardware class of the instances. This is a create-time specification and is not currently mutable via update masks. Values: `HARDWARE_CLASS_UNSPECIFIED`, `STANDARD`, `PERFORMANCE`. |
| `numInstances` | integer (int32) | Optional. The number of VM instances requested.For master instances, this must be 1. For worker and secondary worker instances, this represents the desired capacity of the group and is mutable via cluster update operations and autoscaling. |

### `FlinkJob` fields

| Field | Type | Description |
|---|---|---|
| `args` | `array<string>` | Optional. The arguments to pass to the driver. Do not include arguments, such as --conf, that can be set as job properties, since a collision might occur that causes an incorrect job submission. |
| `jarFileUris` | `array<string>` | Optional. HCFS URIs of jar files to add to the CLASSPATHs of the Flink driver and tasks. |
| `loggingConfig` | LoggingConfig | Optional. The runtime log config for job execution. |
| `mainClass` | string | The name of the driver's main class. The jar file that contains the class must be in the default CLASSPATH or specified in jarFileUris. |
| `mainJarFileUri` | string | The HCFS URI of the jar file that contains the main class. |
| `properties` | `map<string, string>` | Optional. A mapping of property names to values, used to configure Flink. Properties that conflict with values set by the Dataproc API might be overwritten. Can include properties set in /etc/flink/conf/flink-defaults.conf and classes in user code. |
| `savepointUri` | string | Optional. HCFS URI of the savepoint, which contains the last saved progress for starting the current job. |

### `GceClusterConfig` fields

| Field | Type | Description |
|---|---|---|
| `autoZoneExcludeZoneUris` | `array<string>` | Optional. An optional list of Compute Engine zones where the cluster will not be located when Auto Zone is enabled. Only one of zone_uri or auto_zone_exclude_zone_uris can be set. If both are omitted, the service will pick a zone in the cluster Compute Engine region. If auto_zone_exclude_zone_uris is set and there is more than one non-excluded zone, the service will pick one of the non-excluded zones. Otherwise, cluster creation will fail with INVALID_ARGUMENT error.A full URL, partial URI, or short name are valid. Examples: https://www.googleapis.com/compute/v1/projects/\[project_id\]/zones/\[zone\] projects/\[project_id\]/zones/\[zone\] \[zone\] |
| `confidentialInstanceConfig` | ConfidentialInstanceConfig | Optional. Confidential Instance Config for clusters using Confidential VMs (https://cloud.google.com/confidential-computing/confidential-vm/docs). |
| `internalIpOnly` | boolean | Optional. This setting applies to subnetwork-enabled networks. It is set to true by default in clusters created with image versions 2.2.x.When set to true: All cluster VMs have internal IP addresses. Google Private Access (https://cloud.google.com/vpc/docs/private-google-access) must be enabled to access the Dataproc API and other Google Cloud APIs. Off-cluster dependencies must be configured to be accessible without external IP addresses.When set to false: Cluster VMs are not restricted to internal IP addresses. Ephemeral external IP addresses are assigned to each cluster VM. |
| `metadata` | `map<string, string>` | Optional. The Compute Engine metadata entries to add to all instances (see Project and instance metadata (https://cloud.google.com/compute/docs/storing-retrieving-metadata#project_and_instance_metadata)). |
| `multiZoneConfig` | MultiZoneConfig | Optional. Controls how instances within this Cluster are allowed to exist in multiple Zones within the Region. Only one of zone_uri or multi_zone_config must be set. |
| `networkUri` | string | Optional. The Compute Engine network to be used for machine communications. Cannot be specified with subnetwork_uri. If neither network_uri nor subnetwork_uri is specified, the "default" network of the project is used, if it exists. Cannot be a Custom Subnet Network (see Using Subnetworks (https://cloud.google.com/compute/docs/subnetworks) for more information).A full URL, partial URI, or short name are valid. Examples: https://www.googleapis.com/compute/v1/projects/\[project_id\]/global/networks/default projects/\[project_id\]/global/networks/default default |
| `nodeGroupAffinity` | NodeGroupAffinity | Optional. Node Group Affinity for sole-tenant clusters. |
| `privateIpv6GoogleAccess` | string enum | Optional. The type of IPv6 access for a cluster. Values: `PRIVATE_IPV6_GOOGLE_ACCESS_UNSPECIFIED`, `INHERIT_FROM_SUBNETWORK`, `OUTBOUND`, `BIDIRECTIONAL`. |
| `reservationAffinity` | ReservationAffinity | Optional. Reservation Affinity for consuming Zonal reservation. |
| `resourceManagerTags` | `map<string, string>` | Optional. Resource manager tags (https://cloud.google.com/resource-manager/docs/tags/tags-creating-and-managing) to add to all instances (see Use secure tags (https://cloud.google.com/dataproc/docs/guides/use-secure-tags)). |
| `serviceAccount` | string | Optional. The VM service account (https://cloud.google.com/dataproc/docs/concepts/configuring-clusters/service-accounts#service_accounts_in_dataproc) (also see VM Data Plane identity (https://cloud.google.com/dataproc/docs/concepts/iam/dataproc-principals#vm_service_account_data_plane_identity)) used by cluster VM instances to access Google Cloud Platform services.If not specified, the Compute Engine default service account (https://cloud.google.com/compute/docs/access/service-accounts#default_service_account) is used. |
| `serviceAccountScopes` | `array<string>` | Optional. The URIs of service account scopes to be included in Compute Engine instances. The following base set of scopes is always included: https://www.googleapis.com/auth/cloud.useraccounts.readonly https://www.googleapis.com/auth/devstorage.read_write https://www.googleapis.com/auth/logging.writeIf no scopes are specified, the following defaults are also provided: https://www.googleapis.com/auth/bigquery https://www.googleapis.com/auth/bigtable.admin.table https://www.googleapis.com/auth/bigtable.data https://www.googleapis.com/auth/devstorage.full_control |
| `shieldedInstanceConfig` | ShieldedInstanceConfig | Optional. Shielded Instance Config for clusters using Compute Engine Shielded VMs (https://cloud.google.com/security/shielded-cloud/shielded-vm). |
| `subnetworkUri` | string | Optional. The Compute Engine subnetwork to be used for machine communications. Cannot be specified with network_uri.A full URL, partial URI, or short name are valid. Examples: https://www.googleapis.com/compute/v1/projects/\[project_id\]/regions/\[region\]/subnetworks/sub0 projects/\[project_id\]/regions/\[region\]/subnetworks/sub0 sub0 |
| `tags` | `array<string>` | The Compute Engine network tags to add to all instances (see Tagging instances (https://cloud.google.com/vpc/docs/add-remove-network-tags)). |
| `zoneUri` | string | Optional. The Compute Engine zone where the cluster will be located. If omitted, the service will pick a zone in the cluster's Compute Engine region. On a get request, zone will always be present.A full URL, partial URI, or short name are valid. Examples: https://www.googleapis.com/compute/v1/projects/\[project_id\]/zones/\[zone\] projects/\[project_id\]/zones/\[zone\] \[zone\] |

### `GetIamPolicyRequest` fields

| Field | Type | Description |
|---|---|---|
| `options` | GetPolicyOptions | OPTIONAL: A GetPolicyOptions object for specifying options to GetIamPolicy. |

### `GetPolicyOptions` fields

| Field | Type | Description |
|---|---|---|
| `requestedPolicyVersion` | integer (int32) | Optional. The maximum policy version that will be used to format the policy.Valid values are 0, 1, and 3. Requests specifying an invalid value will be rejected.Requests for policies with any conditional role bindings must specify version 3. Policies with no conditional role bindings may specify any valid value or leave the field unset.The policy in the response might use the policy version that you specified, or it might use a lower policy version. For example, if you specify version 3, but the policy has no conditional role bindings, the response uses version 1.To learn which resources support conditions in their IAM policies, see the IAM documentation (https://cloud.google.com/iam/help/conditions/resource-policies). |

### `GkeClusterConfig` fields

| Field | Type | Description |
|---|---|---|
| `gkeClusterTarget` | string | Optional. A target GKE cluster to deploy to. It must be in the same project and region as the Dataproc cluster (the GKE cluster can be zonal or regional). Format: 'projects/{project}/locations/{location}/clusters/{cluster_id}' |
| `namespacedGkeDeploymentTarget` | NamespacedGkeDeploymentTarget | Optional. Deprecated. Use gkeClusterTarget. Used only for the deprecated beta. A target for the deployment. |
| `nodePoolTarget` | `array<GkeNodePoolTarget>` | Optional. GKE node pools where workloads will be scheduled. At least one node pool must be assigned the DEFAULT GkeNodePoolTarget.Role. If a GkeNodePoolTarget is not specified, Dataproc constructs a DEFAULT GkeNodePoolTarget. Each role can be given to only one GkeNodePoolTarget. All node pools must have the same location settings. |

### `GkeNodeConfig` fields

| Field | Type | Description |
|---|---|---|
| `accelerators` | `array<GkeNodePoolAcceleratorConfig>` | Optional. A list of hardware accelerators (https://cloud.google.com/compute/docs/gpus) to attach to each node. |
| `bootDiskKmsKey` | string | Optional. The Customer Managed Encryption Key (CMEK) (https://cloud.google.com/kubernetes-engine/docs/how-to/using-cmek) used to encrypt the boot disk attached to each node in the node pool. Specify the key using the following format: projects/{project}/locations/{location}/keyRings/{key_ring}/cryptoKeys/{crypto_key} |
| `localSsdCount` | integer (int32) | Optional. The number of local SSD disks to attach to the node, which is limited by the maximum number of disks allowable per zone (see Adding Local SSDs (https://cloud.google.com/compute/docs/disks/local-ssd)). |
| `machineType` | string | Optional. The name of a Compute Engine machine type (https://cloud.google.com/compute/docs/machine-types). |
| `minCpuPlatform` | string | Optional. Minimum CPU platform (https://cloud.google.com/compute/docs/instances/specify-min-cpu-platform) to be used by this instance. The instance may be scheduled on the specified or a newer CPU platform. Specify the friendly names of CPU platforms, such as "Intel Haswell"\` or Intel Sandy Bridge". |
| `preemptible` | boolean | Optional. Whether the nodes are created as legacy preemptible VM instances (https://cloud.google.com/compute/docs/instances/preemptible). Also see Spot VMs, preemptible VM instances without a maximum lifetime. Legacy and Spot preemptible nodes cannot be used in a node pool with the CONTROLLER role or in the DEFAULT node pool if the CONTROLLER role is not assigned (the DEFAULT node pool will assume the CONTROLLER role). |
| `serviceAccount` | string | Optional. Specifies the service account (https://cloud.google.com/dataproc/docs/guides/dpgke/dataproc-gke-iam) to be used by the node pools. Specify the email address of the service account or its full resource name.Format: projects/{project}/serviceAccounts/{service_account_email} or {service_account_email}. |
| `spot` | boolean | Optional. Whether the nodes are created as Spot VM instances (https://cloud.google.com/compute/docs/instances/spot). Spot VMs are the latest update to legacy preemptible VMs. Spot VMs do not have a maximum lifetime. Legacy and Spot preemptible nodes cannot be used in a node pool with the CONTROLLER role or in the DEFAULT node pool if the CONTROLLER role is not assigned (the DEFAULT node pool will assume the CONTROLLER role). |

### `GkeNodePoolAcceleratorConfig` fields

| Field | Type | Description |
|---|---|---|
| `acceleratorCount` | string (int64) | The number of accelerator cards exposed to an instance. |
| `acceleratorType` | string | The accelerator type resource namename (see GPUs on Compute Engine). |
| `gpuPartitionSize` | string | Size of partitions to create on the GPU. Valid values are described in the NVIDIA mig user guide (https://docs.nvidia.com/datacenter/tesla/mig-user-guide/#partitioning). |

### `GkeNodePoolAutoscalingConfig` fields

| Field | Type | Description |
|---|---|---|
| `maxNodeCount` | integer (int32) | The maximum number of nodes in the node pool. Must be >= min_node_count, and must be > 0. Note: Quota must be sufficient to scale up the cluster. |
| `minNodeCount` | integer (int32) | The minimum number of nodes in the node pool. Must be >= 0 and <= max_node_count. |

### `GkeNodePoolConfig` fields

| Field | Type | Description |
|---|---|---|
| `autoscaling` | GkeNodePoolAutoscalingConfig | Optional. The autoscaler configuration for this node pool. The autoscaler is enabled only when a valid configuration is present. |
| `config` | GkeNodeConfig | Optional. The node pool configuration. |
| `locations` | `array<string>` | Optional. The list of Compute Engine zones (https://cloud.google.com/compute/docs/zones#available) where node pool nodes associated with a Dataproc on GKE virtual cluster will be located.Note: All node pools associated with a virtual cluster must be located in the same region as the virtual cluster, and they must be located in the same zone within that region.If a location is not specified during node pool creation, Dataproc on GKE will choose the zone. |

### `GkeNodePoolTarget` fields

| Field | Type | Description |
|---|---|---|
| `nodePool` | string | Required. The target GKE node pool. Format: 'projects/{project}/locations/{location}/clusters/{cluster}/nodePools/{node_pool}' |
| `nodePoolConfig` | GkeNodePoolConfig | Input only. The configuration for the GKE node pool.If specified, Dataproc attempts to create a node pool with the specified shape. If one with the same name already exists, it is verified against all specified fields. If a field differs, the virtual cluster creation will fail.If omitted, any node pool with the specified name is used. If a node pool with the specified name does not exist, Dataproc create a node pool with default values.This is an input only field. It will not be returned by the API. |
| `roles` | `array<string enum>` | Required. The roles associated with the GKE node pool. Values: `ROLE_UNSPECIFIED`, `DEFAULT`, `CONTROLLER`, `SPARK_DRIVER`, `SPARK_EXECUTOR`. |

### `GoogleCloudDataprocV1WorkflowTemplateEncryptionConfig` fields

| Field | Type | Description |
|---|---|---|
| `kmsKey` | string | Optional. The Cloud KMS key name to use for encrypting workflow template job arguments.When this this key is provided, the following workflow template job arguments (https://cloud.google.com/dataproc/docs/concepts/workflows/use-workflows#adding_jobs_to_a_template), if present, are CMEK encrypted (https://cloud.google.com/dataproc/docs/concepts/configuring-clusters/customer-managed-encryption#use_cmek_with_workflow_template_data): FlinkJob args (https://cloud.google.com/dataproc/docs/reference/rest/v1/FlinkJob) HadoopJob args (https://cloud.google.com/dataproc/docs/reference/rest/v1/HadoopJob) SparkJob args (https://cloud.google.com/dataproc/docs/reference/rest/v1/SparkJob) SparkRJob args (https://cloud.google.com/dataproc/docs/reference/rest/v1/SparkRJob) PySparkJob args (https://cloud.google.com/dataproc/docs/reference/rest/v1/PySparkJob) SparkSqlJob (https://cloud.google.com/dataproc/docs/reference/rest/v1/SparkSqlJob) scriptVariables and queryList.queries HiveJob (https://cloud.google.com/dataproc/docs/reference/rest/v1/HiveJob) scriptVariables and queryList.queries PigJob (https://cloud.google.com/dataproc/docs/reference/rest/v1/PigJob) scriptVariables and queryList.queries PrestoJob (https://cloud.google.com/dataproc/docs/reference/rest/v1/PrestoJob) scriptVariables and queryList.queries |

### `HadoopJob` fields

| Field | Type | Description |
|---|---|---|
| `archiveUris` | `array<string>` | Optional. HCFS URIs of archives to be extracted in the working directory of Hadoop drivers and tasks. Supported file types: .jar, .tar, .tar.gz, .tgz, or .zip. |
| `args` | `array<string>` | Optional. The arguments to pass to the driver. Do not include arguments, such as -libjars or -Dfoo=bar, that can be set as job properties, since a collision might occur that causes an incorrect job submission. |
| `fileUris` | `array<string>` | Optional. HCFS (Hadoop Compatible Filesystem) URIs of files to be copied to the working directory of Hadoop drivers and distributed tasks. Useful for naively parallel tasks. |
| `jarFileUris` | `array<string>` | Optional. Jar file URIs to add to the CLASSPATHs of the Hadoop driver and tasks. |
| `loggingConfig` | LoggingConfig | Optional. The runtime log config for job execution. |
| `mainClass` | string | The name of the driver's main class. The jar file containing the class must be in the default CLASSPATH or specified in jar_file_uris. |
| `mainJarFileUri` | string | The HCFS URI of the jar file containing the main class. Examples: 'gs://foo-bucket/analytics-binaries/extract-useful-metrics-mr.jar' 'hdfs:/tmp/test-samples/custom-wordcount.jar' 'file:///home/usr/lib/hadoop-mapreduce/hadoop-mapreduce-examples.jar' |
| `properties` | `map<string, string>` | Optional. A mapping of property names to values, used to configure Hadoop. Properties that conflict with values set by the Dataproc API might be overwritten. Can include properties set in /etc/hadoop/conf/\*-site and classes in user code. |

### `HiveJob` fields

| Field | Type | Description |
|---|---|---|
| `continueOnFailure` | boolean | Optional. Whether to continue executing queries if a query fails. The default value is false. Setting to true can be useful when executing independent parallel queries. |
| `jarFileUris` | `array<string>` | Optional. HCFS URIs of jar files to add to the CLASSPATH of the Hive server and Hadoop MapReduce (MR) tasks. Can contain Hive SerDes and UDFs. |
| `properties` | `map<string, string>` | Optional. A mapping of property names and values, used to configure Hive. Properties that conflict with values set by the Dataproc API might be overwritten. Can include properties set in /etc/hadoop/conf/\*-site.xml, /etc/hive/conf/hive-site.xml, and classes in user code. |
| `queryFileUri` | string | The HCFS URI of the script that contains Hive queries. |
| `queryList` | QueryList | A list of queries. |
| `scriptVariables` | `map<string, string>` | Optional. Mapping of query variable names to values (equivalent to the Hive command: SET name="value";). |

### `IdentityConfig` fields

| Field | Type | Description |
|---|---|---|
| `enableSsh` | boolean | Optional. Whether to enable SSH access for the cluster. The default is true for image versions prior to 3.1 and false for image versions 3.1 and later. The default behavior can be changed when creating clusters using image versions 2.3.30 and later. |
| `userServiceAccountMapping` | `map<string, string>` | Required. Map of user to service account. |

### `InjectCredentialsRequest` fields

| Field | Type | Description |
|---|---|---|
| `clusterUuid` | string | Required. The cluster UUID. |
| `credentialsCiphertext` | string | Required. The encrypted credentials being injected in to the cluster.The client is responsible for encrypting the credentials in a way that is supported by the cluster.A wrapped value is used here so that the actual contents of the encrypted credentials are not written to audit logs. |

### `InputMetrics` fields

| Field | Type | Description |
|---|---|---|
| `bytesRead` | string (int64) | — |
| `recordsRead` | string (int64) | — |

### `InputQuantileMetrics` fields

| Field | Type | Description |
|---|---|---|
| `bytesRead` | Quantiles | — |
| `recordsRead` | Quantiles | — |

### `InstanceFlexibilityPolicy` fields

| Field | Type | Description |
|---|---|---|
| `instanceMachineTypes` | `map<string, string>` | Output only. A map of instance short name to machine type. The key is the short name of the Compute Engine instance, and the value is the full machine-type name (e.g., 'n1-standard-16'). See Machine types for more information on valid machine type strings. |
| `instanceSelectionList` | `array<InstanceSelection>` | Optional. List of instance selection options that the group will use when creating new VMs. |
| `instanceSelectionResults` | `array<InstanceSelectionResult>` | Output only. A list of instance selection results in the group. |
| `provisioningModelMix` | ProvisioningModelMix | Optional. Defines how the Group selects the provisioning model to ensure required reliability. |

### `InstanceGroupAutoscalingPolicyConfig` fields

| Field | Type | Description |
|---|---|---|
| `maxInstances` | integer (int32) | Required. Maximum number of instances for this group. Required for primary workers. Note that by default, clusters will not use secondary workers. Required for secondary workers if the minimum secondary instances is set.Primary workers - Bounds: \[min_instances, ). Secondary workers - Bounds: \[min_instances, ). Default: 0. |
| `minInstances` | integer (int32) | Optional. Minimum number of instances for this group.Primary workers - Bounds: 2, max_instances. Default: 2. Secondary workers - Bounds: 0, max_instances. Default: 0. |
| `weight` | integer (int32) | Optional. Weight for the instance group, which is used to determine the fraction of total workers in the cluster from this instance group. For example, if primary workers have weight 2, and secondary workers have weight 1, the cluster will have approximately 2 primary workers for each secondary worker.The cluster may not reach the specified balance if constrained by min/max bounds or other autoscaling settings. For example, if max_instances for secondary workers is 0, then only primary workers will be added. The cluster can also be out of balance when created.If weight is not set on any instance group, the cluster will default to equal weight for all groups: the cluster will attempt to maintain an equal number of workers in each group within the configured size bounds for each group. If weight is set for one group only, the cluster will default to zero weight on the unset group. For example if weight is set only on primary workers, the cluster will use primary workers only and no secondary workers. |

### `InstanceGroupConfig` fields

| Field | Type | Description |
|---|---|---|
| `accelerators` | `array<AcceleratorConfig>` | Optional. The Compute Engine accelerator configuration for these instances. |
| `diskConfig` | DiskConfig | Optional. Disk option config settings. |
| `imageUri` | string | Optional. The Compute Engine image resource used for cluster instances.The URI can represent an image or image family.Image examples: https://www.googleapis.com/compute/v1/projects/\[project_id\]/global/images/\[image-id\] projects/\[project_id\]/global/images/\[image-id\] image-idImage family examples. The service will use the most recent image from the family: https://www.googleapis.com/compute/v1/projects/\[project_id\]/global/images/family/\[custom-image-family-name\] projects/\[project_id\]/global/images/family/\[custom-image-family-name\]If the URI is unspecified, it will be inferred from SoftwareConfig.image_version or the system default. |
| `instanceFlexibilityPolicy` | InstanceFlexibilityPolicy | Optional. Instance flexibility Policy allowing a mixture of VM shapes and provisioning models. |
| `instanceNames` | `array<string>` | Output only. The list of instance names, derived from cluster_name, num_instances, and the instance group. |
| `instanceReferences` | `array<InstanceReference>` | Output only. List of references to Compute Engine instances. |
| `isPreemptible` | boolean | Output only. Specifies that this instance group contains preemptible instances. |
| `machineTypeUri` | string | Optional. The Compute Engine machine type used for cluster instances.A full URL, partial URI, or short name are valid. Examples: https://www.googleapis.com/compute/v1/projects/\[project_id\]/zones/\[zone\]/machineTypes/n1-standard-2 projects/\[project_id\]/zones/\[zone\]/machineTypes/n1-standard-2 n1-standard-2Auto Zone Exception: If you are using Auto Zone Placement (https://cloud.google.com/dataproc/docs/concepts/configuring-clusters/auto-zone#using_auto_zone_placement), you must use the short name of the machine type resource, for example, n1-standard-2. |
| `managedGroupConfig` | ManagedGroupConfig | Output only. The config for Compute Engine Instance Group Manager that manages this group. This is only used for preemptible instance groups. |
| `minCpuPlatform` | string | Optional. Specifies the minimum cpu platform for the Instance Group. See Minimum CPU Platform (https://cloud.google.com/dataproc/docs/concepts/compute/dataproc-min-cpu). |
| `minNumInstances` | integer (int32) | Optional. The minimum number of primary worker instances to create. If min_num_instances is set, cluster creation will succeed if the number of primary workers created is at least equal to the min_num_instances number.Example: Cluster creation request with num_instances = 5 and min_num_instances = 3: If 4 VMs are created and 1 instance fails, the failed VM is deleted. The cluster is resized to 4 instances and placed in a RUNNING state. If 2 instances are created and 3 instances fail, the cluster in placed in an ERROR state. The failed VMs are not deleted. |
| `numInstances` | integer (int32) | Optional. The number of VM instances in the instance group. For HA cluster master_config groups, must be set to 3. For standard cluster master_config groups, must be set to 1. |
| `preemptibility` | string enum | Optional. Specifies the preemptibility of the instance group.The default value for master and worker groups is NON_PREEMPTIBLE. This default cannot be changed.The default value for secondary instances is PREEMPTIBLE. Values: `PREEMPTIBILITY_UNSPECIFIED`, `NON_PREEMPTIBLE`, `PREEMPTIBLE`, `SPOT`. |
| `startupConfig` | StartupConfig | Optional. Configuration to handle the startup of instances during cluster create and update process. |

### `InstanceReference` fields

| Field | Type | Description |
|---|---|---|
| `instanceId` | string | The unique identifier of the Compute Engine instance. |
| `instanceName` | string | The user-friendly name of the Compute Engine instance. |
| `publicEciesKey` | string | The public ECIES key used for sharing data with this instance. |
| `publicKey` | string | The public RSA key used for sharing data with this instance. |

### `InstanceSelection` fields

| Field | Type | Description |
|---|---|---|
| `diskConfig` | DiskConfig | Optional. Disk configuration to apply to the instances in this instance selection. If specified on any entry in instanceSelectionList, then it must be specified on every entry in instanceSelectionList and the instanceGroupConfig must not specify any diskConfig. |
| `machineTypes` | `array<string>` | Optional. Full machine-type names, e.g. "n1-standard-16". |
| `rank` | integer (int32) | Optional. Preference of this instance selection. Lower number means higher preference. The service will first try to create a VM based on the machine-type with priority rank and fallback to next rank based on availability. Machine types and instance selections with the same priority have the same preference. |

### `InstanceSelectionResult` fields

| Field | Type | Description |
|---|---|---|
| `machineType` | string | Output only. Full machine-type names, e.g. "n1-standard-16". |
| `vmCount` | integer (int32) | Output only. Number of VM provisioned with the machine_type. |

### `InstantiateWorkflowTemplateRequest` fields

| Field | Type | Description |
|---|---|---|
| `parameters` | `map<string, string>` | Optional. Map from parameter names to values that should be used for those parameters. Values may not exceed 1000 characters. |
| `requestId` | string | Optional. A tag that prevents multiple concurrent workflow instances with the same tag from running. This mitigates risk of concurrent instances started due to retries.It is recommended to always set this value to a UUID (https://en.wikipedia.org/wiki/Universally_unique_identifier).The tag must contain only letters (a-z, A-Z), numbers (0-9), underscores (\_), and hyphens (-). The maximum length is 40 characters. |
| `version` | integer (int32) | Optional. The version of workflow template to instantiate. If specified, the workflow will be instantiated only if the current version of the workflow template has the supplied version.This option cannot be used to instantiate a previous version of workflow template. |

### `Interval` fields

| Field | Type | Description |
|---|---|---|
| `endTime` | string (google-datetime) | Optional. Exclusive end of the interval.If specified, a Timestamp matching this interval will have to be before the end. |
| `startTime` | string (google-datetime) | Optional. Inclusive start of the interval.If specified, a Timestamp matching this interval will have to be the same or after the start. |

### `Job` fields

| Field | Type | Description |
|---|---|---|
| `done` | boolean | Output only. Indicates whether the job is completed. If the value is false, the job is still in progress. If true, the job is completed, and status.state field will indicate if it was successful, failed, or cancelled. |
| `driverControlFilesUri` | string | Output only. If present, the location of miscellaneous control files which can be used as part of job setup and handling. If not present, control files might be placed in the same location as driver_output_uri. |
| `driverOutputResourceUri` | string | Output only. A URI pointing to the location of the stdout of the job's driver program. |
| `driverSchedulingConfig` | DriverSchedulingConfig | Optional. Driver scheduling configuration. |
| `flinkJob` | FlinkJob | Optional. Job is a Flink job. |
| `hadoopJob` | HadoopJob | Optional. Job is a Hadoop job. |
| `hiveJob` | HiveJob | Optional. Job is a Hive job. |
| `jobUuid` | string | Output only. A UUID that uniquely identifies a job within the project over time. This is in contrast to a user-settable reference.job_id that might be reused over time. |
| `labels` | `map<string, string>` | Optional. The labels to associate with this job. Label keys must contain 1 to 63 characters, and must conform to RFC 1035 (https://www.ietf.org/rfc/rfc1035.txt). Label values can be empty, but, if present, must contain 1 to 63 characters, and must conform to RFC 1035 (https://www.ietf.org/rfc/rfc1035.txt). No more than 32 labels can be associated with a job. |
| `pigJob` | PigJob | Optional. Job is a Pig job. |
| `placement` | JobPlacement | Required. Job information, including how, when, and where to run the job. |
| `prestoJob` | PrestoJob | Optional. Job is a Presto job. |
| `pysparkJob` | PySparkJob | Optional. Job is a PySpark job. |
| `reference` | JobReference | Optional. The fully qualified reference to the job, which can be used to obtain the equivalent REST path of the job resource. If this property is not specified when a job is created, the server generates a job_id. |
| `scheduling` | JobScheduling | Optional. Job scheduling configuration. |
| `sparkJob` | SparkJob | Optional. Job is a Spark job. |
| `sparkRJob` | SparkRJob | Optional. Job is a SparkR job. |
| `sparkSqlJob` | SparkSqlJob | Optional. Job is a SparkSql job. |
| `status` | JobStatus | Output only. The job status. Additional application-specific status information might be contained in the type_job and yarn_applications fields. |
| `statusHistory` | `array<JobStatus>` | Output only. The previous job status. |
| `trinoJob` | TrinoJob | Optional. Job is a Trino job. |
| `yarnApplications` | `array<YarnApplication>` | Output only. The collection of YARN applications spun up by this job.Beta Feature: This report is available for testing purposes only. It might be changed before final release. |

### `JobData` fields

| Field | Type | Description |
|---|---|---|
| `completionTime` | string (google-datetime) | — |
| `description` | string | — |
| `jobGroup` | string | — |
| `jobId` | string (int64) | — |
| `killTasksSummary` | `map<string, integer (int32)>` | — |
| `name` | string | — |
| `numActiveStages` | integer (int32) | — |
| `numActiveTasks` | integer (int32) | — |
| `numCompletedIndices` | integer (int32) | — |
| `numCompletedStages` | integer (int32) | — |
| `numCompletedTasks` | integer (int32) | — |
| `numFailedStages` | integer (int32) | — |
| `numFailedTasks` | integer (int32) | — |
| `numKilledTasks` | integer (int32) | — |
| `numSkippedStages` | integer (int32) | — |
| `numSkippedTasks` | integer (int32) | — |
| `numTasks` | integer (int32) | — |
| `skippedStages` | `array<integer (int32)>` | — |
| `sqlExecutionId` | string (int64) | — |
| `stageIds` | `array<string (int64)>` | — |
| `status` | string enum | — Values: `JOB_EXECUTION_STATUS_UNSPECIFIED`, `JOB_EXECUTION_STATUS_RUNNING`, `JOB_EXECUTION_STATUS_SUCCEEDED`, `JOB_EXECUTION_STATUS_FAILED`, `JOB_EXECUTION_STATUS_UNKNOWN`. |
| `submissionTime` | string (google-datetime) | — |

### `JobMetadata` fields

| Field | Type | Description |
|---|---|---|
| `jobId` | string | Output only. The job id. |
| `operationType` | string | Output only. Operation type. |
| `startTime` | string (google-datetime) | Output only. Job submission time. |
| `status` | JobStatus | Output only. Most recent job status. |

### `JobPlacement` fields

| Field | Type | Description |
|---|---|---|
| `clusterLabels` | `map<string, string>` | Optional. Cluster labels to identify a cluster where the job will be submitted. |
| `clusterName` | string | Required. The name of the cluster where the job will be submitted. |
| `clusterUuid` | string | Output only. A cluster UUID generated by the Dataproc service when the job is submitted. |

### `JobReference` fields

| Field | Type | Description |
|---|---|---|
| `jobId` | string | Optional. The job ID, which must be unique within the project.The ID must contain only letters (a-z, A-Z), numbers (0-9), underscores (\_), or hyphens (-). The maximum length is 100 characters.If not specified by the caller, the job ID will be provided by the server. |
| `projectId` | string | Optional. The ID of the Google Cloud Platform project that the job belongs to. If specified, must match the request project ID. |

### `JobScheduling` fields

| Field | Type | Description |
|---|---|---|
| `maxFailuresPerHour` | integer (int32) | Optional. Maximum number of times per hour a driver can be restarted as a result of driver exiting with non-zero code before job is reported failed.A job might be reported as thrashing if the driver exits with a non-zero code four times within a 10-minute window.Maximum value is 10.Note: This restartable job option is not supported in Dataproc workflow templates (https://cloud.google.com/dataproc/docs/concepts/workflows/using-workflows#adding_jobs_to_a_template). |
| `maxFailuresTotal` | integer (int32) | Optional. Maximum total number of times a driver can be restarted as a result of the driver exiting with a non-zero code. After the maximum number is reached, the job will be reported as failed.Maximum value is 240.Note: Currently, this restartable job option is not supported in Dataproc workflow templates (https://cloud.google.com/dataproc/docs/concepts/workflows/using-workflows#adding_jobs_to_a_template). |

### `JobStatus` fields

| Field | Type | Description |
|---|---|---|
| `details` | string | Optional. Job state details, such as an error description if the state is ERROR. |
| `state` | string enum | Output only. A state message specifying the overall job state. Values: `STATE_UNSPECIFIED`, `PENDING`, `SETUP_DONE`, `RUNNING`, `CANCEL_PENDING`, `CANCEL_STARTED`, `CANCELLED`, `DONE`, `ERROR`, `ATTEMPT_FAILURE`. |
| `stateStartTime` | string (google-datetime) | Output only. The time when this state was entered. |
| `substate` | string enum | Output only. Additional state information, which includes status reported by the agent. Values: `UNSPECIFIED`, `SUBMITTED`, `QUEUED`, `STALE_STATUS`. |

### `JobsSummary` fields

| Field | Type | Description |
|---|---|---|
| `activeJobs` | integer (int32) | Number of active jobs |
| `applicationId` | string | Spark Application Id |
| `attempts` | `array<ApplicationAttemptInfo>` | Attempts info |
| `completedJobs` | integer (int32) | Number of completed jobs |
| `failedJobs` | integer (int32) | Number of failed jobs |
| `schedulingMode` | string | Spark Scheduling mode |

### `JupyterConfig` fields

| Field | Type | Description |
|---|---|---|
| `displayName` | string | Optional. Display name, shown in the Jupyter kernelspec card. |
| `kernel` | string enum | Optional. Kernel Values: `KERNEL_UNSPECIFIED`, `PYTHON`, `SCALA`. |

### `KerberosConfig` fields

| Field | Type | Description |
|---|---|---|
| `crossRealmTrustAdminServer` | string | Optional. The admin server (IP or hostname) for the remote trusted realm in a cross realm trust relationship. |
| `crossRealmTrustKdc` | string | Optional. The KDC (IP or hostname) for the remote trusted realm in a cross realm trust relationship. |
| `crossRealmTrustRealm` | string | Optional. The remote realm the on-cluster KDC will trust, should the user enable cross realm trust. |
| `crossRealmTrustSharedPasswordUri` | string | Optional. The Cloud Storage URI of a KMS encrypted file containing the shared password between the on-cluster Kerberos realm and the remote trusted realm, in a cross realm trust relationship. |
| `enableKerberos` | boolean | Optional. Flag to indicate whether to Kerberize the cluster (default: false). Set this field to true to enable Kerberos on a cluster. |
| `kdcDbKeyUri` | string | Optional. The Cloud Storage URI of a KMS encrypted file containing the master key of the KDC database. |
| `keyPasswordUri` | string | Optional. The Cloud Storage URI of a KMS encrypted file containing the password to the user provided key. For the self-signed certificate, this password is generated by the service. |
| `keystorePasswordUri` | string | Optional. The Cloud Storage URI of a KMS encrypted file containing the password to the user provided keystore. For the self-signed certificate, this password is generated by the service. |
| `keystoreUri` | string | Optional. The Cloud Storage URI of the keystore file used for SSL encryption. If not provided, the service will provide a self-signed certificate. |
| `kmsKeyUri` | string | Optional. The URI of the KMS key used to encrypt sensitive files. |
| `realm` | string | Optional. The name of the on-cluster Kerberos realm. If not specified, the uppercased domain of hostnames will be the realm. |
| `rootPrincipalPasswordUri` | string | Optional. The Cloud Storage URI of a KMS encrypted file containing the root principal password. |
| `tgtLifetimeHours` | integer (int32) | Optional. The lifetime of the ticket granting ticket, in hours. If not specified, or user specifies 0, then default value 10 will be used. |
| `truststorePasswordUri` | string | Optional. The Cloud Storage URI of a KMS encrypted file containing the password to the user provided truststore. For the self-signed certificate, this password is generated by the service. |
| `truststoreUri` | string | Optional. The Cloud Storage URI of the truststore file used for SSL encryption. If not provided, the service will provide a self-signed certificate. |

### `KubernetesClusterConfig` fields

| Field | Type | Description |
|---|---|---|
| `gkeClusterConfig` | GkeClusterConfig | Required. The configuration for running the Dataproc cluster on GKE. |
| `kubernetesNamespace` | string | Optional. A namespace within the Kubernetes cluster to deploy into. If this namespace does not exist, it is created. If it exists, Dataproc verifies that another Dataproc VirtualCluster is not installed into it. If not specified, the name of the Dataproc Cluster is used. |
| `kubernetesSoftwareConfig` | KubernetesSoftwareConfig | Optional. The software configuration for this Dataproc cluster running on Kubernetes. |

### `KubernetesSoftwareConfig` fields

| Field | Type | Description |
|---|---|---|
| `componentVersion` | `map<string, string>` | The components that should be installed in this Dataproc cluster. The key must be a string from the KubernetesComponent enumeration. The value is the version of the software to be installed. At least one entry must be specified. |
| `properties` | `map<string, string>` | The properties to set on daemon config files.Property keys are specified in prefix:property format, for example spark:spark.kubernetes.container.image. The following are supported prefixes and their mappings: spark: spark-defaults.confFor more information, see Cluster properties (https://cloud.google.com/dataproc/docs/concepts/cluster-properties). |

### `LifecycleConfig` fields

| Field | Type | Description |
|---|---|---|
| `autoDeleteTime` | string (google-datetime) | Optional. The time when cluster will be auto-deleted (see JSON representation of Timestamp (https://developers.google.com/protocol-buffers/docs/proto3#json)). |
| `autoDeleteTtl` | string (google-duration) | Optional. The lifetime duration of cluster. The cluster will be auto-deleted at the end of this period. Minimum value is 10 minutes; maximum value is 14 days (see JSON representation of Duration (https://developers.google.com/protocol-buffers/docs/proto3#json)). |
| `autoStopTime` | string (google-datetime) | Optional. The time when cluster will be auto-stopped (see JSON representation of Timestamp (https://developers.google.com/protocol-buffers/docs/proto3#json)). |
| `autoStopTtl` | string (google-duration) | Optional. The lifetime duration of the cluster. The cluster will be auto-stopped at the end of this period, calculated from the time of submission of the create or update cluster request. Minimum value is 10 minutes; maximum value is 14 days (see JSON representation of Duration (https://developers.google.com/protocol-buffers/docs/proto3#json)). |
| `idleDeleteTtl` | string (google-duration) | Optional. The duration to keep the cluster alive while idling (when no jobs are running). Passing this threshold will cause the cluster to be deleted. Minimum value is 5 minutes; maximum value is 14 days (see JSON representation of Duration (https://developers.google.com/protocol-buffers/docs/proto3#json)). |
| `idleStartTime` | string (google-datetime) | Output only. The time when cluster became idle (most recent job finished) and became eligible for deletion due to idleness (see JSON representation of Timestamp (https://developers.google.com/protocol-buffers/docs/proto3#json)). |
| `idleStopTtl` | string (google-duration) | Optional. The duration to keep the cluster started while idling (when no jobs are running). Passing this threshold will cause the cluster to be stopped. Minimum value is 5 minutes; maximum value is 14 days (see JSON representation of Duration (https://developers.google.com/protocol-buffers/docs/proto3#json)). |

### `ListAutoscalingPoliciesResponse` fields

| Field | Type | Description |
|---|---|---|
| `nextPageToken` | string | Output only. This token is included in the response if there are more results to fetch. |
| `policies` | `array<AutoscalingPolicy>` | Output only. Autoscaling policies list. |

### `ListBatchesResponse` fields

| Field | Type | Description |
|---|---|---|
| `batches` | `array<Batch>` | Output only. The batches from the specified collection. |
| `nextPageToken` | string | A token, which can be sent as page_token to retrieve the next page. If this field is omitted, there are no subsequent pages. |
| `unreachable` | `array<string>` | Output only. List of Batches that could not be included in the response. Attempting to get one of these resources may indicate why it was not included in the list response. |

### `ListClustersResponse` fields

| Field | Type | Description |
|---|---|---|
| `clusters` | `array<Cluster>` | Output only. The clusters in the project. |
| `nextPageToken` | string | Output only. This token is included in the response if there are more results to fetch. To fetch additional results, provide this value as the page_token in a subsequent ListClustersRequest. |

### `ListJobsResponse` fields

| Field | Type | Description |
|---|---|---|
| `jobs` | `array<Job>` | Output only. Jobs list. |
| `nextPageToken` | string | Optional. This token is included in the response if there are more results to fetch. To fetch additional results, provide this value as the page_token in a subsequent ListJobsRequest. |
| `unreachable` | `array<string>` | Output only. List of jobs with kms_key-encrypted parameters that could not be decrypted. A response to a jobs.get request may indicate the reason for the decryption failure for a specific job. |

### `ListOperationsResponse` fields

| Field | Type | Description |
|---|---|---|
| `nextPageToken` | string | The standard List next-page token. |
| `operations` | `array<Operation>` | A list of operations that matches the specified filter in the request. |
| `unreachable` | `array<string>` | Unordered list. Unreachable resources. Populated when the request sets ListOperationsRequest.return_partial_success and reads across collections. For example, when attempting to list all resources across all supported locations. |

### `ListSessionTemplatesResponse` fields

| Field | Type | Description |
|---|---|---|
| `nextPageToken` | string | A token, which can be sent as page_token to retrieve the next page. If this field is omitted, there are no subsequent pages. |
| `sessionTemplates` | `array<SessionTemplate>` | Output only. Session template list |

### `ListSessionsResponse` fields

| Field | Type | Description |
|---|---|---|
| `nextPageToken` | string | A token, which can be sent as page_token, to retrieve the next page. If this field is omitted, there are no subsequent pages. |
| `sessions` | `array<Session>` | Output only. The sessions from the specified collection. |

### `ListWorkflowTemplatesResponse` fields

| Field | Type | Description |
|---|---|---|
| `nextPageToken` | string | Output only. This token is included in the response if there are more results to fetch. To fetch additional results, provide this value as the page_token in a subsequent ListWorkflowTemplatesRequest. |
| `templates` | `array<WorkflowTemplate>` | Output only. WorkflowTemplates list. |
| `unreachable` | `array<string>` | Output only. List of workflow templates that could not be included in the response. Attempting to get one of these resources may indicate why it was not included in the list response. |

### `LoggingConfig` fields

| Field | Type | Description |
|---|---|---|
| `driverLogLevels` | `map<string, string enum>` | The per-package log levels for the driver. This can include "root" package name to configure rootLogger. Examples: - 'com.google = FATAL' - 'root = INFO' - 'org.apache = DEBUG' |

### `ManagedCluster` fields

| Field | Type | Description |
|---|---|---|
| `clusterName` | string | Required. The cluster name prefix. A unique cluster name will be formed by appending a random suffix.The name must contain only lower-case letters (a-z), numbers (0-9), and hyphens (-). Must begin with a letter. Cannot begin or end with hyphen. Must consist of between 2 and 35 characters. |
| `config` | ClusterConfig | Required. The cluster configuration. |
| `labels` | `map<string, string>` | Optional. The labels to associate with this cluster.Label keys must be between 1 and 63 characters long, and must conform to the following PCRE regular expression: \[\p{Ll}\p{Lo}\]\[\p{Ll}\p{Lo}\p{N}\_-\]{0,62} (restored from the source proto; see Notes) Label values must be between 1 and 63 characters long, and must conform to the following PCRE regular expression: \[\p{Ll}\p{Lo}\p{N}\_-\]{0,63} (restored from the source proto; see Notes) No more than 32 labels can be associated with a given cluster. |

### `ManagedGroupConfig` fields

| Field | Type | Description |
|---|---|---|
| `instanceGroupManagerName` | string | Output only. The name of the Instance Group Manager for this group. |
| `instanceGroupManagerUri` | string | Output only. The partial URI to the instance group manager for this group. E.g. projects/my-project/regions/us-central1/instanceGroupManagers/my-igm. |
| `instanceTemplateName` | string | Output only. The name of the Instance Template used for the Managed Instance Group. |

### `McpToolVisibility` fields

| Field | Type | Description |
|---|---|---|
| `fieldVisibility` | `array<FieldVisibility>` | A list of field-level visibility restrictions. |
| `visibilityEnforcementStrategy` | string enum | The strategy used to enforce visibility restrictions. DO NOT USE. This field is not yet implemented. Values: `VISIBILITY_ENFORCEMENT_STRATEGY_UNSPECIFIED`, `COMBINE`, `OVERRIDE`. |
| `visibilityRestriction` | string | The visibility restriction labels for the tool itself (e.g., "PRODUCER_DEFINED_PREVIEW"). Multiple labels can be provided as a comma-separated string. |

### `MemoryMetrics` fields

| Field | Type | Description |
|---|---|---|
| `totalOffHeapStorageMemory` | string (int64) | — |
| `totalOnHeapStorageMemory` | string (int64) | — |
| `usedOffHeapStorageMemory` | string (int64) | — |
| `usedOnHeapStorageMemory` | string (int64) | — |

### `MetastoreConfig` fields

| Field | Type | Description |
|---|---|---|
| `dataprocMetastoreService` | string | Required. Resource name of an existing Metastore service.Example: projects/\[project_id\]/locations/\[dataproc_region\]/services/\[service-name\] |

### `Metric` fields

| Field | Type | Description |
|---|---|---|
| `metricOverrides` | `array<string>` | Optional. Specify one or more Custom metrics (https://cloud.google.com/dataproc/docs/guides/dataproc-metrics#custom_metrics) to collect for the metric course (for the SPARK metric source (any Spark metric (https://spark.apache.org/docs/latest/monitoring.html#metrics) can be specified).Provide metrics in the following format:METRIC_SOURCE:INSTANCE :GROUP:METRIC Use camelcase as appropriate.Examples: yarn:ResourceManager:QueueMetrics:AppsCompleted spark:driver:DAGScheduler:job.allJobs sparkHistoryServer:JVM:Memory:NonHeapMemoryUsage.committed hiveserver2:JVM:Memory:NonHeapMemoryUsage.used Notes: Only the specified overridden metrics are collected for the metric source. For example, if one or more spark:executive metrics are listed as metric overrides, other SPARK metrics are not collected. The collection of the metrics for other enabled custom metric sources is unaffected. For example, if both SPARK and YARN metric sources are enabled, and overrides are provided for Spark metrics only, all YARN metrics are collected. |
| `metricSource` | string enum | Required. A standard set of metrics is collected unless metricOverrides are specified for the metric source (see Custom metrics (https://cloud.google.com/dataproc/docs/guides/dataproc-metrics#custom_metrics) for more information). Values: `METRIC_SOURCE_UNSPECIFIED`, `MONITORING_AGENT_DEFAULTS`, `HDFS`, `SPARK`, `YARN`, `SPARK_HISTORY_SERVER`, `HIVESERVER2`, `HIVEMETASTORE`, `FLINK`. |

### `MultiZoneConfig` fields

| Field | Type | Description |
|---|---|---|
| `targetShape` | string enum | Optional. The distribution shape of the nodes in the multi-zonal cluster. Values: `TARGET_SHAPE_UNSPECIFIED`, `ANY`. |

### `NamespacedGkeDeploymentTarget` fields

| Field | Type | Description |
|---|---|---|
| `clusterNamespace` | string | Optional. A namespace within the GKE cluster to deploy into. |
| `targetGkeCluster` | string | Optional. The target GKE cluster to deploy to. Format: 'projects/{project}/locations/{location}/clusters/{cluster_id}' |

### `NativeBuildInfoUiData` fields

| Field | Type | Description |
|---|---|---|
| `buildClass` | string | Optional. Build class of Native. |
| `buildInfo` | `array<BuildInfo>` | Optional. Build related details. |

### `NativeSqlExecutionUiData` fields

| Field | Type | Description |
|---|---|---|
| `description` | string | Optional. Description of the execution. |
| `executionId` | string (int64) | Required. Execution ID of the Native SQL Execution. |
| `fallbackDescription` | string | Optional. Description of the fallback. |
| `fallbackNodeToReason` | `array<FallbackReason>` | Optional. Fallback node to reason. |
| `numFallbackNodes` | integer (int32) | Optional. Number of nodes fallen back to Spark. |
| `numNativeNodes` | integer (int32) | Optional. Number of nodes in Native. |

### `NodeGroup` fields

| Field | Type | Description |
|---|---|---|
| `labels` | `map<string, string>` | Optional. Node group labels. Label keys must consist of from 1 to 63 characters and conform to RFC 1035 (https://www.ietf.org/rfc/rfc1035.txt). Label values can be empty. If specified, they must consist of from 1 to 63 characters and conform to RFC 1035 (https://www.ietf.org/rfc/rfc1035.txt). The node group must have no more than 32 labels. |
| `name` | string | The Node group resource name (https://aip.dev/122). |
| `nodeGroupConfig` | InstanceGroupConfig | Optional. The node group instance group configuration. |
| `roles` | `array<string enum>` | Required. Node group roles. Values: `ROLE_UNSPECIFIED`, `DRIVER`. |

### `NodeGroupAffinity` fields

| Field | Type | Description |
|---|---|---|
| `nodeGroupUri` | string | Required. The URI of a sole-tenant node group resource (https://cloud.google.com/compute/docs/reference/rest/v1/nodeGroups) that the cluster will be created on.A full URL, partial URI, or node group name are valid. Examples: https://www.googleapis.com/compute/v1/projects/\[project_id\]/zones/\[zone\]/nodeGroups/node-group-1 projects/\[project_id\]/zones/\[zone\]/nodeGroups/node-group-1 node-group-1 |

### `NodeGroupOperationMetadata` fields

| Field | Type | Description |
|---|---|---|
| `clusterUuid` | string | Output only. Cluster UUID associated with the node group operation. |
| `description` | string | Output only. Short description of operation. |
| `labels` | `map<string, string>` | Output only. Labels associated with the operation. |
| `nodeGroupId` | string | Output only. Node group ID for the operation. |
| `operationType` | string enum | The operation type. Values: `NODE_GROUP_OPERATION_TYPE_UNSPECIFIED`, `CREATE`, `UPDATE`, `DELETE`, `RESIZE`, `REPAIR`, `UPDATE_LABELS`, `START`, `STOP`, `UPDATE_METADATA_CONFIG`. |
| `status` | ClusterOperationStatus | Output only. Current operation status. |
| `statusHistory` | `array<ClusterOperationStatus>` | Output only. The previous operation status. |
| `warnings` | `array<string>` | Output only. Errors encountered during operation execution. |

## Notes

- Generated from the Discovery document(s) v1 of `dataproc` (retrieved 2026-12-23; byte-identical to `googleapiclient/discovery_cache/documents/dataproc.<version>.json` in google-api-python-client v2.204.1, commit `e891d4c`, use these pinned files for type lookups: v1 (revision 20261201) https://github.com/googleapis/google-api-python-client/blob/e891d4cc165f399f9f2619e4ad62095154e634a7/googleapiclient/discovery_cache/documents/dataproc.v1.json); a type with the same fields in several versions shows the preferred version; a type whose fields differ between versions is listed once per version (the preferred version's heading has no suffix, the other versions' headings have the suffix `(version)`), and each type's `Version` line names the document it was taken from. A `$ref` resolves to the definition of the same version.
- Corrected from the Discovery document: the link https://cloud.google.com//dataproc/docs/concepts/configuring-clusters/customer-managed-encryption#use_cmek_with_cluster_data has a double slash after the host name; this page shows it as https://cloud.google.com/dataproc/docs/concepts/configuring-clusters/customer-managed-encryption#use_cmek_with_cluster_data.
- Corrected from the source proto: the label key and value regular expressions of `ManagedCluster.labels` and `OrderedJob.labels` lost their bracket expressions in the Discovery document (shown as `\p{Ll}\p{Lo}{0,62}` and `\p{Ll}\p{Lo}\p{N}_-{0,63}`); the proto comments read `[\p{Ll}\p{Lo}][\p{Ll}\p{Lo}\p{N}_-]{0,62}` and `[\p{Ll}\p{Lo}\p{N}_-]{0,63}` (`google/cloud/dataproc/v1/workflow_templates.proto`, https://github.com/googleapis/googleapis/blob/97f6460c3558c1435d7fd001a9251f8df058ae2f/google/cloud/dataproc/v1/workflow_templates.proto, commit `97f6460`, retrieved 2026-11-28).
- Google-internal links in the Discovery descriptions (short links `go/`, `b/`, `cs/`, `google3/` and `yaqs/`, their `http://` forms such as `http://go/...`, and links to Google-internal hosts such as `*.corp.google.com` and `*.googleplex.com`, with or without a scheme) are replaced with `(internal link)`; they are not reachable outside Google.
- Deprecated: `AnalyzeBatchRequest.requestorId` (`deprecated: true` in the Discovery document). The Discovery document states no replacement.
- Deprecated: `AttachedDiskConfig.diskType` (`deprecated: true` in the Discovery document and its description). Replacement or status stated in the description: "Deprecated: Use type instead."
- Deprecated: `ClusterConfig.gkeClusterConfig` (`deprecated: true` in the Discovery document). The Discovery document states no replacement.
- Deprecated: `ConfidentialInstanceConfig.enableConfidentialCompute` (`deprecated: true` in the Discovery document and its description). Replacement or status stated in the description: "Deprecated: Use 'confidential_instance_type' instead." REST JSON field name of the replacement (a separate field with its own type; see its row): `confidentialInstanceType` (`confidential_instance_type` in the description).
- Deprecated: `DiagnoseClusterRequest.job` (`deprecated: true` in the Discovery document). The Discovery document states no replacement.
- Deprecated: `DiagnoseClusterRequest.yarnApplicationId` (`deprecated: true` in the Discovery document). The Discovery document states no replacement.
- Deprecated: `GkeClusterConfig.namespacedGkeDeploymentTarget` (`deprecated: true` in the Discovery document). Replacement or status stated in the description: "Use gkeClusterTarget."
- Deprecated: `NamespacedGkeDeploymentTarget` (the schema; its Discovery description). The Discovery document states no replacement.
- Source: https://dataproc.googleapis.com/$discovery/rest?version=v1 (https://developers.google.com/discovery)

## Related

- [README.md](./README.md)
