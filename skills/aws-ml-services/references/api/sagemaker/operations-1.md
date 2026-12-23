---
source: https://github.com/aws/api-models-aws/blob/b62fee37db08daa9e8155b8217b59c755bf40ea0/models/sagemaker/service/2017-07-24/sagemaker-2017-07-24.json
---

# Amazon SageMaker Service operations (sagemaker) (part 1/9)

## Signature / Usage

Operations of `sagemaker` (sdkId `SageMaker`, protocol `awsJson1_1`), from the Smithy model. Nested types link to `shapes-N.md`.

Generated example (not in the official docs): the request line of `AddAssociation`, built from the `awsJson1_1` protocol (`X-Amz-Target: <service>.<operation>`); no values or body.

```http
POST / HTTP/1.1
X-Amz-Target: SageMaker.AddAssociation
```

## Options / Props

### `AddAssociation`

- Creates an association between the source and the destination. A source can be associated with multiple destinations, and a destination can be associated with multiple sources. An association is a lineage tracking entity. For more information, see [Amazon SageMaker ML Lineage Tracking](https://docs.aws.amazon.com/sagemaker/latest/dg/lineage-tracking.html).
- HTTP: `POST /` with `X-Amz-Target: SageMaker.AddAssociation`
- CLI: `aws sagemaker add-association`
- boto3: `add_association` (client `sagemaker`)
- IAM actions: `sagemaker:AddAssociation`

Request (`AddAssociationRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `SourceArn` | string | yes | length 0..256; pattern `^arn:aws[a-z\-]*:sagemaker:[a-z0-9\-]*:[0-9]{12}:(experiment\|experiment-trial-component\|artifact\|action\|context)/` | The ARN of the source. |
| `DestinationArn` | string | yes | length 0..256; pattern `^arn:aws[a-z\-]*:sagemaker:[a-z0-9\-]*:[0-9]{12}:(experiment\|experiment-trial-component\|artifact\|action\|context)/` | The Amazon Resource Name (ARN) of the destination. |
| `AssociationType` | [AssociationEdgeType](shapes-1.md#associationedgetype) | no |  | The type of association. The following are suggested uses for each type. Amazon SageMaker places no restrictions on their use.<br>- ContributedTo - The source contributed to the destination or had a part in enabling the destination. For example, the training data contributed to the training job.<br>- AssociatedWith - The source is connected to the destination. For example, an approval workflow is associated with a model deployment.<br>- DerivedFrom - The destination is a modification of the source. For example, a digest output of a channel input for a processing job is derived from the original inputs.<br>- Produced - The source generated the destination. For example, a training job produced a model artifact. |

Response (`AddAssociationResponse`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `SourceArn` | string | length 0..256; pattern `^arn:aws[a-z\-]*:sagemaker:[a-z0-9\-]*:[0-9]{12}:(experiment\|experiment-trial-component\|artifact\|action\|context)/` | The ARN of the source. |
| `DestinationArn` | string | length 0..256; pattern `^arn:aws[a-z\-]*:sagemaker:[a-z0-9\-]*:[0-9]{12}:(experiment\|experiment-trial-component\|artifact\|action\|context)/` | The Amazon Resource Name (ARN) of the destination. |

Errors: [`ResourceLimitExceeded`](shapes-8.md#resourcelimitexceeded), [`ResourceNotFound`](shapes-8.md#resourcenotfound)

### `AddCandidate`

- Adds a candidate and its evaluation metrics to a leaderboard, or adds evaluation metrics to an existing candidate.<br>The candidate configuration (`CandidateConfig`) identifies the candidate. SageMaker derives the `CandidateId` from the configuration, so the same configuration always produces the same `CandidateId` on a leaderboard. The display name and labels aren't part of the identity.<br>If a candidate with the same configuration already exists on the leaderboard, `AddCandidate` updates it as follows:<br>- Adds the evaluation metrics in the request to the candidate's existing metrics.<br>- Replaces the candidate's labels if you specify `Labels`. If you don't specify `Labels`, the existing labels are kept.<br>- Keeps the existing display name. `DisplayName` takes effect only when the candidate is created.
- HTTP: `POST /` with `X-Amz-Target: SageMaker.AddCandidate`
- CLI: `aws sagemaker add-candidate`
- boto3: `add_candidate` (client `sagemaker`)
- IAM actions: `sagemaker:AddCandidate`

Request (`AddCandidateRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `LeaderboardArn` | string | yes | length 20..2048; pattern `^arn:(aws\|aws-cn\|aws-us-gov):sagemaker:[a-z0-9-]+:[0-9]{12}:leaderboard/[a-zA-Z0-9/_-]+$` | The Amazon Resource Name (ARN) of the leaderboard to add the candidate to. |
| `DisplayName` | string | no | length 0..256; pattern `^[\p{L}\p{M}\p{Z}\p{S}\p{N}\p{P}]*$` | A display name for the candidate. SageMaker uses this value only when it creates the candidate. If the candidate already exists, SageMaker keeps its existing display name. The display name can't contain control characters or format characters. |
| `Labels` | map<string, string> | no | length 0..50 | Key-value pairs that describe the candidate. Labels aren't part of the candidate's identity. If the candidate already exists, these labels replace its existing labels. To remove all labels, specify an empty map. If you don't specify labels, the existing labels are kept. Label keys and values can contain only Unicode letters, numbers, spaces, and the following characters: `_ . : / = + - @`. |
| `CandidateConfig` | [LeaderboardCandidateConfig](shapes-5.md#leaderboardcandidateconfig) | yes |  | The configuration that identifies the candidate. Candidates with the same configuration have the same `CandidateId`. |
| `EvaluationResults` | list<[LeaderboardEvaluationResult](shapes-5.md#leaderboardevaluationresult)> | yes | length 1..100 | The evaluation metrics to add to the candidate, grouped by evaluation criterion. |
| `ClientToken` | string | no | length 1..64; pattern `^[a-zA-Z0-9-]+$` | A unique, case-sensitive identifier for the request. If you don't specify a client token, the Amazon Web Services SDKs and the Amazon Web Services CLI generate one for you. |

Response (`AddCandidateResponse`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `CandidateId` | string | length 1..64; pattern `^[a-zA-Z0-9][a-zA-Z0-9\-]{0,63}$` | The ID of the candidate. If the candidate already existed, this is its existing ID. |

Errors: [`ConflictException`](shapes-3.md#conflictexception), [`ResourceLimitExceeded`](shapes-8.md#resourcelimitexceeded), [`ResourceNotFound`](shapes-8.md#resourcenotfound)

### `AddInferenceGateway`

- Adds an in-cluster inference gateway to a global inference gateway. This operation is asynchronous: the in-cluster inference gateway starts in the `ADDING` status. To check its status, call `ListInferenceGateways`. If the in-cluster inference gateway is already in the global inference gateway, the operation succeeds and returns its current status. An in-cluster inference gateway can belong to only one global inference gateway. If it already belongs to another global inference gateway, the operation fails with `ResourceInUse`. The operation fails with `ConflictException` while another operation is in progress on the global inference gateway, or if the global inference gateway failed to create.
- HTTP: `POST /` with `X-Amz-Target: SageMaker.AddInferenceGateway`
- CLI: `aws sagemaker add-inference-gateway`
- boto3: `add_inference_gateway` (client `sagemaker`)
- IAM actions: `sagemaker:AddInferenceGateway`
- Idempotent

Request (`AddInferenceGatewayRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Identifier` | string | yes | length 1..2048 | The name, Amazon Resource Name (ARN), or ID of the global inference gateway. |
| `ClusterArn` | string | yes | length 1..256; pattern `^arn:aws[a-z\-]*:sagemaker:[a-z0-9\-]+:[0-9]{12}:cluster/[a-z0-9]{12}$` | The Amazon Resource Name (ARN) of the SageMaker HyperPod cluster that runs the in-cluster inference gateway. The cluster must be in the same account and partition as the global inference gateway. It can be in a different Region, but not in an opt-in Region. |
| `Namespace` | string | yes | length 1..63; pattern `^[a-z0-9]([-a-z0-9]*[a-z0-9])?$` | The Kubernetes namespace of the in-cluster inference gateway. |
| `Name` | string | yes | length 1..253; pattern `^[a-z0-9]([-a-z0-9.]*[a-z0-9])?$` | The name of the `InferenceGatewayConfig` resource that defines the in-cluster inference gateway. |

Response (`AddInferenceGatewayResponse`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `Arn` | string | length 1..2048; pattern `^arn:aws[a-z\-]*:sagemaker:[a-z0-9\-]+:[0-9]{12}:global-inference-gateway/[a-z0-9]{12}$` | The Amazon Resource Name (ARN) of the global inference gateway. |
| `Id` | string | length 12..12; pattern `^[a-z0-9]{12}$` | The ID of the global inference gateway. |
| `Name` | string | length 1..63; pattern `^[a-zA-Z0-9](-*[a-zA-Z0-9]){0,62}$` | The name of the global inference gateway. |
| `Gateway` | [GlobalInferenceGatewayMember](shapes-4.md#globalinferencegatewaymember) |  | The in-cluster inference gateway that you added. |
| `Status` | [GlobalInferenceGatewayMemberStatus](shapes-4.md#globalinferencegatewaymemberstatus) |  | The status of the in-cluster inference gateway in the global inference gateway. |

Errors: [`ConflictException`](shapes-3.md#conflictexception), [`ResourceInUse`](shapes-8.md#resourceinuse), [`ResourceLimitExceeded`](shapes-8.md#resourcelimitexceeded), [`ResourceNotFound`](shapes-8.md#resourcenotfound)

### `AddTags`

- Adds or overwrites one or more tags for the specified SageMaker resource. You can add tags to notebook instances, training jobs, hyperparameter tuning jobs, batch transform jobs, models, labeling jobs, work teams, endpoint configurations, and endpoints.<br>Each tag consists of a key and an optional value. Tag keys must be unique per resource. For more information about tags, see For more information, see [Amazon Web Services Tagging Strategies](https://aws.amazon.com/answers/account-management/aws-tagging-strategies/).<br>Note:<br>Tags that you add to a hyperparameter tuning job by calling this API are also added to any training jobs that the hyperparameter tuning job launches after you call this API, but not to training jobs that the hyperparameter tuning job launched before you called this API. To make sure that the tags associated with a hyperparameter tuning job are also added to all training jobs that the hyperparameter tuning job launches, add the tags when you first create the tuning job by specifying them in the `Tags` parameter of [CreateHyperParameterTuningJob](https://docs.aws.amazon.com/sagemaker/latest/APIReference/API_CreateHyperParameterTuningJob.html)<br>Note:<br>Tags that you add to a SageMaker Domain or User Profile by calling this API are also added to any Apps that the Domain or User Profile launches after you call this API, but not to Apps that the Domain or User Profile launched before you called this API. To make sure that the tags associated with a Domain or User Profile are also added to all Apps that the Domain or User Profile launches, add the tags when you first create the Domain or User Profile by specifying them in the `Tags` parameter of [CreateDomain](https://docs.aws.amazon.com/sagemaker/latest/APIReference/API_CreateDomain.html) or [CreateUserProfile](https://docs.aws.amazon.com/sagemaker/latest/APIReference/API_CreateUserProfile.html).
- HTTP: `POST /` with `X-Amz-Target: SageMaker.AddTags`
- CLI: `aws sagemaker add-tags`
- boto3: `add_tags` (client `sagemaker`)
- IAM actions: `sagemaker:AddTags`

Request (`AddTagsInput`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `ResourceArn` | string | yes | length 0..256; pattern `^arn:aws[a-z-]*:sagemaker:[a-z0-9-]*:[0-9]{12}:.+$` | The Amazon Resource Name (ARN) of the resource that you want to tag. |
| `Tags` | list<[Tag](shapes-10.md#tag)> | yes | length 0..50 | An array of key-value pairs. You can use tags to categorize your Amazon Web Services resources in different ways, for example, by purpose, owner, or environment. For more information, see [Tagging Amazon Web Services Resources](https://docs.aws.amazon.com/general/latest/gr/aws_tagging.html). |

Response (`AddTagsOutput`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `Tags` | list<[Tag](shapes-10.md#tag)> | length 0..50 | A list of tags associated with the SageMaker resource. |

### `AssociateTrialComponent`

- Associates a trial component with a trial. A trial component can be associated with multiple trials. To disassociate a trial component from a trial, call the [DisassociateTrialComponent](https://docs.aws.amazon.com/sagemaker/latest/APIReference/API_DisassociateTrialComponent.html) API.
- HTTP: `POST /` with `X-Amz-Target: SageMaker.AssociateTrialComponent`
- CLI: `aws sagemaker associate-trial-component`
- boto3: `associate_trial_component` (client `sagemaker`)
- IAM actions: `sagemaker:AssociateTrialComponent`

Request (`AssociateTrialComponentRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `TrialComponentName` | string | yes | length 1..120; pattern `^[a-zA-Z0-9](-*[a-zA-Z0-9]){0,119}$` | The name of the component to associated with the trial. |
| `TrialName` | string | yes | length 1..120; pattern `^[a-zA-Z0-9](-*[a-zA-Z0-9]){0,119}$` | The name of the trial to associate with. |

Response (`AssociateTrialComponentResponse`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `TrialComponentArn` | string | length 0..256; pattern `^arn:aws[a-z\-]*:sagemaker:[a-z0-9\-]*:[0-9]{12}:experiment-trial-component/` | The Amazon Resource Name (ARN) of the trial component. |
| `TrialArn` | string | length 0..256; pattern `^arn:aws[a-z\-]*:sagemaker:[a-z0-9\-]*:[0-9]{12}:experiment-trial/` | The Amazon Resource Name (ARN) of the trial. |

Errors: [`ResourceLimitExceeded`](shapes-8.md#resourcelimitexceeded), [`ResourceNotFound`](shapes-8.md#resourcenotfound)

### `AttachClusterNodeNetworkInterface`

- Attaches an elastic network interface (ENI) to a node in a HyperPod cluster.<br>To use this operation, you must have the `sagemaker:AttachClusterNodeNetworkInterface` permission.
- HTTP: `POST /` with `X-Amz-Target: SageMaker.AttachClusterNodeNetworkInterface`
- CLI: `aws sagemaker attach-cluster-node-network-interface`
- boto3: `attach_cluster_node_network_interface` (client `sagemaker`)
- IAM actions: `sagemaker:AttachClusterNodeNetworkInterface`

Request (`AttachClusterNodeNetworkInterfaceRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `ClusterName` | string | yes | length 0..256; pattern `^((arn:aws[a-z\-]*:sagemaker:[a-z0-9\-]*:[0-9]{12}:cluster/[a-z0-9]{12})\|([a-zA-Z0-9](-*[a-zA-Z0-9]){0,62}))$` | The name or Amazon Resource Name (ARN) of the SageMaker HyperPod cluster that contains the target node. |
| `NodeId` | string | yes | length 1..256; pattern `^i-[a-f0-9]{8}(?:[a-f0-9]{9})?$` | The unique identifier of the cluster node to which you want to attach the network interface. The node must belong to your specified HyperPod cluster and cannot be part of a Restricted Instance Group (RIG). |
| `NetworkInterfaceId` | string | yes | length 1..21; pattern `^eni-[0-9a-f]{8}(?:[0-9a-f]{9})?$` | The unique identifier of the elastic network interface (ENI) to attach. |

Response (`AttachClusterNodeNetworkInterfaceResponse`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `ClusterArn` | string | length 0..256; pattern `^arn:aws[a-z\-]*:sagemaker:[a-z0-9\-]*:[0-9]{12}:cluster/[a-z0-9]{12}$` | The Amazon Resource Name (ARN) of your SageMaker HyperPod cluster where the network interface attachment operation was performed. |
| `NodeId` | string | length 1..256; pattern `^i-[a-f0-9]{8}(?:[a-f0-9]{9})?$` | The unique identifier of the cluster node where your network interface was attached. |
| `NetworkInterfaceId` | string | length 1..21; pattern `^eni-[0-9a-f]{8}(?:[0-9a-f]{9})?$` | The unique identifier of the elastic network interface (ENI) that was attached. |
| `AttachmentId` | string | length 1..28; pattern `^eni-attach-[0-9a-f]{8}(?:[0-9a-f]{9})?$` | The unique identifier of the network interface attachment. Use this value to reference or detach the network interface later. |

Errors: [`ResourceLimitExceeded`](shapes-8.md#resourcelimitexceeded), [`ResourceNotFound`](shapes-8.md#resourcenotfound)

### `AttachClusterNodeVolume`

- Attaches your Amazon Elastic Block Store (Amazon EBS) volume to a node in your EKS orchestrated HyperPod cluster.<br>This API works with the Amazon Elastic Block Store (Amazon EBS) Container Storage Interface (CSI) driver to manage the lifecycle of persistent storage in your HyperPod EKS clusters.
- HTTP: `POST /` with `X-Amz-Target: SageMaker.AttachClusterNodeVolume`
- CLI: `aws sagemaker attach-cluster-node-volume`
- boto3: `attach_cluster_node_volume` (client `sagemaker`)
- IAM actions: `sagemaker:AttachClusterNodeVolume`

Request (`AttachClusterNodeVolumeRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `ClusterArn` | string | yes | length 0..256; pattern `^arn:aws[a-z\-]*:sagemaker:[a-z0-9\-]*:[0-9]{12}:cluster/[a-z0-9]{12}$` | The Amazon Resource Name (ARN) of your SageMaker HyperPod cluster containing the target node. Your cluster must use EKS as the orchestration and be in the `InService` state. |
| `NodeId` | string | yes | length 1..256; pattern `^i-[a-f0-9]{8}(?:[a-f0-9]{9})?$` | The unique identifier of the cluster node to which you want to attach the volume. The node must belong to your specified HyperPod cluster and cannot be part of a Restricted Instance Group (RIG). |
| `VolumeId` | string | yes | length 1..256; pattern `^vol-[a-f0-9]{8}(?:[a-f0-9]{9})?$` | The unique identifier of your EBS volume to attach. The volume must be in the `available` state. |

Response (`AttachClusterNodeVolumeResponse`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `ClusterArn` | string | length 0..256; pattern `^arn:aws[a-z\-]*:sagemaker:[a-z0-9\-]*:[0-9]{12}:cluster/[a-z0-9]{12}$` | The Amazon Resource Name (ARN) of your SageMaker HyperPod cluster where the volume attachment operation was performed. |
| `NodeId` | string | length 1..256; pattern `^i-[a-f0-9]{8}(?:[a-f0-9]{9})?$` | The unique identifier of the cluster node where your volume was attached. |
| `VolumeId` | string | length 1..256; pattern `^vol-[a-f0-9]{8}(?:[a-f0-9]{9})?$` | The unique identifier of your EBS volume that was attached. |
| `AttachTime` | timestamp |  | The timestamp when the volume attachment operation was initiated by the SageMaker HyperPod service. |
| `Status` | [VolumeAttachmentStatus](shapes-11.md#volumeattachmentstatus) |  | The current status of your volume attachment operation. |
| `DeviceName` | string | length 1..32; pattern `^/dev/(xvd[a-z]\|sd[b-z]\|sd[f-p][1-6])$` | The device name assigned to your attached volume on the target instance. |

Errors: [`ResourceNotFound`](shapes-8.md#resourcenotfound)

### `BatchAddClusterNodes`

- Adds nodes to a HyperPod cluster by incrementing the target count for one or more instance groups. This operation returns a unique `NodeLogicalId` for each node being added, which can be used to track the provisioning status of the node. This API provides a safer alternative to `UpdateCluster` for scaling operations by avoiding unintended configuration changes.<br>Note:<br>This API is only supported for clusters using `Continuous` as the `NodeProvisioningMode`.
- HTTP: `POST /` with `X-Amz-Target: SageMaker.BatchAddClusterNodes`
- CLI: `aws sagemaker batch-add-cluster-nodes`
- boto3: `batch_add_cluster_nodes` (client `sagemaker`)
- IAM actions: `sagemaker:BatchAddClusterNodes`

Request (`BatchAddClusterNodesRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `ClusterName` | string | yes | length 0..256; pattern `^((arn:aws[a-z\-]*:sagemaker:[a-z0-9\-]*:[0-9]{12}:cluster/[a-z0-9]{12})\|([a-zA-Z0-9](-*[a-zA-Z0-9]){0,62}))$` | The name of the HyperPod cluster to which you want to add nodes. |
| `ClientToken` | string | no | length ..64; pattern `^[\x21-\x7E]+$` | A unique, case-sensitive identifier that you provide to ensure the idempotency of the request. This token is valid for 8 hours. If you retry the request with the same client token within this timeframe and the same parameters, the API returns the same set of `NodeLogicalIds` with their latest status. |
| `NodesToAdd` | list<[AddClusterNodeSpecification](shapes-2.md#addclusternodespecification)> | yes | length 1..5 | A list of instance groups and the number of nodes to add to each. You can specify up to 5 instance groups in a single request, with a maximum of 50 nodes total across all instance groups. |

Response (`BatchAddClusterNodesResponse`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `Successful` | list<[NodeAdditionResult](shapes-6.md#nodeadditionresult)> |  | A list of `NodeLogicalIDs` that were successfully added to the cluster. The `NodeLogicalID` is unique per cluster and does not change between instance replacements. Each entry includes a `NodeLogicalId` that can be used to track the node's provisioning status (with `DescribeClusterNode`), the instance group name, and the current status of the node. |
| `Failed` | list<[BatchAddClusterNodesError](shapes-2.md#batchaddclusternodeserror)> |  | A list of errors that occurred during the node addition operation. Each entry includes the instance group name, error code, number of failed additions, and an error message. |

Errors: [`ResourceLimitExceeded`](shapes-8.md#resourcelimitexceeded), [`ResourceNotFound`](shapes-8.md#resourcenotfound)

### `BatchDeleteClusterNodes`

- Deletes specific nodes within a SageMaker HyperPod cluster. `BatchDeleteClusterNodes` accepts a cluster name and a list of node IDs.<br>Important:<br>- To safeguard your work, back up your data to Amazon S3 or an FSx for Lustre file system before invoking the API on a worker node group. This will help prevent any potential data loss from the instance root volume. For more information about backup, see [Use the backup script provided by SageMaker HyperPod](https://docs.aws.amazon.com/sagemaker/latest/dg/sagemaker-hyperpod-operate-cli-command.html#sagemaker-hyperpod-operate-cli-command-update-cluster-software-backup).<br>- If you want to invoke this API on an existing cluster, you'll first need to patch the cluster by running the [UpdateClusterSoftware API](https://docs.aws.amazon.com/sagemaker/latest/APIReference/API_UpdateClusterSoftware.html). For more information about patching a cluster, see [Update the SageMaker HyperPod platform software of a cluster](https://docs.aws.amazon.com/sagemaker/latest/dg/sagemaker-hyperpod-operate-cli-command.html#sagemaker-hyperpod-operate-cli-command-update-cluster-software).
- HTTP: `POST /` with `X-Amz-Target: SageMaker.BatchDeleteClusterNodes`
- CLI: `aws sagemaker batch-delete-cluster-nodes`
- boto3: `batch_delete_cluster_nodes` (client `sagemaker`)
- IAM actions: `sagemaker:BatchDeleteClusterNodes`

Request (`BatchDeleteClusterNodesRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `ClusterName` | string | yes | length 0..256; pattern `^((arn:aws[a-z\-]*:sagemaker:[a-z0-9\-]*:[0-9]{12}:cluster/[a-z0-9]{12})\|([a-zA-Z0-9](-*[a-zA-Z0-9]){0,62}))$` | The name of the SageMaker HyperPod cluster from which to delete the specified nodes. |
| `NodeIds` | list<string> | no | length 1..3000 | A list of node IDs to be deleted from the specified cluster.<br>Note:<br>- For SageMaker HyperPod clusters using the Slurm workload manager, you cannot remove instances that are configured as Slurm controller nodes.<br>- If you need to delete more than 99 instances, contact [Support](http://aws.amazon.com/contact-us/) for assistance. |
| `NodeLogicalIds` | list<string> | no | length 1..99 | A list of `NodeLogicalIds` identifying the nodes to be deleted. You can specify up to 50 `NodeLogicalIds`. You must specify either `NodeLogicalIds`, `InstanceIds`, or both, with a combined maximum of 50 identifiers. |

Response (`BatchDeleteClusterNodesResponse`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `Failed` | list<[BatchDeleteClusterNodesError](shapes-2.md#batchdeleteclusternodeserror)> | length 1..3000 | A list of errors encountered when deleting the specified nodes. |
| `Successful` | list<string> | length 1..3000 | A list of node IDs that were successfully deleted from the specified cluster. |
| `FailedNodeLogicalIds` | list<[BatchDeleteClusterNodeLogicalIdsError](shapes-2.md#batchdeleteclusternodelogicalidserror)> | length 1..99 | A list of `NodeLogicalIds` that could not be deleted, along with error information explaining why the deletion failed. |
| `SuccessfulNodeLogicalIds` | list<string> | length 1..99 | A list of `NodeLogicalIds` that were successfully deleted from the cluster. |

Errors: [`ResourceNotFound`](shapes-8.md#resourcenotfound)

### `BatchDescribeModelPackage`

- This action batch describes a list of versioned model packages
- HTTP: `POST /` with `X-Amz-Target: SageMaker.BatchDescribeModelPackage`
- CLI: `aws sagemaker batch-describe-model-package`
- boto3: `batch_describe_model_package` (client `sagemaker`)
- IAM actions: `sagemaker:BatchDescribeModelPackage`

Request (`BatchDescribeModelPackageInput`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `ModelPackageArnList` | list<string> | yes | length 1..100 | The list of Amazon Resource Name (ARN) of the model package groups. |

Response (`BatchDescribeModelPackageOutput`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `ModelPackageSummaries` | map<string, [BatchDescribeModelPackageSummary](shapes-11.md#batchdescribemodelpackagesummary)> |  | The summaries for the model package versions |
| `BatchDescribeModelPackageErrorMap` | map<string, [BatchDescribeModelPackageError](shapes-2.md#batchdescribemodelpackageerror)> |  | A map of the resource and BatchDescribeModelPackageError objects reporting the error associated with describing the model package. |

### `BatchRebootClusterNodes`

- Reboots specific nodes within a SageMaker HyperPod cluster using a soft recovery mechanism. `BatchRebootClusterNodes` performs a graceful reboot of the specified nodes by calling the Amazon Elastic Compute Cloud `RebootInstances` API, which attempts to cleanly shut down the operating system before restarting the instance.<br>This operation is useful for recovering from transient issues or applying certain configuration changes that require a restart.<br>Note:<br>- Rebooting a node may cause temporary service interruption for workloads running on that node. Ensure your workloads can handle node restarts or use appropriate scheduling to minimize impact.<br>- You can reboot up to 25 nodes in a single request.<br>- For SageMaker HyperPod clusters using the Slurm workload manager, ensure rebooting nodes will not disrupt critical cluster operations.
- HTTP: `POST /` with `X-Amz-Target: SageMaker.BatchRebootClusterNodes`
- CLI: `aws sagemaker batch-reboot-cluster-nodes`
- boto3: `batch_reboot_cluster_nodes` (client `sagemaker`)
- IAM actions: `sagemaker:BatchRebootClusterNodes`

Request (`BatchRebootClusterNodesRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `ClusterName` | string | yes | length 0..256; pattern `^((arn:aws[a-z\-]*:sagemaker:[a-z0-9\-]*:[0-9]{12}:cluster/[a-z0-9]{12})\|([a-zA-Z0-9](-*[a-zA-Z0-9]){0,62}))$` | The name or Amazon Resource Name (ARN) of the SageMaker HyperPod cluster containing the nodes to reboot. |
| `NodeIds` | list<string> | no | length 1..25 | A list of EC2 instance IDs to reboot using soft recovery. You can specify between 1 and 25 instance IDs.<br>Note:<br>- Either `NodeIds` or `NodeLogicalIds` must be provided (or both), but at least one is required.<br>- Each instance ID must follow the pattern `i-` followed by 17 hexadecimal characters (for example, `i-0123456789abcdef0`). |
| `NodeLogicalIds` | list<string> | no | length 1..25 | A list of logical node IDs to reboot using soft recovery. You can specify between 1 and 25 logical node IDs.<br>The `NodeLogicalId` is a unique identifier that persists throughout the node's lifecycle and can be used to track nodes that are still being provisioned and don't yet have an EC2 instance ID assigned.<br>Important:<br>- This parameter is only supported for clusters using `Continuous` as the `NodeProvisioningMode`. For clusters using the default provisioning mode, use `NodeIds` instead.<br>- Either `NodeIds` or `NodeLogicalIds` must be provided (or both), but at least one is required. |

Response (`BatchRebootClusterNodesResponse`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `Successful` | list<string> | length 1..3000 | A list of EC2 instance IDs for which the reboot operation was successfully initiated. |
| `Failed` | list<[BatchRebootClusterNodesError](shapes-2.md#batchrebootclusternodeserror)> | length 0..25 | A list of errors encountered for EC2 instance IDs that could not be rebooted. Each error includes the instance ID, an error code, and a descriptive message. |
| `FailedNodeLogicalIds` | list<[BatchRebootClusterNodeLogicalIdsError](shapes-2.md#batchrebootclusternodelogicalidserror)> | length 0..25 | A list of errors encountered for logical node IDs that could not be rebooted. Each error includes the logical node ID, an error code, and a descriptive message. This field is only present when `NodeLogicalIds` were provided in the request. |
| `SuccessfulNodeLogicalIds` | list<string> | length 1..99 | A list of logical node IDs for which the reboot operation was successfully initiated. This field is only present when `NodeLogicalIds` were provided in the request. |

Errors: [`ResourceNotFound`](shapes-8.md#resourcenotfound)

### `BatchReplaceClusterNodes`

- Replaces specific nodes within a SageMaker HyperPod cluster with new hardware. `BatchReplaceClusterNodes` terminates the specified instances and provisions new replacement instances with the same configuration but fresh hardware. The Amazon Machine Image (AMI) and instance configuration remain the same.<br>This operation is useful for recovering from hardware failures or persistent issues that cannot be resolved through a reboot.<br>Important:<br>- Data Loss Warning: Replacing nodes destroys all instance volumes, including both root and secondary volumes. All data stored on these volumes will be permanently lost and cannot be recovered.<br>- To safeguard your work, back up your data to Amazon S3 or an FSx for Lustre file system before invoking the API on a worker node group. This will help prevent any potential data loss from the instance root volume. For more information about backup, see [Use the backup script provided by SageMaker HyperPod](https://docs.aws.amazon.com/sagemaker/latest/dg/sagemaker-hyperpod-operate-cli-command.html#sagemaker-hyperpod-operate-cli-command-update-cluster-software-backup).<br>- If you want to invoke this API on an existing cluster, you'll first need to patch the cluster by running the [UpdateClusterSoftware API](https://docs.aws.amazon.com/sagemaker/latest/APIReference/API_UpdateClusterSoftware.html). For more information about patching a cluster, see [Update the SageMaker HyperPod platform software of a cluster](https://docs.aws.amazon.com/sagemaker/latest/dg/sagemaker-hyperpod-operate-cli-command.html#sagemaker-hyperpod-operate-cli-command-update-cluster-software).<br>- You can replace up to 25 nodes in a single request.
- HTTP: `POST /` with `X-Amz-Target: SageMaker.BatchReplaceClusterNodes`
- CLI: `aws sagemaker batch-replace-cluster-nodes`
- boto3: `batch_replace_cluster_nodes` (client `sagemaker`)
- IAM actions: `sagemaker:BatchReplaceClusterNodes`

Request (`BatchReplaceClusterNodesRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `ClusterName` | string | yes | length 0..256; pattern `^((arn:aws[a-z\-]*:sagemaker:[a-z0-9\-]*:[0-9]{12}:cluster/[a-z0-9]{12})\|([a-zA-Z0-9](-*[a-zA-Z0-9]){0,62}))$` | The name or Amazon Resource Name (ARN) of the SageMaker HyperPod cluster containing the nodes to replace. |
| `NodeIds` | list<string> | no | length 1..25 | A list of EC2 instance IDs to replace with new hardware. You can specify between 1 and 25 instance IDs.<br>Important:<br>Replace operations destroy all instance volumes (root and secondary). Ensure you have backed up any important data before proceeding.<br>Note:<br>- Either `NodeIds` or `NodeLogicalIds` must be provided (or both), but at least one is required.<br>- Each instance ID must follow the pattern `i-` followed by 17 hexadecimal characters (for example, `i-0123456789abcdef0`).<br>- For SageMaker HyperPod clusters using the Slurm workload manager, you cannot replace instances that are configured as Slurm controller nodes. |
| `NodeLogicalIds` | list<string> | no | length 1..25 | A list of logical node IDs to replace with new hardware. You can specify between 1 and 25 logical node IDs.<br>The `NodeLogicalId` is a unique identifier that persists throughout the node's lifecycle and can be used to track nodes that are still being provisioned and don't yet have an EC2 instance ID assigned.<br>Important:<br>- Replace operations destroy all instance volumes (root and secondary). Ensure you have backed up any important data before proceeding.<br>- This parameter is only supported for clusters using `Continuous` as the `NodeProvisioningMode`. For clusters using the default provisioning mode, use `NodeIds` instead.<br>- Either `NodeIds` or `NodeLogicalIds` must be provided (or both), but at least one is required. |

Response (`BatchReplaceClusterNodesResponse`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `Successful` | list<string> | length 1..3000 | A list of EC2 instance IDs for which the replacement operation was successfully initiated. |
| `Failed` | list<[BatchReplaceClusterNodesError](shapes-2.md#batchreplaceclusternodeserror)> | length 0..25 | A list of errors encountered for EC2 instance IDs that could not be replaced. Each error includes the instance ID, an error code, and a descriptive message. |
| `FailedNodeLogicalIds` | list<[BatchReplaceClusterNodeLogicalIdsError](shapes-2.md#batchreplaceclusternodelogicalidserror)> | length 0..25 | A list of errors encountered for logical node IDs that could not be replaced. Each error includes the logical node ID, an error code, and a descriptive message. This field is only present when `NodeLogicalIds` were provided in the request. |
| `SuccessfulNodeLogicalIds` | list<string> | length 1..99 | A list of logical node IDs for which the replacement operation was successfully initiated. This field is only present when `NodeLogicalIds` were provided in the request. |

Errors: [`ResourceNotFound`](shapes-8.md#resourcenotfound)

### `CreateAIBenchmarkJob`

- Creates a benchmark job that runs performance benchmarks against inference infrastructure using a predefined AI workload configuration. The benchmark job measures metrics such as latency, throughput, and cost for your generative AI inference endpoints.
- HTTP: `POST /` with `X-Amz-Target: SageMaker.CreateAIBenchmarkJob`
- CLI: `aws sagemaker create-ai-benchmark-job`
- boto3: `create_ai_benchmark_job` (client `sagemaker`)
- IAM actions: `sagemaker:AddTags`, `sagemaker:CreateAIBenchmarkJob`, `iam:PassRole`

Request (`CreateAIBenchmarkJobRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `AIBenchmarkJobName` | string | yes | length 1..63; pattern `^[a-zA-Z0-9](-*[a-zA-Z0-9]){0,62}$` | The name of the AI benchmark job. The name must be unique within your Amazon Web Services account in the current Amazon Web Services Region. |
| `BenchmarkTarget` | [AIBenchmarkTarget](shapes-1.md#aibenchmarktarget) | yes |  | The target endpoint to benchmark. Specify a SageMaker endpoint by providing its name or Amazon Resource Name (ARN). |
| `OutputConfig` | [AIBenchmarkOutputConfig](shapes-1.md#aibenchmarkoutputconfig) | yes |  | The output configuration for the benchmark job, including the Amazon S3 location where benchmark results are stored. |
| `AIWorkloadConfigIdentifier` | string | yes | length 1..256; pattern `^(arn:aws[a-z\-]*:sagemaker:[a-z0-9\-]*:[0-9]{12}:[a-z\-]*/)?([a-zA-Z0-9]([a-zA-Z0-9\-]){0,62})(?<!-)$` | The name or Amazon Resource Name (ARN) of the AI workload configuration to use for this benchmark job. |
| `RoleArn` | string | yes | length 20..2048; pattern `^arn:aws[a-z\-]*:iam::\d{12}:role/?[a-zA-Z_0-9+=,.@\-_/]+$` | The Amazon Resource Name (ARN) of an IAM role that enables Amazon SageMaker AI to perform tasks on your behalf. |
| `NetworkConfig` | [AIBenchmarkNetworkConfig](shapes-12.md#aibenchmarknetworkconfig) | no |  | The network configuration for the benchmark job, including VPC settings. |
| `Tags` | list<[Tag](shapes-10.md#tag)> | no | length 0..50 | The metadata that you apply to Amazon Web Services resources to help you categorize and organize them. Each tag consists of a key and a value, both of which you define. |

Response (`CreateAIBenchmarkJobResponse`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `AIBenchmarkJobArn` | string | length 0..256; pattern `^arn:aws[a-z\-]*:sagemaker:[a-z0-9\-]*:[0-9]{12}:ai-benchmark-job/[a-zA-Z0-9](-*[a-zA-Z0-9]){0,62}$` | The Amazon Resource Name (ARN) of the created benchmark job. |

Errors: [`ResourceInUse`](shapes-8.md#resourceinuse), [`ResourceLimitExceeded`](shapes-8.md#resourcelimitexceeded), [`ResourceNotFound`](shapes-8.md#resourcenotfound)

### `CreateAIRecommendationJob`

- Creates a recommendation job that generates intelligent optimization recommendations for generative AI inference deployments. The job analyzes your model, workload configuration, and performance targets to recommend optimal instance types, model optimization techniques (such as quantization and speculative decoding), and deployment configurations.
- HTTP: `POST /` with `X-Amz-Target: SageMaker.CreateAIRecommendationJob`
- CLI: `aws sagemaker create-ai-recommendation-job`
- boto3: `create_ai_recommendation_job` (client `sagemaker`)
- IAM actions: `sagemaker:AddTags`, `sagemaker:CreateAIRecommendationJob`, `iam:PassRole`

Request (`CreateAIRecommendationJobRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `AIRecommendationJobName` | string | yes | length 1..63; pattern `^[a-zA-Z0-9](-*[a-zA-Z0-9]){0,62}$` | The name of the AI recommendation job. The name must be unique within your Amazon Web Services account in the current Amazon Web Services Region. |
| `ModelSource` | [AIModelSource](shapes-1.md#aimodelsource) | yes |  | The source of the model to optimize. Specify the Amazon S3 location of the model artifacts. |
| `OutputConfig` | [AIRecommendationOutputConfig](shapes-1.md#airecommendationoutputconfig) | yes |  | The output configuration for the recommendation job, including the Amazon S3 location for results and an optional model package group where the optimized model is registered. |
| `AIWorkloadConfigIdentifier` | string | yes | length 1..256; pattern `^(arn:aws[a-z\-]*:sagemaker:[a-z0-9\-]*:[0-9]{12}:[a-z\-]*/)?([a-zA-Z0-9]([a-zA-Z0-9\-]){0,62})(?<!-)$` | The name or Amazon Resource Name (ARN) of the AI workload configuration to use for this recommendation job. |
| `PerformanceTarget` | [AIRecommendationPerformanceTarget](shapes-1.md#airecommendationperformancetarget) | yes |  | The performance targets for the recommendation job. Specify a constraint on a metric such as time to first token (`ttft-ms`), `throughput`, or `cost`. Where numeric performance targets are enabled, you can also set a `Target` on the constraint, such as a p90 `ttft-ms` of at most 300 milliseconds, and the service lists the recommendations that meet it first. |
| `RoleArn` | string | yes | length 20..2048; pattern `^arn:aws[a-z\-]*:iam::\d{12}:role/?[a-zA-Z_0-9+=,.@\-_/]+$` | The Amazon Resource Name (ARN) of an IAM role that enables Amazon SageMaker AI to perform tasks on your behalf. You must use a role in your account. |
| `InferenceSpecification` | [AIRecommendationInferenceSpecification](shapes-1.md#airecommendationinferencespecification) | no |  | The inference framework configuration. Specify the framework (such as LMI or vLLM) for the recommendation job. |
| `OptimizeModel` | boolean | no |  | Whether to allow model optimization techniques such as quantization, speculative decoding, and kernel tuning. The default is `true`. For a numeric performance target on `requests-per-second`, model optimization can use your dataset to train a speculative-decoding draft model. Before you set `OptimizeModel` to `true` with such a target, create the AIWorkloadConfig with a `DatasetConfig`. Otherwise, the service rejects the request or the job fails. To run without a dataset, set `OptimizeModel` to `false`. |
| `ComputeSpec` | [AIRecommendationComputeSpec](shapes-1.md#airecommendationcomputespec) | no |  | The compute resource specification for the recommendation job. You can specify up to 3 instance types to consider, and optionally provide capacity reservation configuration. Use `ResourceLimits` to cap the accelerator devices that a recommended deployment can use on each instance type. To run the job on a SageMaker HyperPod cluster, use `ClusterConfig`. |
| `AdapterSource` | [AIAdapterSource](shapes-1.md#aiadaptersource) | no |  | The LoRA adapter source for the recommendation job. Specify either a list of model package ARNs or Amazon S3 URIs for your LoRA adapters. When this parameter is absent, the recommendation job runs without LoRA adapter support. With LoRA adapters, a `Target` on `ttft-ms`, `throughput`, or `cost` isn't applied, and a `Target` on any other metric is rejected. |
| `Tags` | list<[Tag](shapes-10.md#tag)> | no | length 0..50 | The metadata that you apply to Amazon Web Services resources to help you categorize and organize them. |

Response (`CreateAIRecommendationJobResponse`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `AIRecommendationJobArn` | string | length 0..256; pattern `^arn:aws[a-z\-]*:sagemaker:[a-z0-9\-]*:[0-9]{12}:ai-recommendation-job/[a-zA-Z0-9](-*[a-zA-Z0-9]){0,62}$` | The Amazon Resource Name (ARN) of the created recommendation job. |

Errors: [`ResourceInUse`](shapes-8.md#resourceinuse), [`ResourceLimitExceeded`](shapes-8.md#resourcelimitexceeded), [`ResourceNotFound`](shapes-8.md#resourcenotfound)

### `CreateAIWorkloadConfig`

- Creates a reusable AI workload configuration that defines datasets, data sources, and benchmark tool settings for consistent performance testing of generative AI inference deployments on Amazon SageMaker AI.
- HTTP: `POST /` with `X-Amz-Target: SageMaker.CreateAIWorkloadConfig`
- CLI: `aws sagemaker create-ai-workload-config`
- boto3: `create_ai_workload_config` (client `sagemaker`)
- IAM actions: `sagemaker:AddTags`, `sagemaker:CreateAIWorkloadConfig`

Request (`CreateAIWorkloadConfigRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `AIWorkloadConfigName` | string | yes | length 1..63; pattern `^[a-zA-Z0-9](-*[a-zA-Z0-9]){0,62}$` | The name of the AI workload configuration. The name must be unique within your Amazon Web Services account in the current Amazon Web Services Region. |
| `DatasetConfig` | [AIDatasetConfig](shapes-1.md#aidatasetconfig) | no |  | The dataset configuration for the workload. Specify input data channels with their data sources for benchmark workloads. |
| `AIWorkloadConfigs` | [AIWorkloadConfigs](shapes-12.md#aiworkloadconfigs) | no |  | The benchmark tool configuration and workload specification. Provide the specification as an inline YAML or JSON string. |
| `Tags` | list<[Tag](shapes-10.md#tag)> | no | length 0..50 | The metadata that you apply to Amazon Web Services resources to help you categorize and organize them. Each tag consists of a key and a value, both of which you define. For more information, see [Tagging Amazon Web Services Resources](https://docs.aws.amazon.com/general/latest/gr/aws_tagging.html) in the Amazon Web Services General Reference. |

Response (`CreateAIWorkloadConfigResponse`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `AIWorkloadConfigArn` | string | length 0..256; pattern `^arn:aws[a-z\-]*:sagemaker:[a-z0-9\-]*:[0-9]{12}:ai-workload-config/[a-zA-Z0-9](-*[a-zA-Z0-9]){0,62}$` | The Amazon Resource Name (ARN) of the created AI workload configuration. |

Errors: [`ResourceInUse`](shapes-8.md#resourceinuse), [`ResourceLimitExceeded`](shapes-8.md#resourcelimitexceeded)

### `CreateAction`

- Creates an action. An action is a lineage tracking entity that represents an action or activity. For example, a model deployment or an HPO job. Generally, an action involves at least one input or output artifact. For more information, see [Amazon SageMaker ML Lineage Tracking](https://docs.aws.amazon.com/sagemaker/latest/dg/lineage-tracking.html).
- HTTP: `POST /` with `X-Amz-Target: SageMaker.CreateAction`
- CLI: `aws sagemaker create-action`
- boto3: `create_action` (client `sagemaker`)
- IAM actions: `sagemaker:AddTags`, `sagemaker:CreateAction`

Request (`CreateActionRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `ActionName` | string | yes | length 1..120; pattern `^[a-zA-Z0-9](-*[a-zA-Z0-9]){0,119}$` | The name of the action. Must be unique to your account in an Amazon Web Services Region. |
| `Source` | [ActionSource](shapes-1.md#actionsource) | yes |  | The source type, ID, and URI. |
| `ActionType` | string | yes | length 0..256 | The action type. |
| `Description` | string | no | length 0..3072; pattern `.*` | The description of the action. |
| `Status` | [ActionStatus](shapes-1.md#actionstatus) | no |  | The status of the action. |
| `Properties` | map<string, string> | no | length 0..30 | A list of properties to add to the action. |
| `MetadataProperties` | [MetadataProperties](shapes-5.md#metadataproperties) | no |  |  |
| `Tags` | list<[Tag](shapes-10.md#tag)> | no | length 0..50 | A list of tags to apply to the action. |

Response (`CreateActionResponse`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `ActionArn` | string | length 0..256; pattern `^arn:aws[a-z\-]*:sagemaker:[a-z0-9\-]*:[0-9]{12}:action/` | The Amazon Resource Name (ARN) of the action. |

Errors: [`ResourceLimitExceeded`](shapes-8.md#resourcelimitexceeded)

### `CreateAlgorithm`

- Create a machine learning algorithm that you can use in SageMaker and list in the Amazon Web Services Marketplace.
- HTTP: `POST /` with `X-Amz-Target: SageMaker.CreateAlgorithm`
- CLI: `aws sagemaker create-algorithm`
- boto3: `create_algorithm` (client `sagemaker`)
- IAM actions: `sagemaker:AddTags`, `sagemaker:CreateAlgorithm`, `iam:PassRole`

Request (`CreateAlgorithmInput`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `AlgorithmName` | string | yes | length 1..63; pattern `^[a-zA-Z0-9](-*[a-zA-Z0-9]){0,62}$` | The name of the algorithm. |
| `AlgorithmDescription` | string | no | length 0..1024; pattern `^[\p{L}\p{M}\p{Z}\p{S}\p{N}\p{P}]*$` | A description of the algorithm. |
| `TrainingSpecification` | [TrainingSpecification](shapes-11.md#trainingspecification) | yes |  | Specifies details about training jobs run by this algorithm, including the following:<br>- The Amazon ECR path of the container and the version digest of the algorithm.<br>- The hyperparameters that the algorithm supports.<br>- The instance types that the algorithm supports for training.<br>- Whether the algorithm supports distributed training.<br>- The metrics that the algorithm emits to Amazon CloudWatch.<br>- Which metrics that the algorithm emits can be used as the objective metric for hyperparameter tuning jobs.<br>- The input channels that the algorithm supports for training data. For example, an algorithm might support `train`, `validation`, and `test` channels. |
| `InferenceSpecification` | [InferenceSpecification](shapes-11.md#inferencespecification) | no |  | Specifies details about inference jobs that the algorithm runs, including the following:<br>- The Amazon ECR paths of containers that contain the inference code and model artifacts.<br>- The instance types that the algorithm supports for transform jobs and real-time endpoints used for inference.<br>- The input and output content formats that the algorithm supports for inference. |
| `ValidationSpecification` | [AlgorithmValidationSpecification](shapes-11.md#algorithmvalidationspecification) | no |  | Specifies configurations for one or more training jobs and that SageMaker runs to test the algorithm's training code and, optionally, one or more batch transform jobs that SageMaker runs to test the algorithm's inference code. |
| `CertifyForMarketplace` | boolean | no |  | Whether to certify the algorithm so that it can be listed in Amazon Web Services Marketplace. |
| `Tags` | list<[Tag](shapes-10.md#tag)> | no | length 0..50 | An array of key-value pairs. You can use tags to categorize your Amazon Web Services resources in different ways, for example, by purpose, owner, or environment. For more information, see [Tagging Amazon Web Services Resources](https://docs.aws.amazon.com/general/latest/gr/aws_tagging.html). |

Response (`CreateAlgorithmOutput`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `AlgorithmArn` | string | length 1..2048; pattern `^arn:aws[a-z\-]*:sagemaker:[a-z0-9\-]{9,16}:[0-9]{12}:algorithm/[\S]{1,2048}$` | The Amazon Resource Name (ARN) of the new algorithm. |

### `CreateApp`

- Creates a running app for the specified UserProfile. This operation is automatically invoked by Amazon SageMaker AI upon access to the associated Domain, and when new kernel configurations are selected by the user. A user may have multiple Apps active simultaneously.
- HTTP: `POST /` with `X-Amz-Target: SageMaker.CreateApp`
- CLI: `aws sagemaker create-app`
- boto3: `create_app` (client `sagemaker`)
- IAM actions: `sagemaker:AddTags`, `sagemaker:CreateApp`

Request (`CreateAppRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `DomainId` | string | yes | length 0..63; pattern `^d-(-*[a-z0-9]){1,61}$` | The domain ID. |
| `UserProfileName` | string | no | length 0..63; pattern `^[a-zA-Z0-9](-*[a-zA-Z0-9]){0,62}$` | The user profile name. If this value is not set, then `SpaceName` must be set. |
| `SpaceName` | string | no | length 0..63; pattern `^[a-zA-Z0-9](-*[a-zA-Z0-9]){0,62}$` | The name of the space. If this value is not set, then `UserProfileName` must be set. |
| `AppType` | [AppType](shapes-1.md#apptype) | yes |  | The type of app. |
| `AppName` | string | yes | length 0..63; pattern `^[a-zA-Z0-9](-*[a-zA-Z0-9]){0,62}$` | The name of the app. |
| `Tags` | list<[Tag](shapes-10.md#tag)> | no | length 0..50 | Each tag consists of a key and an optional value. Tag keys must be unique per resource. |
| `ResourceSpec` | [ResourceSpec](shapes-8.md#resourcespec) | no |  | The instance type and the Amazon Resource Name (ARN) of the SageMaker AI image created on the instance.<br>Note:<br>The value of `InstanceType` passed as part of the `ResourceSpec` in the `CreateApp` call overrides the value passed as part of the `ResourceSpec` configured for the user profile or the domain. If `InstanceType` is not specified in any of those three `ResourceSpec` values for a `KernelGateway` app, the `CreateApp` call fails with a request validation error. |
| `RecoveryMode` | boolean | no |  | Indicates whether the application is launched in recovery mode. |

Response (`CreateAppResponse`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `AppArn` | string | length 0..256; pattern `^arn:aws[a-z\-]*:sagemaker:[a-z0-9\-]*:[0-9]{12}:app/` | The Amazon Resource Name (ARN) of the app. |

Errors: [`ResourceInUse`](shapes-8.md#resourceinuse), [`ResourceLimitExceeded`](shapes-8.md#resourcelimitexceeded)

### `CreateAppImageConfig`

- Creates a configuration for running a SageMaker AI image as a KernelGateway app. The configuration specifies the Amazon Elastic File System storage volume on the image, and a list of the kernels in the image.
- HTTP: `POST /` with `X-Amz-Target: SageMaker.CreateAppImageConfig`
- CLI: `aws sagemaker create-app-image-config`
- boto3: `create_app_image_config` (client `sagemaker`)
- IAM actions: `sagemaker:AddTags`, `sagemaker:CreateAppImageConfig`

Request (`CreateAppImageConfigRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `AppImageConfigName` | string | yes | length 0..63; pattern `^[a-zA-Z0-9](-*[a-zA-Z0-9]){0,62}$` | The name of the AppImageConfig. Must be unique to your account. |
| `Tags` | list<[Tag](shapes-10.md#tag)> | no | length 0..50 | A list of tags to apply to the AppImageConfig. |
| `KernelGatewayImageConfig` | [KernelGatewayImageConfig](shapes-5.md#kernelgatewayimageconfig) | no |  | The KernelGatewayImageConfig. You can only specify one image kernel in the AppImageConfig API. This kernel will be shown to users before the image starts. Once the image runs, all kernels are visible in JupyterLab. |
| `JupyterLabAppImageConfig` | [JupyterLabAppImageConfig](shapes-5.md#jupyterlabappimageconfig) | no |  | The `JupyterLabAppImageConfig`. You can only specify one image kernel in the `AppImageConfig` API. This kernel is shown to users before the image starts. After the image runs, all kernels are visible in JupyterLab. |
| `CodeEditorAppImageConfig` | [CodeEditorAppImageConfig](shapes-4.md#codeeditorappimageconfig) | no |  | The `CodeEditorAppImageConfig`. You can only specify one image kernel in the AppImageConfig API. This kernel is shown to users before the image starts. After the image runs, all kernels are visible in Code Editor. |

Response (`CreateAppImageConfigResponse`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `AppImageConfigArn` | string | length 0..256; pattern `^arn:aws[a-z\-]*:sagemaker:[a-z0-9\-]*:[0-9]{12}:app-image-config/` | The ARN of the AppImageConfig. |

Errors: [`ResourceInUse`](shapes-8.md#resourceinuse)

### `CreateArtifact`

- Creates an artifact. An artifact is a lineage tracking entity that represents a URI addressable object or data. Some examples are the S3 URI of a dataset and the ECR registry path of an image. For more information, see [Amazon SageMaker ML Lineage Tracking](https://docs.aws.amazon.com/sagemaker/latest/dg/lineage-tracking.html).
- HTTP: `POST /` with `X-Amz-Target: SageMaker.CreateArtifact`
- CLI: `aws sagemaker create-artifact`
- boto3: `create_artifact` (client `sagemaker`)
- IAM actions: `sagemaker:AddTags`, `sagemaker:CreateArtifact`

Request (`CreateArtifactRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `ArtifactName` | string | no | length 1..120; pattern `^[a-zA-Z0-9](-*[a-zA-Z0-9]){0,119}$` | The name of the artifact. Must be unique to your account in an Amazon Web Services Region. |
| `Source` | [ArtifactSource](shapes-1.md#artifactsource) | yes |  | The ID, ID type, and URI of the source. |
| `ArtifactType` | string | yes | length 0..256 | The artifact type. |
| `Properties` | map<string, string> | no | length 0..30 | A list of properties to add to the artifact. |
| `MetadataProperties` | [MetadataProperties](shapes-5.md#metadataproperties) | no |  |  |
| `Tags` | list<[Tag](shapes-10.md#tag)> | no | length 0..50 | A list of tags to apply to the artifact. |

Response (`CreateArtifactResponse`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `ArtifactArn` | string | length 0..256; pattern `^arn:aws[a-z\-]*:sagemaker:[a-z0-9\-]*:[0-9]{12}:artifact/` | The Amazon Resource Name (ARN) of the artifact. |

Errors: [`ResourceLimitExceeded`](shapes-8.md#resourcelimitexceeded)

### `CreateAutoMLJob`

- Creates an Autopilot job also referred to as Autopilot experiment or AutoML job.<br>An AutoML job in SageMaker AI is a fully automated process that allows you to build machine learning models with minimal effort and machine learning expertise. When initiating an AutoML job, you provide your data and optionally specify parameters tailored to your use case. SageMaker AI then automates the entire model development lifecycle, including data preprocessing, model training, tuning, and evaluation. AutoML jobs are designed to simplify and accelerate the model building process by automating various tasks and exploring different combinations of machine learning algorithms, data preprocessing techniques, and hyperparameter values. The output of an AutoML job comprises one or more trained models ready for deployment and inference. Additionally, SageMaker AI AutoML jobs generate a candidate model leaderboard, allowing you to select the best-performing model for deployment.<br>For more information about AutoML jobs, see [https://docs.aws.amazon.com/sagemaker/latest/dg/autopilot-automate-model-development.html](https://docs.aws.amazon.com/sagemaker/latest/dg/autopilot-automate-model-development.html) in the SageMaker AI developer guide.<br>Note:<br>We recommend using the new versions [CreateAutoMLJobV2](https://docs.aws.amazon.com/sagemaker/latest/APIReference/API_CreateAutoMLJobV2.html) and [DescribeAutoMLJobV2](https://docs.aws.amazon.com/sagemaker/latest/APIReference/API_DescribeAutoMLJobV2.html), which offer backward compatibility.<br>`CreateAutoMLJobV2` can manage tabular problem types identical to those of its previous version `CreateAutoMLJob`, as well as time-series forecasting, non-tabular problem types such as image or text classification, and text generation (LLMs fine-tuning).<br>Find guidelines about how to migrate a `CreateAutoMLJob` to `CreateAutoMLJobV2` in [Migrate a CreateAutoMLJob to CreateAutoMLJobV2](https://docs.aws.amazon.com/sagemaker/latest/dg/autopilot-automate-model-development-create-experiment.html#autopilot-create-experiment-api-migrate-v1-v2).<br>You can find the best-performing model after you run an AutoML job by calling [DescribeAutoMLJobV2](https://docs.aws.amazon.com/sagemaker/latest/APIReference/API_DescribeAutoMLJobV2.html) (recommended) or [DescribeAutoMLJob](https://docs.aws.amazon.com/sagemaker/latest/APIReference/API_DescribeAutoMLJob.html).
- HTTP: `POST /` with `X-Amz-Target: SageMaker.CreateAutoMLJob`
- CLI: `aws sagemaker create-auto-ml-job`
- boto3: `create_auto_ml_job` (client `sagemaker`)
- IAM actions: `sagemaker:AddTags`, `sagemaker:CreateAutoMLJob`, `iam:PassRole`

Request (`CreateAutoMLJobRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `AutoMLJobName` | string | yes | length 1..32; pattern `^[a-zA-Z0-9](-*[a-zA-Z0-9]){0,31}$` | Identifies an Autopilot job. The name must be unique to your account and is case insensitive. |
| `InputDataConfig` | list<[AutoMLChannel](shapes-3.md#automlchannel)> | yes | length 1..2 | An array of channel objects that describes the input data and its location. Each channel is a named input source. Similar to `InputDataConfig` supported by [HyperParameterTrainingJobDefinition](https://docs.aws.amazon.com/sagemaker/latest/APIReference/API_HyperParameterTrainingJobDefinition.html). Format(s) supported: CSV, Parquet. A minimum of 500 rows is required for the training dataset. There is not a minimum number of rows required for the validation dataset. |
| `OutputDataConfig` | [AutoMLOutputDataConfig](shapes-1.md#automloutputdataconfig) | yes |  | Provides information about encryption and the Amazon S3 output path needed to store artifacts from an AutoML job. Format(s) supported: CSV. |
| `ProblemType` | [ProblemType](shapes-7.md#problemtype) | no |  | Defines the type of supervised learning problem available for the candidates. For more information, see [SageMaker Autopilot problem types](https://docs.aws.amazon.com/sagemaker/latest/dg/autopilot-datasets-problem-types.html#autopilot-problem-types). |
| `AutoMLJobObjective` | [AutoMLJobObjective](shapes-1.md#automljobobjective) | no |  | Specifies a metric to minimize or maximize as the objective of a job. If not specified, the default objective metric depends on the problem type. See [AutoMLJobObjective](https://docs.aws.amazon.com/sagemaker/latest/APIReference/API_AutoMLJobObjective.html) for the default values. |
| `AutoMLJobConfig` | [AutoMLJobConfig](shapes-12.md#automljobconfig) | no |  | A collection of settings used to configure an AutoML job. |
| `RoleArn` | string | yes | length 20..2048; pattern `^arn:aws[a-z\-]*:iam::\d{12}:role/?[a-zA-Z_0-9+=,.@\-_/]+$` | The ARN of the role that is used to access the data. |
| `GenerateCandidateDefinitionsOnly` | boolean | no |  | Generates possible candidates without training the models. A candidate is a combination of data preprocessors, algorithms, and algorithm parameter settings. |
| `Tags` | list<[Tag](shapes-10.md#tag)> | no | length 0..50 | An array of key-value pairs. You can use tags to categorize your Amazon Web Services resources in different ways, for example, by purpose, owner, or environment. For more information, see [Tagging Amazon Web ServicesResources](https://docs.aws.amazon.com/general/latest/gr/aws_tagging.html). Tag keys must be unique per resource. |
| `ModelDeployConfig` | [ModelDeployConfig](shapes-6.md#modeldeployconfig) | no |  | Specifies how to generate the endpoint name for an automatic one-click Autopilot model deployment. |

Response (`CreateAutoMLJobResponse`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `AutoMLJobArn` | string | length 1..256; pattern `^arn:aws[a-z\-]*:sagemaker:[a-z0-9\-]*:[0-9]{12}:automl-job/` | The unique ARN assigned to the AutoML job when it is created. |

Errors: [`ResourceInUse`](shapes-8.md#resourceinuse), [`ResourceLimitExceeded`](shapes-8.md#resourcelimitexceeded)

### `CreateAutoMLJobV2`

- Creates an Autopilot job also referred to as Autopilot experiment or AutoML job V2.<br>An AutoML job in SageMaker AI is a fully automated process that allows you to build machine learning models with minimal effort and machine learning expertise. When initiating an AutoML job, you provide your data and optionally specify parameters tailored to your use case. SageMaker AI then automates the entire model development lifecycle, including data preprocessing, model training, tuning, and evaluation. AutoML jobs are designed to simplify and accelerate the model building process by automating various tasks and exploring different combinations of machine learning algorithms, data preprocessing techniques, and hyperparameter values. The output of an AutoML job comprises one or more trained models ready for deployment and inference. Additionally, SageMaker AI AutoML jobs generate a candidate model leaderboard, allowing you to select the best-performing model for deployment.<br>For more information about AutoML jobs, see [https://docs.aws.amazon.com/sagemaker/latest/dg/autopilot-automate-model-development.html](https://docs.aws.amazon.com/sagemaker/latest/dg/autopilot-automate-model-development.html) in the SageMaker AI developer guide.<br>AutoML jobs V2 support various problem types such as regression, binary, and multiclass classification with tabular data, text and image classification, time-series forecasting, and fine-tuning of large language models (LLMs) for text generation.<br>Note:<br>[CreateAutoMLJobV2](https://docs.aws.amazon.com/sagemaker/latest/APIReference/API_CreateAutoMLJobV2.html) and [DescribeAutoMLJobV2](https://docs.aws.amazon.com/sagemaker/latest/APIReference/API_DescribeAutoMLJobV2.html) are new versions of [CreateAutoMLJob](https://docs.aws.amazon.com/sagemaker/latest/APIReference/API_CreateAutoMLJob.html) and [DescribeAutoMLJob](https://docs.aws.amazon.com/sagemaker/latest/APIReference/API_DescribeAutoMLJob.html) which offer backward compatibility.<br>`CreateAutoMLJobV2` can manage tabular problem types identical to those of its previous version `CreateAutoMLJob`, as well as time-series forecasting, non-tabular problem types such as image or text classification, and text generation (LLMs fine-tuning).<br>Find guidelines about how to migrate a `CreateAutoMLJob` to `CreateAutoMLJobV2` in [Migrate a CreateAutoMLJob to CreateAutoMLJobV2](https://docs.aws.amazon.com/sagemaker/latest/dg/autopilot-automate-model-development-create-experiment.html#autopilot-create-experiment-api-migrate-v1-v2).<br>For the list of available problem types supported by `CreateAutoMLJobV2`, see [AutoMLProblemTypeConfig](https://docs.aws.amazon.com/sagemaker/latest/APIReference/API_AutoMLProblemTypeConfig.html).<br>You can find the best-performing model after you run an AutoML job V2 by calling [DescribeAutoMLJobV2](https://docs.aws.amazon.com/sagemaker/latest/APIReference/API_DescribeAutoMLJobV2.html).
- HTTP: `POST /` with `X-Amz-Target: SageMaker.CreateAutoMLJobV2`
- CLI: `aws sagemaker create-auto-ml-job-v2`
- boto3: `create_auto_ml_job_v2` (client `sagemaker`)
- IAM actions: `sagemaker:AddTags`, `sagemaker:CreateAutoMLJobV2`, `iam:PassRole`

Request (`CreateAutoMLJobV2Request`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `AutoMLJobName` | string | yes | length 1..32; pattern `^[a-zA-Z0-9](-*[a-zA-Z0-9]){0,31}$` | Identifies an Autopilot job. The name must be unique to your account and is case insensitive. |
| `AutoMLJobInputDataConfig` | list<[AutoMLJobChannel](shapes-3.md#automljobchannel)> | yes | length 1..2 | An array of channel objects describing the input data and their location. Each channel is a named input source. Similar to the [InputDataConfig](https://docs.aws.amazon.com/sagemaker/latest/APIReference/API_CreateAutoMLJob.html#sagemaker-CreateAutoMLJob-request-InputDataConfig) attribute in the `CreateAutoMLJob` input parameters. The supported formats depend on the problem type:<br>- For tabular problem types: `S3Prefix`, `ManifestFile`.<br>- For image classification: `S3Prefix`, `ManifestFile`, `AugmentedManifestFile`.<br>- For text classification: `S3Prefix`.<br>- For time-series forecasting: `S3Prefix`.<br>- For text generation (LLMs fine-tuning): `S3Prefix`. |
| `OutputDataConfig` | [AutoMLOutputDataConfig](shapes-1.md#automloutputdataconfig) | yes |  | Provides information about encryption and the Amazon S3 output path needed to store artifacts from an AutoML job. |
| `AutoMLProblemTypeConfig` | [AutoMLProblemTypeConfig](shapes-10.md#automlproblemtypeconfig) | yes |  | Defines the configuration settings of one of the supported problem types. |
| `RoleArn` | string | yes | length 20..2048; pattern `^arn:aws[a-z\-]*:iam::\d{12}:role/?[a-zA-Z_0-9+=,.@\-_/]+$` | The ARN of the role that is used to access the data. |
| `Tags` | list<[Tag](shapes-10.md#tag)> | no | length 0..50 | An array of key-value pairs. You can use tags to categorize your Amazon Web Services resources in different ways, such as by purpose, owner, or environment. For more information, see [Tagging Amazon Web ServicesResources](https://docs.aws.amazon.com/general/latest/gr/aws_tagging.html). Tag keys must be unique per resource. |
| `SecurityConfig` | [AutoMLSecurityConfig](shapes-12.md#automlsecurityconfig) | no |  | The security configuration for traffic encryption or Amazon VPC settings. |
| `AutoMLJobObjective` | [AutoMLJobObjective](shapes-1.md#automljobobjective) | no |  | Specifies a metric to minimize or maximize as the objective of a job. If not specified, the default objective metric depends on the problem type. For the list of default values per problem type, see [AutoMLJobObjective](https://docs.aws.amazon.com/sagemaker/latest/APIReference/API_AutoMLJobObjective.html).<br>Note:<br>- For tabular problem types: You must either provide both the `AutoMLJobObjective` and indicate the type of supervised learning problem in `AutoMLProblemTypeConfig` (`TabularJobConfig.ProblemType`), or none at all.<br>- For text generation problem types (LLMs fine-tuning): Fine-tuning language models in Autopilot does not require setting the `AutoMLJobObjective` field. Autopilot fine-tunes LLMs without requiring multiple candidates to be trained and evaluated. Instead, using your dataset, Autopilot directly fine-tunes your target model to enhance a default objective metric, the cross-entropy loss. After fine-tuning a language model, you can evaluate the quality of its generated text using different metrics. For a list of the available metrics, see [Metrics for fine-tuning LLMs in Autopilot](https://docs.aws.amazon.com/sagemaker/latest/dg/autopilot-llms-finetuning-metrics.html). |
| `ModelDeployConfig` | [ModelDeployConfig](shapes-6.md#modeldeployconfig) | no |  | Specifies how to generate the endpoint name for an automatic one-click Autopilot model deployment. |
| `DataSplitConfig` | [AutoMLDataSplitConfig](shapes-1.md#automldatasplitconfig) | no |  | This structure specifies how to split the data into train and validation datasets.<br>The validation and training datasets must contain the same headers. For jobs created by calling `CreateAutoMLJob`, the validation dataset must be less than 2 GB in size.<br>Note:<br>This attribute must not be set for the time-series forecasting problem type, as Autopilot automatically splits the input dataset into training and validation sets. |
| `AutoMLComputeConfig` | [AutoMLComputeConfig](shapes-3.md#automlcomputeconfig) | no |  | Specifies the compute configuration for the AutoML job V2. |

Response (`CreateAutoMLJobV2Response`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `AutoMLJobArn` | string | length 1..256; pattern `^arn:aws[a-z\-]*:sagemaker:[a-z0-9\-]*:[0-9]{12}:automl-job/` | The unique ARN assigned to the AutoMLJob when it is created. |

Errors: [`ResourceInUse`](shapes-8.md#resourceinuse), [`ResourceLimitExceeded`](shapes-8.md#resourcelimitexceeded)

### `CreateCluster`

- Creates an Amazon SageMaker HyperPod cluster. SageMaker HyperPod is a capability of SageMaker for creating and managing persistent clusters for developing large machine learning models, such as large language models (LLMs) and diffusion models. To learn more, see [Amazon SageMaker HyperPod](https://docs.aws.amazon.com/sagemaker/latest/dg/sagemaker-hyperpod.html) in the Amazon SageMaker Developer Guide.
- HTTP: `POST /` with `X-Amz-Target: SageMaker.CreateCluster`
- CLI: `aws sagemaker create-cluster`
- boto3: `create_cluster` (client `sagemaker`)
- IAM actions: `sagemaker:AddTags`, `sagemaker:CreateCluster`, `sagemaker:UpdateClusterSoftware`, `iam:PassRole`

Request (`CreateClusterRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `ClusterName` | string | yes | length 1..63; pattern `^[a-zA-Z0-9](-*[a-zA-Z0-9])*$` | The name for the new SageMaker HyperPod cluster. |
| `InstanceGroups` | list<[ClusterInstanceGroupSpecification](shapes-12.md#clusterinstancegroupspecification)> | no | length 1..100 | The instance groups to be created in the SageMaker HyperPod cluster. |
| `RestrictedInstanceGroups` | list<[ClusterRestrictedInstanceGroupSpecification](shapes-12.md#clusterrestrictedinstancegroupspecification)> | no | length 1..100 | The specialized instance groups for training models like Amazon Nova to be created in the SageMaker HyperPod cluster. |
| `RestrictedInstanceGroupsConfig` | [ClusterRestrictedInstanceGroupsConfig](shapes-4.md#clusterrestrictedinstancegroupsconfig) | no |  | The configuration for the restricted instance groups (RIG) in the SageMaker HyperPod cluster. |
| `VpcConfig` | [VpcConfig](shapes-12.md#vpcconfig) | no |  | Specifies the Amazon Virtual Private Cloud (VPC) that is associated with the Amazon SageMaker HyperPod cluster. You can control access to and from your resources by configuring your VPC. For more information, see [Give SageMaker access to resources in your Amazon VPC](https://docs.aws.amazon.com/sagemaker/latest/dg/infrastructure-give-access.html).<br>Note:<br>When your Amazon VPC and subnets support IPv6, network communications differ based on the cluster orchestration platform:<br>- Slurm-orchestrated clusters automatically configure nodes with dual IPv6 and IPv4 addresses, allowing immediate IPv6 network communications.<br>- In Amazon EKS-orchestrated clusters, nodes receive dual-stack addressing, but pods can only use IPv6 when the Amazon EKS cluster is explicitly IPv6-enabled. For information about deploying an IPv6 Amazon EKS cluster, see [Amazon EKS IPv6 Cluster Deployment](https://docs.aws.amazon.com/eks/latest/userguide/deploy-ipv6-cluster.html#\_deploy_an_ipv6_cluster_with_eksctl).<br>Additional resources for IPv6 configuration:<br>- For information about adding IPv6 support to your VPC, see to [IPv6 Support for VPC](https://docs.aws.amazon.com/vpc/latest/userguide/vpc-migrate-ipv6.html).<br>- For information about creating a new IPv6-compatible VPC, see [Amazon VPC Creation Guide](https://docs.aws.amazon.com/vpc/latest/userguide/create-vpc.html).<br>- To configure SageMaker HyperPod with a custom Amazon VPC, see [Custom Amazon VPC Setup for SageMaker HyperPod](https://docs.aws.amazon.com/sagemaker/latest/dg/sagemaker-hyperpod-prerequisites.html#sagemaker-hyperpod-prerequisites-optional-vpc). |
| `Tags` | list<[Tag](shapes-10.md#tag)> | no | length 0..50 | Custom tags for managing the SageMaker HyperPod cluster as an Amazon Web Services resource. You can add tags to your cluster in the same way you add them in other Amazon Web Services services that support tagging. To learn more about tagging Amazon Web Services resources in general, see [Tagging Amazon Web Services Resources User Guide](https://docs.aws.amazon.com/tag-editor/latest/userguide/tagging.html). |
| `Orchestrator` | [ClusterOrchestrator](shapes-3.md#clusterorchestrator) | no |  | The type of orchestrator to use for the SageMaker HyperPod cluster. Currently, supported values are `"Eks"` and `"Slurm"`, which is to use an Amazon Elastic Kubernetes Service or Slurm cluster as the orchestrator.<br>Note:<br>If you specify the `Orchestrator` field, you must provide exactly one orchestrator configuration: either `Eks` or `Slurm`. Specifying both or providing an empty configuration returns a validation error. |
| `NodeRecovery` | [ClusterNodeRecovery](shapes-3.md#clusternoderecovery) | no |  | The node recovery mode for the SageMaker HyperPod cluster. When set to `Automatic`, SageMaker HyperPod will automatically reboot or replace faulty nodes when issues are detected. When set to `None`, cluster administrators will need to manually manage any faulty cluster instances. |
| `TieredStorageConfig` | [ClusterTieredStorageConfig](shapes-3.md#clustertieredstorageconfig) | no |  | The configuration for managed tier checkpointing on the HyperPod cluster. When enabled, this feature uses a multi-tier storage approach for storing model checkpoints, providing faster checkpoint operations and improved fault tolerance across cluster nodes. |
| `NodeProvisioningMode` | [ClusterNodeProvisioningMode](shapes-3.md#clusternodeprovisioningmode) | no |  | The mode for provisioning nodes in the cluster. You can specify the following modes:<br>- Continuous: Scaling behavior that enables 1) concurrent operation execution within instance groups, 2) continuous retry mechanisms for failed operations, 3) enhanced customer visibility into cluster events through detailed event streams, 4) partial provisioning capabilities. Your clusters and instance groups remain `InService` while scaling. This mode is only supported for EKS orchestrated clusters. |
| `ClusterRole` | string | no | length 20..2048; pattern `^arn:aws[a-z\-]*:iam::\d{12}:role/?[a-zA-Z_0-9+=,.@\-_/]+$` | The Amazon Resource Name (ARN) of the IAM role that HyperPod assumes to perform cluster autoscaling operations. This role must have permissions for `sagemaker:BatchAddClusterNodes` and `sagemaker:BatchDeleteClusterNodes`. This is only required when autoscaling is enabled and when HyperPod is performing autoscaling operations. |
| `AutoScaling` | [ClusterAutoScalingConfig](shapes-2.md#clusterautoscalingconfig) | no |  | The autoscaling configuration for the cluster. Enables automatic scaling of cluster nodes based on workload demand using a Karpenter-based system. |

Response (`CreateClusterResponse`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `ClusterArn` | string | length 0..256; pattern `^arn:aws[a-z\-]*:sagemaker:[a-z0-9\-]*:[0-9]{12}:cluster/[a-z0-9]{12}$` | The Amazon Resource Name (ARN) of the cluster. |

Errors: [`ResourceInUse`](shapes-8.md#resourceinuse), [`ResourceLimitExceeded`](shapes-8.md#resourcelimitexceeded)

### `CreateClusterExtension`

- Installs an extension, such as `sagemaker-observability`, on a SageMaker HyperPod cluster orchestrated by Slurm. The cluster must have `NodeProvisioningMode` set to `Continuous` and can have only one extension with a given name. To track the installation, call `DescribeClusterExtension`.
- HTTP: `POST /` with `X-Amz-Target: SageMaker.CreateClusterExtension`
- CLI: `aws sagemaker create-cluster-extension`
- boto3: `create_cluster_extension` (client `sagemaker`)
- IAM actions: `sagemaker:AddTags`, `sagemaker:CreateClusterExtension`

Request (`CreateClusterExtensionRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `ClusterArn` | string | yes | length 0..256; pattern `^arn:aws[a-z\-]*:sagemaker:[a-z0-9\-]*:[0-9]{12}:cluster/[a-z0-9]{12}$` | The Amazon Resource Name (ARN) of the SageMaker HyperPod cluster on which to install the extension. The cluster must use Slurm as the orchestrator and have `NodeProvisioningMode` set to `Continuous`. |
| `ExtensionName` | string | yes | length 1..128; pattern `^[a-z]([a-z0-9]\|-[a-z0-9])*$` | The name of the extension to install, for example `sagemaker-observability`. |
| `ExtensionVersion` | string | no | length 1..64; pattern `^[0-9]+\.[0-9]+\.[0-9]+$` | The version of the extension to install, in `MAJOR.MINOR.PATCH` format, for example `1.0.0`. If you don't specify a version, SageMaker HyperPod installs the latest available version of the extension. |
| `ConfigurationValues` | string | no | length 1..10240 | The configuration settings for the extension, as a JSON object serialized as a string, for example `{"metricsProvider":{"nodeMetrics":{"level":"ADVANCED"}}}`. Each extension version defines which settings it accepts. SageMaker HyperPod validates the settings against that definition, and rejects the request if a setting is unknown or has an invalid value. Settings that you omit use the extension's default values. If you omit `ConfigurationValues`, all settings use their default values. |
| `Tags` | list<[Tag](shapes-10.md#tag)> | no | length 0..50 | Custom tags for managing the extension as an Amazon Web Services resource. You can add tags to your extension in the same way you add them in other Amazon Web Services services that support tagging. To learn more about tagging Amazon Web Services resources in general, see [Tagging Amazon Web Services Resources User Guide](https://docs.aws.amazon.com/tag-editor/latest/userguide/tagging.html). To use this operation to add tags when you create an extension, you must have the `sagemaker:AddTags` permission. |
| `ClientToken` | string | no | length ..64; pattern `^[\x21-\x7E]+$` | A unique, case-sensitive identifier that you provide so that the operation completes no more than one time. This token is valid for 8 hours. If you retry the request with the same client token and the same parameters within this time, the API returns the Amazon Resource Name (ARN) of the extension that the original request created, without creating a duplicate. If you use the same client token with different parameters, the request fails. |

Response (`CreateClusterExtensionResponse`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `ExtensionArn` | string | length 1..256; pattern `^arn:aws[a-z\-]*:sagemaker:[a-z0-9\-]*:[0-9]{12}:extension/(sagemaker\|eks\|pcs)-[a-z0-9-]+/[a-z0-9-]+/[a-z0-9]+$` | The Amazon Resource Name (ARN) of the extension that you created. Use this ARN to describe, update, or delete the extension. |

Errors: [`ConflictException`](shapes-3.md#conflictexception), [`ResourceInUse`](shapes-8.md#resourceinuse), [`ResourceNotFound`](shapes-8.md#resourcenotfound)

### `CreateClusterSchedulerConfig`

- Create cluster policy configuration. This policy is used for task prioritization and fair-share allocation of idle compute. This helps prioritize critical workloads and distributes idle compute across entities.
- HTTP: `POST /` with `X-Amz-Target: SageMaker.CreateClusterSchedulerConfig`
- CLI: `aws sagemaker create-cluster-scheduler-config`
- boto3: `create_cluster_scheduler_config` (client `sagemaker`)
- IAM actions: `sagemaker:AddTags`, `sagemaker:CreateClusterSchedulerConfig`

Request (`CreateClusterSchedulerConfigRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Name` | string | yes | length 1..63; pattern `^[a-zA-Z0-9](-*[a-zA-Z0-9]){0,62}$` | The name for the cluster policy. The name must be unique within the SageMaker AI HyperPod cluster specified by `ClusterArn`. You can use the same name in other clusters within a Region or across Regions. |
| `ClusterArn` | string | yes | length 0..256; pattern `^arn:aws[a-z\-]*:sagemaker:[a-z0-9\-]*:[0-9]{12}:cluster/[a-z0-9]{12}$` | ARN of the cluster. |
| `SchedulerConfig` | [SchedulerConfig](shapes-9.md#schedulerconfig) | yes |  | Configuration about the monitoring schedule. |
| `Description` | string | no | length 0..1024; pattern `^[\p{L}\p{M}\p{Z}\p{S}\p{N}\p{P}]*$` | Description of the cluster policy. |
| `Tags` | list<[Tag](shapes-10.md#tag)> | no | length 0..50 | Tags of the cluster policy. |

Response (`CreateClusterSchedulerConfigResponse`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `ClusterSchedulerConfigArn` | string | length 0..256; pattern `^arn:aws[a-z\-]*:sagemaker:[a-z0-9\-]{9,16}:[0-9]{12}:cluster-scheduler-config/[a-z0-9]{12}$` | ARN of the cluster policy. |
| `ClusterSchedulerConfigId` | string | length 0..12; pattern `^[a-z0-9]{12}$` | ID of the cluster policy. |

Errors: [`ConflictException`](shapes-3.md#conflictexception), [`ResourceLimitExceeded`](shapes-8.md#resourcelimitexceeded)

### `CreateCodeRepository`

- Creates a Git repository as a resource in your SageMaker AI account. You can associate the repository with notebook instances so that you can use Git source control for the notebooks you create. The Git repository is a resource in your SageMaker AI account, so it can be associated with more than one notebook instance, and it persists independently from the lifecycle of any notebook instances it is associated with.<br>The repository can be hosted either in [Amazon Web Services CodeCommit](https://docs.aws.amazon.com/codecommit/latest/userguide/welcome.html) or in any other Git repository.
- HTTP: `POST /` with `X-Amz-Target: SageMaker.CreateCodeRepository`
- CLI: `aws sagemaker create-code-repository`
- boto3: `create_code_repository` (client `sagemaker`)
- IAM actions: `sagemaker:AddTags`, `sagemaker:CreateCodeRepository`

Request (`CreateCodeRepositoryInput`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `CodeRepositoryName` | string | yes | length 1..63; pattern `^[a-zA-Z0-9](-*[a-zA-Z0-9]){0,62}$` | The name of the Git repository. The name must have 1 to 63 characters. Valid characters are a-z, A-Z, 0-9, and - (hyphen). |
| `GitConfig` | [GitConfig](shapes-4.md#gitconfig) | yes |  | Specifies details about the repository, including the URL where the repository is located, the default branch, and credentials to use to access the repository. |
| `Tags` | list<[Tag](shapes-10.md#tag)> | no | length 0..50 | An array of key-value pairs. You can use tags to categorize your Amazon Web Services resources in different ways, for example, by purpose, owner, or environment. For more information, see [Tagging Amazon Web Services Resources](https://docs.aws.amazon.com/general/latest/gr/aws_tagging.html). |

Response (`CreateCodeRepositoryOutput`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `CodeRepositoryArn` | string | length 1..2048; pattern `^arn:aws[a-z\-]*:sagemaker:[a-z0-9\-]{9,16}:[0-9]{12}:code-repository/[\S]{1,2048}$` | The Amazon Resource Name (ARN) of the new repository. |

### `CreateCompilationJob`

- Starts a model compilation job. After the model has been compiled, Amazon SageMaker AI saves the resulting model artifacts to an Amazon Simple Storage Service (Amazon S3) bucket that you specify.<br>If you choose to host your model using Amazon SageMaker AI hosting services, you can use the resulting model artifacts as part of the model. You can also use the artifacts with Amazon Web Services IoT Greengrass. In that case, deploy them as an ML resource.<br>In the request body, you provide the following:<br>- A name for the compilation job<br>- Information about the input model artifacts<br>- The output location for the compiled model and the device (target) that the model runs on<br>- The Amazon Resource Name (ARN) of the IAM role that Amazon SageMaker AI assumes to perform the model compilation job.<br>You can also provide a `Tag` to track the model compilation job's resource use and costs. The response body contains the `CompilationJobArn` for the compiled job.<br>To stop a model compilation job, use [StopCompilationJob](https://docs.aws.amazon.com/sagemaker/latest/APIReference/API_StopCompilationJob.html). To get information about a particular model compilation job, use [DescribeCompilationJob](https://docs.aws.amazon.com/sagemaker/latest/APIReference/API_DescribeCompilationJob.html). To get information about multiple model compilation jobs, use [ListCompilationJobs](https://docs.aws.amazon.com/sagemaker/latest/APIReference/API_ListCompilationJobs.html).
- HTTP: `POST /` with `X-Amz-Target: SageMaker.CreateCompilationJob`
- CLI: `aws sagemaker create-compilation-job`
- boto3: `create_compilation_job` (client `sagemaker`)
- IAM actions: `sagemaker:AddTags`, `sagemaker:CreateCompilationJob`, `iam:PassRole`

Request (`CreateCompilationJobRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `CompilationJobName` | string | yes | length 1..63; pattern `^[a-zA-Z0-9](-*[a-zA-Z0-9]){0,62}$` | A name for the model compilation job. The name must be unique within the Amazon Web Services Region and within your Amazon Web Services account. |
| `RoleArn` | string | yes | length 20..2048; pattern `^arn:aws[a-z\-]*:iam::\d{12}:role/?[a-zA-Z_0-9+=,.@\-_/]+$` | The Amazon Resource Name (ARN) of an IAM role that enables Amazon SageMaker AI to perform tasks on your behalf.<br>During model compilation, Amazon SageMaker AI needs your permission to:<br>- Read input data from an S3 bucket<br>- Write model artifacts to an S3 bucket<br>- Write logs to Amazon CloudWatch Logs<br>- Publish metrics to Amazon CloudWatch<br>You grant permissions for all of these tasks to an IAM role. To pass this role to Amazon SageMaker AI, the caller of this API must have the `iam:PassRole` permission. For more information, see [Amazon SageMaker AI Roles.](https://docs.aws.amazon.com/sagemaker/latest/dg/sagemaker-roles.html) |
| `ModelPackageVersionArn` | string | no | length 1..2048; pattern `^arn:aws[a-z\-]*:sagemaker:[a-z0-9\-]{9,16}:[0-9]{12}:model-package/[\S]{1,2048}$` | The Amazon Resource Name (ARN) of a versioned model package. Provide either a `ModelPackageVersionArn` or an `InputConfig` object in the request syntax. The presence of both objects in the `CreateCompilationJob` request will return an exception. |
| `InputConfig` | [InputConfig](shapes-5.md#inputconfig) | no |  | Provides information about the location of input model artifacts, the name and shape of the expected data inputs, and the framework in which the model was trained. |
| `OutputConfig` | [OutputConfig](shapes-10.md#outputconfig) | yes |  | Provides information about the output location for the compiled model and the target device the model runs on. |
| `VpcConfig` | [NeoVpcConfig](shapes-6.md#neovpcconfig) | no |  | A [VpcConfig](https://docs.aws.amazon.com/sagemaker/latest/APIReference/API_VpcConfig.html) object that specifies the VPC that you want your compilation job to connect to. Control access to your models by configuring the VPC. For more information, see [Protect Compilation Jobs by Using an Amazon Virtual Private Cloud](https://docs.aws.amazon.com/sagemaker/latest/dg/neo-vpc.html). |
| `StoppingCondition` | [StoppingCondition](shapes-10.md#stoppingcondition) | yes |  | Specifies a limit to how long a model compilation job can run. When the job reaches the time limit, Amazon SageMaker AI ends the compilation job. Use this API to cap model training costs. |
| `Tags` | list<[Tag](shapes-10.md#tag)> | no | length 0..50 | An array of key-value pairs. You can use tags to categorize your Amazon Web Services resources in different ways, for example, by purpose, owner, or environment. For more information, see [Tagging Amazon Web Services Resources](https://docs.aws.amazon.com/general/latest/gr/aws_tagging.html). |

Response (`CreateCompilationJobResponse`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `CompilationJobArn` | string | length 0..256; pattern `^arn:aws[a-z\-]*:sagemaker:[a-z0-9\-]*:[0-9]{12}:compilation-job/` | If the action is successful, the service sends back an HTTP 200 response. Amazon SageMaker AI returns the following data in JSON format:<br>- `CompilationJobArn`: The Amazon Resource Name (ARN) of the compiled job. |

Errors: [`ResourceInUse`](shapes-8.md#resourceinuse), [`ResourceLimitExceeded`](shapes-8.md#resourcelimitexceeded)

### `CreateComputeQuota`

- Create compute allocation definition. This defines how compute is allocated, shared, and borrowed for specified entities. Specifically, how to lend and borrow idle compute and assign a fair-share weight to the specified entities.
- HTTP: `POST /` with `X-Amz-Target: SageMaker.CreateComputeQuota`
- CLI: `aws sagemaker create-compute-quota`
- boto3: `create_compute_quota` (client `sagemaker`)
- IAM actions: `sagemaker:AddTags`, `sagemaker:CreateComputeQuota`

Request (`CreateComputeQuotaRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Name` | string | yes | length 1..63; pattern `^[a-zA-Z0-9](-*[a-zA-Z0-9]){0,62}$` | The name of the compute allocation definition. The name must be unique within the SageMaker AI HyperPod cluster specified by `ClusterArn`. You can use the same name in other clusters within a Region or across Regions. |
| `Description` | string | no | length 0..1024; pattern `^[\p{L}\p{M}\p{Z}\p{S}\p{N}\p{P}]*$` | Description of the compute allocation definition. |
| `ClusterArn` | string | yes | length 0..256; pattern `^arn:aws[a-z\-]*:sagemaker:[a-z0-9\-]*:[0-9]{12}:cluster/[a-z0-9]{12}$` | ARN of the cluster. |
| `ComputeQuotaConfig` | [ComputeQuotaConfig](shapes-8.md#computequotaconfig) | yes |  | Configuration of the compute allocation definition. This includes the resource sharing option, and the setting to preempt low priority tasks. |
| `ComputeQuotaTarget` | [ComputeQuotaTarget](shapes-3.md#computequotatarget) | yes |  | The target entity to allocate compute resources to. |
| `ActivationState` | [ActivationState](shapes-1.md#activationstate) | no |  | The state of the compute allocation being described. Use to enable or disable compute allocation.<br>Default is `Enabled`. |
| `Tags` | list<[Tag](shapes-10.md#tag)> | no | length 0..50 | Tags of the compute allocation definition. |

Response (`CreateComputeQuotaResponse`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `ComputeQuotaArn` | string | length 0..2048; pattern `^arn:aws[a-z\-]*:sagemaker:[a-z0-9\-]*:[0-9]{12}:compute-quota/[a-z0-9]{12}$` | ARN of the compute allocation definition. |
| `ComputeQuotaId` | string | pattern `^[a-z0-9]{12}$` | ID of the compute allocation definition. |

Errors: [`ConflictException`](shapes-3.md#conflictexception), [`ResourceLimitExceeded`](shapes-8.md#resourcelimitexceeded)

### `CreateContext`

- Creates a context. A context is a lineage tracking entity that represents a logical grouping of other tracking or experiment entities. Some examples are an endpoint and a model package. For more information, see [Amazon SageMaker ML Lineage Tracking](https://docs.aws.amazon.com/sagemaker/latest/dg/lineage-tracking.html).
- HTTP: `POST /` with `X-Amz-Target: SageMaker.CreateContext`
- CLI: `aws sagemaker create-context`
- boto3: `create_context` (client `sagemaker`)
- IAM actions: `sagemaker:AddTags`, `sagemaker:CreateContext`

Request (`CreateContextRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `ContextName` | string | yes | length 1..120; pattern `^[a-zA-Z0-9]([-_]*[a-zA-Z0-9]){0,119}$` | The name of the context. Must be unique to your account in an Amazon Web Services Region. |
| `Source` | [ContextSource](shapes-3.md#contextsource) | yes |  | The source type, ID, and URI. |
| `ContextType` | string | yes | length 0..256 | The context type. |
| `Description` | string | no | length 0..3072; pattern `.*` | The description of the context. |
| `Properties` | map<string, string> | no | length 0..30 | A list of properties to add to the context. |
| `Tags` | list<[Tag](shapes-10.md#tag)> | no | length 0..50 | A list of tags to apply to the context. |

Response (`CreateContextResponse`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `ContextArn` | string | length 0..256; pattern `^arn:aws[a-z\-]*:sagemaker:[a-z0-9\-]*:[0-9]{12}:context/` | The Amazon Resource Name (ARN) of the context. |

Errors: [`ResourceLimitExceeded`](shapes-8.md#resourcelimitexceeded)

### `CreateDataQualityJobDefinition`

- Creates a definition for a job that monitors data quality and drift. For information about model monitor, see [Amazon SageMaker AI Model Monitor](https://docs.aws.amazon.com/sagemaker/latest/dg/model-monitor.html).
- HTTP: `POST /` with `X-Amz-Target: SageMaker.CreateDataQualityJobDefinition`
- CLI: `aws sagemaker create-data-quality-job-definition`
- boto3: `create_data_quality_job_definition` (client `sagemaker`)
- IAM actions: `sagemaker:AddTags`, `sagemaker:CreateDataQualityJobDefinition`, `iam:PassRole`

Request (`CreateDataQualityJobDefinitionRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `JobDefinitionName` | string | yes | length 1..63; pattern `^[a-zA-Z0-9](-*[a-zA-Z0-9]){0,62}$` | The name for the monitoring job definition. |
| `DataQualityBaselineConfig` | [DataQualityBaselineConfig](shapes-6.md#dataqualitybaselineconfig) | no |  | Configures the constraints and baselines for the monitoring job. |
| `DataQualityAppSpecification` | [DataQualityAppSpecification](shapes-3.md#dataqualityappspecification) | yes |  | Specifies the container that runs the monitoring job. |
| `DataQualityJobInput` | [DataQualityJobInput](shapes-7.md#dataqualityjobinput) | yes |  | A list of inputs for the monitoring job. Currently endpoints are supported as monitoring inputs. |
| `DataQualityJobOutputConfig` | [MonitoringOutputConfig](shapes-7.md#monitoringoutputconfig) | yes |  |  |
| `JobResources` | [MonitoringResources](shapes-7.md#monitoringresources) | yes |  |  |
| `NetworkConfig` | [MonitoringNetworkConfig](shapes-12.md#monitoringnetworkconfig) | no |  | Specifies networking configuration for the monitoring job. |
| `RoleArn` | string | yes | length 20..2048; pattern `^arn:aws[a-z\-]*:iam::\d{12}:role/?[a-zA-Z_0-9+=,.@\-_/]+$` | The Amazon Resource Name (ARN) of an IAM role that Amazon SageMaker AI can assume to perform tasks on your behalf. |
| `StoppingCondition` | [MonitoringStoppingCondition](shapes-6.md#monitoringstoppingcondition) | no |  |  |
| `Tags` | list<[Tag](shapes-10.md#tag)> | no | length 0..50 | (Optional) An array of key-value pairs. For more information, see [Using Cost Allocation Tags](https://docs.aws.amazon.com/awsaccountbilling/latest/aboutv2/cost-alloc-tags.html#allocation-whatURL) in the Amazon Web Services Billing and Cost Management User Guide. |

Response (`CreateDataQualityJobDefinitionResponse`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `JobDefinitionArn` | string | length 0..256; pattern `.*` | The Amazon Resource Name (ARN) of the job definition. |

Errors: [`ResourceInUse`](shapes-8.md#resourceinuse), [`ResourceLimitExceeded`](shapes-8.md#resourcelimitexceeded)

### `CreateDeviceFleet`

- Creates a device fleet.
- HTTP: `POST /` with `X-Amz-Target: SageMaker.CreateDeviceFleet`
- CLI: `aws sagemaker create-device-fleet`
- boto3: `create_device_fleet` (client `sagemaker`)
- IAM actions: `sagemaker:CreateDeviceFleet`

Request (`CreateDeviceFleetRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `DeviceFleetName` | string | yes | length 1..63; pattern `^[a-zA-Z0-9](-*[a-zA-Z0-9]){0,62}$` | The name of the fleet that the device belongs to. |
| `RoleArn` | string | no | length 20..2048; pattern `^arn:aws[a-z\-]*:iam::\d{12}:role/?[a-zA-Z_0-9+=,.@\-_/]+$` | The Amazon Resource Name (ARN) that has access to Amazon Web Services Internet of Things (IoT). |
| `Description` | string | no | length 1..800; pattern `^[-a-zA-Z0-9_.,;:! ]*$` | A description of the fleet. |
| `OutputConfig` | [EdgeOutputConfig](shapes-3.md#edgeoutputconfig) | yes |  | The output configuration for storing sample data collected by the fleet. |
| `Tags` | list<[Tag](shapes-10.md#tag)> | no | length 0..50 | Creates tags for the specified fleet. |
| `EnableIotRoleAlias` | boolean | no |  | Whether to create an Amazon Web Services IoT Role Alias during device fleet creation. The name of the role alias generated will match this pattern: "SageMakerEdge-{DeviceFleetName}".<br>For example, if your device fleet is called "demo-fleet", the name of the role alias will be "SageMakerEdge-demo-fleet". |

Response: none

Errors: [`ResourceInUse`](shapes-8.md#resourceinuse), [`ResourceLimitExceeded`](shapes-8.md#resourcelimitexceeded)

### `CreateDomain`

- Creates a `Domain`. A domain consists of an associated Amazon Elastic File System volume, a list of authorized users, and a variety of security, application, policy, and Amazon Virtual Private Cloud (VPC) configurations. Users within a domain can share notebook files and other artifacts with each other.<br>EFS storage<br>When a domain is created, an EFS volume is created for use by all of the users within the domain. Each user receives a private home directory within the EFS volume for notebooks, Git repositories, and data files.<br>SageMaker AI uses the Amazon Web Services Key Management Service (Amazon Web Services KMS) to encrypt the EFS volume attached to the domain with an Amazon Web Services managed key by default. For more control, you can specify a customer managed key. For more information, see [Protect Data at Rest Using Encryption](https://docs.aws.amazon.com/sagemaker/latest/dg/encryption-at-rest.html).<br>VPC configuration<br>All traffic between the domain and the Amazon EFS volume is through the specified VPC and subnets. For other traffic, you can specify the `AppNetworkAccessType` parameter. `AppNetworkAccessType` corresponds to the network access type that you choose when you onboard to the domain. The following options are available:<br>- `PublicInternetOnly` - Non-EFS traffic goes through a VPC managed by Amazon SageMaker AI, which allows internet access. This is the default value.<br>- `VpcOnly` - All traffic is through the specified VPC and subnets. Internet access is disabled by default. To allow internet access, you must specify a NAT gateway.<br>When internet access is disabled, you won't be able to run a Amazon SageMaker AI Studio notebook or to train or host models unless your VPC has an interface endpoint to the SageMaker AI API and runtime or a NAT gateway and your security groups allow outbound connections.<br>Important:<br>NFS traffic over TCP on port 2049 needs to be allowed in both inbound and outbound rules in order to launch a Amazon SageMaker AI Studio app successfully.<br>For more information, see [Connect Amazon SageMaker AI Studio Notebooks to Resources in a VPC](https://docs.aws.amazon.com/sagemaker/latest/dg/studio-notebooks-and-internet-access.html).
- HTTP: `POST /` with `X-Amz-Target: SageMaker.CreateDomain`
- CLI: `aws sagemaker create-domain`
- boto3: `create_domain` (client `sagemaker`)
- IAM actions: `sagemaker:AddTags`, `sagemaker:CreateDomain`, `iam:PassRole`

Request (`CreateDomainRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `DomainName` | string | yes | length 0..63; pattern `^[a-zA-Z0-9](-*[a-zA-Z0-9]){0,62}$` | A name for the domain. |
| `AuthMode` | [AuthMode](shapes-1.md#authmode) | yes |  | The mode of authentication that members use to access the domain. |
| `DefaultUserSettings` | [UserSettings](shapes-12.md#usersettings) | yes |  | The default settings to use to create a user profile when `UserSettings` isn't specified in the call to the `CreateUserProfile` API.<br>`SecurityGroups` is aggregated when specified in both calls. For all other settings in `UserSettings`, the values specified in `CreateUserProfile` take precedence over those specified in `CreateDomain`. |
| `DomainSettings` | [DomainSettings](shapes-11.md#domainsettings) | no |  | A collection of `Domain` settings. |
| `SubnetIds` | list<string> | no | length 1..16 | The VPC subnets that the domain uses for communication.<br>The field is optional when the `AppNetworkAccessType` parameter is set to `PublicInternetOnly` for domains created from Amazon SageMaker Unified Studio. |
| `VpcId` | string | no | length 0..32; pattern `^[-0-9a-zA-Z]+$` | The ID of the Amazon Virtual Private Cloud (VPC) that the domain uses for communication.<br>The field is optional when the `AppNetworkAccessType` parameter is set to `PublicInternetOnly` for domains created from Amazon SageMaker Unified Studio. |
| `Tags` | list<[Tag](shapes-10.md#tag)> | no | length 0..50 | Tags to associated with the Domain. Each tag consists of a key and an optional value. Tag keys must be unique per resource. Tags are searchable using the `Search` API.<br>Tags that you specify for the Domain are also added to all Apps that the Domain launches. |
| `AppNetworkAccessType` | [AppNetworkAccessType](shapes-1.md#appnetworkaccesstype) | no |  | Specifies the VPC used for non-EFS traffic. The default value is `PublicInternetOnly`.<br>- `PublicInternetOnly` - Non-EFS traffic is through a VPC managed by Amazon SageMaker AI, which allows direct internet access<br>- `VpcOnly` - All traffic is through the specified VPC and subnets |
| `HomeEfsFileSystemKmsKeyId` | string | no | length 0..2048; pattern `^[a-zA-Z0-9:/_-]*$`; deprecated: This property is deprecated, use KmsKeyId instead. | Use `KmsKeyId`. |
| `KmsKeyId` | string | no | length 0..2048; pattern `^[a-zA-Z0-9:/_-]*$` | SageMaker AI uses Amazon Web Services KMS to encrypt EFS and EBS volumes attached to the domain with an Amazon Web Services managed key by default. For more control, specify a customer managed key. |
| `AppSecurityGroupManagement` | [AppSecurityGroupManagement](shapes-1.md#appsecuritygroupmanagement) | no |  | The entity that creates and manages the required security groups for inter-app communication in `VPCOnly` mode. Required when `CreateDomain.AppNetworkAccessType` is `VPCOnly` and `DomainSettings.RStudioServerProDomainSettings.DomainExecutionRoleArn` is provided. If setting up the domain for use with RStudio, this value must be set to `Service`. |
| `HomeEfsFileSystemCreation` | [HomeEfsFileSystemCreation](shapes-4.md#homeefsfilesystemcreation) | no |  | Indicates whether to create a home EFS file system for the domain. Defaults to `Enabled`. Set to `Disabled` to skip EFS creation and reduce domain creation time. You can enable EFS later by calling `UpdateDomain`. |
| `TagPropagation` | [TagPropagation](shapes-10.md#tagpropagation) | no |  | Indicates whether custom tag propagation is supported for the domain. Defaults to `DISABLED`. |
| `DefaultSpaceSettings` | [DefaultSpaceSettings](shapes-9.md#defaultspacesettings) | no |  | The default settings for shared spaces that users create in the domain. |

Response (`CreateDomainResponse`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `DomainArn` | string | length 0..256; pattern `^arn:aws[a-z\-]*:sagemaker:[a-z0-9\-]*:[0-9]{12}:domain/` | The Amazon Resource Name (ARN) of the created domain. |
| `DomainId` | string | length 0..63; pattern `^d-(-*[a-z0-9]){1,61}$` | The ID of the created domain. |
| `Url` | string | length 0..1024 | The URL to the created domain. |

Errors: [`ResourceInUse`](shapes-8.md#resourceinuse), [`ResourceLimitExceeded`](shapes-8.md#resourcelimitexceeded)

### `CreateEdgeDeploymentPlan`

- Creates an edge deployment plan, consisting of multiple stages. Each stage may have a different deployment configuration and devices.
- HTTP: `POST /` with `X-Amz-Target: SageMaker.CreateEdgeDeploymentPlan`
- CLI: `aws sagemaker create-edge-deployment-plan`
- boto3: `create_edge_deployment_plan` (client `sagemaker`)
- IAM actions: `sagemaker:CreateEdgeDeploymentPlan`

Request (`CreateEdgeDeploymentPlanRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `EdgeDeploymentPlanName` | string | yes | length 1..63; pattern `^[a-zA-Z0-9](-*[a-zA-Z0-9]){0,62}$` | The name of the edge deployment plan. |
| `ModelConfigs` | list<[EdgeDeploymentModelConfig](shapes-3.md#edgedeploymentmodelconfig)> | yes |  | List of models associated with the edge deployment plan. |
| `DeviceFleetName` | string | yes | length 1..63; pattern `^[a-zA-Z0-9](-*[a-zA-Z0-9]){0,62}$` | The device fleet used for this edge deployment plan. |
| `Stages` | list<[DeploymentStage](shapes-4.md#deploymentstage)> | no |  | List of stages of the edge deployment plan. The number of stages is limited to 10 per deployment. |
| `Tags` | list<[Tag](shapes-10.md#tag)> | no | length 0..50 | List of tags with which to tag the edge deployment plan. |

Response (`CreateEdgeDeploymentPlanResponse`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `EdgeDeploymentPlanArn` | string | length 20..2048; pattern `^arn:aws[a-z\-]*:sagemaker:[a-z\-]*:\d{12}:edge-deployment/?[a-zA-Z_0-9+=,.@\-_/]+$` | The ARN of the edge deployment plan. |

Errors: [`ResourceLimitExceeded`](shapes-8.md#resourcelimitexceeded)

### `CreateEdgeDeploymentStage`

- Creates a new stage in an existing edge deployment plan.
- HTTP: `POST /` with `X-Amz-Target: SageMaker.CreateEdgeDeploymentStage`
- CLI: `aws sagemaker create-edge-deployment-stage`
- boto3: `create_edge_deployment_stage` (client `sagemaker`)
- IAM actions: `sagemaker:CreateEdgeDeploymentStage`

Request (`CreateEdgeDeploymentStageRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `EdgeDeploymentPlanName` | string | yes | length 1..63; pattern `^[a-zA-Z0-9](-*[a-zA-Z0-9]){0,62}$` | The name of the edge deployment plan. |
| `Stages` | list<[DeploymentStage](shapes-4.md#deploymentstage)> | yes |  | List of stages to be added to the edge deployment plan. |

Response: none

Errors: [`ResourceLimitExceeded`](shapes-8.md#resourcelimitexceeded)

### `CreateEdgePackagingJob`

- Starts a SageMaker Edge Manager model packaging job. Edge Manager will use the model artifacts from the Amazon Simple Storage Service bucket that you specify. After the model has been packaged, Amazon SageMaker saves the resulting artifacts to an S3 bucket that you specify.
- HTTP: `POST /` with `X-Amz-Target: SageMaker.CreateEdgePackagingJob`
- CLI: `aws sagemaker create-edge-packaging-job`
- boto3: `create_edge_packaging_job` (client `sagemaker`)
- IAM actions: `sagemaker:CreateEdgePackagingJob`

Request (`CreateEdgePackagingJobRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `EdgePackagingJobName` | string | yes | length 1..63; pattern `^[a-zA-Z0-9](-*[a-zA-Z0-9]){0,62}$` | The name of the edge packaging job. |
| `CompilationJobName` | string | yes | length 1..63; pattern `^[a-zA-Z0-9](-*[a-zA-Z0-9]){0,62}$` | The name of the SageMaker Neo compilation job that will be used to locate model artifacts for packaging. |
| `ModelName` | string | yes | length 1..63; pattern `^[a-zA-Z0-9](-*[a-zA-Z0-9]){0,62}$` | The name of the model. |
| `ModelVersion` | string | yes | length 1..30; pattern `^[a-zA-Z0-9\ \_\.]+$` | The version of the model. |
| `RoleArn` | string | yes | length 20..2048; pattern `^arn:aws[a-z\-]*:iam::\d{12}:role/?[a-zA-Z_0-9+=,.@\-_/]+$` | The Amazon Resource Name (ARN) of an IAM role that enables Amazon SageMaker to download and upload the model, and to contact SageMaker Neo. |
| `OutputConfig` | [EdgeOutputConfig](shapes-3.md#edgeoutputconfig) | yes |  | Provides information about the output location for the packaged model. |
| `ResourceKey` | string | no | length 0..2048; pattern `^[a-zA-Z0-9:/_-]*$` | The Amazon Web Services KMS key to use when encrypting the EBS volume the edge packaging job runs on. |
| `Tags` | list<[Tag](shapes-10.md#tag)> | no | length 0..50 | Creates tags for the packaging job. |

Response: none

Errors: [`ResourceLimitExceeded`](shapes-8.md#resourcelimitexceeded)

### `CreateEndpoint`

- Creates an endpoint using the endpoint configuration specified in the request. SageMaker uses the endpoint to provision resources and deploy models. You create the endpoint configuration with the [CreateEndpointConfig](https://docs.aws.amazon.com/sagemaker/latest/APIReference/API_CreateEndpointConfig.html) API.<br>Use this API to deploy models using SageMaker hosting services.<br>Note:<br>You must not delete an `EndpointConfig` that is in use by an endpoint that is live or while the `UpdateEndpoint` or `CreateEndpoint` operations are being performed on the endpoint. To update an endpoint, you must create a new `EndpointConfig`.<br>The endpoint name must be unique within an Amazon Web Services Region in your Amazon Web Services account.<br>When it receives the request, SageMaker creates the endpoint, launches the resources (ML compute instances), and deploys the model(s) on them.<br>Note:<br>When you call [CreateEndpoint](https://docs.aws.amazon.com/sagemaker/latest/APIReference/API_CreateEndpoint.html), a load call is made to DynamoDB to verify that your endpoint configuration exists. When you read data from a DynamoDB table supporting [`Eventually Consistent Reads`](https://docs.aws.amazon.com/amazondynamodb/latest/developerguide/HowItWorks.ReadConsistency.html), the response might not reflect the results of a recently completed write operation. The response might include some stale data. If the dependent entities are not yet in DynamoDB, this causes a validation error. If you repeat your read request after a short time, the response should return the latest data. So retry logic is recommended to handle these possible issues. We also recommend that customers call [DescribeEndpointConfig](https://docs.aws.amazon.com/sagemaker/latest/APIReference/API_DescribeEndpointConfig.html) before calling [CreateEndpoint](https://docs.aws.amazon.com/sagemaker/latest/APIReference/API_CreateEndpoint.html) to minimize the potential impact of a DynamoDB eventually consistent read.<br>When SageMaker receives the request, it sets the endpoint status to `Creating`. After it creates the endpoint, it sets the status to `InService`. SageMaker can then process incoming requests for inferences. To check the status of an endpoint, use the [DescribeEndpoint](https://docs.aws.amazon.com/sagemaker/latest/APIReference/API_DescribeEndpoint.html) API.<br>If any of the models hosted at this endpoint get model data from an Amazon S3 location, SageMaker uses Amazon Web Services Security Token Service to download model artifacts from the S3 path you provided. Amazon Web Services STS is activated in your Amazon Web Services account by default. If you previously deactivated Amazon Web Services STS for a region, you need to reactivate Amazon Web Services STS for that region. For more information, see [Activating and Deactivating Amazon Web Services STS in an Amazon Web Services Region](https://docs.aws.amazon.com/IAM/latest/UserGuide/id_credentials_temp_enable-regions.html) in the Amazon Web Services Identity and Access Management User Guide.<br>Note:<br>To add the IAM role policies for using this API operation, go to the [IAM console](https://console.aws.amazon.com/iam/), and choose Roles in the left navigation pane. Search the IAM role that you want to grant access to use the [CreateEndpoint](https://docs.aws.amazon.com/sagemaker/latest/APIReference/API_CreateEndpoint.html) and [CreateEndpointConfig](https://docs.aws.amazon.com/sagemaker/latest/APIReference/API_CreateEndpointConfig.html) API operations, add the following policies to the role.<br>- Option 1: For a full SageMaker access, search and attach the `AmazonSageMakerFullAccess` policy.<br>- Option 2: For granting a limited access to an IAM role, paste the following Action elements manually into the JSON file of the IAM role:<br>`"Action": ["sagemaker:CreateEndpoint", "sagemaker:CreateEndpointConfig"]`<br>`"Resource": [`<br>`"arn:aws:sagemaker:region:account-id:endpoint/endpointName"`<br>`"arn:aws:sagemaker:region:account-id:endpoint-config/endpointConfigName"`<br>`]`<br>For more information, see [SageMaker API Permissions: Actions, Permissions, and Resources Reference](https://docs.aws.amazon.com/sagemaker/latest/dg/api-permissions-reference.html).
- HTTP: `POST /` with `X-Amz-Target: SageMaker.CreateEndpoint`
- CLI: `aws sagemaker create-endpoint`
- boto3: `create_endpoint` (client `sagemaker`)
- IAM actions: `sagemaker:AddTags`, `sagemaker:CreateEndpoint`
- Also named in the description (not mapped to this operation by the Service Authorization Reference): `sagemaker:CreateEndpointConfig`

Request (`CreateEndpointInput`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `EndpointName` | string | yes | length 0..63; pattern `^[a-zA-Z0-9](-*[a-zA-Z0-9]){0,62}$` | The name of the endpoint.The name must be unique within an Amazon Web Services Region in your Amazon Web Services account. The name is case-insensitive in `CreateEndpoint`, but the case is preserved and must be matched in [InvokeEndpoint](https://docs.aws.amazon.com/sagemaker/latest/APIReference/API_runtime_InvokeEndpoint.html). |
| `EndpointConfigName` | string | yes | length 0..63; pattern `^[a-zA-Z0-9](-*[a-zA-Z0-9]){0,62}$` | The name of an endpoint configuration. For more information, see [CreateEndpointConfig](https://docs.aws.amazon.com/sagemaker/latest/APIReference/API_CreateEndpointConfig.html). |
| `DeploymentConfig` | [DeploymentConfig](shapes-10.md#deploymentconfig) | no |  |  |
| `Tags` | list<[Tag](shapes-10.md#tag)> | no | length 0..50 | An array of key-value pairs. You can use tags to categorize your Amazon Web Services resources in different ways, for example, by purpose, owner, or environment. For more information, see [Tagging Amazon Web Services Resources](https://docs.aws.amazon.com/general/latest/gr/aws_tagging.html). |

Response (`CreateEndpointOutput`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `EndpointArn` | string | length 20..2048; pattern `^arn:aws[a-z\-]*:sagemaker:[a-z0-9\-]*:[0-9]{12}:endpoint/` | The Amazon Resource Name (ARN) of the endpoint. |

Errors: [`ResourceLimitExceeded`](shapes-8.md#resourcelimitexceeded)

### `CreateEndpointConfig`

- Creates an endpoint configuration that SageMaker hosting services uses to deploy models. In the configuration, you identify one or more models, created using the `CreateModel` API, to deploy and the resources that you want SageMaker to provision. Then you call the [CreateEndpoint](https://docs.aws.amazon.com/sagemaker/latest/APIReference/API_CreateEndpoint.html) API.<br>Note:<br>Use this API if you want to use SageMaker hosting services to deploy models into production.<br>In the request, you define a `ProductionVariant`, for each model that you want to deploy. Each `ProductionVariant` parameter also describes the resources that you want SageMaker to provision. This includes the number and type of ML compute instances to deploy.<br>If you are hosting multiple models, you also assign a `VariantWeight` to specify how much traffic you want to allocate to each model. For example, suppose that you want to host two models, A and B, and you assign traffic weight 2 for model A and 1 for model B. SageMaker distributes two-thirds of the traffic to Model A, and one-third to model B.<br>Note:<br>When you call [CreateEndpoint](https://docs.aws.amazon.com/sagemaker/latest/APIReference/API_CreateEndpoint.html), a load call is made to DynamoDB to verify that your endpoint configuration exists. When you read data from a DynamoDB table supporting [`Eventually Consistent Reads`](https://docs.aws.amazon.com/amazondynamodb/latest/developerguide/HowItWorks.ReadConsistency.html), the response might not reflect the results of a recently completed write operation. The response might include some stale data. If the dependent entities are not yet in DynamoDB, this causes a validation error. If you repeat your read request after a short time, the response should return the latest data. So retry logic is recommended to handle these possible issues. We also recommend that customers call [DescribeEndpointConfig](https://docs.aws.amazon.com/sagemaker/latest/APIReference/API_DescribeEndpointConfig.html) before calling [CreateEndpoint](https://docs.aws.amazon.com/sagemaker/latest/APIReference/API_CreateEndpoint.html) to minimize the potential impact of a DynamoDB eventually consistent read.
- HTTP: `POST /` with `X-Amz-Target: SageMaker.CreateEndpointConfig`
- CLI: `aws sagemaker create-endpoint-config`
- boto3: `create_endpoint_config` (client `sagemaker`)
- IAM actions: `sagemaker:AddTags`, `sagemaker:CreateEndpointConfig`, `iam:PassRole`

Request (`CreateEndpointConfigInput`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `EndpointConfigName` | string | yes | length 0..63; pattern `^[a-zA-Z0-9](-*[a-zA-Z0-9]){0,62}$` | The name of the endpoint configuration. You specify this name in a [CreateEndpoint](https://docs.aws.amazon.com/sagemaker/latest/APIReference/API_CreateEndpoint.html) request. |
| `ProductionVariants` | list<[ProductionVariant](shapes-9.md#productionvariant)> | yes | length 1..10 | An array of `ProductionVariant` objects, one for each model that you want to host at this endpoint. |
| `DataCaptureConfig` | [DataCaptureConfig](shapes-3.md#datacaptureconfig) | no |  |  |
| `Tags` | list<[Tag](shapes-10.md#tag)> | no | length 0..50 | An array of key-value pairs. You can use tags to categorize your Amazon Web Services resources in different ways, for example, by purpose, owner, or environment. For more information, see [Tagging Amazon Web Services Resources](https://docs.aws.amazon.com/general/latest/gr/aws_tagging.html). |
| `KmsKeyId` | string | no | length 0..2048; pattern `^[a-zA-Z0-9:/_-]*$` | The Amazon Resource Name (ARN) of a Amazon Web Services Key Management Service key that SageMaker uses to encrypt data on the storage volume attached to the ML compute instance that hosts the endpoint.<br>The KmsKeyId can be any of the following formats:<br>- Key ID: `1234abcd-12ab-34cd-56ef-1234567890ab`<br>- Key ARN: `arn:aws:kms:us-west-2:111122223333:key/1234abcd-12ab-34cd-56ef-1234567890ab`<br>- Alias name: `alias/ExampleAlias`<br>- Alias name ARN: `arn:aws:kms:us-west-2:111122223333:alias/ExampleAlias`<br>The KMS key policy must grant permission to the IAM role that you specify in your `CreateEndpoint`, `UpdateEndpoint` requests. For more information, refer to the Amazon Web Services Key Management Service section[Using Key Policies in Amazon Web Services KMS](https://docs.aws.amazon.com/kms/latest/developerguide/key-policies.html)<br>Note:<br>Certain Nitro-based instances include local storage, dependent on the instance type. Local storage volumes are encrypted using a hardware module on the instance. If any of the models that you specify in the `ProductionVariants` parameter use nitro-based instances with local storage, the `KmsKeyId` parameter does not encrypt instance local storage.<br>For a list of instance types that support local instance storage, see [Instance Store Volumes](https://docs.aws.amazon.com/AWSEC2/latest/UserGuide/InstanceStorage.html#instance-store-volumes).<br>For more information about local instance storage encryption, see [SSD Instance Store Volumes](https://docs.aws.amazon.com/AWSEC2/latest/UserGuide/ssd-instance-store.html). |
| `AsyncInferenceConfig` | [AsyncInferenceConfig](shapes-1.md#asyncinferenceconfig) | no |  | Specifies configuration for how an endpoint performs asynchronous inference. This is a required field in order for your Endpoint to be invoked using [InvokeEndpointAsync](https://docs.aws.amazon.com/sagemaker/latest/APIReference/API_runtime_InvokeEndpointAsync.html). |
| `ExplainerConfig` | [ExplainerConfig](shapes-4.md#explainerconfig) | no |  | A member of `CreateEndpointConfig` that enables explainers. |
| `ShadowProductionVariants` | list<[ProductionVariant](shapes-9.md#productionvariant)> | no | length 1..10 | An array of `ProductionVariant` objects, one for each model that you want to host at this endpoint in shadow mode with production traffic replicated from the model specified on `ProductionVariants`. If you use this field, you can only specify one variant for `ProductionVariants` and one variant for `ShadowProductionVariants`. |
| `ExecutionRoleArn` | string | no | length 20..2048; pattern `^arn:aws[a-z\-]*:iam::\d{12}:role/?[a-zA-Z_0-9+=,.@\-_/]+$` | The Amazon Resource Name (ARN) of an IAM role that Amazon SageMaker AI can assume to perform actions on your behalf. For more information, see [SageMaker AI Roles](https://docs.aws.amazon.com/sagemaker/latest/dg/sagemaker-roles.html).<br>Note:<br>To be able to pass this role to Amazon SageMaker AI, the caller of this action must have the `iam:PassRole` permission. |
| `VpcConfig` | [VpcConfig](shapes-12.md#vpcconfig) | no |  |  |
| `EnableNetworkIsolation` | boolean | no |  | Sets whether all model containers deployed to the endpoint are isolated. If they are, no inbound or outbound network calls can be made to or from the model containers. |
| `MetricsConfig` | [MetricsConfig](shapes-6.md#metricsconfig) | no |  | The configuration parameters for utilization metrics. |
| `TracingConfig` | [TracingConfig](shapes-10.md#tracingconfig) | no |  | The configuration for tracing the inference requests that the endpoint receives. |
| `CrossRegionTrafficConfig` | [CrossRegionTrafficConfig](shapes-3.md#crossregiontrafficconfig) | no |  | The cross-Region traffic cap for the endpoint. The cap limits the requests per second that the endpoint accepts from inference routers in other Amazon Web Services Regions. If you don't specify it, these requests aren't limited. You can't specify it with serverless variants or with `AsyncInferenceConfig`. For information about the cross-Region traffic cap, see [Limit requests from other Regions](https://docs.aws.amazon.com/sagemaker/latest/dg/inference-router.html#inference-router-cross-region-limit). |

Response (`CreateEndpointConfigOutput`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `EndpointConfigArn` | string | length 20..2048; pattern `^arn:aws[a-z\-]*:sagemaker:[a-z0-9\-]*:[0-9]{12}:endpoint-config/` | The Amazon Resource Name (ARN) of the endpoint configuration. |

Errors: [`ResourceLimitExceeded`](shapes-8.md#resourcelimitexceeded)

### `CreateExperiment`

- Creates a SageMaker experiment. An experiment is a collection of trials that are observed, compared and evaluated as a group. A trial is a set of steps, called trial components, that produce a machine learning model.<br>Note:<br>In the Studio UI, trials are referred to as run groups and trial components are referred to as runs.<br>The goal of an experiment is to determine the components that produce the best model. Multiple trials are performed, each one isolating and measuring the impact of a change to one or more inputs, while keeping the remaining inputs constant.<br>When you use SageMaker Studio or the SageMaker Python SDK, all experiments, trials, and trial components are automatically tracked, logged, and indexed. When you use the Amazon Web Services SDK for Python (Boto), you must use the logging APIs provided by the SDK.<br>You can add tags to experiments, trials, trial components and then use the [Search](https://docs.aws.amazon.com/sagemaker/latest/APIReference/API_Search.html) API to search for the tags.<br>To add a description to an experiment, specify the optional `Description` parameter. To add a description later, or to change the description, call the [UpdateExperiment](https://docs.aws.amazon.com/sagemaker/latest/APIReference/API_UpdateExperiment.html) API.<br>To get a list of all your experiments, call the [ListExperiments](https://docs.aws.amazon.com/sagemaker/latest/APIReference/API_ListExperiments.html) API. To view an experiment's properties, call the [DescribeExperiment](https://docs.aws.amazon.com/sagemaker/latest/APIReference/API_DescribeExperiment.html) API. To get a list of all the trials associated with an experiment, call the [ListTrials](https://docs.aws.amazon.com/sagemaker/latest/APIReference/API_ListTrials.html) API. To create a trial call the [CreateTrial](https://docs.aws.amazon.com/sagemaker/latest/APIReference/API_CreateTrial.html) API.
- HTTP: `POST /` with `X-Amz-Target: SageMaker.CreateExperiment`
- CLI: `aws sagemaker create-experiment`
- boto3: `create_experiment` (client `sagemaker`)
- IAM actions: `sagemaker:AddTags`, `sagemaker:CreateExperiment`

Request (`CreateExperimentRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `ExperimentName` | string | yes | length 1..120; pattern `^[a-zA-Z0-9](-*[a-zA-Z0-9]){0,119}$` | The name of the experiment. The name must be unique in your Amazon Web Services account and is not case-sensitive. |
| `DisplayName` | string | no | length 1..120; pattern `^[a-zA-Z0-9](-*[a-zA-Z0-9]){0,119}$` | The name of the experiment as displayed. The name doesn't need to be unique. If you don't specify `DisplayName`, the value in `ExperimentName` is displayed. |
| `Description` | string | no | length 0..3072; pattern `.*` | The description of the experiment. |
| `Tags` | list<[Tag](shapes-10.md#tag)> | no | length 0..50 | A list of tags to associate with the experiment. You can use [Search](https://docs.aws.amazon.com/sagemaker/latest/APIReference/API_Search.html) API to search on the tags. |

Response (`CreateExperimentResponse`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `ExperimentArn` | string | length 0..256; pattern `^arn:aws[a-z\-]*:sagemaker:[a-z0-9\-]*:[0-9]{12}:experiment/` | The Amazon Resource Name (ARN) of the experiment. |

Errors: [`ResourceLimitExceeded`](shapes-8.md#resourcelimitexceeded)

### `CreateFeatureGroup`

- Create a new `FeatureGroup`. A `FeatureGroup` is a group of `Features` defined in the `FeatureStore` to describe a `Record`.<br>The `FeatureGroup` defines the schema and features contained in the `FeatureGroup`. A `FeatureGroup` definition is composed of a list of `Features`, a `RecordIdentifierFeatureName`, an `EventTimeFeatureName` and configurations for its `OnlineStore` and `OfflineStore`. Check [Amazon Web Services service quotas](https://docs.aws.amazon.com/general/latest/gr/aws_service_limits.html) to see the `FeatureGroup`s quota for your Amazon Web Services account.<br>Note that it can take approximately 10-15 minutes to provision an `OnlineStore` `FeatureGroup` with the `InMemory` `StorageType`.<br>Important:<br>You must include at least one of `OnlineStoreConfig` and `OfflineStoreConfig` to create a `FeatureGroup`.
- HTTP: `POST /` with `X-Amz-Target: SageMaker.CreateFeatureGroup`
- CLI: `aws sagemaker create-feature-group`
- boto3: `create_feature_group` (client `sagemaker`)
- IAM actions: `sagemaker:AddTags`, `sagemaker:CreateFeatureGroup`, `iam:PassRole`

Request (`CreateFeatureGroupRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `FeatureGroupName` | string | yes | length 1..64; pattern `^[a-zA-Z0-9]([_-]*[a-zA-Z0-9]){0,63}$` | The name of the `FeatureGroup`. The name must be unique within an Amazon Web Services Region in an Amazon Web Services account.<br>The name:<br>- Must start with an alphanumeric character.<br>- Can only include alphanumeric characters, underscores, and hyphens. Spaces are not allowed. |
| `RecordIdentifierFeatureName` | string | yes | length 1..64; pattern `^[a-zA-Z0-9]([-_]*[a-zA-Z0-9]){0,63}$` | The name of the `Feature` whose value uniquely identifies a `Record` defined in the `FeatureStore`. Only the latest record per identifier value will be stored in the `OnlineStore`. `RecordIdentifierFeatureName` must be one of feature definitions' names.<br>You use the `RecordIdentifierFeatureName` to access data in a `FeatureStore`.<br>This name:<br>- Must start with an alphanumeric character.<br>- Can only contains alphanumeric characters, hyphens, underscores. Spaces are not allowed. |
| `EventTimeFeatureName` | string | yes | length 1..64; pattern `^[a-zA-Z0-9]([-_]*[a-zA-Z0-9]){0,63}$` | The name of the feature that stores the `EventTime` of a `Record` in a `FeatureGroup`.<br>An `EventTime` is a point in time when a new event occurs that corresponds to the creation or update of a `Record` in a `FeatureGroup`. All `Records` in the `FeatureGroup` must have a corresponding `EventTime`.<br>An `EventTime` can be a `String` or `Fractional`.<br>- `Fractional`: `EventTime` feature values must be a Unix timestamp in seconds.<br>- `String`: `EventTime` feature values must be an ISO-8601 string in the format. The following formats are supported `yyyy-MM-dd'T'HH:mm:ssZ` and `yyyy-MM-dd'T'HH:mm:ss.SSSZ` where `yyyy`, `MM`, and `dd` represent the year, month, and day respectively and `HH`, `mm`, `ss`, and if applicable, `SSS` represent the hour, month, second and milliseconds respsectively. `'T'` and `Z` are constants. |
| `FeatureDefinitions` | list<[FeatureDefinition](shapes-11.md#featuredefinition)> | yes | length 1..2500 | A list of `Feature` names and types. `Name` and `Type` is compulsory per `Feature`.<br>Valid feature `FeatureType`s are `Integral`, `Fractional` and `String`.<br>`FeatureName`s cannot be any of the following: `is_deleted`, `write_time`, `api_invocation_time`<br>You can create up to 2,500 `FeatureDefinition`s per `FeatureGroup`. |
| `OnlineStoreConfig` | [OnlineStoreConfig](shapes-11.md#onlinestoreconfig) | no |  | You can turn the `OnlineStore` on or off by specifying `True` for the `EnableOnlineStore` flag in `OnlineStoreConfig`.<br>You can also include an Amazon Web Services KMS key ID (`KMSKeyId`) for at-rest encryption of the `OnlineStore`.<br>The default value is `False`. |
| `OfflineStoreConfig` | [OfflineStoreConfig](shapes-10.md#offlinestoreconfig) | no |  | Use this to configure an `OfflineFeatureStore`. This parameter allows you to specify:<br>- The Amazon Simple Storage Service (Amazon S3) location of an `OfflineStore`.<br>- A configuration for an Amazon Web Services Glue or Amazon Web Services Hive data catalog.<br>- An KMS encryption key to encrypt the Amazon S3 location used for `OfflineStore`. If KMS encryption key is not specified, by default we encrypt all data at rest using Amazon Web Services KMS key. By defining your [bucket-level key](https://docs.aws.amazon.com/AmazonS3/latest/userguide/bucket-key.html) for SSE, you can reduce Amazon Web Services KMS requests costs by up to 99 percent.<br>- Format for the offline store table. Supported formats are Glue (Default) and [Apache Iceberg](https://iceberg.apache.org/).<br>To learn more about this parameter, see [OfflineStoreConfig](https://docs.aws.amazon.com/sagemaker/latest/APIReference/API_OfflineStoreConfig.html). |
| `ThroughputConfig` | [ThroughputConfig](shapes-10.md#throughputconfig) | no |  |  |
| `RoleArn` | string | no | length 20..2048; pattern `^arn:aws[a-z\-]*:iam::\d{12}:role/?[a-zA-Z_0-9+=,.@\-_/]+$` | The Amazon Resource Name (ARN) of the IAM execution role used to persist data into the `OfflineStore` if an `OfflineStoreConfig` is provided. |
| `Description` | string | no | length 0..128 | A free-form description of a `FeatureGroup`. |
| `Tags` | list<[Tag](shapes-10.md#tag)> | no | length 0..50 | Tags used to identify `Features` in each `FeatureGroup`. |

Response (`CreateFeatureGroupResponse`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `FeatureGroupArn` | string | length 0..256; pattern `^arn:aws[a-z\-]*:sagemaker:[a-z0-9\-]*:[0-9]{12}:feature-group/` | The Amazon Resource Name (ARN) of the `FeatureGroup`. This is a unique identifier for the feature group. |

Errors: [`ResourceInUse`](shapes-8.md#resourceinuse), [`ResourceLimitExceeded`](shapes-8.md#resourcelimitexceeded)

### `CreateFlowDefinition`

- Creates a flow definition.
- HTTP: `POST /` with `X-Amz-Target: SageMaker.CreateFlowDefinition`
- CLI: `aws sagemaker create-flow-definition`
- boto3: `create_flow_definition` (client `sagemaker`)
- IAM actions: `sagemaker:AddTags`, `sagemaker:CreateFlowDefinition`, `iam:PassRole`

Request (`CreateFlowDefinitionRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `FlowDefinitionName` | string | yes | length 1..63; pattern `^[a-z0-9](-*[a-z0-9]){0,62}$` | The name of your flow definition. |
| `HumanLoopRequestSource` | [HumanLoopRequestSource](shapes-4.md#humanlooprequestsource) | no |  | Container for configuring the source of human task requests. Use to specify if Amazon Rekognition or Amazon Textract is used as an integration source. |
| `HumanLoopActivationConfig` | [HumanLoopActivationConfig](shapes-4.md#humanloopactivationconfig) | no |  | An object containing information about the events that trigger a human workflow. |
| `HumanLoopConfig` | [HumanLoopConfig](shapes-11.md#humanloopconfig) | no |  | An object containing information about the tasks the human reviewers will perform. |
| `OutputConfig` | [FlowDefinitionOutputConfig](shapes-4.md#flowdefinitionoutputconfig) | yes |  | An object containing information about where the human review results will be uploaded. |
| `RoleArn` | string | yes | length 20..2048; pattern `^arn:aws[a-z\-]*:iam::\d{12}:role/?[a-zA-Z_0-9+=,.@\-_/]+$` | The Amazon Resource Name (ARN) of the role needed to call other services on your behalf. For example, `arn:aws:iam::1234567890:role/service-role/AmazonSageMaker-ExecutionRole-20180111T151298`. |
| `Tags` | list<[Tag](shapes-10.md#tag)> | no | length 0..50 | An array of key-value pairs that contain metadata to help you categorize and organize a flow definition. Each tag consists of a key and a value, both of which you define. |

Response (`CreateFlowDefinitionResponse`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `FlowDefinitionArn` | string | length 0..1024; pattern `^arn:aws[a-z\-]*:sagemaker:[a-z0-9\-]+:[0-9]{12}:flow-definition/` | The Amazon Resource Name (ARN) of the flow definition you create. |

Errors: [`ResourceInUse`](shapes-8.md#resourceinuse), [`ResourceLimitExceeded`](shapes-8.md#resourcelimitexceeded)

### `CreateGlobalInferenceGateway`

- Creates a global inference gateway. This operation is asynchronous: the global inference gateway starts in the `CREATING` status. To check its status, call `DescribeGlobalInferenceGateway` until the status is `ACTIVE` or `FAILED`. The operation fails with `ResourceInUse` if the name is already in use, or if one of the in-cluster inference gateways in `Gateways` already belongs to another global inference gateway.
- HTTP: `POST /` with `X-Amz-Target: SageMaker.CreateGlobalInferenceGateway`
- CLI: `aws sagemaker create-global-inference-gateway`
- boto3: `create_global_inference_gateway` (client `sagemaker`)
- IAM actions: `sagemaker:AddTags`, `sagemaker:CreateGlobalInferenceGateway`, `iam:PassRole`

Request (`CreateGlobalInferenceGatewayRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Name` | string | yes | length 1..63; pattern `^[a-zA-Z0-9](-*[a-zA-Z0-9]){0,62}$` | The name of the global inference gateway. The name must be unique in your account in the current Region, and is case-sensitive. The name can't be exactly 12 lowercase letters or digits, because the global inference gateway ID uses that format. |
| `Routing` | [GlobalInferenceGatewayRouting](shapes-4.md#globalinferencegatewayrouting) | no |  | The routing configuration of the global inference gateway. If you omit it, the global inference gateway uses default routing weights. |
| `ExecutionRoleArn` | string | yes | length 20..2048; pattern `^arn:aws[a-z\-]*:iam::[0-9]{12}:role/[\w+=,.@\-/]{1,1017}$` | The Amazon Resource Name (ARN) of the IAM role that the global inference gateway assumes to access your SageMaker HyperPod clusters. The role must be in your account and partition, and you must have `iam:PassRole` permission for it. You can't change the role after you create the global inference gateway. |
| `Gateways` | list<[GlobalInferenceGatewayMember](shapes-4.md#globalinferencegatewaymember)> | yes | length 1..10 | The 1 to 10 in-cluster inference gateways to add to the global inference gateway. A global inference gateway must always have at least one in-cluster inference gateway, so `RemoveInferenceGateway` can't remove the last one. |
| `ClientToken` | string | no | length 1..64; pattern `^[a-zA-Z0-9-]+$` | A unique, case-sensitive identifier that you provide to ensure the idempotency of the request. An idempotent operation completes no more than one time. If you don't specify a client token, the Amazon Web Services SDKs and the Amazon Web Services CLI generate one for you. |
| `Tags` | list<[Tag](shapes-10.md#tag)> | no | length 0..50 | Custom tags for managing the global inference gateway as an Amazon Web Services resource. You can add tags to your global inference gateway in the same way you add them in other Amazon Web Services services that support tagging. For more information about tagging Amazon Web Services resources, see [Tagging your Amazon Web Services resources](https://docs.aws.amazon.com/tag-editor/latest/userguide/tagging.html) in the Tagging Amazon Web Services Resources User Guide.<br>The global inference gateway doesn't return tags in its responses. To read the tags, use `ListTags`. |

Response (`CreateGlobalInferenceGatewayResponse`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `Arn` | string | length 1..2048; pattern `^arn:aws[a-z\-]*:sagemaker:[a-z0-9\-]+:[0-9]{12}:global-inference-gateway/[a-z0-9]{12}$` | The Amazon Resource Name (ARN) of the global inference gateway. |
| `Id` | string | length 12..12; pattern `^[a-z0-9]{12}$` | The ID of the global inference gateway. |
| `Name` | string | length 1..63; pattern `^[a-zA-Z0-9](-*[a-zA-Z0-9]){0,62}$` | The name of the global inference gateway. |
| `Status` | [GlobalInferenceGatewayStatus](shapes-4.md#globalinferencegatewaystatus) |  | The status of the global inference gateway. A new global inference gateway starts in the `CREATING` status. |
| `ExecutionRoleArn` | string | length 20..2048; pattern `^arn:aws[a-z\-]*:iam::[0-9]{12}:role/[\w+=,.@\-/]{1,1017}$` | The Amazon Resource Name (ARN) of the IAM role that the global inference gateway assumes to access your SageMaker HyperPod clusters. |
| `Routing` | [GlobalInferenceGatewayRouting](shapes-4.md#globalinferencegatewayrouting) |  | The routing configuration of the global inference gateway. |
| `Gateways` | list<[GlobalInferenceGatewayMember](shapes-4.md#globalinferencegatewaymember)> | length 1..10 | The in-cluster inference gateways that you specified in the request. |

Errors: [`ResourceInUse`](shapes-8.md#resourceinuse), [`ResourceLimitExceeded`](shapes-8.md#resourcelimitexceeded)

### `CreateHub`

- Create a hub.
- HTTP: `POST /` with `X-Amz-Target: SageMaker.CreateHub`
- CLI: `aws sagemaker create-hub`
- boto3: `create_hub` (client `sagemaker`)
- IAM actions: `sagemaker:AddTags`, `sagemaker:CreateHub`

Request (`CreateHubRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `HubName` | string | yes | length 0..63; pattern `^[a-zA-Z0-9](-*[a-zA-Z0-9]){0,62}$` | The name of the hub to create. |
| `HubDescription` | string | yes | length 0..1023; pattern `.*` | A description of the hub. |
| `HubDisplayName` | string | no | length 0..255; pattern `.*` | The display name of the hub. |
| `HubSearchKeywords` | list<string> | no | length 0..50 | The searchable keywords for the hub. |
| `S3StorageConfig` | [HubS3StorageConfig](shapes-4.md#hubs3storageconfig) | no |  | The Amazon S3 storage configuration for the hub. |
| `Tags` | list<[Tag](shapes-10.md#tag)> | no | length 0..50 | Any tags to associate with the hub. |

Response (`CreateHubResponse`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `HubArn` | string | length 0..255; pattern `.*` | The Amazon Resource Name (ARN) of the hub. |

Errors: [`ResourceInUse`](shapes-8.md#resourceinuse), [`ResourceLimitExceeded`](shapes-8.md#resourcelimitexceeded)

### `CreateHubContentPresignedUrls`

- Creates presigned URLs for accessing hub content artifacts. This operation generates time-limited, secure URLs that allow direct download of model artifacts and associated files from Amazon SageMaker hub content, including gated models that require end-user license agreement acceptance.
- HTTP: `POST /` with `X-Amz-Target: SageMaker.CreateHubContentPresignedUrls`
- CLI: `aws sagemaker create-hub-content-presigned-urls`
- boto3: `create_hub_content_presigned_urls` (client `sagemaker`)
- IAM actions: `sagemaker:CreateHubContentPresignedUrls`
- Paginated: inputToken `NextToken`, outputToken `NextToken`, items `AuthorizedUrlConfigs`, pageSize `MaxResults`

Request (`CreateHubContentPresignedUrlsRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `HubName` | string | yes | pattern `^(arn:[a-z0-9-\.]{1,63}:sagemaker:\w+(?:-\w+)+:(\d{12}\|aws):hub\/)?[a-zA-Z0-9](-*[a-zA-Z0-9]){0,62}$` | The name or Amazon Resource Name (ARN) of the hub that contains the content. For public content, use `SageMakerPublicHub`. |
| `HubContentType` | [HubContentType](shapes-4.md#hubcontenttype) | yes |  | The type of hub content to access. Valid values include `Model`, `Notebook`, and `ModelReference`. |
| `HubContentName` | string | yes | length 0..63; pattern `^[a-zA-Z0-9](-*[a-zA-Z0-9]){0,62}$` | The name of the hub content for which to generate presigned URLs. This identifies the specific model or content within the hub. |
| `HubContentVersion` | string | no | length 5..14; pattern `^\d{1,4}.\d{1,4}.\d{1,4}$` | The version of the hub content. If not specified, the latest version is used. |
| `AccessConfig` | [PresignedUrlAccessConfig](shapes-7.md#presignedurlaccessconfig) | no |  | Configuration settings for accessing the hub content, including end-user license agreement acceptance for gated models and expected S3 URL validation. |
| `MaxResults` | integer | no | range 1..100 | The maximum number of presigned URLs to return in the response. Default value is 100. Large models may contain hundreds of files, requiring pagination to retrieve all URLs. |
| `NextToken` | string | no | length 0..8192; pattern `.*` | A token for pagination. Use this token to retrieve the next set of presigned URLs when the response is truncated. |

Response (`CreateHubContentPresignedUrlsResponse`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `AuthorizedUrlConfigs` | list<[AuthorizedUrl](shapes-1.md#authorizedurl)> |  | An array of authorized URL configurations, each containing a presigned URL and its corresponding local file path for proper file organization during download. |
| `NextToken` | string | length 0..8192; pattern `.*` | A token for pagination. If present, indicates that more presigned URLs are available. Use this token in a subsequent request to retrieve additional URLs. |

### `CreateHubContentReference`

- Create a hub content reference in order to add a model in the JumpStart public hub to a private hub.
- HTTP: `POST /` with `X-Amz-Target: SageMaker.CreateHubContentReference`
- CLI: `aws sagemaker create-hub-content-reference`
- boto3: `create_hub_content_reference` (client `sagemaker`)
- IAM actions: `sagemaker:AddTags`, `sagemaker:CreateHubContentReference`

Request (`CreateHubContentReferenceRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `HubName` | string | yes | pattern `^(arn:[a-z0-9-\.]{1,63}:sagemaker:\w+(?:-\w+)+:(\d{12}\|aws):hub\/)?[a-zA-Z0-9](-*[a-zA-Z0-9]){0,62}$` | The name of the hub to add the hub content reference to. |
| `SageMakerPublicHubContentArn` | string | yes | length 0..255; pattern `^arn:[a-z0-9-\.]{1,63}:sagemaker:\w+(?:-\w+)+:aws:hub-content\/[a-zA-Z0-9](-*[a-zA-Z0-9]){0,62}\/Model\/[a-zA-Z0-9](-*[a-zA-Z0-9]){0,63}$` | The ARN of the public hub content to reference. |
| `HubContentName` | string | no | length 0..63; pattern `^[a-zA-Z0-9](-*[a-zA-Z0-9]){0,62}$` | The name of the hub content to reference. |
| `MinVersion` | string | no | length 5..14; pattern `^\d{1,4}.\d{1,4}.\d{1,4}$` | The minimum version of the hub content to reference. |
| `Tags` | list<[Tag](shapes-10.md#tag)> | no | length 0..50 | Any tags associated with the hub content to reference. |

Response (`CreateHubContentReferenceResponse`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `HubArn` | string | length 0..255; pattern `.*` | The ARN of the hub that the hub content reference was added to. |
| `HubContentArn` | string | length 0..255; pattern `.*` | The ARN of the hub content. |

Errors: [`ResourceInUse`](shapes-8.md#resourceinuse), [`ResourceLimitExceeded`](shapes-8.md#resourcelimitexceeded), [`ResourceNotFound`](shapes-8.md#resourcenotfound)

### `CreateHumanTaskUi`

- Defines the settings you will use for the human review workflow user interface. Reviewers will see a three-panel interface with an instruction area, the item to review, and an input area.
- HTTP: `POST /` with `X-Amz-Target: SageMaker.CreateHumanTaskUi`
- CLI: `aws sagemaker create-human-task-ui`
- boto3: `create_human_task_ui` (client `sagemaker`)
- IAM actions: `sagemaker:AddTags`, `sagemaker:CreateHumanTaskUi`

Request (`CreateHumanTaskUiRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `HumanTaskUiName` | string | yes | length 1..63; pattern `^[a-z0-9](-*[a-z0-9])*$` | The name of the user interface you are creating. |
| `UiTemplate` | [UiTemplate](shapes-11.md#uitemplate) | yes |  |  |
| `Tags` | list<[Tag](shapes-10.md#tag)> | no | length 0..50 | An array of key-value pairs that contain metadata to help you categorize and organize a human review workflow user interface. Each tag consists of a key and a value, both of which you define. |

Response (`CreateHumanTaskUiResponse`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `HumanTaskUiArn` | string | length 0..1024; pattern `^arn:aws[a-z\-]*:sagemaker:[a-z0-9\-]+:[0-9]{12}:human-task-ui/` | The Amazon Resource Name (ARN) of the human review workflow user interface you create. |

Errors: [`ResourceInUse`](shapes-8.md#resourceinuse), [`ResourceLimitExceeded`](shapes-8.md#resourcelimitexceeded)

### `CreateHyperParameterTuningJob`

- Starts a hyperparameter tuning job. A hyperparameter tuning job finds the best version of a model by running many training jobs on your dataset using the algorithm you choose and values for hyperparameters within ranges that you specify. It then chooses the hyperparameter values that result in a model that performs the best, as measured by an objective metric that you choose.<br>A hyperparameter tuning job automatically creates Amazon SageMaker experiments, trials, and trial components for each training job that it runs. You can view these entities in Amazon SageMaker Studio. For more information, see [View Experiments, Trials, and Trial Components](https://docs.aws.amazon.com/sagemaker/latest/dg/experiments-view-compare.html#experiments-view).<br>Important:<br>Do not include any security-sensitive information including account access IDs, secrets, or tokens in any hyperparameter fields. As part of the shared responsibility model, you are responsible for any potential exposure, unauthorized access, or compromise of your sensitive data if caused by any security-sensitive information included in the request hyperparameter variable or plain text fields..
- HTTP: `POST /` with `X-Amz-Target: SageMaker.CreateHyperParameterTuningJob`
- CLI: `aws sagemaker create-hyper-parameter-tuning-job`
- boto3: `create_hyper_parameter_tuning_job` (client `sagemaker`)
- IAM actions: `sagemaker:AddTags`, `sagemaker:CreateHyperParameterTuningJob`, `iam:PassRole`

Request (`CreateHyperParameterTuningJobRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `HyperParameterTuningJobName` | string | yes | length 1..32; pattern `^[a-zA-Z0-9](-*[a-zA-Z0-9]){0,31}$` | The name of the tuning job. This name is the prefix for the names of all training jobs that this tuning job launches. The name must be unique within the same Amazon Web Services account and Amazon Web Services Region. The name must have 1 to 32 characters. Valid characters are a-z, A-Z, 0-9, and : + = @ \_ % - (hyphen). The name is not case sensitive. |
| `HyperParameterTuningJobConfig` | [HyperParameterTuningJobConfig](shapes-11.md#hyperparametertuningjobconfig) | yes |  | The [HyperParameterTuningJobConfig](https://docs.aws.amazon.com/sagemaker/latest/APIReference/API_HyperParameterTuningJobConfig.html) object that describes the tuning job, including the search strategy, the objective metric used to evaluate training jobs, ranges of parameters to search, and resource limits for the tuning job. For more information, see [How Hyperparameter Tuning Works](https://docs.aws.amazon.com/sagemaker/latest/dg/automatic-model-tuning-how-it-works.html). |
| `TrainingJobDefinition` | [HyperParameterTrainingJobDefinition](shapes-12.md#hyperparametertrainingjobdefinition) | no |  | The [HyperParameterTrainingJobDefinition](https://docs.aws.amazon.com/sagemaker/latest/APIReference/API_HyperParameterTrainingJobDefinition.html) object that describes the training jobs that this tuning job launches, including static hyperparameters, input data configuration, output data configuration, resource configuration, and stopping condition. |
| `TrainingJobDefinitions` | list<[HyperParameterTrainingJobDefinition](shapes-12.md#hyperparametertrainingjobdefinition)> | no | length 1..10 | A list of the [HyperParameterTrainingJobDefinition](https://docs.aws.amazon.com/sagemaker/latest/APIReference/API_HyperParameterTrainingJobDefinition.html) objects launched for this tuning job. |
| `WarmStartConfig` | [HyperParameterTuningJobWarmStartConfig](shapes-7.md#hyperparametertuningjobwarmstartconfig) | no |  | Specifies the configuration for starting the hyperparameter tuning job using one or more previous tuning jobs as a starting point. The results of previous tuning jobs are used to inform which combinations of hyperparameters to search over in the new tuning job.<br>All training jobs launched by the new hyperparameter tuning job are evaluated by using the objective metric. If you specify `IDENTICAL_DATA_AND_ALGORITHM` as the `WarmStartType` value for the warm start configuration, the training job that performs the best in the new tuning job is compared to the best training jobs from the parent tuning jobs. From these, the training job that performs the best as measured by the objective metric is returned as the overall best training job.<br>Note:<br>All training jobs launched by parent hyperparameter tuning jobs and the new hyperparameter tuning jobs count against the limit of training jobs for the tuning job. |
| `Tags` | list<[Tag](shapes-10.md#tag)> | no | length 0..50 | An array of key-value pairs. You can use tags to categorize your Amazon Web Services resources in different ways, for example, by purpose, owner, or environment. For more information, see [Tagging Amazon Web Services Resources](https://docs.aws.amazon.com/general/latest/gr/aws_tagging.html).<br>Tags that you specify for the tuning job are also added to all training jobs that the tuning job launches. |
| `Autotune` | [Autotune](shapes-2.md#autotune) | no |  | Configures SageMaker Automatic model tuning (AMT) to automatically find optimal parameters for the following fields:<br>- [ParameterRanges](https://docs.aws.amazon.com/sagemaker/latest/APIReference/API_HyperParameterTuningJobConfig.html#sagemaker-Type-HyperParameterTuningJobConfig-ParameterRanges): The names and ranges of parameters that a hyperparameter tuning job can optimize.<br>- [ResourceLimits](https://docs.aws.amazon.com/sagemaker/latest/APIReference/API_ResourceLimits.html): The maximum resources that can be used for a training job. These resources include the maximum number of training jobs, the maximum runtime of a tuning job, and the maximum number of training jobs to run at the same time.<br>- [TrainingJobEarlyStoppingType](https://docs.aws.amazon.com/sagemaker/latest/APIReference/API_HyperParameterTuningJobConfig.html#sagemaker-Type-HyperParameterTuningJobConfig-TrainingJobEarlyStoppingType): A flag that specifies whether or not to use early stopping for training jobs launched by a hyperparameter tuning job.<br>- [RetryStrategy](https://docs.aws.amazon.com/sagemaker/latest/APIReference/API_HyperParameterTrainingJobDefinition.html#sagemaker-Type-HyperParameterTrainingJobDefinition-RetryStrategy): The number of times to retry a training job.<br>- [Strategy](https://docs.aws.amazon.com/sagemaker/latest/APIReference/API_HyperParameterTuningJobConfig.html): Specifies how hyperparameter tuning chooses the combinations of hyperparameter values to use for the training jobs that it launches.<br>- [ConvergenceDetected](https://docs.aws.amazon.com/sagemaker/latest/APIReference/API_ConvergenceDetected.html): A flag to indicate that Automatic model tuning (AMT) has detected model convergence. |

Response (`CreateHyperParameterTuningJobResponse`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `HyperParameterTuningJobArn` | string | length 0..256; pattern `^arn:aws[a-z\-]*:sagemaker:[a-z0-9\-]*:[0-9]{12}:hyper-parameter-tuning-job/` | The Amazon Resource Name (ARN) of the tuning job. SageMaker assigns an ARN to a hyperparameter tuning job when you create it. |

Errors: [`ResourceInUse`](shapes-8.md#resourceinuse), [`ResourceLimitExceeded`](shapes-8.md#resourcelimitexceeded)

### `CreateImage`

- Creates a custom SageMaker AI image. A SageMaker AI image is a set of image versions. Each image version represents a container image stored in Amazon ECR. For more information, see [Bring your own SageMaker AI image](https://docs.aws.amazon.com/sagemaker/latest/dg/studio-byoi.html).
- HTTP: `POST /` with `X-Amz-Target: SageMaker.CreateImage`
- CLI: `aws sagemaker create-image`
- boto3: `create_image` (client `sagemaker`)
- IAM actions: `sagemaker:AddTags`, `sagemaker:CreateImage`, `iam:PassRole`

Request (`CreateImageRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Description` | string | no | length 1..512; pattern `.*` | The description of the image. |
| `DisplayName` | string | no | length 1..128; pattern `^\S(.*\S)?$` | The display name of the image. If not provided, `ImageName` is displayed. |
| `ImageName` | string | yes | length 1..63; pattern `^[a-zA-Z0-9]([-.]?[a-zA-Z0-9]){0,62}$` | The name of the image. Must be unique to your account. |
| `RoleArn` | string | yes | length 20..2048; pattern `^arn:aws[a-z\-]*:iam::\d{12}:role/?[a-zA-Z_0-9+=,.@\-_/]+$` | The ARN of an IAM role that enables Amazon SageMaker AI to perform tasks on your behalf. |
| `Tags` | list<[Tag](shapes-10.md#tag)> | no | length 0..50 | A list of tags to apply to the image. |

Response (`CreateImageResponse`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `ImageArn` | string | length 0..256; pattern `^arn:aws(-[\w]+)*:sagemaker:.+:[0-9]{12}:image/[a-zA-Z0-9]([-.]?[a-zA-Z0-9])*$` | The ARN of the image. |

Errors: [`ResourceInUse`](shapes-8.md#resourceinuse), [`ResourceLimitExceeded`](shapes-8.md#resourcelimitexceeded)

### `CreateImageVersion`

- Creates a version of the SageMaker AI image specified by `ImageName`. The version represents the Amazon ECR container image specified by `BaseImage`.
- HTTP: `POST /` with `X-Amz-Target: SageMaker.CreateImageVersion`
- CLI: `aws sagemaker create-image-version`
- boto3: `create_image_version` (client `sagemaker`)
- IAM actions: `sagemaker:CreateImageVersion`

Request (`CreateImageVersionRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `BaseImage` | string | yes | length 1..255; pattern `.*` | The registry path of the container image to use as the starting point for this version. The path is an Amazon ECR URI in the following format:<br>`<acct-id>.dkr.ecr.<region>.amazonaws.com/<repo-name[:tag] or [@digest]>` |
| `ClientToken` | string | yes | length 1..36; pattern `^[a-zA-Z0-9-]+$` | A unique ID. If not specified, the Amazon Web Services CLI and Amazon Web Services SDKs, such as the SDK for Python (Boto3), add a unique value to the call. |
| `ImageName` | string | yes | length 1..63; pattern `^[a-zA-Z0-9]([-.]?[a-zA-Z0-9]){0,62}$` | The `ImageName` of the `Image` to create a version of. |
| `Aliases` | list<string> | no |  | A list of aliases created with the image version. |
| `VendorGuidance` | [VendorGuidance](shapes-11.md#vendorguidance) | no |  | The stability of the image version, specified by the maintainer.<br>- `NOT_PROVIDED`: The maintainers did not provide a status for image version stability.<br>- `STABLE`: The image version is stable.<br>- `TO_BE_ARCHIVED`: The image version is set to be archived. Custom image versions that are set to be archived are automatically archived after three months.<br>- `ARCHIVED`: The image version is archived. Archived image versions are not searchable and are no longer actively supported. |
| `JobType` | [JobType](shapes-5.md#jobtype) | no |  | Indicates SageMaker AI job type compatibility.<br>- `TRAINING`: The image version is compatible with SageMaker AI training jobs.<br>- `INFERENCE`: The image version is compatible with SageMaker AI inference jobs.<br>- `NOTEBOOK_KERNEL`: The image version is compatible with SageMaker AI notebook kernels. |
| `MLFramework` | string | no | length 1..128; pattern `^[a-zA-Z]+ ?\d+\.\d+(\.\d+)?$` | The machine learning framework vended in the image version. |
| `ProgrammingLang` | string | no | length 1..128; pattern `^[a-zA-Z]+ ?\d+\.\d+(\.\d+)?$` | The supported programming language and its version. |
| `Processor` | [Processor](shapes-8.md#processor) | no |  | Indicates CPU or GPU compatibility.<br>- `CPU`: The image version is compatible with CPU.<br>- `GPU`: The image version is compatible with GPU. |
| `Horovod` | boolean | no |  | Indicates Horovod compatibility. |
| `ReleaseNotes` | string | no | length 1..255; pattern `.*` | The maintainer description of the image version. |

Response (`CreateImageVersionResponse`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `ImageVersionArn` | string | length 0..256; pattern `^(arn:aws(-[\w]+)*:sagemaker:.+:[0-9]{12}:image-version/[a-z0-9]([-.]?[a-z0-9])*/[0-9]+\|None)$` | The ARN of the image version. |

Errors: [`ResourceInUse`](shapes-8.md#resourceinuse), [`ResourceLimitExceeded`](shapes-8.md#resourcelimitexceeded), [`ResourceNotFound`](shapes-8.md#resourcenotfound)

### `CreateInferenceComponent`

- Creates an inference component, which is a SageMaker AI hosting object that you can use to deploy a model to an endpoint. In the inference component settings, you specify the model, the endpoint, and how the model utilizes the resources that the endpoint hosts. You can optimize resource utilization by tailoring how the required CPU cores, accelerators, and memory are allocated. You can deploy multiple inference components to an endpoint, where each inference component contains one model and the resource utilization needs for that individual model. After you deploy an inference component, you can directly invoke the associated model when you use the InvokeEndpoint API action.
- HTTP: `POST /` with `X-Amz-Target: SageMaker.CreateInferenceComponent`
- CLI: `aws sagemaker create-inference-component`
- boto3: `create_inference_component` (client `sagemaker`)
- IAM actions: `sagemaker:AddTags`, `sagemaker:CreateInferenceComponent`

Request (`CreateInferenceComponentInput`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `InferenceComponentName` | string | yes | length 0..63; pattern `^[a-zA-Z0-9]([\-a-zA-Z0-9]*[a-zA-Z0-9])?$` | A unique name to assign to the inference component. |
| `EndpointName` | string | yes | length 0..63; pattern `^[a-zA-Z0-9](-*[a-zA-Z0-9]){0,62}$` | The name of an existing endpoint where you host the inference component. |
| `VariantName` | string | no | length 0..63; pattern `^[a-zA-Z0-9](-*[a-zA-Z0-9]){0,62}$` | The name of an existing production variant where you host the inference component. |
| `Specification` | [InferenceComponentSpecification](shapes-8.md#inferencecomponentspecification) | no |  | Details about the resources to deploy with this inference component, including the model, container, and compute resources. |
| `Specifications` | list<[InferenceComponentSpecification](shapes-8.md#inferencecomponentspecification)> | no | length 1..5 | A list of specification objects for the inference component, one per instance type. Use this parameter when you want to deploy a different model or resource configuration for the inference component on each instance type. You can use either this parameter or the singular `Specification` parameter, but not both. |
| `RuntimeConfig` | [InferenceComponentRuntimeConfig](shapes-4.md#inferencecomponentruntimeconfig) | no |  | Runtime settings for a model that is deployed with an inference component. |
| `Tags` | list<[Tag](shapes-10.md#tag)> | no | length 0..50 | A list of key-value pairs associated with the model. For more information, see [Tagging Amazon Web Services resources](https://docs.aws.amazon.com/general/latest/gr/aws_tagging.html) in the Amazon Web Services General Reference. |

Response (`CreateInferenceComponentOutput`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `InferenceComponentArn` | string | length 20..2048 | The Amazon Resource Name (ARN) of the inference component. |

Errors: [`ResourceLimitExceeded`](shapes-8.md#resourcelimitexceeded)

### `CreateInferenceExperiment`

- Creates an inference experiment using the configurations specified in the request.<br>Use this API to setup and schedule an experiment to compare model variants on a Amazon SageMaker inference endpoint. For more information about inference experiments, see [Shadow tests](https://docs.aws.amazon.com/sagemaker/latest/dg/shadow-tests.html).<br>Amazon SageMaker begins your experiment at the scheduled time and routes traffic to your endpoint's model variants based on your specified configuration.<br>While the experiment is in progress or after it has concluded, you can view metrics that compare your model variants. For more information, see [View, monitor, and edit shadow tests](https://docs.aws.amazon.com/sagemaker/latest/dg/shadow-tests-view-monitor-edit.html).
- HTTP: `POST /` with `X-Amz-Target: SageMaker.CreateInferenceExperiment`
- CLI: `aws sagemaker create-inference-experiment`
- boto3: `create_inference_experiment` (client `sagemaker`)
- IAM actions: `sagemaker:AddTags`, `sagemaker:CreateInferenceExperiment`, `iam:PassRole`

Request (`CreateInferenceExperimentRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Name` | string | yes | length 1..120; pattern `^[a-zA-Z0-9](-*[a-zA-Z0-9]){0,119}$` | The name for the inference experiment. |
| `Type` | [InferenceExperimentType](shapes-5.md#inferenceexperimenttype) | yes |  | The type of the inference experiment that you want to run. The following types of experiments are possible:<br>- `ShadowMode`: You can use this type to validate a shadow variant. For more information, see [Shadow tests](https://docs.aws.amazon.com/sagemaker/latest/dg/shadow-tests.html). |
| `Schedule` | [InferenceExperimentSchedule](shapes-5.md#inferenceexperimentschedule) | no |  | The duration for which you want the inference experiment to run. If you don't specify this field, the experiment automatically starts immediately upon creation and concludes after 7 days. |
| `Description` | string | no | length 0..1024; pattern `.*` | A description for the inference experiment. |
| `RoleArn` | string | yes | length 20..2048; pattern `^arn:aws[a-z\-]*:iam::\d{12}:role/?[a-zA-Z_0-9+=,.@\-_/]+$` | The ARN of the IAM role that Amazon SageMaker can assume to access model artifacts and container images, and manage Amazon SageMaker Inference endpoints for model deployment. |
| `EndpointName` | string | yes | length 0..63; pattern `^[a-zA-Z0-9](-*[a-zA-Z0-9]){0,62}$` | The name of the Amazon SageMaker endpoint on which you want to run the inference experiment. |
| `ModelVariants` | list<[ModelVariantConfig](shapes-8.md#modelvariantconfig)> | yes | length 1..2 | An array of `ModelVariantConfig` objects. There is one for each variant in the inference experiment. Each `ModelVariantConfig` object in the array describes the infrastructure configuration for the corresponding variant. |
| `DataStorageConfig` | [InferenceExperimentDataStorageConfig](shapes-5.md#inferenceexperimentdatastorageconfig) | no |  | The Amazon S3 location and configuration for storing inference request and response data.<br>This is an optional parameter that you can use for data capture. For more information, see [Capture data](https://docs.aws.amazon.com/sagemaker/latest/dg/model-monitor-data-capture.html). |
| `ShadowModeConfig` | [ShadowModeConfig](shapes-9.md#shadowmodeconfig) | yes |  | The configuration of `ShadowMode` inference experiment type. Use this field to specify a production variant which takes all the inference requests, and a shadow variant to which Amazon SageMaker replicates a percentage of the inference requests. For the shadow variant also specify the percentage of requests that Amazon SageMaker replicates. |
| `KmsKey` | string | no | length 0..2048; pattern `^[a-zA-Z0-9:/_-]*$` | The Amazon Web Services Key Management Service (Amazon Web Services KMS) key that Amazon SageMaker uses to encrypt data on the storage volume attached to the ML compute instance that hosts the endpoint. The `KmsKey` can be any of the following formats:<br>- KMS key ID<br>`"1234abcd-12ab-34cd-56ef-1234567890ab"`<br>- Amazon Resource Name (ARN) of a KMS key<br>`"arn:aws:kms:us-west-2:111122223333:key/1234abcd-12ab-34cd-56ef-1234567890ab"`<br>- KMS key Alias<br>`"alias/ExampleAlias"`<br>- Amazon Resource Name (ARN) of a KMS key Alias<br>`"arn:aws:kms:us-west-2:111122223333:alias/ExampleAlias"`<br>If you use a KMS key ID or an alias of your KMS key, the Amazon SageMaker execution role must include permissions to call `kms:Encrypt`. If you don't provide a KMS key ID, Amazon SageMaker uses the default KMS key for Amazon S3 for your role's account. Amazon SageMaker uses server-side encryption with KMS managed keys for `OutputDataConfig`. If you use a bucket policy with an `s3:PutObject` permission that only allows objects with server-side encryption, set the condition key of `s3:x-amz-server-side-encryption` to `"aws:kms"`. For more information, see [KMS managed Encryption Keys](https://docs.aws.amazon.com/AmazonS3/latest/dev/UsingKMSEncryption.html) in the Amazon Simple Storage Service Developer Guide.<br>The KMS key policy must grant permission to the IAM role that you specify in your `CreateEndpoint` and `UpdateEndpoint` requests. For more information, see [Using Key Policies in Amazon Web Services KMS](https://docs.aws.amazon.com/kms/latest/developerguide/key-policies.html) in the Amazon Web Services Key Management Service Developer Guide. |
| `Tags` | list<[Tag](shapes-10.md#tag)> | no | length 0..50 | Array of key-value pairs. You can use tags to categorize your Amazon Web Services resources in different ways, for example, by purpose, owner, or environment. For more information, see [Tagging your Amazon Web Services Resources](https://docs.aws.amazon.com/ARG/latest/userguide/tagging.html). |

Response (`CreateInferenceExperimentResponse`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `InferenceExperimentArn` | string | length 0..256; pattern `^arn:aws[a-z\-]*:sagemaker:[a-z0-9\-]*:[0-9]{12}:inference-experiment/` | The ARN for your inference experiment. |

Errors: [`ResourceInUse`](shapes-8.md#resourceinuse), [`ResourceLimitExceeded`](shapes-8.md#resourcelimitexceeded)

### `CreateInferenceRecommendationsJob`

- Starts a recommendation job. You can create either an instance recommendation or load test job.
- HTTP: `POST /` with `X-Amz-Target: SageMaker.CreateInferenceRecommendationsJob`
- CLI: `aws sagemaker create-inference-recommendations-job`
- boto3: `create_inference_recommendations_job` (client `sagemaker`)
- IAM actions: `sagemaker:AddTags`, `sagemaker:CreateInferenceRecommendationsJob`, `iam:PassRole`

Request (`CreateInferenceRecommendationsJobRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `JobName` | string | yes | length 1..64; pattern `^[a-zA-Z0-9](-*[a-zA-Z0-9]){0,63}$` | A name for the recommendation job. The name must be unique within the Amazon Web Services Region and within your Amazon Web Services account. The job name is passed down to the resources created by the recommendation job. The names of resources (such as the model, endpoint configuration, endpoint, and compilation) that are prefixed with the job name are truncated at 40 characters. |
| `JobType` | [RecommendationJobType](shapes-8.md#recommendationjobtype) | yes |  | Defines the type of recommendation job. Specify `Default` to initiate an instance recommendation and `Advanced` to initiate a load test. If left unspecified, Amazon SageMaker Inference Recommender will run an instance recommendation (`DEFAULT`) job. |
| `RoleArn` | string | yes | length 20..2048; pattern `^arn:aws[a-z\-]*:iam::\d{12}:role/?[a-zA-Z_0-9+=,.@\-_/]+$` | The Amazon Resource Name (ARN) of an IAM role that enables Amazon SageMaker to perform tasks on your behalf. |
| `InputConfig` | [RecommendationJobInputConfig](shapes-10.md#recommendationjobinputconfig) | yes |  | Provides information about the versioned model package Amazon Resource Name (ARN), the traffic pattern, and endpoint configurations. |
| `JobDescription` | string | no | length 0..128 | Description of the recommendation job. |
| `StoppingConditions` | [RecommendationJobStoppingConditions](shapes-8.md#recommendationjobstoppingconditions) | no |  | A set of conditions for stopping a recommendation job. If any of the conditions are met, the job is automatically stopped. |
| `OutputConfig` | [RecommendationJobOutputConfig](shapes-8.md#recommendationjoboutputconfig) | no |  | Provides information about the output artifacts and the KMS key to use for Amazon S3 server-side encryption. |
| `Tags` | list<[Tag](shapes-10.md#tag)> | no | length 0..50 | The metadata that you apply to Amazon Web Services resources to help you categorize and organize them. Each tag consists of a key and a value, both of which you define. For more information, see [Tagging Amazon Web Services Resources](https://docs.aws.amazon.com/general/latest/gr/aws_tagging.html) in the Amazon Web Services General Reference. |

Response (`CreateInferenceRecommendationsJobResponse`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `JobArn` | string | length 0..256; pattern `^arn:aws[a-z\-]*:sagemaker:[a-z0-9\-]*:[0-9]{12}:inference-recommendations-job/` | The Amazon Resource Name (ARN) of the recommendation job. |

Errors: [`ResourceInUse`](shapes-8.md#resourceinuse), [`ResourceLimitExceeded`](shapes-8.md#resourcelimitexceeded)

### `CreateInferenceRouter`

- Creates an inference router. An inference router is a Regional SageMaker AI resource that sends each inference request to one of the endpoints or inference components that you list for a routing target. These destinations can be in any Amazon Web Services account, and in any Amazon Web Services Region in the same partition as the router.<br>The router's status is `Creating` until it's ready to use. SageMaker AI checks that each endpoint is a real-time or asynchronous endpoint, as the routing target requires, and rejects one of the wrong type. It checks endpoints in other accounts with your credentials, so the endpoint policy must allow `sagemaker:DescribeEndpoint`. SageMaker AI accepts an endpoint that it can't check, for example one that doesn't exist. Requests to it fail if it's the wrong type or doesn't exist. To see the status of each destination, call [DescribeInferenceRouter](https://docs.aws.amazon.com/sagemaker/latest/APIReference/API_DescribeInferenceRouter.html) and see the `RoutingStatus` of each destination.<br>To invoke the router, use `InvokeInferenceRouter` or `InvokeInferenceRouterAsync`. For information about inference routers, see [Route requests across Regions with inference routers](https://docs.aws.amazon.com/sagemaker/latest/dg/inference-router.html).
- HTTP: `POST /` with `X-Amz-Target: SageMaker.CreateInferenceRouter`
- CLI: `aws sagemaker create-inference-router`
- boto3: `create_inference_router` (client `sagemaker`)
- IAM actions: `sagemaker:AddTags`, `sagemaker:CreateInferenceRouter`
- Also named in the description (not mapped to this operation by the Service Authorization Reference): `sagemaker:DescribeEndpoint`

Request (`CreateInferenceRouterInput`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `InferenceRouterName` | string | yes | length 1..63; pattern `^[a-zA-Z0-9](-*[a-zA-Z0-9]){0,62}$` | The name of the inference router. The name must be unique within your account in the current Amazon Web Services Region. The name is case sensitive. |
| `RoutingTargets` | list<[RoutingTarget](shapes-9.md#routingtarget)> | yes | length 1..20 | The routing targets of the inference router. Each routing target is a model that callers name when they invoke the router, and the destinations that serve it. |
| `ClientToken` | string | no | length 1..64; pattern `^[\x21-\x7E]+$` | A unique, case-sensitive identifier that you provide to ensure the idempotency of the request. If you reuse a client token, use the same request parameters. Otherwise, the request fails. |
| `Tags` | list<[Tag](shapes-10.md#tag)> | no | length 0..50 | A list of key-value pairs to apply to the inference router. For information about tagging, see [Tagging Amazon Web Services resources](https://docs.aws.amazon.com/general/latest/gr/aws_tagging.html) in the Amazon Web Services General Reference. |

Response (`CreateInferenceRouterOutput`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `InferenceRouterArn` | string | length 20..2048; pattern `^arn:aws[a-z-]*:sagemaker:[a-z0-9-]+:[0-9]{12}:inference-router/[a-zA-Z0-9](-*[a-zA-Z0-9]){0,62}$` | The Amazon Resource Name (ARN) of the inference router. |

Errors: [`ConflictException`](shapes-3.md#conflictexception), [`ResourceAlreadyExists`](shapes-8.md#resourcealreadyexists), [`ResourceLimitExceeded`](shapes-8.md#resourcelimitexceeded)

## Notes

- Source: https://github.com/aws/api-models-aws/blob/b62fee37db08daa9e8155b8217b59c755bf40ea0/models/sagemaker/service/2017-07-24/sagemaker-2017-07-24.json (api-models-aws commit `b62fee37db08daa9e8155b8217b59c755bf40ea0`, 2026-12-22). Generated from the Smithy JSON AST; descriptions are the model's `smithy.api#documentation` converted from HTML (paragraphs and list items joined with `<br>`).
- Deprecated: input members of the operation `CreateDomain`: `HomeEfsFileSystemKmsKeyId` is marked deprecated in the Smithy model (`smithy.api#deprecated`, message "This property is deprecated, use KmsKeyId instead.").
- Source: https://docs.aws.amazon.com/service-authorization/latest/reference/list_sagemaker.html (Service Authorization Reference, retrieved 2026-12-23 as the Markdown twin https://docs.aws.amazon.com/service-authorization/latest/reference/full.md; CC BY-SA 4.0). IAM actions are the "IAM action" entries of the operation in the section "API operations defined by ..."; "not listed" means the documentation does not map the operation. "Also named in the description" lists permissions that the operation's own description names but the reference does not map to it.
- Added from the actions table of the Service Authorization Reference: the "API operations defined by" entry does not list these actions, but their own entries in the actions table link to the operation's API Reference page. `CreateDeviceFleet`: `sagemaker:CreateDeviceFleet` (linked to https://docs.aws.amazon.com/sagemaker/latest/APIReference/API_CreateDeviceFleet.html) | `CreateEdgeDeploymentPlan`: `sagemaker:CreateEdgeDeploymentPlan` (linked to https://docs.aws.amazon.com/sagemaker/latest/APIReference/API_CreateEdgeDeploymentPlan.html) | `CreateEdgeDeploymentStage`: `sagemaker:CreateEdgeDeploymentStage` (linked to https://docs.aws.amazon.com/sagemaker/latest/APIReference/API_CreateEdgeDeploymentStage.html) | `CreateEdgePackagingJob`: `sagemaker:CreateEdgePackagingJob` (linked to https://docs.aws.amazon.com/sagemaker/latest/APIReference/API_CreateEdgePackagingJob.html).
- Source: https://github.com/boto/botocore/blob/a2a57e6d3e9d0e176424a80cb34ec8d8eb2239bd/botocore/data/sagemaker/2017-07-24/service-2.json (botocore 1.45.7: tag object `e15e6d897a32b07eaad1bc46ad59e1cc2ede079a`, commit `a2a57e6d3e9d0e176424a80cb34ec8d8eb2239bd`; Apache-2.0). boto3 method names are botocore's `xform_name(operation, "_")` for operations present in that file.
- Not published: none for this service. The Service Authorization Reference JSON is used only for a local cross-check (it states no license); it maps no operation that the documentation leaves unmapped.
- Source inconsistency: the model documentation of `CreateFlowDefinitionRequest.RoleArn` gives the example `arn:aws:iam::1234567890:role/service-role/AmazonSageMaker-ExecutionRole-20180111T151298`, which does not match the member's own `smithy.api#pattern` (`^arn:aws[a-z\-]*:iam::\d{12}:role/?[a-zA-Z_0-9+=,.@\-_/]+$`) in the same model. The table keeps the model text.
- Source: https://docs.aws.amazon.com/cli/latest/reference/sagemaker/index.html (AWS CLI v2 command reference 2.44.7, retrieved 2026-12-23). CLI commands are shown only when the reference lists them.

## Related

- [README](README.md)
