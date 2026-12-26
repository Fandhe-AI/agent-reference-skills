---
source: https://github.com/aws/api-models-aws/blob/2db75858fb106a3570a7f936172e785c7b2f12c1/models/sagemaker/service/2017-07-24/sagemaker-2017-07-24.json
---

# Amazon SageMaker Service data types (sagemaker) (part 10/12)

## Signature / Usage

Structures, unions, enums and errors referenced by the operations of `sagemaker`.

Snippet taken from https://github.com/aws/api-models-aws/blob/2db75858fb106a3570a7f936172e785c7b2f12c1/models/sagemaker/service/2017-07-24/sagemaker-2017-07-24.json#L96289-L96299 (shape `TrainingPlanFilterName`, lines 96289-96299 of the model file, verbatim):

```json
    "com.amazonaws.sagemaker#TrainingPlanFilterName": {
      "type": "enum",
      "members": {
        "STATUS": {
          "target": "smithy.api#Unit",
          "traits": {
            "smithy.api#enumValue": "Status"
          }
        }
      }
    },
```

## Options / Props

### AlgorithmSpecification

- Kind: structure
- Specifies the training algorithm to use in a [CreateTrainingJob](https://docs.aws.amazon.com/sagemaker/latest/APIReference/API_CreateTrainingJob.html) request.<br>Important:<br>SageMaker uses its own SageMaker account credentials to pull and access built-in algorithms so built-in algorithms are universally accessible across all Amazon Web Services accounts. As a result, built-in algorithms have standard, unrestricted access. You cannot restrict built-in algorithms using IAM roles. Use custom algorithms if you require specific access controls.<br>For more information about algorithms provided by SageMaker, see [Algorithms](https://docs.aws.amazon.com/sagemaker/latest/dg/algos.html). For information about using your own algorithms, see [Using Your Own Algorithms with Amazon SageMaker](https://docs.aws.amazon.com/sagemaker/latest/dg/your-algorithms.html).

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `TrainingImage` | string | no | length 0..255; pattern `.*` | The registry path of the Docker image that contains the training algorithm. For information about docker registry paths for SageMaker built-in algorithms, see [Docker Registry Paths and Example Code](https://docs.aws.amazon.com/sagemaker/latest/dg/sagemaker-algo-docker-registry-paths.html) in the Amazon SageMaker developer guide. SageMaker supports both `registry/repository[:tag]` and `registry/repository[@digest]` image path formats. For more information about using your custom training container, see [Using Your Own Algorithms with Amazon SageMaker](https://docs.aws.amazon.com/sagemaker/latest/dg/your-algorithms.html).<br>Note:<br>You must specify either the algorithm name to the `AlgorithmName` parameter or the image URI of the algorithm container to the `TrainingImage` parameter.<br>For more information, see the note in the `AlgorithmName` parameter description. |
| `AlgorithmName` | string | no | length 1..170; pattern `^(arn:aws[a-z\-]*:sagemaker:[a-z0-9\-]*:[0-9]{12}:[a-z\-]*\/)?([a-zA-Z0-9]([a-zA-Z0-9-]){0,62})(?<!-)$` | The name of the algorithm resource to use for the training job. This must be an algorithm resource that you created or subscribe to on Amazon Web Services Marketplace.<br>Note:<br>You must specify either the algorithm name to the `AlgorithmName` parameter or the image URI of the algorithm container to the `TrainingImage` parameter.<br>Note that the `AlgorithmName` parameter is mutually exclusive with the `TrainingImage` parameter. If you specify a value for the `AlgorithmName` parameter, you can't specify a value for `TrainingImage`, and vice versa.<br>If you specify values for both parameters, the training job might break; if you don't specify any value for both parameters, the training job might raise a `null` error. |
| `TrainingInputMode` | [TrainingInputMode](shapes-10.md#traininginputmode) | yes |  |  |
| `MetricDefinitions` | list<[MetricDefinition](shapes-5.md#metricdefinition)> | no | length 0..40 | A list of metric definition objects. Each object specifies the metric name and regular expressions used to parse algorithm logs. SageMaker publishes each metric to Amazon CloudWatch. |
| `EnableSageMakerMetricsTimeSeries` | boolean | no |  | To generate and save time-series metrics during training, set to `true`. The default is `false` and time-series metrics aren't generated except in the following cases:<br>- You use one of the SageMaker built-in algorithms<br>- You use one of the following [Prebuilt SageMaker Docker Images](https://docs.aws.amazon.com/sagemaker/latest/dg/pre-built-containers-frameworks-deep-learning.html):<br>- Tensorflow (version >= 1.15)<br>- MXNet (version >= 1.6)<br>- PyTorch (version >= 1.3)<br>- You specify at least one [MetricDefinition](https://docs.aws.amazon.com/sagemaker/latest/APIReference/API_MetricDefinition.html) |
| `ContainerEntrypoint` | list<string> | no | length 1..100 | The [entrypoint script for a Docker container](https://docs.docker.com/engine/reference/builder/) used to run a training job. This script takes precedence over the default train processing instructions. See [How Amazon SageMaker Runs Your Training Image](https://docs.aws.amazon.com/sagemaker/latest/dg/your-algorithms-training-algo-dockerfile.html) for more information. |
| `ContainerArguments` | list<string> | no | length 1..100 | The arguments for a container used to run a training job. See [How Amazon SageMaker Runs Your Training Image](https://docs.aws.amazon.com/sagemaker/latest/dg/your-algorithms-training-algo-dockerfile.html) for additional information. |
| `TrainingImageConfig` | [TrainingImageConfig](shapes-10.md#trainingimageconfig) | no |  | The configuration to use an image from a private Docker registry for a training job. |

### AutoMLProblemTypeConfig

- Kind: union
- A collection of settings specific to the problem type used to configure an AutoML job V2. There must be one and only one config of the following type.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `ImageClassificationJobConfig` | [ImageClassificationJobConfig](shapes-4.md#imageclassificationjobconfig) | no |  | Settings used to configure an AutoML job V2 for the image classification problem type. |
| `TextClassificationJobConfig` | [TextClassificationJobConfig](shapes-10.md#textclassificationjobconfig) | no |  | Settings used to configure an AutoML job V2 for the text classification problem type. |
| `TimeSeriesForecastingJobConfig` | [TimeSeriesForecastingJobConfig](shapes-10.md#timeseriesforecastingjobconfig) | no |  | Settings used to configure an AutoML job V2 for the time-series forecasting problem type. |
| `TabularJobConfig` | [TabularJobConfig](shapes-10.md#tabularjobconfig) | no |  | Settings used to configure an AutoML job V2 for the tabular problem type (regression, classification). |
| `TextGenerationJobConfig` | [TextGenerationJobConfig](shapes-10.md#textgenerationjobconfig) | no |  | Settings used to configure an AutoML job V2 for the text generation (LLMs fine-tuning) problem type.<br>Note:<br>The text generation models that support fine-tuning in Autopilot are currently accessible exclusively in regions supported by Canvas. Refer to the documentation of Canvas for the [full list of its supported Regions](https://docs.aws.amazon.com/sagemaker/latest/dg/canvas.html). |

### AutoMLProblemTypeResolvedAttributes

- Kind: union
- Stores resolved attributes specific to the problem type of an AutoML job V2.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `TabularResolvedAttributes` | [TabularResolvedAttributes](shapes-10.md#tabularresolvedattributes) | no |  | The resolved attributes for the tabular problem type. |
| `TextGenerationResolvedAttributes` | [TextGenerationResolvedAttributes](shapes-10.md#textgenerationresolvedattributes) | no |  | The resolved attributes for the text generation problem type. |

### AutoMLResolvedAttributes

- Kind: structure
- The resolved attributes used to configure an AutoML job V2.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `AutoMLJobObjective` | [AutoMLJobObjective](shapes-1.md#automljobobjective) | no |  |  |
| `CompletionCriteria` | [AutoMLJobCompletionCriteria](shapes-1.md#automljobcompletioncriteria) | no |  |  |
| `AutoMLProblemTypeResolvedAttributes` | [AutoMLProblemTypeResolvedAttributes](shapes-10.md#automlproblemtyperesolvedattributes) | no |  | Defines the resolved attributes specific to a problem type. |

### BlueGreenUpdatePolicy

- Kind: structure
- Update policy for a blue/green deployment. If this update policy is specified, SageMaker creates a new fleet during the deployment while maintaining the old fleet. SageMaker flips traffic to the new fleet according to the specified traffic routing configuration. Only one update policy should be used in the deployment configuration. If no update policy is specified, SageMaker uses a blue/green deployment strategy with all at once traffic shifting by default.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `TrafficRoutingConfiguration` | [TrafficRoutingConfig](shapes-10.md#trafficroutingconfig) | yes |  | Defines the traffic routing strategy to shift traffic from the old fleet to the new fleet during an endpoint deployment. |
| `TerminationWaitInSeconds` | integer | no | range 0..3600 | Additional waiting time in seconds after the completion of an endpoint deployment before terminating the old endpoint fleet. Default is 0. |
| `MaximumExecutionTimeoutInSeconds` | integer | no | range 600..28800 | Maximum execution timeout for the deployment. Note that the timeout value should be larger than the total waiting time specified in `TerminationWaitInSeconds` and `WaitIntervalInSeconds`. |

### Channel

- Kind: structure
- A channel is a named input source that training algorithms can consume.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `ChannelName` | string | yes | length 1..64; pattern `^[A-Za-z0-9\.\-_]+$` | The name of the channel. |
| `DataSource` | [DataSource](shapes-9.md#datasource) | yes |  | The location of the channel data. |
| `ContentType` | string | no | length 0..256; pattern `.*` | The MIME type of the data. |
| `CompressionType` | [CompressionType](shapes-3.md#compressiontype) | no |  | If training data is compressed, the compression type. The default value is `None`. `CompressionType` is used only in Pipe input mode. In File mode, leave this field unset or set it to None. |
| `RecordWrapperType` | [RecordWrapper](shapes-8.md#recordwrapper) | no |  | Specify RecordIO as the value when input data is in raw format but the training algorithm requires the RecordIO format. In this case, SageMaker wraps each individual S3 object in a RecordIO record. If the input data is already in RecordIO format, you don't need to set this attribute. For more information, see [Create a Dataset Using RecordIO](https://mxnet.apache.org/api/architecture/note_data_loading#data-format).<br>In File mode, leave this field unset or set it to None. |
| `InputMode` | [TrainingInputMode](shapes-10.md#traininginputmode) | no |  | (Optional) The input mode to use for the data channel in a training job. If you don't set a value for `InputMode`, SageMaker uses the value set for `TrainingInputMode`. Use this parameter to override the `TrainingInputMode` setting in a [AlgorithmSpecification](https://docs.aws.amazon.com/sagemaker/latest/APIReference/API_AlgorithmSpecification.html) request when you have a channel that needs a different input mode from the training job's general setting. To download the data from Amazon Simple Storage Service (Amazon S3) to the provisioned ML storage volume, and mount the directory to a Docker volume, use `File` input mode. To stream data directly from Amazon S3 to the container, choose `Pipe` input mode.<br>To use a model for incremental training, choose `File` input model. |
| `ShuffleConfig` | [ShuffleConfig](shapes-9.md#shuffleconfig) | no |  | A configuration for a shuffle option for input data in a channel. If you use `S3Prefix` for `S3DataType`, this shuffles the results of the S3 key prefix matches. If you use `ManifestFile`, the order of the S3 object references in the `ManifestFile` is shuffled. If you use `AugmentedManifestFile`, the order of the JSON lines in the `AugmentedManifestFile` is shuffled. The shuffling order is determined using the `Seed` value.<br>For Pipe input mode, shuffling is done at the start of every epoch. With large datasets this ensures that the order of the training data is different for each epoch, it helps reduce bias and possible overfitting. In a multi-node training job when ShuffleConfig is combined with `S3DataDistributionType` of `ShardedByS3Key`, the data is shuffled across nodes so that the content sent to a particular node on the first epoch might be sent to a different node on the second epoch. |

### ChannelSpecification

- Kind: structure
- Defines a named input source, called a channel, to be used by an algorithm.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Name` | string | yes | length 1..64; pattern `^[A-Za-z0-9\.\-_]+$` | The name of the channel. |
| `Description` | string | no | length 0..1024; pattern `^[\p{L}\p{M}\p{Z}\p{S}\p{N}\p{P}]*$` | A brief description of the channel. |
| `IsRequired` | boolean | no |  | Indicates whether the channel is required by the algorithm. |
| `SupportedContentTypes` | list<string> | yes |  | The supported MIME types for the data. |
| `SupportedCompressionTypes` | list<[CompressionType](shapes-3.md#compressiontype)> | no |  | The allowed compression types, if data compression is used. |
| `SupportedInputModes` | list<[TrainingInputMode](shapes-10.md#traininginputmode)> | yes | length 1.. | The allowed input mode, either FILE or PIPE.<br>In FILE mode, Amazon SageMaker copies the data from the input source onto the local Amazon Elastic Block Store (Amazon EBS) volumes before starting your training algorithm. This is the most commonly used input mode.<br>In PIPE mode, Amazon SageMaker streams input data from the source directly to your algorithm without using the EBS volume. |

### CompilationJobSummary

- Kind: structure
- A summary of a model compilation job.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `CompilationJobName` | string | yes | length 1..63; pattern `^[a-zA-Z0-9](-*[a-zA-Z0-9]){0,62}$` | The name of the model compilation job that you want a summary for. |
| `CompilationJobArn` | string | yes | length 0..256; pattern `^arn:aws[a-z\-]*:sagemaker:[a-z0-9\-]*:[0-9]{12}:compilation-job/` | The Amazon Resource Name (ARN) of the model compilation job. |
| `CreationTime` | timestamp | yes |  | The time when the model compilation job was created. |
| `CompilationStartTime` | timestamp | no |  | The time when the model compilation job started. |
| `CompilationEndTime` | timestamp | no |  | The time when the model compilation job completed. |
| `CompilationTargetDevice` | [TargetDevice](shapes-10.md#targetdevice) | no |  | The type of device that the model will run on after the compilation job has completed. |
| `CompilationTargetPlatformOs` | [TargetPlatformOs](shapes-10.md#targetplatformos) | no |  | The type of OS that the model will run on after the compilation job has completed. |
| `CompilationTargetPlatformArch` | [TargetPlatformArch](shapes-10.md#targetplatformarch) | no |  | The type of architecture that the model will run on after the compilation job has completed. |
| `CompilationTargetPlatformAccelerator` | [TargetPlatformAccelerator](shapes-10.md#targetplatformaccelerator) | no |  | The type of accelerator that the model will run on after the compilation job has completed. |
| `LastModifiedTime` | timestamp | no |  | The time when the model compilation job was last modified. |
| `CompilationJobStatus` | [CompilationJobStatus](shapes-3.md#compilationjobstatus) | yes |  | The status of the model compilation job. |

### CustomizedMetricSpecification

- Kind: structure
- A customized metric.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `MetricName` | string | no |  | The name of the customized metric. |
| `Namespace` | string | no |  | The namespace of the customized metric. |
| `Statistic` | [Statistic](shapes-10.md#statistic) | no |  | The statistic of the customized metric. |

### DeploymentConfig

- Kind: structure
- The deployment configuration for an endpoint, which contains the desired deployment strategy and rollback configurations.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `BlueGreenUpdatePolicy` | [BlueGreenUpdatePolicy](shapes-10.md#bluegreenupdatepolicy) | no |  | Update policy for a blue/green deployment. If this update policy is specified, SageMaker creates a new fleet during the deployment while maintaining the old fleet. SageMaker flips traffic to the new fleet according to the specified traffic routing configuration. Only one update policy should be used in the deployment configuration. If no update policy is specified, SageMaker uses a blue/green deployment strategy with all at once traffic shifting by default. |
| `RollingUpdatePolicy` | [RollingUpdatePolicy](shapes-9.md#rollingupdatepolicy) | no |  | Specifies a rolling deployment strategy for updating a SageMaker endpoint. |
| `AutoRollbackConfiguration` | [AutoRollbackConfig](shapes-2.md#autorollbackconfig) | no |  | Automatic rollback configuration for handling endpoint deployment failures and recovery. |

### DeploymentStageStatusSummary

- Kind: structure
- Contains information summarizing the deployment stage results.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `StageName` | string | yes | length 1..63; pattern `^[a-zA-Z0-9](-*[a-zA-Z0-9]){0,62}$` | The name of the stage. |
| `DeviceSelectionConfig` | [DeviceSelectionConfig](shapes-3.md#deviceselectionconfig) | yes |  | Configuration of the devices in the stage. |
| `DeploymentConfig` | [EdgeDeploymentConfig](shapes-4.md#edgedeploymentconfig) | yes |  | Configuration of the deployment details. |
| `DeploymentStatus` | [EdgeDeploymentStatus](shapes-10.md#edgedeploymentstatus) | yes |  | General status of the current state. |

### DynamicScalingConfiguration

- Kind: structure
- An object with the recommended values for you to specify when creating an autoscaling policy.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `MinCapacity` | integer | no |  | The recommended minimum capacity to specify for your autoscaling policy. |
| `MaxCapacity` | integer | no |  | The recommended maximum capacity to specify for your autoscaling policy. |
| `ScaleInCooldown` | integer | no |  | The recommended scale in cooldown time for your autoscaling policy. |
| `ScaleOutCooldown` | integer | no |  | The recommended scale out cooldown time for your autoscaling policy. |
| `ScalingPolicies` | list<[ScalingPolicy](shapes-10.md#scalingpolicy)> | no |  | An object of the scaling policies for each metric. |

### EdgeDeploymentStatus

- Kind: structure
- Contains information summarizing the deployment stage results.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `StageStatus` | [StageStatus](shapes-10.md#stagestatus) | yes |  | The general status of the current stage. |
| `EdgeDeploymentSuccessInStage` | integer | yes |  | The number of edge devices with the successful deployment in the current stage. |
| `EdgeDeploymentPendingInStage` | integer | yes |  | The number of edge devices yet to pick up the deployment in current stage, or in progress. |
| `EdgeDeploymentFailedInStage` | integer | yes |  | The number of edge devices that failed the deployment in current stage. |
| `EdgeDeploymentStatusMessage` | string | no |  | A detailed message about deployment status in current stage. |
| `EdgeDeploymentStageStartTime` | timestamp | no |  | The time when the deployment API started. |

### HyperParameterAlgorithmSpecification

- Kind: structure
- Specifies which training algorithm to use for training jobs that a hyperparameter tuning job launches and the metrics to monitor.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `TrainingImage` | string | no | length 0..255; pattern `.*` | The registry path of the Docker image that contains the training algorithm. For information about Docker registry paths for built-in algorithms, see [Algorithms Provided by Amazon SageMaker: Common Parameters](https://docs.aws.amazon.com/sagemaker/latest/dg/sagemaker-algo-docker-registry-paths.html). SageMaker supports both `registry/repository[:tag]` and `registry/repository[@digest]` image path formats. For more information, see [Using Your Own Algorithms with Amazon SageMaker](https://docs.aws.amazon.com/sagemaker/latest/dg/your-algorithms.html). |
| `TrainingInputMode` | [TrainingInputMode](shapes-10.md#traininginputmode) | yes |  |  |
| `AlgorithmName` | string | no | length 1..170; pattern `^(arn:aws[a-z\-]*:sagemaker:[a-z0-9\-]*:[0-9]{12}:[a-z\-]*\/)?([a-zA-Z0-9]([a-zA-Z0-9-]){0,62})(?<!-)$` | The name of the resource algorithm to use for the hyperparameter tuning job. If you specify a value for this parameter, do not specify a value for `TrainingImage`. |
| `MetricDefinitions` | list<[MetricDefinition](shapes-5.md#metricdefinition)> | no | length 0..40 | An array of [MetricDefinition](https://docs.aws.amazon.com/sagemaker/latest/APIReference/API_MetricDefinition.html) objects that specify the metrics that the algorithm emits. |

### HyperParameterTrainingJobSummary

- Kind: structure
- The container for the summary information about a training job.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `TrainingJobDefinitionName` | string | no | length 1..64; pattern `^[a-zA-Z0-9](-*[a-zA-Z0-9]){0,63}$` | The training job definition name. |
| `TrainingJobName` | string | yes | length 1..63; pattern `^[a-zA-Z0-9](-*[a-zA-Z0-9]){0,62}$` | The name of the training job. |
| `TrainingJobArn` | string | yes | length 0..256; pattern `^arn:aws[a-z\-]*:sagemaker:[a-z0-9\-]*:[0-9]{12}:training-job/[a-zA-Z0-9](-*[a-zA-Z0-9]){0,62}$` | The Amazon Resource Name (ARN) of the training job. |
| `TuningJobName` | string | no | length 1..32; pattern `^[a-zA-Z0-9](-*[a-zA-Z0-9]){0,31}$` | The HyperParameter tuning job that launched the training job. |
| `CreationTime` | timestamp | yes |  | The date and time that the training job was created. |
| `TrainingStartTime` | timestamp | no |  | The date and time that the training job started. |
| `TrainingEndTime` | timestamp | no |  | Specifies the time when the training job ends on training instances. You are billed for the time interval between the value of `TrainingStartTime` and this time. For successful jobs and stopped jobs, this is the time after model artifacts are uploaded. For failed jobs, this is the time when SageMaker detects a job failure. |
| `TrainingJobStatus` | [TrainingJobStatus](shapes-10.md#trainingjobstatus) | yes |  | The status of the training job. |
| `TunedHyperParameters` | map<string, string> | yes | length 0..100 | A list of the hyperparameters for which you specified ranges to search. |
| `FailureReason` | string | no | length 0..1024 | The reason that the training job failed. |
| `FinalHyperParameterTuningJobObjectiveMetric` | [FinalHyperParameterTuningJobObjectiveMetric](shapes-4.md#finalhyperparametertuningjobobjectivemetric) | no |  | The [FinalHyperParameterTuningJobObjectiveMetric](https://docs.aws.amazon.com/sagemaker/latest/APIReference/API_FinalHyperParameterTuningJobObjectiveMetric.html) object that specifies the value of the objective metric of the tuning job that launched this training job. |
| `ObjectiveStatus` | [ObjectiveStatus](shapes-7.md#objectivestatus) | no |  | The status of the objective metric for the training job:<br>- Succeeded: The final objective metric for the training job was evaluated by the hyperparameter tuning job and used in the hyperparameter tuning process.<br>- Pending: The training job is in progress and evaluation of its final objective metric is pending.<br>- Failed: The final objective metric for the training job was not evaluated, and was not used in the hyperparameter tuning process. This typically occurs when the training job failed or did not emit an objective metric. |

### HyperParameterTuningInstanceConfig

- Kind: structure
- The configuration for hyperparameter tuning resources for use in training jobs launched by the tuning job. These resources include compute instances and storage volumes. Specify one or more compute instance configurations and allocation strategies to select resources (optional).

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `InstanceType` | [TrainingInstanceType](shapes-10.md#traininginstancetype) | yes |  | The instance type used for processing of hyperparameter optimization jobs. Choose from general purpose (no GPUs) instance types: ml.m5.xlarge, ml.m5.2xlarge, and ml.m5.4xlarge or compute optimized (no GPUs) instance types: ml.c5.xlarge and ml.c5.2xlarge. For more information about instance types, see [instance type descriptions](https://docs.aws.amazon.com/sagemaker/latest/dg/notebooks-available-instance-types.html). |
| `InstanceCount` | integer | yes | range 0.. | The number of instances of the type specified by `InstanceType`. Choose an instance count larger than 1 for distributed training algorithms. See [Step 2: Launch a SageMaker Distributed Training Job Using the SageMaker Python SDK](https://docs.aws.amazon.com/sagemaker/latest/dg/data-parallel-use-api.html) for more information. |
| `VolumeSizeInGB` | integer | yes | range 1.. | The volume size in GB of the data to be processed for hyperparameter optimization (optional). |

### HyperParameterTuningJobSummary

- Kind: structure
- Provides summary information about a hyperparameter tuning job.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `HyperParameterTuningJobName` | string | yes | length 1..32; pattern `^[a-zA-Z0-9](-*[a-zA-Z0-9]){0,31}$` | The name of the tuning job. |
| `HyperParameterTuningJobArn` | string | yes | length 0..256; pattern `^arn:aws[a-z\-]*:sagemaker:[a-z0-9\-]*:[0-9]{12}:hyper-parameter-tuning-job/` | The Amazon Resource Name (ARN) of the tuning job. |
| `HyperParameterTuningJobStatus` | [HyperParameterTuningJobStatus](shapes-4.md#hyperparametertuningjobstatus) | yes |  | The status of the tuning job. |
| `Strategy` | [HyperParameterTuningJobStrategyType](shapes-4.md#hyperparametertuningjobstrategytype) | yes |  | Specifies the search strategy hyperparameter tuning uses to choose which hyperparameters to evaluate at each iteration. |
| `CreationTime` | timestamp | yes |  | The date and time that the tuning job was created. |
| `HyperParameterTuningEndTime` | timestamp | no |  | The date and time that the tuning job ended. |
| `LastModifiedTime` | timestamp | no |  | The date and time that the tuning job was modified. |
| `TrainingJobStatusCounters` | [TrainingJobStatusCounters](shapes-10.md#trainingjobstatuscounters) | yes |  | The [TrainingJobStatusCounters](https://docs.aws.amazon.com/sagemaker/latest/APIReference/API_TrainingJobStatusCounters.html) object that specifies the numbers of training jobs, categorized by status, that this tuning job launched. |
| `ObjectiveStatusCounters` | [ObjectiveStatusCounters](shapes-7.md#objectivestatuscounters) | yes |  | The [ObjectiveStatusCounters](https://docs.aws.amazon.com/sagemaker/latest/APIReference/API_ObjectiveStatusCounters.html) object that specifies the numbers of training jobs, categorized by objective metric status, that this tuning job launched. |
| `ResourceLimits` | [ResourceLimits](shapes-8.md#resourcelimits) | no |  | The [ResourceLimits](https://docs.aws.amazon.com/sagemaker/latest/APIReference/API_ResourceLimits.html) object that specifies the maximum number of training jobs and parallel training jobs allowed for this tuning job. |

### HyperParameterTuningResourceConfig

- Kind: structure
- The configuration of resources, including compute instances and storage volumes for use in training jobs launched by hyperparameter tuning jobs. `HyperParameterTuningResourceConfig` is similar to `ResourceConfig`, but has the additional `InstanceConfigs` and `AllocationStrategy` fields to allow for flexible instance management. Specify one or more instance types, count, and the allocation strategy for instance selection.<br>Note:<br>`HyperParameterTuningResourceConfig` supports the capabilities of `ResourceConfig` with the exception of `KeepAlivePeriodInSeconds`. Hyperparameter tuning jobs use warm pools by default, which reuse clusters between training jobs.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `InstanceType` | [TrainingInstanceType](shapes-10.md#traininginstancetype) | no |  | The instance type used to run hyperparameter optimization tuning jobs. See [descriptions of instance types](https://docs.aws.amazon.com/sagemaker/latest/dg/notebooks-available-instance-types.html) for more information. |
| `InstanceCount` | integer | no | range 0.. | The number of compute instances of type `InstanceType` to use. For [distributed training](https://docs.aws.amazon.com/sagemaker/latest/dg/data-parallel-use-api.html), select a value greater than 1. |
| `VolumeSizeInGB` | integer | no | range 0.. | The volume size in GB for the storage volume to be used in processing hyperparameter optimization jobs (optional). These volumes store model artifacts, incremental states and optionally, scratch space for training algorithms. Do not provide a value for this parameter if a value for `InstanceConfigs` is also specified.<br>Some instance types have a fixed total local storage size. If you select one of these instances for training, `VolumeSizeInGB` cannot be greater than this total size. For a list of instance types with local instance storage and their sizes, see [instance store volumes](http://aws.amazon.com/releasenotes/host-instance-storage-volumes-table/).<br>Note:<br>SageMaker supports only the [General Purpose SSD (gp2)](https://docs.aws.amazon.com/AWSEC2/latest/UserGuide/ebs-volume-types.html) storage volume type. |
| `VolumeKmsKeyId` | string | no | length 0..2048; pattern `^[a-zA-Z0-9:/_-]*$` | A key used by Amazon Web Services Key Management Service to encrypt data on the storage volume attached to the compute instances used to run the training job. You can use either of the following formats to specify a key.<br>KMS Key ID:<br>`"1234abcd-12ab-34cd-56ef-1234567890ab"`<br>Amazon Resource Name (ARN) of a KMS key:<br>`"arn:aws:kms:us-west-2:111122223333:key/1234abcd-12ab-34cd-56ef-1234567890ab"`<br>Some instances use local storage, which use a [hardware module to encrypt](https://docs.aws.amazon.com/AWSEC2/latest/UserGuide/ssd-instance-store.html) storage volumes. If you choose one of these instance types, you cannot request a `VolumeKmsKeyId`. For a list of instance types that use local storage, see [instance store volumes](http://aws.amazon.com/releasenotes/host-instance-storage-volumes-table/). For more information about Amazon Web Services Key Management Service, see [KMS encryption](https://docs.aws.amazon.com/sagemaker/latest/dg/sms-security-kms-permissions.html) for more information. |
| `AllocationStrategy` | [HyperParameterTuningAllocationStrategy](shapes-4.md#hyperparametertuningallocationstrategy) | no |  | The strategy that determines the order of preference for resources specified in `InstanceConfigs` used in hyperparameter optimization. |
| `InstanceConfigs` | list<[HyperParameterTuningInstanceConfig](shapes-10.md#hyperparametertuninginstanceconfig)> | no | length 1..6 | A list containing the configuration(s) for one or more resources for processing hyperparameter jobs. These resources include compute instances and storage volumes to use in model training jobs launched by hyperparameter tuning jobs. The `AllocationStrategy` controls the order in which multiple configurations provided in `InstanceConfigs` are used.<br>Note:<br>If you only want to use a single instance configuration inside the `HyperParameterTuningResourceConfig` API, do not provide a value for `InstanceConfigs`. Instead, use `InstanceType`, `VolumeSizeInGB` and `InstanceCount`. If you use `InstanceConfigs`, do not provide values for `InstanceType`, `VolumeSizeInGB` or `InstanceCount`. |

### InstanceGroup

- Kind: structure
- Defines an instance group for heterogeneous cluster training. When requesting a training job using the [CreateTrainingJob](https://docs.aws.amazon.com/sagemaker/latest/APIReference/API_CreateTrainingJob.html) API, you can configure multiple instance groups .

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `InstanceType` | [TrainingInstanceType](shapes-10.md#traininginstancetype) | yes |  | Specifies the instance type of the instance group. |
| `InstanceCount` | integer | yes | range 0.. | Specifies the number of instances of the instance group. |
| `InstanceGroupName` | string | yes | length 1..64; pattern `^.+$` | Specifies the name of the instance group. |

### InstancePreference

- Kind: structure
- A candidate instance type preference in an `InstancePreferences` list.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `InstanceType` | [TrainingInstanceType](shapes-10.md#traininginstancetype) | yes |  | The ML compute instance type. An instance type can appear only once in an `InstancePreferences` list. |
| `InstanceCount` | integer | no | range 0.. | The number of instances to launch if this instance type is selected. Specify the instance count for the training job in one of the following two ways:<br>- Per preference – Set `InstanceCount` on every preference in the `InstancePreferences` list and don't set `ResourceConfig$InstanceCount`. Use this when each instance type needs a different number of instances to deliver equivalent compute.<br>- One count for the job – Set `ResourceConfig$InstanceCount` and omit it from every preference. SageMaker applies this to all instance types in the list.<br>For example, in a list of five preferences, either all five specify `InstanceCount` or none of them do. SageMaker rejects requests that set `InstanceCount` on only some preferences, that set it both per preference and in `ResourceConfig`, or that omit it in both places. |
| `TrainingPlanArns` | list<string> | no | length 1..1 | The Amazon Resource Name (ARN) of a training plan to use if this instance type is selected. The plan's instance type must match `InstanceType`. A preference with a training plan uses that plan's reserved capacity; a preference without one uses on-demand capacity. Per-preference `TrainingPlanArns` is mutually exclusive with the job-level `TrainingPlanArn` in `ResourceConfig`. |

### Job

- Kind: structure
- The properties of a job returned by the [Search](https://docs.aws.amazon.com/sagemaker/latest/APIReference/API_Search.html) API.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `JobName` | string | no | length 1..63; pattern `^[a-zA-Z0-9](-*[a-zA-Z0-9]){0,62}$` | The name of the job. |
| `JobArn` | string | no | length 0..256; pattern `^arn:(aws[a-z\-]*):sagemaker:[a-z0-9\-]+:[0-9]{12}:job/[a-zA-Z0-9]+/[a-zA-Z0-9](-*[a-zA-Z0-9]){0,62}$` | The Amazon Resource Name (ARN) of the job. |
| `RoleArn` | string | no | length 20..2048; pattern `^arn:aws[a-z\-]*:iam::\d{12}:role/?[a-zA-Z_0-9+=,.@\-_/]+$` | The ARN of the IAM role associated with the job. |
| `JobCategory` | [JobCategory](shapes-5.md#jobcategory) | no |  | The category of the job. |
| `JobConfigSchemaVersion` | string | no | length 5..16; pattern `^\d+\.\d+\.\d+$` | The schema version used for the job configuration document. |
| `JobConfigDocument` | string | no | length 1..262144 | The JSON configuration document for the job. |
| `CreationTime` | timestamp | no |  | The date and time that the job was created. |
| `LastModifiedTime` | timestamp | no |  | The date and time that the job was last modified. |
| `EndTime` | timestamp | no |  | The date and time that the job ended. |
| `JobStatus` | [JobStatus](shapes-5.md#jobstatus) | no |  | The current status of the job. |
| `SecondaryStatus` | [JobSecondaryStatus](shapes-5.md#jobsecondarystatus) | no |  | The detailed secondary status of the job, providing more granular information about the job's progress. |
| `SecondaryStatusTransitions` | list<[JobSecondaryStatusTransition](shapes-5.md#jobsecondarystatustransition)> | no | length 0..100 | A list of secondary status transitions for the job, with timestamps and optional status messages. |
| `FailureReason` | string | no | length 0..1024 | If the job failed, the reason it failed. |
| `Tags` | list<[Tag](shapes-10.md#tag)> | no | length 0..50 | The tags associated with the job. |

### MetricSpecification

- Kind: union
- An object containing information about a metric.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Predefined` | [PredefinedMetricSpecification](shapes-7.md#predefinedmetricspecification) | no |  | Information about a predefined metric. |
| `Customized` | [CustomizedMetricSpecification](shapes-10.md#customizedmetricspecification) | no |  | Information about a customized metric. |

### OfflineStoreConfig

- Kind: structure
- The configuration of an `OfflineStore`.<br>Provide an `OfflineStoreConfig` in a request to `CreateFeatureGroup` to create an `OfflineStore`.<br>To encrypt an `OfflineStore` using at rest data encryption, specify Amazon Web Services Key Management Service (KMS) key ID, or `KMSKeyId`, in `S3StorageConfig`.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `S3StorageConfig` | [S3StorageConfig](shapes-9.md#s3storageconfig) | yes |  | The Amazon Simple Storage (Amazon S3) location of `OfflineStore`. |
| `DisableGlueTableCreation` | boolean | no |  | Set to `True` to disable the automatic creation of an Amazon Web Services Glue table when configuring an `OfflineStore`. If set to `True` and `DataCatalogConfig` is provided, Feature Store associates the provided catalog configuration with the feature group without creating a table. In this case, you are responsible for creating and managing the Glue table. If set to `True` without `DataCatalogConfig`, no Glue table is created or associated with the feature group. The `Iceberg` table format is only supported when this is set to `False`.<br>If set to `False` and `DataCatalogConfig` is provided, Feature Store creates the table using the specified names. If set to `False` without `DataCatalogConfig`, Feature Store auto-generates the table name following [Athena's naming recommendations](https://docs.aws.amazon.com/athena/latest/ug/tables-databases-columns-names.html). This applies to both Glue and Apache Iceberg table formats.<br>The default value is `False`. |
| `DataCatalogConfig` | [DataCatalogConfig](shapes-3.md#datacatalogconfig) | no |  | The meta data of the Glue table for the `OfflineStore`. If not provided, Feature Store auto-generates the table name, database, and catalog when the `OfflineStore` is created. You can optionally provide this configuration to specify custom values. This applies to both Glue and Apache Iceberg table formats. |
| `TableFormat` | [TableFormat](shapes-10.md#tableformat) | no |  | Format for the offline store table. Supported formats are Glue (Default) and [Apache Iceberg](https://iceberg.apache.org/). |

### OutputConfig

- Kind: structure
- Contains information about the output location for the compiled model and the target device that the model runs on. `TargetDevice` and `TargetPlatform` are mutually exclusive, so you need to choose one between the two to specify your target device or platform. If you cannot find your device you want to use from the `TargetDevice` list, use `TargetPlatform` to describe the platform of your edge device and `CompilerOptions` if there are specific settings that are required or recommended to use for particular TargetPlatform.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `S3OutputLocation` | string | yes | length 0..1024; pattern `^(https\|s3)://([^/]+)/?(.*)$` | Identifies the S3 bucket where you want Amazon SageMaker AI to store the model artifacts. For example, `s3://bucket-name/key-name-prefix`. |
| `TargetDevice` | [TargetDevice](shapes-10.md#targetdevice) | no |  | Identifies the target device or the machine learning instance that you want to run your model on after the compilation has completed. Alternatively, you can specify OS, architecture, and accelerator using [TargetPlatform](https://docs.aws.amazon.com/sagemaker/latest/APIReference/API_TargetPlatform.html) fields. It can be used instead of `TargetPlatform`.<br>Note:<br>Currently `ml_trn1` is available only in US East (N. Virginia) Region, and `ml_inf2` is available only in US East (Ohio) Region. |
| `TargetPlatform` | [TargetPlatform](shapes-10.md#targetplatform) | no |  | Contains information about a target platform that you want your model to run on, such as OS, architecture, and accelerators. It is an alternative of `TargetDevice`.<br>The following examples show how to configure the `TargetPlatform` and `CompilerOptions` JSON strings for popular target platforms:<br>- Raspberry Pi 3 Model B+<br>`"TargetPlatform": {"Os": "LINUX", "Arch": "ARM_EABIHF"},`<br>`"CompilerOptions": {'mattr': ['+neon']}`<br>- Jetson TX2<br>`"TargetPlatform": {"Os": "LINUX", "Arch": "ARM64", "Accelerator": "NVIDIA"},`<br>`"CompilerOptions": {'gpu-code': 'sm_62', 'trt-ver': '6.0.1', 'cuda-ver': '10.0'}`<br>- EC2 m5.2xlarge instance OS<br>`"TargetPlatform": {"Os": "LINUX", "Arch": "X86_64", "Accelerator": "NVIDIA"},`<br>`"CompilerOptions": {'mcpu': 'skylake-avx512'}`<br>- RK3399<br>`"TargetPlatform": {"Os": "LINUX", "Arch": "ARM64", "Accelerator": "MALI"}`<br>- ARMv7 phone (CPU)<br>`"TargetPlatform": {"Os": "ANDROID", "Arch": "ARM_EABI"},`<br>`"CompilerOptions": {'ANDROID_PLATFORM': 25, 'mattr': ['+neon']}`<br>- ARMv8 phone (CPU)<br>`"TargetPlatform": {"Os": "ANDROID", "Arch": "ARM64"},`<br>`"CompilerOptions": {'ANDROID_PLATFORM': 29}` |
| `CompilerOptions` | string | no | length 3..1024; pattern `.*` | Specifies additional parameters for compiler options in JSON format. The compiler options are `TargetPlatform` specific. It is required for NVIDIA accelerators and highly recommended for CPU compilations. For any other cases, it is optional to specify `CompilerOptions.`<br>- `DTYPE`: Specifies the data type for the input. When compiling for `ml_*` (except for `ml_inf`) instances using PyTorch framework, provide the data type (dtype) of the model's input. `"float32"` is used if `"DTYPE"` is not specified. Options for data type are:<br>- float32: Use either `"float"` or `"float32"`.<br>- int64: Use either `"int64"` or `"long"`.<br>For example, `{"dtype" : "float32"}`.<br>- `CPU`: Compilation for CPU supports the following compiler options.<br>- `mcpu`: CPU micro-architecture. For example, `{'mcpu': 'skylake-avx512'}`<br>- `mattr`: CPU flags. For example, `{'mattr': ['+neon', '+vfpv4']}`<br>- `ARM`: Details of ARM CPU compilations.<br>- `NEON`: NEON is an implementation of the Advanced SIMD extension used in ARMv7 processors.<br>For example, add `{'mattr': ['+neon']}` to the compiler options if compiling for ARM 32-bit platform with the NEON support.<br>- `NVIDIA`: Compilation for NVIDIA GPU supports the following compiler options.<br>- `gpu_code`: Specifies the targeted architecture.<br>- `trt-ver`: Specifies the TensorRT versions in x.y.z. format.<br>- `cuda-ver`: Specifies the CUDA version in x.y format.<br>For example, `{'gpu-code': 'sm_72', 'trt-ver': '6.0.1', 'cuda-ver': '10.1'}`<br>- `ANDROID`: Compilation for the Android OS supports the following compiler options:<br>- `ANDROID_PLATFORM`: Specifies the Android API levels. Available levels range from 21 to 29. For example, `{'ANDROID_PLATFORM': 28}`.<br>- `mattr`: Add `{'mattr': ['+neon']}` to compiler options if compiling for ARM 32-bit platform with NEON support.<br>- `INFERENTIA`: Compilation for target ml_inf1 uses compiler options passed in as a JSON string. For example, `"CompilerOptions": "\"--verbose 1 --num-neuroncores 2 -O2\""`.<br>For information about supported compiler options, see [Neuron Compiler CLI Reference Guide](https://awsdocs-neuron.readthedocs-hosted.com/en/latest/compiler/neuronx-cc/api-reference-guide/neuron-compiler-cli-reference-guide.html).<br>- `CoreML`: Compilation for the CoreML [OutputConfig](https://docs.aws.amazon.com/sagemaker/latest/APIReference/API_OutputConfig.html) `TargetDevice` supports the following compiler options:<br>- `class_labels`: Specifies the classification labels file name inside input tar.gz file. For example, `{"class_labels": "imagenet_labels_1000.txt"}`. Labels inside the txt file should be separated by newlines. |
| `KmsKeyId` | string | no | length 0..2048; pattern `^[a-zA-Z0-9:/_-]*$` | The Amazon Web Services Key Management Service key (Amazon Web Services KMS) that Amazon SageMaker AI uses to encrypt your output models with Amazon S3 server-side encryption after compilation job. If you don't provide a KMS key ID, Amazon SageMaker AI uses the default KMS key for Amazon S3 for your role's account. For more information, see [KMS-Managed Encryption Keys](https://docs.aws.amazon.com/AmazonS3/latest/userguide/UsingKMSEncryption.html) in the Amazon Simple Storage Service Developer Guide.<br>The KmsKeyId can be any of the following formats:<br>- Key ID: `1234abcd-12ab-34cd-56ef-1234567890ab`<br>- Key ARN: `arn:aws:kms:us-west-2:111122223333:key/1234abcd-12ab-34cd-56ef-1234567890ab`<br>- Alias name: `alias/ExampleAlias`<br>- Alias name ARN: `arn:aws:kms:us-west-2:111122223333:alias/ExampleAlias` |

### RecommendationJobInputConfig

- Kind: structure
- The input configuration of the recommendation job.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `ModelPackageVersionArn` | string | no | length 1..2048; pattern `^arn:aws[a-z\-]*:sagemaker:[a-z0-9\-]{9,16}:[0-9]{12}:model-package/[\S]{1,2048}$` | The Amazon Resource Name (ARN) of a versioned model package. |
| `ModelName` | string | no | length 0..63; pattern `^[a-zA-Z0-9]([\-a-zA-Z0-9]*[a-zA-Z0-9])?$` | The name of the created model. |
| `JobDurationInSeconds` | integer | no | range 1.. | Specifies the maximum duration of the job, in seconds. The maximum value is 18,000 seconds. |
| `TrafficPattern` | [TrafficPattern](shapes-10.md#trafficpattern) | no |  | Specifies the traffic pattern of the job. |
| `ResourceLimit` | [RecommendationJobResourceLimit](shapes-8.md#recommendationjobresourcelimit) | no |  | Defines the resource limit of the job. |
| `EndpointConfigurations` | list<[EndpointInputConfiguration](shapes-8.md#endpointinputconfiguration)> | no | length 1..10 | Specifies the endpoint configuration to use for a job. |
| `VolumeKmsKeyId` | string | no | length 0..2048; pattern `^[a-zA-Z0-9:/_-]*$` | The Amazon Resource Name (ARN) of a Amazon Web Services Key Management Service (Amazon Web Services KMS) key that Amazon SageMaker uses to encrypt data on the storage volume attached to the ML compute instance that hosts the endpoint. This key will be passed to SageMaker Hosting for endpoint creation.<br>The SageMaker execution role must have `kms:CreateGrant` permission in order to encrypt data on the storage volume of the endpoints created for inference recommendation. The inference recommendation job will fail asynchronously during endpoint configuration creation if the role passed does not have `kms:CreateGrant` permission.<br>The `KmsKeyId` can be any of the following formats:<br>- // KMS Key ID<br>`"1234abcd-12ab-34cd-56ef-1234567890ab"`<br>- // Amazon Resource Name (ARN) of a KMS Key<br>`"arn:aws:kms:<region>:<account>:key/<key-id-12ab-34cd-56ef-1234567890ab>"`<br>- // KMS Key Alias<br>`"alias/ExampleAlias"`<br>- // Amazon Resource Name (ARN) of a KMS Key Alias<br>`"arn:aws:kms:<region>:<account>:alias/<ExampleAlias>"`<br>For more information about key identifiers, see [Key identifiers (KeyID)](https://docs.aws.amazon.com/kms/latest/developerguide/concepts.html#key-id-key-id) in the Amazon Web Services Key Management Service (Amazon Web Services KMS) documentation. |
| `ContainerConfig` | [RecommendationJobContainerConfig](shapes-8.md#recommendationjobcontainerconfig) | no |  | Specifies mandatory fields for running an Inference Recommender job. The fields specified in `ContainerConfig` override the corresponding fields in the model package. |
| `Endpoints` | list<[EndpointInfo](shapes-3.md#endpointinfo)> | no | length 0..1 | Existing customer endpoints on which to run an Inference Recommender job. |
| `VpcConfig` | [RecommendationJobVpcConfig](shapes-8.md#recommendationjobvpcconfig) | no |  | Inference Recommender provisions SageMaker endpoints with access to VPC in the inference recommendation job. |

### ResourceConfig

- Kind: structure
- Describes the resources, including machine learning (ML) compute instances and ML storage volumes, to use for model training.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `InstanceType` | [TrainingInstanceType](shapes-10.md#traininginstancetype) | no |  | The ML compute instance type. |
| `InstanceCount` | integer | no | range 0.. | The number of ML compute instances to use. For distributed training, provide a value greater than 1. |
| `VolumeSizeInGB` | integer | no | range 0.. | The size of the ML storage volume that you want to provision.<br>SageMaker automatically selects the volume size for serverless training jobs. You cannot customize this setting.<br>ML storage volumes store model artifacts and incremental states. Training algorithms might also use the ML storage volume for scratch space. If you want to store the training data in the ML storage volume, choose `File` as the `TrainingInputMode` in the algorithm specification.<br>When using an ML instance with [NVMe SSD volumes](https://docs.aws.amazon.com/AWSEC2/latest/UserGuide/ssd-instance-store.html#nvme-ssd-volumes), SageMaker doesn't provision Amazon EBS General Purpose SSD (gp2) storage. Available storage is fixed to the NVMe-type instance's storage capacity. SageMaker configures storage paths for training datasets, checkpoints, model artifacts, and outputs to use the entire capacity of the instance storage. For example, ML instance families with the NVMe-type instance storage include `ml.p4d`, `ml.g4dn`, and `ml.g5`.<br>When using an ML instance with the EBS-only storage option and without instance storage, you must define the size of EBS volume through `VolumeSizeInGB` in the `ResourceConfig` API. For example, ML instance families that use EBS volumes include `ml.c5` and `ml.p2`.<br>To look up instance types and their instance storage types and volumes, see [Amazon EC2 Instance Types](http://aws.amazon.com/ec2/instance-types/).<br>To find the default local paths defined by the SageMaker training platform, see [Amazon SageMaker Training Storage Folders for Training Datasets, Checkpoints, Model Artifacts, and Outputs](https://docs.aws.amazon.com/sagemaker/latest/dg/model-train-storage.html). |
| `VolumeKmsKeyId` | string | no | length 0..2048; pattern `^[a-zA-Z0-9:/_-]*$` | The Amazon Web Services KMS key that SageMaker uses to encrypt data on the storage volume attached to the ML compute instance(s) that run the training job.<br>Note:<br>Certain Nitro-based instances include local storage, dependent on the instance type. Local storage volumes are encrypted using a hardware module on the instance. You can't request a `VolumeKmsKeyId` when using an instance type with local storage.<br>For a list of instance types that support local instance storage, see [Instance Store Volumes](https://docs.aws.amazon.com/AWSEC2/latest/UserGuide/InstanceStorage.html#instance-store-volumes).<br>For more information about local instance storage encryption, see [SSD Instance Store Volumes](https://docs.aws.amazon.com/AWSEC2/latest/UserGuide/ssd-instance-store.html).<br>The `VolumeKmsKeyId` can be in any of the following formats:<br>- // KMS Key ID<br>`"1234abcd-12ab-34cd-56ef-1234567890ab"`<br>- // Amazon Resource Name (ARN) of a KMS Key<br>`"arn:aws:kms:us-west-2:111122223333:key/1234abcd-12ab-34cd-56ef-1234567890ab"` |
| `KeepAlivePeriodInSeconds` | integer | no | range 0..21600 | The duration of time in seconds to retain configured resources in a warm pool for subsequent training jobs. |
| `InstanceGroups` | list<[InstanceGroup](shapes-10.md#instancegroup)> | no | length 0..5 | The configuration of a heterogeneous cluster in JSON format. |
| `TrainingPlanArn` | string | no | length 50..2048; pattern `^arn:aws[a-z\-]*:sagemaker:[a-z0-9\-]*:[0-9]{12}:training-plan/` | The Amazon Resource Name (ARN); of the training plan to use for this resource configuration. |
| `InstancePlacementConfig` | [InstancePlacementConfig](shapes-7.md#instanceplacementconfig) | no |  | Configuration for how training job instances are placed and allocated within UltraServers. Only applicable for UltraServer capacity. |
| `InstancePreferences` | list<[InstancePreference](shapes-10.md#instancepreference)> | no | length 1..5 | An ordered list of ML compute instance types for the training job, in priority order. SageMaker launches the training job on the first instance type in the list that has available capacity. If capacity is insufficient, SageMaker evaluates the next instance type in the preferred list. Exactly one instance type is selected for the job.<br>`InstancePreferences` is mutually exclusive with `InstanceType`, `InstanceGroups`, `InstancePlacementConfig`, and `EnableManagedSpotTraining`, and supports only Flexible Training Plans (FTP) and On-Demand capacity. |
| `SelectedInstanceType` | [TrainingInstanceType](shapes-10.md#traininginstancetype) | no |  | The instance type that SageMaker selected for the job from the provided `InstancePreferences`. The job is billed for this instance type and count. Returned by `[DescribeTrainingJob](https://docs.aws.amazon.com/sagemaker/latest/APIReference/API_DescribeTrainingJob.html)` after an instance type is selected. This field is read-only and isn't accepted in `CreateTrainingJob` requests. |
| `SelectedInstanceCount` | integer | no | range 0.. | The number of instances of `SelectedInstanceType` that the training job launched with. The job is billed for this instance type and count. Returned by `DescribeTrainingJob` after an instance type is selected. This field is read-only and isn't accepted in `CreateTrainingJob` requests. |

### ScalingPolicy

- Kind: union
- An object containing a recommended scaling policy.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `TargetTracking` | [TargetTrackingScalingPolicyConfiguration](shapes-10.md#targettrackingscalingpolicyconfiguration) | no |  | A target tracking scaling policy. Includes support for predefined or customized metrics. |

### StageStatus

- Kind: enum

| Value | Description |
|---|---|
| `CREATING` |  |
| `READYTODEPLOY` |  |
| `STARTING` |  |
| `INPROGRESS` |  |
| `DEPLOYED` |  |
| `FAILED` |  |
| `STOPPING` |  |
| `STOPPED` |  |

### Stairs

- Kind: structure
- Defines the stairs traffic pattern for an Inference Recommender load test. This pattern type consists of multiple steps where the number of users increases at each step.<br>Specify either the stairs or phases traffic pattern.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `DurationInSeconds` | integer | no | range 1.. | Defines how long each traffic step should be. |
| `NumberOfSteps` | integer | no | range 1.. | Specifies how many steps to perform during traffic. |
| `UsersPerStep` | integer | no | range 1..3 | Specifies how many new users to spawn in each step. |

### Statistic

- Kind: enum

| Value | Description |
|---|---|
| `Average` |  |
| `Minimum` |  |
| `Maximum` |  |
| `SampleCount` |  |
| `Sum` |  |

### StepStatus

- Kind: enum

| Value | Description |
|---|---|
| `Starting` |  |
| `Executing` |  |
| `Stopping` |  |
| `Stopped` |  |
| `Failed` |  |
| `Succeeded` |  |

### StoppingCondition

- Kind: structure
- Specifies a limit to how long a job can run. When the job reaches the time limit, SageMaker ends the job. Use this API to cap costs.<br>To stop a training job, SageMaker sends the algorithm the `SIGTERM` signal, which delays job termination for 120 seconds. Algorithms can use this 120-second window to save the model artifacts, so the results of training are not lost.<br>The training algorithms provided by SageMaker automatically save the intermediate results of a model training job when possible. This attempt to save artifacts is only a best effort case as model might not be in a state from which it can be saved. For example, if training has just started, the model might not be ready to save. When saved, this intermediate data is a valid model artifact. You can use it to create a model with `CreateModel`.<br>Note:<br>The Neural Topic Model (NTM) currently does not support saving intermediate model artifacts. When training NTMs, make sure that the maximum runtime is sufficient for the training job to complete.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `MaxRuntimeInSeconds` | integer | no | range 1.. | The maximum length of time, in seconds, that a training or compilation job can run before it is stopped.<br>For compilation jobs, if the job does not complete during this time, a `TimeOut` error is generated. We recommend starting with 900 seconds and increasing as necessary based on your model.<br>For all other jobs, if the job does not complete during this time, SageMaker ends the job. When `RetryStrategy` is specified in the job request, `MaxRuntimeInSeconds` specifies the maximum time for all of the attempts in total, not each individual attempt. The default value is 1 day. The maximum value is 28 days.<br>The maximum time that a `TrainingJob` can run in total, including any time spent publishing metrics or archiving and uploading models after it has been stopped, is 30 days. |
| `MaxWaitTimeInSeconds` | integer | no | range 1.. | The maximum length of time, in seconds, that a managed Spot training job has to complete. It is the amount of time spent waiting for Spot capacity plus the amount of time the job can run. It must be equal to or greater than `MaxRuntimeInSeconds`. If the job does not complete during this time, SageMaker ends the job.<br>When `RetryStrategy` is specified in the job request, `MaxWaitTimeInSeconds` specifies the maximum time for all of the attempts in total, not each individual attempt. |
| `MaxPendingTimeInSeconds` | integer | no | range 1800..2419200 | The maximum length of time, in seconds, that a training or compilation job can be pending before it is stopped.<br>Note:<br>When working with training jobs that use capacity from [training plans](https://docs.aws.amazon.com/sagemaker/latest/dg/reserve-capacity-with-training-plans.html), not all `Pending` job states count against the `MaxPendingTimeInSeconds` limit. The following scenarios do not increment the `MaxPendingTimeInSeconds` counter:<br>- The plan is in a `Scheduled` state: Jobs queued (in `Pending` status) before a plan's start date (waiting for scheduled start time)<br>- Between capacity reservations: Jobs temporarily back to `Pending` status between two capacity reservation periods<br>`MaxPendingTimeInSeconds` only increments when jobs are actively waiting for capacity in an `Active` plan.<br>Note:<br>- `MaxPendingTimeInSeconds` takes effect only for jobs that request accelerated computing instance types, such as instances in the `ml.p`, `ml.g`, and `ml.trn` families. It has no effect on jobs that request CPU-only instance types.<br>- If the job specifies `InstancePreferences`, `MaxPendingTimeInSeconds` bounds the total time SageMaker spends working through your list of instance types. It is not applied per instance type preference, and takes effect only when the list includes at least one accelerated computing instance type. |

### StorageType

- Kind: enum

| Value | Description |
|---|---|
| `Standard` |  |
| `Standard_V2` |  |
| `InMemory` |  |

### StudioLifecycleConfigAppType

- Kind: enum

| Value | Description |
|---|---|
| `JupyterServer` |  |
| `KernelGateway` |  |
| `CodeEditor` |  |
| `JupyterLab` |  |

### StudioLifecycleConfigDetails

- Kind: structure
- Details of the Amazon SageMaker AI Studio Lifecycle Configuration.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `StudioLifecycleConfigArn` | string | no | length 0..256; pattern `^(arn:aws[a-z\-]*:sagemaker:[a-z0-9\-]*:[0-9]{12}:studio-lifecycle-config/.*\|None)$` | The Amazon Resource Name (ARN) of the Lifecycle Configuration. |
| `StudioLifecycleConfigName` | string | no | length 0..63; pattern `^[a-zA-Z0-9](-*[a-zA-Z0-9]){0,62}$` | The name of the Amazon SageMaker AI Studio Lifecycle Configuration. |
| `CreationTime` | timestamp | no |  | The creation time of the Amazon SageMaker AI Studio Lifecycle Configuration. |
| `LastModifiedTime` | timestamp | no |  | This value is equivalent to CreationTime because Amazon SageMaker AI Studio Lifecycle Configurations are immutable. |
| `StudioLifecycleConfigAppType` | [StudioLifecycleConfigAppType](shapes-10.md#studiolifecycleconfigapptype) | no |  | The App type to which the Lifecycle Configuration is attached. |

### StudioLifecycleConfigSortKey

- Kind: enum

| Value | Description |
|---|---|
| `CreationTime` |  |
| `LastModifiedTime` |  |
| `Name` |  |

### StudioWebPortal

- Kind: enum

| Value | Description |
|---|---|
| `ENABLED` |  |
| `DISABLED` |  |

### StudioWebPortalSettings

- Kind: structure
- Studio settings. If these settings are applied on a user level, they take priority over the settings applied on a domain level.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `HiddenMlTools` | list<[MlTools](shapes-6.md#mltools)> | no |  | The machine learning tools that are hidden from the Studio left navigation pane. |
| `HiddenAppTypes` | list<[AppType](shapes-1.md#apptype)> | no |  | The [Applications supported in Studio](https://docs.aws.amazon.com/sagemaker/latest/dg/studio-updated-apps.html) that are hidden from the Studio left navigation pane. |
| `HiddenInstanceTypes` | list<[AppInstanceType](shapes-1.md#appinstancetype)> | no |  | The instance types you are hiding from the Studio user interface. |
| `HiddenSageMakerImageVersionAliases` | list<[HiddenSageMakerImage](shapes-9.md#hiddensagemakerimage)> | no | length 0..5 | The version aliases you are hiding from the Studio user interface. |
| `ExecutionRoleSessionNameMode` | [ExecutionRoleSessionNameMode](shapes-4.md#executionrolesessionnamemode) | no |  | The execution role session name mode. If this value is set to `USER_IDENTITY`, the session name of the execution role corresponds to the user's identity. For IAM domains, the session name is the IAM session name used to generate the presigned URL. For IAM Identity Center domains, the session name is the username of the associated IAM Identity Center user. If this value is set to `STATIC` or is not set, the session name defaults to `SageMaker`. |
| `HiddenSpaceFeatures` | list<[SpaceFeature](shapes-12.md#spacefeature)> | no | length 0..3 | The space features that are hidden from the Studio user interface. Valid values:<br>- `RemoteAccess` - Hides the remote access option for a space.<br>- `QuickStartTemplates` - Hides the space templates.<br>- `SharedSpaceCreation` - Hides the option to create shared spaces.<br>Hiding a feature changes only what Studio displays. It does not restrict the corresponding API operations. |

### SubscribedWorkteam

- Kind: structure
- Describes a work team of a vendor that does the labelling job.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `WorkteamArn` | string | yes | length 0..256; pattern `^arn:aws[a-z\-]*:sagemaker:[a-z0-9\-]*:[0-9]{12}:workteam/` | The Amazon Resource Name (ARN) of the vendor that you have subscribed. |
| `MarketplaceTitle` | string | no | length 1..200; pattern `^.+$` | The title of the service provided by the vendor in the Amazon Marketplace. |
| `SellerName` | string | no |  | The name of the vendor in the Amazon Marketplace. |
| `MarketplaceDescription` | string | no | length 1..200; pattern `^.+$` | The description of the vendor from the Amazon Marketplace. |
| `ListingId` | string | no |  | Marketplace product listing ID. |

### SuggestionQuery

- Kind: structure
- Specified in the [GetSearchSuggestions](https://docs.aws.amazon.com/sagemaker/latest/APIReference/API_GetSearchSuggestions.html) request. Limits the property names that are included in the response.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `PropertyNameQuery` | [PropertyNameQuery](shapes-8.md#propertynamequery) | no |  | Defines a property name hint. Only property names that begin with the specified hint are included in the response. |

### TableFormat

- Kind: enum

| Value | Description |
|---|---|
| `Default` |  |
| `Glue` |  |
| `Iceberg` |  |

### TabularJobConfig

- Kind: structure
- The collection of settings used by an AutoML job V2 for the tabular problem type.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `CandidateGenerationConfig` | [CandidateGenerationConfig](shapes-2.md#candidategenerationconfig) | no |  | The configuration information of how model candidates are generated. |
| `CompletionCriteria` | [AutoMLJobCompletionCriteria](shapes-1.md#automljobcompletioncriteria) | no |  |  |
| `FeatureSpecificationS3Uri` | string | no | length 0..1024; pattern `^(https\|s3)://([^/]+)/?(.*)$` | A URL to the Amazon S3 data source containing selected features from the input data source to run an Autopilot job V2. You can input `FeatureAttributeNames` (optional) in JSON format as shown below:<br>`{ "FeatureAttributeNames":["col1", "col2", ...] }`.<br>You can also specify the data type of the feature (optional) in the format shown below:<br>`{ "FeatureDataTypes":{"col1":"numeric", "col2":"categorical" ... } }`<br>Note:<br>These column keys may not include the target column.<br>In ensembling mode, Autopilot only supports the following data types: `numeric`, `categorical`, `text`, and `datetime`. In HPO mode, Autopilot can support `numeric`, `categorical`, `text`, `datetime`, and `sequence`.<br>If only `FeatureDataTypes` is provided, the column keys (`col1`, `col2`,..) should be a subset of the column names in the input data.<br>If both `FeatureDataTypes` and `FeatureAttributeNames` are provided, then the column keys should be a subset of the column names provided in `FeatureAttributeNames`.<br>The key name `FeatureAttributeNames` is fixed. The values listed in `["col1", "col2", ...]` are case sensitive and should be a list of strings containing unique values that are a subset of the column names in the input data. The list of columns provided must not include the target column. |
| `Mode` | [AutoMLMode](shapes-1.md#automlmode) | no |  | The method that Autopilot uses to train the data. You can either specify the mode manually or let Autopilot choose for you based on the dataset size by selecting `AUTO`. In `AUTO` mode, Autopilot chooses `ENSEMBLING` for datasets smaller than 100 MB, and `HYPERPARAMETER_TUNING` for larger ones.<br>The `ENSEMBLING` mode uses a multi-stack ensemble model to predict classification and regression tasks directly from your dataset. This machine learning mode combines several base models to produce an optimal predictive model. It then uses a stacking ensemble method to combine predictions from contributing members. A multi-stack ensemble model can provide better performance over a single model by combining the predictive capabilities of multiple models. See [Autopilot algorithm support](https://docs.aws.amazon.com/sagemaker/latest/dg/autopilot-model-support-validation.html#autopilot-algorithm-support) for a list of algorithms supported by `ENSEMBLING` mode.<br>The `HYPERPARAMETER_TUNING` (HPO) mode uses the best hyperparameters to train the best version of a model. HPO automatically selects an algorithm for the type of problem you want to solve. Then HPO finds the best hyperparameters according to your objective metric. See [Autopilot algorithm support](https://docs.aws.amazon.com/sagemaker/latest/dg/autopilot-model-support-validation.html#autopilot-algorithm-support) for a list of algorithms supported by `HYPERPARAMETER_TUNING` mode. |
| `GenerateCandidateDefinitionsOnly` | boolean | no |  | Generates possible candidates without training the models. A model candidate is a combination of data preprocessors, algorithms, and algorithm parameter settings. |
| `ProblemType` | [ProblemType](shapes-7.md#problemtype) | no |  | The type of supervised learning problem available for the model candidates of the AutoML job V2. For more information, see [SageMaker Autopilot problem types](https://docs.aws.amazon.com/sagemaker/latest/dg/autopilot-datasets-problem-types.html#autopilot-problem-types).<br>Note:<br>You must either specify the type of supervised learning problem in `ProblemType` and provide the [AutoMLJobObjective](https://docs.aws.amazon.com/sagemaker/latest/APIReference/API_CreateAutoMLJobV2.html#sagemaker-CreateAutoMLJobV2-request-AutoMLJobObjective) metric, or none at all. |
| `TargetAttributeName` | string | yes | length 1.. | The name of the target variable in supervised learning, usually represented by 'y'. |
| `SampleWeightAttributeName` | string | no | length 1..256; pattern `^[a-zA-Z0-9_-]+$` | If specified, this column name indicates which column of the dataset should be treated as sample weights for use by the objective metric during the training, evaluation, and the selection of the best model. This column is not considered as a predictive feature. For more information on Autopilot metrics, see [Metrics and validation](https://docs.aws.amazon.com/sagemaker/latest/dg/autopilot-metrics-validation.html).<br>Sample weights should be numeric, non-negative, with larger values indicating which rows are more important than others. Data points that have invalid or no weight value are excluded.<br>Support for sample weights is available in [Ensembling](https://docs.aws.amazon.com/sagemaker/latest/APIReference/API_AutoMLAlgorithmConfig.html) mode only. |

### TabularResolvedAttributes

- Kind: structure
- The resolved attributes specific to the tabular problem type.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `ProblemType` | [ProblemType](shapes-7.md#problemtype) | no |  | The type of supervised learning problem available for the model candidates of the AutoML job V2 (Binary Classification, Multiclass Classification, Regression). For more information, see [SageMaker Autopilot problem types](https://docs.aws.amazon.com/sagemaker/latest/dg/autopilot-datasets-problem-types.html#autopilot-problem-types). |

### Tag

- Kind: structure
- A tag object that consists of a key and an optional value, used to manage metadata for SageMaker Amazon Web Services resources.<br>You can add tags to notebook instances, training jobs, hyperparameter tuning jobs, batch transform jobs, models, labeling jobs, work teams, endpoint configurations, and endpoints. For more information on adding tags to SageMaker resources, see [AddTags](https://docs.aws.amazon.com/sagemaker/latest/APIReference/API_AddTags.html).<br>For more information on adding metadata to your Amazon Web Services resources with tagging, see [Tagging Amazon Web Services resources](https://docs.aws.amazon.com/general/latest/gr/aws_tagging.html). For advice on best practices for managing Amazon Web Services resources with tagging, see [Tagging Best Practices: Implement an Effective Amazon Web Services Resource Tagging Strategy](https://d1.awsstatic.com/whitepapers/aws-tagging-best-practices.pdf).

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Key` | string | yes | length 1..128; pattern `^([\p{L}\p{Z}\p{N}_.:/=+\-@]*)$` | The tag key. Tag keys must be unique per resource. |
| `Value` | string | yes | length 0..256; pattern `^([\p{L}\p{Z}\p{N}_.:/=+\-@]*)$` | The tag value. |

### TagPropagation

- Kind: enum

| Value | Description |
|---|---|
| `ENABLED` |  |
| `DISABLED` |  |

### TargetDevice

- Kind: enum

| Value | Description |
|---|---|
| `lambda` |  |
| `ml_m4` |  |
| `ml_m5` |  |
| `ml_m6g` |  |
| `ml_c4` |  |
| `ml_c5` |  |
| `ml_c6g` |  |
| `ml_p2` |  |
| `ml_p3` |  |
| `ml_g4dn` |  |
| `ml_inf1` |  |
| `ml_inf2` |  |
| `ml_trn1` |  |
| `ml_eia2` |  |
| `jetson_tx1` |  |
| `jetson_tx2` |  |
| `jetson_nano` |  |
| `jetson_xavier` |  |
| `rasp3b` |  |
| `rasp4b` |  |
| `imx8qm` |  |
| `deeplens` |  |
| `rk3399` |  |
| `rk3288` |  |
| `aisage` |  |
| `sbe_c` |  |
| `qcs605` |  |
| `qcs603` |  |
| `sitara_am57x` |  |
| `amba_cv2` |  |
| `amba_cv22` |  |
| `amba_cv25` |  |
| `x86_win32` |  |
| `x86_win64` |  |
| `coreml` |  |
| `jacinto_tda4vm` |  |
| `imx8mplus` |  |

### TargetPlatform

- Kind: structure
- Contains information about a target platform that you want your model to run on, such as OS, architecture, and accelerators. It is an alternative of `TargetDevice`.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Os` | [TargetPlatformOs](shapes-10.md#targetplatformos) | yes |  | Specifies a target platform OS.<br>- `LINUX`: Linux-based operating systems.<br>- `ANDROID`: Android operating systems. Android API level can be specified using the `ANDROID_PLATFORM` compiler option. For example, `"CompilerOptions": {'ANDROID_PLATFORM': 28}` |
| `Arch` | [TargetPlatformArch](shapes-10.md#targetplatformarch) | yes |  | Specifies a target platform architecture.<br>- `X86_64`: 64-bit version of the x86 instruction set.<br>- `X86`: 32-bit version of the x86 instruction set.<br>- `ARM64`: ARMv8 64-bit CPU.<br>- `ARM_EABIHF`: ARMv7 32-bit, Hard Float.<br>- `ARM_EABI`: ARMv7 32-bit, Soft Float. Used by Android 32-bit ARM platform. |
| `Accelerator` | [TargetPlatformAccelerator](shapes-10.md#targetplatformaccelerator) | no |  | Specifies a target platform accelerator (optional).<br>- `NVIDIA`: Nvidia graphics processing unit. It also requires `gpu-code`, `trt-ver`, `cuda-ver` compiler options<br>- `MALI`: ARM Mali graphics processor<br>- `INTEL_GRAPHICS`: Integrated Intel graphics |

### TargetPlatformAccelerator

- Kind: enum

| Value | Description |
|---|---|
| `INTEL_GRAPHICS` |  |
| `MALI` |  |
| `NVIDIA` |  |
| `NNA` |  |

### TargetPlatformArch

- Kind: enum

| Value | Description |
|---|---|
| `X86_64` |  |
| `X86` |  |
| `ARM64` |  |
| `ARM_EABI` |  |
| `ARM_EABIHF` |  |

### TargetPlatformOs

- Kind: enum

| Value | Description |
|---|---|
| `ANDROID` |  |
| `LINUX` |  |

### TargetTrackingScalingPolicyConfiguration

- Kind: structure
- A target tracking scaling policy. Includes support for predefined or customized metrics.<br>When using the [PutScalingPolicy](https://docs.aws.amazon.com/autoscaling/application/APIReference/API_PutScalingPolicy.html) API, this parameter is required when you are creating a policy with the policy type `TargetTrackingScaling`.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `MetricSpecification` | [MetricSpecification](shapes-10.md#metricspecification) | no |  | An object containing information about a metric. |
| `TargetValue` | double | no |  | The recommended target value to specify for the metric when creating a scaling policy. |

### TemplateProviderDetail

- Kind: structure
- Details about a template provider configuration and associated provisioning information.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `CfnTemplateProviderDetail` | [CfnTemplateProviderDetail](shapes-2.md#cfntemplateproviderdetail) | no |  | Details about a CloudFormation template provider configuration and associated provisioning information. |

### TensorBoardAppSettings

- Kind: structure
- The TensorBoard app settings.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `DefaultResourceSpec` | [ResourceSpec](shapes-8.md#resourcespec) | no |  | The default instance type and the Amazon Resource Name (ARN) of the SageMaker AI image created on the instance. |

### TensorBoardOutputConfig

- Kind: structure
- Configuration of storage locations for the Amazon SageMaker Debugger TensorBoard output data.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `LocalPath` | string | no | length 0..4096; pattern `.*` | Path to local storage location for tensorBoard output. Defaults to `/opt/ml/output/tensorboard`. |
| `S3OutputPath` | string | yes | length 0..1024; pattern `^(https\|s3)://([^/]+)/?(.*)$` | Path to Amazon S3 storage location for TensorBoard output. |

### TextClassificationJobConfig

- Kind: structure
- The collection of settings used by an AutoML job V2 for the text classification problem type.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `CompletionCriteria` | [AutoMLJobCompletionCriteria](shapes-1.md#automljobcompletioncriteria) | no |  | How long a job is allowed to run, or how many candidates a job is allowed to generate. |
| `ContentColumn` | string | yes | length 1..256 | The name of the column used to provide the sentences to be classified. It should not be the same as the target column. |
| `TargetLabelColumn` | string | yes | length 1..256 | The name of the column used to provide the class labels. It should not be same as the content column. |

### TextGenerationJobConfig

- Kind: structure
- The collection of settings used by an AutoML job V2 for the text generation problem type.<br>Note:<br>The text generation models that support fine-tuning in Autopilot are currently accessible exclusively in regions supported by Canvas. Refer to the documentation of Canvas for the [full list of its supported Regions](https://docs.aws.amazon.com/sagemaker/latest/dg/canvas.html).

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `CompletionCriteria` | [AutoMLJobCompletionCriteria](shapes-1.md#automljobcompletioncriteria) | no |  | How long a fine-tuning job is allowed to run. For `TextGenerationJobConfig` problem types, the `MaxRuntimePerTrainingJobInSeconds` attribute of `AutoMLJobCompletionCriteria` defaults to 72h (259200s). |
| `BaseModelName` | string | no | length 1..256; pattern `^[a-zA-Z0-9](-*[a-zA-Z0-9])*$` | The name of the base model to fine-tune. Autopilot supports fine-tuning a variety of large language models. For information on the list of supported models, see [Text generation models supporting fine-tuning in Autopilot](https://docs.aws.amazon.com/sagemaker/latest/dg/autopilot-llms-finetuning-models.html#autopilot-llms-finetuning-supported-llms). If no `BaseModelName` is provided, the default model used is Falcon7BInstruct. |
| `TextGenerationHyperParameters` | map<string, string> | no | length 0..30 | The hyperparameters used to configure and optimize the learning process of the base model. You can set any combination of the following hyperparameters for all base models. For more information on each supported hyperparameter, see [Optimize the learning process of your text generation models with hyperparameters](https://docs.aws.amazon.com/sagemaker/latest/dg/autopilot-llms-finetuning-set-hyperparameters.html).<br>- `"epochCount"`: The number of times the model goes through the entire training dataset. Its value should be a string containing an integer value within the range of "1" to "10".<br>- `"batchSize"`: The number of data samples used in each iteration of training. Its value should be a string containing an integer value within the range of "1" to "64".<br>- `"learningRate"`: The step size at which a model's parameters are updated during training. Its value should be a string containing a floating-point value within the range of "0" to "1".<br>- `"learningRateWarmupSteps"`: The number of training steps during which the learning rate gradually increases before reaching its target or maximum value. Its value should be a string containing an integer value within the range of "0" to "250".<br>Here is an example where all four hyperparameters are configured.<br>`{ "epochCount":"5", "learningRate":"0.5", "batchSize": "32", "learningRateWarmupSteps": "10" }` |
| `ModelAccessConfig` | [ModelAccessConfig](shapes-6.md#modelaccessconfig) | no |  |  |

### TextGenerationResolvedAttributes

- Kind: structure
- The resolved attributes specific to the text generation problem type.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `BaseModelName` | string | no | length 1..256; pattern `^[a-zA-Z0-9](-*[a-zA-Z0-9])*$` | The name of the base model to fine-tune. |

### ThroughputConfig

- Kind: structure
- Used to set feature group throughput configuration. There are two modes: `ON_DEMAND` and `PROVISIONED`. With on-demand mode, you are charged for data reads and writes that your application performs on your feature group. You do not need to specify read and write throughput because Feature Store accommodates your workloads as they ramp up and down. You can switch a feature group to on-demand only once in a 24 hour period. With provisioned throughput mode, you specify the read and write capacity per second that you expect your application to require, and you are billed based on those limits. Exceeding provisioned throughput will result in your requests being throttled.<br>Note: `PROVISIONED` throughput mode is supported only for feature groups that are offline-only, or use the [`Standard`](https://docs.aws.amazon.com/sagemaker/latest/APIReference/API_OnlineStoreConfig.html#sagemaker-Type-OnlineStoreConfig-StorageType) tier online store.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `ThroughputMode` | [ThroughputMode](shapes-10.md#throughputmode) | yes |  | The mode used for your feature group throughput: `ON_DEMAND` or `PROVISIONED`. |
| `ProvisionedReadCapacityUnits` | integer | no | range 0..10000000 | For provisioned feature groups with online store enabled, this indicates the read throughput you are billed for and can consume without throttling.<br>This field is not applicable for on-demand feature groups. |
| `ProvisionedWriteCapacityUnits` | integer | no | range 0..10000000 | For provisioned feature groups, this indicates the write throughput you are billed for and can consume without throttling.<br>This field is not applicable for on-demand feature groups. |

### ThroughputConfigDescription

- Kind: structure
- Active throughput configuration of the feature group. There are two modes: `ON_DEMAND` and `PROVISIONED`. With on-demand mode, you are charged for data reads and writes that your application performs on your feature group. You do not need to specify read and write throughput because Feature Store accommodates your workloads as they ramp up and down. You can switch a feature group to on-demand only once in a 24 hour period. With provisioned throughput mode, you specify the read and write capacity per second that you expect your application to require, and you are billed based on those limits. Exceeding provisioned throughput will result in your requests being throttled.<br>Note: `PROVISIONED` throughput mode is supported only for feature groups that are offline-only, or use the [`Standard`](https://docs.aws.amazon.com/sagemaker/latest/APIReference/API_OnlineStoreConfig.html#sagemaker-Type-OnlineStoreConfig-StorageType) tier online store.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `ThroughputMode` | [ThroughputMode](shapes-10.md#throughputmode) | yes |  | The mode used for your feature group throughput: `ON_DEMAND` or `PROVISIONED`. |
| `ProvisionedReadCapacityUnits` | integer | no | range 0..10000000 | For provisioned feature groups with online store enabled, this indicates the read throughput you are billed for and can consume without throttling.<br>This field is not applicable for on-demand feature groups. |
| `ProvisionedWriteCapacityUnits` | integer | no | range 0..10000000 | For provisioned feature groups, this indicates the write throughput you are billed for and can consume without throttling.<br>This field is not applicable for on-demand feature groups. |

### ThroughputConfigUpdate

- Kind: structure
- The new throughput configuration for the feature group. You can switch between on-demand and provisioned modes or update the read / write capacity of provisioned feature groups. You can switch a feature group to on-demand only once in a 24 hour period.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `ThroughputMode` | [ThroughputMode](shapes-10.md#throughputmode) | no |  | Target throughput mode of the feature group. Throughput update is an asynchronous operation, and the outcome should be monitored by polling `LastUpdateStatus` field in `DescribeFeatureGroup` response. You cannot update a feature group's throughput while another update is in progress. |
| `ProvisionedReadCapacityUnits` | integer | no | range 0..10000000 | For provisioned feature groups with online store enabled, this indicates the read throughput you are billed for and can consume without throttling. |
| `ProvisionedWriteCapacityUnits` | integer | no | range 0..10000000 | For provisioned feature groups, this indicates the write throughput you are billed for and can consume without throttling. |

### ThroughputMode

- Kind: enum

| Value | Description |
|---|---|
| `OnDemand` |  |
| `Provisioned` |  |

### TimeSeriesConfig

- Kind: structure
- The collection of components that defines the time-series.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `TargetAttributeName` | string | yes | length 1.. | The name of the column representing the target variable that you want to predict for each item in your dataset. The data type of the target variable must be numerical. |
| `TimestampAttributeName` | string | yes | length 1..256 | The name of the column indicating a point in time at which the target value of a given item is recorded. |
| `ItemIdentifierAttributeName` | string | yes | length 1..256 | The name of the column that represents the set of item identifiers for which you want to predict the target value. |
| `GroupingAttributeNames` | list<string> | no | length 1..5 | A set of columns names that can be grouped with the item identifier column to create a composite key for which a target value is predicted. |

### TimeSeriesForecastingJobConfig

- Kind: structure
- The collection of settings used by an AutoML job V2 for the time-series forecasting problem type.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `FeatureSpecificationS3Uri` | string | no | length 0..1024; pattern `^(https\|s3)://([^/]+)/?(.*)$` | A URL to the Amazon S3 data source containing additional selected features that complement the target, itemID, timestamp, and grouped columns set in `TimeSeriesConfig`. When not provided, the AutoML job V2 includes all the columns from the original dataset that are not already declared in `TimeSeriesConfig`. If provided, the AutoML job V2 only considers these additional columns as a complement to the ones declared in `TimeSeriesConfig`.<br>You can input `FeatureAttributeNames` (optional) in JSON format as shown below:<br>`{ "FeatureAttributeNames":["col1", "col2", ...] }`.<br>You can also specify the data type of the feature (optional) in the format shown below:<br>`{ "FeatureDataTypes":{"col1":"numeric", "col2":"categorical" ... } }`<br>Autopilot supports the following data types: `numeric`, `categorical`, `text`, and `datetime`.<br>Note:<br>These column keys must not include any column set in `TimeSeriesConfig`. |
| `CompletionCriteria` | [AutoMLJobCompletionCriteria](shapes-1.md#automljobcompletioncriteria) | no |  |  |
| `ForecastFrequency` | string | yes | length 1..5; pattern `^(1Y\|Y\|([1-9]\|1[0-1])M\|M\|[1-4]W\|W\|[1-6]D\|D\|([1-9]\|1[0-9]\|2[0-3])H\|H\|([1-9]\|[1-5][0-9])min)$` | The frequency of predictions in a forecast.<br>Valid intervals are an integer followed by Y (Year), M (Month), W (Week), D (Day), H (Hour), and min (Minute). For example, `1D` indicates every day and `15min` indicates every 15 minutes. The value of a frequency must not overlap with the next larger frequency. For example, you must use a frequency of `1H` instead of `60min`.<br>The valid values for each frequency are the following:<br>- Minute - 1-59<br>- Hour - 1-23<br>- Day - 1-6<br>- Week - 1-4<br>- Month - 1-11<br>- Year - 1 |
| `ForecastHorizon` | integer | yes | range 1.. | The number of time-steps that the model predicts. The forecast horizon is also called the prediction length. The maximum forecast horizon is the lesser of 500 time-steps or 1/4 of the time-steps in the dataset. |
| `ForecastQuantiles` | list<string> | no | length 1..5 | The quantiles used to train the model for forecasts at a specified quantile. You can specify quantiles from `0.01` (p1) to `0.99` (p99), by increments of 0.01 or higher. Up to five forecast quantiles can be specified. When `ForecastQuantiles` is not provided, the AutoML job uses the quantiles p10, p50, and p90 as default. |
| `Transformations` | [TimeSeriesTransformations](shapes-10.md#timeseriestransformations) | no |  | The transformations modifying specific attributes of the time-series, such as filling strategies for missing values. |
| `TimeSeriesConfig` | [TimeSeriesConfig](shapes-10.md#timeseriesconfig) | yes |  | The collection of components that defines the time-series. |
| `HolidayConfig` | list<[HolidayConfigAttributes](shapes-4.md#holidayconfigattributes)> | no | length 1..1 | The collection of holiday featurization attributes used to incorporate national holiday information into your forecasting model. |
| `CandidateGenerationConfig` | [CandidateGenerationConfig](shapes-2.md#candidategenerationconfig) | no |  |  |

### TimeSeriesForecastingSettings

- Kind: structure
- Time series forecast settings for the SageMaker Canvas application.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Status` | [FeatureStatus](shapes-4.md#featurestatus) | no |  | Describes whether time series forecasting is enabled or disabled in the Canvas application. |
| `AmazonForecastRoleArn` | string | no | length 20..2048; pattern `^arn:aws[a-z\-]*:iam::\d{12}:role/?[a-zA-Z_0-9+=,.@\-_/]+$` | The IAM role that Canvas passes to Amazon Forecast for time series forecasting. By default, Canvas uses the execution role specified in the `UserProfile` that launches the Canvas application. If an execution role is not specified in the `UserProfile`, Canvas uses the execution role specified in the Domain that owns the `UserProfile`. To allow time series forecasting, this IAM role should have the [AmazonSageMakerCanvasForecastAccess](https://docs.aws.amazon.com/sagemaker/latest/dg/security-iam-awsmanpol-canvas.html#security-iam-awsmanpol-AmazonSageMakerCanvasForecastAccess) policy attached and `forecast.amazonaws.com` added in the trust relationship as a service principal. |

### TimeSeriesTransformations

- Kind: structure
- Transformations allowed on the dataset. Supported transformations are `Filling` and `Aggregation`. `Filling` specifies how to add values to missing values in the dataset. `Aggregation` defines how to aggregate data that does not align with forecast frequency.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Filling` | map<string, map<[FillingType](shapes-4.md#fillingtype), string>> | no | length 1..50 | A key value pair defining the filling method for a column, where the key is the column name and the value is an object which defines the filling logic. You can specify multiple filling methods for a single column.<br>The supported filling methods and their corresponding options are:<br>- `frontfill`: `none` (Supported only for target column)<br>- `middlefill`: `zero`, `value`, `median`, `mean`, `min`, `max`<br>- `backfill`: `zero`, `value`, `median`, `mean`, `min`, `max`<br>- `futurefill`: `zero`, `value`, `median`, `mean`, `min`, `max`<br>To set a filling method to a specific value, set the fill parameter to the chosen filling method value (for example `"backfill" : "value"`), and define the filling value in an additional parameter prefixed with "\_value". For example, to set `backfill` to a value of `2`, you must include two parameters: `"backfill": "value"` and `"backfill_value":"2"`. |
| `Aggregation` | map<string, [AggregationTransformationValue](shapes-1.md#aggregationtransformationvalue)> | no | length 1..50 | A key value pair defining the aggregation method for a column, where the key is the column name and the value is the aggregation method.<br>The supported aggregation methods are `sum` (default), `avg`, `first`, `min`, `max`.<br>Note:<br>Aggregation is only supported for the target column. |

### TotalHits

- Kind: structure
- Represents the total number of matching results and indicates how accurate that count is.<br>The `Value` field provides the count, which may be exact or estimated. The `Relation` field indicates whether it's an exact figure or a lower bound. This helps understand the full scope of search results, especially when dealing with large result sets.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Value` | long | no |  | The total number of matching results. This value may be exact or an estimate, depending on the `Relation` field. |
| `Relation` | [Relation](shapes-8.md#relation) | no |  | Indicates the relationship between the returned `Value` and the actual total number of matching results. Possible values are:<br>- `EqualTo`: The `Value` is the exact count of matching results.<br>- `GreaterThanOrEqualTo`: The `Value` is a lower bound of the actual count of matching results. |

### TracingConfig

- Kind: structure
- The tracing configuration of a SageMaker endpoint. Traces include the request and response payloads, and SageMaker sends them to the Amazon CloudWatch Logs log group `/aws/sagemaker/Endpoints/<endpoint-name>/traces`.<br>You can't enable tracing together with data capture (`EnableCapture` set to `True` in `DataCaptureConfig`), with serverless variants, or with multi-model endpoints.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `EnableTracing` | boolean | yes |  | Specifies whether tracing is enabled. Set to `true` to send traces to the log group. If you don't specify `TracingConfig`, tracing is disabled. |
| `InitialSamplingPercentage` | integer | yes | range 0..100 | The percentage of inference requests to trace. Valid values: `0` to `100`. With `0`, SageMaker traces no requests. |
| `LargePayloadDeliveryS3Uri` | string | no | length 0..512; pattern `^(https\|s3)://([^/])/?(.*)$` | The Amazon S3 URI that SageMaker delivers large request and response payloads of traced requests to. SageMaker truncates payloads larger than 512 KiB in the trace and delivers the full payload to the specified S3 URI. If you don't specify one, only the truncated payload is available. |
| `KmsKeyId` | string | no | length 0..2048; pattern `^[a-zA-Z0-9:/_-]*$` | The ID or ARN of the Key Management Service key that SageMaker uses to encrypt the payloads that it delivers to `LargePayloadDeliveryS3Uri`. If you specify a key, you also need to specify `LargePayloadDeliveryS3Uri`.<br>The `KmsKeyId` can be any of the following formats, in the endpoint's Region:<br>- Key ID – the unique identifier of the key<br>- Key ARN – the Amazon Resource Name (ARN) of the key<br>- Alias name – an alias for the key, starting with `alias/`<br>- Alias ARN – the ARN of the alias |

### TrackingServerMaintenanceStatus

- Kind: enum

| Value | Description |
|---|---|
| `MaintenanceInProgress` |  |
| `MaintenanceComplete` |  |
| `MaintenanceFailed` |  |

### TrackingServerSize

- Kind: enum

| Value | Description |
|---|---|
| `Small` |  |
| `Medium` |  |
| `Large` |  |

### TrackingServerStatus

- Kind: enum

| Value | Description |
|---|---|
| `Creating` |  |
| `Created` |  |
| `CreateFailed` |  |
| `Updating` |  |
| `Updated` |  |
| `UpdateFailed` |  |
| `Deleting` |  |
| `DeleteFailed` |  |
| `Stopping` |  |
| `Stopped` |  |
| `StopFailed` |  |
| `Starting` |  |
| `Started` |  |
| `StartFailed` |  |
| `MaintenanceInProgress` |  |
| `MaintenanceComplete` |  |
| `MaintenanceFailed` |  |

### TrackingServerSummary

- Kind: structure
- The summary of the tracking server to list.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `TrackingServerArn` | string | no | length 0..2048; pattern `^arn:aws[a-z\-]*:sagemaker:[a-z0-9\-]*:[0-9]{12}:mlflow-tracking-server/` | The ARN of a listed tracking server. |
| `TrackingServerName` | string | no | length 1..256; pattern `^[a-zA-Z0-9](-*[a-zA-Z0-9]){0,255}$` | The name of a listed tracking server. |
| `CreationTime` | timestamp | no |  | The creation time of a listed tracking server. |
| `LastModifiedTime` | timestamp | no |  | The last modified time of a listed tracking server. |
| `TrackingServerStatus` | [TrackingServerStatus](shapes-10.md#trackingserverstatus) | no |  | The creation status of a listed tracking server. |
| `IsActive` | [IsTrackingServerActive](shapes-5.md#istrackingserveractive) | no |  | The activity status of a listed tracking server. |
| `MlflowVersion` | string | no | length 0..16; pattern `^[0-9]*.[0-9]*.[0-9]*$` | The MLflow version used for a listed tracking server. |

### TrafficPattern

- Kind: structure
- Defines the traffic pattern of the load test.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `TrafficType` | [TrafficType](shapes-10.md#traffictype) | no |  | Defines the traffic patterns. Choose either `PHASES` or `STAIRS`. |
| `Phases` | list<[Phase](shapes-7.md#phase)> | no | length 1.. | Defines the phases traffic specification. |
| `Stairs` | [Stairs](shapes-10.md#stairs) | no |  | Defines the stairs traffic pattern. |

### TrafficRoutingConfig

- Kind: structure
- Defines the traffic routing strategy during an endpoint deployment to shift traffic from the old fleet to the new fleet.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Type` | [TrafficRoutingConfigType](shapes-10.md#trafficroutingconfigtype) | yes |  | Traffic routing strategy type.<br>- `ALL_AT_ONCE`: Endpoint traffic shifts to the new fleet in a single step.<br>- `CANARY`: Endpoint traffic shifts to the new fleet in two steps. The first step is the canary, which is a small portion of the traffic. The second step is the remainder of the traffic.<br>- `LINEAR`: Endpoint traffic shifts to the new fleet in n steps of a configurable size. |
| `WaitIntervalInSeconds` | integer | yes | range 0..3600 | The waiting time (in seconds) between incremental steps to turn on traffic on the new endpoint fleet. |
| `CanarySize` | [CapacitySize](shapes-2.md#capacitysize) | no |  | Batch size for the first step to turn on traffic on the new endpoint fleet. `Value` must be less than or equal to 50% of the variant's total instance count. |
| `LinearStepSize` | [CapacitySize](shapes-2.md#capacitysize) | no |  | Batch size for each step to turn on traffic on the new endpoint fleet. `Value` must be 10-50% of the variant's total instance count. |

### TrafficRoutingConfigType

- Kind: enum

| Value | Description |
|---|---|
| `ALL_AT_ONCE` |  |
| `CANARY` |  |
| `LINEAR` |  |

### TrafficType

- Kind: enum

| Value | Description |
|---|---|
| `PHASES` |  |
| `STAIRS` |  |

### TrainingImageConfig

- Kind: structure
- The configuration to use an image from a private Docker registry for a training job.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `TrainingRepositoryAccessMode` | [TrainingRepositoryAccessMode](shapes-10.md#trainingrepositoryaccessmode) | yes |  | The method that your training job will use to gain access to the images in your private Docker registry. For access to an image in a private Docker registry, set to `Vpc`. |
| `TrainingRepositoryAuthConfig` | [TrainingRepositoryAuthConfig](shapes-10.md#trainingrepositoryauthconfig) | no |  | An object containing authentication information for a private Docker registry containing your training images. |

### TrainingInputMode

- Kind: enum
- The training input mode that the algorithm supports. For more information about input modes, see [Algorithms](https://docs.aws.amazon.com/sagemaker/latest/dg/algos.html).<br>Pipe mode<br>If an algorithm supports `Pipe` mode, Amazon SageMaker streams data directly from Amazon S3 to the container.<br>File mode<br>If an algorithm supports `File` mode, SageMaker downloads the training data from S3 to the provisioned ML storage volume, and mounts the directory to the Docker volume for the training container.<br>You must provision the ML storage volume with sufficient capacity to accommodate the data downloaded from S3. In addition to the training data, the ML storage volume also stores the output model. The algorithm container uses the ML storage volume to also store intermediate information, if any.<br>For distributed algorithms, training data is distributed uniformly. Your training duration is predictable if the input data objects sizes are approximately the same. SageMaker does not split the files any further for model training. If the object sizes are skewed, training won't be optimal as the data distribution is also skewed when one host in a training cluster is overloaded, thus becoming a bottleneck in training.<br>FastFile mode<br>If an algorithm supports `FastFile` mode, SageMaker streams data directly from S3 to the container with no code changes, and provides file system access to the data. Users can author their training script to interact with these files as if they were stored on disk.<br>`FastFile` mode works best when the data is read sequentially. Augmented manifest files aren't supported. The startup time is lower when there are fewer files in the S3 bucket provided.

| Value | Description |
|---|---|
| `Pipe` |  |
| `File` |  |
| `FastFile` |  |

### TrainingInstanceType

- Kind: enum

| Value | Description |
|---|---|
| `ml.m4.xlarge` |  |
| `ml.m4.2xlarge` |  |
| `ml.m4.4xlarge` |  |
| `ml.m4.10xlarge` |  |
| `ml.m4.16xlarge` |  |
| `ml.g4dn.xlarge` |  |
| `ml.g4dn.2xlarge` |  |
| `ml.g4dn.4xlarge` |  |
| `ml.g4dn.8xlarge` |  |
| `ml.g4dn.12xlarge` |  |
| `ml.g4dn.16xlarge` |  |
| `ml.m5.large` |  |
| `ml.m5.xlarge` |  |
| `ml.m5.2xlarge` |  |
| `ml.m5.4xlarge` |  |
| `ml.m5.12xlarge` |  |
| `ml.m5.24xlarge` |  |
| `ml.c4.xlarge` |  |
| `ml.c4.2xlarge` |  |
| `ml.c4.4xlarge` |  |
| `ml.c4.8xlarge` |  |
| `ml.p2.xlarge` |  |
| `ml.p2.8xlarge` |  |
| `ml.p2.16xlarge` |  |
| `ml.p3.2xlarge` |  |
| `ml.p3.8xlarge` |  |
| `ml.p3.16xlarge` |  |
| `ml.p3dn.24xlarge` |  |
| `ml.p4d.24xlarge` |  |
| `ml.p4de.24xlarge` |  |
| `ml.p5.48xlarge` |  |
| `ml.p5e.48xlarge` |  |
| `ml.p5en.48xlarge` |  |
| `ml.c5.xlarge` |  |
| `ml.c5.2xlarge` |  |
| `ml.c5.4xlarge` |  |
| `ml.c5.9xlarge` |  |
| `ml.c5.18xlarge` |  |
| `ml.c5n.xlarge` |  |
| `ml.c5n.2xlarge` |  |
| `ml.c5n.4xlarge` |  |
| `ml.c5n.9xlarge` |  |
| `ml.c5n.18xlarge` |  |
| `ml.g5.xlarge` |  |
| `ml.g5.2xlarge` |  |
| `ml.g5.4xlarge` |  |
| `ml.g5.8xlarge` |  |
| `ml.g5.16xlarge` |  |
| `ml.g5.12xlarge` |  |
| `ml.g5.24xlarge` |  |
| `ml.g5.48xlarge` |  |
| `ml.g6.xlarge` |  |
| `ml.g6.2xlarge` |  |
| `ml.g6.4xlarge` |  |
| `ml.g6.8xlarge` |  |
| `ml.g6.16xlarge` |  |
| `ml.g6.12xlarge` |  |
| `ml.g6.24xlarge` |  |
| `ml.g6.48xlarge` |  |
| `ml.g6e.xlarge` |  |
| `ml.g6e.2xlarge` |  |
| `ml.g6e.4xlarge` |  |
| `ml.g6e.8xlarge` |  |
| `ml.g6e.16xlarge` |  |
| `ml.g6e.12xlarge` |  |
| `ml.g6e.24xlarge` |  |
| `ml.g6e.48xlarge` |  |
| `ml.trn1.2xlarge` |  |
| `ml.trn1.32xlarge` |  |
| `ml.trn1n.32xlarge` |  |
| `ml.trn2.48xlarge` |  |
| `ml.m6i.large` |  |
| `ml.m6i.xlarge` |  |
| `ml.m6i.2xlarge` |  |
| `ml.m6i.4xlarge` |  |
| `ml.m6i.8xlarge` |  |
| `ml.m6i.12xlarge` |  |
| `ml.m6i.16xlarge` |  |
| `ml.m6i.24xlarge` |  |
| `ml.m6i.32xlarge` |  |
| `ml.c6i.xlarge` |  |
| `ml.c6i.2xlarge` |  |
| `ml.c6i.8xlarge` |  |
| `ml.c6i.4xlarge` |  |
| `ml.c6i.12xlarge` |  |
| `ml.c6i.16xlarge` |  |
| `ml.c6i.24xlarge` |  |
| `ml.c6i.32xlarge` |  |
| `ml.r5d.large` |  |
| `ml.r5d.xlarge` |  |
| `ml.r5d.2xlarge` |  |
| `ml.r5d.4xlarge` |  |
| `ml.r5d.8xlarge` |  |
| `ml.r5d.12xlarge` |  |
| `ml.r5d.16xlarge` |  |
| `ml.r5d.24xlarge` |  |
| `ml.t3.medium` |  |
| `ml.t3.large` |  |
| `ml.t3.xlarge` |  |
| `ml.t3.2xlarge` |  |
| `ml.r5.large` |  |
| `ml.r5.xlarge` |  |
| `ml.r5.2xlarge` |  |
| `ml.r5.4xlarge` |  |
| `ml.r5.8xlarge` |  |
| `ml.r5.12xlarge` |  |
| `ml.r5.16xlarge` |  |
| `ml.r5.24xlarge` |  |
| `ml.p6-b200.48xlarge` |  |
| `ml.m7i.large` |  |
| `ml.m7i.xlarge` |  |
| `ml.m7i.2xlarge` |  |
| `ml.m7i.4xlarge` |  |
| `ml.m7i.8xlarge` |  |
| `ml.m7i.12xlarge` |  |
| `ml.m7i.16xlarge` |  |
| `ml.m7i.24xlarge` |  |
| `ml.m7i.48xlarge` |  |
| `ml.c7i.large` |  |
| `ml.c7i.xlarge` |  |
| `ml.c7i.2xlarge` |  |
| `ml.c7i.4xlarge` |  |
| `ml.c7i.8xlarge` |  |
| `ml.c7i.12xlarge` |  |
| `ml.c7i.16xlarge` |  |
| `ml.c7i.24xlarge` |  |
| `ml.c7i.48xlarge` |  |
| `ml.r7i.large` |  |
| `ml.r7i.xlarge` |  |
| `ml.r7i.2xlarge` |  |
| `ml.r7i.4xlarge` |  |
| `ml.r7i.8xlarge` |  |
| `ml.r7i.12xlarge` |  |
| `ml.r7i.16xlarge` |  |
| `ml.r7i.24xlarge` |  |
| `ml.r7i.48xlarge` |  |
| `ml.p6e-gb200.36xlarge` |  |
| `ml.p5.4xlarge` |  |
| `ml.p6-b300.48xlarge` |  |
| `ml.g7e.2xlarge` |  |
| `ml.g7e.4xlarge` |  |
| `ml.g7e.8xlarge` |  |
| `ml.g7e.12xlarge` |  |
| `ml.g7e.24xlarge` |  |
| `ml.g7e.48xlarge` |  |
| `ml.g7.2xlarge` |  |
| `ml.g7.4xlarge` |  |
| `ml.g7.8xlarge` |  |
| `ml.g7.12xlarge` |  |
| `ml.g7.24xlarge` |  |
| `ml.g7.48xlarge` |  |
| `ml.r6i.large` |  |
| `ml.r6i.xlarge` |  |
| `ml.r6i.2xlarge` |  |
| `ml.r6i.4xlarge` |  |
| `ml.r6i.8xlarge` |  |
| `ml.r6i.12xlarge` |  |
| `ml.r6i.16xlarge` |  |
| `ml.r6i.24xlarge` |  |
| `ml.r6i.32xlarge` |  |
| `ml.m8i.large` |  |
| `ml.m8i.xlarge` |  |
| `ml.m8i.2xlarge` |  |
| `ml.m8i.4xlarge` |  |
| `ml.m8i.8xlarge` |  |
| `ml.m8i.12xlarge` |  |
| `ml.m8i.16xlarge` |  |
| `ml.m8i.24xlarge` |  |
| `ml.m8i.32xlarge` |  |
| `ml.m8i.48xlarge` |  |
| `ml.m8i.96xlarge` |  |
| `ml.c8i.xlarge` |  |
| `ml.c8i.2xlarge` |  |
| `ml.c8i.4xlarge` |  |
| `ml.c8i.8xlarge` |  |
| `ml.c8i.12xlarge` |  |
| `ml.c8i.16xlarge` |  |
| `ml.c8i.24xlarge` |  |
| `ml.c8i.32xlarge` |  |
| `ml.c8i.48xlarge` |  |
| `ml.c8i.96xlarge` |  |
| `ml.r8i.large` |  |
| `ml.r8i.xlarge` |  |
| `ml.r8i.2xlarge` |  |
| `ml.r8i.4xlarge` |  |
| `ml.r8i.8xlarge` |  |
| `ml.r8i.12xlarge` |  |
| `ml.r8i.16xlarge` |  |
| `ml.r8i.24xlarge` |  |
| `ml.r8i.32xlarge` |  |
| `ml.r8i.48xlarge` |  |
| `ml.r8i.96xlarge` |  |
| `ml.m7i-flex.large` |  |
| `ml.m7i-flex.xlarge` |  |
| `ml.m7i-flex.2xlarge` |  |
| `ml.m7i-flex.4xlarge` |  |
| `ml.m7i-flex.8xlarge` |  |
| `ml.m7i-flex.12xlarge` |  |
| `ml.m7i-flex.16xlarge` |  |
| `ml.c7i-flex.xlarge` |  |
| `ml.c7i-flex.2xlarge` |  |
| `ml.c7i-flex.4xlarge` |  |
| `ml.c7i-flex.8xlarge` |  |
| `ml.c7i-flex.12xlarge` |  |
| `ml.c7i-flex.16xlarge` |  |
| `ml.m8i-flex.large` |  |
| `ml.m8i-flex.xlarge` |  |
| `ml.m8i-flex.2xlarge` |  |
| `ml.m8i-flex.4xlarge` |  |
| `ml.m8i-flex.8xlarge` |  |
| `ml.m8i-flex.12xlarge` |  |
| `ml.m8i-flex.16xlarge` |  |
| `ml.c8i-flex.xlarge` |  |
| `ml.c8i-flex.2xlarge` |  |
| `ml.c8i-flex.4xlarge` |  |
| `ml.c8i-flex.8xlarge` |  |
| `ml.c8i-flex.12xlarge` |  |
| `ml.c8i-flex.16xlarge` |  |
| `ml.r8i-flex.large` |  |
| `ml.r8i-flex.xlarge` |  |
| `ml.r8i-flex.2xlarge` |  |
| `ml.r8i-flex.4xlarge` |  |
| `ml.r8i-flex.8xlarge` |  |
| `ml.r8i-flex.12xlarge` |  |
| `ml.r8i-flex.16xlarge` |  |

### TrainingJobDefinition

- Kind: structure
- Defines the input needed to run a training job using the algorithm.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `TrainingInputMode` | [TrainingInputMode](shapes-10.md#traininginputmode) | yes |  |  |
| `HyperParameters` | map<string, string> | no | length 0..100 | The hyperparameters used for the training job. |
| `InputDataConfig` | list<[Channel](shapes-10.md#channel)> | yes | length 1..20 | An array of `Channel` objects, each of which specifies an input source. |
| `OutputDataConfig` | [OutputDataConfig](shapes-7.md#outputdataconfig) | yes |  | the path to the S3 bucket where you want to store model artifacts. SageMaker creates subfolders for the artifacts. |
| `ResourceConfig` | [ResourceConfig](shapes-10.md#resourceconfig) | yes |  | The resources, including the ML compute instances and ML storage volumes, to use for model training. |
| `StoppingCondition` | [StoppingCondition](shapes-10.md#stoppingcondition) | yes |  | Specifies a limit to how long a model training job can run. It also specifies how long a managed Spot training job has to complete. When the job reaches the time limit, SageMaker ends the training job. Use this API to cap model training costs.<br>To stop a job, SageMaker sends the algorithm the SIGTERM signal, which delays job termination for 120 seconds. Algorithms can use this 120-second window to save the model artifacts. |

### TrainingJobEarlyStoppingType

- Kind: enum

| Value | Description |
|---|---|
| `Off` |  |
| `Auto` |  |

### TrainingJobSortByOptions

- Kind: enum

| Value | Description |
|---|---|
| `Name` |  |
| `CreationTime` |  |
| `Status` |  |
| `FinalObjectiveMetricValue` |  |

### TrainingJobStatus

- Kind: enum

| Value | Description |
|---|---|
| `InProgress` |  |
| `Completed` |  |
| `Failed` |  |
| `Stopping` |  |
| `Stopped` |  |
| `Deleting` |  |

### TrainingJobStatusCounters

- Kind: structure
- The numbers of training jobs launched by a hyperparameter tuning job, categorized by status.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Completed` | integer | no | range 0.. | The number of completed training jobs launched by the hyperparameter tuning job. |
| `InProgress` | integer | no | range 0.. | The number of in-progress training jobs launched by a hyperparameter tuning job. |
| `RetryableError` | integer | no | range 0.. | The number of training jobs that failed, but can be retried. A failed training job can be retried only if it failed because an internal service error occurred. |
| `NonRetryableError` | integer | no | range 0.. | The number of training jobs that failed and can't be retried. A failed training job can't be retried if it failed because a client error occurred. |
| `Stopped` | integer | no | range 0.. | The number of training jobs launched by a hyperparameter tuning job that were manually stopped. |

### TrainingJobStepMetadata

- Kind: structure
- Metadata for a training job step.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Arn` | string | no | length 0..256; pattern `^arn:aws[a-z\-]*:sagemaker:[a-z0-9\-]*:[0-9]{12}:training-job/[a-zA-Z0-9](-*[a-zA-Z0-9]){0,62}$` | The Amazon Resource Name (ARN) of the training job that was run by this step execution. |

### TrainingPlanExtension

- Kind: structure
- Details about an extension to a training plan, including the offering ID, dates, status, and cost information.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `TrainingPlanExtensionOfferingId` | string | yes |  | The unique identifier of the extension offering that was used to create this extension. |
| `ExtendedAt` | timestamp | no |  | The timestamp when the extension was created. |
| `StartDate` | timestamp | no |  | The start date of the extension period. |
| `EndDate` | timestamp | no |  | The end date of the extension period. |
| `Status` | string | no | length 0..256 | The current status of the extension (e.g., Pending, Active, Scheduled, Failed, Expired). |
| `PaymentStatus` | string | no | length 0..256 | The payment processing status of the extension. |
| `AvailabilityZone` | string | no | length 0..256 | The Availability Zone of the extension. |
| `AvailabilityZoneId` | string | no | pattern `^[a-z]{3}\d-az\d$` | The Availability Zone ID of the extension. |
| `DurationHours` | integer | no | range 0..4368 | The duration of the extension in hours. |
| `UpfrontFee` | string | no | length 0..256 | The upfront fee for the extension. |
| `CurrencyCode` | string | no |  | The currency code for the upfront fee (e.g., USD). |

### TrainingPlanExtensionOffering

- Kind: structure
- Details about an available extension offering for a training plan. Use the offering ID with the `[ExtendTrainingPlan](https://docs.aws.amazon.com/sagemaker/latest/APIReference/API_ExtendTrainingPlan.html)` API to extend a training plan.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `TrainingPlanExtensionOfferingId` | string | yes |  | The unique identifier for this extension offering. |
| `AvailabilityZone` | string | no | length 0..256 | The Availability Zone for this extension offering. |
| `StartDate` | timestamp | no |  | The start date of this extension offering. |
| `EndDate` | timestamp | no |  | The end date of this extension offering. |
| `DurationHours` | integer | no | range 0..4368 | The duration of this extension offering in hours. |
| `UpfrontFee` | string | no | length 0..256 | The upfront fee for this extension offering. |
| `CurrencyCode` | string | no |  | The currency code for the upfront fee (e.g., USD). |

### TrainingPlanFilter

- Kind: structure
- A filter to apply when listing or searching for training plans.<br>For more information about how to reserve GPU capacity for your SageMaker HyperPod clusters using Amazon SageMaker Training Plan, see `[CreateTrainingPlan](https://docs.aws.amazon.com/sagemaker/latest/APIReference/API_CreateTrainingPlan.html)`.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Name` | [TrainingPlanFilterName](shapes-10.md#trainingplanfiltername) | yes |  | The name of the filter field (e.g., Status, InstanceType). |
| `Value` | string | yes | length 0..64 | The value to filter by for the specified field. |

### TrainingPlanFilterName

- Kind: enum

| Value | Description |
|---|---|
| `Status` |  |

### TrainingPlanOffering

- Kind: structure
- Details about a training plan offering.<br>For more information about how to reserve GPU capacity for your SageMaker HyperPod clusters using Amazon SageMaker Training Plan, see `[CreateTrainingPlan](https://docs.aws.amazon.com/sagemaker/latest/APIReference/API_CreateTrainingPlan.html)`.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `TrainingPlanOfferingId` | string | yes | length 1..256; pattern `^[a-z0-9\-]+$` | The unique identifier for this training plan offering. |
| `TargetResources` | list<[SageMakerResourceName](shapes-9.md#sagemakerresourcename)> | yes | length 1.. | The target resources (e.g., SageMaker Training Jobs, SageMaker HyperPod, SageMaker Endpoints, Studio apps) for this training plan offering.<br>You buy a training plan for one target resource. After you buy it, you can associate the plan with other target resources by using [UpdateTrainingPlan](https://docs.aws.amazon.com/sagemaker/latest/APIReference/API_UpdateTrainingPlan.html).<br>- SageMaker training jobs use the capacity to schedule and run training jobs.<br>- HyperPod clusters use the capacity to provide compute resources to a cluster's instance group.<br>- SageMaker endpoints use the capacity to provide compute resources for model deployment.<br>- Studio apps use the capacity to launch JupyterLab and Code Editor apps. |
| `EligibleResources` | list<[SageMakerResourceName](shapes-9.md#sagemakerresourcename)> | no | length 1.. | The target resources that a training plan bought from this offering can be associated with by using [UpdateTrainingPlan](https://docs.aws.amazon.com/sagemaker/latest/APIReference/API_UpdateTrainingPlan.html), in addition to the offering's target resource. |
| `RequestedStartTimeAfter` | timestamp | no |  | The requested start time that the user specified when searching for the training plan offering. |
| `RequestedEndTimeBefore` | timestamp | no |  | The requested end time that the user specified when searching for the training plan offering. |
| `DurationHours` | long | no | range 0..87600 | The number of whole hours in the total duration for this training plan offering. |
| `DurationMinutes` | long | no | range 0..59 | The additional minutes beyond whole hours in the total duration for this training plan offering. |
| `UpfrontFee` | string | no | length 0..256 | The upfront fee for this training plan offering. |
| `CurrencyCode` | string | no |  | The currency code for the upfront fee (e.g., USD). |
| `ReservedCapacityOfferings` | list<[ReservedCapacityOffering](shapes-8.md#reservedcapacityoffering)> | no | length 0..5 | A list of reserved capacity offerings associated with this training plan offering. |

### TrainingPlanSortBy

- Kind: enum

| Value | Description |
|---|---|
| `TrainingPlanName` |  |
| `StartTime` |  |
| `Status` |  |

### TrainingPlanSortOrder

- Kind: enum

| Value | Description |
|---|---|
| `Ascending` |  |
| `Descending` |  |

### TrainingPlanStatus

- Kind: enum

| Value | Description |
|---|---|
| `Pending` |  |
| `Active` |  |
| `Scheduled` |  |
| `Expired` |  |
| `Failed` |  |

### TrainingPlanSummary

- Kind: structure
- Details of the training plan.<br>For more information about how to reserve GPU capacity for your SageMaker HyperPod clusters using Amazon SageMaker Training Plan, see `[CreateTrainingPlan](https://docs.aws.amazon.com/sagemaker/latest/APIReference/API_CreateTrainingPlan.html)`.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `TrainingPlanArn` | string | yes | length 50..2048; pattern `^arn:aws[a-z\-]*:sagemaker:[a-z0-9\-]*:[0-9]{12}:training-plan/` | The Amazon Resource Name (ARN); of the training plan. |
| `TrainingPlanName` | string | yes | length 1..64; pattern `^[a-zA-Z0-9](-*[a-zA-Z0-9]){0,63}$` | The name of the training plan. |
| `Status` | [TrainingPlanStatus](shapes-10.md#trainingplanstatus) | yes |  | The current status of the training plan (e.g., Pending, Active, Expired). To see the complete list of status values available for a training plan, refer to the `Status` attribute within the `[TrainingPlanSummary](https://docs.aws.amazon.com/sagemaker/latest/APIReference/API_TrainingPlanSummary.html)` object. |
| `StatusMessage` | string | no | length 0..1024 | A message providing additional information about the current status of the training plan. |
| `DurationHours` | long | no | range 0..87600 | The number of whole hours in the total duration for this training plan. |
| `DurationMinutes` | long | no | range 0..59 | The additional minutes beyond whole hours in the total duration for this training plan. |
| `StartTime` | timestamp | no |  | The start time of the training plan. |
| `EndTime` | timestamp | no |  | The end time of the training plan. |
| `UpfrontFee` | string | no | length 0..256 | The upfront fee for the training plan. |
| `CurrencyCode` | string | no |  | The currency code for the upfront fee (e.g., USD). |
| `TotalInstanceCount` | integer | no | range 0.. | The total number of instances reserved in this training plan. |
| `AvailableInstanceCount` | integer | no | range 0.. | The number of instances currently available for use in this training plan. |
| `InUseInstanceCount` | integer | no | range 0.. | The number of instances currently in use from this training plan. |
| `TotalUltraServerCount` | integer | no | range 1.. | The total number of UltraServers allocated to this training plan. |
| `TargetResources` | list<[SageMakerResourceName](shapes-9.md#sagemakerresourcename)> | no | length 1.. | The target resources (e.g., training jobs, HyperPod clusters, Endpoints, Studio apps) that can use this training plan.<br>You buy a training plan for one target resource. After you buy it, you can associate the plan with other target resources by using [UpdateTrainingPlan](https://docs.aws.amazon.com/sagemaker/latest/APIReference/API_UpdateTrainingPlan.html).<br>- SageMaker training jobs use the capacity to schedule and run training jobs.<br>- HyperPod clusters use the capacity to provide compute resources to a cluster's instance group.<br>- SageMaker endpoints use the capacity to provide compute resources for model deployment.<br>- Studio apps use the capacity to launch JupyterLab and Code Editor apps.<br>The first value is the target resource that the plan was bought for. The other values are the other target resources that can use the plan's capacity. |
| `ReservedCapacitySummaries` | list<[ReservedCapacitySummary](shapes-8.md#reservedcapacitysummary)> | no | length 0..5 | A list of reserved capacities associated with this training plan, including details such as instance types, counts, and availability zones. |

### TrainingProgressInfo

- Kind: structure
- The serverless training job progress information.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `TotalStepCountPerEpoch` | long | no | range 0.. | The total step count per epoch. |
| `CurrentStep` | long | no | range 0.. | The current step number. |
| `CurrentEpoch` | long | no | range 0.. | The current epoch number. |
| `MaxEpoch` | long | no | range 0.. | The maximum number of epochs for this job. |

### TrainingRepositoryAccessMode

- Kind: enum

| Value | Description |
|---|---|
| `Platform` |  |
| `Vpc` |  |

### TrainingRepositoryAuthConfig

- Kind: structure
- An object containing authentication information for a private Docker registry.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `TrainingRepositoryCredentialsProviderArn` | string | yes | length 1..2048; pattern `^arn:[\p{Alnum}\-]+:lambda:[\p{Alnum}\-]+:[0-9]{12}:function:` | The Amazon Resource Name (ARN) of an Amazon Web Services Lambda function used to give SageMaker access credentials to your private Docker registry. |

### TrainingSessionModelConfig

- Kind: structure
- The configuration for the base model used in a training session.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `BaseModelArn` | string | yes | length 1..2048; pattern `^(arn:[a-z0-9-.]{1,63}:sagemaker:[a-zA-Z0-9]+(?:-[a-zA-Z0-9]+)+:([0-9]{12}\|aws):hub-content/)[a-zA-Z0-9](-*[a-zA-Z0-9]){0,62}/Model/[a-zA-Z0-9](-*[a-zA-Z0-9]){0,63}(/[0-9]{1,4}\.[0-9]{1,4}\.[0-9]{1,4})?$` | The Amazon Resource Name (ARN) of the base foundation model from SageMaker Hub. |
| `AcceptEula` | boolean | no |  | Specifies whether you accept the end-user license agreement (EULA) for gated models. |

## Notes

- Source: https://github.com/aws/api-models-aws/blob/2db75858fb106a3570a7f936172e785c7b2f12c1/models/sagemaker/service/2017-07-24/sagemaker-2017-07-24.json (api-models-aws commit `2db75858fb106a3570a7f936172e785c7b2f12c1`, 2026-12-23).

## Related

- [README](README.md)
