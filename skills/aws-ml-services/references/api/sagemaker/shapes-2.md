---
source: https://github.com/aws/api-models-aws/blob/2db75858fb106a3570a7f936172e785c7b2f12c1/models/sagemaker/service/2017-07-24/sagemaker-2017-07-24.json
---

# Amazon SageMaker Service data types (sagemaker) (part 2/12)

## Signature / Usage

Structures, unions, enums and errors referenced by the operations of `sagemaker`.

Snippet taken from https://github.com/aws/api-models-aws/blob/2db75858fb106a3570a7f936172e785c7b2f12c1/models/sagemaker/service/2017-07-24/sagemaker-2017-07-24.json#L7738-L7748 (shape `AutotuneMode`, lines 7738-7748 of the model file, verbatim):

```json
    "com.amazonaws.sagemaker#AutotuneMode": {
      "type": "enum",
      "members": {
        "ENABLED": {
          "target": "smithy.api#Unit",
          "traits": {
            "smithy.api#enumValue": "Enabled"
          }
        }
      }
    },
```

## Options / Props

### AddClusterNodeSpecification

- Kind: structure
- Specifies an instance group and the number of nodes to add to it.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `InstanceGroupName` | string | yes | length 1..63; pattern `^[a-zA-Z0-9](-*[a-zA-Z0-9])*$` | The name of the instance group to which you want to add nodes. |
| `IncrementTargetCountBy` | integer | yes | range 1..50 | The number of nodes to add to the specified instance group. The total number of nodes across all instance groups in a single request cannot exceed 50. |
| `AvailabilityZones` | list<string> | no | length 1..10 | The availability zones in which to add nodes. Use this to target node placement in specific availability zones within a flexible instance group. |
| `InstanceTypes` | list<[ClusterInstanceType](shapes-2.md#clusterinstancetype)> | no | length 1..20 | The instance types to use when adding nodes. Use this to target specific instance types within a flexible instance group. |

### AutoMLCandidateStep

- Kind: structure
- Information about the steps for a candidate and what step it is working on.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `CandidateStepType` | [CandidateStepType](shapes-2.md#candidatesteptype) | yes |  | Whether the candidate is at the transform, training, or processing step. |
| `CandidateStepArn` | string | yes | length 1..256; pattern `^arn:aws[a-z\-]*:sagemaker:[a-z0-9\-]*:[0-9]{12}:.*/` | The ARN for the candidate's step. |
| `CandidateStepName` | string | yes | length 1..64 | The name for the candidate's step. |

### AutoMLSortBy

- Kind: enum

| Value | Description |
|---|---|
| `Name` |  |
| `CreationTime` |  |
| `Status` |  |

### AutoMLSortOrder

- Kind: enum

| Value | Description |
|---|---|
| `Ascending` |  |
| `Descending` |  |

### AutoMountHomeEFS

- Kind: enum

| Value | Description |
|---|---|
| `Enabled` |  |
| `Disabled` |  |
| `DefaultAsDomain` |  |

### AutoParameter

- Kind: structure
- The name and an example value of the hyperparameter that you want to use in Autotune. If Automatic model tuning (AMT) determines that your hyperparameter is eligible for Autotune, an optimal hyperparameter range is selected for you.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Name` | string | yes | length 0..256; pattern `.*` | The name of the hyperparameter to optimize using Autotune. |
| `ValueHint` | string | yes | length 0..256; pattern `.*` | An example value of the hyperparameter to optimize using Autotune. |

### AutoRollbackConfig

- Kind: structure
- Automatic rollback configuration for handling endpoint deployment failures and recovery.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Alarms` | list<[Alarm](shapes-1.md#alarm)> | no | length 1..10 | List of CloudWatch alarms in your account that are configured to monitor metrics on an endpoint. If any alarms are tripped during a deployment, SageMaker rolls back the deployment. |

### Autotune

- Kind: structure
- A flag to indicate if you want to use Autotune to automatically find optimal values for the following fields:<br>- [ParameterRanges](https://docs.aws.amazon.com/sagemaker/latest/APIReference/API_HyperParameterTuningJobConfig.html#sagemaker-Type-HyperParameterTuningJobConfig-ParameterRanges): The names and ranges of parameters that a hyperparameter tuning job can optimize.<br>- [ResourceLimits](https://docs.aws.amazon.com/sagemaker/latest/APIReference/API_ResourceLimits.html): The maximum resources that can be used for a training job. These resources include the maximum number of training jobs, the maximum runtime of a tuning job, and the maximum number of training jobs to run at the same time.<br>- [TrainingJobEarlyStoppingType](https://docs.aws.amazon.com/sagemaker/latest/APIReference/API_HyperParameterTuningJobConfig.html#sagemaker-Type-HyperParameterTuningJobConfig-TrainingJobEarlyStoppingType): A flag that specifies whether or not to use early stopping for training jobs launched by a hyperparameter tuning job.<br>- [RetryStrategy](https://docs.aws.amazon.com/sagemaker/latest/APIReference/API_HyperParameterTrainingJobDefinition.html#sagemaker-Type-HyperParameterTrainingJobDefinition-RetryStrategy): The number of times to retry a training job.<br>- [Strategy](https://docs.aws.amazon.com/sagemaker/latest/APIReference/API_HyperParameterTuningJobConfig.html): Specifies how hyperparameter tuning chooses the combinations of hyperparameter values to use for the training jobs that it launches.<br>- [ConvergenceDetected](https://docs.aws.amazon.com/sagemaker/latest/APIReference/API_ConvergenceDetected.html): A flag to indicate that Automatic model tuning (AMT) has detected model convergence.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Mode` | [AutotuneMode](shapes-2.md#autotunemode) | yes |  | Set `Mode` to `Enabled` if you want to use Autotune. |

### AutotuneMode

- Kind: enum

| Value | Description |
|---|---|
| `Enabled` |  |

### AvailabilityZoneBalanceEnforcementMode

- Kind: enum

| Value | Description |
|---|---|
| `PERMISSIVE` |  |

### AvailableUpgrade

- Kind: structure
- Contains information about an available upgrade for a SageMaker Partner AI App, including the version number and release notes.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Version` | string | no | length 0..64; pattern `^\d+\.\d+$` | The semantic version number of the available upgrade for the SageMaker Partner AI App. |
| `ReleaseNotes` | list<string> | no | length 0..10 | A list of release notes describing the changes and improvements included in the available upgrade version. |

### AwsManagedHumanLoopRequestSource

- Kind: enum

| Value | Description |
|---|---|
| `AWS/Rekognition/DetectModerationLabels/Image/V3` |  |
| `AWS/Textract/AnalyzeDocument/Forms/V1` |  |

### BaseModel

- Kind: structure
- Identifies the foundation model that was used as the starting point for model customization.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `HubContentName` | string | no | length 0..63; pattern `^[a-zA-Z0-9](-*[a-zA-Z0-9]){0,62}$` | The hub content name of the base model. |
| `HubContentVersion` | string | no | length 5..14; pattern `^\d{1,4}.\d{1,4}.\d{1,4}$` | The hub content version of the base model. |
| `RecipeName` | string | no | length 0..255 | The recipe name of the base model. |

### BatchAddClusterNodesError

- Kind: structure
- Information about an error that occurred during the node addition operation.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `InstanceGroupName` | string | yes | length 1..64; pattern `^.+$` | The name of the instance group for which the error occurred. |
| `ErrorCode` | [BatchAddClusterNodesErrorCode](shapes-2.md#batchaddclusternodeserrorcode) | yes |  | The error code associated with the failure. Possible values include `InstanceGroupNotFound` and `InvalidInstanceGroupState`. |
| `FailedCount` | integer | yes | range 1.. | The number of nodes that failed to be added to the specified instance group. |
| `AvailabilityZones` | list<string> | no | length 1..10 | The availability zones associated with the failed node addition request. |
| `InstanceTypes` | list<[ClusterInstanceType](shapes-2.md#clusterinstancetype)> | no | length 1..20 | The instance types associated with the failed node addition request. |
| `Message` | string | no |  | A descriptive message providing additional details about the error. |

### BatchAddClusterNodesErrorCode

- Kind: enum

| Value | Description |
|---|---|
| `InstanceGroupNotFound` |  |
| `InvalidInstanceGroupStatus` |  |
| `IncompatibleAvailabilityZones` |  |
| `IncompatibleInstanceTypes` |  |

### BatchDataCaptureConfig

- Kind: structure
- Configuration to control how SageMaker captures inference data for batch transform jobs.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `DestinationS3Uri` | string | yes | length 0..1024; pattern `^(https\|s3)://([^/]+)/?(.*)$` | The Amazon S3 location being used to capture the data. |
| `KmsKeyId` | string | no | length 0..2048; pattern `^[a-zA-Z0-9:/_-]*$` | The Amazon Resource Name (ARN) of a Amazon Web Services Key Management Service key that SageMaker uses to encrypt data on the storage volume attached to the ML compute instance that hosts the batch transform job.<br>The KmsKeyId can be any of the following formats:<br>- Key ID: `1234abcd-12ab-34cd-56ef-1234567890ab`<br>- Key ARN: `arn:aws:kms:us-west-2:111122223333:key/1234abcd-12ab-34cd-56ef-1234567890ab`<br>- Alias name: `alias/ExampleAlias`<br>- Alias name ARN: `arn:aws:kms:us-west-2:111122223333:alias/ExampleAlias` |
| `GenerateInferenceId` | boolean | no |  | Flag that indicates whether to append inference id to the output. |

### BatchDeleteClusterNodeLogicalIdsError

- Kind: structure
- Information about an error that occurred when attempting to delete a node identified by its `NodeLogicalId`.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Code` | [BatchDeleteClusterNodesErrorCode](shapes-2.md#batchdeleteclusternodeserrorcode) | yes |  | The error code associated with the failure. Possible values include `NodeLogicalIdNotFound`, `InvalidNodeStatus`, and `InternalError`. |
| `Message` | string | yes |  | A descriptive message providing additional details about the error. |
| `NodeLogicalId` | string | yes | length 1..128; pattern `^[a-zA-Z0-9][a-zA-Z0-9\-]*[a-zA-Z0-9]$` | The `NodeLogicalId` of the node that could not be deleted. |

### BatchDeleteClusterNodesError

- Kind: structure
- Represents an error encountered when deleting a node from a SageMaker HyperPod cluster.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Code` | [BatchDeleteClusterNodesErrorCode](shapes-2.md#batchdeleteclusternodeserrorcode) | yes |  | The error code associated with the error encountered when deleting a node.<br>The code provides information about the specific issue encountered, such as the node not being found, the node's status being invalid for deletion, or the node ID being in use by another process. |
| `Message` | string | yes |  | A message describing the error encountered when deleting a node. |
| `NodeId` | string | yes | length 1..256; pattern `^i-[a-f0-9]{8}(?:[a-f0-9]{9})?$` | The ID of the node that encountered an error during the deletion process. |

### BatchDeleteClusterNodesErrorCode

- Kind: enum

| Value | Description |
|---|---|
| `NodeIdNotFound` |  |
| `InvalidNodeStatus` |  |
| `NodeIdInUse` |  |

### BatchDescribeModelPackageError

- Kind: structure
- The error code and error description associated with the resource.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `ErrorCode` | string | yes |  |  |
| `ErrorResponse` | string | yes |  |  |

### BatchRebootClusterNodeLogicalIdsError

- Kind: structure
- Represents an error encountered when rebooting a node (identified by its logical node ID) from a SageMaker HyperPod cluster.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `NodeLogicalId` | string | yes | length 1..128; pattern `^[a-zA-Z0-9][a-zA-Z0-9\-]*[a-zA-Z0-9]$` | The logical node ID of the node that encountered an error during the reboot operation. |
| `ErrorCode` | [BatchRebootClusterNodesErrorCode](shapes-2.md#batchrebootclusternodeserrorcode) | yes |  | The error code associated with the error encountered when rebooting a node by logical node ID.<br>Possible values:<br>- `InstanceIdNotFound`: The node does not exist in the specified cluster.<br>- `InvalidInstanceStatus`: The node is in a state that does not allow rebooting. Wait for the node to finish any ongoing changes before retrying.<br>- `InstanceIdInUse`: Another operation is already in progress for this node. Wait for the operation to complete before retrying.<br>- `InternalServerError`: An internal error occurred while processing this node. |
| `Message` | string | yes |  | A human-readable message describing the error encountered when rebooting a node by logical node ID. |

### BatchRebootClusterNodesError

- Kind: structure
- Represents an error encountered when rebooting a node from a SageMaker HyperPod cluster.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `NodeId` | string | yes | length 1..256; pattern `^i-[a-f0-9]{8}(?:[a-f0-9]{9})?$` | The EC2 instance ID of the node that encountered an error during the reboot operation. |
| `ErrorCode` | [BatchRebootClusterNodesErrorCode](shapes-2.md#batchrebootclusternodeserrorcode) | yes |  | The error code associated with the error encountered when rebooting a node.<br>Possible values:<br>- `InstanceIdNotFound`: The instance does not exist in the specified cluster.<br>- `InvalidInstanceStatus`: The instance is in a state that does not allow rebooting. Wait for the instance to finish any ongoing changes before retrying.<br>- `InstanceIdInUse`: Another operation is already in progress for this node. Wait for the operation to complete before retrying.<br>- `InternalServerError`: An internal error occurred while processing this node. |
| `Message` | string | yes |  | A human-readable message describing the error encountered when rebooting a node. |

### BatchRebootClusterNodesErrorCode

- Kind: enum

| Value | Description |
|---|---|
| `InstanceIdNotFound` |  |
| `InvalidInstanceStatus` |  |
| `InstanceIdInUse` |  |
| `InternalServerError` |  |

### BatchReplaceClusterNodeLogicalIdsError

- Kind: structure
- Represents an error encountered when replacing a node (identified by its logical node ID) in a SageMaker HyperPod cluster.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `NodeLogicalId` | string | yes | length 1..128; pattern `^[a-zA-Z0-9][a-zA-Z0-9\-]*[a-zA-Z0-9]$` | The logical node ID of the node that encountered an error during the replacement operation. |
| `ErrorCode` | [BatchReplaceClusterNodesErrorCode](shapes-2.md#batchreplaceclusternodeserrorcode) | yes |  | The error code associated with the error encountered when replacing a node by logical node ID.<br>Possible values:<br>- `InstanceIdNotFound`: The node does not exist in the specified cluster.<br>- `InvalidInstanceStatus`: The node is in a state that does not allow replacement. Wait for the node to finish any ongoing changes before retrying.<br>- `InstanceIdInUse`: Another operation is already in progress for this node. Wait for the operation to complete before retrying.<br>- `InternalServerError`: An internal error occurred while processing this node. |
| `Message` | string | yes |  | A human-readable message describing the error encountered when replacing a node by logical node ID. |

### BatchReplaceClusterNodesError

- Kind: structure
- Represents an error encountered when replacing a node in a SageMaker HyperPod cluster.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `NodeId` | string | yes | length 1..256; pattern `^i-[a-f0-9]{8}(?:[a-f0-9]{9})?$` | The EC2 instance ID of the node that encountered an error during the replacement operation. |
| `ErrorCode` | [BatchReplaceClusterNodesErrorCode](shapes-2.md#batchreplaceclusternodeserrorcode) | yes |  | The error code associated with the error encountered when replacing a node.<br>Possible values:<br>- `InstanceIdNotFound`: The instance does not exist in the specified cluster.<br>- `InvalidInstanceStatus`: The instance is in a state that does not allow replacement. Wait for the instance to finish any ongoing changes before retrying.<br>- `InstanceIdInUse`: Another operation is already in progress for this node. Wait for the operation to complete before retrying.<br>- `InternalServerError`: An internal error occurred while processing this node. |
| `Message` | string | yes |  | A human-readable message describing the error encountered when replacing a node. |

### BatchReplaceClusterNodesErrorCode

- Kind: enum

| Value | Description |
|---|---|
| `InstanceIdNotFound` |  |
| `InvalidInstanceStatus` |  |
| `InstanceIdInUse` |  |
| `InternalServerError` |  |

### BatchStrategy

- Kind: enum

| Value | Description |
|---|---|
| `MultiRecord` |  |
| `SingleRecord` |  |

### BedrockCustomModelDeploymentMetadata

- Kind: structure
- The metadata of the Amazon Bedrock custom model deployment.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Arn` | string | no | length 0..1024 | The Amazon Resource Name (ARN) for the Amazon Bedrock custom model deployment. |

### BedrockCustomModelMetadata

- Kind: structure
- The metadata of the Amazon Bedrock custom model.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Arn` | string | no | length 0..1024 | The Amazon Resource Name (ARN) of the Amazon Bedrock custom model. |

### BedrockModelImportMetadata

- Kind: structure
- The metadata of the Amazon Bedrock model import.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Arn` | string | no | length 0..1024 | The Amazon Resource Name (ARN) of the Amazon Bedrock model import. |

### BedrockModelSource

- Kind: structure
- An Amazon Bedrock model that a model monitor configuration monitors.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `ModelId` | string | yes | length 1..1024; pattern `^[A-Za-z0-9]([A-Za-z0-9._:/-]*[A-Za-z0-9])?$` | The ID of the Amazon Bedrock model. |
| `RequestMetadata` | map<string, string> | no | length ..16 | Limits monitoring to the model invocations that carry these Amazon Bedrock request metadata entries. For more information, see [request metadata](https://docs.aws.amazon.com/bedrock/latest/userguide/cost-mgmt-request-metadata.html) in the Amazon Bedrock User Guide. |

### BedrockProvisionedModelThroughputMetadata

- Kind: structure
- The metadata of the Amazon Bedrock provisioned model throughput.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Arn` | string | no | length 0..1024 | The Amazon Resource Name (ARN) of the Amazon Bedrock provisioned model throughput. |

### BestObjectiveNotImproving

- Kind: structure
- A structure that keeps track of which training jobs launched by your hyperparameter tuning job are not improving model performance as evaluated against an objective function.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `MaxNumberOfTrainingJobsNotImproving` | integer | no | range 3.. | The number of training jobs that have failed to improve model performance by 1% or greater over prior training jobs as evaluated against an objective function. |

### BillableTokenUsage

- Kind: structure
- The billable token usage for a training session, broken down by operation type.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `PrefillTokenCount` | long | no |  | The number of prefill tokens consumed. |
| `SampleTokenCount` | long | no |  | The number of sample tokens consumed. |
| `TrainingTokenCount` | long | no |  | The number of training tokens consumed. |

### BooleanOperator

- Kind: enum

| Value | Description |
|---|---|
| `And` |  |
| `Or` |  |

### CacheHitResult

- Kind: structure
- Details on the cache hit of a pipeline execution step.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `SourcePipelineExecutionArn` | string | no | length 0..2048; pattern `^arn:aws[a-z\-]*:sagemaker:[a-z0-9\-]*:[0-9]{12}:pipeline\/.*\/execution\/.*$` | The Amazon Resource Name (ARN) of the pipeline execution. |

### CandidateArtifactLocations

- Kind: structure
- The location of artifacts for an AutoML candidate job.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Explainability` | string | yes | length 1.. | The Amazon S3 prefix to the explainability artifacts generated for the AutoML candidate. |
| `ModelInsights` | string | no | length 1.. | The Amazon S3 prefix to the model insight artifacts generated for the AutoML candidate. |
| `BacktestResults` | string | no | length 1.. | The Amazon S3 prefix to the accuracy metrics and the inference results observed over the testing window. Available only for the time-series forecasting problem type. |

### CandidateGenerationConfig

- Kind: structure
- Stores the configuration information for how model candidates are generated using an AutoML job V2.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `AlgorithmsConfig` | list<[AutoMLAlgorithmConfig](shapes-1.md#automlalgorithmconfig)> | no | length 0..1 | Your Autopilot job trains a default set of algorithms on your dataset. For tabular and time-series data, you can customize the algorithm list by selecting a subset of algorithms for your problem type.<br>`AlgorithmsConfig` stores the customized selection of algorithms to train on your data.<br>- For the tabular problem type `TabularJobConfig`, the list of available algorithms to choose from depends on the training mode set in [`AutoMLJobConfig.Mode`](https://docs.aws.amazon.com/sagemaker/latest/APIReference/API_AutoMLJobConfig.html).<br>- `AlgorithmsConfig` should not be set when the training mode `AutoMLJobConfig.Mode` is set to `AUTO`.<br>- When `AlgorithmsConfig` is provided, one `AutoMLAlgorithms` attribute must be set and one only.<br>If the list of algorithms provided as values for `AutoMLAlgorithms` is empty, `CandidateGenerationConfig` uses the full set of algorithms for the given training mode.<br>- When `AlgorithmsConfig` is not provided, `CandidateGenerationConfig` uses the full set of algorithms for the given training mode.<br>For the list of all algorithms per training mode, see [AlgorithmConfig](https://docs.aws.amazon.com/sagemaker/latest/APIReference/API_AutoMLAlgorithmConfig.html).<br>For more information on each algorithm, see the [Algorithm support](https://docs.aws.amazon.com/sagemaker/latest/dg/autopilot-model-support-validation.html#autopilot-algorithm-support) section in the Autopilot developer guide.<br>- For the time-series forecasting problem type `TimeSeriesForecastingJobConfig`, choose your algorithms from the list provided in [AlgorithmConfig](https://docs.aws.amazon.com/sagemaker/latest/APIReference/API_AutoMLAlgorithmConfig.html).<br>For more information on each algorithm, see the [Algorithms support for time-series forecasting](https://docs.aws.amazon.com/sagemaker/latest/dg/timeseries-forecasting-algorithms.html) section in the Autopilot developer guide.<br>- When `AlgorithmsConfig` is provided, one `AutoMLAlgorithms` attribute must be set and one only.<br>If the list of algorithms provided as values for `AutoMLAlgorithms` is empty, `CandidateGenerationConfig` uses the full set of algorithms for time-series forecasting.<br>- When `AlgorithmsConfig` is not provided, `CandidateGenerationConfig` uses the full set of algorithms for time-series forecasting. |

### CandidateSortBy

- Kind: enum

| Value | Description |
|---|---|
| `CreationTime` |  |
| `Status` |  |
| `FinalObjectiveMetricValue` |  |

### CandidateStatus

- Kind: enum

| Value | Description |
|---|---|
| `Completed` |  |
| `InProgress` |  |
| `Failed` |  |
| `Stopped` |  |
| `Stopping` |  |

### CandidateStepType

- Kind: enum

| Value | Description |
|---|---|
| `AWS::SageMaker::TrainingJob` |  |
| `AWS::SageMaker::TransformJob` |  |
| `AWS::SageMaker::ProcessingJob` |  |

### CapacityReservation

- Kind: structure
- Information about the Capacity Reservation used by an instance or instance group.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Arn` | string | no |  | The Amazon Resource Name (ARN) of the Capacity Reservation. |
| `Type` | [CapacityReservationType](shapes-2.md#capacityreservationtype) | no |  | The type of Capacity Reservation. Valid values are `ODCR` (On-Demand Capacity Reservation) or `CRG` (Capacity Reservation Group). |

### CapacityReservationDetail

- Kind: structure
- Details about a SageMaker Capacity Reservation. A SageMaker Capacity Reservation reserves a number of instances of one instance type in one Availability Zone for a period of time.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `SMCapacityReservationArn` | string | yes | length 1..256; pattern `^arn:aws[a-z\-]*:sagemaker:[a-z0-9\-]+:[0-9]{12}:sm-capacity-reservation/smcr-[0-9a-z]{12}$` | The Amazon Resource Name (ARN) of the SageMaker Capacity Reservation. |
| `SMCapacityReservationId` | string | yes | pattern `^smcr-[0-9a-z]{12}$` | The ID of the SageMaker Capacity Reservation. The ID is the last part of the ARN and starts with `smcr-`. |
| `Owner` | string | yes | length 12..12; pattern `^\d+$` | The ID of the Amazon Web Services account that owns the SageMaker Capacity Reservation. |
| `Status` | [CapacityReservationStatus](shapes-2.md#capacityreservationstatus) | yes |  | The status of the SageMaker Capacity Reservation. SageMaker AI sets the status from the start and end times of the reservation. Valid values:<br>Scheduled<br>The current time is before `StartTime`.<br>Active<br>The current time is between `StartTime` and `EndTime`. You can use the reserved instances.<br>Expired<br>The current time is at or after `EndTime`. |
| `InstanceType` | string | yes | length 1..64 | The SageMaker AI instance type of the reserved instances, for example `ml.p5.48xlarge`. |
| `AvailabilityZone` | string | no | length 1..32; pattern `^[a-z]+\-[0-9a-z\-]+$` | The name of the Availability Zone of the reserved instances, for example `us-east-1a`. Availability Zone names can map to different physical zones in different accounts. To identify the same zone across accounts, use `AvailabilityZoneId`. |
| `AvailabilityZoneId` | string | yes | length 1..32 | The ID of the Availability Zone of the reserved instances, for example `use1-az1`. An Availability Zone ID identifies the same physical zone in every account. |
| `TotalInstanceCount` | integer | yes | range 0.. | The number of instances in the SageMaker Capacity Reservation. |
| `StartTime` | timestamp | yes |  | The time when the reserved instances become available. |
| `EndTime` | timestamp | no |  | The time when the SageMaker Capacity Reservation ends. This value is not returned if the reservation has no end time. |
| `CreationTime` | timestamp | yes |  | The time when the SageMaker Capacity Reservation was created. |

### CapacityReservationEndpointSharing

- Kind: enum
- Whether one endpoint or multiple endpoints can use an ML capacity reservation.

| Value | Description |
|---|---|
| `SingleEndpoint` |  |
| `MultipleEndpoints` |  |

### CapacityReservationEndpointsAssociation

- Kind: structure
- The association between the SageMaker AI endpoints in your account and a SageMaker Capacity Reservation, through one ML capacity reservation. To use the reserved instances for an endpoint, specify the ML capacity reservation ARN in the `MlReservationArn` field of `ProductionVariantCapacityReservationConfig` when you call `CreateEndpointConfig`.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `MlReservationId` | string | no |  | The name of the ML capacity reservation. The name is the last part of the ML capacity reservation ARN. |
| `Status` | [CapacityReservationOptInStatus](shapes-2.md#capacityreservationoptinstatus) | yes |  | The status of the association. Valid values:<br>Pending<br>SageMaker AI is adding or removing the association.<br>Active<br>The resources are associated with the SageMaker Capacity Reservation and can use its instances.<br>Inactive<br>The resources are not associated with the SageMaker Capacity Reservation. |
| `MatchCriteria` | [CapacityReservationMatchCriteria](shapes-2.md#capacityreservationmatchcriteria) | no |  | How endpoints in your account match the ML capacity reservation. Valid values:<br>Open<br>Endpoints in your account use the ML capacity reservation automatically when their instance type matches. You don't specify the ML capacity reservation ARN when you create the endpoint.<br>Targeted<br>An endpoint uses the ML capacity reservation only when you specify its ARN when you create or update the endpoint. |
| `EndpointSharing` | [CapacityReservationEndpointSharing](shapes-2.md#capacityreservationendpointsharing) | no |  | Whether one endpoint or multiple endpoints can use the ML capacity reservation. Valid values:<br>SingleEndpoint<br>Only one endpoint can use the ML capacity reservation.<br>MultipleEndpoints<br>Multiple endpoints can use the ML capacity reservation. |
| `MlReservationArn` | string | no | length 20..258; pattern `^arn:aws[a-z\-]*:sagemaker:[a-z0-9\-]*:[0-9]{12}:[a-z0-9\-]{1,14}/` | The Amazon Resource Name (ARN) of the ML capacity reservation. Specify this ARN in `CreateEndpointConfig` to use the reserved instances for an endpoint. For a new ML capacity reservation, this value is returned when the status is `Active`. |
| `FailureReason` | string | no | length 0..1024 | The reason that the most recent attempt to add or remove the association failed. This value is returned only when the most recent attempt failed. After a failure to add the association, the status is `Inactive`. After a failure to remove the association, the status is `Active`. |
| `AssociatedTime` | timestamp | yes |  | The time when SageMaker AI started the current association. This time resets when you add the association again after it was removed or after it failed. |

### CapacityReservationFilter

- Kind: structure
- A filter for the `ListCapacityReservations` operation. A reservation matches the filter when its value for `Name` equals any of the values in `Values`.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Name` | [CapacityReservationFilterName](shapes-2.md#capacityreservationfiltername) | yes |  | The name of the field to filter on. The only supported value is `Status`. |
| `Values` | list<string> | yes | length 1..10 | The values to match. For the `Status` filter, valid values are `Scheduled`, `Active`, and `Expired`. Values are case sensitive. You can specify up to 10 values. |

### CapacityReservationFilterName

- Kind: enum
- The name of a field to filter SageMaker Capacity Reservations on.

| Value | Description |
|---|---|
| `Status` |  |

### CapacityReservationHyperPodClustersAssociation

- Kind: structure
- The association between the SageMaker AI HyperPod clusters in your account and a SageMaker Capacity Reservation.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Status` | [CapacityReservationOptInStatus](shapes-2.md#capacityreservationoptinstatus) | yes |  | The status of the association. Valid values:<br>Pending<br>SageMaker AI is adding or removing the association.<br>Active<br>The resources are associated with the SageMaker Capacity Reservation and can use its instances.<br>Inactive<br>The resources are not associated with the SageMaker Capacity Reservation. |
| `FailureReason` | string | no | length 0..1024 | The reason that the most recent attempt to add or remove the association failed. This value is returned only when the most recent attempt failed. After a failure to add the association, the status is `Inactive`. After a failure to remove the association, the status is `Active`. |
| `AssociatedTime` | timestamp | yes |  | The time when SageMaker AI started the current association. This time resets when you add the association again after it was removed or after it failed. |

### CapacityReservationInstanceUsage

- Kind: structure
- The instances from a SageMaker Capacity Reservation that one account uses.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `AccountId` | string | yes | length 12..12; pattern `^\d+$` | The ID of the Amazon Web Services account that uses the instances. |
| `InUseInstanceCount` | integer | yes | range 0.. | The number of instances that the account uses, across all resource types. |
| `ResourcesUsage` | list<[CapacityReservationResourceUsage](shapes-2.md#capacityreservationresourceusage)> | yes |  | The instance usage for each resource type that has instances in use in the account. |

### CapacityReservationMatchCriteria

- Kind: enum
- How endpoints match an ML capacity reservation.

| Value | Description |
|---|---|
| `Open` |  |
| `Targeted` |  |

### CapacityReservationOptInStatus

- Kind: enum
- The status of an association between resources and a SageMaker Capacity Reservation.

| Value | Description |
|---|---|
| `Pending` |  |
| `Active` |  |
| `Inactive` |  |

### CapacityReservationPreference

- Kind: enum

| Value | Description |
|---|---|
| `capacity-reservations-only` |  |

### CapacityReservationResourceAssociation

- Kind: union
- An association between one type of resource in your account and a SageMaker Capacity Reservation. Each item contains exactly one member.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `HyperPodClusters` | [CapacityReservationHyperPodClustersAssociation](shapes-2.md#capacityreservationhyperpodclustersassociation) | no |  | The association between the SageMaker AI HyperPod clusters in your account and the SageMaker Capacity Reservation. The association applies to all HyperPod clusters in your account. |
| `Endpoints` | [CapacityReservationEndpointsAssociation](shapes-2.md#capacityreservationendpointsassociation) | no |  | The association between the SageMaker AI endpoints in your account and the SageMaker Capacity Reservation, through one ML capacity reservation. The response includes one item for each ML capacity reservation. |

### CapacityReservationResourceType

- Kind: enum
- A type of resource that uses instances from a SageMaker Capacity Reservation.

| Value | Description |
|---|---|
| `HyperPodClusters` |  |
| `Endpoints` |  |

### CapacityReservationResourceUsage

- Kind: structure
- The instances from a SageMaker Capacity Reservation that one resource type uses in an account.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `ResourceType` | [CapacityReservationResourceType](shapes-2.md#capacityreservationresourcetype) | yes |  | The type of resource that uses the instances. Valid values:<br>HyperPodClusters<br>SageMaker AI HyperPod clusters.<br>Endpoints<br>SageMaker AI endpoints. |
| `InUseInstanceCount` | integer | yes | range 0.. | The number of instances from the SageMaker Capacity Reservation that are in use. |

### CapacityReservationStatus

- Kind: enum
- The status of a SageMaker Capacity Reservation.

| Value | Description |
|---|---|
| `Scheduled` |  |
| `Active` |  |
| `Expired` |  |

### CapacityReservationSummary

- Kind: structure
- Summary information about a SageMaker Capacity Reservation.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `SMCapacityReservationArn` | string | yes | length 1..256; pattern `^arn:aws[a-z\-]*:sagemaker:[a-z0-9\-]+:[0-9]{12}:sm-capacity-reservation/smcr-[0-9a-z]{12}$` | The Amazon Resource Name (ARN) of the SageMaker Capacity Reservation. |
| `SMCapacityReservationId` | string | yes | pattern `^smcr-[0-9a-z]{12}$` | The ID of the SageMaker Capacity Reservation. The ID is the last part of the ARN and starts with `smcr-`. |
| `Owner` | string | yes | length 12..12; pattern `^\d+$` | The ID of the Amazon Web Services account that owns the SageMaker Capacity Reservation. |
| `Status` | [CapacityReservationStatus](shapes-2.md#capacityreservationstatus) | yes |  | The status of the SageMaker Capacity Reservation. SageMaker AI sets the status from the start and end times of the reservation. Valid values:<br>Scheduled<br>The current time is before `StartTime`.<br>Active<br>The current time is between `StartTime` and `EndTime`. You can use the reserved instances.<br>Expired<br>The current time is at or after `EndTime`. |
| `InstanceType` | string | yes | length 1..64 | The SageMaker AI instance type of the reserved instances, for example `ml.p5.48xlarge`. |
| `AvailabilityZone` | string | no | length 1..32; pattern `^[a-z]+\-[0-9a-z\-]+$` | The name of the Availability Zone of the reserved instances, for example `us-east-1a`. Availability Zone names can map to different physical zones in different accounts. To identify the same zone across accounts, use `AvailabilityZoneId`. |
| `AvailabilityZoneId` | string | yes | length 1..32 | The ID of the Availability Zone of the reserved instances, for example `use1-az1`. An Availability Zone ID identifies the same physical zone in every account. |
| `TotalInstanceCount` | integer | yes | range 0.. | The number of instances in the SageMaker Capacity Reservation. |
| `StartTime` | timestamp | yes |  | The time when the reserved instances become available. |
| `EndTime` | timestamp | no |  | The time when the SageMaker Capacity Reservation ends. This value is not returned if the reservation has no end time. |
| `CreationTime` | timestamp | yes |  | The time when the SageMaker Capacity Reservation was created. |

### CapacityReservationType

- Kind: enum

| Value | Description |
|---|---|
| `ODCR` |  |
| `CRG` |  |

### CapacitySize

- Kind: structure
- Specifies the type and size of the endpoint capacity to activate for a blue/green deployment, a rolling deployment, or a rollback strategy. You can specify your batches as either instance count or the overall percentage or your fleet.<br>For a rollback strategy, if you don't specify the fields in this object, or if you set the `Value` to 100%, then SageMaker uses a blue/green rollback strategy and rolls all traffic back to the blue fleet.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Type` | [CapacitySizeType](shapes-2.md#capacitysizetype) | yes |  | Specifies the endpoint capacity type.<br>- `INSTANCE_COUNT`: The endpoint activates based on the number of instances.<br>- `CAPACITY_PERCENT`: The endpoint activates based on the specified percentage of capacity. |
| `Value` | integer | yes | range 1.. | Defines the capacity size, either as a number of instances or a capacity percentage. |

### CapacitySizeType

- Kind: enum

| Value | Description |
|---|---|
| `INSTANCE_COUNT` |  |
| `CAPACITY_PERCENT` |  |

### CaptureContentTypeHeader

- Kind: structure
- Configuration specifying how to treat different headers. If no headers are specified Amazon SageMaker AI will by default base64 encode when capturing the data.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `CsvContentTypes` | list<string> | no | length 1..10 | The list of all content type headers that Amazon SageMaker AI will treat as CSV and capture accordingly. |
| `JsonContentTypes` | list<string> | no | length 1..10 | The list of all content type headers that SageMaker AI will treat as JSON and capture accordingly. |

### CaptureMode

- Kind: enum

| Value | Description |
|---|---|
| `Input` |  |
| `Output` |  |
| `InputAndOutput` |  |

### CaptureOption

- Kind: structure
- Specifies data Model Monitor will capture.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `CaptureMode` | [CaptureMode](shapes-2.md#capturemode) | yes |  | Specify the boundary of data to capture. |

### CaptureStatus

- Kind: enum

| Value | Description |
|---|---|
| `Started` |  |
| `Stopped` |  |

### CategoricalParameter

- Kind: structure
- Environment parameters you want to benchmark your load test against.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Name` | string | yes | length 0..64 | The Name of the environment variable. |
| `Value` | list<string> | yes | length 1..3 | The list of values you can pass. |

### CategoricalParameterRange

- Kind: structure
- A list of categorical hyperparameters to tune.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Name` | string | yes | length 0..256; pattern `.*` | The name of the categorical hyperparameter to tune. |
| `Values` | list<string> | yes | length 1..30 | A list of the categories for the hyperparameter. |

### CategoricalParameterRangeSpecification

- Kind: structure
- Defines the possible values for a categorical hyperparameter.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Values` | list<string> | yes | length 1..30 | The allowed categories for the hyperparameter. |

### CfnCreateTemplateProvider

- Kind: structure
- The CloudFormation template provider configuration for creating infrastructure resources.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `TemplateName` | string | yes | length 1..32; pattern `^(?=.{1,32}$)[a-zA-Z0-9](-*[a-zA-Z0-9])*$` | A unique identifier for the template within the project. |
| `TemplateURL` | string | yes | length 1..1024; pattern `^(?=.{1,1024}$)(https)://([^/]+)/(.+)$` | The Amazon S3 URL of the CloudFormation template. |
| `RoleARN` | string | no | length 20..2048; pattern `^arn:aws[a-z\-]*:iam::\d{12}:role/?[a-zA-Z_0-9+=,.@\-_/]+$` | The IAM role that CloudFormation assumes when creating the stack. |
| `Parameters` | list<[CfnStackCreateParameter](shapes-2.md#cfnstackcreateparameter)> | no | length 0..180 | An array of CloudFormation stack parameters. |

### CfnStackCreateParameter

- Kind: structure
- A key-value pair that represents a parameter for the CloudFormation stack.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Key` | string | yes | length 1..255; pattern `^.{1,255}$` | The name of the CloudFormation parameter. |
| `Value` | string | no | length 0..4096; pattern `^.{0,4096}$` | The value of the CloudFormation parameter. |

### CfnStackDetail

- Kind: structure
- Details about the CloudFormation stack.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Name` | string | no | length 1..128; pattern `^[A-Za-z][A-Za-z0-9-]{0,127}$` | The name of the CloudFormation stack. |
| `Id` | string | no | length 1..256; pattern `^(?=.{1,256}$)arn:aws[a-z\-]*:cloudformation:[a-z0-9\-]*:[0-9]{12}:stack/[a-zA-Z][a-zA-Z0-9-]{0,127}/.*$` | The unique identifier of the CloudFormation stack. |
| `StatusMessage` | string | yes | length 1..4096; pattern `^.{1,4096}$` | A human-readable message about the stack's current status. |

### CfnStackParameter

- Kind: structure
- A key-value pair representing a parameter used in the CloudFormation stack.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Key` | string | yes | length 1..255; pattern `^.{1,255}$` | The name of the CloudFormation parameter. |
| `Value` | string | no | length 0..4096; pattern `^.{0,4096}$` | The value of the CloudFormation parameter. |

### CfnStackUpdateParameter

- Kind: structure
- A key-value pair representing a parameter used in the CloudFormation stack.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Key` | string | yes | length 1..255; pattern `^.{1,255}$` | The name of the CloudFormation parameter. |
| `Value` | string | no | length 0..4096; pattern `^.{0,4096}$` | The value of the CloudFormation parameter. |

### CfnTemplateProviderDetail

- Kind: structure
- Details about a CloudFormation template provider configuration and associated provisioning information.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `TemplateName` | string | yes | length 1..32; pattern `^(?=.{1,32}$)[a-zA-Z0-9](-*[a-zA-Z0-9])*$` | The unique identifier of the template within the project. |
| `TemplateURL` | string | yes | length 1..1024; pattern `^(?=.{1,1024}$)(https)://([^/]+)/(.+)$` | The Amazon S3 URL of the CloudFormation template. |
| `RoleARN` | string | no | length 20..2048; pattern `^arn:aws[a-z\-]*:iam::\d{12}:role/?[a-zA-Z_0-9+=,.@\-_/]+$` | The IAM role used by CloudFormation to create the stack. |
| `Parameters` | list<[CfnStackParameter](shapes-2.md#cfnstackparameter)> | no | length 0..180 | An array of CloudFormation stack parameters. |
| `StackDetail` | [CfnStackDetail](shapes-2.md#cfnstackdetail) | no |  | Information about the CloudFormation stack created by the template provider. |

### CfnUpdateTemplateProvider

- Kind: structure
- Contains configuration details for updating an existing CloudFormation template provider in the project.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `TemplateName` | string | yes | length 1..32; pattern `^(?=.{1,32}$)[a-zA-Z0-9](-*[a-zA-Z0-9])*$` | The unique identifier of the template to update within the project. |
| `TemplateURL` | string | yes | length 1..1024; pattern `^(?=.{1,1024}$)(https)://([^/]+)/(.+)$` | The Amazon S3 URL of the CloudFormation template. |
| `Parameters` | list<[CfnStackUpdateParameter](shapes-2.md#cfnstackupdateparameter)> | no | length 0..180 | An array of CloudFormation stack parameters. |

### CheckpointConfig

- Kind: structure
- Contains information about the output location for managed spot training checkpoint data.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `S3Uri` | string | yes | length 0..1024; pattern `^(https\|s3)://([^/]+)/?(.*)$` | Identifies the S3 path where you want SageMaker to store checkpoints. For example, `s3://bucket-name/key-name-prefix`. |
| `LocalPath` | string | no | length 0..4096; pattern `.*` | (Optional) The local directory where checkpoints are written. The default directory is `/opt/ml/checkpoints/`. |

### ClarifyCheckStepMetadata

- Kind: structure
- The container for the metadata for the ClarifyCheck step. For more information, see the topic on [ClarifyCheck step](https://docs.aws.amazon.com/sagemaker/latest/dg/build-and-manage-steps.html#step-type-clarify-check) in the Amazon SageMaker Developer Guide.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `CheckType` | string | no | length 0..256 | The type of the Clarify Check step |
| `BaselineUsedForDriftCheckConstraints` | string | no | length 0..1024 | The Amazon S3 URI of baseline constraints file to be used for the drift check. |
| `CalculatedBaselineConstraints` | string | no | length 0..1024 | The Amazon S3 URI of the newly calculated baseline constraints file. |
| `ModelPackageGroupName` | string | no | length 0..256 | The model package group name. |
| `ViolationReport` | string | no | length 0..1024 | The Amazon S3 URI of the violation report if violations are detected. |
| `CheckJobArn` | string | no | length 0..256 | The Amazon Resource Name (ARN) of the check processing job that was run by this step's execution. |
| `SkipCheck` | boolean | no |  | This flag indicates if the drift check against the previous baseline will be skipped or not. If it is set to `False`, the previous baseline of the configured check type must be available. |
| `RegisterNewBaseline` | boolean | no |  | This flag indicates if a newly calculated baseline can be accessed through step properties `BaselineUsedForDriftCheckConstraints` and `BaselineUsedForDriftCheckStatistics`. If it is set to `False`, the previous baseline of the configured check type must also be available. These can be accessed through the `BaselineUsedForDriftCheckConstraints` property. |

### ClarifyExplainerConfig

- Kind: structure
- The configuration parameters for the SageMaker Clarify explainer.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `EnableExplanations` | string | no | length 1..64; pattern `.*` | A JMESPath boolean expression used to filter which records to explain. Explanations are activated by default. See [`EnableExplanations`](https://docs.aws.amazon.com/sagemaker/latest/dg/clarify-online-explainability-create-endpoint.html#clarify-online-explainability-create-endpoint-enable)for additional information. |
| `InferenceConfig` | [ClarifyInferenceConfig](shapes-2.md#clarifyinferenceconfig) | no |  | The inference configuration parameter for the model container. |
| `ShapConfig` | [ClarifyShapConfig](shapes-2.md#clarifyshapconfig) | yes |  | The configuration for SHAP analysis. |

### ClarifyFeatureType

- Kind: enum

| Value | Description |
|---|---|
| `numerical` |  |
| `categorical` |  |
| `text` |  |

### ClarifyInferenceConfig

- Kind: structure
- The inference configuration parameter for the model container.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `FeaturesAttribute` | string | no | length 1..64; pattern `.*` | Provides the JMESPath expression to extract the features from a model container input in JSON Lines format. For example, if `FeaturesAttribute` is the JMESPath expression `'myfeatures'`, it extracts a list of features `[1,2,3]` from request data `'{"myfeatures":[1,2,3]}'`. |
| `ContentTemplate` | string | no | length 1..64; pattern `.*` | A template string used to format a JSON record into an acceptable model container input. For example, a `ContentTemplate` string `'{"myfeatures":$features}'` will format a list of features `[1,2,3]` into the record string `'{"myfeatures":[1,2,3]}'`. Required only when the model container input is in JSON Lines format. |
| `MaxRecordCount` | integer | no | range 1.. | The maximum number of records in a request that the model container can process when querying the model container for the predictions of a [synthetic dataset](https://docs.aws.amazon.com/sagemaker/latest/dg/clarify-online-explainability-create-endpoint.html#clarify-online-explainability-create-endpoint-synthetic). A record is a unit of input data that inference can be made on, for example, a single line in CSV data. If `MaxRecordCount` is `1`, the model container expects one record per request. A value of 2 or greater means that the model expects batch requests, which can reduce overhead and speed up the inferencing process. If this parameter is not provided, the explainer will tune the record count per request according to the model container's capacity at runtime. |
| `MaxPayloadInMB` | integer | no | range 1..25 | The maximum payload size (MB) allowed of a request from the explainer to the model container. Defaults to `6` MB. |
| `ProbabilityIndex` | integer | no | range 0.. | A zero-based index used to extract a probability value (score) or list from model container output in CSV format. If this value is not provided, the entire model container output will be treated as a probability value (score) or list.<br>Example for a single class model: If the model container output consists of a string-formatted prediction label followed by its probability: `'1,0.6'`, set `ProbabilityIndex` to `1` to select the probability value `0.6`.<br>Example for a multiclass model: If the model container output consists of a string-formatted prediction label followed by its probability: `'"[\'cat\',\'dog\',\'fish\']","[0.1,0.6,0.3]"'`, set `ProbabilityIndex` to `1` to select the probability values `[0.1,0.6,0.3]`. |
| `LabelIndex` | integer | no | range 0.. | A zero-based index used to extract a label header or list of label headers from model container output in CSV format.<br>Example for a multiclass model: If the model container output consists of label headers followed by probabilities: `'"[\'cat\',\'dog\',\'fish\']","[0.1,0.6,0.3]"'`, set `LabelIndex` to `0` to select the label headers `['cat','dog','fish']`. |
| `ProbabilityAttribute` | string | no | length 1..64; pattern `.*` | A JMESPath expression used to extract the probability (or score) from the model container output if the model container is in JSON Lines format.<br>Example: If the model container output of a single request is `'{"predicted_label":1,"probability":0.6}'`, then set `ProbabilityAttribute` to `'probability'`. |
| `LabelAttribute` | string | no | length 1..64; pattern `.*` | A JMESPath expression used to locate the list of label headers in the model container output.<br>Example: If the model container output of a batch request is `'{"labels":["cat","dog","fish"],"probability":[0.6,0.3,0.1]}'`, then set `LabelAttribute` to `'labels'` to extract the list of label headers `["cat","dog","fish"]` |
| `LabelHeaders` | list<string> | no | length 1..16 | For multiclass classification problems, the label headers are the names of the classes. Otherwise, the label header is the name of the predicted label. These are used to help readability for the output of the `InvokeEndpoint` API. See the [response](https://docs.aws.amazon.com/sagemaker/latest/dg/clarify-online-explainability-invoke-endpoint.html#clarify-online-explainability-response) section under Invoke the endpoint in the Developer Guide for more information. If there are no label headers in the model container output, provide them manually using this parameter. |
| `FeatureHeaders` | list<string> | no | length 1..256 | The names of the features. If provided, these are included in the endpoint response payload to help readability of the `InvokeEndpoint` output. See the [Response](https://docs.aws.amazon.com/sagemaker/latest/dg/clarify-online-explainability-invoke-endpoint.html#clarify-online-explainability-response) section under Invoke the endpoint in the Developer Guide for more information. |
| `FeatureTypes` | list<[ClarifyFeatureType](shapes-2.md#clarifyfeaturetype)> | no | length 1..256 | A list of data types of the features (optional). Applicable only to NLP explainability. If provided, `FeatureTypes` must have at least one `'text'` string (for example, `['text']`). If `FeatureTypes` is not provided, the explainer infers the feature types based on the baseline data. The feature types are included in the endpoint response payload. For additional information see the [response](https://docs.aws.amazon.com/sagemaker/latest/dg/clarify-online-explainability-invoke-endpoint.html#clarify-online-explainability-response) section under Invoke the endpoint in the Developer Guide for more information. |

### ClarifyShapBaselineConfig

- Kind: structure
- The configuration for the [SHAP baseline](https://docs.aws.amazon.com/sagemaker/latest/dg/clarify-feature-attribute-shap-baselines.html) (also called the background or reference dataset) of the Kernal SHAP algorithm.<br>Note:<br>- The number of records in the baseline data determines the size of the synthetic dataset, which has an impact on latency of explainability requests. For more information, see the Synthetic data of [Configure and create an endpoint](https://docs.aws.amazon.com/sagemaker/latest/dg/clarify-online-explainability-create-endpoint.html).<br>- `ShapBaseline` and `ShapBaselineUri` are mutually exclusive parameters. One or the either is required to configure a SHAP baseline.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `MimeType` | string | no | length 0..255; pattern `^[a-zA-Z0-9](-*[a-zA-Z0-9])*\/[a-zA-Z0-9](-*[a-zA-Z0-9+.])*$` | The MIME type of the baseline data. Choose from `'text/csv'` or `'application/jsonlines'`. Defaults to `'text/csv'`. |
| `ShapBaseline` | string | no | length 1..4096; pattern `^[\s\S]+$` | The inline SHAP baseline data in string format. `ShapBaseline` can have one or multiple records to be used as the baseline dataset. The format of the SHAP baseline file should be the same format as the training dataset. For example, if the training dataset is in CSV format and each record contains four features, and all features are numerical, then the format of the baseline data should also share these characteristics. For natural language processing (NLP) of text columns, the baseline value should be the value used to replace the unit of text specified by the `Granularity` of the `TextConfig` parameter. The size limit for `ShapBasline` is 4 KB. Use the `ShapBaselineUri` parameter if you want to provide more than 4 KB of baseline data. |
| `ShapBaselineUri` | string | no | length 0..1024; pattern `^(https\|s3)://([^/]+)/?(.*)$` | The uniform resource identifier (URI) of the S3 bucket where the SHAP baseline file is stored. The format of the SHAP baseline file should be the same format as the format of the training dataset. For example, if the training dataset is in CSV format, and each record in the training dataset has four features, and all features are numerical, then the baseline file should also have this same format. Each record should contain only the features. If you are using a virtual private cloud (VPC), the `ShapBaselineUri` should be accessible to the VPC. For more information about setting up endpoints with Amazon Virtual Private Cloud, see [Give SageMaker access to Resources in your Amazon Virtual Private Cloud](https://docs.aws.amazon.com/sagemaker/latest/dg/infrastructure-give-access.html). |

### ClarifyShapConfig

- Kind: structure
- The configuration for SHAP analysis using SageMaker Clarify Explainer.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `ShapBaselineConfig` | [ClarifyShapBaselineConfig](shapes-2.md#clarifyshapbaselineconfig) | yes |  | The configuration for the SHAP baseline of the Kernal SHAP algorithm. |
| `NumberOfSamples` | integer | no | range 1.. | The number of samples to be used for analysis by the Kernal SHAP algorithm.<br>Note:<br>The number of samples determines the size of the synthetic dataset, which has an impact on latency of explainability requests. For more information, see the Synthetic data of [Configure and create an endpoint](https://docs.aws.amazon.com/sagemaker/latest/dg/clarify-online-explainability-create-endpoint.html). |
| `UseLogit` | boolean | no |  | A Boolean toggle to indicate if you want to use the logit function (true) or log-odds units (false) for model predictions. Defaults to false. |
| `Seed` | integer | no |  | The starting value used to initialize the random number generator in the explainer. Provide a value for this parameter to obtain a deterministic SHAP result. |
| `TextConfig` | [ClarifyTextConfig](shapes-2.md#clarifytextconfig) | no |  | A parameter that indicates if text features are treated as text and explanations are provided for individual units of text. Required for natural language processing (NLP) explainability only. |

### ClarifyTextConfig

- Kind: structure
- A parameter used to configure the SageMaker Clarify explainer to treat text features as text so that explanations are provided for individual units of text. Required only for natural language processing (NLP) explainability.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Language` | [ClarifyTextLanguage](shapes-2.md#clarifytextlanguage) | yes |  | Specifies the language of the text features in ISO 639-1 or [ISO 639-3](https://en.wikipedia.org/wiki/ISO_639-3) code of a supported language.<br>Note:<br>For a mix of multiple languages, use code `'xx'`. |
| `Granularity` | [ClarifyTextGranularity](shapes-2.md#clarifytextgranularity) | yes |  | The unit of granularity for the analysis of text features. For example, if the unit is `'token'`, then each token (like a word in English) of the text is treated as a feature. SHAP values are computed for each unit/feature. |

### ClarifyTextGranularity

- Kind: enum

| Value | Description |
|---|---|
| `token` |  |
| `sentence` |  |
| `paragraph` |  |

### ClarifyTextLanguage

- Kind: enum

| Value | Description |
|---|---|
| `af` |  |
| `sq` |  |
| `ar` |  |
| `hy` |  |
| `eu` |  |
| `bn` |  |
| `bg` |  |
| `ca` |  |
| `zh` |  |
| `hr` |  |
| `cs` |  |
| `da` |  |
| `nl` |  |
| `en` |  |
| `et` |  |
| `fi` |  |
| `fr` |  |
| `de` |  |
| `el` |  |
| `gu` |  |
| `he` |  |
| `hi` |  |
| `hu` |  |
| `is` |  |
| `id` |  |
| `ga` |  |
| `it` |  |
| `kn` |  |
| `ky` |  |
| `lv` |  |
| `lt` |  |
| `lb` |  |
| `mk` |  |
| `ml` |  |
| `mr` |  |
| `ne` |  |
| `nb` |  |
| `fa` |  |
| `pl` |  |
| `pt` |  |
| `ro` |  |
| `ru` |  |
| `sa` |  |
| `sr` |  |
| `tn` |  |
| `si` |  |
| `sk` |  |
| `sl` |  |
| `es` |  |
| `sv` |  |
| `tl` |  |
| `ta` |  |
| `tt` |  |
| `te` |  |
| `tr` |  |
| `uk` |  |
| `ur` |  |
| `yo` |  |
| `lij` |  |
| `xx` |  |

### CleanupFailure

- Kind: structure
- The Amazon S3 output resources associated with an upstream step that the Cleanup step could not delete.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `StepName` | string | no | length 0..256 | The name of the upstream step whose Amazon S3 output resources the Cleanup step could not delete. |
| `ErrorCode` | [CleanupFailureErrorCode](shapes-2.md#cleanupfailureerrorcode) | no |  | The error code that identifies why the Cleanup step could not delete the output resources associated with the upstream step. |
| `ErrorMessage` | string | no | length 0..2048 | A message describing why the Cleanup step could not delete the output resources associated with the upstream step. |

### CleanupFailureErrorCode

- Kind: enum
- The type of error that prevented the Cleanup step from deleting output resources. Valid values are:<br>- `ClientError` indicates that the failure was caused by the request.<br>- `InternalFailure` indicates that the failure was caused by an internal error.

| Value | Description |
|---|---|
| `ClientError` |  |
| `InternalFailure` |  |

### CleanupStepMetadata

- Kind: structure
- The cleanup outcomes for Amazon S3 output resources associated with upstream steps.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `CleanedSteps` | list<string> | no | length 0..100 | The names of upstream steps whose Amazon S3 output resources the Cleanup step deleted successfully. |
| `FailedSteps` | list<[CleanupFailure](shapes-2.md#cleanupfailure)> | no | length 0..100 | The upstream steps whose Amazon S3 output resources the Cleanup step could not delete. |
| `SkippedSteps` | list<string> | no | length 0..100 | The names of upstream steps that the Cleanup step skipped. The Cleanup step skips a step when the output properties needed to locate its resources are unavailable. |

### ClusterAccountingDatabase

- Kind: structure
- The external MySQL-compatible database that the Slurm accounting daemon (`slurmdbd`) connects to for a SageMaker HyperPod cluster. You provide the database credentials in an Amazon Web Services Secrets Manager secret instead of in the request.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Endpoint` | string | yes | length 1..255; pattern `^(?=.{1,255}$)([a-zA-Z0-9]([a-zA-Z0-9\-]{0,61}[a-zA-Z0-9])?)(\.[a-zA-Z0-9]([a-zA-Z0-9\-]{0,61}[a-zA-Z0-9])?)*$` | The hostname or endpoint of the accounting database, such as the endpoint of an Amazon RDS for MySQL or Aurora MySQL database. The database must be reachable from the subnets and security groups that you configure for the cluster. |
| `Port` | integer | no | range 1..65535 | The port that the accounting database listens on. The default is `3306`. |
| `Name` | string | no | length 1..64; pattern `^[a-zA-Z0-9$_]+$` | The name of the database schema that stores the Slurm accounting data. The default is `slurm_acct_db_` followed by the cluster ID from the cluster ARN, for example `slurm_acct_db_a1b2c3d4e5f6`. |
| `SecretArn` | string | yes | length 20..2048; pattern `^arn:aws[a-z\-]*:secretsmanager:[a-z0-9\-]*:[0-9]{12}:secret:.+$` | The Amazon Resource Name (ARN) of the Amazon Web Services Secrets Manager secret that contains the user name and password for the accounting database. The database user must be able to create the schema and to read from and write to it. |

### ClusterAutoScalerType

- Kind: enum

| Value | Description |
|---|---|
| `Karpenter` |  |

### ClusterAutoScalingConfig

- Kind: structure
- Specifies the autoscaling configuration for a HyperPod cluster.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Mode` | [ClusterAutoScalingMode](shapes-2.md#clusterautoscalingmode) | yes |  | Describes whether autoscaling is enabled or disabled for the cluster. Valid values are `Enable` and `Disable`. |
| `AutoScalerType` | [ClusterAutoScalerType](shapes-2.md#clusterautoscalertype) | no |  | The type of autoscaler to use. Currently supported value is `Karpenter`. |

### ClusterAutoScalingConfigOutput

- Kind: structure
- The autoscaling configuration and status information for a HyperPod cluster.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Mode` | [ClusterAutoScalingMode](shapes-2.md#clusterautoscalingmode) | yes |  | Describes whether autoscaling is enabled or disabled for the cluster. |
| `AutoScalerType` | [ClusterAutoScalerType](shapes-2.md#clusterautoscalertype) | no |  | The type of autoscaler configured for the cluster. |
| `Status` | [ClusterAutoScalingStatus](shapes-2.md#clusterautoscalingstatus) | yes |  | The current status of the autoscaling configuration. Valid values are `InService`, `Failed`, `Creating`, and `Deleting`. |
| `FailureMessage` | string | no |  | If the autoscaling status is `Failed`, this field contains a message describing the failure. |

### ClusterAutoScalingMode

- Kind: enum

| Value | Description |
|---|---|
| `Enable` |  |
| `Disable` |  |

### ClusterAutoScalingStatus

- Kind: enum

| Value | Description |
|---|---|
| `InService` |  |
| `Failed` |  |
| `Creating` |  |
| `Deleting` |  |

### ClusterCapacityType

- Kind: enum

| Value | Description |
|---|---|
| `Spot` |  |
| `OnDemand` |  |

### ClusterConfigMode

- Kind: enum

| Value | Description |
|---|---|
| `Enable` |  |
| `Disable` |  |

### ClusterEbsVolumeConfig

- Kind: structure
- Defines the configuration for attaching an additional Amazon Elastic Block Store (EBS) volume to each instance of the SageMaker HyperPod cluster instance group. To learn more, see [SageMaker HyperPod release notes: June 20, 2024](https://docs.aws.amazon.com/sagemaker/latest/dg/sagemaker-hyperpod-release-notes.html#sagemaker-hyperpod-release-notes-20240620).

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `VolumeSizeInGB` | integer | no | range 1..16384 | The size in gigabytes (GB) of the additional EBS volume to be attached to the instances in the SageMaker HyperPod cluster instance group. The additional EBS volume is attached to each instance within the SageMaker HyperPod cluster instance group and mounted to `/opt/sagemaker`. |
| `VolumeKmsKeyId` | string | no | length 0..2048; pattern `^[a-zA-Z0-9:/_-]*$` | The ID of a KMS key to encrypt the Amazon EBS volume. |
| `RootVolume` | boolean | no |  | Specifies whether the configuration is for the cluster's root or secondary Amazon EBS volume. You can specify two `ClusterEbsVolumeConfig` fields to configure both the root and secondary volumes. Set the value to `True` if you'd like to provide your own customer managed Amazon Web Services KMS key to encrypt the root volume. When `True`:<br>- The configuration is applied to the root volume.<br>- You can't specify the `VolumeSizeInGB` field. The size of the root volume is determined for you.<br>- You must specify a KMS key ID for `VolumeKmsKeyId` to encrypt the root volume with your own KMS key instead of an Amazon Web Services owned KMS key.<br>Otherwise, by default, the value is `False`, and the following applies:<br>- The configuration is applied to the secondary volume, while the root volume is encrypted with an Amazon Web Services owned key.<br>- You must specify the `VolumeSizeInGB` field.<br>- You can optionally specify the `VolumeKmsKeyId` to encrypt the secondary volume with your own KMS key instead of an Amazon Web Services owned KMS key. |

### ClusterEventLevel

- Kind: enum
- The severity level for a HyperPod cluster event.

| Value | Description |
|---|---|
| `Info` |  |
| `Warn` |  |
| `Error` |  |

### ClusterEventResourceType

- Kind: enum

| Value | Description |
|---|---|
| `Cluster` |  |
| `InstanceGroup` |  |
| `Instance` |  |

### ClusterEventSummary

- Kind: structure
- A summary of an event in a HyperPod cluster.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `EventId` | string | yes | pattern `^[a-f0-9]{8}-[a-f0-9]{4}-[a-f0-9]{4}-[a-f0-9]{4}-[a-f0-9]{12}$` | The unique identifier (UUID) of the event. |
| `ClusterArn` | string | yes | length 0..256; pattern `^arn:aws[a-z\-]*:sagemaker:[a-z0-9\-]*:[0-9]{12}:cluster/[a-z0-9]{12}$` | The Amazon Resource Name (ARN) of the HyperPod cluster associated with the event. |
| `ClusterName` | string | yes | length 1..63; pattern `^[a-zA-Z0-9](-*[a-zA-Z0-9])*$` | The name of the HyperPod cluster associated with the event. |
| `InstanceGroupName` | string | no | length 1..63; pattern `^[a-zA-Z0-9](-*[a-zA-Z0-9])*$` | The name of the instance group associated with the event, if applicable. |
| `InstanceId` | string | no |  | The Amazon Elastic Compute Cloud (EC2) instance ID associated with the event, if applicable. |
| `ResourceType` | [ClusterEventResourceType](shapes-2.md#clustereventresourcetype) | yes |  | The type of resource associated with the event. Valid values are `Cluster`, `InstanceGroup`, or `Instance`. |
| `EventTime` | timestamp | yes |  | The timestamp when the event occurred. |
| `Description` | string | no |  | A brief, human-readable description of the event. |
| `EventLevel` | [ClusterEventLevel](shapes-2.md#clustereventlevel) | no |  | The severity level of the event. Valid values are `Info`, `Warn`, and `Error`. |
| `OperationId` | string | no | pattern `^[0-9a-f]{8}-[0-9a-f]{4}-[0-9a-f]{4}-[0-9a-f]{4}-[0-9a-f]{12}$` | The unique identifier (UUID) of the cluster operation that the event is associated with, such as a scaling operation. This field is not returned when the event is not associated with an operation. |

### ClusterFSxLustreDeletionPolicy

- Kind: enum
- The deletion policy for the Amazon FSx for Lustre file system used in the shared environment of restricted instance groups (RIG).

| Value | Description |
|---|---|
| `DeleteIfNotUsed` |  |
| `Keep` |  |

### ClusterFsxLustreConfig

- Kind: structure
- Defines the configuration for attaching an Amazon FSx for Lustre file system to instances in a SageMaker HyperPod cluster instance group.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `DnsName` | string | yes | length 16..275; pattern `^((fs\|fc)i?-[0-9a-f]{8,}\..{4,253})$` | The DNS name of the Amazon FSx for Lustre file system. |
| `MountName` | string | yes | length 1..8; pattern `^([A-Za-z0-9_-]{1,8})$` | The mount name of the Amazon FSx for Lustre file system. |
| `MountPath` | string | no | length 1..1024; pattern `^/[a-zA-Z0-9._/-]+$` | The local path where the Amazon FSx for Lustre file system is mounted on instances. |

### ClusterFsxOpenZfsConfig

- Kind: structure
- Defines the configuration for attaching an Amazon FSx for OpenZFS file system to instances in a SageMaker HyperPod cluster instance group.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `DnsName` | string | yes | length 16..275; pattern `^((fs\|fc)i?-[0-9a-f]{8,}\..{4,253})$` | The DNS name of the Amazon FSx for OpenZFS file system. |
| `MountPath` | string | no | length 1..1024; pattern `^/[a-zA-Z0-9._/-]+$` | The local path where the Amazon FSx for OpenZFS file system is mounted on instances. |

### ClusterImageVersionStatus

- Kind: enum
- The status of the Amazon Machine Image (AMI) version for the HyperPod cluster instance group, node, or cluster. The AMI version is determined at the instance group level, and all nodes within an instance group run the same AMI. The cluster-level status is aggregated across all instance groups.<br>- `UpToDate`: The resource is running the latest available AMI version.<br>- `UpdateAvailable`: A newer AMI version is available for the resource.<br>- `SecurityUpdateRequired`: The current AMI has known security vulnerabilities, and a patched version is available.<br>- `EndOfLife`: The AMI variant has reached end of support and an upgrade is required.

| Value | Description |
|---|---|
| `UpToDate` |  |
| `UpdateAvailable` |  |
| `SecurityUpdateRequired` |  |
| `EndOfLife` |  |

### ClusterInstancePlacement

- Kind: structure
- Specifies the placement details for the node in the SageMaker HyperPod cluster, including the Availability Zone and the unique identifier (ID) of the Availability Zone.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `AvailabilityZone` | string | no | pattern `^[a-z]{2}-[a-z]+-\d[a-z]$` | The Availability Zone where the node in the SageMaker HyperPod cluster is launched. |
| `AvailabilityZoneId` | string | no | pattern `^[a-z]{3,5}\d-az\d$` | The unique identifier (ID) of the Availability Zone where the node in the SageMaker HyperPod cluster is launched. |

### ClusterInstanceRequirementDetails

- Kind: structure
- The instance requirement details for a flexible instance group, including the current and desired instance types.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `CurrentInstanceTypes` | list<[ClusterInstanceType](shapes-2.md#clusterinstancetype)> | no | length 1..20 | The instance types currently in use by the instance group. |
| `DesiredInstanceTypes` | list<[ClusterInstanceType](shapes-2.md#clusterinstancetype)> | no | length 1..20 | The desired instance types for the instance group, as specified in the most recent update request. |

### ClusterInstanceRequirements

- Kind: structure
- The instance requirements for a flexible instance group. Use this to specify multiple instance types that the instance group can use. The order of instance types in the list determines the priority for instance provisioning.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `InstanceTypes` | list<[ClusterInstanceType](shapes-2.md#clusterinstancetype)> | yes | length 1..20 | The list of instance types that the instance group can use. The order of instance types determines the priority—HyperPod attempts to provision instances using the first instance type in the list and falls back to subsequent types if capacity is unavailable. |

### ClusterInstanceStatus

- Kind: enum

| Value | Description |
|---|---|
| `Running` |  |
| `Failure` |  |
| `Pending` |  |
| `ShuttingDown` |  |
| `SystemUpdating` |  |
| `DeepHealthCheckInProgress` |  |
| `NotFound` |  |
| `DetachInProgress` |  |
| `AttachInProgress` |  |

### ClusterInstanceStatusDetails

- Kind: structure
- Details of an instance in a SageMaker HyperPod cluster.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Status` | [ClusterInstanceStatus](shapes-2.md#clusterinstancestatus) | yes |  | The status of an instance in a SageMaker HyperPod cluster. |
| `Message` | string | no |  | The message from an instance in a SageMaker HyperPod cluster. |

### ClusterInstanceStorageConfig

- Kind: union
- Defines the configuration for attaching additional storage to the instances in the SageMaker HyperPod cluster instance group. To learn more, see [SageMaker HyperPod release notes: June 20, 2024](https://docs.aws.amazon.com/sagemaker/latest/dg/sagemaker-hyperpod-release-notes.html#sagemaker-hyperpod-release-notes-20240620).

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `EbsVolumeConfig` | [ClusterEbsVolumeConfig](shapes-2.md#clusterebsvolumeconfig) | no |  | Defines the configuration for attaching additional Amazon Elastic Block Store (EBS) volumes to the instances in the SageMaker HyperPod cluster instance group. The additional EBS volume is attached to each instance within the SageMaker HyperPod cluster instance group and mounted to `/opt/sagemaker`. |
| `FsxLustreConfig` | [ClusterFsxLustreConfig](shapes-2.md#clusterfsxlustreconfig) | no |  | Defines the configuration for attaching an Amazon FSx for Lustre file system to the instances in the SageMaker HyperPod cluster instance group. |
| `FsxOpenZfsConfig` | [ClusterFsxOpenZfsConfig](shapes-2.md#clusterfsxopenzfsconfig) | no |  | Defines the configuration for attaching an Amazon FSx for OpenZFS file system to the instances in the SageMaker HyperPod cluster instance group. |

### ClusterInstanceType

- Kind: enum

| Value | Description |
|---|---|
| `ml.p4d.24xlarge` |  |
| `ml.p4de.24xlarge` |  |
| `ml.p5.48xlarge` |  |
| `ml.p5.4xlarge` |  |
| `ml.p6e-gb200.36xlarge` |  |
| `ml.trn1.32xlarge` |  |
| `ml.trn1n.32xlarge` |  |
| `ml.g5.xlarge` |  |
| `ml.g5.2xlarge` |  |
| `ml.g5.4xlarge` |  |
| `ml.g5.8xlarge` |  |
| `ml.g5.12xlarge` |  |
| `ml.g5.16xlarge` |  |
| `ml.g5.24xlarge` |  |
| `ml.g5.48xlarge` |  |
| `ml.c5.large` |  |
| `ml.c5.xlarge` |  |
| `ml.c5.2xlarge` |  |
| `ml.c5.4xlarge` |  |
| `ml.c5.9xlarge` |  |
| `ml.c5.12xlarge` |  |
| `ml.c5.18xlarge` |  |
| `ml.c5.24xlarge` |  |
| `ml.c5n.large` |  |
| `ml.c5n.2xlarge` |  |
| `ml.c5n.4xlarge` |  |
| `ml.c5n.9xlarge` |  |
| `ml.c5n.18xlarge` |  |
| `ml.m5.large` |  |
| `ml.m5.xlarge` |  |
| `ml.m5.2xlarge` |  |
| `ml.m5.4xlarge` |  |
| `ml.m5.8xlarge` |  |
| `ml.m5.12xlarge` |  |
| `ml.m5.16xlarge` |  |
| `ml.m5.24xlarge` |  |
| `ml.t3.medium` |  |
| `ml.t3.large` |  |
| `ml.t3.xlarge` |  |
| `ml.t3.2xlarge` |  |
| `ml.g6.xlarge` |  |
| `ml.g6.2xlarge` |  |
| `ml.g6.4xlarge` |  |
| `ml.g6.8xlarge` |  |
| `ml.g6.16xlarge` |  |
| `ml.g6.12xlarge` |  |
| `ml.g6.24xlarge` |  |
| `ml.g6.48xlarge` |  |
| `ml.gr6.4xlarge` |  |
| `ml.gr6.8xlarge` |  |
| `ml.g6e.xlarge` |  |
| `ml.g6e.2xlarge` |  |
| `ml.g6e.4xlarge` |  |
| `ml.g6e.8xlarge` |  |
| `ml.g6e.16xlarge` |  |
| `ml.g6e.12xlarge` |  |
| `ml.g6e.24xlarge` |  |
| `ml.g6e.48xlarge` |  |
| `ml.p5e.48xlarge` |  |
| `ml.p5en.48xlarge` |  |
| `ml.p6-b200.48xlarge` |  |
| `ml.trn2.3xlarge` |  |
| `ml.trn2.48xlarge` |  |
| `ml.c6i.large` |  |
| `ml.c6i.xlarge` |  |
| `ml.c6i.2xlarge` |  |
| `ml.c6i.4xlarge` |  |
| `ml.c6i.8xlarge` |  |
| `ml.c6i.12xlarge` |  |
| `ml.c6i.16xlarge` |  |
| `ml.c6i.24xlarge` |  |
| `ml.c6i.32xlarge` |  |
| `ml.m6i.large` |  |
| `ml.m6i.xlarge` |  |
| `ml.m6i.2xlarge` |  |
| `ml.m6i.4xlarge` |  |
| `ml.m6i.8xlarge` |  |
| `ml.m6i.12xlarge` |  |
| `ml.m6i.16xlarge` |  |
| `ml.m6i.24xlarge` |  |
| `ml.m6i.32xlarge` |  |
| `ml.r6i.large` |  |
| `ml.r6i.xlarge` |  |
| `ml.r6i.2xlarge` |  |
| `ml.r6i.4xlarge` |  |
| `ml.r6i.8xlarge` |  |
| `ml.r6i.12xlarge` |  |
| `ml.r6i.16xlarge` |  |
| `ml.r6i.24xlarge` |  |
| `ml.r6i.32xlarge` |  |
| `ml.i3en.large` |  |
| `ml.i3en.xlarge` |  |
| `ml.i3en.2xlarge` |  |
| `ml.i3en.3xlarge` |  |
| `ml.i3en.6xlarge` |  |
| `ml.i3en.12xlarge` |  |
| `ml.i3en.24xlarge` |  |
| `ml.m7i.large` |  |
| `ml.m7i.xlarge` |  |
| `ml.m7i.2xlarge` |  |
| `ml.m7i.4xlarge` |  |
| `ml.m7i.8xlarge` |  |
| `ml.m7i.12xlarge` |  |
| `ml.m7i.16xlarge` |  |
| `ml.m7i.24xlarge` |  |
| `ml.m7i.48xlarge` |  |
| `ml.r7i.large` |  |
| `ml.r7i.xlarge` |  |
| `ml.r7i.2xlarge` |  |
| `ml.r7i.4xlarge` |  |
| `ml.r7i.8xlarge` |  |
| `ml.r7i.12xlarge` |  |
| `ml.r7i.16xlarge` |  |
| `ml.r7i.24xlarge` |  |
| `ml.r7i.48xlarge` |  |
| `ml.r5d.16xlarge` |  |
| `ml.g7e.2xlarge` |  |
| `ml.g7e.4xlarge` |  |
| `ml.g7e.8xlarge` |  |
| `ml.g7e.12xlarge` |  |
| `ml.g7e.24xlarge` |  |
| `ml.g7e.48xlarge` |  |
| `ml.p6-b300.48xlarge` |  |
| `ml.g4dn.xlarge` |  |
| `ml.g4dn.2xlarge` |  |
| `ml.g4dn.4xlarge` |  |
| `ml.g4dn.8xlarge` |  |
| `ml.g4dn.12xlarge` |  |
| `ml.g4dn.16xlarge` |  |
| `ml.c6g.medium` |  |
| `ml.c6g.large` |  |
| `ml.c6g.xlarge` |  |
| `ml.c6g.2xlarge` |  |
| `ml.c6g.4xlarge` |  |
| `ml.c6g.8xlarge` |  |
| `ml.c6g.12xlarge` |  |
| `ml.c6g.16xlarge` |  |
| `ml.c7g.medium` |  |
| `ml.c7g.large` |  |
| `ml.c7g.xlarge` |  |
| `ml.c7g.2xlarge` |  |
| `ml.c7g.4xlarge` |  |
| `ml.c7g.8xlarge` |  |
| `ml.c7g.12xlarge` |  |
| `ml.c7g.16xlarge` |  |
| `ml.c8g.medium` |  |
| `ml.c8g.large` |  |
| `ml.c8g.xlarge` |  |
| `ml.c8g.2xlarge` |  |
| `ml.c8g.4xlarge` |  |
| `ml.c8g.8xlarge` |  |
| `ml.c8g.12xlarge` |  |
| `ml.c8g.16xlarge` |  |
| `ml.c8g.24xlarge` |  |
| `ml.c8g.48xlarge` |  |
| `ml.c6a.large` |  |
| `ml.c6a.xlarge` |  |
| `ml.c6a.2xlarge` |  |
| `ml.c6a.4xlarge` |  |
| `ml.c6a.8xlarge` |  |
| `ml.c6a.12xlarge` |  |
| `ml.c6a.16xlarge` |  |
| `ml.c6a.24xlarge` |  |
| `ml.c6a.32xlarge` |  |
| `ml.c6a.48xlarge` |  |
| `ml.m6a.large` |  |
| `ml.m6a.xlarge` |  |
| `ml.m6a.2xlarge` |  |
| `ml.m6a.4xlarge` |  |
| `ml.m6a.8xlarge` |  |
| `ml.m6a.12xlarge` |  |
| `ml.m6a.16xlarge` |  |
| `ml.m6a.24xlarge` |  |
| `ml.m6a.32xlarge` |  |
| `ml.m6a.48xlarge` |  |
| `ml.m6g.medium` |  |
| `ml.m6g.large` |  |
| `ml.m6g.xlarge` |  |
| `ml.m6g.2xlarge` |  |
| `ml.m6g.4xlarge` |  |
| `ml.m6g.8xlarge` |  |
| `ml.m6g.12xlarge` |  |
| `ml.m6g.16xlarge` |  |
| `ml.m7g.medium` |  |
| `ml.m7g.large` |  |
| `ml.m7g.xlarge` |  |
| `ml.m7g.2xlarge` |  |
| `ml.m7g.4xlarge` |  |
| `ml.m7g.8xlarge` |  |
| `ml.m7g.12xlarge` |  |
| `ml.m7g.16xlarge` |  |
| `ml.m8g.medium` |  |
| `ml.m8g.large` |  |
| `ml.m8g.xlarge` |  |
| `ml.m8g.2xlarge` |  |
| `ml.m8g.4xlarge` |  |
| `ml.m8g.8xlarge` |  |
| `ml.m8g.12xlarge` |  |
| `ml.m8g.16xlarge` |  |
| `ml.m8g.24xlarge` |  |
| `ml.m8g.48xlarge` |  |
| `ml.g7.2xlarge` |  |
| `ml.g7.4xlarge` |  |
| `ml.g7.8xlarge` |  |
| `ml.g7.12xlarge` |  |
| `ml.g7.24xlarge` |  |
| `ml.g7.48xlarge` |  |
| `ml.c8a.16xlarge` |  |
| `ml.m8a.16xlarge` |  |

## Notes

- Source: https://github.com/aws/api-models-aws/blob/2db75858fb106a3570a7f936172e785c7b2f12c1/models/sagemaker/service/2017-07-24/sagemaker-2017-07-24.json (api-models-aws commit `2db75858fb106a3570a7f936172e785c7b2f12c1`, 2026-12-23).

## Related

- [README](README.md)
