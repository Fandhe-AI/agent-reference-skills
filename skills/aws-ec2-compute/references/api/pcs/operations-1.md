---
source: https://github.com/aws/api-models-aws/blob/5f67801665323ce243c208079783ed895324e99a/models/pcs/service/2023-02-10/pcs-2023-02-10.json
---

# AWS Parallel Computing Service operations (pcs)

## Signature / Usage

Operations of `pcs` (sdkId `PCS`, protocol `awsJson1_0`), from the Smithy model. Nested types link to `shapes-N.md`.

Generated example (not in the official docs): the request line of `CreateCluster`, built from the `awsJson1_0` protocol (`X-Amz-Target: <service>.<operation>`); no values or body.

```http
POST / HTTP/1.1
X-Amz-Target: AWSParallelComputingService.CreateCluster
```

## Options / Props

### `CreateCluster`

- Creates a cluster in your account. PCS creates the cluster controller in a service-owned account. The cluster controller communicates with the cluster resources in your account. The subnets and security groups for the cluster must already exist before you use this API action.<br>Note:<br>It takes time for PCS to create the cluster. The cluster is in a `Creating` state until it is ready to use. There can only be 1 cluster in a `Creating` state per Amazon Web Services Region per Amazon Web Services account. `CreateCluster` fails with a `ServiceQuotaExceededException` if there is already a cluster in a `Creating` state.
- HTTP: `POST /` with `X-Amz-Target: AWSParallelComputingService.CreateCluster`
- CLI: `aws pcs create-cluster`
- boto3: `create_cluster` (client `pcs`)
- IAM actions: `pcs:CreateCluster`, `pcs:TagResource`
- Idempotent

