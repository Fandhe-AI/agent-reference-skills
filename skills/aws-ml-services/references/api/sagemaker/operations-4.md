---
source: https://github.com/aws/api-models-aws/blob/5f67801665323ce243c208079783ed895324e99a/models/sagemaker/service/2017-07-24/sagemaker-2017-07-24.json
---

# Amazon SageMaker Service operations (sagemaker) (part 4/9)

## Signature / Usage

Operations of `sagemaker` (sdkId `SageMaker`, protocol `awsJson1_1`), from the Smithy model. Nested types link to `shapes-N.md`.

Generated example (not in the official docs): the request line of `DescribeCluster`, built from the `awsJson1_1` protocol (`X-Amz-Target: <service>.<operation>`); no values or body.

```http
POST / HTTP/1.1
X-Amz-Target: SageMaker.DescribeCluster
```

## Options / Props

### `DescribeCluster`

- Retrieves information of a SageMaker HyperPod cluster.
- HTTP: `POST /` with `X-Amz-Target: SageMaker.DescribeCluster`
- CLI: `aws sagemaker describe-cluster`
- boto3: `describe_cluster` (client `sagemaker`)
- IAM actions: `sagemaker:DescribeCluster`

Request (`DescribeClusterRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `ClusterName` | string | yes | length 0..256; pattern `^((arn:aws[a-z\-]*:sagemaker:[a-z0-9\-]*:[0-9]{12}:cluster/[a-z0-9]{12})\|([a-zA-Z0-9](-*[a-zA-Z0-9]){0,62}))$` | The string name or the Amazon Resource Name (ARN) of the SageMaker HyperPod cluster. |

Response (`DescribeClusterResponse`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `ClusterArn` | string | length 0..256; pattern `^arn:aws[a-z\-]*:sagemaker:[a-z0-9\-]*:[0-9]{12}:cluster/[a-z0-9]{12}$` | The Amazon Resource Name (ARN) of the SageMaker HyperPod cluster. |
| `ClusterName` | string | length 1..63; pattern `^[a-zA-Z0-9](-*[a-zA-Z0-9])*$` | The name of the SageMaker HyperPod cluster. |
| `ClusterStatus` | [ClusterStatus](shapes-3.md#clusterstatus) |  | The status of the SageMaker HyperPod cluster. |
| `CreationTime` | timestamp |  | The time when the SageMaker Cluster is created. |
| `FailureMessage` | string |  | The failure message of the SageMaker HyperPod cluster. |
| `InstanceGroups` | list<[ClusterInstanceGroupDetails](shapes-12.md#clusterinstancegroupdetails)> |  | The instance groups of the SageMaker HyperPod cluster. |
| `RestrictedInstanceGroups` | list<[ClusterRestrictedInstanceGroupDetails](shapes-12.md#clusterrestrictedinstancegroupdetails)> |  | The specialized instance groups for training models like Amazon Nova to be created in the SageMaker HyperPod cluster. |
| `RestrictedInstanceGroupsConfig` | [ClusterRestrictedInstanceGroupsConfigOutput](shapes-4.md#clusterrestrictedinstancegroupsconfigoutput) |  | The configuration for the restricted instance groups (RIG) in the SageMaker HyperPod cluster. |
| `VpcConfig` | [VpcConfig](shapes-12.md#vpcconfig) |  |  |
| `Orchestrator` | [ClusterOrchestrator](shapes-3.md#clusterorchestrator) |  | The type of orchestrator used for the SageMaker HyperPod cluster. |
| `TieredStorageConfig` | [ClusterTieredStorageConfig](shapes-3.md#clustertieredstorageconfig) |  | The current configuration for managed tier checkpointing on the HyperPod cluster. For example, this shows whether the feature is enabled and the percentage of cluster memory allocated for checkpoint storage. |
| `NodeRecovery` | [ClusterNodeRecovery](shapes-3.md#clusternoderecovery) |  | The node recovery mode configured for the SageMaker HyperPod cluster. |
| `NodeProvisioningMode` | [ClusterNodeProvisioningMode](shapes-3.md#clusternodeprovisioningmode) |  | The mode used for provisioning nodes in the cluster. |
| `ClusterRole` | string | length 20..2048; pattern `^arn:aws[a-z\-]*:iam::\d{12}:role/?[a-zA-Z_0-9+=,.@\-_/]+$` | The Amazon Resource Name (ARN) of the IAM role that HyperPod uses for cluster autoscaling operations. |
| `AutoScaling` | [ClusterAutoScalingConfigOutput](shapes-2.md#clusterautoscalingconfigoutput) |  | The current autoscaling configuration and status for the autoscaler. |

Errors: [`ResourceNotFound`](shapes-8.md#resourcenotfound)

### `DescribeClusterEvent`

- Retrieves detailed information about a specific event for a given HyperPod cluster. This functionality is only supported when the `NodeProvisioningMode` is set to `Continuous`.
- HTTP: `POST /` with `X-Amz-Target: SageMaker.DescribeClusterEvent`
- CLI: `aws sagemaker describe-cluster-event`
- boto3: `describe_cluster_event` (client `sagemaker`)
- IAM actions: `sagemaker:DescribeClusterEvent`

Request (`DescribeClusterEventRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `EventId` | string | yes | pattern `^[a-f0-9]{8}-[a-f0-9]{4}-[a-f0-9]{4}-[a-f0-9]{4}-[a-f0-9]{12}$` | The unique identifier (UUID) of the event to describe. This ID can be obtained from the `ListClusterEvents` operation. |
| `ClusterName` | string | yes | length 0..256; pattern `^((arn:aws[a-z\-]*:sagemaker:[a-z0-9\-]*:[0-9]{12}:cluster/[a-z0-9]{12})\|([a-zA-Z0-9](-*[a-zA-Z0-9]){0,62}))$` | The name or Amazon Resource Name (ARN) of the HyperPod cluster associated with the event. |

Response (`DescribeClusterEventResponse`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `EventDetails` | [ClusterEventDetail](shapes-9.md#clustereventdetail) |  | Detailed information about the requested cluster event, including event metadata for various resource types such as `Cluster`, `InstanceGroup`, `Instance`, and their associated attributes. |

Errors: [`ResourceNotFound`](shapes-8.md#resourcenotfound)

### `DescribeClusterExtension`

- Retrieves information about an extension installed on a SageMaker HyperPod cluster. The information includes the extension's version, configuration, and status, and a summary of how many cluster nodes are running the current version and configuration of the extension. If the extension has problems on some nodes, the response also lists the problems and how many nodes each one affects.
- HTTP: `POST /` with `X-Amz-Target: SageMaker.DescribeClusterExtension`
- CLI: `aws sagemaker describe-cluster-extension`
- boto3: `describe_cluster_extension` (client `sagemaker`)
- IAM actions: `sagemaker:DescribeClusterExtension`
- Read-only

Request (`DescribeClusterExtensionRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `ClusterArn` | string | yes | length 0..256; pattern `^arn:aws[a-z\-]*:sagemaker:[a-z0-9\-]*:[0-9]{12}:cluster/[a-z0-9]{12}$` | The Amazon Resource Name (ARN) of the SageMaker HyperPod cluster on which the extension is installed. |
| `ExtensionArn` | string | yes | length 1..256; pattern `^arn:aws[a-z\-]*:sagemaker:[a-z0-9\-]*:[0-9]{12}:extension/(sagemaker\|eks\|pcs)-[a-z0-9-]+/[a-z0-9-]+/[a-z0-9]+$` | The Amazon Resource Name (ARN) of the extension to describe. `CreateClusterExtension` returns this ARN, and `ListClusterExtensions` lists it. If you delete an extension and create it again, the new extension has a new ARN. |

Response (`DescribeClusterExtensionResponse`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `ExtensionDetails` | [ExtensionDetails](shapes-4.md#extensiondetails) |  | The details of the extension. |
| `NodeSummary` | [ExtensionNodeSummary](shapes-4.md#extensionnodesummary) |  | A summary of how many nodes in your cluster the extension targets, and how many of them run the extension's current version and configuration. |
| `Health` | [ExtensionHealth](shapes-4.md#extensionhealth) |  | The problems that affect the extension on the cluster's nodes, grouped by cause, with the number of nodes that each problem affects. Use it to find out why `ActiveCount` is lower than `TotalCount`, or why the status is `Degraded`, `CreateFailed`, or `UpdateFailed`. SageMaker HyperPod omits `Health` when no node has a problem. Nodes where SageMaker HyperPod hasn't finished installing or updating the extension aren't counted in any issue, unless an earlier attempt failed on them. |

Errors: [`ResourceNotFound`](shapes-8.md#resourcenotfound)

### `DescribeClusterNode`

- Retrieves information of a node (also called a instance interchangeably) of a SageMaker HyperPod cluster.
- HTTP: `POST /` with `X-Amz-Target: SageMaker.DescribeClusterNode`
- CLI: `aws sagemaker describe-cluster-node`
- boto3: `describe_cluster_node` (client `sagemaker`)
- IAM actions: `sagemaker:DescribeClusterNode`

Request (`DescribeClusterNodeRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `ClusterName` | string | yes | length 0..256; pattern `^((arn:aws[a-z\-]*:sagemaker:[a-z0-9\-]*:[0-9]{12}:cluster/[a-z0-9]{12})\|([a-zA-Z0-9](-*[a-zA-Z0-9]){0,62}))$` | The string name or the Amazon Resource Name (ARN) of the SageMaker HyperPod cluster in which the node is. |
| `NodeId` | string | no | length 1..256; pattern `^i-[a-f0-9]{8}(?:[a-f0-9]{9})?$` | The ID of the SageMaker HyperPod cluster node. |
| `NodeLogicalId` | string | no | length 1..128; pattern `^[a-zA-Z0-9][a-zA-Z0-9\-]*[a-zA-Z0-9]$` | The logical identifier of the node to describe. You can specify either `NodeLogicalId` or `InstanceId`, but not both. `NodeLogicalId` can be used to describe nodes that are still being provisioned and don't yet have an `InstanceId` assigned. |

Response (`DescribeClusterNodeResponse`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `NodeDetails` | [ClusterNodeDetails](shapes-12.md#clusternodedetails) |  | The details of the SageMaker HyperPod cluster node. |

Errors: [`ResourceNotFound`](shapes-8.md#resourcenotfound)

### `DescribeClusterOperation`

- Retrieves detailed information about a specific operation for a given HyperPod cluster, such as a scaling operation or a deep health check. Use the `OperationId` returned by the `ListClusterOperations` operation to identify the operation to describe.
- HTTP: `POST /` with `X-Amz-Target: SageMaker.DescribeClusterOperation`
- CLI: `aws sagemaker describe-cluster-operation`
- boto3: `describe_cluster_operation` (client `sagemaker`)
- IAM actions: not listed in the Service Authorization Reference
- Read-only

Request (`DescribeClusterOperationRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `ClusterName` | string | yes | length 0..256; pattern `^((arn:aws[a-z\-]*:sagemaker:[a-z0-9\-]*:[0-9]{12}:cluster/[a-z0-9]{12})\|([a-zA-Z0-9](-*[a-zA-Z0-9]){0,62}))$` | The name or Amazon Resource Name (ARN) of the HyperPod cluster associated with the operation. |
| `OperationId` | string | yes | pattern `^[0-9a-f]{8}-[0-9a-f]{4}-[0-9a-f]{4}-[0-9a-f]{4}-[0-9a-f]{12}$` | The unique identifier (UUID) of the operation to describe. This ID can be obtained from the `ListClusterOperations` operation. |

Response (`DescribeClusterOperationResponse`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `OperationId` | string | pattern `^[0-9a-f]{8}-[0-9a-f]{4}-[0-9a-f]{4}-[0-9a-f]{4}-[0-9a-f]{12}$` | The unique identifier (UUID) of the operation. |
| `ClusterArn` | string | length 0..256; pattern `^arn:aws[a-z\-]*:sagemaker:[a-z0-9\-]*:[0-9]{12}:cluster/[a-z0-9]{12}$` | The Amazon Resource Name (ARN) of the HyperPod cluster associated with the operation. |
| `Type` | [ClusterOperationType](shapes-3.md#clusteroperationtype) |  | The type of the operation. Valid values are `Scaling` or `DeepHealthCheck`. |
| `Status` | [ClusterOperationStatus](shapes-3.md#clusteroperationstatus) |  | The current status of the operation. Valid values are `InProgress`, `Superseded`, or `Done`. |
| `CreationTime` | timestamp |  | The timestamp when the operation was created. |
| `ScalingDetails` | list<[ClusterOperationScalingDetails](shapes-3.md#clusteroperationscalingdetails)> |  | The per-instance-group scaling details for the operation. This field is populated when the operation `Type` is `Scaling`. |
| `DeepHealthCheckDetails` | list<[InstanceGroupHealthCheckConfiguration](shapes-5.md#instancegrouphealthcheckconfiguration)> | length 1..99 | The deep health check details for the operation. This field is populated when the operation `Type` is `DeepHealthCheck`. |

Errors: [`ResourceNotFound`](shapes-8.md#resourcenotfound)

### `DescribeClusterSchedulerConfig`

- Description of the cluster policy. This policy is used for task prioritization and fair-share allocation. This helps prioritize critical workloads and distributes idle compute across entities.
- HTTP: `POST /` with `X-Amz-Target: SageMaker.DescribeClusterSchedulerConfig`
- CLI: `aws sagemaker describe-cluster-scheduler-config`
- boto3: `describe_cluster_scheduler_config` (client `sagemaker`)
- IAM actions: `sagemaker:DescribeClusterSchedulerConfig`

Request (`DescribeClusterSchedulerConfigRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `ClusterSchedulerConfigId` | string | yes | length 0..12; pattern `^[a-z0-9]{12}$` | ID of the cluster policy. |
| `ClusterSchedulerConfigVersion` | integer | no |  | Version of the cluster policy. |

Response (`DescribeClusterSchedulerConfigResponse`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `ClusterSchedulerConfigArn` | string | length 0..256; pattern `^arn:aws[a-z\-]*:sagemaker:[a-z0-9\-]{9,16}:[0-9]{12}:cluster-scheduler-config/[a-z0-9]{12}$` | ARN of the cluster policy. |
| `ClusterSchedulerConfigId` | string | length 0..12; pattern `^[a-z0-9]{12}$` | ID of the cluster policy. |
| `Name` | string | length 1..63; pattern `^[a-zA-Z0-9](-*[a-zA-Z0-9]){0,62}$` | Name of the cluster policy. |
| `ClusterSchedulerConfigVersion` | integer |  | Version of the cluster policy. |
| `Status` | [SchedulerResourceStatus](shapes-9.md#schedulerresourcestatus) |  | Status of the cluster policy. |
| `FailureReason` | string | length 0..1024 | Failure reason of the cluster policy. |
| `StatusDetails` | map<[SchedulerConfigComponent](shapes-9.md#schedulerconfigcomponent), [SchedulerResourceStatus](shapes-9.md#schedulerresourcestatus)> |  | Additional details about the status of the cluster policy. This field provides context when the policy is in a non-active state, such as during creation, updates, or if failures occur. |
| `ClusterArn` | string | length 0..256; pattern `^arn:aws[a-z\-]*:sagemaker:[a-z0-9\-]*:[0-9]{12}:cluster/[a-z0-9]{12}$` | ARN of the cluster where the cluster policy is applied. |
| `SchedulerConfig` | [SchedulerConfig](shapes-9.md#schedulerconfig) |  | Cluster policy configuration. This policy is used for task prioritization and fair-share allocation. This helps prioritize critical workloads and distributes idle compute across entities. |
| `Description` | string | length 0..1024; pattern `^[\p{L}\p{M}\p{Z}\p{S}\p{N}\p{P}]*$` | Description of the cluster policy. |
| `CreationTime` | timestamp |  | Creation time of the cluster policy. |
| `CreatedBy` | [UserContext](shapes-11.md#usercontext) |  |  |
| `LastModifiedTime` | timestamp |  | Last modified time of the cluster policy. |
| `LastModifiedBy` | [UserContext](shapes-11.md#usercontext) |  |  |

Errors: [`ResourceNotFound`](shapes-8.md#resourcenotfound)

### `DescribeCodeRepository`

- Gets details about the specified Git repository.
- HTTP: `POST /` with `X-Amz-Target: SageMaker.DescribeCodeRepository`
- CLI: `aws sagemaker describe-code-repository`
- boto3: `describe_code_repository` (client `sagemaker`)
- IAM actions: `sagemaker:DescribeCodeRepository`

Request (`DescribeCodeRepositoryInput`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `CodeRepositoryName` | string | yes | length 1..63; pattern `^[a-zA-Z0-9](-*[a-zA-Z0-9]){0,62}$` | The name of the Git repository to describe. |

Response (`DescribeCodeRepositoryOutput`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `CodeRepositoryName` | string | length 1..63; pattern `^[a-zA-Z0-9](-*[a-zA-Z0-9]){0,62}$` | The name of the Git repository. |
| `CodeRepositoryArn` | string | length 1..2048; pattern `^arn:aws[a-z\-]*:sagemaker:[a-z0-9\-]{9,16}:[0-9]{12}:code-repository/[\S]{1,2048}$` | The Amazon Resource Name (ARN) of the Git repository. |
| `CreationTime` | timestamp |  | The date and time that the repository was created. |
| `LastModifiedTime` | timestamp |  | The date and time that the repository was last changed. |
| `GitConfig` | [GitConfig](shapes-4.md#gitconfig) |  | Configuration details about the repository, including the URL where the repository is located, the default branch, and the Amazon Resource Name (ARN) of the Amazon Web Services Secrets Manager secret that contains the credentials used to access the repository. |

### `DescribeCompilationJob`

- Returns information about a model compilation job.<br>To create a model compilation job, use [CreateCompilationJob](https://docs.aws.amazon.com/sagemaker/latest/APIReference/API_CreateCompilationJob.html). To get information about multiple model compilation jobs, use [ListCompilationJobs](https://docs.aws.amazon.com/sagemaker/latest/APIReference/API_ListCompilationJobs.html).
- HTTP: `POST /` with `X-Amz-Target: SageMaker.DescribeCompilationJob`
- CLI: `aws sagemaker describe-compilation-job`
- boto3: `describe_compilation_job` (client `sagemaker`)
- IAM actions: `sagemaker:DescribeCompilationJob`

Request (`DescribeCompilationJobRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `CompilationJobName` | string | yes | length 1..63; pattern `^[a-zA-Z0-9](-*[a-zA-Z0-9]){0,62}$` | The name of the model compilation job that you want information about. |

Response (`DescribeCompilationJobResponse`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `CompilationJobName` | string | length 1..63; pattern `^[a-zA-Z0-9](-*[a-zA-Z0-9]){0,62}$` | The name of the model compilation job. |
| `CompilationJobArn` | string | length 0..256; pattern `^arn:aws[a-z\-]*:sagemaker:[a-z0-9\-]*:[0-9]{12}:compilation-job/` | The Amazon Resource Name (ARN) of the model compilation job. |
| `CompilationJobStatus` | [CompilationJobStatus](shapes-3.md#compilationjobstatus) |  | The status of the model compilation job. |
| `CompilationStartTime` | timestamp |  | The time when the model compilation job started the `CompilationJob` instances.<br>You are billed for the time between this timestamp and the timestamp in the `CompilationEndTime` field. In Amazon CloudWatch Logs, the start time might be later than this time. That's because it takes time to download the compilation job, which depends on the size of the compilation job container. |
| `CompilationEndTime` | timestamp |  | The time when the model compilation job on a compilation job instance ended. For a successful or stopped job, this is when the job's model artifacts have finished uploading. For a failed job, this is when Amazon SageMaker AI detected that the job failed. |
| `StoppingCondition` | [StoppingCondition](shapes-10.md#stoppingcondition) |  | Specifies a limit to how long a model compilation job can run. When the job reaches the time limit, Amazon SageMaker AI ends the compilation job. Use this API to cap model training costs. |
| `InferenceImage` | string | length 0..256 | The inference image to use when compiling a model. Specify an image only if the target device is a cloud instance. |
| `ModelPackageVersionArn` | string | length 1..2048; pattern `^arn:aws[a-z\-]*:sagemaker:[a-z0-9\-]{9,16}:[0-9]{12}:model-package/[\S]{1,2048}$` | The Amazon Resource Name (ARN) of the versioned model package that was provided to SageMaker Neo when you initiated a compilation job. |
| `CreationTime` | timestamp |  | The time that the model compilation job was created. |
| `LastModifiedTime` | timestamp |  | The time that the status of the model compilation job was last modified. |
| `FailureReason` | string | length 0..1024 | If a model compilation job failed, the reason it failed. |
| `ModelArtifacts` | [ModelArtifacts](shapes-6.md#modelartifacts) |  | Information about the location in Amazon S3 that has been configured for storing the model artifacts used in the compilation job. |
| `ModelDigests` | [ModelDigests](shapes-6.md#modeldigests) |  | Provides a BLAKE2 hash value that identifies the compiled model artifacts in Amazon S3. |
| `RoleArn` | string | length 20..2048; pattern `^arn:aws[a-z\-]*:iam::\d{12}:role/?[a-zA-Z_0-9+=,.@\-_/]+$` | The Amazon Resource Name (ARN) of an IAM role that Amazon SageMaker AI assumes to perform the model compilation job. |
| `InputConfig` | [InputConfig](shapes-5.md#inputconfig) |  | Information about the location in Amazon S3 of the input model artifacts, the name and shape of the expected data inputs, and the framework in which the model was trained. |
| `OutputConfig` | [OutputConfig](shapes-10.md#outputconfig) |  | Information about the output location for the compiled model and the target device that the model runs on. |
| `VpcConfig` | [NeoVpcConfig](shapes-6.md#neovpcconfig) |  | A [VpcConfig](https://docs.aws.amazon.com/sagemaker/latest/APIReference/API_VpcConfig.html) object that specifies the VPC that you want your compilation job to connect to. Control access to your models by configuring the VPC. For more information, see [Protect Compilation Jobs by Using an Amazon Virtual Private Cloud](https://docs.aws.amazon.com/sagemaker/latest/dg/neo-vpc.html). |
| `DerivedInformation` | [DerivedInformation](shapes-3.md#derivedinformation) |  | Information that SageMaker Neo automatically derived about the model. |

Errors: [`ResourceNotFound`](shapes-8.md#resourcenotfound)

### `DescribeComputeQuota`

- Description of the compute allocation definition.
- HTTP: `POST /` with `X-Amz-Target: SageMaker.DescribeComputeQuota`
- CLI: `aws sagemaker describe-compute-quota`
- boto3: `describe_compute_quota` (client `sagemaker`)
- IAM actions: `sagemaker:DescribeComputeQuota`

Request (`DescribeComputeQuotaRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `ComputeQuotaId` | string | yes | pattern `^[a-z0-9]{12}$` | ID of the compute allocation definition. |
| `ComputeQuotaVersion` | integer | no |  | Version of the compute allocation definition. |

Response (`DescribeComputeQuotaResponse`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `ComputeQuotaArn` | string | length 0..2048; pattern `^arn:aws[a-z\-]*:sagemaker:[a-z0-9\-]*:[0-9]{12}:compute-quota/[a-z0-9]{12}$` | ARN of the compute allocation definition. |
| `ComputeQuotaId` | string | pattern `^[a-z0-9]{12}$` | ID of the compute allocation definition. |
| `Name` | string | length 1..63; pattern `^[a-zA-Z0-9](-*[a-zA-Z0-9]){0,62}$` | Name of the compute allocation definition. |
| `Description` | string | length 0..1024; pattern `^[\p{L}\p{M}\p{Z}\p{S}\p{N}\p{P}]*$` | Description of the compute allocation definition. |
| `ComputeQuotaVersion` | integer |  | Version of the compute allocation definition. |
| `Status` | [SchedulerResourceStatus](shapes-9.md#schedulerresourcestatus) |  | Status of the compute allocation definition. |
| `FailureReason` | string | length 0..1024 | Failure reason of the compute allocation definition. |
| `ClusterArn` | string | length 0..256; pattern `^arn:aws[a-z\-]*:sagemaker:[a-z0-9\-]*:[0-9]{12}:cluster/[a-z0-9]{12}$` | ARN of the cluster. |
| `ComputeQuotaConfig` | [ComputeQuotaConfig](shapes-8.md#computequotaconfig) |  | Configuration of the compute allocation definition. This includes the resource sharing option, and the setting to preempt low priority tasks. |
| `ComputeQuotaTarget` | [ComputeQuotaTarget](shapes-3.md#computequotatarget) |  | The target entity to allocate compute resources to. |
| `ActivationState` | [ActivationState](shapes-1.md#activationstate) |  | The state of the compute allocation being described. Use to enable or disable compute allocation.<br>Default is `Enabled`. |
| `CreationTime` | timestamp |  | Creation time of the compute allocation configuration. |
| `CreatedBy` | [UserContext](shapes-11.md#usercontext) |  |  |
| `LastModifiedTime` | timestamp |  | Last modified time of the compute allocation configuration. |
| `LastModifiedBy` | [UserContext](shapes-11.md#usercontext) |  |  |

Errors: [`ResourceNotFound`](shapes-8.md#resourcenotfound)

### `DescribeContext`

- Describes a context.
- HTTP: `POST /` with `X-Amz-Target: SageMaker.DescribeContext`
- CLI: `aws sagemaker describe-context`
- boto3: `describe_context` (client `sagemaker`)
- IAM actions: `sagemaker:DescribeContext`

Request (`DescribeContextRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `ContextName` | string | yes | length 1..256; pattern `^(arn:aws[a-z\-]*:sagemaker:[a-z0-9\-]*:[0-9]{12}:context\/)?([a-zA-Z0-9]([-_]*[a-zA-Z0-9]){0,119})$` | The name of the context to describe. |

Response (`DescribeContextResponse`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `ContextName` | string | length 1..120; pattern `^[a-zA-Z0-9]([-_]*[a-zA-Z0-9]){0,119}$` | The name of the context. |
| `ContextArn` | string | length 0..256; pattern `^arn:aws[a-z\-]*:sagemaker:[a-z0-9\-]*:[0-9]{12}:context/` | The Amazon Resource Name (ARN) of the context. |
| `Source` | [ContextSource](shapes-3.md#contextsource) |  | The source of the context. |
| `ContextType` | string | length 0..256 | The type of the context. |
| `Description` | string | length 0..3072; pattern `.*` | The description of the context. |
| `Properties` | map<string, string> | length 0..30 | A list of the context's properties. |
| `CreationTime` | timestamp |  | When the context was created. |
| `CreatedBy` | [UserContext](shapes-11.md#usercontext) |  |  |
| `LastModifiedTime` | timestamp |  | When the context was last modified. |
| `LastModifiedBy` | [UserContext](shapes-11.md#usercontext) |  |  |
| `LineageGroupArn` | string | length 0..256; pattern `^arn:aws[a-z\-]*:sagemaker:[a-z0-9\-]*:[0-9]{12}:lineage-group/` | The Amazon Resource Name (ARN) of the lineage group. |

Errors: [`ResourceNotFound`](shapes-8.md#resourcenotfound)

### `DescribeDataQualityJobDefinition`

- Gets the details of a data quality monitoring job definition.
- HTTP: `POST /` with `X-Amz-Target: SageMaker.DescribeDataQualityJobDefinition`
- CLI: `aws sagemaker describe-data-quality-job-definition`
- boto3: `describe_data_quality_job_definition` (client `sagemaker`)
- IAM actions: `sagemaker:DescribeDataQualityJobDefinition`

Request (`DescribeDataQualityJobDefinitionRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `JobDefinitionName` | string | yes | length 1..63; pattern `^[a-zA-Z0-9](-*[a-zA-Z0-9]){0,62}$` | The name of the data quality monitoring job definition to describe. |

Response (`DescribeDataQualityJobDefinitionResponse`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `JobDefinitionArn` | string | length 0..256; pattern `.*` | The Amazon Resource Name (ARN) of the data quality monitoring job definition. |
| `JobDefinitionName` | string | length 1..63; pattern `^[a-zA-Z0-9](-*[a-zA-Z0-9]){0,62}$` | The name of the data quality monitoring job definition. |
| `CreationTime` | timestamp |  | The time that the data quality monitoring job definition was created. |
| `DataQualityBaselineConfig` | [DataQualityBaselineConfig](shapes-6.md#dataqualitybaselineconfig) |  | The constraints and baselines for the data quality monitoring job definition. |
| `DataQualityAppSpecification` | [DataQualityAppSpecification](shapes-3.md#dataqualityappspecification) |  | Information about the container that runs the data quality monitoring job. |
| `DataQualityJobInput` | [DataQualityJobInput](shapes-7.md#dataqualityjobinput) |  | The list of inputs for the data quality monitoring job. Currently endpoints are supported. |
| `DataQualityJobOutputConfig` | [MonitoringOutputConfig](shapes-7.md#monitoringoutputconfig) |  |  |
| `JobResources` | [MonitoringResources](shapes-7.md#monitoringresources) |  |  |
| `NetworkConfig` | [MonitoringNetworkConfig](shapes-12.md#monitoringnetworkconfig) |  | The networking configuration for the data quality monitoring job. |
| `RoleArn` | string | length 20..2048; pattern `^arn:aws[a-z\-]*:iam::\d{12}:role/?[a-zA-Z_0-9+=,.@\-_/]+$` | The Amazon Resource Name (ARN) of an IAM role that Amazon SageMaker AI can assume to perform tasks on your behalf. |
| `StoppingCondition` | [MonitoringStoppingCondition](shapes-6.md#monitoringstoppingcondition) |  |  |

Errors: [`ResourceNotFound`](shapes-8.md#resourcenotfound)

### `DescribeDevice`

- Describes the device.
- HTTP: `POST /` with `X-Amz-Target: SageMaker.DescribeDevice`
- CLI: `aws sagemaker describe-device`
- boto3: `describe_device` (client `sagemaker`)
- IAM actions: `sagemaker:DescribeDevice`

Request (`DescribeDeviceRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `NextToken` | string | no | length 0..8192; pattern `.*` | Next token of device description. |
| `DeviceName` | string | yes | length 1..63; pattern `^[a-zA-Z0-9](-*[a-zA-Z0-9]){0,62}$` | The unique ID of the device. |
| `DeviceFleetName` | string | yes | length 1..63; pattern `^[a-zA-Z0-9](-*[a-zA-Z0-9]){0,62}$` | The name of the fleet the devices belong to. |

Response (`DescribeDeviceResponse`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `DeviceArn` | string | length 20..2048; pattern `^arn:aws[a-z\-]*:[a-z\-]*:[a-z\-]*:\d{12}:[a-z\-]*/?[a-zA-Z_0-9+=,.@\-_/]+$` | The Amazon Resource Name (ARN) of the device. |
| `DeviceName` | string | length 1..63; pattern `^[a-zA-Z0-9](-*[a-zA-Z0-9]){0,62}$` | The unique identifier of the device. |
| `Description` | string | length 1..40; pattern `^[-a-zA-Z0-9_.,;:! ]*$` | A description of the device. |
| `DeviceFleetName` | string | length 1..63; pattern `^[a-zA-Z0-9](-*[a-zA-Z0-9]){0,62}$` | The name of the fleet the device belongs to. |
| `IotThingName` | string | length 0..128; pattern `^[a-zA-Z0-9:_-]+$` | The Amazon Web Services Internet of Things (IoT) object thing name associated with the device. |
| `RegistrationTime` | timestamp |  | The timestamp of the last registration or de-reregistration. |
| `LatestHeartbeat` | timestamp |  | The last heartbeat received from the device. |
| `Models` | list<[EdgeModel](shapes-3.md#edgemodel)> |  | Models on the device. |
| `MaxModels` | integer |  | The maximum number of models. |
| `NextToken` | string | length 0..8192; pattern `.*` | The response from the last list when returning a list large enough to need tokening. |
| `AgentVersion` | string | length 1..30; pattern `^[a-zA-Z0-9\ \_\.]+$` | Edge Manager agent version. |

Errors: [`ResourceNotFound`](shapes-8.md#resourcenotfound)

### `DescribeDeviceFleet`

- A description of the fleet the device belongs to.
- HTTP: `POST /` with `X-Amz-Target: SageMaker.DescribeDeviceFleet`
- CLI: `aws sagemaker describe-device-fleet`
- boto3: `describe_device_fleet` (client `sagemaker`)
- IAM actions: `sagemaker:DescribeDeviceFleet`

Request (`DescribeDeviceFleetRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `DeviceFleetName` | string | yes | length 1..63; pattern `^[a-zA-Z0-9](-*[a-zA-Z0-9]){0,62}$` | The name of the fleet. |

Response (`DescribeDeviceFleetResponse`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `DeviceFleetName` | string | length 1..63; pattern `^[a-zA-Z0-9](-*[a-zA-Z0-9]){0,62}$` | The name of the fleet. |
| `DeviceFleetArn` | string | pattern `^arn:aws[a-z\-]*:iam::\d{12}:device-fleet/?[a-zA-Z_0-9+=,.@\-_/]+$` | The The Amazon Resource Name (ARN) of the fleet. |
| `OutputConfig` | [EdgeOutputConfig](shapes-3.md#edgeoutputconfig) |  | The output configuration for storing sampled data. |
| `Description` | string | length 1..800; pattern `^[-a-zA-Z0-9_.,;:! ]*$` | A description of the fleet. |
| `CreationTime` | timestamp |  | Timestamp of when the device fleet was created. |
| `LastModifiedTime` | timestamp |  | Timestamp of when the device fleet was last updated. |
| `RoleArn` | string | length 20..2048; pattern `^arn:aws[a-z\-]*:iam::\d{12}:role/?[a-zA-Z_0-9+=,.@\-_/]+$` | The Amazon Resource Name (ARN) that has access to Amazon Web Services Internet of Things (IoT). |
| `IotRoleAlias` | string | pattern `^arn:aws[a-z\-]*:iam::\d{12}:rolealias/?[a-zA-Z_0-9+=,.@\-_/]+$` | The Amazon Resource Name (ARN) alias created in Amazon Web Services Internet of Things (IoT). |

Errors: [`ResourceNotFound`](shapes-8.md#resourcenotfound)

### `DescribeDomain`

- The description of the domain.
- HTTP: `POST /` with `X-Amz-Target: SageMaker.DescribeDomain`
- CLI: `aws sagemaker describe-domain`
- boto3: `describe_domain` (client `sagemaker`)
- IAM actions: `sagemaker:DescribeDomain`

Request (`DescribeDomainRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `DomainId` | string | yes | length 0..63; pattern `^d-(-*[a-z0-9]){1,61}$` | The domain ID. |

Response (`DescribeDomainResponse`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `DomainArn` | string | length 0..256; pattern `^arn:aws[a-z\-]*:sagemaker:[a-z0-9\-]*:[0-9]{12}:domain/` | The domain's Amazon Resource Name (ARN). |
| `DomainId` | string | length 0..63; pattern `^d-(-*[a-z0-9]){1,61}$` | The domain ID. |
| `DomainName` | string | length 0..63; pattern `^[a-zA-Z0-9](-*[a-zA-Z0-9]){0,62}$` | The domain name. |
| `HomeEfsFileSystemId` | string | length 0..32 | The ID of the Amazon Elastic File System managed by this Domain. |
| `SingleSignOnManagedApplicationInstanceId` | string | length 0..256 | The IAM Identity Center managed application instance ID. |
| `SingleSignOnApplicationArn` | string | pattern `^arn:(aws\|aws-us-gov\|aws-cn\|aws-iso\|aws-iso-b):sso::[0-9]+:application\/[a-zA-Z0-9-_.]+\/apl-[a-zA-Z0-9]+$` | The ARN of the application managed by SageMaker AI in IAM Identity Center. This value is only returned for domains created after October 1, 2023. |
| `Status` | [DomainStatus](shapes-3.md#domainstatus) |  | The status. |
| `CreationTime` | timestamp |  | The creation time. |
| `LastModifiedTime` | timestamp |  | The last modified time. |
| `FailureReason` | string | length 0..1024 | The failure reason. |
| `SecurityGroupIdForDomainBoundary` | string | length 0..32; pattern `^[-0-9a-zA-Z]+$` | The ID of the security group that authorizes traffic between the `RSessionGateway` apps and the `RStudioServerPro` app. |
| `AuthMode` | [AuthMode](shapes-1.md#authmode) |  | The domain's authentication mode. |
| `DefaultUserSettings` | [UserSettings](shapes-12.md#usersettings) |  | Settings which are applied to UserProfiles in this domain if settings are not explicitly specified in a given UserProfile. |
| `DomainSettings` | [DomainSettings](shapes-11.md#domainsettings) |  | A collection of `Domain` settings. |
| `AppNetworkAccessType` | [AppNetworkAccessType](shapes-1.md#appnetworkaccesstype) |  | Specifies the VPC used for non-EFS traffic. The default value is `PublicInternetOnly`.<br>- `PublicInternetOnly` - Non-EFS traffic is through a VPC managed by Amazon SageMaker AI, which allows direct internet access<br>- `VpcOnly` - All traffic is through the specified VPC and subnets |
| `HomeEfsFileSystemKmsKeyId` | string | length 0..2048; pattern `^[a-zA-Z0-9:/_-]*$`; deprecated: This property is deprecated, use KmsKeyId instead. | Use `KmsKeyId`. |
| `SubnetIds` | list<string> | length 1..16 | The VPC subnets that the domain uses for communication. |
| `Url` | string | length 0..1024 | The domain's URL. |
| `VpcId` | string | length 0..32; pattern `^[-0-9a-zA-Z]+$` | The ID of the Amazon Virtual Private Cloud (VPC) that the domain uses for communication. |
| `KmsKeyId` | string | length 0..2048; pattern `^[a-zA-Z0-9:/_-]*$` | The Amazon Web Services KMS customer managed key used to encrypt the EFS volume attached to the domain. |
| `AppSecurityGroupManagement` | [AppSecurityGroupManagement](shapes-1.md#appsecuritygroupmanagement) |  | The entity that creates and manages the required security groups for inter-app communication in `VPCOnly` mode. Required when `CreateDomain.AppNetworkAccessType` is `VPCOnly` and `DomainSettings.RStudioServerProDomainSettings.DomainExecutionRoleArn` is provided. |
| `HomeEfsFileSystemCreation` | [HomeEfsFileSystemCreation](shapes-4.md#homeefsfilesystemcreation) |  | Indicates whether a home EFS file system is created for the domain. |
| `TagPropagation` | [TagPropagation](shapes-10.md#tagpropagation) |  | Indicates whether custom tag propagation is supported for the domain. |
| `DefaultSpaceSettings` | [DefaultSpaceSettings](shapes-9.md#defaultspacesettings) |  | The default settings for shared spaces that users create in the domain. |

Errors: [`ResourceNotFound`](shapes-8.md#resourcenotfound)

### `DescribeEdgeDeploymentPlan`

- Describes an edge deployment plan with deployment status per stage.
- HTTP: `POST /` with `X-Amz-Target: SageMaker.DescribeEdgeDeploymentPlan`
- CLI: `aws sagemaker describe-edge-deployment-plan`
- boto3: `describe_edge_deployment_plan` (client `sagemaker`)
- IAM actions: `sagemaker:DescribeEdgeDeploymentPlan`

Request (`DescribeEdgeDeploymentPlanRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `EdgeDeploymentPlanName` | string | yes | length 1..63; pattern `^[a-zA-Z0-9](-*[a-zA-Z0-9]){0,62}$` | The name of the deployment plan to describe. |
| `NextToken` | string | no | length 0..8192; pattern `.*` | If the edge deployment plan has enough stages to require tokening, then this is the response from the last list of stages returned. |
| `MaxResults` | integer | no | range ..10 | The maximum number of results to select (50 by default). |

Response (`DescribeEdgeDeploymentPlanResponse`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `EdgeDeploymentPlanArn` | string | length 20..2048; pattern `^arn:aws[a-z\-]*:sagemaker:[a-z\-]*:\d{12}:edge-deployment/?[a-zA-Z_0-9+=,.@\-_/]+$` | The ARN of edge deployment plan. |
| `EdgeDeploymentPlanName` | string | length 1..63; pattern `^[a-zA-Z0-9](-*[a-zA-Z0-9]){0,62}$` | The name of the edge deployment plan. |
| `ModelConfigs` | list<[EdgeDeploymentModelConfig](shapes-3.md#edgedeploymentmodelconfig)> |  | List of models associated with the edge deployment plan. |
| `DeviceFleetName` | string | length 1..63; pattern `^[a-zA-Z0-9](-*[a-zA-Z0-9]){0,62}$` | The device fleet used for this edge deployment plan. |
| `EdgeDeploymentSuccess` | integer |  | The number of edge devices with the successful deployment. |
| `EdgeDeploymentPending` | integer |  | The number of edge devices yet to pick up deployment, or in progress. |
| `EdgeDeploymentFailed` | integer |  | The number of edge devices that failed the deployment. |
| `Stages` | list<[DeploymentStageStatusSummary](shapes-10.md#deploymentstagestatussummary)> |  | List of stages in the edge deployment plan. |
| `NextToken` | string | length 0..8192; pattern `.*` | Token to use when calling the next set of stages in the edge deployment plan. |
| `CreationTime` | timestamp |  | The time when the edge deployment plan was created. |
| `LastModifiedTime` | timestamp |  | The time when the edge deployment plan was last updated. |

Errors: [`ResourceNotFound`](shapes-8.md#resourcenotfound)

### `DescribeEdgePackagingJob`

- A description of edge packaging jobs.
- HTTP: `POST /` with `X-Amz-Target: SageMaker.DescribeEdgePackagingJob`
- CLI: `aws sagemaker describe-edge-packaging-job`
- boto3: `describe_edge_packaging_job` (client `sagemaker`)
- IAM actions: `sagemaker:DescribeEdgePackagingJob`

Request (`DescribeEdgePackagingJobRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `EdgePackagingJobName` | string | yes | length 1..63; pattern `^[a-zA-Z0-9](-*[a-zA-Z0-9]){0,62}$` | The name of the edge packaging job. |

Response (`DescribeEdgePackagingJobResponse`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `EdgePackagingJobArn` | string | length 20..2048; pattern `^arn:aws[a-z\-]*:sagemaker:[a-z\-]*:\d{12}:edge-packaging-job/?[a-zA-Z_0-9+=,.@\-_/]+$` | The Amazon Resource Name (ARN) of the edge packaging job. |
| `EdgePackagingJobName` | string | length 1..63; pattern `^[a-zA-Z0-9](-*[a-zA-Z0-9]){0,62}$` | The name of the edge packaging job. |
| `CompilationJobName` | string | length 1..63; pattern `^[a-zA-Z0-9](-*[a-zA-Z0-9]){0,62}$` | The name of the SageMaker Neo compilation job that is used to locate model artifacts that are being packaged. |
| `ModelName` | string | length 1..63; pattern `^[a-zA-Z0-9](-*[a-zA-Z0-9]){0,62}$` | The name of the model. |
| `ModelVersion` | string | length 1..30; pattern `^[a-zA-Z0-9\ \_\.]+$` | The version of the model. |
| `RoleArn` | string | length 20..2048; pattern `^arn:aws[a-z\-]*:iam::\d{12}:role/?[a-zA-Z_0-9+=,.@\-_/]+$` | The Amazon Resource Name (ARN) of an IAM role that enables Amazon SageMaker to download and upload the model, and to contact Neo. |
| `OutputConfig` | [EdgeOutputConfig](shapes-3.md#edgeoutputconfig) |  | The output configuration for the edge packaging job. |
| `ResourceKey` | string | length 0..2048; pattern `^[a-zA-Z0-9:/_-]*$` | The Amazon Web Services KMS key to use when encrypting the EBS volume the job run on. |
| `EdgePackagingJobStatus` | [EdgePackagingJobStatus](shapes-3.md#edgepackagingjobstatus) |  | The current status of the packaging job. |
| `EdgePackagingJobStatusMessage` | string |  | Returns a message describing the job status and error messages. |
| `CreationTime` | timestamp |  | The timestamp of when the packaging job was created. |
| `LastModifiedTime` | timestamp |  | The timestamp of when the job was last updated. |
| `ModelArtifact` | string | length 0..1024; pattern `^(https\|s3)://([^/]+)/?(.*)$` | The Amazon Simple Storage (S3) URI where model artifacts ares stored. |
| `ModelSignature` | string |  | The signature document of files in the model artifact. |
| `PresetDeploymentOutput` | [EdgePresetDeploymentOutput](shapes-3.md#edgepresetdeploymentoutput) |  | The output of a SageMaker Edge Manager deployable resource. |

Errors: [`ResourceNotFound`](shapes-8.md#resourcenotfound)

### `DescribeEndpoint`

- Returns the description of an endpoint.
- HTTP: `POST /` with `X-Amz-Target: SageMaker.DescribeEndpoint`
- CLI: `aws sagemaker describe-endpoint`
- boto3: `describe_endpoint` (client `sagemaker`)
- IAM actions: `sagemaker:DescribeEndpoint`

Request (`DescribeEndpointInput`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `EndpointName` | string | yes | length 0..63; pattern `^[a-zA-Z0-9](-*[a-zA-Z0-9]){0,62}$` | The name of the endpoint. |

Response (`DescribeEndpointOutput`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `EndpointName` | string | length 0..63; pattern `^[a-zA-Z0-9](-*[a-zA-Z0-9]){0,62}$` | Name of the endpoint. |
| `EndpointArn` | string | length 20..2048; pattern `^arn:aws[a-z\-]*:sagemaker:[a-z0-9\-]*:[0-9]{12}:endpoint/` | The Amazon Resource Name (ARN) of the endpoint. |
| `EndpointConfigName` | string | length 0..63; pattern `^[a-zA-Z0-9](-*[a-zA-Z0-9]){0,62}$` | The name of the endpoint configuration associated with this endpoint. |
| `ProductionVariants` | list<[ProductionVariantSummary](shapes-11.md#productionvariantsummary)> | length 1.. | An array of [ProductionVariantSummary](https://docs.aws.amazon.com/sagemaker/latest/APIReference/API_ProductionVariantSummary.html) objects, one for each model hosted behind this endpoint. |
| `DataCaptureConfig` | [DataCaptureConfigSummary](shapes-3.md#datacaptureconfigsummary) |  |  |
| `EndpointStatus` | [EndpointStatus](shapes-3.md#endpointstatus) |  | The status of the endpoint.<br>- `OutOfService`: Endpoint is not available to take incoming requests.<br>- `Creating`: [CreateEndpoint](https://docs.aws.amazon.com/sagemaker/latest/APIReference/API_CreateEndpoint.html) is executing.<br>- `Updating`: [UpdateEndpoint](https://docs.aws.amazon.com/sagemaker/latest/APIReference/API_UpdateEndpoint.html) or [UpdateEndpointWeightsAndCapacities](https://docs.aws.amazon.com/sagemaker/latest/APIReference/API_UpdateEndpointWeightsAndCapacities.html) is executing.<br>- `SystemUpdating`: Endpoint is undergoing maintenance and cannot be updated or deleted or re-scaled until it has completed. This maintenance operation does not change any customer-specified values such as VPC config, KMS encryption, model, instance type, or instance count.<br>- `RollingBack`: Endpoint fails to scale up or down or change its variant weight and is in the process of rolling back to its previous configuration. Once the rollback completes, endpoint returns to an `InService` status. This transitional status only applies to an endpoint that has autoscaling enabled and is undergoing variant weight or capacity changes as part of an [UpdateEndpointWeightsAndCapacities](https://docs.aws.amazon.com/sagemaker/latest/APIReference/API_UpdateEndpointWeightsAndCapacities.html) call or when the [UpdateEndpointWeightsAndCapacities](https://docs.aws.amazon.com/sagemaker/latest/APIReference/API_UpdateEndpointWeightsAndCapacities.html) operation is called explicitly.<br>- `InService`: Endpoint is available to process incoming requests.<br>- `Deleting`: [DeleteEndpoint](https://docs.aws.amazon.com/sagemaker/latest/APIReference/API_DeleteEndpoint.html) is executing.<br>- `Failed`: Endpoint could not be created, updated, or re-scaled. Use the `FailureReason` value returned by [DescribeEndpoint](https://docs.aws.amazon.com/sagemaker/latest/APIReference/API_DescribeEndpoint.html) for information about the failure. [DeleteEndpoint](https://docs.aws.amazon.com/sagemaker/latest/APIReference/API_DeleteEndpoint.html) is the only operation that can be performed on a failed endpoint.<br>- `UpdateRollbackFailed`: Both the rolling deployment and auto-rollback failed. Your endpoint is in service with a mix of the old and new endpoint configurations. For information about how to remedy this issue and restore the endpoint's status to `InService`, see [Rolling Deployments](https://docs.aws.amazon.com/sagemaker/latest/dg/deployment-guardrails-rolling.html). |
| `FailureReason` | string | length 0..1024 | If the status of the endpoint is `Failed`, the reason why it failed. |
| `CreationTime` | timestamp |  | A timestamp that shows when the endpoint was created. |
| `LastModifiedTime` | timestamp |  | A timestamp that shows when the endpoint was last modified. |
| `LastDeploymentConfig` | [DeploymentConfig](shapes-10.md#deploymentconfig) |  | The most recent deployment configuration for the endpoint. |
| `AsyncInferenceConfig` | [AsyncInferenceConfig](shapes-1.md#asyncinferenceconfig) |  | Returns the description of an endpoint configuration created using the [`CreateEndpointConfig`](https://docs.aws.amazon.com/sagemaker/latest/APIReference/API_CreateEndpointConfig.html) API. |
| `PendingDeploymentSummary` | [PendingDeploymentSummary](shapes-11.md#pendingdeploymentsummary) |  | Returns the summary of an in-progress deployment. This field is only returned when the endpoint is creating or updating with a new endpoint configuration. |
| `ExplainerConfig` | [ExplainerConfig](shapes-4.md#explainerconfig) |  | The configuration parameters for an explainer. |
| `ShadowProductionVariants` | list<[ProductionVariantSummary](shapes-11.md#productionvariantsummary)> | length 1.. | An array of [ProductionVariantSummary](https://docs.aws.amazon.com/sagemaker/latest/APIReference/API_ProductionVariantSummary.html) objects, one for each model that you want to host at this endpoint in shadow mode with production traffic replicated from the model specified on `ProductionVariants`. |
| `MetricsConfig` | [MetricsConfig](shapes-6.md#metricsconfig) |  | The configuration parameters for utilization metrics. |
| `TracingConfig` | [TracingConfig](shapes-10.md#tracingconfig) |  | The tracing configuration of the endpoint, if its endpoint configuration sets one. |
| `CrossRegionTrafficConfig` | [CrossRegionTrafficConfig](shapes-3.md#crossregiontrafficconfig) |  | The cross-Region traffic cap, if the endpoint configuration sets one. |

### `DescribeEndpointConfig`

- Returns the description of an endpoint configuration created using the `CreateEndpointConfig` API.
- HTTP: `POST /` with `X-Amz-Target: SageMaker.DescribeEndpointConfig`
- CLI: `aws sagemaker describe-endpoint-config`
- boto3: `describe_endpoint_config` (client `sagemaker`)
- IAM actions: `sagemaker:DescribeEndpointConfig`

Request (`DescribeEndpointConfigInput`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `EndpointConfigName` | string | yes | length 0..63; pattern `^[a-zA-Z0-9](-*[a-zA-Z0-9]){0,62}$` | The name of the endpoint configuration. |

Response (`DescribeEndpointConfigOutput`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `EndpointConfigName` | string | length 0..63; pattern `^[a-zA-Z0-9](-*[a-zA-Z0-9]){0,62}$` | Name of the SageMaker endpoint configuration. |
| `EndpointConfigArn` | string | length 20..2048; pattern `^arn:aws[a-z\-]*:sagemaker:[a-z0-9\-]*:[0-9]{12}:endpoint-config/` | The Amazon Resource Name (ARN) of the endpoint configuration. |
| `ProductionVariants` | list<[ProductionVariant](shapes-9.md#productionvariant)> | length 1..10 | An array of `ProductionVariant` objects, one for each model that you want to host at this endpoint. |
| `DataCaptureConfig` | [DataCaptureConfig](shapes-3.md#datacaptureconfig) |  |  |
| `KmsKeyId` | string | length 0..2048; pattern `^[a-zA-Z0-9:/_-]*$` | Amazon Web Services KMS key ID Amazon SageMaker uses to encrypt data when storing it on the ML storage volume attached to the instance. |
| `CreationTime` | timestamp |  | A timestamp that shows when the endpoint configuration was created. |
| `AsyncInferenceConfig` | [AsyncInferenceConfig](shapes-1.md#asyncinferenceconfig) |  | Returns the description of an endpoint configuration created using the [`CreateEndpointConfig`](https://docs.aws.amazon.com/sagemaker/latest/APIReference/API_CreateEndpointConfig.html) API. |
| `ExplainerConfig` | [ExplainerConfig](shapes-4.md#explainerconfig) |  | The configuration parameters for an explainer. |
| `ShadowProductionVariants` | list<[ProductionVariant](shapes-9.md#productionvariant)> | length 1..10 | An array of `ProductionVariant` objects, one for each model that you want to host at this endpoint in shadow mode with production traffic replicated from the model specified on `ProductionVariants`. |
| `ExecutionRoleArn` | string | length 20..2048; pattern `^arn:aws[a-z\-]*:iam::\d{12}:role/?[a-zA-Z_0-9+=,.@\-_/]+$` | The Amazon Resource Name (ARN) of the IAM role that you assigned to the endpoint configuration. |
| `VpcConfig` | [VpcConfig](shapes-12.md#vpcconfig) |  |  |
| `EnableNetworkIsolation` | boolean |  | Indicates whether all model containers deployed to the endpoint are isolated. If they are, no inbound or outbound network calls can be made to or from the model containers. |
| `MetricsConfig` | [MetricsConfig](shapes-6.md#metricsconfig) |  | The configuration parameters for utilization metrics. |
| `TracingConfig` | [TracingConfig](shapes-10.md#tracingconfig) |  | The tracing configuration, if the endpoint configuration sets one. |
| `CrossRegionTrafficConfig` | [CrossRegionTrafficConfig](shapes-3.md#crossregiontrafficconfig) |  | The cross-Region traffic cap, if the endpoint configuration sets one. |

### `DescribeExperiment`

- Provides a list of an experiment's properties.
- HTTP: `POST /` with `X-Amz-Target: SageMaker.DescribeExperiment`
- CLI: `aws sagemaker describe-experiment`
- boto3: `describe_experiment` (client `sagemaker`)
- IAM actions: `sagemaker:DescribeExperiment`

Request (`DescribeExperimentRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `ExperimentName` | string | yes | length 1..120; pattern `^[a-zA-Z0-9](-*[a-zA-Z0-9]){0,119}$` | The name of the experiment to describe. |

Response (`DescribeExperimentResponse`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `ExperimentName` | string | length 1..120; pattern `^[a-zA-Z0-9](-*[a-zA-Z0-9]){0,119}$` | The name of the experiment. |
| `ExperimentArn` | string | length 0..256; pattern `^arn:aws[a-z\-]*:sagemaker:[a-z0-9\-]*:[0-9]{12}:experiment/` | The Amazon Resource Name (ARN) of the experiment. |
| `DisplayName` | string | length 1..120; pattern `^[a-zA-Z0-9](-*[a-zA-Z0-9]){0,119}$` | The name of the experiment as displayed. If `DisplayName` isn't specified, `ExperimentName` is displayed. |
| `Source` | [ExperimentSource](shapes-4.md#experimentsource) |  | The Amazon Resource Name (ARN) of the source and, optionally, the type. |
| `Description` | string | length 0..3072; pattern `.*` | The description of the experiment. |
| `CreationTime` | timestamp |  | When the experiment was created. |
| `CreatedBy` | [UserContext](shapes-11.md#usercontext) |  | Who created the experiment. |
| `LastModifiedTime` | timestamp |  | When the experiment was last modified. |
| `LastModifiedBy` | [UserContext](shapes-11.md#usercontext) |  | Who last modified the experiment. |

Errors: [`ResourceNotFound`](shapes-8.md#resourcenotfound)

### `DescribeFeatureGroup`

- Use this operation to describe a `FeatureGroup`. The response includes information on the creation time, `FeatureGroup` name, the unique identifier for each `FeatureGroup`, and more.
- HTTP: `POST /` with `X-Amz-Target: SageMaker.DescribeFeatureGroup`
- CLI: `aws sagemaker describe-feature-group`
- boto3: `describe_feature_group` (client `sagemaker`)
- IAM actions: `sagemaker:DescribeFeatureGroup`

Request (`DescribeFeatureGroupRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `FeatureGroupName` | string | yes | length 1..256; pattern `^(arn:aws[a-z\-]*:sagemaker:[a-z0-9\-]*:[0-9]{12}:feature-group\/)?([a-zA-Z0-9]([_-]*[a-zA-Z0-9]){0,63})$` | The name or Amazon Resource Name (ARN) of the `FeatureGroup` you want described. |
| `NextToken` | string | no | length 0..8192; pattern `.*` | A token to resume pagination of the list of `Features` (`FeatureDefinitions`). 2,500 `Features` are returned by default. |

Response (`DescribeFeatureGroupResponse`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `FeatureGroupArn` | string | length 0..256; pattern `^arn:aws[a-z\-]*:sagemaker:[a-z0-9\-]*:[0-9]{12}:feature-group/` | The Amazon Resource Name (ARN) of the `FeatureGroup`. |
| `FeatureGroupName` | string | length 1..64; pattern `^[a-zA-Z0-9]([_-]*[a-zA-Z0-9]){0,63}$` | he name of the `FeatureGroup`. |
| `RecordIdentifierFeatureName` | string | length 1..64; pattern `^[a-zA-Z0-9]([-_]*[a-zA-Z0-9]){0,63}$` | The name of the `Feature` used for `RecordIdentifier`, whose value uniquely identifies a record stored in the feature store. |
| `EventTimeFeatureName` | string | length 1..64; pattern `^[a-zA-Z0-9]([-_]*[a-zA-Z0-9]){0,63}$` | The name of the feature that stores the `EventTime` of a Record in a `FeatureGroup`.<br>An `EventTime` is a point in time when a new event occurs that corresponds to the creation or update of a `Record` in a `FeatureGroup`. All `Records` in the `FeatureGroup` have a corresponding `EventTime`. |
| `FeatureDefinitions` | list<[FeatureDefinition](shapes-11.md#featuredefinition)> | length 1..2500 | A list of the `Features` in the `FeatureGroup`. Each feature is defined by a `FeatureName` and `FeatureType`. |
| `CreationTime` | timestamp |  | A timestamp indicating when SageMaker created the `FeatureGroup`. |
| `LastModifiedTime` | timestamp |  | A timestamp indicating when the feature group was last updated. |
| `OnlineStoreConfig` | [OnlineStoreConfig](shapes-11.md#onlinestoreconfig) |  | The configuration for the `OnlineStore`. |
| `OfflineStoreConfig` | [OfflineStoreConfig](shapes-10.md#offlinestoreconfig) |  | The configuration of the offline store. It includes the following configurations:<br>- Amazon S3 location of the offline store.<br>- Configuration of the Glue data catalog.<br>- Table format of the offline store.<br>- Option to disable the automatic creation of a Glue table for the offline store.<br>- Encryption configuration. |
| `ThroughputConfig` | [ThroughputConfigDescription](shapes-10.md#throughputconfigdescription) |  |  |
| `RoleArn` | string | length 20..2048; pattern `^arn:aws[a-z\-]*:iam::\d{12}:role/?[a-zA-Z_0-9+=,.@\-_/]+$` | The Amazon Resource Name (ARN) of the IAM execution role used to persist data into the OfflineStore if an OfflineStoreConfig is provided. |
| `FeatureGroupStatus` | [FeatureGroupStatus](shapes-4.md#featuregroupstatus) |  | The status of the feature group. |
| `OfflineStoreStatus` | [OfflineStoreStatus](shapes-7.md#offlinestorestatus) |  | The status of the `OfflineStore`. Notifies you if replicating data into the `OfflineStore` has failed. Returns either: `Active` or `Blocked` |
| `LastUpdateStatus` | [LastUpdateStatus](shapes-5.md#lastupdatestatus) |  | A value indicating whether the update made to the feature group was successful. |
| `FailureReason` | string | length 0..1024 | The reason that the `FeatureGroup` failed to be replicated in the `OfflineStore`. This is failure can occur because:<br>- The `FeatureGroup` could not be created in the `OfflineStore`.<br>- The `FeatureGroup` could not be deleted from the `OfflineStore`. |
| `Description` | string | length 0..128 | A free form description of the feature group. |
| `NextToken` | string | length 0..8192; pattern `.*` | A token to resume pagination of the list of `Features` (`FeatureDefinitions`). |
| `OnlineStoreTotalSizeBytes` | long |  | The size of the `OnlineStore` in bytes. |

Errors: [`ResourceNotFound`](shapes-8.md#resourcenotfound)

### `DescribeFeatureMetadata`

- Shows the metadata for a feature within a feature group.
- HTTP: `POST /` with `X-Amz-Target: SageMaker.DescribeFeatureMetadata`
- CLI: `aws sagemaker describe-feature-metadata`
- boto3: `describe_feature_metadata` (client `sagemaker`)
- IAM actions: `sagemaker:DescribeFeatureMetadata`

Request (`DescribeFeatureMetadataRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `FeatureGroupName` | string | yes | length 1..256; pattern `^(arn:aws[a-z\-]*:sagemaker:[a-z0-9\-]*:[0-9]{12}:feature-group\/)?([a-zA-Z0-9]([_-]*[a-zA-Z0-9]){0,63})$` | The name or Amazon Resource Name (ARN) of the feature group containing the feature. |
| `FeatureName` | string | yes | length 1..64; pattern `^[a-zA-Z0-9]([-_]*[a-zA-Z0-9]){0,63}$` | The name of the feature. |

Response (`DescribeFeatureMetadataResponse`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `FeatureGroupArn` | string | length 0..256; pattern `^arn:aws[a-z\-]*:sagemaker:[a-z0-9\-]*:[0-9]{12}:feature-group/` | The Amazon Resource Number (ARN) of the feature group that contains the feature. |
| `FeatureGroupName` | string | length 1..64; pattern `^[a-zA-Z0-9]([_-]*[a-zA-Z0-9]){0,63}$` | The name of the feature group that you've specified. |
| `FeatureName` | string | length 1..64; pattern `^[a-zA-Z0-9]([-_]*[a-zA-Z0-9]){0,63}$` | The name of the feature that you've specified. |
| `FeatureType` | [FeatureType](shapes-4.md#featuretype) |  | The data type of the feature. |
| `CreationTime` | timestamp |  | A timestamp indicating when the feature was created. |
| `LastModifiedTime` | timestamp |  | A timestamp indicating when the metadata for the feature group was modified. For example, if you add a parameter describing the feature, the timestamp changes to reflect the last time you |
| `Description` | string | length 0..255; pattern `.*` | The description you added to describe the feature. |
| `Parameters` | list<[FeatureParameter](shapes-4.md#featureparameter)> | length 0..25 | The key-value pairs that you added to describe the feature. |

Errors: [`ResourceNotFound`](shapes-8.md#resourcenotfound)

### `DescribeFlowDefinition`

- Returns information about the specified flow definition.
- HTTP: `POST /` with `X-Amz-Target: SageMaker.DescribeFlowDefinition`
- CLI: `aws sagemaker describe-flow-definition`
- boto3: `describe_flow_definition` (client `sagemaker`)
- IAM actions: `sagemaker:DescribeFlowDefinition`

Request (`DescribeFlowDefinitionRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `FlowDefinitionName` | string | yes | length 1..63; pattern `^[a-z0-9](-*[a-z0-9]){0,62}$` | The name of the flow definition. |

Response (`DescribeFlowDefinitionResponse`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `FlowDefinitionArn` | string | length 0..1024; pattern `^arn:aws[a-z\-]*:sagemaker:[a-z0-9\-]+:[0-9]{12}:flow-definition/` | The Amazon Resource Name (ARN) of the flow defintion. |
| `FlowDefinitionName` | string | length 1..63; pattern `^[a-z0-9](-*[a-z0-9]){0,62}$` | The Amazon Resource Name (ARN) of the flow definition. |
| `FlowDefinitionStatus` | [FlowDefinitionStatus](shapes-4.md#flowdefinitionstatus) |  | The status of the flow definition. Valid values are listed below. |
| `CreationTime` | timestamp |  | The timestamp when the flow definition was created. |
| `HumanLoopRequestSource` | [HumanLoopRequestSource](shapes-4.md#humanlooprequestsource) |  | Container for configuring the source of human task requests. Used to specify if Amazon Rekognition or Amazon Textract is used as an integration source. |
| `HumanLoopActivationConfig` | [HumanLoopActivationConfig](shapes-4.md#humanloopactivationconfig) |  | An object containing information about what triggers a human review workflow. |
| `HumanLoopConfig` | [HumanLoopConfig](shapes-11.md#humanloopconfig) |  | An object containing information about who works on the task, the workforce task price, and other task details. |
| `OutputConfig` | [FlowDefinitionOutputConfig](shapes-4.md#flowdefinitionoutputconfig) |  | An object containing information about the output file. |
| `RoleArn` | string | length 20..2048; pattern `^arn:aws[a-z\-]*:iam::\d{12}:role/?[a-zA-Z_0-9+=,.@\-_/]+$` | The Amazon Resource Name (ARN) of the Amazon Web Services Identity and Access Management (IAM) execution role for the flow definition. |
| `FailureReason` | string | length 0..1024 | The reason your flow definition failed. |

Errors: [`ResourceNotFound`](shapes-8.md#resourcenotfound)

### `DescribeGlobalInferenceGateway`

- Retrieves information about a global inference gateway, including its status, endpoints, and routing configuration. To list the in-cluster inference gateways of the global inference gateway, use `ListInferenceGateways`. To read the tags of the global inference gateway, use `ListTags`.
- HTTP: `POST /` with `X-Amz-Target: SageMaker.DescribeGlobalInferenceGateway`
- CLI: `aws sagemaker describe-global-inference-gateway`
- boto3: `describe_global_inference_gateway` (client `sagemaker`)
- IAM actions: `sagemaker:DescribeGlobalInferenceGateway`
- Read-only

Request (`DescribeGlobalInferenceGatewayRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Identifier` | string | yes | length 1..2048 | The name, Amazon Resource Name (ARN), or ID of the global inference gateway. |

Response (`DescribeGlobalInferenceGatewayResponse`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `Arn` | string | length 1..2048; pattern `^arn:aws[a-z\-]*:sagemaker:[a-z0-9\-]+:[0-9]{12}:global-inference-gateway/[a-z0-9]{12}$` | The Amazon Resource Name (ARN) of the global inference gateway. |
| `Id` | string | length 12..12; pattern `^[a-z0-9]{12}$` | The ID of the global inference gateway. |
| `Name` | string | length 1..63; pattern `^[a-zA-Z0-9](-*[a-zA-Z0-9]){0,62}$` | The name of the global inference gateway. |
| `ExecutionRoleArn` | string | length 20..2048; pattern `^arn:aws[a-z\-]*:iam::[0-9]{12}:role/[\w+=,.@\-/]{1,1017}$` | The Amazon Resource Name (ARN) of the IAM role that the global inference gateway assumes to access your SageMaker HyperPod clusters. You can't change the role after you create the global inference gateway. |
| `Status` | [GlobalInferenceGatewayStatus](shapes-4.md#globalinferencegatewaystatus) |  | The status of the global inference gateway. |
| `EndpointUrl` | string | length 1..1024 | The URL that you use to invoke the global inference gateway. This value is set after the global inference gateway becomes `ACTIVE`. |
| `VpcEndpointServiceName` | string | length 1..1024 | The name of the VPC endpoint service to create an interface VPC endpoint (AWS PrivateLink) from, so that you can call `EndpointUrl` without going over the internet. This value is set after the global inference gateway becomes `ACTIVE`. |
| `Routing` | [GlobalInferenceGatewayRouting](shapes-4.md#globalinferencegatewayrouting) |  | The routing configuration of the global inference gateway. |
| `CreationTime` | timestamp |  | The time when the global inference gateway was created. |
| `FailureReason` | string | length 1..1024 | The reason that the global inference gateway failed. SageMaker returns this value only when the status is `FAILED`. |

Errors: [`ResourceNotFound`](shapes-8.md#resourcenotfound)

### `DescribeHub`

- Describes a hub.
- HTTP: `POST /` with `X-Amz-Target: SageMaker.DescribeHub`
- CLI: `aws sagemaker describe-hub`
- boto3: `describe_hub` (client `sagemaker`)
- IAM actions: `sagemaker:DescribeHub`

Request (`DescribeHubRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `HubName` | string | yes | pattern `^(arn:[a-z0-9-\.]{1,63}:sagemaker:\w+(?:-\w+)+:(\d{12}\|aws):hub\/)?[a-zA-Z0-9](-*[a-zA-Z0-9]){0,62}$` | The name of the hub to describe. |

Response (`DescribeHubResponse`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `HubName` | string | length 0..63; pattern `^[a-zA-Z0-9](-*[a-zA-Z0-9]){0,62}$` | The name of the hub. |
| `HubArn` | string | length 0..255; pattern `.*` | The Amazon Resource Name (ARN) of the hub. |
| `HubDisplayName` | string | length 0..255; pattern `.*` | The display name of the hub. |
| `HubDescription` | string | length 0..1023; pattern `.*` | A description of the hub. |
| `HubSearchKeywords` | list<string> | length 0..50 | The searchable keywords for the hub. |
| `S3StorageConfig` | [HubS3StorageConfig](shapes-4.md#hubs3storageconfig) |  | The Amazon S3 storage configuration for the hub. |
| `HubStatus` | [HubStatus](shapes-4.md#hubstatus) |  | The status of the hub. |
| `FailureReason` | string | length 0..1024 | The failure reason if importing hub content failed. |
| `CreationTime` | timestamp |  | The date and time that the hub was created. |
| `LastModifiedTime` | timestamp |  | The date and time that the hub was last modified. |
| `CreatedBy` | [UserContext](shapes-11.md#usercontext) |  | Information about the user who created the hub. |
| `LastModifiedBy` | [UserContext](shapes-11.md#usercontext) |  | Information about the user who last modified the hub. |

Errors: [`ResourceNotFound`](shapes-8.md#resourcenotfound)

### `DescribeHubContent`

- Describe the content of a hub.
- HTTP: `POST /` with `X-Amz-Target: SageMaker.DescribeHubContent`
- CLI: `aws sagemaker describe-hub-content`
- boto3: `describe_hub_content` (client `sagemaker`)
- IAM actions: `sagemaker:DescribeHubContent`

Request (`DescribeHubContentRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `HubName` | string | yes | pattern `^(arn:[a-z0-9-\.]{1,63}:sagemaker:\w+(?:-\w+)+:(\d{12}\|aws):hub\/)?[a-zA-Z0-9](-*[a-zA-Z0-9]){0,62}$` | The name of the hub that contains the content to describe. |
| `HubContentType` | [HubContentType](shapes-4.md#hubcontenttype) | yes |  | The type of content in the hub. |
| `HubContentName` | string | yes | length 0..63; pattern `^[a-zA-Z0-9](-*[a-zA-Z0-9]){0,62}$` | The name of the content to describe. |
| `HubContentVersion` | string | no | length 5..14; pattern `^\d{1,4}.\d{1,4}.\d{1,4}$` | The version of the content to describe. |

Response (`DescribeHubContentResponse`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `HubContentName` | string | length 0..63; pattern `^[a-zA-Z0-9](-*[a-zA-Z0-9]){0,62}$` | The name of the hub content. |
| `HubContentArn` | string | length 0..255; pattern `.*` | The Amazon Resource Name (ARN) of the hub content. |
| `HubContentVersion` | string | length 5..14; pattern `^\d{1,4}.\d{1,4}.\d{1,4}$` | The version of the hub content. |
| `HubContentType` | [HubContentType](shapes-4.md#hubcontenttype) |  | The type of hub content. |
| `DocumentSchemaVersion` | string | length 5..14; pattern `^\d{1,4}.\d{1,4}.\d{1,4}$` | The document schema version for the hub content. |
| `HubName` | string | length 0..63; pattern `^[a-zA-Z0-9](-*[a-zA-Z0-9]){0,62}$` | The name of the hub that contains the content. |
| `HubArn` | string | length 0..255; pattern `.*` | The Amazon Resource Name (ARN) of the hub that contains the content. |
| `HubContentDisplayName` | string | length 0..255; pattern `.*` | The display name of the hub content. |
| `HubContentDescription` | string | length 0..1023; pattern `.*` | A description of the hub content. |
| `HubContentMarkdown` | string | length 0..170391 | A string that provides a description of the hub content. This string can include links, tables, and standard markdown formating. |
| `HubContentDocument` | string | length 0..327680; pattern `.*` | The hub content document that describes information about the hub content such as type, associated containers, scripts, and more. |
| `SageMakerPublicHubContentArn` | string | length 0..255; pattern `^arn:[a-z0-9-\.]{1,63}:sagemaker:\w+(?:-\w+)+:aws:hub-content\/[a-zA-Z0-9](-*[a-zA-Z0-9]){0,62}\/Model\/[a-zA-Z0-9](-*[a-zA-Z0-9]){0,63}$` | The ARN of the public hub content. |
| `ReferenceMinVersion` | string | length 5..14; pattern `^\d{1,4}.\d{1,4}.\d{1,4}$` | The minimum version of the hub content. |
| `SupportStatus` | [HubContentSupportStatus](shapes-4.md#hubcontentsupportstatus) |  | The support status of the hub content. |
| `HubContentSearchKeywords` | list<string> | length 0..50 | The searchable keywords for the hub content. |
| `HubContentDependencies` | list<[HubContentDependency](shapes-4.md#hubcontentdependency)> | length 0..50 | The location of any dependencies that the hub content has, such as scripts, model artifacts, datasets, or notebooks. |
| `HubContentStatus` | [HubContentStatus](shapes-4.md#hubcontentstatus) |  | The status of the hub content. |
| `FailureReason` | string | length 0..1024 | The failure reason if importing hub content failed. |
| `CreationTime` | timestamp |  | The date and time that hub content was created. |
| `LastModifiedTime` | timestamp |  | The last modified time of the hub content. |
| `CreatedBy` | [UserContext](shapes-11.md#usercontext) |  | Information about the user who created the hub content. |
| `LastModifiedBy` | [UserContext](shapes-11.md#usercontext) |  | Information about the user who last modified the hub content. |

Errors: [`ResourceNotFound`](shapes-8.md#resourcenotfound)

### `DescribeHumanTaskUi`

- Returns information about the requested human task user interface (worker task template).
- HTTP: `POST /` with `X-Amz-Target: SageMaker.DescribeHumanTaskUi`
- CLI: `aws sagemaker describe-human-task-ui`
- boto3: `describe_human_task_ui` (client `sagemaker`)
- IAM actions: `sagemaker:DescribeHumanTaskUi`

Request (`DescribeHumanTaskUiRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `HumanTaskUiName` | string | yes | length 1..63; pattern `^[a-z0-9](-*[a-z0-9])*$` | The name of the human task user interface (worker task template) you want information about. |

Response (`DescribeHumanTaskUiResponse`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `HumanTaskUiArn` | string | length 0..1024; pattern `^arn:aws[a-z\-]*:sagemaker:[a-z0-9\-]+:[0-9]{12}:human-task-ui/` | The Amazon Resource Name (ARN) of the human task user interface (worker task template). |
| `HumanTaskUiName` | string | length 1..63; pattern `^[a-z0-9](-*[a-z0-9])*$` | The name of the human task user interface (worker task template). |
| `HumanTaskUiStatus` | [HumanTaskUiStatus](shapes-4.md#humantaskuistatus) |  | The status of the human task user interface (worker task template). Valid values are listed below. |
| `CreationTime` | timestamp |  | The timestamp when the human task user interface was created. |
| `UiTemplate` | [UiTemplateInfo](shapes-11.md#uitemplateinfo) |  |  |

Errors: [`ResourceNotFound`](shapes-8.md#resourcenotfound)

### `DescribeHyperParameterTuningJob`

- Returns a description of a hyperparameter tuning job, depending on the fields selected. These fields can include the name, Amazon Resource Name (ARN), job status of your tuning job and more.
- HTTP: `POST /` with `X-Amz-Target: SageMaker.DescribeHyperParameterTuningJob`
- CLI: `aws sagemaker describe-hyper-parameter-tuning-job`
- boto3: `describe_hyper_parameter_tuning_job` (client `sagemaker`)
- IAM actions: `sagemaker:DescribeHyperParameterTuningJob`

Request (`DescribeHyperParameterTuningJobRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `HyperParameterTuningJobName` | string | yes | length 1..32; pattern `^[a-zA-Z0-9](-*[a-zA-Z0-9]){0,31}$` | The name of the tuning job. |

Response (`DescribeHyperParameterTuningJobResponse`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `HyperParameterTuningJobName` | string | length 1..32; pattern `^[a-zA-Z0-9](-*[a-zA-Z0-9]){0,31}$` | The name of the hyperparameter tuning job. |
| `HyperParameterTuningJobArn` | string | length 0..256; pattern `^arn:aws[a-z\-]*:sagemaker:[a-z0-9\-]*:[0-9]{12}:hyper-parameter-tuning-job/` | The Amazon Resource Name (ARN) of the tuning job. |
| `HyperParameterTuningJobConfig` | [HyperParameterTuningJobConfig](shapes-11.md#hyperparametertuningjobconfig) |  | The [HyperParameterTuningJobConfig](https://docs.aws.amazon.com/sagemaker/latest/APIReference/API_HyperParameterTuningJobConfig.html) object that specifies the configuration of the tuning job. |
| `TrainingJobDefinition` | [HyperParameterTrainingJobDefinition](shapes-12.md#hyperparametertrainingjobdefinition) |  | The [HyperParameterTrainingJobDefinition](https://docs.aws.amazon.com/sagemaker/latest/APIReference/API_HyperParameterTrainingJobDefinition.html) object that specifies the definition of the training jobs that this tuning job launches. |
| `TrainingJobDefinitions` | list<[HyperParameterTrainingJobDefinition](shapes-12.md#hyperparametertrainingjobdefinition)> | length 1..10 | A list of the [HyperParameterTrainingJobDefinition](https://docs.aws.amazon.com/sagemaker/latest/APIReference/API_HyperParameterTrainingJobDefinition.html) objects launched for this tuning job. |
| `HyperParameterTuningJobStatus` | [HyperParameterTuningJobStatus](shapes-4.md#hyperparametertuningjobstatus) |  | The status of the tuning job. |
| `CreationTime` | timestamp |  | The date and time that the tuning job started. |
| `HyperParameterTuningEndTime` | timestamp |  | The date and time that the tuning job ended. |
| `LastModifiedTime` | timestamp |  | The date and time that the status of the tuning job was modified. |
| `TrainingJobStatusCounters` | [TrainingJobStatusCounters](shapes-10.md#trainingjobstatuscounters) |  | The [TrainingJobStatusCounters](https://docs.aws.amazon.com/sagemaker/latest/APIReference/API_TrainingJobStatusCounters.html) object that specifies the number of training jobs, categorized by status, that this tuning job launched. |
| `ObjectiveStatusCounters` | [ObjectiveStatusCounters](shapes-7.md#objectivestatuscounters) |  | The [ObjectiveStatusCounters](https://docs.aws.amazon.com/sagemaker/latest/APIReference/API_ObjectiveStatusCounters.html) object that specifies the number of training jobs, categorized by the status of their final objective metric, that this tuning job launched. |
| `BestTrainingJob` | [HyperParameterTrainingJobSummary](shapes-10.md#hyperparametertrainingjobsummary) |  | A [TrainingJobSummary](https://docs.aws.amazon.com/sagemaker/latest/APIReference/API_TrainingJobSummary.html) object that describes the training job that completed with the best current [HyperParameterTuningJobObjective](https://docs.aws.amazon.com/sagemaker/latest/APIReference/API_HyperParameterTuningJobObjective.html). |
| `OverallBestTrainingJob` | [HyperParameterTrainingJobSummary](shapes-10.md#hyperparametertrainingjobsummary) |  | If the hyperparameter tuning job is an warm start tuning job with a `WarmStartType` of `IDENTICAL_DATA_AND_ALGORITHM`, this is the [TrainingJobSummary](https://docs.aws.amazon.com/sagemaker/latest/APIReference/API_TrainingJobSummary.html) for the training job with the best objective metric value of all training jobs launched by this tuning job and all parent jobs specified for the warm start tuning job. |
| `WarmStartConfig` | [HyperParameterTuningJobWarmStartConfig](shapes-7.md#hyperparametertuningjobwarmstartconfig) |  | The configuration for starting the hyperparameter parameter tuning job using one or more previous tuning jobs as a starting point. The results of previous tuning jobs are used to inform which combinations of hyperparameters to search over in the new tuning job. |
| `Autotune` | [Autotune](shapes-2.md#autotune) |  | A flag to indicate if autotune is enabled for the hyperparameter tuning job. |
| `FailureReason` | string | length 0..1024 | If the tuning job failed, the reason it failed. |
| `TuningJobCompletionDetails` | [HyperParameterTuningJobCompletionDetails](shapes-4.md#hyperparametertuningjobcompletiondetails) |  | Tuning job completion information returned as the response from a hyperparameter tuning job. This information tells if your tuning job has or has not converged. It also includes the number of training jobs that have not improved model performance as evaluated against the objective function. |
| `ConsumedResources` | [HyperParameterTuningJobConsumedResources](shapes-4.md#hyperparametertuningjobconsumedresources) |  |  |

Errors: [`ResourceNotFound`](shapes-8.md#resourcenotfound)

### `DescribeImage`

- Describes a SageMaker AI image.
- HTTP: `POST /` with `X-Amz-Target: SageMaker.DescribeImage`
- CLI: `aws sagemaker describe-image`
- boto3: `describe_image` (client `sagemaker`)
- IAM actions: `sagemaker:DescribeImage`

Request (`DescribeImageRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `ImageName` | string | yes | length 1..63; pattern `^[a-zA-Z0-9]([-.]?[a-zA-Z0-9]){0,62}$` | The name of the image to describe. |

Response (`DescribeImageResponse`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `CreationTime` | timestamp |  | When the image was created. |
| `Description` | string | length 1..512; pattern `.*` | The description of the image. |
| `DisplayName` | string | length 1..128; pattern `^\S(.*\S)?$` | The name of the image as displayed. |
| `FailureReason` | string | length 0..1024 | When a create, update, or delete operation fails, the reason for the failure. |
| `ImageArn` | string | length 0..256; pattern `^arn:aws(-[\w]+)*:sagemaker:.+:[0-9]{12}:image/[a-zA-Z0-9]([-.]?[a-zA-Z0-9])*$` | The ARN of the image. |
| `ImageName` | string | length 1..63; pattern `^[a-zA-Z0-9]([-.]?[a-zA-Z0-9]){0,62}$` | The name of the image. |
| `ImageStatus` | [ImageStatus](shapes-4.md#imagestatus) |  | The status of the image. |
| `LastModifiedTime` | timestamp |  | When the image was last modified. |
| `RoleArn` | string | length 20..2048; pattern `^arn:aws[a-z\-]*:iam::\d{12}:role/?[a-zA-Z_0-9+=,.@\-_/]+$` | The ARN of the IAM role that enables Amazon SageMaker AI to perform tasks on your behalf. |

Errors: [`ResourceNotFound`](shapes-8.md#resourcenotfound)

### `DescribeImageVersion`

- Describes a version of a SageMaker AI image.
- HTTP: `POST /` with `X-Amz-Target: SageMaker.DescribeImageVersion`
- CLI: `aws sagemaker describe-image-version`
- boto3: `describe_image_version` (client `sagemaker`)
- IAM actions: `sagemaker:DescribeImageVersion`

Request (`DescribeImageVersionRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `ImageName` | string | yes | length 1..63; pattern `^[a-zA-Z0-9]([-.]?[a-zA-Z0-9]){0,62}$` | The name of the image. |
| `Version` | integer | no | range 0.. | The version of the image. If not specified, the latest version is described. |
| `Alias` | string | no | length 1..128; pattern `^(?!^[.-])^([a-zA-Z0-9-_.]+)$` | The alias of the image version. |

Response (`DescribeImageVersionResponse`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `BaseImage` | string | length 1..255; pattern `.*` | The registry path of the container image on which this image version is based. |
| `ContainerImage` | string | length 1..255 | The registry path of the container image that contains this image version. |
| `CreationTime` | timestamp |  | When the version was created. |
| `FailureReason` | string | length 0..1024 | When a create or delete operation fails, the reason for the failure. |
| `ImageArn` | string | length 0..256; pattern `^arn:aws(-[\w]+)*:sagemaker:.+:[0-9]{12}:image/[a-zA-Z0-9]([-.]?[a-zA-Z0-9])*$` | The ARN of the image the version is based on. |
| `ImageVersionArn` | string | length 0..256; pattern `^(arn:aws(-[\w]+)*:sagemaker:.+:[0-9]{12}:image-version/[a-z0-9]([-.]?[a-z0-9])*/[0-9]+\|None)$` | The ARN of the version. |
| `ImageVersionStatus` | [ImageVersionStatus](shapes-4.md#imageversionstatus) |  | The status of the version. |
| `LastModifiedTime` | timestamp |  | When the version was last modified. |
| `Version` | integer | range 0.. | The version number. |
| `VendorGuidance` | [VendorGuidance](shapes-11.md#vendorguidance) |  | The stability of the image version specified by the maintainer.<br>- `NOT_PROVIDED`: The maintainers did not provide a status for image version stability.<br>- `STABLE`: The image version is stable.<br>- `TO_BE_ARCHIVED`: The image version is set to be archived. Custom image versions that are set to be archived are automatically archived after three months.<br>- `ARCHIVED`: The image version is archived. Archived image versions are not searchable and are no longer actively supported. |
| `JobType` | [JobType](shapes-5.md#jobtype) |  | Indicates SageMaker AI job type compatibility.<br>- `TRAINING`: The image version is compatible with SageMaker AI training jobs.<br>- `INFERENCE`: The image version is compatible with SageMaker AI inference jobs.<br>- `NOTEBOOK_KERNEL`: The image version is compatible with SageMaker AI notebook kernels. |
| `MLFramework` | string | length 1..128; pattern `^[a-zA-Z]+ ?\d+\.\d+(\.\d+)?$` | The machine learning framework vended in the image version. |
| `ProgrammingLang` | string | length 1..128; pattern `^[a-zA-Z]+ ?\d+\.\d+(\.\d+)?$` | The supported programming language and its version. |
| `Processor` | [Processor](shapes-8.md#processor) |  | Indicates CPU or GPU compatibility.<br>- `CPU`: The image version is compatible with CPU.<br>- `GPU`: The image version is compatible with GPU. |
| `Horovod` | boolean |  | Indicates Horovod compatibility. |
| `ReleaseNotes` | string | length 1..255; pattern `.*` | The maintainer description of the image version. |

Errors: [`ResourceNotFound`](shapes-8.md#resourcenotfound)

### `DescribeInferenceComponent`

- Returns information about an inference component.
- HTTP: `POST /` with `X-Amz-Target: SageMaker.DescribeInferenceComponent`
- CLI: `aws sagemaker describe-inference-component`
- boto3: `describe_inference_component` (client `sagemaker`)
- IAM actions: `sagemaker:DescribeInferenceComponent`

Request (`DescribeInferenceComponentInput`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `InferenceComponentName` | string | yes | length 0..63; pattern `^[a-zA-Z0-9]([\-a-zA-Z0-9]*[a-zA-Z0-9])?$` | The name of the inference component. |

Response (`DescribeInferenceComponentOutput`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `InferenceComponentName` | string | length 0..63; pattern `^[a-zA-Z0-9]([\-a-zA-Z0-9]*[a-zA-Z0-9])?$` | The name of the inference component. |
| `InferenceComponentArn` | string | length 20..2048 | The Amazon Resource Name (ARN) of the inference component. |
| `EndpointName` | string | length 0..63; pattern `^[a-zA-Z0-9](-*[a-zA-Z0-9]){0,62}$` | The name of the endpoint that hosts the inference component. |
| `EndpointArn` | string | length 20..2048; pattern `^arn:aws[a-z\-]*:sagemaker:[a-z0-9\-]*:[0-9]{12}:endpoint/` | The Amazon Resource Name (ARN) of the endpoint that hosts the inference component. |
| `VariantName` | string | length 0..63; pattern `^[a-zA-Z0-9](-*[a-zA-Z0-9]){0,62}$` | The name of the production variant that hosts the inference component. |
| `FailureReason` | string | length 0..1024 | If the inference component status is `Failed`, the reason for the failure. |
| `Specification` | [InferenceComponentSpecificationSummary](shapes-8.md#inferencecomponentspecificationsummary) |  | Details about the resources that are deployed with this inference component. |
| `Specifications` | list<[InferenceComponentSpecificationSummary](shapes-8.md#inferencecomponentspecificationsummary)> | length 1.. | A list of specification summaries for the inference component, one per instance type. This parameter is populated when the inference component was created with multiple specifications. When this parameter is populated, the singular `Specification` parameter is not returned. |
| `RuntimeConfig` | [InferenceComponentRuntimeConfigSummary](shapes-8.md#inferencecomponentruntimeconfigsummary) |  | Details about the runtime settings for the model that is deployed with the inference component. |
| `CreationTime` | timestamp |  | The time when the inference component was created. |
| `LastModifiedTime` | timestamp |  | The time when the inference component was last updated. |
| `InferenceComponentStatus` | [InferenceComponentStatus](shapes-5.md#inferencecomponentstatus) |  | The status of the inference component. |
| `LastDeploymentConfig` | [InferenceComponentDeploymentConfig](shapes-4.md#inferencecomponentdeploymentconfig) |  | The deployment and rollback settings that you assigned to the inference component. |

### `DescribeInferenceExperiment`

- Returns details about an inference experiment.
- HTTP: `POST /` with `X-Amz-Target: SageMaker.DescribeInferenceExperiment`
- CLI: `aws sagemaker describe-inference-experiment`
- boto3: `describe_inference_experiment` (client `sagemaker`)
- IAM actions: `sagemaker:DescribeInferenceExperiment`

Request (`DescribeInferenceExperimentRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Name` | string | yes | length 1..120; pattern `^[a-zA-Z0-9](-*[a-zA-Z0-9]){0,119}$` | The name of the inference experiment to describe. |

Response (`DescribeInferenceExperimentResponse`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `Arn` | string | length 0..256; pattern `^arn:aws[a-z\-]*:sagemaker:[a-z0-9\-]*:[0-9]{12}:inference-experiment/` | The ARN of the inference experiment being described. |
| `Name` | string | length 1..120; pattern `^[a-zA-Z0-9](-*[a-zA-Z0-9]){0,119}$` | The name of the inference experiment. |
| `Type` | [InferenceExperimentType](shapes-5.md#inferenceexperimenttype) |  | The type of the inference experiment. |
| `Schedule` | [InferenceExperimentSchedule](shapes-5.md#inferenceexperimentschedule) |  | The duration for which the inference experiment ran or will run. |
| `Status` | [InferenceExperimentStatus](shapes-5.md#inferenceexperimentstatus) |  | The status of the inference experiment. The following are the possible statuses for an inference experiment:<br>- `Creating` - Amazon SageMaker is creating your experiment.<br>- `Created` - Amazon SageMaker has finished the creation of your experiment and will begin the experiment at the scheduled time.<br>- `Updating` - When you make changes to your experiment, your experiment shows as updating.<br>- `Starting` - Amazon SageMaker is beginning your experiment.<br>- `Running` - Your experiment is in progress.<br>- `Stopping` - Amazon SageMaker is stopping your experiment.<br>- `Completed` - Your experiment has completed.<br>- `Cancelled` - When you conclude your experiment early using the [StopInferenceExperiment](https://docs.aws.amazon.com/sagemaker/latest/APIReference/API_StopInferenceExperiment.html) API, or if any operation fails with an unexpected error, it shows as cancelled. |
| `StatusReason` | string | length 0..1024; pattern `.*` | The error message or client-specified `Reason` from the [StopInferenceExperiment](https://docs.aws.amazon.com/sagemaker/latest/APIReference/API_StopInferenceExperiment.html) API, that explains the status of the inference experiment. |
| `Description` | string | length 0..1024; pattern `.*` | The description of the inference experiment. |
| `CreationTime` | timestamp |  | The timestamp at which you created the inference experiment. |
| `CompletionTime` | timestamp |  | The timestamp at which the inference experiment was completed. |
| `LastModifiedTime` | timestamp |  | The timestamp at which you last modified the inference experiment. |
| `RoleArn` | string | length 20..2048; pattern `^arn:aws[a-z\-]*:iam::\d{12}:role/?[a-zA-Z_0-9+=,.@\-_/]+$` | The ARN of the IAM role that Amazon SageMaker can assume to access model artifacts and container images, and manage Amazon SageMaker Inference endpoints for model deployment. |
| `EndpointMetadata` | [EndpointMetadata](shapes-3.md#endpointmetadata) |  | The metadata of the endpoint on which the inference experiment ran. |
| `ModelVariants` | list<[ModelVariantConfigSummary](shapes-8.md#modelvariantconfigsummary)> |  | An array of `ModelVariantConfigSummary` objects. There is one for each variant in the inference experiment. Each `ModelVariantConfigSummary` object in the array describes the infrastructure configuration for deploying the corresponding variant. |
| `DataStorageConfig` | [InferenceExperimentDataStorageConfig](shapes-5.md#inferenceexperimentdatastorageconfig) |  | The Amazon S3 location and configuration for storing inference request and response data. |
| `ShadowModeConfig` | [ShadowModeConfig](shapes-9.md#shadowmodeconfig) |  | The configuration of `ShadowMode` inference experiment type, which shows the production variant that takes all the inference requests, and the shadow variant to which Amazon SageMaker replicates a percentage of the inference requests. For the shadow variant it also shows the percentage of requests that Amazon SageMaker replicates. |
| `KmsKey` | string | length 0..2048; pattern `^[a-zA-Z0-9:/_-]*$` | The Amazon Web Services Key Management Service (Amazon Web Services KMS) key that Amazon SageMaker uses to encrypt data on the storage volume attached to the ML compute instance that hosts the endpoint. For more information, see [CreateInferenceExperiment](https://docs.aws.amazon.com/sagemaker/latest/APIReference/API_CreateInferenceExperiment.html). |

Errors: [`ResourceNotFound`](shapes-8.md#resourcenotfound)

### `DescribeInferenceRecommendationsJob`

- Provides the results of the Inference Recommender job. One or more recommendation jobs are returned.
- HTTP: `POST /` with `X-Amz-Target: SageMaker.DescribeInferenceRecommendationsJob`
- CLI: `aws sagemaker describe-inference-recommendations-job`
- boto3: `describe_inference_recommendations_job` (client `sagemaker`)
- IAM actions: `sagemaker:DescribeInferenceRecommendationsJob`

Request (`DescribeInferenceRecommendationsJobRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `JobName` | string | yes | length 1..64; pattern `^[a-zA-Z0-9](-*[a-zA-Z0-9]){0,63}$` | The name of the job. The name must be unique within an Amazon Web Services Region in the Amazon Web Services account. |

Response (`DescribeInferenceRecommendationsJobResponse`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `JobName` | string | length 1..64; pattern `^[a-zA-Z0-9](-*[a-zA-Z0-9]){0,63}$` | The name of the job. The name must be unique within an Amazon Web Services Region in the Amazon Web Services account. |
| `JobDescription` | string | length 0..128 | The job description that you provided when you initiated the job. |
| `JobType` | [RecommendationJobType](shapes-8.md#recommendationjobtype) |  | The job type that you provided when you initiated the job. |
| `JobArn` | string | length 0..256; pattern `^arn:aws[a-z\-]*:sagemaker:[a-z0-9\-]*:[0-9]{12}:inference-recommendations-job/` | The Amazon Resource Name (ARN) of the job. |
| `RoleArn` | string | length 20..2048; pattern `^arn:aws[a-z\-]*:iam::\d{12}:role/?[a-zA-Z_0-9+=,.@\-_/]+$` | The Amazon Resource Name (ARN) of the Amazon Web Services Identity and Access Management (IAM) role you provided when you initiated the job. |
| `Status` | [RecommendationJobStatus](shapes-8.md#recommendationjobstatus) |  | The status of the job. |
| `CreationTime` | timestamp |  | A timestamp that shows when the job was created. |
| `CompletionTime` | timestamp |  | A timestamp that shows when the job completed. |
| `LastModifiedTime` | timestamp |  | A timestamp that shows when the job was last modified. |
| `FailureReason` | string | length 0..1024 | If the job fails, provides information why the job failed. |
| `InputConfig` | [RecommendationJobInputConfig](shapes-10.md#recommendationjobinputconfig) |  | Returns information about the versioned model package Amazon Resource Name (ARN), the traffic pattern, and endpoint configurations you provided when you initiated the job. |
| `StoppingConditions` | [RecommendationJobStoppingConditions](shapes-8.md#recommendationjobstoppingconditions) |  | The stopping conditions that you provided when you initiated the job. |
| `InferenceRecommendations` | list<[InferenceRecommendation](shapes-8.md#inferencerecommendation)> | length 1..10 | The recommendations made by Inference Recommender. |
| `EndpointPerformances` | list<[EndpointPerformance](shapes-5.md#endpointperformance)> | length 0..1 | The performance results from running an Inference Recommender job on an existing endpoint. |

Errors: [`ResourceNotFound`](shapes-8.md#resourcenotfound)

### `DescribeInferenceRouter`

- Returns information about an inference router, including the routing status of each destination.<br>SageMaker AI checks each destination with your permissions when you call this operation, so callers with different permissions can see a different `RoutingStatus`. To get the router's tags, use [ListTags](https://docs.aws.amazon.com/sagemaker/latest/APIReference/API_ListTags.html).
- HTTP: `POST /` with `X-Amz-Target: SageMaker.DescribeInferenceRouter`
- CLI: `aws sagemaker describe-inference-router`
- boto3: `describe_inference_router` (client `sagemaker`)
- IAM actions: `sagemaker:DescribeInferenceRouter`
- Read-only

Request (`DescribeInferenceRouterInput`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `InferenceRouterName` | string | yes | length 1..63; pattern `^[a-zA-Z0-9](-*[a-zA-Z0-9]){0,62}$` | The name of the inference router to describe. |

Response (`DescribeInferenceRouterOutput`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `InferenceRouterName` | string | length 1..63; pattern `^[a-zA-Z0-9](-*[a-zA-Z0-9]){0,62}$` | The name of the inference router. |
| `InferenceRouterArn` | string | length 20..2048; pattern `^arn:aws[a-z-]*:sagemaker:[a-z0-9-]+:[0-9]{12}:inference-router/[a-zA-Z0-9](-*[a-zA-Z0-9]){0,62}$` | The Amazon Resource Name (ARN) of the inference router. |
| `RoutingTargets` | list<[RoutingTarget](shapes-9.md#routingtarget)> | length 1..20 | The routing targets of the inference router. Each destination includes its `RoutingStatus`. You can send these routing targets back in an `UpdateInferenceRouter` request without changes. |
| `Status` | [InferenceRouterStatus](shapes-5.md#inferencerouterstatus) |  | The status of the inference router. |
| `StatusReason` | string | length 0..1024 | If the status is `Failed`, the reason that the inference router failed. |
| `CreationTime` | timestamp |  | The date and time that the inference router was created. |
| `LastModifiedTime` | timestamp |  | The date and time that the inference router was last updated. |

Errors: [`ResourceNotFound`](shapes-8.md#resourcenotfound)

### `DescribeJob`

- Returns detailed information about a job, including its current status, secondary status, configuration, and timestamps. Use `SecondaryStatus` for granular progress tracking and `SecondaryStatusTransitions` to see the full history of status changes with timestamps.<br>The following operations are related to `DescribeJob`:<br>- `CreateJob`<br>- `ListJobs`<br>- `StopJob`<br>- `DeleteJob`
- HTTP: `POST /` with `X-Amz-Target: SageMaker.DescribeJob`
- CLI: `aws sagemaker describe-job`
- boto3: `describe_job` (client `sagemaker`)
- IAM actions: `sagemaker:DescribeJob`
- Read-only

Request (`DescribeJobRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `JobName` | string | yes | length 1..63; pattern `^[a-zA-Z0-9](-*[a-zA-Z0-9]){0,62}$` | The name of the job to describe. |
| `JobCategory` | [JobCategory](shapes-5.md#jobcategory) | yes |  | The category of the job. |

Response (`DescribeJobResponse`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `JobName` | string | length 1..63; pattern `^[a-zA-Z0-9](-*[a-zA-Z0-9]){0,62}$` | The name of the job. |
| `JobArn` | string | length 0..256; pattern `^arn:(aws[a-z\-]*):sagemaker:[a-z0-9\-]+:[0-9]{12}:job/[a-zA-Z0-9]+/[a-zA-Z0-9](-*[a-zA-Z0-9]){0,62}$` | The Amazon Resource Name (ARN) of the job. |
| `RoleArn` | string | length 20..2048; pattern `^arn:aws[a-z\-]*:iam::\d{12}:role/?[a-zA-Z_0-9+=,.@\-_/]+$` | The ARN of the IAM role associated with the job. |
| `JobCategory` | [JobCategory](shapes-5.md#jobcategory) |  | The category of the job. |
| `JobConfigSchemaVersion` | string | length 5..16; pattern `^\d+\.\d+\.\d+$` | The schema version used for the job configuration document. |
| `JobConfigDocument` | string | length 1..262144 | The JSON configuration document for the job. |
| `CreationTime` | timestamp |  | The date and time that the job was created. |
| `LastModifiedTime` | timestamp |  | The date and time that the job was last modified. |
| `EndTime` | timestamp |  | The date and time that the job ended. |
| `JobStatus` | [JobStatus](shapes-5.md#jobstatus) |  | The current status of the job. |
| `SecondaryStatus` | [JobSecondaryStatus](shapes-5.md#jobsecondarystatus) |  | The detailed secondary status of the job, providing more granular information about the job's progress. Secondary statuses may change between releases. |
| `SecondaryStatusTransitions` | list<[JobSecondaryStatusTransition](shapes-5.md#jobsecondarystatustransition)> | length 0..100 | A list of secondary status transitions for the job, with timestamps and optional status messages. |
| `FailureReason` | string | length 0..1024 | If the job failed, the reason it failed. |
| `Tags` | list<[Tag](shapes-10.md#tag)> | length 0..50 | The tags associated with the job. |

Errors: [`ResourceNotFound`](shapes-8.md#resourcenotfound)

### `DescribeJobSchemaVersion`

- Returns the JSON schema for a specified job category and schema version. Use this schema to validate your `JobConfigDocument` before calling `CreateJob`. If you don't specify a schema version, the latest version is returned. The schema defines required fields, allowed values, and constraints for the job configuration.<br>The following operations are related to `DescribeJobSchemaVersion`:<br>- `ListJobSchemaVersions`<br>- `CreateJob`
- HTTP: `POST /` with `X-Amz-Target: SageMaker.DescribeJobSchemaVersion`
- CLI: `aws sagemaker describe-job-schema-version`
- boto3: `describe_job_schema_version` (client `sagemaker`)
- IAM actions: `sagemaker:DescribeJobSchemaVersion`
- Read-only

Request (`DescribeJobSchemaVersionRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `JobCategory` | [JobCategory](shapes-5.md#jobcategory) | yes |  | The category of the job schema to describe. |
| `JobConfigSchemaVersion` | string | no | length 5..16; pattern `^\d+\.\d+\.\d+$` | The version of the schema to retrieve. If not specified, the latest version is returned. |

Response (`DescribeJobSchemaVersionResponse`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `JobCategory` | [JobCategory](shapes-5.md#jobcategory) |  | The category of the job schema. |
| `JobConfigSchemaVersion` | string | length 5..16; pattern `^\d+\.\d+\.\d+$` | The version of the schema. |
| `JobConfigSchema` | string | length 1..262144 | The JSON schema document that defines the structure of the job configuration. |

Errors: [`ResourceNotFound`](shapes-8.md#resourcenotfound)

### `DescribeLabelingJob`

- Gets information about a labeling job.
- HTTP: `POST /` with `X-Amz-Target: SageMaker.DescribeLabelingJob`
- CLI: `aws sagemaker describe-labeling-job`
- boto3: `describe_labeling_job` (client `sagemaker`)
- IAM actions: `sagemaker:DescribeLabelingJob`

Request (`DescribeLabelingJobRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `LabelingJobName` | string | yes | length 1..63; pattern `^[a-zA-Z0-9](-*[a-zA-Z0-9]){0,62}$` | The name of the labeling job to return information for. |

Response (`DescribeLabelingJobResponse`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `LabelingJobStatus` | [LabelingJobStatus](shapes-5.md#labelingjobstatus) |  | The processing status of the labeling job. |
| `LabelCounters` | [LabelCounters](shapes-5.md#labelcounters) |  | Provides a breakdown of the number of data objects labeled by humans, the number of objects labeled by machine, the number of objects than couldn't be labeled, and the total number of objects labeled. |
| `FailureReason` | string | length 0..1024 | If the job failed, the reason that it failed. |
| `CreationTime` | timestamp |  | The date and time that the labeling job was created. |
| `LastModifiedTime` | timestamp |  | The date and time that the labeling job was last updated. |
| `JobReferenceCode` | string | length 1..; pattern `^.+$` | A unique identifier for work done as part of a labeling job. |
| `LabelingJobName` | string | length 1..63; pattern `^[a-zA-Z0-9](-*[a-zA-Z0-9]){0,62}$` | The name assigned to the labeling job when it was created. |
| `LabelingJobArn` | string | length 0..2048; pattern `^arn:aws[a-z\-]*:sagemaker:[a-z0-9\-]*:[0-9]{12}:labeling-job/` | The Amazon Resource Name (ARN) of the labeling job. |
| `LabelAttributeName` | string | length 1..127; pattern `^[a-zA-Z0-9](-*[a-zA-Z0-9]){0,126}$` | The attribute used as the label in the output manifest file. |
| `InputConfig` | [LabelingJobInputConfig](shapes-5.md#labelingjobinputconfig) |  | Input configuration information for the labeling job, such as the Amazon S3 location of the data objects and the location of the manifest file that describes the data objects. |
| `OutputConfig` | [LabelingJobOutputConfig](shapes-5.md#labelingjoboutputconfig) |  | The location of the job's output data and the Amazon Web Services Key Management Service key ID for the key used to encrypt the output data, if any. |
| `RoleArn` | string | length 20..2048; pattern `^arn:aws[a-z\-]*:iam::\d{12}:role/?[a-zA-Z_0-9+=,.@\-_/]+$` | The Amazon Resource Name (ARN) that SageMaker assumes to perform tasks on your behalf during data labeling. |
| `LabelCategoryConfigS3Uri` | string | length 0..1024; pattern `^(https\|s3)://([^/]+)/?(.*)$` | The S3 location of the JSON file that defines the categories used to label data objects. Please note the following label-category limits:<br>- Semantic segmentation labeling jobs using automated labeling: 20 labels<br>- Box bounding labeling jobs (all): 10 labels<br>The file is a JSON structure in the following format:<br>`{`<br>`"document-version": "2018-11-28"`<br>`"labels": [`<br>`{`<br>`"label": "label 1"`<br>`},`<br>`{`<br>`"label": "label 2"`<br>`},`<br>`...`<br>`{`<br>`"label": "label n"`<br>`}`<br>`]`<br>`}` |
| `StoppingConditions` | [LabelingJobStoppingConditions](shapes-5.md#labelingjobstoppingconditions) |  | A set of conditions for stopping a labeling job. If any of the conditions are met, the job is automatically stopped. |
| `LabelingJobAlgorithmsConfig` | [LabelingJobAlgorithmsConfig](shapes-12.md#labelingjobalgorithmsconfig) |  | Configuration information for automated data labeling. |
| `HumanTaskConfig` | [HumanTaskConfig](shapes-11.md#humantaskconfig) |  | Configuration information required for human workers to complete a labeling task. |
| `Tags` | list<[Tag](shapes-10.md#tag)> | length 0..50 | An array of key-value pairs. You can use tags to categorize your Amazon Web Services resources in different ways, for example, by purpose, owner, or environment. For more information, see [Tagging Amazon Web Services Resources](https://docs.aws.amazon.com/general/latest/gr/aws_tagging.html). |
| `LabelingJobOutput` | [LabelingJobOutput](shapes-5.md#labelingjoboutput) |  | The location of the output produced by the labeling job. |

Errors: [`ResourceNotFound`](shapes-8.md#resourcenotfound)

### `DescribeLineageGroup`

- Provides a list of properties for the requested lineage group. For more information, see [Cross-Account Lineage Tracking](https://docs.aws.amazon.com/sagemaker/latest/dg/xaccount-lineage-tracking.html) in the Amazon SageMaker Developer Guide.
- HTTP: `POST /` with `X-Amz-Target: SageMaker.DescribeLineageGroup`
- CLI: `aws sagemaker describe-lineage-group`
- boto3: `describe_lineage_group` (client `sagemaker`)
- IAM actions: `sagemaker:DescribeLineageGroup`

Request (`DescribeLineageGroupRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `LineageGroupName` | string | yes | length 1..120; pattern `^[a-zA-Z0-9](-*[a-zA-Z0-9]){0,119}$` | The name of the lineage group. |

Response (`DescribeLineageGroupResponse`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `LineageGroupName` | string | length 1..120; pattern `^[a-zA-Z0-9](-*[a-zA-Z0-9]){0,119}$` | The name of the lineage group. |
| `LineageGroupArn` | string | length 0..256; pattern `^arn:aws[a-z\-]*:sagemaker:[a-z0-9\-]*:[0-9]{12}:lineage-group/` | The Amazon Resource Name (ARN) of the lineage group. |
| `DisplayName` | string | length 1..120; pattern `^[a-zA-Z0-9](-*[a-zA-Z0-9]){0,119}$` | The display name of the lineage group. |
| `Description` | string | length 0..3072; pattern `.*` | The description of the lineage group. |
| `CreationTime` | timestamp |  | The creation time of lineage group. |
| `CreatedBy` | [UserContext](shapes-11.md#usercontext) |  |  |
| `LastModifiedTime` | timestamp |  | The last modified time of the lineage group. |
| `LastModifiedBy` | [UserContext](shapes-11.md#usercontext) |  |  |

Errors: [`ResourceNotFound`](shapes-8.md#resourcenotfound)

### `DescribeMlflowApp`

- Returns information about an MLflow App.
- HTTP: `POST /` with `X-Amz-Target: SageMaker.DescribeMlflowApp`
- CLI: `aws sagemaker describe-mlflow-app`
- boto3: `describe_mlflow_app` (client `sagemaker`)
- IAM actions: `sagemaker:DescribeMlflowApp`

Request (`DescribeMlflowAppRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Arn` | string | yes | length 1..128; pattern `^arn:aws[a-z\-]*:sagemaker:[a-z0-9\-]*:[0-9]{12}:mlflow-app/` | The ARN of the MLflow App for which to get information. |

Response (`DescribeMlflowAppResponse`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `Arn` | string | length 1..128; pattern `^arn:aws[a-z\-]*:sagemaker:[a-z0-9\-]*:[0-9]{12}:mlflow-app/` | The ARN of the MLflow App. |
| `Name` | string | length 1..256; pattern `^[a-zA-Z0-9](-*[a-zA-Z0-9]){0,255}$` | The name of the MLflow App. |
| `ArtifactStoreUri` | string | length 0..1024; pattern `^(https\|s3)://([^/]+)/?(.*)$` | The S3 URI of the general purpose bucket used as the MLflow App artifact store. |
| `MlflowVersion` | string | length 0..16; pattern `^[0-9]*.[0-9]*.[0-9]*$` | The MLflow version used. |
| `RoleArn` | string | length 20..2048; pattern `^arn:aws[a-z\-]*:iam::\d{12}:role/?[a-zA-Z_0-9+=,.@\-_/]+$` | The Amazon Resource Name (ARN) for an IAM role in your account that the MLflow App uses to access the artifact store in Amazon S3. |
| `KmsKeyId` | string | length 0..2048; pattern `^[a-zA-Z0-9:/_-]*$` | The ID of the Amazon Web Services KMS key used to encrypt the data at rest associated with the MLflow App. This field is absent if the MLflow App is not encrypted with a customer-managed key. |
| `AccessControlConfiguration` | [AccessControlConfiguration](shapes-1.md#accesscontrolconfiguration) |  | Contains the fine-grained access control (FGAC) configuration for the MLflow App, including whether FGAC is enabled and the ARN of the Platform Admin. |
| `Status` | [MlflowAppStatus](shapes-6.md#mlflowappstatus) |  | The current creation status of the described MLflow App. |
| `ModelRegistrationMode` | [ModelRegistrationMode](shapes-6.md#modelregistrationmode) |  | Whether automatic registration of new MLflow models to the SageMaker Model Registry is enabled. |
| `AccountDefaultStatus` | [AccountDefaultStatus](shapes-1.md#accountdefaultstatus) |  | Indicates whether this MLflow app is the default for the entire account. |
| `DefaultDomainIdList` | list<string> |  | List of SageMaker Domain IDs for which this MLflow App is the default. |
| `CreationTime` | timestamp |  | The timestamp when the MLflow App was created. |
| `CreatedBy` | [UserContext](shapes-11.md#usercontext) |  |  |
| `LastModifiedTime` | timestamp |  | The timestamp when the MLflow App was last modified. |
| `LastModifiedBy` | [UserContext](shapes-11.md#usercontext) |  |  |
| `WeeklyMaintenanceWindowStart` | string | length 0..9; pattern `^(Mon\|Tue\|Wed\|Thu\|Fri\|Sat\|Sun):([01]\d\|2[0-3]):([0-5]\d)$` | The day and time of the week when weekly maintenance occurs. |
| `MaintenanceStatus` | [MaintenanceStatus](shapes-5.md#maintenancestatus) |  | Current maintenance status of the MLflow App. |

Errors: [`ResourceNotFound`](shapes-8.md#resourcenotfound)

### `DescribeMlflowTrackingServer`

- Returns information about an MLflow Tracking Server.
- HTTP: `POST /` with `X-Amz-Target: SageMaker.DescribeMlflowTrackingServer`
- CLI: `aws sagemaker describe-mlflow-tracking-server`
- boto3: `describe_mlflow_tracking_server` (client `sagemaker`)
- IAM actions: `sagemaker:DescribeMlflowTrackingServer`

Request (`DescribeMlflowTrackingServerRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `TrackingServerName` | string | yes | length 1..256; pattern `^[a-zA-Z0-9](-*[a-zA-Z0-9]){0,255}$` | The name of the MLflow Tracking Server to describe. |

Response (`DescribeMlflowTrackingServerResponse`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `TrackingServerArn` | string | length 0..2048; pattern `^arn:aws[a-z\-]*:sagemaker:[a-z0-9\-]*:[0-9]{12}:mlflow-tracking-server/` | The ARN of the described tracking server. |
| `TrackingServerName` | string | length 1..256; pattern `^[a-zA-Z0-9](-*[a-zA-Z0-9]){0,255}$` | The name of the described tracking server. |
| `ArtifactStoreUri` | string | length 0..1024; pattern `^(https\|s3)://([^/]+)/?(.*)$` | The S3 URI of the general purpose bucket used as the MLflow Tracking Server artifact store. |
| `TrackingServerSize` | [TrackingServerSize](shapes-10.md#trackingserversize) |  | The size of the described tracking server. |
| `MlflowVersion` | string | length 0..16; pattern `^[0-9]*.[0-9]*.[0-9]*$` | The MLflow version used for the described tracking server. |
| `RoleArn` | string | length 20..2048; pattern `^arn:aws[a-z\-]*:iam::\d{12}:role/?[a-zA-Z_0-9+=,.@\-_/]+$` | The Amazon Resource Name (ARN) for an IAM role in your account that the described MLflow Tracking Server uses to access the artifact store in Amazon S3. |
| `TrackingServerStatus` | [TrackingServerStatus](shapes-10.md#trackingserverstatus) |  | The current creation status of the described MLflow Tracking Server. |
| `TrackingServerMaintenanceStatus` | [TrackingServerMaintenanceStatus](shapes-10.md#trackingservermaintenancestatus) |  | The current maintenance status of the described MLflow Tracking Server. |
| `IsActive` | [IsTrackingServerActive](shapes-5.md#istrackingserveractive) |  | Whether the described MLflow Tracking Server is currently active. |
| `TrackingServerUrl` | string | length 0..2048 | The URL to connect to the MLflow user interface for the described tracking server. |
| `WeeklyMaintenanceWindowStart` | string | length 0..9; pattern `^(Mon\|Tue\|Wed\|Thu\|Fri\|Sat\|Sun):([01]\d\|2[0-3]):([0-5]\d)$` | The day and time of the week when weekly maintenance occurs on the described tracking server. |
| `AutomaticModelRegistration` | boolean |  | Whether automatic registration of new MLflow models to the SageMaker Model Registry is enabled. |
| `CreationTime` | timestamp |  | The timestamp of when the described MLflow Tracking Server was created. |
| `CreatedBy` | [UserContext](shapes-11.md#usercontext) |  |  |
| `LastModifiedTime` | timestamp |  | The timestamp of when the described MLflow Tracking Server was last modified. |
| `LastModifiedBy` | [UserContext](shapes-11.md#usercontext) |  |  |
| `S3BucketOwnerAccountId` | string | length 12..12; pattern `^\d+$` | Expected Amazon Web Services account ID that owns the Amazon S3 bucket for artifact storage. |
| `S3BucketOwnerVerification` | boolean |  | Whether Amazon S3 Bucket Ownership checks are enabled whenever the tracking server interacts with Amazon Amazon S3. |

Errors: [`ResourceNotFound`](shapes-8.md#resourcenotfound)

### `DescribeModel`

- Describes a model that you created using the `CreateModel` API.
- HTTP: `POST /` with `X-Amz-Target: SageMaker.DescribeModel`
- CLI: `aws sagemaker describe-model`
- boto3: `describe_model` (client `sagemaker`)
- IAM actions: `sagemaker:DescribeModel`

Request (`DescribeModelInput`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `ModelName` | string | yes | length 0..63; pattern `^[a-zA-Z0-9]([\-a-zA-Z0-9]*[a-zA-Z0-9])?$` | The name of the model. |

Response (`DescribeModelOutput`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `ModelName` | string | length 0..63; pattern `^[a-zA-Z0-9]([\-a-zA-Z0-9]*[a-zA-Z0-9])?$` | Name of the SageMaker model. |
| `PrimaryContainer` | [ContainerDefinition](shapes-9.md#containerdefinition) |  | The location of the primary inference code, associated artifacts, and custom environment map that the inference code uses when it is deployed in production. |
| `Containers` | list<[ContainerDefinition](shapes-9.md#containerdefinition)> | length 0..15 | The containers in the inference pipeline. |
| `InferenceExecutionConfig` | [InferenceExecutionConfig](shapes-5.md#inferenceexecutionconfig) |  | Specifies details of how containers in a multi-container endpoint are called. |
| `ExecutionRoleArn` | string | length 20..2048; pattern `^arn:aws[a-z\-]*:iam::\d{12}:role/?[a-zA-Z_0-9+=,.@\-_/]+$` | The Amazon Resource Name (ARN) of the IAM role that you specified for the model. |
| `VpcConfig` | [VpcConfig](shapes-12.md#vpcconfig) |  | A [VpcConfig](https://docs.aws.amazon.com/sagemaker/latest/APIReference/API_VpcConfig.html) object that specifies the VPC that this model has access to. For more information, see [Protect Endpoints by Using an Amazon Virtual Private Cloud](https://docs.aws.amazon.com/sagemaker/latest/dg/host-vpc.html) |
| `CreationTime` | timestamp |  | A timestamp that shows when the model was created. |
| `ModelArn` | string | length 20..2048; pattern `^arn:aws[a-z\-]*:sagemaker:[a-z0-9\-]*:[0-9]{12}:model/` | The Amazon Resource Name (ARN) of the model. |
| `EnableNetworkIsolation` | boolean |  | If `True`, no inbound or outbound network calls can be made to or from the model container. |
| `DeploymentRecommendation` | [DeploymentRecommendation](shapes-8.md#deploymentrecommendation) |  | A set of recommended deployment configurations for the model. |

### `DescribeModelBiasJobDefinition`

- Returns a description of a model bias job definition.
- HTTP: `POST /` with `X-Amz-Target: SageMaker.DescribeModelBiasJobDefinition`
- CLI: `aws sagemaker describe-model-bias-job-definition`
- boto3: `describe_model_bias_job_definition` (client `sagemaker`)
- IAM actions: `sagemaker:DescribeModelBiasJobDefinition`

Request (`DescribeModelBiasJobDefinitionRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `JobDefinitionName` | string | yes | length 1..63; pattern `^[a-zA-Z0-9](-*[a-zA-Z0-9]){0,62}$` | The name of the model bias job definition. The name must be unique within an Amazon Web Services Region in the Amazon Web Services account. |

Response (`DescribeModelBiasJobDefinitionResponse`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `JobDefinitionArn` | string | length 0..256; pattern `.*` | The Amazon Resource Name (ARN) of the model bias job. |
| `JobDefinitionName` | string | length 1..63; pattern `^[a-zA-Z0-9](-*[a-zA-Z0-9]){0,62}$` | The name of the bias job definition. The name must be unique within an Amazon Web Services Region in the Amazon Web Services account. |
| `CreationTime` | timestamp |  | The time at which the model bias job was created. |
| `ModelBiasBaselineConfig` | [ModelBiasBaselineConfig](shapes-6.md#modelbiasbaselineconfig) |  | The baseline configuration for a model bias job. |
| `ModelBiasAppSpecification` | [ModelBiasAppSpecification](shapes-6.md#modelbiasappspecification) |  | Configures the model bias job to run a specified Docker container image. |
| `ModelBiasJobInput` | [ModelBiasJobInput](shapes-7.md#modelbiasjobinput) |  | Inputs for the model bias job. |
| `ModelBiasJobOutputConfig` | [MonitoringOutputConfig](shapes-7.md#monitoringoutputconfig) |  |  |
| `JobResources` | [MonitoringResources](shapes-7.md#monitoringresources) |  |  |
| `NetworkConfig` | [MonitoringNetworkConfig](shapes-12.md#monitoringnetworkconfig) |  | Networking options for a model bias job. |
| `RoleArn` | string | length 20..2048; pattern `^arn:aws[a-z\-]*:iam::\d{12}:role/?[a-zA-Z_0-9+=,.@\-_/]+$` | The Amazon Resource Name (ARN) of the IAM role that has read permission to the input data location and write permission to the output data location in Amazon S3. |
| `StoppingCondition` | [MonitoringStoppingCondition](shapes-6.md#monitoringstoppingcondition) |  |  |

Errors: [`ResourceNotFound`](shapes-8.md#resourcenotfound)

### `DescribeModelCard`

- Describes the content, creation time, and security configuration of an Amazon SageMaker Model Card.<br>Important:<br>To retrieve only metadata about a model card without requiring `kms:Decrypt` permission on the associated customer-managed Amazon Web Services KMS key, set `IncludedData` to `MetadataOnly`. The default is `AllData`, which returns the full model card `Content` and requires `kms:Decrypt` permission when a customer-managed key is configured.
- HTTP: `POST /` with `X-Amz-Target: SageMaker.DescribeModelCard`
- CLI: `aws sagemaker describe-model-card`
- boto3: `describe_model_card` (client `sagemaker`)
- IAM actions: `sagemaker:DescribeModelCard`
- Also named in the description (not mapped to this operation by the Service Authorization Reference): `kms:Decrypt`

Request (`DescribeModelCardRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `ModelCardName` | string | yes | length 1..256; pattern `^(arn:aws[a-z\-]*:sagemaker:[a-z0-9\-]*:[0-9]{12}:model-card/.*)?([a-zA-Z0-9](-*[a-zA-Z0-9]){0,62})$` | The name or Amazon Resource Name (ARN) of the model card to describe. |
| `ModelCardVersion` | integer | no |  | The version of the model card to describe. If a version is not provided, then the latest version of the model card is described. |
| `IncludedData` | [IncludedData](shapes-4.md#includeddata) | no |  | Specifies the level of model card data to include in the response. Use this parameter to call `DescribeModelCard` without requiring `kms:Decrypt` permission on the customer-managed Amazon Web Services KMS key.<br>- `AllData`: Returns the full model card `Content`. This option requires `kms:Decrypt` permission on the customer-managed key, if one is associated with the model card. This is the default.<br>- `MetadataOnly`: Returns the model card with sanitized `Content` that includes only a small set of unencrypted metadata fields. This option does not require `kms:Decrypt` permission. For the list of fields preserved in the response, see `Content`.<br>If you don't specify a value, SageMaker returns `AllData`. |

Response (`DescribeModelCardResponse`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `ModelCardArn` | string | length 0..256; pattern `^arn:aws[a-z\-]*:sagemaker:[a-z0-9\-]{9,16}:[0-9]{12}:model-card/[a-zA-Z0-9](-*[a-zA-Z0-9]){0,62}$` | The Amazon Resource Name (ARN) of the model card. |
| `ModelCardName` | string | length 1..63; pattern `^[a-zA-Z0-9](-*[a-zA-Z0-9]){0,62}$` | The name of the model card. |
| `ModelCardVersion` | integer |  | The version of the model card. |
| `Content` | string | length 0..100000; pattern `.*`; sensitive | The content of the model card. Content is provided as a string in the [model card JSON schema](https://docs.aws.amazon.com/sagemaker/latest/dg/model-cards.html#model-cards-json-schema).<br>When you set `IncludedData` to `MetadataOnly` in the request, SageMaker returns a sanitized version of `Content` that includes only the following JSON paths, when present in the model card:<br>- `model_overview.model_id`<br>- `model_overview.model_name`<br>- `intended_uses.risk_rating`<br>- `model_package_details.model_package_group_name`<br>- `model_package_details.model_package_arn`<br>All other fields are removed from `Content` when `IncludedData` is `MetadataOnly`, including model description, training details, evaluation details, business details, and additional information. To retrieve the complete `Content`, set `IncludedData` to `AllData` or omit the parameter. |
| `ModelCardStatus` | [ModelCardStatus](shapes-6.md#modelcardstatus) |  | The approval status of the model card within your organization. Different organizations might have different criteria for model card review and approval.<br>- `Draft`: The model card is a work in progress.<br>- `PendingReview`: The model card is pending review.<br>- `Approved`: The model card is approved.<br>- `Archived`: The model card is archived. No more updates should be made to the model card, but it can still be exported. |
| `SecurityConfig` | [ModelCardSecurityConfig](shapes-6.md#modelcardsecurityconfig) |  | The security configuration used to protect model card content. |
| `CreationTime` | timestamp |  | The date and time the model card was created. |
| `CreatedBy` | [UserContext](shapes-11.md#usercontext) |  |  |
| `LastModifiedTime` | timestamp |  | The date and time the model card was last modified. |
| `LastModifiedBy` | [UserContext](shapes-11.md#usercontext) |  |  |
| `ModelCardProcessingStatus` | [ModelCardProcessingStatus](shapes-6.md#modelcardprocessingstatus) |  | The processing status of model card deletion. The `ModelCardProcessingStatus` updates throughout the different deletion steps.<br>- `DeletePending`: Model card deletion request received.<br>- `DeleteInProgress`: Model card deletion is in progress.<br>- `ContentDeleted`: Deleted model card content.<br>- `ExportJobsDeleted`: Deleted all export jobs associated with the model card.<br>- `DeleteCompleted`: Successfully deleted the model card.<br>- `DeleteFailed`: The model card failed to delete. |

Errors: [`ResourceNotFound`](shapes-8.md#resourcenotfound)

### `DescribeModelCardExportJob`

- Describes an Amazon SageMaker Model Card export job.
- HTTP: `POST /` with `X-Amz-Target: SageMaker.DescribeModelCardExportJob`
- CLI: `aws sagemaker describe-model-card-export-job`
- boto3: `describe_model_card_export_job` (client `sagemaker`)
- IAM actions: `sagemaker:DescribeModelCardExportJob`

Request (`DescribeModelCardExportJobRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `ModelCardExportJobArn` | string | yes | length 0..256; pattern `^arn:aws[a-z\-]*:sagemaker:[a-z0-9\-]{9,16}:[0-9]{12}:model-card/[a-zA-Z0-9](-*[a-zA-Z0-9]){0,62}/export-job/[a-zA-Z0-9](-*[a-zA-Z0-9]){0,62}$` | The Amazon Resource Name (ARN) of the model card export job to describe. |

Response (`DescribeModelCardExportJobResponse`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `ModelCardExportJobName` | string | length 1..63; pattern `^[a-zA-Z0-9](-*[a-zA-Z0-9]){0,62}$` | The name of the model card export job to describe. |
| `ModelCardExportJobArn` | string | length 0..256; pattern `^arn:aws[a-z\-]*:sagemaker:[a-z0-9\-]{9,16}:[0-9]{12}:model-card/[a-zA-Z0-9](-*[a-zA-Z0-9]){0,62}/export-job/[a-zA-Z0-9](-*[a-zA-Z0-9]){0,62}$` | The Amazon Resource Name (ARN) of the model card export job. |
| `Status` | [ModelCardExportJobStatus](shapes-6.md#modelcardexportjobstatus) |  | The completion status of the model card export job.<br>- `InProgress`: The model card export job is in progress.<br>- `Completed`: The model card export job is complete.<br>- `Failed`: The model card export job failed. To see the reason for the failure, see the `FailureReason` field in the response to a `DescribeModelCardExportJob` call. |
| `ModelCardName` | string | length 1..63; pattern `^[a-zA-Z0-9](-*[a-zA-Z0-9]){0,62}$` | The name or Amazon Resource Name (ARN) of the model card that the model export job exports. |
| `ModelCardVersion` | integer |  | The version of the model card that the model export job exports. |
| `OutputConfig` | [ModelCardExportOutputConfig](shapes-6.md#modelcardexportoutputconfig) |  | The export output details for the model card. |
| `CreatedAt` | timestamp |  | The date and time that the model export job was created. |
| `LastModifiedAt` | timestamp |  | The date and time that the model export job was last modified. |
| `FailureReason` | string | length 0..1024 | The failure reason if the model export job fails. |
| `ExportArtifacts` | [ModelCardExportArtifacts](shapes-6.md#modelcardexportartifacts) |  | The exported model card artifacts. |

Errors: [`ResourceNotFound`](shapes-8.md#resourcenotfound)

## Notes

- Source: https://github.com/aws/api-models-aws/blob/5f67801665323ce243c208079783ed895324e99a/models/sagemaker/service/2017-07-24/sagemaker-2017-07-24.json (api-models-aws commit `5f67801665323ce243c208079783ed895324e99a`, 2026-11-30). Generated from the Smithy JSON AST; descriptions are the model's `smithy.api#documentation` converted from HTML (paragraphs and list items joined with `<br>`).
- Deprecated: output members of the operation `DescribeDomain`: `HomeEfsFileSystemKmsKeyId` is marked deprecated in the Smithy model (`smithy.api#deprecated`, message "This property is deprecated, use KmsKeyId instead.").
- Source: https://docs.aws.amazon.com/service-authorization/latest/reference/list_sagemaker.html (Service Authorization Reference, retrieved 2026-12-01 as the Markdown twin https://docs.aws.amazon.com/service-authorization/latest/reference/full.md; CC BY-SA 4.0). IAM actions are the "IAM action" entries of the operation in the section "API operations defined by ..."; "not listed" means the documentation does not map the operation. "Also named in the description" lists permissions that the operation's own description names but the reference does not map to it.
- Added from the actions table of the Service Authorization Reference: the "API operations defined by" entry does not list these actions, but their own entries in the actions table link to the operation's API Reference page. `DescribeDevice`: `sagemaker:DescribeDevice` (linked to https://docs.aws.amazon.com/sagemaker/latest/APIReference/API_DescribeDevice.html) | `DescribeDeviceFleet`: `sagemaker:DescribeDeviceFleet` (linked to https://docs.aws.amazon.com/sagemaker/latest/APIReference/API_DescribeDeviceFleet.html) | `DescribeEdgeDeploymentPlan`: `sagemaker:DescribeEdgeDeploymentPlan` (linked to https://docs.aws.amazon.com/sagemaker/latest/APIReference/API_DescribeEdgeDeploymentPlan.html) | `DescribeEdgePackagingJob`: `sagemaker:DescribeEdgePackagingJob` (linked to https://docs.aws.amazon.com/sagemaker/latest/APIReference/API_DescribeEdgePackagingJob.html).
- Source: https://github.com/boto/botocore/blob/ba3471b9469e977642d72aea8df476b4dd26b2d1/botocore/data/sagemaker/2017-07-24/service-2.json (botocore 1.44.15: tag object `5fcd9d76a0711fdd02f93b0a402971921fdc2d9d`, commit `ba3471b9469e977642d72aea8df476b4dd26b2d1`; Apache-2.0). boto3 method names are botocore's `xform_name(operation, "_")` for operations present in that file.
- Not published (counts for the whole service): the Service Authorization Reference JSON maps 14 operation(s) of this service to IAM actions that the documentation does not map (shown as "not listed"); maps 1 operation(s) to a different set of actions (the documentation's set is shown). The JSON states no license, so it is used only for a local cross-check and nothing from it is shown.
- Source: https://docs.aws.amazon.com/cli/latest/reference/sagemaker/index.html (AWS CLI v2 command reference 2.42.7, retrieved 2026-12-01). CLI commands are shown only when the reference lists them.

## Related

- [README](README.md)
