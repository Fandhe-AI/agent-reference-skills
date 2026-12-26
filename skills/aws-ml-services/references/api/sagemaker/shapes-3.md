---
source: https://github.com/aws/api-models-aws/blob/2db75858fb106a3570a7f936172e785c7b2f12c1/models/sagemaker/service/2017-07-24/sagemaker-2017-07-24.json
---

# Amazon SageMaker Service data types (sagemaker) (part 3/12)

## Signature / Usage

Structures, unions, enums and errors referenced by the operations of `sagemaker`.

Snippet taken from https://github.com/aws/api-models-aws/blob/2db75858fb106a3570a7f936172e785c7b2f12c1/models/sagemaker/service/2017-07-24/sagemaker-2017-07-24.json#L15196-L15202 (shape `ClusterOnDemandOptions`, lines 15196-15202 of the model file, verbatim):

```json
    "com.amazonaws.sagemaker#ClusterOnDemandOptions": {
      "type": "structure",
      "members": {},
      "traits": {
        "smithy.api#documentation": "<p>Configuration options specific to On-Demand instances.</p>"
      }
    },
```

## Options / Props

### AdditionalS3DataSource

- Kind: structure
- A data source used for training or inference that is in addition to the input dataset or model data.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `S3DataType` | [AdditionalS3DataSourceDataType](shapes-1.md#additionals3datasourcedatatype) | yes |  | The data type of the additional data source that you specify for use in inference or training. |
| `S3Uri` | string | yes | length 0..1024; pattern `^(https\|s3)://([^/]+)/?(.*)$` | The uniform resource identifier (URI) used to identify an additional data source used in inference or training. |
| `CompressionType` | [CompressionType](shapes-3.md#compressiontype) | no |  | The type of compression used for an additional data source used in inference or training. Specify `None` if your additional data source is not compressed. |
| `ETag` | string | no |  | The ETag associated with S3 URI. |

### AlgorithmStatusDetails

- Kind: structure
- Specifies the validation and image scan statuses of the algorithm.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `ValidationStatuses` | list<[AlgorithmStatusItem](shapes-3.md#algorithmstatusitem)> | no |  | The status of algorithm validation. |
| `ImageScanStatuses` | list<[AlgorithmStatusItem](shapes-3.md#algorithmstatusitem)> | no |  | The status of the scan of the algorithm's Docker image container. |

### AlgorithmStatusItem

- Kind: structure
- Represents the overall status of an algorithm.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Name` | string | yes | length 1..63; pattern `^[a-zA-Z0-9](-*[a-zA-Z0-9]){0,62}$` | The name of the algorithm for which the overall status is being reported. |
| `Status` | [DetailedAlgorithmStatus](shapes-3.md#detailedalgorithmstatus) | yes |  | The current status. |
| `FailureReason` | string | no |  | if the overall status is `Failed`, the reason for the failure. |

### AutoMLChannel

- Kind: structure
- A channel is a named input source that training algorithms can consume. The validation dataset size is limited to less than 2 GB. The training dataset size must be less than 100 GB. For more information, see [Channel](https://docs.aws.amazon.com/sagemaker/latest/APIReference/API_Channel.html).<br>Note:<br>A validation dataset must contain the same headers as the training dataset.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `DataSource` | [AutoMLDataSource](shapes-12.md#automldatasource) | no |  | The data source for an AutoML channel. |
| `CompressionType` | [CompressionType](shapes-3.md#compressiontype) | no |  | You can use `Gzip` or `None`. The default value is `None`. |
| `TargetAttributeName` | string | yes | length 1.. | The name of the target variable in supervised learning, usually represented by 'y'. |
| `ContentType` | string | no | length 0..256; pattern `.*` | The content type of the data from the input source. You can use `text/csv;header=present` or `x-application/vnd.amazon+parquet`. The default value is `text/csv;header=present`. |
| `ChannelType` | [AutoMLChannelType](shapes-1.md#automlchanneltype) | no |  | The channel type (optional) is an `enum` string. The default value is `training`. Channels for training and validation must share the same `ContentType` and `TargetAttributeName`. For information on specifying training and validation channel types, see [How to specify training and validation datasets](https://docs.aws.amazon.com/sagemaker/latest/dg/autopilot-datasets-problem-types.html#autopilot-data-sources-training-or-validation). |
| `SampleWeightAttributeName` | string | no | length 1..256; pattern `^[a-zA-Z0-9_-]+$` | If specified, this column name indicates which column of the dataset should be treated as sample weights for use by the objective metric during the training, evaluation, and the selection of the best model. This column is not considered as a predictive feature. For more information on Autopilot metrics, see [Metrics and validation](https://docs.aws.amazon.com/sagemaker/latest/dg/autopilot-metrics-validation.html).<br>Sample weights should be numeric, non-negative, with larger values indicating which rows are more important than others. Data points that have invalid or no weight value are excluded.<br>Support for sample weights is available in [Ensembling](https://docs.aws.amazon.com/sagemaker/latest/APIReference/API_AutoMLAlgorithmConfig.html) mode only. |

### AutoMLComputeConfig

- Kind: structure
- Note:<br>This data type is intended for use exclusively by SageMaker Canvas and cannot be used in other contexts at the moment.<br>Specifies the compute configuration for an AutoML job V2.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `EmrServerlessComputeConfig` | [EmrServerlessComputeConfig](shapes-3.md#emrserverlesscomputeconfig) | no |  | The configuration for using [EMR Serverless](https://docs.aws.amazon.com/emr/latest/EMR-Serverless-UserGuide/emr-serverless.html) to run the AutoML job V2.<br>To allow your AutoML job V2 to automatically initiate a remote job on EMR Serverless when additional compute resources are needed to process large datasets, you need to provide an `EmrServerlessComputeConfig` object, which includes an `ExecutionRoleARN` attribute, to the `AutoMLComputeConfig` of the AutoML job V2 input request.<br>By seamlessly transitioning to EMR Serverless when required, the AutoML job can handle datasets that would otherwise exceed the initially provisioned resources, without any manual intervention from you.<br>EMR Serverless is available for the tabular and time series problem types. We recommend setting up this option for tabular datasets larger than 5 GB and time series datasets larger than 30 GB. |

### AutoMLJobChannel

- Kind: structure
- A channel is a named input source that training algorithms can consume. This channel is used for AutoML jobs V2 (jobs created by calling [CreateAutoMLJobV2](https://docs.aws.amazon.com/sagemaker/latest/APIReference/API_CreateAutoMLJobV2.html)).

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `ChannelType` | [AutoMLChannelType](shapes-1.md#automlchanneltype) | no |  | The type of channel. Defines whether the data are used for training or validation. The default value is `training`. Channels for `training` and `validation` must share the same `ContentType`<br>Note:<br>The type of channel defaults to `training` for the time-series forecasting problem type. |
| `ContentType` | string | no | length 0..256; pattern `.*` | The content type of the data from the input source. The following are the allowed content types for different problems:<br>- For tabular problem types: `text/csv;header=present` or `x-application/vnd.amazon+parquet`. The default value is `text/csv;header=present`.<br>- For image classification: `image/png`, `image/jpeg`, or `image/*`. The default value is `image/*`.<br>- For text classification: `text/csv;header=present` or `x-application/vnd.amazon+parquet`. The default value is `text/csv;header=present`.<br>- For time-series forecasting: `text/csv;header=present` or `x-application/vnd.amazon+parquet`. The default value is `text/csv;header=present`.<br>- For text generation (LLMs fine-tuning): `text/csv;header=present` or `x-application/vnd.amazon+parquet`. The default value is `text/csv;header=present`. |
| `CompressionType` | [CompressionType](shapes-3.md#compressiontype) | no |  | The allowed compression types depend on the input format and problem type. We allow the compression type `Gzip` for `S3Prefix` inputs on tabular data only. For all other inputs, the compression type should be `None`. If no compression type is provided, we default to `None`. |
| `DataSource` | [AutoMLDataSource](shapes-12.md#automldatasource) | no |  | The data source for an AutoML channel (Required). |

### ClusterCapacityRequirements

- Kind: structure
- Defines the instance capacity requirements for an instance group, including configurations for both Spot and On-Demand capacity types.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Spot` | [ClusterSpotOptions](shapes-3.md#clusterspotoptions) | no |  | Configuration options specific to Spot instances. |
| `OnDemand` | [ClusterOnDemandOptions](shapes-3.md#clusterondemandoptions) | no |  | Configuration options specific to On-Demand instances. |

### ClusterDrainPolicy

- Kind: structure
- Specifies how pods are evicted from an instance before it is patched with the `DrainFirst` strategy. By default, evictions respect Kubernetes Pod Disruption Budgets.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `DrainTimeoutInSeconds` | integer | no | range 0..5400 | The maximum time, in seconds, to wait for the pods on an instance to drain. Valid values are from 0 to 5400 (90 minutes). The default is 3600 (1 hour). |
| `OnDrainTimeout` | [ClusterOnDrainTimeout](shapes-3.md#clusterondraintimeout) | no |  | The action to take if the pods on an instance don't drain within `DrainTimeoutInSeconds`. The default is `Skip`.<br>- `Skip`: Doesn't patch the instance. The instance is uncordoned and remains on the previous AMI version. This can leave the instance group partially patched. You can then use UpdateClusterSoftware with the desired ImageReleaseVersion to manually update the remaining instances.<br>- `Force`: Deletes the remaining pods without respecting Pod Disruption Budgets, and then patches the instance. |

### ClusterInstanceTypeDetail

- Kind: structure
- Details about a specific instance type within a flexible instance group, including the count and configuration.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `InstanceType` | [ClusterInstanceType](shapes-2.md#clusterinstancetype) | no |  | The instance type. |
| `CurrentCount` | integer | no | range 0.. | The number of instances of this type currently running in the instance group. |
| `ThreadsPerCore` | integer | no | range 1..2 | The number of threads per CPU core for this instance type. |

### ClusterInterfaceType

- Kind: enum

| Value | Description |
|---|---|
| `efa` |  |
| `efa-only` |  |

### ClusterKubernetesConfig

- Kind: structure
- Kubernetes configuration that specifies labels and taints to be applied to cluster nodes in an instance group.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Labels` | map<string, string> | no | length 0..50 | Key-value pairs of labels to be applied to cluster nodes. |
| `Taints` | list<[ClusterKubernetesTaint](shapes-3.md#clusterkubernetestaint)> | no | length 0..50 | List of taints to be applied to cluster nodes. |

### ClusterKubernetesConfigDetails

- Kind: structure
- Detailed Kubernetes configuration showing both the current and desired state of labels and taints for cluster nodes.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `CurrentLabels` | map<string, string> | no | length 0..50 | The current labels applied to cluster nodes of an instance group. |
| `DesiredLabels` | map<string, string> | no | length 0..50 | The desired labels to be applied to cluster nodes of an instance group. |
| `CurrentTaints` | list<[ClusterKubernetesTaint](shapes-3.md#clusterkubernetestaint)> | no | length 0..50 | The current taints applied to cluster nodes of an instance group. |
| `DesiredTaints` | list<[ClusterKubernetesTaint](shapes-3.md#clusterkubernetestaint)> | no | length 0..50 | The desired taints to be applied to cluster nodes of an instance group. |

### ClusterKubernetesConfigNodeDetails

- Kind: structure
- Node-specific Kubernetes configuration showing both current and desired state of labels and taints for an individual cluster node.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `CurrentLabels` | map<string, string> | no | length 0..50 | The current labels applied to the cluster node. |
| `DesiredLabels` | map<string, string> | no | length 0..50 | The desired labels to be applied to the cluster node. |
| `CurrentTaints` | list<[ClusterKubernetesTaint](shapes-3.md#clusterkubernetestaint)> | no | length 0..50 | The current taints applied to the cluster node. |
| `DesiredTaints` | list<[ClusterKubernetesTaint](shapes-3.md#clusterkubernetestaint)> | no | length 0..50 | The desired taints to be applied to the cluster node. |

### ClusterKubernetesTaint

- Kind: structure
- A Kubernetes taint that can be applied to cluster nodes.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Key` | string | yes | length 1..317; pattern `^([a-z0-9]([-a-z0-9]*[a-z0-9])?(\.[a-z0-9]([-a-z0-9]*[a-z0-9])?)*/)?[A-Za-z0-9]([-A-Za-z0-9_.]*[A-Za-z0-9])?$` | The key of the taint. |
| `Value` | string | no | length 1..63; pattern `^(([A-Za-z0-9][-A-Za-z0-9_.]*)?[A-Za-z0-9])?$` | The value of the taint. |
| `Effect` | [ClusterKubernetesTaintEffect](shapes-3.md#clusterkubernetestainteffect) | yes |  | The effect of the taint. Valid values are `NoSchedule`, `PreferNoSchedule`, and `NoExecute`. |

### ClusterKubernetesTaintEffect

- Kind: enum

| Value | Description |
|---|---|
| `NoSchedule` |  |
| `PreferNoSchedule` |  |
| `NoExecute` |  |

### ClusterLifeCycleConfig

- Kind: structure
- The lifecycle configuration for a SageMaker HyperPod cluster.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `SourceS3Uri` | string | no | length 0..1024; pattern `^(https\|s3)://([^/]+)/?(.*)$` | An Amazon S3 bucket path where your lifecycle scripts are stored.<br>Important:<br>Make sure that the S3 bucket path starts with `s3://sagemaker-`. The [IAM role for SageMaker HyperPod](https://docs.aws.amazon.com/sagemaker/latest/dg/sagemaker-hyperpod-prerequisites.html#sagemaker-hyperpod-prerequisites-iam-role-for-hyperpod) has the managed [`AmazonSageMakerClusterInstanceRolePolicy`](https://docs.aws.amazon.com/sagemaker/latest/dg/security-iam-awsmanpol-cluster.html) attached, which allows access to S3 buckets with the specific prefix `sagemaker-`. |
| `OnCreate` | string | no | length 1..128; pattern `^[\S\s]+$` | The file name of the entrypoint script of lifecycle scripts under `SourceS3Uri`. This entrypoint script runs during cluster creation. |
| `OnInitComplete` | string | no | length 1..128; pattern `^[\S\s]+$` | The file name of the entrypoint script of lifecycle scripts under `SourceS3Uri`. This script runs on the node after the AMI-based initialization is complete. |

### ClusterMetadata

- Kind: structure
- Metadata information about a HyperPod cluster showing information about the cluster level operations, such as creating, updating, and deleting.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `FailureMessage` | string | no |  | An error message describing why the cluster level operation (such as creating, updating, or deleting) failed. |
| `EksRoleAccessEntries` | list<string> | no |  | A list of Amazon EKS IAM role ARNs associated with the cluster. This is created by HyperPod on your behalf and only applies for EKS orchestrated clusters. |
| `SlrAccessEntry` | string | no |  | The Service-Linked Role (SLR) associated with the cluster. This is created by HyperPod on your behalf and only applies for EKS orchestrated clusters. |

### ClusterNetworkInterface

- Kind: structure
- The network interface configuration for a Amazon SageMaker HyperPod cluster instance group.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `InterfaceType` | [ClusterInterfaceType](shapes-3.md#clusterinterfacetype) | no |  | The type of network interface for the instance group. Valid values:<br>- `efa` – An EFA with ENA interface, which provides both the EFA device for low-latency, high-throughput communication and the ENA device for IP networking.<br>- `efa-only` – An EFA-only interface, which provides only the EFA device capabilities without the ENA device for traditional IP networking.<br>For more information, see [Elastic Fabric Adapter](https://docs.aws.amazon.com/AWSEC2/latest/UserGuide/efa.html). |

### ClusterNetworkInterfaceDetails

- Kind: structure
- The network interface configuration details for a Amazon SageMaker HyperPod cluster instance group.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `InterfaceType` | [ClusterInterfaceType](shapes-3.md#clusterinterfacetype) | no |  | The type of network interface for the instance group. Valid values are `efa` and `efa-only`. |

### ClusterNodeProvisioningMode

- Kind: enum

| Value | Description |
|---|---|
| `Continuous` |  |

### ClusterNodeRecovery

- Kind: enum

| Value | Description |
|---|---|
| `Automatic` |  |
| `None` |  |

### ClusterOnDemandOptions

- Kind: structure
- Configuration options specific to On-Demand instances.

(no members)

### ClusterOnDrainTimeout

- Kind: enum
- The action to take if the pods on an instance don't drain within the configured timeout. Valid values are `Skip` and `Force`.

| Value | Description |
|---|---|
| `Force` |  |
| `Skip` |  |

### ClusterOperationScalingConfiguration

- Kind: structure
- A point-in-time snapshot of an instance group's scaling configuration. This structure represents both the original configuration before the operation and the desired configuration requested by the operation.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `CurrentCount` | integer | no | range 0.. | The number of instances that were in the instance group at the time of the operation. |
| `TargetCount` | integer | no | range 0.. | The target number of instances for the instance group. |
| `MinCount` | integer | no | range 0.. | The minimum number of instances that must be available in the instance group of a HyperPod cluster before it transitions to `InService` status. |

### ClusterOperationScalingDetails

- Kind: structure
- The scaling details for a single instance group that is affected by a cluster operation.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `InstanceGroupName` | string | no |  | The name of the instance group being scaled. |
| `Status` | [ClusterOperationStatus](shapes-3.md#clusteroperationstatus) | no |  | The status of the scaling operation for this instance group. Valid values are `InProgress`, `Superseded`, or `Done`. |
| `Original` | [ClusterOperationScalingConfiguration](shapes-3.md#clusteroperationscalingconfiguration) | no |  | The scaling configuration of the instance group before the scaling operation was applied, including its current, target, and minimum instance counts. |
| `Desired` | [ClusterOperationScalingConfiguration](shapes-3.md#clusteroperationscalingconfiguration) | no |  | The desired scaling configuration of the instance group for the scaling operation, including its target and minimum instance counts. |

### ClusterOperationSortBy

- Kind: enum

| Value | Description |
|---|---|
| `CreationTime` |  |

### ClusterOperationStatus

- Kind: enum

| Value | Description |
|---|---|
| `InProgress` |  |
| `Superseded` |  |
| `Done` |  |

### ClusterOperationSummary

- Kind: structure
- A summary of an operation performed on a HyperPod cluster.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `OperationId` | string | no | pattern `^[0-9a-f]{8}-[0-9a-f]{4}-[0-9a-f]{4}-[0-9a-f]{4}-[0-9a-f]{12}$` | The unique identifier (UUID) of the operation. |
| `ClusterArn` | string | no | length 0..256; pattern `^arn:aws[a-z\-]*:sagemaker:[a-z0-9\-]*:[0-9]{12}:cluster/[a-z0-9]{12}$` | The Amazon Resource Name (ARN) of the HyperPod cluster associated with the operation. |
| `Type` | [ClusterOperationType](shapes-3.md#clusteroperationtype) | no |  | The type of the operation. Valid values are `Scaling` or `DeepHealthCheck`. |
| `Status` | [ClusterOperationStatus](shapes-3.md#clusteroperationstatus) | no |  | The current status of the operation. Valid values are `InProgress`, `Superseded`, or `Done`. |
| `CreationTime` | timestamp | no |  | The timestamp when the operation was created. |

### ClusterOperationType

- Kind: enum

| Value | Description |
|---|---|
| `Scaling` |  |
| `DeepHealthCheck` |  |

### ClusterOrchestrator

- Kind: structure
- The type of orchestrator used for the SageMaker HyperPod cluster.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Eks` | [ClusterOrchestratorEksConfig](shapes-3.md#clusterorchestratoreksconfig) | no |  | The Amazon EKS cluster used as the orchestrator for the SageMaker HyperPod cluster. |
| `Slurm` | [ClusterOrchestratorSlurmConfig](shapes-3.md#clusterorchestratorslurmconfig) | no |  | The Slurm orchestrator configuration for the SageMaker HyperPod cluster. |

### ClusterOrchestratorEksConfig

- Kind: structure
- The configuration settings for the Amazon EKS cluster used as the orchestrator for the SageMaker HyperPod cluster.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `ClusterArn` | string | yes | length 20..2048; pattern `^arn:aws[a-z\-]*:eks:[a-z0-9\-]*:[0-9]{12}:cluster\/[0-9A-Za-z][A-Za-z0-9\-_]{0,99}$` | The Amazon Resource Name (ARN) of the Amazon EKS cluster associated with the SageMaker HyperPod cluster. |

### ClusterOrchestratorSlurmConfig

- Kind: structure
- The configuration settings for the Slurm orchestrator used with the SageMaker HyperPod cluster.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `SlurmConfigStrategy` | [ClusterSlurmConfigStrategy](shapes-3.md#clusterslurmconfigstrategy) | no |  | The strategy for managing partitions for the Slurm configuration. Valid values are `Managed`, `Overwrite`, and `Merge`. |
| `AccountingDatabase` | [ClusterAccountingDatabase](shapes-2.md#clusteraccountingdatabase) | no |  | The external database that stores the Slurm accounting data for the cluster, such as job history, associations, and usage. When you omit this field, Slurm accounting uses a database on the cluster's controller node.<br>Note:<br>This field is only supported for clusters using `Continuous` as the `NodeProvisioningMode`. |

### ClusterPatchSchedule

- Kind: structure
- The schedule configuration for automatic patching.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `NextPatchDate` | timestamp | no |  | The date and time of the next scheduled automatic patch. The system sets this automatically when a patch is detected. Use this field to reschedule the patch to a different date. |

### ClusterPatchScheduleDetails

- Kind: structure
- The schedule details for automatic patching, including the next scheduled patch date.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `NextPatchDate` | timestamp | no |  | The date and time of the next scheduled automatic patch. |

### ClusterPatchingStrategy

- Kind: enum
- The strategy for applying automatic patches to instances.<br>- `WhenIdle`: Cordons all instances and patches each instance as it becomes idle (no running jobs). Each instance is uncordoned immediately after patching and becomes available for new jobs. If instances do not become idle, they remain on the previous AMI version. You can then use UpdateClusterSoftware with the desired ImageReleaseVersion to manually update the remaining instances.<br>- `WhenAllIdle`: Cordons all instances and waits for all to become idle before patching. All instances are uncordoned after patching completes. If not all instances become idle, no patching occurs and all instances remain on the previous AMI version.<br>- `DrainFirst`: Designed for workloads that never become idle, such as inference. Cordons instances, evicts the running pods, and then patches each instance in batches. Each instance is uncordoned after patching. Use `DrainPolicy` to control how long to wait for pods to drain and what happens if the drain times out. Requires `MaximumBatchSize` in `DeploymentConfig`. Available only for clusters that use Amazon EKS as the orchestrator.

| Value | Description |
|---|---|
| `WhenIdle` |  |
| `WhenAllIdle` |  |
| `DrainFirst` |  |

### ClusterSlurmConfig

- Kind: structure
- The Slurm configuration for an instance group in a SageMaker HyperPod cluster.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `NodeType` | [ClusterSlurmNodeType](shapes-3.md#clusterslurmnodetype) | yes |  | The type of Slurm node for the instance group. Valid values are `Controller`, `Worker`, and `Login`. |
| `PartitionNames` | list<string> | no | length ..1 | The list of Slurm partition names that the instance group belongs to. |

### ClusterSlurmConfigDetails

- Kind: structure
- The Slurm configuration details for an instance group in a SageMaker HyperPod cluster.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `NodeType` | [ClusterSlurmNodeType](shapes-3.md#clusterslurmnodetype) | yes |  | The type of Slurm node for the instance group. Valid values are `Controller`, `Worker`, and `Login`. |
| `PartitionNames` | list<string> | no | length ..1 | The list of Slurm partition names that the instance group belongs to. |

### ClusterSlurmConfigStrategy

- Kind: enum

| Value | Description |
|---|---|
| `Overwrite` |  |
| `Managed` |  |
| `Merge` |  |

### ClusterSlurmNodeType

- Kind: enum

| Value | Description |
|---|---|
| `Controller` |  |
| `Login` |  |
| `Compute` |  |

### ClusterSortBy

- Kind: enum

| Value | Description |
|---|---|
| `CREATION_TIME` |  |
| `NAME` |  |

### ClusterSpotOptions

- Kind: structure
- Configuration options specific to Spot instances.

(no members)

### ClusterStatus

- Kind: enum

| Value | Description |
|---|---|
| `Creating` |  |
| `Deleting` |  |
| `Failed` |  |
| `InService` |  |
| `RollingBack` |  |
| `SystemUpdating` |  |
| `Updating` |  |

### ClusterSummary

- Kind: structure
- Lists a summary of the properties of a SageMaker HyperPod cluster.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `ClusterArn` | string | yes | length 0..256; pattern `^arn:aws[a-z\-]*:sagemaker:[a-z0-9\-]*:[0-9]{12}:cluster/[a-z0-9]{12}$` | The Amazon Resource Name (ARN) of the SageMaker HyperPod cluster. |
| `ClusterName` | string | yes | length 1..63; pattern `^[a-zA-Z0-9](-*[a-zA-Z0-9])*$` | The name of the SageMaker HyperPod cluster. |
| `CreationTime` | timestamp | yes |  | The time when the SageMaker HyperPod cluster is created. |
| `ClusterStatus` | [ClusterStatus](shapes-3.md#clusterstatus) | yes |  | The status of the SageMaker HyperPod cluster. |
| `TrainingPlanArns` | list<string> | no |  | A list of Amazon Resource Names (ARNs) of the training plans associated with this cluster.<br>For more information about how to reserve GPU capacity for your SageMaker HyperPod clusters using Amazon SageMaker Training Plan, see `[CreateTrainingPlan](https://docs.aws.amazon.com/sagemaker/latest/APIReference/API_CreateTrainingPlan.html)`. |
| `ImageVersionStatus` | [ClusterImageVersionStatus](shapes-2.md#clusterimageversionstatus) | no |  | The aggregate status of the image version across the cluster's instance groups. |

### ClusterTieredStorageConfig

- Kind: structure
- Defines the configuration for managed tier checkpointing in a HyperPod cluster. Managed tier checkpointing uses multiple storage tiers, including cluster CPU memory, to provide faster checkpoint operations and improved fault tolerance for large-scale model training. The system automatically saves checkpoints at high frequency to memory and periodically persists them to durable storage, like Amazon S3.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Mode` | [ClusterConfigMode](shapes-2.md#clusterconfigmode) | yes |  | Specifies whether managed tier checkpointing is enabled or disabled for the HyperPod cluster. When set to `Enable`, the system installs a memory management daemon that provides disaggregated memory as a service for checkpoint storage. When set to `Disable`, the feature is turned off and the memory management daemon is removed from the cluster. |
| `InstanceMemoryAllocationPercentage` | integer | no | range 0..100 | The percentage (int) of cluster memory to allocate for checkpointing. |

### CodeCommitConfig

- Kind: structure
- Contains the name of an existing Amazon Web Services CodeCommit repository to use for a `STANDARD` project.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `RepositoryName` | string | yes | length 1..100; pattern `^[a-zA-Z0-9._\-]+$` | The name of an existing CodeCommit repository in your account. |

### CodeRepository

- Kind: structure
- A Git repository that SageMaker AI automatically displays to users for cloning in the JupyterServer application.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `RepositoryUrl` | string | yes | length 0..1024; pattern `^https://([.\-_a-zA-Z0-9]+/?){3,1016}$` | The URL of the Git repository. |

### CodeRepositorySortBy

- Kind: enum

| Value | Description |
|---|---|
| `Name` |  |
| `CreationTime` |  |
| `LastModifiedTime` |  |

### CodeRepositorySortOrder

- Kind: enum

| Value | Description |
|---|---|
| `Ascending` |  |
| `Descending` |  |

### CognitoConfig

- Kind: structure
- Use this parameter to configure your Amazon Cognito workforce. A single Cognito workforce is created using and corresponds to a single [Amazon Cognito user pool](https://docs.aws.amazon.com/cognito/latest/developerguide/cognito-user-identity-pools.html).

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `UserPool` | string | yes | length 1..55; pattern `^[\w-]+_[0-9a-zA-Z]+$` | A [user pool](https://docs.aws.amazon.com/cognito/latest/developerguide/cognito-user-identity-pools.html) is a user directory in Amazon Cognito. With a user pool, your users can sign in to your web or mobile app through Amazon Cognito. Your users can also sign in through social identity providers like Google, Facebook, Amazon, or Apple, and through SAML identity providers. |
| `ClientId` | string | yes | length 1..1024; pattern `^[ -~]+$` | The client ID for your Amazon Cognito user pool. |

### CognitoMemberDefinition

- Kind: structure
- Identifies a Amazon Cognito user group. A user group can be used in on or more work teams.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `UserPool` | string | yes | length 1..55; pattern `^[\w-]+_[0-9a-zA-Z]+$` | An identifier for a user pool. The user pool must be in the same region as the service that you are calling. |
| `UserGroup` | string | yes | length 1..128; pattern `^[\p{L}\p{M}\p{S}\p{N}\p{P}]+$` | An identifier for a user group. |
| `ClientId` | string | yes | length 1..1024; pattern `^[ -~]+$` | An identifier for an application client. You must create the app client ID using Amazon Cognito. |

### CollectionConfiguration

- Kind: structure
- Configuration information for the Amazon SageMaker Debugger output tensor collections.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `CollectionName` | string | no | length 1..256; pattern `.*` | The name of the tensor collection. The name must be unique relative to other rule configuration names. |
| `CollectionParameters` | map<string, string> | no | length 0..20 | Parameter values for the tensor collection. The allowed parameters are `"name"`, `"include_regex"`, `"reduction_config"`, `"save_config"`, `"tensor_names"`, and `"save_histogram"`. |

### CollectionType

- Kind: enum

| Value | Description |
|---|---|
| `List` |  |
| `Set` |  |
| `Vector` |  |

### CompilationJobStatus

- Kind: enum

| Value | Description |
|---|---|
| `INPROGRESS` |  |
| `COMPLETED` |  |
| `FAILED` |  |
| `STARTING` |  |
| `STOPPING` |  |
| `STOPPED` |  |

### CompleteOnConvergence

- Kind: enum

| Value | Description |
|---|---|
| `Disabled` |  |
| `Enabled` |  |

### CompressionType

- Kind: enum

| Value | Description |
|---|---|
| `None` |  |
| `Gzip` |  |

### ComputeQuotaTarget

- Kind: structure
- The target entity to allocate compute resources to.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `TeamName` | string | yes | pattern `^[a-z0-9]([-a-z0-9]*[a-z0-9]){0,39}?$` | Name of the team to allocate compute resources to. |
| `FairShareWeight` | integer | no | range 0..100 | Assigned entity fair-share weight. Idle compute will be shared across entities based on these assigned weights. This weight is only used when `FairShare` is enabled.<br>A weight of 0 is the lowest priority and 100 is the highest. Weight 0 is the default. |

### ConditionOutcome

- Kind: enum

| Value | Description |
|---|---|
| `True` |  |
| `False` |  |

### ConditionStepMetadata

- Kind: structure
- Metadata for a Condition step.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Outcome` | [ConditionOutcome](shapes-3.md#conditionoutcome) | no |  | The outcome of the Condition step evaluation. |

### ConflictException

- Kind: structure (error, client)
- There was a conflict when you attempted to modify a SageMaker entity such as an `Experiment` or `Artifact`.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Message` | string | no | length 0..1024 |  |

### ContainerConfig

- Kind: structure
- The configuration used to run the application image container.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `ContainerArguments` | list<string> | no | length 0..50 | The arguments for the container when you're running the application. |
| `ContainerEntrypoint` | list<string> | no | length 0..1 | The entrypoint used to run the application in the container. |
| `ContainerEnvironmentVariables` | map<string, string> | no | length 0..25 | The environment variables to set in the container |

### ContainerMode

- Kind: enum

| Value | Description |
|---|---|
| `SingleModel` |  |
| `MultiModel` |  |

### ContentClassifier

- Kind: enum

| Value | Description |
|---|---|
| `FreeOfPersonallyIdentifiableInformation` |  |
| `FreeOfAdultContent` |  |

### ContextSource

- Kind: structure
- A structure describing the source of a context.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `SourceUri` | string | yes | length 1..2048; pattern `.*` | The URI of the source. |
| `SourceType` | string | no | length 0..256 | The type of the source. |
| `SourceId` | string | no | length 0..256 | The ID of the source. |

### ContextSummary

- Kind: structure
- Lists a summary of the properties of a context. A context provides a logical grouping of other entities.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `ContextArn` | string | no | length 0..256; pattern `^arn:aws[a-z\-]*:sagemaker:[a-z0-9\-]*:[0-9]{12}:context/` | The Amazon Resource Name (ARN) of the context. |
| `ContextName` | string | no | length 1..120; pattern `^[a-zA-Z0-9]([-_]*[a-zA-Z0-9]){0,119}$` | The name of the context. |
| `Source` | [ContextSource](shapes-3.md#contextsource) | no |  | The source of the context. |
| `ContextType` | string | no | length 0..256 | The type of the context. |
| `CreationTime` | timestamp | no |  | When the context was created. |
| `LastModifiedTime` | timestamp | no |  | When the context was last modified. |

### ContinuousParameterRangeSpecification

- Kind: structure
- Defines the possible values for a continuous hyperparameter.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `MinValue` | string | yes | length 0..256; pattern `.*` | The minimum floating-point value allowed. |
| `MaxValue` | string | yes | length 0..256; pattern `.*` | The maximum floating-point value allowed. |

### ConvergenceDetected

- Kind: structure
- A flag to indicating that automatic model tuning (AMT) has detected model convergence, defined as a lack of significant improvement (1% or less) against an objective metric.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `CompleteOnConvergence` | [CompleteOnConvergence](shapes-3.md#completeonconvergence) | no |  | A flag to stop a tuning job once AMT has detected that the job has converged. |

### CreateTemplateProvider

- Kind: structure
- Contains configuration details for a template provider. Only one type of template provider can be specified.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `CfnTemplateProvider` | [CfnCreateTemplateProvider](shapes-2.md#cfncreatetemplateprovider) | no |  | The CloudFormation template provider configuration for creating infrastructure resources. |

### CrossAccountFilterOption

- Kind: enum

| Value | Description |
|---|---|
| `SameAccount` |  |
| `CrossAccount` |  |

### CrossRegionTrafficConfig

- Kind: structure
- The cross-Region traffic cap for an endpoint. The cap limits the requests per second that the endpoint accepts from inference routers in other Amazon Web Services Regions. The cap is `MaxCrossRegionPercentPerEndpoint` percent of `MaxInvocationsPerSecondPerInstance` multiplied by the number of `InService` instances, rounded up. All production variants and inference components of the endpoint share it. Requests that you send to the endpoint directly aren't counted. A request over the cap fails with a `ThrottlingException`.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `MaxInvocationsPerSecondPerInstance` | integer | yes | range 1..10000 | The number of invocations per second that you expect one `InService` instance to serve. One value applies to every production variant, whatever its instance type. |
| `MaxCrossRegionPercentPerEndpoint` | integer | yes | range 1..100 | The percentage of the endpoint's capacity that requests from inference routers in other Amazon Web Services Regions can use. |

### CustomImage

- Kind: structure
- A custom SageMaker AI image. For more information, see [Bring your own SageMaker AI image](https://docs.aws.amazon.com/sagemaker/latest/dg/studio-byoi.html).

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `ImageName` | string | yes | length 1..63; pattern `^[a-zA-Z0-9]([-.]?[a-zA-Z0-9]){0,62}$` | The name of the CustomImage. Must be unique to your account. |
| `ImageVersionNumber` | integer | no | range 0.. | The version number of the CustomImage. |
| `AppImageConfigName` | string | yes | length 0..63; pattern `^[a-zA-Z0-9](-*[a-zA-Z0-9]){0,62}$` | The name of the AppImageConfig. |

### CustomPosixUserConfig

- Kind: structure
- Details about the POSIX identity that is used for file system operations.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Uid` | long | yes | range 10000..4000000 | The POSIX user ID. |
| `Gid` | long | yes | range 1001..4000000 | The POSIX group ID. |

### CustomizationTechnique

- Kind: enum

| Value | Description |
|---|---|
| `SFT` |  |
| `DPO` |  |
| `RLVR` |  |
| `RLAIF` |  |

### DataCaptureConfig

- Kind: structure
- Configuration to control how SageMaker AI captures inference data.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `EnableCapture` | boolean | no |  | Whether data capture should be enabled or disabled (defaults to enabled). |
| `InitialSamplingPercentage` | integer | yes | range 0..100 | The percentage of requests SageMaker AI will capture. A lower value is recommended for Endpoints with high traffic. |
| `DestinationS3Uri` | string | yes | length 0..512; pattern `^(https\|s3)://([^/])/?(.*)$` | The Amazon S3 location used to capture the data. |
| `KmsKeyId` | string | no | length 0..2048; pattern `^[a-zA-Z0-9:/_-]*$` | The Amazon Resource Name (ARN) of an Key Management Service key that SageMaker AI uses to encrypt the captured data at rest using Amazon S3 server-side encryption.<br>The KmsKeyId can be any of the following formats:<br>- Key ID: `1234abcd-12ab-34cd-56ef-1234567890ab`<br>- Key ARN: `arn:aws:kms:us-west-2:111122223333:key/1234abcd-12ab-34cd-56ef-1234567890ab`<br>- Alias name: `alias/ExampleAlias`<br>- Alias name ARN: `arn:aws:kms:us-west-2:111122223333:alias/ExampleAlias` |
| `CaptureOptions` | list<[CaptureOption](shapes-2.md#captureoption)> | yes | length 1..32 | Specifies data Model Monitor will capture. You can configure whether to collect only input, only output, or both |
| `CaptureContentTypeHeader` | [CaptureContentTypeHeader](shapes-2.md#capturecontenttypeheader) | no |  | Configuration specifying how to treat different headers. If no headers are specified SageMaker AI will by default base64 encode when capturing the data. |

### DataCaptureConfigSummary

- Kind: structure
- The currently active data capture configuration used by your Endpoint.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `EnableCapture` | boolean | yes |  | Whether data capture is enabled or disabled. |
| `CaptureStatus` | [CaptureStatus](shapes-2.md#capturestatus) | yes |  | Whether data capture is currently functional. |
| `CurrentSamplingPercentage` | integer | yes | range 0..100 | The percentage of requests being captured by your Endpoint. |
| `DestinationS3Uri` | string | yes | length 0..512; pattern `^(https\|s3)://([^/])/?(.*)$` | The Amazon S3 location being used to capture the data. |
| `KmsKeyId` | string | yes | length 0..2048; pattern `^[a-zA-Z0-9:/_-]*$` | The KMS key being used to encrypt the data in Amazon S3. |

### DataCatalogConfig

- Kind: structure
- The meta data of the Glue table which serves as data catalog for the `OfflineStore`.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `TableName` | string | yes | length 1..255; pattern `^[\u0020-\uD7FF\uE000-\uFFFD\uD800\uDC00-\uDBFF\uDFFF\t]*$` | The name of the Glue table. |
| `Catalog` | string | yes | length 1..255; pattern `^[\u0020-\uD7FF\uE000-\uFFFD\uD800\uDC00-\uDBFF\uDFFF\t]*$` | The name of the Glue table catalog. |
| `Database` | string | yes | length 1..255; pattern `^[\u0020-\uD7FF\uE000-\uFFFD\uD800\uDC00-\uDBFF\uDFFF\t]*$` | The name of the Glue table database. |

### DataDistributionType

- Kind: enum

| Value | Description |
|---|---|
| `FullyReplicated` |  |
| `ShardedByS3Key` |  |

### DataQualityAppSpecification

- Kind: structure
- Information about the container that a data quality monitoring job runs.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `ImageUri` | string | yes | length 0..255; pattern `.*` | The container image that the data quality monitoring job runs. |
| `ContainerEntrypoint` | list<string> | no | length 1..100 | The entrypoint for a container used to run a monitoring job. |
| `ContainerArguments` | list<string> | no | length 1..50 | The arguments to send to the container that the monitoring job runs. |
| `RecordPreprocessorSourceUri` | string | no | length 0..1024; pattern `^(https\|s3)://([^/]+)/?(.*)$` | An Amazon S3 URI to a script that is called per row prior to running analysis. It can base64 decode the payload and convert it into a flattened JSON so that the built-in container can use the converted data. Applicable only for the built-in (first party) containers. |
| `PostAnalyticsProcessorSourceUri` | string | no | length 0..1024; pattern `^(https\|s3)://([^/]+)/?(.*)$` | An Amazon S3 URI to a script that is called after analysis has been performed. Applicable only for the built-in (first party) containers. |
| `Environment` | map<string, string> | no | length 0..50 | Sets the environment variables in the container that the monitoring job runs. |

### DataSourceName

- Kind: enum

| Value | Description |
|---|---|
| `SalesforceGenie` |  |
| `Snowflake` |  |

### DatabaseConfigurationMetadata

- Kind: structure
- Metadata information about a change to the external Slurm accounting database of a HyperPod cluster.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `RollbackStatus` | [DatabaseConfigurationRollbackStatus](shapes-3.md#databaseconfigurationrollbackstatus) | no |  | Whether HyperPod restored the previous accounting database configuration after the change failed. Valid values:<br>- `NotApplicable`: The change failed before HyperPod modified the cluster, for example because the database could not be reached or rejected the credentials, so there was nothing to restore.<br>- `Reverted`: The change failed after it was applied, and HyperPod restored the previous configuration. The cluster continues to use the previous accounting database.<br>- `RevertFailed`: The change failed and HyperPod could not restore the previous configuration, so Slurm accounting on the cluster might not be working.<br>This field is omitted when the change succeeds. |
| `Advisory` | string | no |  | Additional information about a change that succeeded, such as an action to take on the cluster. |
| `FailureMessage` | string | no |  | An error message describing why the accounting database change failed, and how to resolve it. |

### DatabaseConfigurationRollbackStatus

- Kind: enum

| Value | Description |
|---|---|
| `NotApplicable` |  |
| `Reverted` |  |
| `RevertFailed` |  |

### DatasetSource

- Kind: structure
- Specifies a dataset source for a channel.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `DatasetArn` | string | yes | length 0..2048; pattern `^(arn:[a-z0-9-\.]{1,63}:sagemaker:\w+(?:-\w+)+:(\d{12}\|aws):hub-content\/)[a-zA-Z0-9](-*[a-zA-Z0-9]){0,62}\/DataSet\/[a-zA-Z0-9](-*[a-zA-Z0-9]){0,63}(\/\d{1,4}.\d{1,4}.\d{1,4})?$` | The Amazon Resource Name (ARN) of the dataset resource. |

### DebugHookConfig

- Kind: structure
- Configuration information for the Amazon SageMaker Debugger hook parameters, metric and tensor collections, and storage paths. To learn more about how to configure the `DebugHookConfig` parameter, see [Use the SageMaker and Debugger Configuration API Operations to Create, Update, and Debug Your Training Job](https://docs.aws.amazon.com/sagemaker/latest/dg/debugger-createtrainingjob-api.html).

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `LocalPath` | string | no | length 0..4096; pattern `.*` | Path to local storage location for metrics and tensors. Defaults to `/opt/ml/output/tensors/`. |
| `S3OutputPath` | string | yes | length 0..1024; pattern `^(https\|s3)://([^/]+)/?(.*)$` | Path to Amazon S3 storage location for metrics and tensors. |
| `HookParameters` | map<string, string> | no | length 0..20 | Configuration information for the Amazon SageMaker Debugger hook parameters. |
| `CollectionConfigurations` | list<[CollectionConfiguration](shapes-3.md#collectionconfiguration)> | no | length 0..20 | Configuration information for Amazon SageMaker Debugger tensor collections. To learn more about how to configure the `CollectionConfiguration` parameter, see [Use the SageMaker and Debugger Configuration API Operations to Create, Update, and Debug Your Training Job](https://docs.aws.amazon.com/sagemaker/latest/dg/debugger-createtrainingjob-api.html). |

### DeepHealthCheckType

- Kind: enum

| Value | Description |
|---|---|
| `InstanceStress` |  |
| `InstanceConnectivity` |  |
| `MultiNodeTrainingValidation` |  |

### DefaultEbsStorageSettings

- Kind: structure
- A collection of default EBS storage settings that apply to spaces created within a domain or user profile.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `DefaultEbsVolumeSizeInGb` | integer | yes | range 5..16384 | The default size of the EBS storage volume for a space. |
| `MaximumEbsVolumeSizeInGb` | integer | yes | range 5..16384 | The maximum size of the EBS storage volume for a space. |

### DefaultSpaceStorageSettings

- Kind: structure
- The default storage settings for a space.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `DefaultEbsStorageSettings` | [DefaultEbsStorageSettings](shapes-3.md#defaultebsstoragesettings) | no |  | The default EBS storage settings for a space. |

### DeployedImage

- Kind: structure
- Gets the Amazon EC2 Container Registry path of the docker image of the model that is hosted in this [ProductionVariant](https://docs.aws.amazon.com/sagemaker/latest/APIReference/API_ProductionVariant.html).<br>If you used the `registry/repository[:tag]` form to specify the image path of the primary container when you created the model hosted in this `ProductionVariant`, the path resolves to a path of the form `registry/repository[@digest]`. A digest is a hash value that identifies a specific version of an image. For information about Amazon ECR paths, see [Pulling an Image](https://docs.aws.amazon.com/AmazonECR/latest/userguide/docker-pull-ecr-image.html) in the Amazon ECR User Guide.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `SpecifiedImage` | string | no | length 0..255; pattern `^[\S]+$` | The image path you specified when you created the model. |
| `ResolvedImage` | string | no | length 0..255; pattern `^[\S]+$` | The specific digest path of the image hosted in this `ProductionVariant`. |
| `ResolutionTime` | timestamp | no |  | The date and time when the image path for the model resolved to the `ResolvedImage` |

### DerivedInformation

- Kind: structure
- Information that SageMaker Neo automatically derived about the model.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `DerivedDataInputConfig` | string | no | length 1..16384; pattern `^[\S\s]+$` | The data input configuration that SageMaker Neo automatically derived for the model. When SageMaker Neo derives this information, you don't need to specify the data input configuration when you create a compilation job. |

### DetailedAlgorithmStatus

- Kind: enum

| Value | Description |
|---|---|
| `NotStarted` |  |
| `InProgress` |  |
| `Completed` |  |
| `Failed` |  |

### DetailedModelPackageStatus

- Kind: enum

| Value | Description |
|---|---|
| `NotStarted` |  |
| `InProgress` |  |
| `Completed` |  |
| `Failed` |  |

### Device

- Kind: structure
- Information of a particular device.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `DeviceName` | string | yes | length 1..63; pattern `^[a-zA-Z0-9](-*[a-zA-Z0-9]){0,62}$` | The name of the device. |
| `Description` | string | no | length 1..40; pattern `^[-a-zA-Z0-9_.,;:! ]*$` | Description of the device. |
| `IotThingName` | string | no | length 0..128; pattern `^[a-zA-Z0-9:_-]+$` | Amazon Web Services Internet of Things (IoT) object name. |

### DeviceDeploymentStatus

- Kind: enum

| Value | Description |
|---|---|
| `READYTODEPLOY` |  |
| `INPROGRESS` |  |
| `DEPLOYED` |  |
| `FAILED` |  |
| `STOPPING` |  |
| `STOPPED` |  |

### DeviceDeploymentSummary

- Kind: structure
- Contains information summarizing device details and deployment status.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `EdgeDeploymentPlanArn` | string | yes | length 20..2048; pattern `^arn:aws[a-z\-]*:sagemaker:[a-z\-]*:\d{12}:edge-deployment/?[a-zA-Z_0-9+=,.@\-_/]+$` | The ARN of the edge deployment plan. |
| `EdgeDeploymentPlanName` | string | yes | length 1..63; pattern `^[a-zA-Z0-9](-*[a-zA-Z0-9]){0,62}$` | The name of the edge deployment plan. |
| `StageName` | string | yes | length 1..63; pattern `^[a-zA-Z0-9](-*[a-zA-Z0-9]){0,62}$` | The name of the stage in the edge deployment plan. |
| `DeployedStageName` | string | no | length 1..63; pattern `^[a-zA-Z0-9](-*[a-zA-Z0-9]){0,62}$` | The name of the deployed stage. |
| `DeviceFleetName` | string | no | length 1..63; pattern `^[a-zA-Z0-9](-*[a-zA-Z0-9]){0,62}$` | The name of the fleet to which the device belongs to. |
| `DeviceName` | string | yes | length 1..63; pattern `^[a-zA-Z0-9](-*[a-zA-Z0-9]){0,62}$` | The name of the device. |
| `DeviceArn` | string | yes | length 20..2048; pattern `^arn:aws[a-z\-]*:[a-z\-]*:[a-z\-]*:\d{12}:[a-z\-]*/?[a-zA-Z_0-9+=,.@\-_/]+$` | The ARN of the device. |
| `DeviceDeploymentStatus` | [DeviceDeploymentStatus](shapes-3.md#devicedeploymentstatus) | no |  | The deployment status of the device. |
| `DeviceDeploymentStatusMessage` | string | no |  | The detailed error message for the deployoment status result. |
| `Description` | string | no | length 1..40; pattern `^[-a-zA-Z0-9_.,;:! ]*$` | The description of the device. |
| `DeploymentStartTime` | timestamp | no |  | The time when the deployment on the device started. |

### DeviceFleetSummary

- Kind: structure
- Summary of the device fleet.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `DeviceFleetArn` | string | yes | pattern `^arn:aws[a-z\-]*:iam::\d{12}:device-fleet/?[a-zA-Z_0-9+=,.@\-_/]+$` | Amazon Resource Name (ARN) of the device fleet. |
| `DeviceFleetName` | string | yes | length 1..63; pattern `^[a-zA-Z0-9](-*[a-zA-Z0-9]){0,62}$` | Name of the device fleet. |
| `CreationTime` | timestamp | no |  | Timestamp of when the device fleet was created. |
| `LastModifiedTime` | timestamp | no |  | Timestamp of when the device fleet was last updated. |

### DeviceSelectionConfig

- Kind: structure
- Contains information about the configurations of selected devices.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `DeviceSubsetType` | [DeviceSubsetType](shapes-3.md#devicesubsettype) | yes |  | Type of device subsets to deploy to the current stage. |
| `Percentage` | integer | no | range ..100 | Percentage of devices in the fleet to deploy to the current stage. |
| `DeviceNames` | list<string> | no |  | List of devices chosen to deploy. |
| `DeviceNameContains` | string | no | length 1..63; pattern `^[a-zA-Z0-9](-*[a-zA-Z0-9]){0,62}$` | A filter to select devices with names containing this name. |

### DeviceStats

- Kind: structure
- Status of devices.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `ConnectedDeviceCount` | long | yes |  | The number of devices connected with a heartbeat. |
| `RegisteredDeviceCount` | long | yes |  | The number of registered devices. |

### DeviceSubsetType

- Kind: enum

| Value | Description |
|---|---|
| `PERCENTAGE` |  |
| `SELECTION` |  |
| `NAMECONTAINS` |  |

### DeviceSummary

- Kind: structure
- Summary of the device.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `DeviceName` | string | yes | length 1..63; pattern `^[a-zA-Z0-9](-*[a-zA-Z0-9]){0,62}$` | The unique identifier of the device. |
| `DeviceArn` | string | yes | length 20..2048; pattern `^arn:aws[a-z\-]*:[a-z\-]*:[a-z\-]*:\d{12}:[a-z\-]*/?[a-zA-Z_0-9+=,.@\-_/]+$` | Amazon Resource Name (ARN) of the device. |
| `Description` | string | no | length 1..40; pattern `^[-a-zA-Z0-9_.,;:! ]*$` | A description of the device. |
| `DeviceFleetName` | string | no | length 1..63; pattern `^[a-zA-Z0-9](-*[a-zA-Z0-9]){0,62}$` | The name of the fleet the device belongs to. |
| `IotThingName` | string | no | length 0..128; pattern `^[a-zA-Z0-9:_-]+$` | The Amazon Web Services Internet of Things (IoT) object thing name associated with the device.. |
| `RegistrationTime` | timestamp | no |  | The timestamp of the last registration or de-reregistration. |
| `LatestHeartbeat` | timestamp | no |  | The last heartbeat received from the device. |
| `Models` | list<[EdgeModelSummary](shapes-3.md#edgemodelsummary)> | no |  | Models on the device. |
| `AgentVersion` | string | no | length 1..30; pattern `^[a-zA-Z0-9\ \_\.]+$` | Edge Manager agent version. |

### DirectInternetAccess

- Kind: enum

| Value | Description |
|---|---|
| `Enabled` |  |
| `Disabled` |  |

### Direction

- Kind: enum

| Value | Description |
|---|---|
| `Both` |  |
| `Ascendants` |  |
| `Descendants` |  |

### DomainDetails

- Kind: structure
- The domain's details.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `DomainArn` | string | no | length 0..256; pattern `^arn:aws[a-z\-]*:sagemaker:[a-z0-9\-]*:[0-9]{12}:domain/` | The domain's Amazon Resource Name (ARN). |
| `DomainId` | string | no | length 0..63; pattern `^d-(-*[a-z0-9]){1,61}$` | The domain ID. |
| `DomainName` | string | no | length 0..63; pattern `^[a-zA-Z0-9](-*[a-zA-Z0-9]){0,62}$` | The domain name. |
| `Status` | [DomainStatus](shapes-3.md#domainstatus) | no |  | The status. |
| `CreationTime` | timestamp | no |  | The creation time. |
| `LastModifiedTime` | timestamp | no |  | The last modified time. |
| `Url` | string | no | length 0..1024 | The domain's URL. |

### DomainStatus

- Kind: enum

| Value | Description |
|---|---|
| `Deleting` |  |
| `Failed` |  |
| `InService` |  |
| `Pending` |  |
| `Updating` |  |
| `Update_Failed` |  |
| `Delete_Failed` |  |

### EFSFileSystem

- Kind: structure
- A file system, created by you in Amazon EFS, that you assign to a user profile or space for an Amazon SageMaker AI Domain. Permitted users can access this file system in Amazon SageMaker AI Studio.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `FileSystemId` | string | yes | length 11..21; pattern `^(fs-[0-9a-f]{8,})$` | The ID of your Amazon EFS file system. |

### EFSFileSystemConfig

- Kind: structure
- The settings for assigning a custom Amazon EFS file system to a user profile or space for an Amazon SageMaker AI Domain.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `FileSystemId` | string | yes | length 11..21; pattern `^(fs-[0-9a-f]{8,})$` | The ID of your Amazon EFS file system. |
| `FileSystemPath` | string | no | length 1..256; pattern `^\/\S*$` | The path to the file system directory that is accessible in Amazon SageMaker AI Studio. Permitted users can access only this directory and below. |

### EMRServerlessStepMetadata

- Kind: structure
- The configurations and outcomes of an Amazon EMR Serverless step execution.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `ApplicationId` | string | no | length 1..64; pattern `[0-9a-z]+` | The identifier of the Amazon EMR Serverless application. |
| `JobRunId` | string | no | length 1..64; pattern `[0-9a-z]+` | The identifier of the Amazon EMR Serverless job run. |
| `JobRunName` | string | no | length 0..256 | The name of the Amazon EMR Serverless job run. |
| `LogFilePath` | string | no | length 0..1024 | The path to the log file for the Amazon EMR Serverless job run. |

### EMRStepMetadata

- Kind: structure
- The configurations and outcomes of an Amazon EMR step execution.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `ClusterId` | string | no | length 0..256 | The identifier of the EMR cluster. |
| `StepId` | string | no | length 0..256 | The identifier of the EMR cluster step. |
| `StepName` | string | no | length 0..256 | The name of the EMR cluster step. |
| `LogFilePath` | string | no | length 0..1024 | The path to the log file where the cluster step's failure root cause is recorded. |

### EbsStorageSettings

- Kind: structure
- A collection of EBS storage settings that apply to both private and shared spaces.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `EbsVolumeSizeInGb` | integer | yes | range 5..16384 | The size of an EBS storage volume for a space. |

### Ec2CapacityReservation

- Kind: structure
- The EC2 capacity reservations that are shared to an ML capacity reservation.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Ec2CapacityReservationId` | string | no |  | The unique identifier for an EC2 capacity reservation that's part of the ML capacity reservation. |
| `TotalInstanceCount` | integer | no | range 0.. | The number of instances that you allocated to the EC2 capacity reservation. |
| `AvailableInstanceCount` | integer | no | range 0.. | The number of instances that are currently available in the EC2 capacity reservation. |
| `UsedByCurrentEndpoint` | integer | no | range 0.. | The number of instances from the EC2 capacity reservation that are being used by the endpoint. |

### Edge

- Kind: structure
- A directed edge connecting two lineage entities.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `SourceArn` | string | no | length 0..256; pattern `^arn:aws[a-z\-]*:sagemaker:[a-z0-9\-]*:[0-9]{12}:(experiment\|experiment-trial-component\|artifact\|action\|context)/` | The Amazon Resource Name (ARN) of the source lineage entity of the directed edge. |
| `DestinationArn` | string | no | length 0..256; pattern `^arn:aws[a-z\-]*:sagemaker:[a-z0-9\-]*:[0-9]{12}:(experiment\|experiment-trial-component\|artifact\|action\|context)/` | The Amazon Resource Name (ARN) of the destination lineage entity of the directed edge. |
| `AssociationType` | [AssociationEdgeType](shapes-1.md#associationedgetype) | no |  | The type of the Association(Edge) between the source and destination. For example `ContributedTo`, `Produced`, or `DerivedFrom`. |

### EdgeDeploymentModelConfig

- Kind: structure
- Contains information about the configuration of a model in a deployment.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `ModelHandle` | string | yes | length 1..63; pattern `^[a-zA-Z0-9](-*[a-zA-Z0-9]){0,62}$` | The name the device application uses to reference this model. |
| `EdgePackagingJobName` | string | yes | length 1..63; pattern `^[a-zA-Z0-9](-*[a-zA-Z0-9]){0,62}$` | The edge packaging job associated with this deployment. |

### EdgeDeploymentPlanSummary

- Kind: structure
- Contains information summarizing an edge deployment plan.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `EdgeDeploymentPlanArn` | string | yes | length 20..2048; pattern `^arn:aws[a-z\-]*:sagemaker:[a-z\-]*:\d{12}:edge-deployment/?[a-zA-Z_0-9+=,.@\-_/]+$` | The ARN of the edge deployment plan. |
| `EdgeDeploymentPlanName` | string | yes | length 1..63; pattern `^[a-zA-Z0-9](-*[a-zA-Z0-9]){0,62}$` | The name of the edge deployment plan. |
| `DeviceFleetName` | string | yes | length 1..63; pattern `^[a-zA-Z0-9](-*[a-zA-Z0-9]){0,62}$` | The name of the device fleet used for the deployment. |
| `EdgeDeploymentSuccess` | integer | yes |  | The number of edge devices with the successful deployment. |
| `EdgeDeploymentPending` | integer | yes |  | The number of edge devices yet to pick up the deployment, or in progress. |
| `EdgeDeploymentFailed` | integer | yes |  | The number of edge devices that failed the deployment. |
| `CreationTime` | timestamp | no |  | The time when the edge deployment plan was created. |
| `LastModifiedTime` | timestamp | no |  | The time when the edge deployment plan was last updated. |

### EdgeModel

- Kind: structure
- The model on the edge device.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `ModelName` | string | yes | length 1..63; pattern `^[a-zA-Z0-9](-*[a-zA-Z0-9]){0,62}$` | The name of the model. |
| `ModelVersion` | string | yes | length 1..30; pattern `^[a-zA-Z0-9\ \_\.]+$` | The model version. |
| `LatestSampleTime` | timestamp | no |  | The timestamp of the last data sample taken. |
| `LatestInference` | timestamp | no |  | The timestamp of the last inference that was made. |

### EdgeModelStat

- Kind: structure
- Status of edge devices with this model.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `ModelName` | string | yes | length 1..63; pattern `^[a-zA-Z0-9](-*[a-zA-Z0-9]){0,62}$` | The name of the model. |
| `ModelVersion` | string | yes | length 1..30; pattern `^[a-zA-Z0-9\ \_\.]+$` | The model version. |
| `OfflineDeviceCount` | long | yes |  | The number of devices that have this model version and do not have a heart beat. |
| `ConnectedDeviceCount` | long | yes |  | The number of devices that have this model version and have a heart beat. |
| `ActiveDeviceCount` | long | yes |  | The number of devices that have this model version, a heart beat, and are currently running. |
| `SamplingDeviceCount` | long | yes |  | The number of devices with this model version and are producing sample data. |

### EdgeModelSummary

- Kind: structure
- Summary of model on edge device.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `ModelName` | string | yes | length 1..63; pattern `^[a-zA-Z0-9](-*[a-zA-Z0-9]){0,62}$` | The name of the model. |
| `ModelVersion` | string | yes | length 1..30; pattern `^[a-zA-Z0-9\ \_\.]+$` | The version model. |

### EdgeOutputConfig

- Kind: structure
- The output configuration.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `S3OutputLocation` | string | yes | length 0..1024; pattern `^(https\|s3)://([^/]+)/?(.*)$` | The Amazon Simple Storage (S3) bucker URI. |
| `KmsKeyId` | string | no | length 0..2048; pattern `^[a-zA-Z0-9:/_-]*$` | The Amazon Web Services Key Management Service (Amazon Web Services KMS) key that Amazon SageMaker uses to encrypt data on the storage volume after compilation job. If you don't provide a KMS key ID, Amazon SageMaker uses the default KMS key for Amazon S3 for your role's account. |
| `PresetDeploymentType` | [EdgePresetDeploymentType](shapes-3.md#edgepresetdeploymenttype) | no |  | The deployment type SageMaker Edge Manager will create. Currently only supports Amazon Web Services IoT Greengrass Version 2 components. |
| `PresetDeploymentConfig` | string | no |  | The configuration used to create deployment artifacts. Specify configuration options with a JSON string. The available configuration options for each type are:<br>- `ComponentName` (optional) - Name of the GreenGrass V2 component. If not specified, the default name generated consists of "SagemakerEdgeManager" and the name of your SageMaker Edge Manager packaging job.<br>- `ComponentDescription` (optional) - Description of the component.<br>- `ComponentVersion` (optional) - The version of the component.<br>Note:<br>Amazon Web Services IoT Greengrass uses semantic versions for components. Semantic versions follow a major.minor.patch number system. For example, version 1.0.0 represents the first major release for a component. For more information, see the [semantic version specification](https://semver.org/).<br>- `PlatformOS` (optional) - The name of the operating system for the platform. Supported platforms include Windows and Linux.<br>- `PlatformArchitecture` (optional) - The processor architecture for the platform.<br>Supported architectures Windows include: Windows32_x86, Windows64_x64.<br>Supported architectures for Linux include: Linux x86_64, Linux ARMV8. |

### EdgePackagingJobStatus

- Kind: enum

| Value | Description |
|---|---|
| `STARTING` |  |
| `INPROGRESS` |  |
| `COMPLETED` |  |
| `FAILED` |  |
| `STOPPING` |  |
| `STOPPED` |  |

### EdgePackagingJobSummary

- Kind: structure
- Summary of edge packaging job.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `EdgePackagingJobArn` | string | yes | length 20..2048; pattern `^arn:aws[a-z\-]*:sagemaker:[a-z\-]*:\d{12}:edge-packaging-job/?[a-zA-Z_0-9+=,.@\-_/]+$` | The Amazon Resource Name (ARN) of the edge packaging job. |
| `EdgePackagingJobName` | string | yes | length 1..63; pattern `^[a-zA-Z0-9](-*[a-zA-Z0-9]){0,62}$` | The name of the edge packaging job. |
| `EdgePackagingJobStatus` | [EdgePackagingJobStatus](shapes-3.md#edgepackagingjobstatus) | yes |  | The status of the edge packaging job. |
| `CompilationJobName` | string | no | length 1..63; pattern `^[a-zA-Z0-9](-*[a-zA-Z0-9]){0,62}$` | The name of the SageMaker Neo compilation job. |
| `ModelName` | string | no | length 1..63; pattern `^[a-zA-Z0-9](-*[a-zA-Z0-9]){0,62}$` | The name of the model. |
| `ModelVersion` | string | no | length 1..30; pattern `^[a-zA-Z0-9\ \_\.]+$` | The version of the model. |
| `CreationTime` | timestamp | no |  | The timestamp of when the job was created. |
| `LastModifiedTime` | timestamp | no |  | The timestamp of when the edge packaging job was last updated. |

### EdgePresetDeploymentOutput

- Kind: structure
- The output of a SageMaker Edge Manager deployable resource.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Type` | [EdgePresetDeploymentType](shapes-3.md#edgepresetdeploymenttype) | yes |  | The deployment type created by SageMaker Edge Manager. Currently only supports Amazon Web Services IoT Greengrass Version 2 components. |
| `Artifact` | string | no | length 20..2048 | The Amazon Resource Name (ARN) of the generated deployable resource. |
| `Status` | [EdgePresetDeploymentStatus](shapes-3.md#edgepresetdeploymentstatus) | no |  | The status of the deployable resource. |
| `StatusMessage` | string | no |  | Returns a message describing the status of the deployed resource. |

### EdgePresetDeploymentStatus

- Kind: enum

| Value | Description |
|---|---|
| `COMPLETED` |  |
| `FAILED` |  |

### EdgePresetDeploymentType

- Kind: enum

| Value | Description |
|---|---|
| `GreengrassV2Component` |  |

### EmrServerlessComputeConfig

- Kind: structure
- Note:<br>This data type is intended for use exclusively by SageMaker Canvas and cannot be used in other contexts at the moment.<br>Specifies the compute configuration for the EMR Serverless job.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `ExecutionRoleARN` | string | yes | length 20..2048; pattern `^arn:aws[a-z\-]*:iam::\d{12}:role/?[a-zA-Z_0-9+=,.@\-_/]+$` | The ARN of the IAM role granting the AutoML job V2 the necessary permissions access policies to list, connect to, or manage EMR Serverless jobs. For detailed information about the required permissions of this role, see "How to configure AutoML to initiate a remote job on EMR Serverless for large datasets" in [Create a regression or classification job for tabular data using the AutoML API](https://docs.aws.amazon.com/sagemaker/latest/dg/autopilot-automate-model-development-create-experiment.html) or [Create an AutoML job for time-series forecasting using the API](https://docs.aws.amazon.com/sagemaker/latest/dg/autopilot-create-experiment-timeseries-forecasting.html#timeseries-forecasting-api-optional-params). |

### EmrSettings

- Kind: structure
- The configuration parameters that specify the IAM roles assumed by the execution role of SageMaker (assumable roles) and the cluster instances or job execution environments (execution roles or runtime roles) to manage and access resources required for running Amazon EMR clusters or Amazon EMR Serverless applications.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `AssumableRoleArns` | list<string> | no | length 0..5 | An array of Amazon Resource Names (ARNs) of the IAM roles that the execution role of SageMaker can assume for performing operations or tasks related to Amazon EMR clusters or Amazon EMR Serverless applications. These roles define the permissions and access policies required when performing Amazon EMR-related operations, such as listing, connecting to, or terminating Amazon EMR clusters or Amazon EMR Serverless applications. They are typically used in cross-account access scenarios, where the Amazon EMR resources (clusters or serverless applications) are located in a different Amazon Web Services account than the SageMaker domain. |
| `ExecutionRoleArns` | list<string> | no | length 0..5 | An array of Amazon Resource Names (ARNs) of the IAM roles used by the Amazon EMR cluster instances or job execution environments to access other Amazon Web Services services and resources needed during the runtime of your Amazon EMR or Amazon EMR Serverless workloads, such as Amazon S3 for data access, Amazon CloudWatch for logging, or other Amazon Web Services services based on the particular workload requirements. |

### EnabledOrDisabled

- Kind: enum

| Value | Description |
|---|---|
| `Enabled` |  |
| `Disabled` |  |

### EndpointConfigSortKey

- Kind: enum

| Value | Description |
|---|---|
| `Name` |  |
| `CreationTime` |  |

### EndpointConfigStepMetadata

- Kind: structure
- Metadata for an endpoint configuration step.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Arn` | string | no | length 20..2048; pattern `^arn:aws[a-z\-]*:sagemaker:[a-z0-9\-]*:[0-9]{12}:endpoint-config/` | The Amazon Resource Name (ARN) of the endpoint configuration used in the step. |

### EndpointConfigSummary

- Kind: structure
- Provides summary information for an endpoint configuration.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `EndpointConfigName` | string | yes | length 0..63; pattern `^[a-zA-Z0-9](-*[a-zA-Z0-9]){0,62}$` | The name of the endpoint configuration. |
| `EndpointConfigArn` | string | yes | length 20..2048; pattern `^arn:aws[a-z\-]*:sagemaker:[a-z0-9\-]*:[0-9]{12}:endpoint-config/` | The Amazon Resource Name (ARN) of the endpoint configuration. |
| `CreationTime` | timestamp | yes |  | A timestamp that shows when the endpoint configuration was created. |

### EndpointInfo

- Kind: structure
- Details about a customer endpoint that was compared in an Inference Recommender job.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `EndpointName` | string | no | length 0..63; pattern `^[a-zA-Z0-9](-*[a-zA-Z0-9]){0,62}$` | The name of a customer's endpoint. |

### EndpointMetadata

- Kind: structure
- The metadata of the endpoint.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `EndpointName` | string | yes | length 0..63; pattern `^[a-zA-Z0-9](-*[a-zA-Z0-9]){0,62}$` | The name of the endpoint. |
| `EndpointConfigName` | string | no | length 0..63; pattern `^[a-zA-Z0-9](-*[a-zA-Z0-9]){0,62}$` | The name of the endpoint configuration. |
| `EndpointStatus` | [EndpointStatus](shapes-3.md#endpointstatus) | no |  | The status of the endpoint. For possible values of the status of an endpoint, see [EndpointSummary](https://docs.aws.amazon.com/sagemaker/latest/APIReference/API_EndpointSummary.html). |
| `FailureReason` | string | no | length 0..1024 | If the status of the endpoint is `Failed`, or the status is `InService` but update operation fails, this provides the reason why it failed. |

### EndpointSortKey

- Kind: enum

| Value | Description |
|---|---|
| `Name` |  |
| `CreationTime` |  |
| `Status` |  |

### EndpointStatus

- Kind: enum

| Value | Description |
|---|---|
| `OutOfService` |  |
| `Creating` |  |
| `Updating` |  |
| `SystemUpdating` |  |
| `RollingBack` |  |
| `InService` |  |
| `Deleting` |  |
| `Failed` |  |
| `UpdateRollbackFailed` |  |

### EndpointStepMetadata

- Kind: structure
- Metadata for an endpoint step.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Arn` | string | no | length 20..2048; pattern `^arn:aws[a-z\-]*:sagemaker:[a-z0-9\-]*:[0-9]{12}:endpoint/` | The Amazon Resource Name (ARN) of the endpoint in the step. |

### EndpointSummary

- Kind: structure
- Provides summary information for an endpoint.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `EndpointName` | string | yes | length 0..63; pattern `^[a-zA-Z0-9](-*[a-zA-Z0-9]){0,62}$` | The name of the endpoint. |
| `EndpointArn` | string | yes | length 20..2048; pattern `^arn:aws[a-z\-]*:sagemaker:[a-z0-9\-]*:[0-9]{12}:endpoint/` | The Amazon Resource Name (ARN) of the endpoint. |
| `CreationTime` | timestamp | yes |  | A timestamp that shows when the endpoint was created. |
| `LastModifiedTime` | timestamp | yes |  | A timestamp that shows when the endpoint was last modified. |
| `EndpointStatus` | [EndpointStatus](shapes-3.md#endpointstatus) | yes |  | The status of the endpoint.<br>- `OutOfService`: Endpoint is not available to take incoming requests.<br>- `Creating`: [CreateEndpoint](https://docs.aws.amazon.com/sagemaker/latest/APIReference/API_CreateEndpoint.html) is executing.<br>- `Updating`: [UpdateEndpoint](https://docs.aws.amazon.com/sagemaker/latest/APIReference/API_UpdateEndpoint.html) or [UpdateEndpointWeightsAndCapacities](https://docs.aws.amazon.com/sagemaker/latest/APIReference/API_UpdateEndpointWeightsAndCapacities.html) is executing.<br>- `SystemUpdating`: Endpoint is undergoing maintenance and cannot be updated or deleted or re-scaled until it has completed. This maintenance operation does not change any customer-specified values such as VPC config, KMS encryption, model, instance type, or instance count.<br>- `RollingBack`: Endpoint fails to scale up or down or change its variant weight and is in the process of rolling back to its previous configuration. Once the rollback completes, endpoint returns to an `InService` status. This transitional status only applies to an endpoint that has autoscaling enabled and is undergoing variant weight or capacity changes as part of an [UpdateEndpointWeightsAndCapacities](https://docs.aws.amazon.com/sagemaker/latest/APIReference/API_UpdateEndpointWeightsAndCapacities.html) call or when the [UpdateEndpointWeightsAndCapacities](https://docs.aws.amazon.com/sagemaker/latest/APIReference/API_UpdateEndpointWeightsAndCapacities.html) operation is called explicitly.<br>- `InService`: Endpoint is available to process incoming requests.<br>- `Deleting`: [DeleteEndpoint](https://docs.aws.amazon.com/sagemaker/latest/APIReference/API_DeleteEndpoint.html) is executing.<br>- `Failed`: Endpoint could not be created, updated, or re-scaled. Use `DescribeEndpointOutput$FailureReason` for information about the failure. [DeleteEndpoint](https://docs.aws.amazon.com/sagemaker/latest/APIReference/API_DeleteEndpoint.html) is the only operation that can be performed on a failed endpoint.<br>To get a list of endpoints with a specified status, use the `StatusEquals` filter with a call to [ListEndpoints](https://docs.aws.amazon.com/sagemaker/latest/APIReference/API_ListEndpoints.html). |

### EnvironmentParameter

- Kind: structure
- A list of environment parameters suggested by the Amazon SageMaker Inference Recommender.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Key` | string | yes |  | The environment key suggested by the Amazon SageMaker Inference Recommender. |
| `ValueType` | string | yes |  | The value type suggested by the Amazon SageMaker Inference Recommender. |
| `Value` | string | yes |  | The value suggested by the Amazon SageMaker Inference Recommender. |

### EnvironmentParameterRanges

- Kind: structure
- Specifies the range of environment parameters

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `CategoricalParameterRanges` | list<[CategoricalParameter](shapes-2.md#categoricalparameter)> | no | length 1..5 | Specified a list of parameters for each category. |

### ErrorInfo

- Kind: structure
- This is an error field object that contains the error code and the reason for an operation failure.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Code` | string | no | length 0..64; pattern `^(?!\s*$).+$` | The error code for an invalid or failed operation. |
| `Reason` | string | no | length 0..256; pattern `^(?!\s*$).+$` | The failure reason for the operation. |

### EvaluationType

- Kind: enum

| Value | Description |
|---|---|
| `LLMAJEvaluation` |  |
| `CustomScorerEvaluation` |  |
| `BenchmarkEvaluation` |  |

## Notes

- Source: https://github.com/aws/api-models-aws/blob/2db75858fb106a3570a7f936172e785c7b2f12c1/models/sagemaker/service/2017-07-24/sagemaker-2017-07-24.json (api-models-aws commit `2db75858fb106a3570a7f936172e785c7b2f12c1`, 2026-12-23).

## Related

- [README](README.md)