Request (`CreateClusterRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `clusterName` | string | yes | length 3..40; pattern `^(?!pcs_)^[A-Za-z][A-Za-z0-9-]+$` | A name to identify the cluster. Example: `MyCluster` |
| `scheduler` | [SchedulerRequest](shapes-1.md#schedulerrequest) | yes |  | The cluster management and job scheduling software associated with the cluster. |
| `size` | [Size](shapes-1.md#size) | yes |  | A value that determines the maximum number of compute nodes in the cluster and the maximum number of jobs (active and queued).<br>- `SMALL`: 32 compute nodes and 256 jobs<br>- `MEDIUM`: 512 compute nodes and 8192 jobs<br>- `LARGE`: 2048 compute nodes and 16,384 jobs |
| `networking` | [NetworkingRequest](shapes-1.md#networkingrequest) | yes |  | The networking configuration used to set up the cluster's control plane. |
| `slurmConfiguration` | [ClusterSlurmConfigurationRequest](shapes-1.md#clusterslurmconfigurationrequest) | no |  | Additional options related to the Slurm scheduler. |
| `clientToken` | string | no | length 8..100 | A unique, case-sensitive identifier that you provide to ensure the idempotency of the request. Idempotency ensures that an API request completes only once. With an idempotent request, if the original request completes successfully, the subsequent retries with the same client token return the result from the original successful request and they have no additional effect. If you don't specify a client token, the CLI and SDK automatically generate one for you. |
| `tags` | map<string, string> | no | length 1..200 | 1 or more tags added to the resource. Each tag consists of a tag key and tag value. The tag value is optional and can be an empty string. |

Response (`CreateClusterResponse`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `cluster` | [Cluster](shapes-1.md#cluster) |  | The cluster resource. |

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`ConflictException`](shapes-1.md#conflictexception), [`InternalServerException`](shapes-1.md#internalserverexception), [`ServiceQuotaExceededException`](shapes-1.md#servicequotaexceededexception), [`ThrottlingException`](shapes-1.md#throttlingexception), [`ValidationException`](shapes-1.md#validationexception)

### `CreateComputeNodeGroup`

- Creates a managed set of compute nodes. You associate a compute node group with a cluster through 1 or more PCS queues or as part of the login fleet. A compute node group includes the definition of the compute properties and lifecycle management. PCS uses the information you provide to this API action to launch compute nodes in your account. You can only specify subnets in the same Amazon VPC as your cluster. You receive billing charges for the compute nodes that PCS launches in your account. You can configure common instance settings, such as the AMI, security groups, and SSH key pair, directly on the compute node group, or you can provide a custom EC2 launch template. To use a launch template that PCS manages, set `launchTemplateMode` to `MANAGED` and don't provide `customLaunchTemplate`. In this case, you must specify `amiId` and `securityGroupIds`. For more information, see [Configuring instance settings for compute node groups in PCS](https://docs.aws.amazon.com/pcs/latest/userguide/working-with_cng_instance-settings.html) in the PCS User Guide.
- HTTP: `POST /` with `X-Amz-Target: AWSParallelComputingService.CreateComputeNodeGroup`
- CLI: `aws pcs create-compute-node-group`
- boto3: `create_compute_node_group` (client `pcs`)
- IAM actions: `pcs:CreateComputeNodeGroup`, `pcs:TagResource`, `iam:PassRole`
- Idempotent

Request (`CreateComputeNodeGroupRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `amiId` | string | no | pattern `^ami-[a-z0-9]+$` | The ID of the Amazon Machine Image (AMI) that PCS uses to launch compute nodes (Amazon EC2 instances). This value overrides the AMI ID in the custom launch template. If you don't provide this value, PCS uses the AMI ID specified in the custom launch template. You must provide this value if `launchTemplateMode` is `MANAGED`. |
| `securityGroupIds` | list<string> | no |  | The IDs of the EC2 security groups to configure directly on the compute node group. The security groups must be in the same VPC as the cluster. PCS uses these security groups instead of the security groups in the custom launch template. You can't specify this value if the custom launch template defines network interfaces. If you don't provide this value, PCS uses the security groups in the custom launch template. You must provide this value if `launchTemplateMode` is `MANAGED`. For more information, see [Configuring instance settings for compute node groups in PCS](https://docs.aws.amazon.com/pcs/latest/userguide/working-with_cng_instance-settings.html) in the PCS User Guide. |
| `sshKeyName` | string | no | length 1..255 | The name of the EC2 key pair to configure directly on the compute node group. The key pair must exist in your account and Amazon Web Services Region. PCS uses this key pair instead of the key pair in the custom launch template. If you don't provide this value, PCS uses the key pair in the custom launch template, if one is specified. You must have permission for `ec2:DescribeKeyPairs`. If you delete the key pair later, future instance launches can fail. For more information, see [Configuring instance settings for compute node groups in PCS](https://docs.aws.amazon.com/pcs/latest/userguide/working-with_cng_instance-settings.html) in the PCS User Guide. |
| `clusterIdentifier` | string | yes | pattern `^(pcs_[a-zA-Z0-9]+\|[A-Za-z][A-Za-z0-9-]{2,40})$` | The name or ID of the cluster to create a compute node group in. |
| `computeNodeGroupName` | string | yes | length 3..25; pattern `^(?!pcs_)^[A-Za-z][A-Za-z0-9-]+$` | A name to identify the cluster. Example: `MyCluster` |
| `subnetIds` | list<string> | yes |  | The list of subnet IDs where the compute node group launches instances. Subnets must be in the same VPC as the cluster. |
| `purchaseOption` | [PurchaseOption](shapes-1.md#purchaseoption) | no |  | Specifies how EC2 instances are purchased on your behalf. PCS supports On-Demand Instances, Spot Instances, Interruptible Capacity Reservations, On-Demand Capacity Reservations, and Amazon EC2 Capacity Blocks for ML. For more information, see [Amazon EC2 billing and purchasing options](https://docs.aws.amazon.com/AWSEC2/latest/UserGuide/instance-purchasing-options.html) in the Amazon Elastic Compute Cloud User Guide. For more information about PCS support for Capacity Blocks, see [Using Amazon EC2 Capacity Blocks for ML with PCS](https://docs.aws.amazon.com/pcs/latest/userguide/capacity-blocks.html) in the PCS User Guide. For more information about PCS support for interruptible capacity reservations, see [Using I-ODCRs with PCS](https://docs.aws.amazon.com/pcs/latest/userguide/capacity-reservations-iodcr.html) in the PCS User Guide. Choose On-Demand if you plan to use an On-Demand Capacity Reservation (ODCR). For more information, see [Using ODCRs with PCS](https://docs.aws.amazon.com/pcs/latest/userguide/capacity-reservations-odcr.html). If you don't provide this option, it defaults to On-Demand. |
| `launchTemplateMode` | [LaunchTemplateMode](shapes-1.md#launchtemplatemode) | no | model default `"CUSTOM"` | Specifies whether the compute node group uses a custom launch template or a launch template that PCS manages. The default value is `CUSTOM`.<br>If the value is `CUSTOM`, provide `customLaunchTemplate`. If the value is `MANAGED`, omit `customLaunchTemplate` and provide `amiId` and `securityGroupIds`. |
| `customLaunchTemplate` | [CustomLaunchTemplate](shapes-1.md#customlaunchtemplate) | no |  | The custom Amazon EC2 launch template to associate with the compute node group. Specify the launch template `id` and `version` when `launchTemplateMode` is `CUSTOM`. Don't specify this value when `launchTemplateMode` is `MANAGED`. |
| `iamInstanceProfileArn` | string | yes | pattern `^arn:aws([a-zA-Z-]{0,10})?:iam::[0-9]{12}:instance-profile/([!-~]{1,510}/)?([\w+=,.@-]{1,128})$` | The Amazon Resource Name (ARN) of the IAM instance profile used to pass an IAM role when launching EC2 instances. The role contained in your instance profile must have the `pcs:RegisterComputeNodeGroupInstance` permission and the role name must start with `AWSPCS` or must have the path `/aws-pcs/`. For more information, see [IAM instance profiles for PCS](https://docs.aws.amazon.com/pcs/latest/userguide/security-instance-profiles.html) in the PCS User Guide. |
| `scalingConfiguration` | [ScalingConfigurationRequest](shapes-1.md#scalingconfigurationrequest) | yes |  | Specifies the boundaries of the compute node group auto scaling. |
| `instanceConfigs` | list<[InstanceConfig](shapes-1.md#instanceconfig)> | yes |  | A list of EC2 instance configurations that PCS can provision in the compute node group. |
| `spotOptions` | [SpotOptions](shapes-1.md#spotoptions) | no |  |  |
| `slurmConfiguration` | [ComputeNodeGroupSlurmConfigurationRequest](shapes-1.md#computenodegroupslurmconfigurationrequest) | no |  | Additional options related to the Slurm scheduler. |
| `nodeLifecycleActions` | [NodeLifecycleActionsRequest](shapes-1.md#nodelifecycleactionsrequest) | no |  | The lifecycle actions to run on compute nodes in the compute node group. Use lifecycle actions to run custom scripts at defined stages of a compute node's lifecycle, such as when a compute node finishes bootstrapping or becomes ready to accept jobs. |
| `instanceHealthChecks` | [InstanceHealthChecksRequest](shapes-1.md#instancehealthchecksrequest) | no |  | The instance health check settings for the compute node group. Instance health checks detect faults on instances in the compute node group and respond with the repair action that you choose. You can configure health monitoring, deep health checks, or both. You can't specify an empty object (`{}`). Instance health checks require Slurm version 26.05 or later. |
| `clientToken` | string | no | length 8..100 | A unique, case-sensitive identifier that you provide to ensure the idempotency of the request. Idempotency ensures that an API request completes only once. With an idempotent request, if the original request completes successfully, the subsequent retries with the same client token return the result from the original successful request and they have no additional effect. If you don't specify a client token, the CLI and SDK automatically generate one for you. |
| `tags` | map<string, string> | no | length 1..200 | 1 or more tags added to the resource. Each tag consists of a tag key and tag value. The tag value is optional and can be an empty string. |

Response (`CreateComputeNodeGroupResponse`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `computeNodeGroup` | [ComputeNodeGroup](shapes-1.md#computenodegroup) |  |  |

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`ConflictException`](shapes-1.md#conflictexception), [`InternalServerException`](shapes-1.md#internalserverexception), [`ResourceNotFoundException`](shapes-1.md#resourcenotfoundexception), [`ServiceQuotaExceededException`](shapes-1.md#servicequotaexceededexception), [`ThrottlingException`](shapes-1.md#throttlingexception), [`ValidationException`](shapes-1.md#validationexception)

### `CreateQueue`

- Creates a job queue. You must associate 1 or more compute node groups with the queue. You can associate 1 compute node group with multiple queues.
- HTTP: `POST /` with `X-Amz-Target: AWSParallelComputingService.CreateQueue`
- CLI: `aws pcs create-queue`
- boto3: `create_queue` (client `pcs`)
- IAM actions: `pcs:CreateQueue`, `pcs:TagResource`
- Idempotent

Request (`CreateQueueRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `clusterIdentifier` | string | yes | pattern `^(pcs_[a-zA-Z0-9]+\|[A-Za-z][A-Za-z0-9-]{2,40})$` | The name or ID of the cluster for which to create a queue. |
| `queueName` | string | yes | length 3..25; pattern `^(?!pcs_)^[A-Za-z][A-Za-z0-9-]+$` | A name to identify the queue. |
| `computeNodeGroupConfigurations` | list<[ComputeNodeGroupConfiguration](shapes-1.md#computenodegroupconfiguration)> | no |  | The list of compute node group configurations to associate with the queue. Queues assign jobs to associated compute node groups. |
| `slurmConfiguration` | [QueueSlurmConfigurationRequest](shapes-1.md#queueslurmconfigurationrequest) | no |  | Additional options related to the Slurm scheduler. |
| `clientToken` | string | no | length 8..100 | A unique, case-sensitive identifier that you provide to ensure the idempotency of the request. Idempotency ensures that an API request completes only once. With an idempotent request, if the original request completes successfully, the subsequent retries with the same client token return the result from the original successful request and they have no additional effect. If you don't specify a client token, the CLI and SDK automatically generate one for you. |
| `tags` | map<string, string> | no | length 1..200 | 1 or more tags added to the resource. Each tag consists of a tag key and tag value. The tag value is optional and can be an empty string. |

Response (`CreateQueueResponse`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `queue` | [Queue](shapes-1.md#queue) |  |  |

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`ConflictException`](shapes-1.md#conflictexception), [`InternalServerException`](shapes-1.md#internalserverexception), [`ResourceNotFoundException`](shapes-1.md#resourcenotfoundexception), [`ServiceQuotaExceededException`](shapes-1.md#servicequotaexceededexception), [`ThrottlingException`](shapes-1.md#throttlingexception), [`ValidationException`](shapes-1.md#validationexception)

### `DeleteCluster`

- Deletes a cluster and all its linked resources. You must delete all queues and compute node groups associated with the cluster before you can delete the cluster.
- HTTP: `POST /` with `X-Amz-Target: AWSParallelComputingService.DeleteCluster`
- CLI: `aws pcs delete-cluster`
- boto3: `delete_cluster` (client `pcs`)
- IAM actions: `pcs:DeleteCluster`
- Idempotent

Request (`DeleteClusterRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `clusterIdentifier` | string | yes | pattern `^(pcs_[a-zA-Z0-9]+\|[A-Za-z][A-Za-z0-9-]{2,40})$` | The name or ID of the cluster to delete. |
| `clientToken` | string | no | length 8..100 | A unique, case-sensitive identifier that you provide to ensure the idempotency of the request. Idempotency ensures that an API request completes only once. With an idempotent request, if the original request completes successfully, the subsequent retries with the same client token return the result from the original successful request and they have no additional effect. If you don't specify a client token, the CLI and SDK automatically generate one for you. |

Response (`DeleteClusterResponse`):

(no members)

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`ConflictException`](shapes-1.md#conflictexception), [`InternalServerException`](shapes-1.md#internalserverexception), [`ResourceNotFoundException`](shapes-1.md#resourcenotfoundexception), [`ThrottlingException`](shapes-1.md#throttlingexception), [`ValidationException`](shapes-1.md#validationexception)

### `DeleteComputeNodeGroup`

- Deletes a compute node group. You must delete all queues associated with the compute node group first.
- HTTP: `POST /` with `X-Amz-Target: AWSParallelComputingService.DeleteComputeNodeGroup`
- CLI: `aws pcs delete-compute-node-group`
- boto3: `delete_compute_node_group` (client `pcs`)
- IAM actions: `pcs:DeleteComputeNodeGroup`
- Idempotent

Request (`DeleteComputeNodeGroupRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `clusterIdentifier` | string | yes | pattern `^(pcs_[a-zA-Z0-9]+\|[A-Za-z][A-Za-z0-9-]{2,40})$` | The name or ID of the cluster of the compute node group. |
| `computeNodeGroupIdentifier` | string | yes | pattern `^(pcs_[a-zA-Z0-9]+\|[A-Za-z][A-Za-z0-9-]{2,25})$` | The name or ID of the compute node group to delete. |
| `clientToken` | string | no | length 8..100 | A unique, case-sensitive identifier that you provide to ensure the idempotency of the request. Idempotency ensures that an API request completes only once. With an idempotent request, if the original request completes successfully, the subsequent retries with the same client token return the result from the original successful request and they have no additional effect. If you don't specify a client token, the CLI and SDK automatically generate one for you. |

Response (`DeleteComputeNodeGroupResponse`):

(no members)

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`ConflictException`](shapes-1.md#conflictexception), [`InternalServerException`](shapes-1.md#internalserverexception), [`ResourceNotFoundException`](shapes-1.md#resourcenotfoundexception), [`ThrottlingException`](shapes-1.md#throttlingexception), [`ValidationException`](shapes-1.md#validationexception)

### `DeleteQueue`

- Deletes a job queue. If the compute node group associated with this queue isn't associated with any other queues, PCS terminates all the compute nodes for this queue.
- HTTP: `POST /` with `X-Amz-Target: AWSParallelComputingService.DeleteQueue`
- CLI: `aws pcs delete-queue`
- boto3: `delete_queue` (client `pcs`)
- IAM actions: `pcs:DeleteQueue`
- Idempotent

Request (`DeleteQueueRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `clusterIdentifier` | string | yes | pattern `^(pcs_[a-zA-Z0-9]+\|[A-Za-z][A-Za-z0-9-]{2,40})$` | The name or ID of the cluster of the queue. |
| `queueIdentifier` | string | yes | pattern `^(pcs_[a-zA-Z0-9]+\|[A-Za-z][A-Za-z0-9-]{2,25})$` | The name or ID of the queue to delete. |
| `clientToken` | string | no | length 8..100 | A unique, case-sensitive identifier that you provide to ensure the idempotency of the request. Idempotency ensures that an API request completes only once. With an idempotent request, if the original request completes successfully, the subsequent retries with the same client token return the result from the original successful request and they have no additional effect. If you don't specify a client token, the CLI and SDK automatically generate one for you. |

Response (`DeleteQueueResponse`):

(no members)

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`ConflictException`](shapes-1.md#conflictexception), [`InternalServerException`](shapes-1.md#internalserverexception), [`ResourceNotFoundException`](shapes-1.md#resourcenotfoundexception), [`ThrottlingException`](shapes-1.md#throttlingexception), [`ValidationException`](shapes-1.md#validationexception)

### `GetCluster`

- Returns detailed information about a running cluster in your account. This API action provides networking information, endpoint information for communication with the scheduler, and provisioning status.
- HTTP: `POST /` with `X-Amz-Target: AWSParallelComputingService.GetCluster`
- CLI: `aws pcs get-cluster`
- boto3: `get_cluster` (client `pcs`)
- IAM actions: `pcs:GetCluster`
- Read-only

Request (`GetClusterRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `clusterIdentifier` | string | yes | pattern `^(pcs_[a-zA-Z0-9]+\|[A-Za-z][A-Za-z0-9-]{2,40})$` | The name or ID of the cluster. |

Response (`GetClusterResponse`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `cluster` | [Cluster](shapes-1.md#cluster) |  | The cluster resource. |

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`ConflictException`](shapes-1.md#conflictexception), [`InternalServerException`](shapes-1.md#internalserverexception), [`ResourceNotFoundException`](shapes-1.md#resourcenotfoundexception), [`ThrottlingException`](shapes-1.md#throttlingexception), [`ValidationException`](shapes-1.md#validationexception)

### `GetComputeNodeGroup`

- Returns detailed information about a compute node group. This API action provides networking information, EC2 instance type, compute node group status, and scheduler (such as Slurm) configuration.
- HTTP: `POST /` with `X-Amz-Target: AWSParallelComputingService.GetComputeNodeGroup`
- CLI: `aws pcs get-compute-node-group`
- boto3: `get_compute_node_group` (client `pcs`)
- IAM actions: `pcs:GetComputeNodeGroup`
- Read-only

Request (`GetComputeNodeGroupRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `clusterIdentifier` | string | yes | pattern `^(pcs_[a-zA-Z0-9]+\|[A-Za-z][A-Za-z0-9-]{2,40})$` | The name or ID of the cluster. |
| `computeNodeGroupIdentifier` | string | yes | pattern `^(pcs_[a-zA-Z0-9]+\|[A-Za-z][A-Za-z0-9-]{2,25})$` | The name or ID of the compute node group. |

Response (`GetComputeNodeGroupResponse`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `computeNodeGroup` | [ComputeNodeGroup](shapes-1.md#computenodegroup) |  |  |

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`ConflictException`](shapes-1.md#conflictexception), [`InternalServerException`](shapes-1.md#internalserverexception), [`ResourceNotFoundException`](shapes-1.md#resourcenotfoundexception), [`ThrottlingException`](shapes-1.md#throttlingexception), [`ValidationException`](shapes-1.md#validationexception)

### `GetQueue`

- Returns detailed information about a queue. The information includes the compute node groups that the queue uses to schedule jobs.
- HTTP: `POST /` with `X-Amz-Target: AWSParallelComputingService.GetQueue`
- CLI: `aws pcs get-queue`
- boto3: `get_queue` (client `pcs`)
- IAM actions: `pcs:GetQueue`
- Read-only

Request (`GetQueueRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `clusterIdentifier` | string | yes | pattern `^(pcs_[a-zA-Z0-9]+\|[A-Za-z][A-Za-z0-9-]{2,40})$` | The name or ID of the cluster of the queue. |
| `queueIdentifier` | string | yes | pattern `^(pcs_[a-zA-Z0-9]+\|[A-Za-z][A-Za-z0-9-]{2,25})$` | The name or ID of the queue. |

Response (`GetQueueResponse`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `queue` | [Queue](shapes-1.md#queue) |  |  |

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`ConflictException`](shapes-1.md#conflictexception), [`InternalServerException`](shapes-1.md#internalserverexception), [`ResourceNotFoundException`](shapes-1.md#resourcenotfoundexception), [`ThrottlingException`](shapes-1.md#throttlingexception), [`ValidationException`](shapes-1.md#validationexception)

### `ListClusters`

- Returns a list of running clusters in your account.
- HTTP: `POST /` with `X-Amz-Target: AWSParallelComputingService.ListClusters`
- CLI: `aws pcs list-clusters`
- boto3: `list_clusters` (client `pcs`)
- IAM actions: `pcs:ListClusters`
- Paginated: inputToken `nextToken`, outputToken `nextToken`, pageSize `maxResults`, items `clusters`
- Read-only

Request (`ListClustersRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `nextToken` | string | no |  | The value of `nextToken` is a unique pagination token for each page of results returned. If `nextToken` is returned, there are more results available. Make the call again using the returned token to retrieve the next page. Keep all other arguments unchanged. Each pagination token expires after 24 hours. Using an expired pagination token returns an `HTTP 400 InvalidToken` error. |
| `maxResults` | integer | no | range 1..100; model default `10` | The maximum number of results that are returned per call. You can use `nextToken` to obtain further pages of results. The default is 10 results, and the maximum allowed page size is 100 results. A value of 0 uses the default. |

Response (`ListClustersResponse`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `clusters` | list<[ClusterSummary](shapes-1.md#clustersummary)> |  | The list of clusters. |
| `nextToken` | string |  | The value of `nextToken` is a unique pagination token for each page of results returned. If `nextToken` is returned, there are more results available. Make the call again using the returned token to retrieve the next page. Keep all other arguments unchanged. Each pagination token expires after 24 hours. Using an expired pagination token returns an `HTTP 400 InvalidToken` error. |

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`ConflictException`](shapes-1.md#conflictexception), [`InternalServerException`](shapes-1.md#internalserverexception), [`ResourceNotFoundException`](shapes-1.md#resourcenotfoundexception), [`ThrottlingException`](shapes-1.md#throttlingexception), [`ValidationException`](shapes-1.md#validationexception)

### `ListComputeNodeGroups`

- Returns a list of all compute node groups associated with a cluster.
- HTTP: `POST /` with `X-Amz-Target: AWSParallelComputingService.ListComputeNodeGroups`
- CLI: `aws pcs list-compute-node-groups`
- boto3: `list_compute_node_groups` (client `pcs`)
- IAM actions: `pcs:ListComputeNodeGroups`
- Paginated: inputToken `nextToken`, outputToken `nextToken`, pageSize `maxResults`, items `computeNodeGroups`
- Read-only

Request (`ListComputeNodeGroupsRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `clusterIdentifier` | string | yes | pattern `^(pcs_[a-zA-Z0-9]+\|[A-Za-z][A-Za-z0-9-]{2,40})$` | The name or ID of the cluster to list compute node groups for. |
| `nextToken` | string | no |  | The value of `nextToken` is a unique pagination token for each page of results returned. If `nextToken` is returned, there are more results available. Make the call again using the returned token to retrieve the next page. Keep all other arguments unchanged. Each pagination token expires after 24 hours. Using an expired pagination token returns an `HTTP 400 InvalidToken` error. |
| `maxResults` | integer | no | range 1..100; model default `10` | The maximum number of results that are returned per call. You can use `nextToken` to obtain further pages of results. The default is 10 results, and the maximum allowed page size is 100 results. A value of 0 uses the default. |

Response (`ListComputeNodeGroupsResponse`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `computeNodeGroups` | list<[ComputeNodeGroupSummary](shapes-1.md#computenodegroupsummary)> |  | The list of compute node groups for the cluster. |
| `nextToken` | string |  | The value of `nextToken` is a unique pagination token for each page of results returned. If `nextToken` is returned, there are more results available. Make the call again using the returned token to retrieve the next page. Keep all other arguments unchanged. Each pagination token expires after 24 hours. Using an expired pagination token returns an `HTTP 400 InvalidToken` error. |

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`ConflictException`](shapes-1.md#conflictexception), [`InternalServerException`](shapes-1.md#internalserverexception), [`ResourceNotFoundException`](shapes-1.md#resourcenotfoundexception), [`ThrottlingException`](shapes-1.md#throttlingexception), [`ValidationException`](shapes-1.md#validationexception)

### `ListQueues`

- Returns a list of all queues associated with a cluster.
- HTTP: `POST /` with `X-Amz-Target: AWSParallelComputingService.ListQueues`
- CLI: `aws pcs list-queues`
- boto3: `list_queues` (client `pcs`)
- IAM actions: `pcs:ListQueues`
- Paginated: inputToken `nextToken`, outputToken `nextToken`, pageSize `maxResults`, items `queues`
- Read-only

Request (`ListQueuesRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `clusterIdentifier` | string | yes | pattern `^(pcs_[a-zA-Z0-9]+\|[A-Za-z][A-Za-z0-9-]{2,40})$` | The name or ID of the cluster to list queues for. |
| `nextToken` | string | no |  | The value of `nextToken` is a unique pagination token for each page of results returned. If `nextToken` is returned, there are more results available. Make the call again using the returned token to retrieve the next page. Keep all other arguments unchanged. Each pagination token expires after 24 hours. Using an expired pagination token returns an `HTTP 400 InvalidToken` error. |
| `maxResults` | integer | no | range 1..100; model default `10` | The maximum number of results that are returned per call. You can use `nextToken` to obtain further pages of results. The default is 10 results, and the maximum allowed page size is 100 results. A value of 0 uses the default. |

Response (`ListQueuesResponse`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `queues` | list<[QueueSummary](shapes-1.md#queuesummary)> |  | The list of queues associated with the cluster. |
| `nextToken` | string |  | The value of `nextToken` is a unique pagination token for each page of results returned. If `nextToken` is returned, there are more results available. Make the call again using the returned token to retrieve the next page. Keep all other arguments unchanged. Each pagination token expires after 24 hours. Using an expired pagination token returns an `HTTP 400 InvalidToken` error. |

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`ConflictException`](shapes-1.md#conflictexception), [`InternalServerException`](shapes-1.md#internalserverexception), [`ResourceNotFoundException`](shapes-1.md#resourcenotfoundexception), [`ThrottlingException`](shapes-1.md#throttlingexception), [`ValidationException`](shapes-1.md#validationexception)

### `ListTagsForResource`

- Returns a list of all tags on an PCS resource.
- HTTP: `POST /` with `X-Amz-Target: AWSParallelComputingService.ListTagsForResource`
- CLI: `aws pcs list-tags-for-resource`
- boto3: `list_tags_for_resource` (client `pcs`)
- IAM actions: `pcs:ListTagsForResource`
- Read-only

Request (`ListTagsForResourceRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `resourceArn` | string | yes | length 1..1011; pattern `^arn:aws.*:pcs:.*:[0-9]{12}:.*/[a-z0-9_\-]+$` | The Amazon Resource Name (ARN) of the resource for which to list tags. |

Response (`ListTagsForResourceResponse`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `tags` | map<string, string> |  | 1 or more tags added to the resource. Each tag consists of a tag key and tag value. The tag value is optional and can be an empty string. |

Errors: [`ResourceNotFoundException`](shapes-1.md#resourcenotfoundexception)

### `RegisterComputeNodeGroupInstance`

- Important:<br>This API action isn't intended for you to use.<br>PCS uses this API action to register the compute nodes it launches in your account.
- HTTP: `POST /` with `X-Amz-Target: AWSParallelComputingService.RegisterComputeNodeGroupInstance`
- CLI: `aws pcs register-compute-node-group-instance`
- boto3: `register_compute_node_group_instance` (client `pcs`)
- IAM actions: `pcs:RegisterComputeNodeGroupInstance`

Request (`RegisterComputeNodeGroupInstanceRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `clusterIdentifier` | string | yes | pattern `^(pcs_[a-zA-Z0-9]+\|[A-Za-z][A-Za-z0-9-]{2,40})$` | The name or ID of the cluster to register the compute node group instance in. |
| `bootstrapId` | string | yes | length 1..1000; pattern `^[\S]+$` | The client-generated token to allow for retries. |

Response (`RegisterComputeNodeGroupInstanceResponse`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `nodeID` | string |  | The scheduler node ID for this instance. |
| `sharedSecret` | string | sensitive | For the Slurm scheduler, this is the shared Munge key the scheduler uses to authenticate compute node group instances. |
| `endpoints` | list<[Endpoint](shapes-1.md#endpoint)> |  | The list of endpoints available for interaction with the scheduler. |
| `clusterName` | string |  | The name of the cluster that the compute node registered into. |
| `computeNodeGroupId` | string |  | The ID of the compute node group that the compute node registered into. |
| `computeNodeGroupName` | string |  | The name of the compute node group that the compute node registered into. |
| `nodeLifecycleActions` | [NodeLifecycleActions](shapes-1.md#nodelifecycleactions) |  | The node lifecycle actions configured for the node group, including scripts to run when a compute node finishes bootstrapping or becomes ready to accept jobs. |
| `schedulerVersion` | string |  | The scheduler version that the cluster is running. A compute node uses this value to run the matching scheduler version. |
| `instanceHealthChecks` | [InstanceHealthChecks](shapes-1.md#instancehealthchecks) |  | The instance health check settings configured for the compute node group that the compute node registered into. The compute node uses these settings to configure health monitoring and deep health checks. |

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`InternalServerException`](shapes-1.md#internalserverexception)

### `TagResource`

- Adds or edits tags on an PCS resource. Each tag consists of a tag key and a tag value. The tag key and tag value are case-sensitive strings. The tag value can be an empty (null) string. To add a tag, specify a new tag key and a tag value. To edit a tag, specify an existing tag key and a new tag value.
- HTTP: `POST /` with `X-Amz-Target: AWSParallelComputingService.TagResource`
- CLI: `aws pcs tag-resource`
- boto3: `tag_resource` (client `pcs`)
- IAM actions: `pcs:TagResource`
- Idempotent

Request (`TagResourceRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `resourceArn` | string | yes | length 1..1011; pattern `^arn:aws.*:pcs:.*:[0-9]{12}:.*/[a-z0-9_\-]+$` | The Amazon Resource Name (ARN) of the resource. |
| `tags` | map<string, string> | yes | length 1..200 | 1 or more tags added to the resource. Each tag consists of a tag key and tag value. The tag value is optional and can be an empty string. |

Response (`TagResourceResponse`):

(no members)

Errors: [`ResourceNotFoundException`](shapes-1.md#resourcenotfoundexception), [`ServiceQuotaExceededException`](shapes-1.md#servicequotaexceededexception)

### `UntagResource`

- Deletes tags from an PCS resource. To delete a tag, specify the tag key and the Amazon Resource Name (ARN) of the PCS resource.
- HTTP: `POST /` with `X-Amz-Target: AWSParallelComputingService.UntagResource`
- CLI: `aws pcs untag-resource`
- boto3: `untag_resource` (client `pcs`)
- IAM actions: `pcs:UntagResource`
- Idempotent

Request (`UntagResourceRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `resourceArn` | string | yes | length 1..1011; pattern `^arn:aws.*:pcs:.*:[0-9]{12}:.*/[a-z0-9_\-]+$` | The Amazon Resource Name (ARN) of the resource. |
| `tagKeys` | list<string> | yes | length 1..200 | 1 or more tag keys to remove from the resource. Specify only tag keys and not tag values. |

Response (`UntagResourceResponse`):

(no members)

Errors: [`ResourceNotFoundException`](shapes-1.md#resourcenotfoundexception)

### `UpdateCluster`

- Updates a cluster configuration. You can update the scheduler version, modify scheduler settings, and update accounting configuration for an existing cluster. For more information about updating the scheduler version, see [Updating the scheduler version on a cluster](https://docs.aws.amazon.com/pcs/latest/userguide/working-with_clusters_version_update.html) in the PCS User Guide.<br>Note:<br>You can only update clusters that are in `ACTIVE`, `UPDATE_FAILED`, or `SUSPENDED` state. All associated resources (queues and compute node groups) must be in `ACTIVE` state before you can update the cluster.
- HTTP: `POST /` with `X-Amz-Target: AWSParallelComputingService.UpdateCluster`
- CLI: `aws pcs update-cluster`
- boto3: `update_cluster` (client `pcs`)
- IAM actions: `pcs:UpdateCluster`
- Idempotent

Request (`UpdateClusterRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `clusterIdentifier` | string | yes | pattern `^(pcs_[a-zA-Z0-9]+\|[A-Za-z][A-Za-z0-9-]{2,40})$` | The name or ID of the cluster to update. |
| `clientToken` | string | no | length 8..100 | A unique, case-sensitive identifier that you provide to ensure the idempotency of the request. Idempotency ensures that an API request completes only once. With an idempotent request, if the original request completes successfully, the subsequent retries with the same client token return the result from the original successful request and they have no additional effect. If you don't specify a client token, the CLI and SDK automatically generate one for you. |
| `slurmConfiguration` | [UpdateClusterSlurmConfigurationRequest](shapes-1.md#updateclusterslurmconfigurationrequest) | no |  | Additional options related to the Slurm scheduler. |
| `scheduler` | [UpdateSchedulerRequest](shapes-1.md#updateschedulerrequest) | no |  | The scheduler configuration to update for the cluster. Use this to update the scheduler version. For more information, see [Updating the scheduler version on a cluster](https://docs.aws.amazon.com/pcs/latest/userguide/working-with_clusters_version_update.html) in the PCS User Guide. |

Response (`UpdateClusterResponse`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `cluster` | [Cluster](shapes-1.md#cluster) |  |  |

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`ConflictException`](shapes-1.md#conflictexception), [`InternalServerException`](shapes-1.md#internalserverexception), [`ResourceNotFoundException`](shapes-1.md#resourcenotfoundexception), [`ThrottlingException`](shapes-1.md#throttlingexception), [`ValidationException`](shapes-1.md#validationexception)

### `UpdateComputeNodeGroup`

- Updates a compute node group. You can update many of the fields related to your compute node group including the configurations for networking, compute nodes, and settings specific to your scheduler (such as Slurm).
- HTTP: `POST /` with `X-Amz-Target: AWSParallelComputingService.UpdateComputeNodeGroup`
- CLI: `aws pcs update-compute-node-group`
- boto3: `update_compute_node_group` (client `pcs`)
- IAM actions: `pcs:UpdateComputeNodeGroup`, `iam:PassRole`
- Idempotent

Request (`UpdateComputeNodeGroupRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `amiId` | string | no | pattern `^(ami-[a-z0-9]+)?$` | The ID of the Amazon Machine Image (AMI) that PCS uses to launch instances. This value overrides the AMI ID in the custom launch template. Specify an empty string (`""`) to remove the AMI ID from the compute node group and use the AMI ID specified in the custom launch template. Omit this value to leave the current setting unchanged. |
| `securityGroupIds` | list<string> | no |  | The IDs of the EC2 security groups to configure directly on the compute node group. The security groups must be in the same VPC as the cluster. PCS uses these security groups instead of the security groups in the custom launch template. You can't specify this value if the custom launch template defines network interfaces. Specify an empty list (`[]`) to remove the security groups from the compute node group and use the security groups in the custom launch template. Omit this value to leave the current setting unchanged. |
| `sshKeyName` | string | no | length ..255 | The name of the EC2 key pair to configure directly on the compute node group. The key pair must exist in your account and Amazon Web Services Region. PCS uses this key pair instead of the key pair in the custom launch template. Specify an empty string (`""`) to remove the key pair from the compute node group and use the key pair in the custom launch template. Omit this value to leave the current setting unchanged. You must have permission for `ec2:DescribeKeyPairs` to specify a key pair. If you delete the key pair later, future instance launches can fail. |
| `clusterIdentifier` | string | yes | pattern `^(pcs_[a-zA-Z0-9]+\|[A-Za-z][A-Za-z0-9-]{2,40})$` | The name or ID of the cluster of the compute node group. |
| `computeNodeGroupIdentifier` | string | yes | pattern `^(pcs_[a-zA-Z0-9]+\|[A-Za-z][A-Za-z0-9-]{2,25})$` | The name or ID of the compute node group. |
| `subnetIds` | list<string> | no |  | The list of subnet IDs where the compute node group provisions instances. The subnets must be in the same VPC as the cluster. |
| `launchTemplateMode` | [LaunchTemplateMode](shapes-1.md#launchtemplatemode) | no |  | Specifies whether the compute node group uses a custom launch template or a launch template that PCS manages. Omit this value to keep the current mode.<br>Valid values:<br>- `CUSTOM` – Use a custom launch template. To switch from `MANAGED`, also provide `customLaunchTemplate`. If the compute node group already uses `CUSTOM` and you omit `customLaunchTemplate`, the existing launch template is unchanged.<br>- `MANAGED` – Use a launch template created and managed by PCS. Omit `customLaunchTemplate`. Switching to this mode removes the custom launch template association but doesn't delete the launch template.<br>When switching to `MANAGED`, the compute node group must have `amiId` and `securityGroupIds` configured. You can set these values in the same request. |
| `customLaunchTemplate` | [CustomLaunchTemplate](shapes-1.md#customlaunchtemplate) | no |  | The custom Amazon EC2 launch template to associate with the compute node group. To set or change the custom launch template, specify `id` and `version`. If you provide this value and omit `launchTemplateMode`, the compute node group must already use `CUSTOM` mode. To switch from `MANAGED` to `CUSTOM`, specify `launchTemplateMode` as `CUSTOM` and provide this value. If the compute node group already uses `CUSTOM`, omit this value while also omitting `launchTemplateMode`, or while specifying `CUSTOM`, to keep the existing custom launch template. For more information, see [Migrating a compute node group from a custom launch template](https://docs.aws.amazon.com/pcs/latest/userguide/working-with_cng_instance-settings-migrate.html) in the PCS User Guide. |
| `purchaseOption` | [PurchaseOption](shapes-1.md#purchaseoption) | no |  | Specifies how EC2 instances are purchased on your behalf. PCS supports On-Demand Instances, Spot Instances, Interruptible Capacity Reservations, On-Demand Capacity Reservations, and Amazon EC2 Capacity Blocks for ML. For more information, see [Amazon EC2 billing and purchasing options](https://docs.aws.amazon.com/AWSEC2/latest/UserGuide/instance-purchasing-options.html) in the Amazon Elastic Compute Cloud User Guide. For more information about PCS support for Capacity Blocks, see [Using Amazon EC2 Capacity Blocks for ML with PCS](https://docs.aws.amazon.com/pcs/latest/userguide/capacity-blocks.html) in the PCS User Guide. For more information about PCS support for interruptible capacity reservations, see [Using I-ODCRs with PCS](https://docs.aws.amazon.com/pcs/latest/userguide/capacity-reservations-iodcr.html) in the PCS User Guide. Choose On-Demand if you plan to use an On-Demand Capacity Reservation (ODCR). For more information, see [Using ODCRs with PCS](https://docs.aws.amazon.com/pcs/latest/userguide/capacity-reservations-odcr.html). If you don't provide this option, it defaults to On-Demand. |
| `spotOptions` | [SpotOptions](shapes-1.md#spotoptions) | no |  |  |
| `scalingConfiguration` | [ScalingConfigurationRequest](shapes-1.md#scalingconfigurationrequest) | no |  | Specifies the boundaries of the compute node group auto scaling. |
| `iamInstanceProfileArn` | string | no | pattern `^arn:aws([a-zA-Z-]{0,10})?:iam::[0-9]{12}:instance-profile/([!-~]{1,510}/)?([\w+=,.@-]{1,128})$` | The Amazon Resource Name (ARN) of the IAM instance profile used to pass an IAM role when launching EC2 instances. The role contained in your instance profile must have the `pcs:RegisterComputeNodeGroupInstance` permission and the role name must start with `AWSPCS` or must have the path `/aws-pcs/`. For more information, see [IAM instance profiles for PCS](https://docs.aws.amazon.com/pcs/latest/userguide/security-instance-profiles.html) in the PCS User Guide. |
| `slurmConfiguration` | [UpdateComputeNodeGroupSlurmConfigurationRequest](shapes-1.md#updatecomputenodegroupslurmconfigurationrequest) | no |  | Additional options related to the Slurm scheduler. |
| `nodeLifecycleActions` | [UpdateNodeLifecycleActionsRequest](shapes-1.md#updatenodelifecycleactionsrequest) | no |  | The lifecycle actions to run on compute nodes in the compute node group. Use lifecycle actions to run custom scripts at defined stages of a compute node's lifecycle, such as when a compute node finishes bootstrapping or becomes ready to accept jobs. |
| `instanceHealthChecks` | [UpdateInstanceHealthChecksRequest](shapes-1.md#updateinstancehealthchecksrequest) | no |  | The instance health check settings for the compute node group. Instance health checks detect faults on instances in the compute node group and respond with the repair action that you choose. You can configure health monitoring, deep health checks, or both. You can't specify an empty object (`{}`). Instance health checks require Slurm version 26.05 or later.<br>The settings that you specify replace all of the current instance health check settings of the compute node group. Include every setting that you want to keep. If you omit this member, the current settings don't change. If you omit `healthMonitoring` or `deepHealthChecks`, that check is turned off. You can also turn off a check: set `healthMonitoring.mode` or `deepHealthChecks.onStart.profile` to `NONE` and omit its `repairAction`. When you change these settings, PCS drains and replaces the instances in the compute node group. |
| `clientToken` | string | no | length 8..100 | A unique, case-sensitive identifier that you provide to ensure the idempotency of the request. Idempotency ensures that an API request completes only once. With an idempotent request, if the original request completes successfully, the subsequent retries with the same client token return the result from the original successful request and they have no additional effect. If you don't specify a client token, the CLI and SDK automatically generate one for you. |

Response (`UpdateComputeNodeGroupResponse`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `computeNodeGroup` | [ComputeNodeGroup](shapes-1.md#computenodegroup) |  |  |

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`ConflictException`](shapes-1.md#conflictexception), [`InternalServerException`](shapes-1.md#internalserverexception), [`ResourceNotFoundException`](shapes-1.md#resourcenotfoundexception), [`ServiceQuotaExceededException`](shapes-1.md#servicequotaexceededexception), [`ThrottlingException`](shapes-1.md#throttlingexception), [`ValidationException`](shapes-1.md#validationexception)

### `UpdateQueue`

- Updates the compute node group configuration of a queue. Use this API to change the compute node groups that the queue can send jobs to.
- HTTP: `POST /` with `X-Amz-Target: AWSParallelComputingService.UpdateQueue`
- CLI: `aws pcs update-queue`
- boto3: `update_queue` (client `pcs`)
- IAM actions: `pcs:UpdateQueue`
- Idempotent

Request (`UpdateQueueRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `clusterIdentifier` | string | yes | pattern `^(pcs_[a-zA-Z0-9]+\|[A-Za-z][A-Za-z0-9-]{2,40})$` | The name or ID of the cluster of the queue. |
| `queueIdentifier` | string | yes | pattern `^(pcs_[a-zA-Z0-9]+\|[A-Za-z][A-Za-z0-9-]{2,25})$` | The name or ID of the queue. |
| `computeNodeGroupConfigurations` | list<[ComputeNodeGroupConfiguration](shapes-1.md#computenodegroupconfiguration)> | no |  | The list of compute node group configurations to associate with the queue. Queues assign jobs to associated compute node groups. |
| `slurmConfiguration` | [UpdateQueueSlurmConfigurationRequest](shapes-1.md#updatequeueslurmconfigurationrequest) | no |  | Additional options related to the Slurm scheduler. |
| `clientToken` | string | no | length 8..100 | A unique, case-sensitive identifier that you provide to ensure the idempotency of the request. Idempotency ensures that an API request completes only once. With an idempotent request, if the original request completes successfully, the subsequent retries with the same client token return the result from the original successful request and they have no additional effect. If you don't specify a client token, the CLI and SDK automatically generate one for you. |

Response (`UpdateQueueResponse`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `queue` | [Queue](shapes-1.md#queue) |  |  |

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`ConflictException`](shapes-1.md#conflictexception), [`InternalServerException`](shapes-1.md#internalserverexception), [`ResourceNotFoundException`](shapes-1.md#resourcenotfoundexception), [`ServiceQuotaExceededException`](shapes-1.md#servicequotaexceededexception), [`ThrottlingException`](shapes-1.md#throttlingexception), [`ValidationException`](shapes-1.md#validationexception)

## Notes

- Source: https://github.com/aws/api-models-aws/blob/5f67801665323ce243c208079783ed895324e99a/models/pcs/service/2023-02-10/pcs-2023-02-10.json (api-models-aws commit `5f67801665323ce243c208079783ed895324e99a`, 2026-11-30). Generated from the Smithy JSON AST; descriptions are the model's `smithy.api#documentation` converted from HTML (paragraphs and list items joined with `<br>`).
- Source: https://docs.aws.amazon.com/service-authorization/latest/reference/list_pcs.html (Service Authorization Reference, retrieved 2026-12-01 as the Markdown twin https://docs.aws.amazon.com/service-authorization/latest/reference/full.md; CC BY-SA 4.0). IAM actions are the "IAM action" entries of the operation in the section "API operations defined by ..."; "not listed" means the documentation does not map the operation.
- Source: https://github.com/boto/botocore/blob/ba3471b9469e977642d72aea8df476b4dd26b2d1/botocore/data/pcs/2023-02-10/service-2.json (botocore 1.44.15: tag object `5fcd9d76a0711fdd02f93b0a402971921fdc2d9d`, commit `ba3471b9469e977642d72aea8df476b4dd26b2d1`; Apache-2.0). boto3 method names are botocore's `xform_name(operation, "_")` for operations present in that file.
- Not published: none for this service. The Service Authorization Reference JSON is used only for a local cross-check (it states no license); it maps no operation that the documentation leaves unmapped.
- Source: https://docs.aws.amazon.com/cli/latest/reference/pcs/index.html (AWS CLI v2 command reference 2.42.7, retrieved 2026-12-01). CLI commands are shown only when the reference lists them.

## Related

- [README](README.md)
