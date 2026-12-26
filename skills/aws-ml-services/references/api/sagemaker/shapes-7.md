---
source: https://github.com/aws/api-models-aws/blob/2db75858fb106a3570a7f936172e785c7b2f12c1/models/sagemaker/service/2017-07-24/sagemaker-2017-07-24.json
---

# Amazon SageMaker Service data types (sagemaker) (part 7/12)

## Signature / Usage

Structures, unions, enums and errors referenced by the operations of `sagemaker`.

Snippet taken from https://github.com/aws/api-models-aws/blob/2db75858fb106a3570a7f936172e785c7b2f12c1/models/sagemaker/service/2017-07-24/sagemaker-2017-07-24.json#L75268-L75278 (shape `Peft`, lines 75268-75278 of the model file, verbatim):

```json
    "com.amazonaws.sagemaker#Peft": {
      "type": "enum",
      "members": {
        "LORA": {
          "target": "smithy.api#Unit",
          "traits": {
            "smithy.api#enumValue": "LORA"
          }
        }
      }
    },
```

## Options / Props

### AutoMLCandidate

- Kind: structure
- Information about a candidate produced by an AutoML training job, including its status, steps, and other properties.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `CandidateName` | string | yes | length 1..64 | The name of the candidate. |
| `FinalAutoMLJobObjectiveMetric` | [FinalAutoMLJobObjectiveMetric](shapes-4.md#finalautomljobobjectivemetric) | no |  |  |
| `ObjectiveStatus` | [ObjectiveStatus](shapes-7.md#objectivestatus) | yes |  | The objective's status. |
| `CandidateSteps` | list<[AutoMLCandidateStep](shapes-2.md#automlcandidatestep)> | yes |  | Information about the candidate's steps. |
| `CandidateStatus` | [CandidateStatus](shapes-2.md#candidatestatus) | yes |  | The candidate's status. |
| `InferenceContainers` | list<[AutoMLContainerDefinition](shapes-1.md#automlcontainerdefinition)> | no | length 0..5 | Information about the recommended inference container definitions. |
| `CreationTime` | timestamp | yes |  | The creation time. |
| `EndTime` | timestamp | no |  | The end time. |
| `LastModifiedTime` | timestamp | yes |  | The last modified time. |
| `FailureReason` | string | no | length 0..1024 | The failure reason. |
| `CandidateProperties` | [CandidateProperties](shapes-6.md#candidateproperties) | no |  | The properties of an AutoML candidate job. |
| `InferenceContainerDefinitions` | map<[AutoMLProcessingUnit](shapes-1.md#automlprocessingunit), list<[AutoMLContainerDefinition](shapes-1.md#automlcontainerdefinition)>> | no | length 0..2 | The mapping of all supported processing unit (CPU, GPU, etc...) to inference container definitions for the candidate. This field is populated for the AutoML jobs V2 (for example, for jobs created by calling `CreateAutoMLJobV2`) related to image or text classification problem types only. |

### BatchTransformInput

- Kind: structure
- Input object for the batch transform job.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `DataCapturedDestinationS3Uri` | string | yes | length 0..512; pattern `^(https\|s3)://([^/])/?(.*)$` | The Amazon S3 location being used to capture the data. |
| `DatasetFormat` | [MonitoringDatasetFormat](shapes-6.md#monitoringdatasetformat) | yes |  | The dataset format for your batch transform job. |
| `LocalPath` | string | yes | length 0..256; pattern `.*` | Path to the filesystem where the batch transform data is available to the container. |
| `S3InputMode` | [ProcessingS3InputMode](shapes-7.md#processings3inputmode) | no |  | Whether the `Pipe` or `File` is used as the input mode for transferring data for the monitoring job. `Pipe` mode is recommended for large datasets. `File` mode is useful for small files that fit in memory. Defaults to `File`. |
| `S3DataDistributionType` | [ProcessingS3DataDistributionType](shapes-7.md#processings3datadistributiontype) | no |  | Whether input data distributed in Amazon S3 is fully replicated or sharded by an S3 key. Defaults to `FullyReplicated` |
| `FeaturesAttribute` | string | no |  | The attributes of the input data that are the input features. |
| `InferenceAttribute` | string | no |  | The attribute of the input data that represents the ground truth label. |
| `ProbabilityAttribute` | string | no |  | In a classification problem, the attribute that represents the class probability. |
| `ProbabilityThresholdAttribute` | double | no |  | The threshold for the class probability to be evaluated as a positive result. |
| `StartTimeOffset` | string | no | length 1..15; pattern `^.?P` | If specified, monitoring jobs substract this time from the start time. For information about using offsets for scheduling monitoring jobs, see [Schedule Model Quality Monitoring Jobs](https://docs.aws.amazon.com/sagemaker/latest/dg/model-monitor-model-quality-schedule.html). |
| `EndTimeOffset` | string | no | length 1..15; pattern `^.?P` | If specified, monitoring jobs subtract this time from the end time. For information about using offsets for scheduling monitoring jobs, see [Schedule Model Quality Monitoring Jobs](https://docs.aws.amazon.com/sagemaker/latest/dg/model-monitor-model-quality-schedule.html). |
| `ExcludeFeaturesAttribute` | string | no | length 0..100 | The attributes of the input data to exclude from the analysis. |

### CallbackStepMetadata

- Kind: structure
- Metadata about a callback step.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `CallbackToken` | string | no | length 10..10; pattern `^[a-zA-Z0-9]+$` | The pipeline generated token from the Amazon SQS queue. |
| `SqsQueueUrl` | string | no | length 0..256 | The URL of the Amazon Simple Queue Service (Amazon SQS) queue used by the callback step. |
| `OutputParameters` | list<[OutputParameter](shapes-7.md#outputparameter)> | no | length 0..50 | A list of the output parameters of the callback step. |

### DataQualityJobInput

- Kind: structure
- The input for the data quality monitoring job. Currently endpoints are supported for input.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `EndpointInput` | [EndpointInput](shapes-7.md#endpointinput) | no |  |  |
| `BatchTransformInput` | [BatchTransformInput](shapes-7.md#batchtransforminput) | no |  | Input object for the batch transform job. |

### DebugRuleConfiguration

- Kind: structure
- Configuration information for SageMaker Debugger rules for debugging. To learn more about how to configure the `DebugRuleConfiguration` parameter, see [Use the SageMaker and Debugger Configuration API Operations to Create, Update, and Debug Your Training Job](https://docs.aws.amazon.com/sagemaker/latest/dg/debugger-createtrainingjob-api.html).

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `RuleConfigurationName` | string | yes | length 1..256; pattern `.*` | The name of the rule configuration. It must be unique relative to other rule configuration names. |
| `LocalPath` | string | no | length 0..4096; pattern `.*` | Path to local storage location for output of rules. Defaults to `/opt/ml/processing/output/rule/`. |
| `S3OutputPath` | string | no | length 0..1024; pattern `^(https\|s3)://([^/]+)/?(.*)$` | Path to Amazon S3 storage location for rules. |
| `RuleEvaluatorImage` | string | yes | length 0..255; pattern `.*` | The Amazon Elastic Container (ECR) Image for the managed rule evaluation. |
| `InstanceType` | [ProcessingInstanceType](shapes-7.md#processinginstancetype) | no |  | The instance type to deploy a custom rule for debugging a training job. |
| `VolumeSizeInGB` | integer | no | range 0.. | The size, in GB, of the ML storage volume attached to the processing instance. |
| `RuleParameters` | map<string, string> | no | length 0..100 | Runtime configuration for rule container. |

### EndpointInput

- Kind: structure
- Input object for the endpoint

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `EndpointName` | string | yes | length 0..63; pattern `^[a-zA-Z0-9](-*[a-zA-Z0-9]){0,62}$` | An endpoint in customer's account which has enabled `DataCaptureConfig` enabled. |
| `LocalPath` | string | yes | length 0..256; pattern `.*` | Path to the filesystem where the endpoint data is available to the container. |
| `S3InputMode` | [ProcessingS3InputMode](shapes-7.md#processings3inputmode) | no |  | Whether the `Pipe` or `File` is used as the input mode for transferring data for the monitoring job. `Pipe` mode is recommended for large datasets. `File` mode is useful for small files that fit in memory. Defaults to `File`. |
| `S3DataDistributionType` | [ProcessingS3DataDistributionType](shapes-7.md#processings3datadistributiontype) | no |  | Whether input data distributed in Amazon S3 is fully replicated or sharded by an Amazon S3 key. Defaults to `FullyReplicated` |
| `FeaturesAttribute` | string | no |  | The attributes of the input data that are the input features. |
| `InferenceAttribute` | string | no |  | The attribute of the input data that represents the ground truth label. |
| `ProbabilityAttribute` | string | no |  | In a classification problem, the attribute that represents the class probability. |
| `ProbabilityThresholdAttribute` | double | no |  | The threshold for the class probability to be evaluated as a positive result. |
| `StartTimeOffset` | string | no | length 1..15; pattern `^.?P` | If specified, monitoring jobs substract this time from the start time. For information about using offsets for scheduling monitoring jobs, see [Schedule Model Quality Monitoring Jobs](https://docs.aws.amazon.com/sagemaker/latest/dg/model-monitor-model-quality-schedule.html). |
| `EndTimeOffset` | string | no | length 1..15; pattern `^.?P` | If specified, monitoring jobs substract this time from the end time. For information about using offsets for scheduling monitoring jobs, see [Schedule Model Quality Monitoring Jobs](https://docs.aws.amazon.com/sagemaker/latest/dg/model-monitor-model-quality-schedule.html). |
| `ExcludeFeaturesAttribute` | string | no | length 0..100 | The attributes of the input data to exclude from the analysis. |

### FeatureGroupSummary

- Kind: structure
- The name, ARN, `CreationTime`, `FeatureGroup` values, `LastUpdatedTime` and `EnableOnlineStorage` status of a `FeatureGroup`.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `FeatureGroupName` | string | yes | length 1..64; pattern `^[a-zA-Z0-9]([_-]*[a-zA-Z0-9]){0,63}$` | The name of `FeatureGroup`. |
| `FeatureGroupArn` | string | yes | length 0..256; pattern `^arn:aws[a-z\-]*:sagemaker:[a-z0-9\-]*:[0-9]{12}:feature-group/` | Unique identifier for the `FeatureGroup`. |
| `CreationTime` | timestamp | yes |  | A timestamp indicating the time of creation time of the `FeatureGroup`. |
| `FeatureGroupStatus` | [FeatureGroupStatus](shapes-4.md#featuregroupstatus) | no |  | The status of a FeatureGroup. The status can be any of the following: `Creating`, `Created`, `CreateFail`, `Deleting` or `DetailFail`. |
| `OfflineStoreStatus` | [OfflineStoreStatus](shapes-7.md#offlinestorestatus) | no |  | Notifies you if replicating data into the `OfflineStore` has failed. Returns either: `Active` or `Blocked`. |

### Filter

- Kind: structure
- A conditional statement for a search expression that includes a resource property, a Boolean operator, and a value. Resources that match the statement are returned in the results from the [Search](https://docs.aws.amazon.com/sagemaker/latest/APIReference/API_Search.html) API.<br>If you specify a `Value`, but not an `Operator`, SageMaker uses the equals operator.<br>In search, there are several property types:<br>Metrics<br>To define a metric filter, enter a value using the form `"Metrics.<name>"`, where `<name>` is a metric name. For example, the following filter searches for training jobs with an `"accuracy"` metric greater than `"0.9"`:<br>`{`<br>`"Name": "Metrics.accuracy",`<br>`"Operator": "GreaterThan",`<br>`"Value": "0.9"`<br>`}`<br>HyperParameters<br>To define a hyperparameter filter, enter a value with the form `"HyperParameters.<name>"`. Decimal hyperparameter values are treated as a decimal in a comparison if the specified `Value` is also a decimal value. If the specified `Value` is an integer, the decimal hyperparameter values are treated as integers. For example, the following filter is satisfied by training jobs with a `"learning_rate"` hyperparameter that is less than `"0.5"`:<br>`{`<br>`"Name": "HyperParameters.learning_rate",`<br>`"Operator": "LessThan",`<br>`"Value": "0.5"`<br>`}`<br>Tags<br>To define a tag filter, enter a value with the form `Tags.<key>`.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Name` | string | yes | length 1..255; pattern `^.+$` | A resource property name. For example, `TrainingJobName`. For valid property names, see [SearchRecord](https://docs.aws.amazon.com/sagemaker/latest/APIReference/API_SearchRecord.html). You must specify a valid property for the resource. |
| `Operator` | [Operator](shapes-7.md#operator) | no |  | A Boolean binary operator that is used to evaluate the filter. The operator field contains one of the following values:<br>Equals<br>The value of `Name` equals `Value`.<br>NotEquals<br>The value of `Name` doesn't equal `Value`.<br>Exists<br>The `Name` property exists.<br>NotExists<br>The `Name` property does not exist.<br>GreaterThan<br>The value of `Name` is greater than `Value`. Not supported for text properties.<br>GreaterThanOrEqualTo<br>The value of `Name` is greater than or equal to `Value`. Not supported for text properties.<br>LessThan<br>The value of `Name` is less than `Value`. Not supported for text properties.<br>LessThanOrEqualTo<br>The value of `Name` is less than or equal to `Value`. Not supported for text properties.<br>In<br>The value of `Name` is one of the comma delimited strings in `Value`. Only supported for text properties.<br>Contains<br>The value of `Name` contains the string `Value`. Only supported for text properties.<br>A `SearchExpression` can include the `Contains` operator multiple times when the value of `Name` is one of the following:<br>- `Experiment.DisplayName`<br>- `Experiment.ExperimentName`<br>- `Experiment.Tags`<br>- `Trial.DisplayName`<br>- `Trial.TrialName`<br>- `Trial.Tags`<br>- `TrialComponent.DisplayName`<br>- `TrialComponent.TrialComponentName`<br>- `TrialComponent.Tags`<br>- `TrialComponent.InputArtifacts`<br>- `TrialComponent.OutputArtifacts`<br>A `SearchExpression` can include only one `Contains` operator for all other values of `Name`. In these cases, if you include multiple `Contains` operators in the `SearchExpression`, the result is the following error message: "`'CONTAINS' operator usage limit of 1 exceeded.`" |
| `Value` | string | no | length 1..1024; pattern `^.+$` | A value used with `Name` and `Operator` to determine which resources satisfy the filter's condition. For numerical properties, `Value` must be an integer or floating-point decimal. For timestamp properties, `Value` must be an ISO 8601 date-time string of the following format: `YYYY-mm-dd'T'HH:MM:SS`. |

### HyperParameterSpecification

- Kind: structure
- Defines a hyperparameter to be used by an algorithm.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Name` | string | yes | length 0..256; pattern `^[\p{L}\p{M}\p{Z}\p{S}\p{N}\p{P}]*$` | The name of this hyperparameter. The name must be unique. |
| `Description` | string | no | length 0..1024; pattern `^[\p{L}\p{M}\p{Z}\p{S}\p{N}\p{P}]*$` | A brief description of the hyperparameter. |
| `Type` | [ParameterType](shapes-7.md#parametertype) | yes |  | The type of this hyperparameter. The valid types are `Integer`, `Continuous`, `Categorical`, and `FreeText`. |
| `Range` | [ParameterRange](shapes-7.md#parameterrange) | no |  | The allowed range for this hyperparameter. |
| `IsTunable` | boolean | no |  | Indicates whether this hyperparameter is tunable in a hyperparameter tuning job. |
| `IsRequired` | boolean | no |  | Indicates whether this hyperparameter is required. |
| `DefaultValue` | string | no | length 0..2500; pattern `.*` | The default value for this hyperparameter. If a default value is specified, a hyperparameter cannot be required. |

### HyperParameterTuningJobWarmStartConfig

- Kind: structure
- Specifies the configuration for a hyperparameter tuning job that uses one or more previous hyperparameter tuning jobs as a starting point. The results of previous tuning jobs are used to inform which combinations of hyperparameters to search over in the new tuning job.<br>All training jobs launched by the new hyperparameter tuning job are evaluated by using the objective metric, and the training job that performs the best is compared to the best training jobs from the parent tuning jobs. From these, the training job that performs the best as measured by the objective metric is returned as the overall best training job.<br>Note:<br>All training jobs launched by parent hyperparameter tuning jobs and the new hyperparameter tuning jobs count against the limit of training jobs for the tuning job.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `ParentHyperParameterTuningJobs` | list<[ParentHyperParameterTuningJob](shapes-7.md#parenthyperparametertuningjob)> | yes | length 1..5 | An array of hyperparameter tuning jobs that are used as the starting point for the new hyperparameter tuning job. For more information about warm starting a hyperparameter tuning job, see [Using a Previous Hyperparameter Tuning Job as a Starting Point](https://docs.aws.amazon.com/sagemaker/latest/dg/automatic-model-tuning-warm-start.html).<br>Hyperparameter tuning jobs created before October 1, 2018 cannot be used as parent jobs for warm start tuning jobs. |
| `WarmStartType` | [HyperParameterTuningJobWarmStartType](shapes-4.md#hyperparametertuningjobwarmstarttype) | yes |  | Specifies one of the following:<br>IDENTICAL_DATA_AND_ALGORITHM<br>The new hyperparameter tuning job uses the same input data and training image as the parent tuning jobs. You can change the hyperparameter ranges to search and the maximum number of training jobs that the hyperparameter tuning job launches. You cannot use a new version of the training algorithm, unless the changes in the new version do not affect the algorithm itself. For example, changes that improve logging or adding support for a different data format are allowed. You can also change hyperparameters from tunable to static, and from static to tunable, but the total number of static plus tunable hyperparameters must remain the same as it is in all parent jobs. The objective metric for the new tuning job must be the same as for all parent jobs.<br>TRANSFER_LEARNING<br>The new hyperparameter tuning job can include input data, hyperparameter ranges, maximum number of concurrent training jobs, and maximum number of training jobs that are different than those of its parent hyperparameter tuning jobs. The training image can also be a different version from the version used in the parent hyperparameter tuning job. You can also change hyperparameters from tunable to static, and from static to tunable, but the total number of static plus tunable hyperparameters must remain the same as it is in all parent jobs. The objective metric for the new tuning job must be the same as for all parent jobs. |

### InstancePlacementConfig

- Kind: structure
- Configuration for how instances are placed and allocated within UltraServers. This is only applicable for UltraServer capacity.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `EnableMultipleJobs` | boolean | no |  | If set to true, allows multiple jobs to share the same UltraServer instances. If set to false, ensures this job's instances are placed on an UltraServer exclusively, with no other jobs sharing the same UltraServer. Default is false. |
| `PlacementSpecifications` | list<[PlacementSpecification](shapes-7.md#placementspecification)> | no | length 0..10 | A list of specifications for how instances should be placed on specific UltraServers. Maximum of 10 items is supported. |

### LambdaStepMetadata

- Kind: structure
- Metadata for a Lambda step.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Arn` | string | no | length 0..256 | The Amazon Resource Name (ARN) of the Lambda function that was run by this step execution. |
| `OutputParameters` | list<[OutputParameter](shapes-7.md#outputparameter)> | no | length 0..50 | A list of the output parameters of the Lambda step. |

### MemberDefinition

- Kind: structure
- Defines an Amazon Cognito or your own OIDC IdP user group that is part of a work team.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `CognitoMemberDefinition` | [CognitoMemberDefinition](shapes-3.md#cognitomemberdefinition) | no |  | The Amazon Cognito user group that is part of the work team. |
| `OidcMemberDefinition` | [OidcMemberDefinition](shapes-7.md#oidcmemberdefinition) | no |  | A list user groups that exist in your OIDC Identity Provider (IdP). One to ten groups can be used to create a single private work team. When you add a user group to the list of `Groups`, you can add that user group to one or more private work teams. If you add a user group to a private work team, all workers in that user group are added to the work team. |

### ModelBiasJobInput

- Kind: structure
- Inputs for the model bias job.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `EndpointInput` | [EndpointInput](shapes-7.md#endpointinput) | no |  |  |
| `BatchTransformInput` | [BatchTransformInput](shapes-7.md#batchtransforminput) | no |  | Input object for the batch transform job. |
| `GroundTruthS3Input` | [MonitoringGroundTruthS3Input](shapes-6.md#monitoringgroundtruths3input) | yes |  | Location of ground truth labels to use in model bias job. |

### ModelExplainabilityJobInput

- Kind: structure
- Inputs for the model explainability job.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `EndpointInput` | [EndpointInput](shapes-7.md#endpointinput) | no |  |  |
| `BatchTransformInput` | [BatchTransformInput](shapes-7.md#batchtransforminput) | no |  | Input object for the batch transform job. |

### ModelQualityJobInput

- Kind: structure
- The input for the model quality monitoring job. Currently endpoints are supported for input for model quality monitoring jobs.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `EndpointInput` | [EndpointInput](shapes-7.md#endpointinput) | no |  |  |
| `BatchTransformInput` | [BatchTransformInput](shapes-7.md#batchtransforminput) | no |  | Input object for the batch transform job. |
| `GroundTruthS3Input` | [MonitoringGroundTruthS3Input](shapes-6.md#monitoringgroundtruths3input) | yes |  | The ground truth label provided for the model. |

### MonitoringClusterConfig

- Kind: structure
- Configuration for the cluster used to run model monitoring jobs.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `InstanceCount` | integer | yes | range 1..100 | The number of ML compute instances to use in the model monitoring job. For distributed processing jobs, specify a value greater than 1. The default value is 1. |
| `InstanceType` | [ProcessingInstanceType](shapes-7.md#processinginstancetype) | yes |  | The ML compute instance type for the processing job. |
| `VolumeSizeInGB` | integer | yes | range 1..16384 | The size of the ML storage volume, in gigabytes, that you want to provision. You must specify sufficient ML storage for your scenario. |
| `VolumeKmsKeyId` | string | no | length 0..2048; pattern `^[a-zA-Z0-9:/_-]*$` | The Key Management Service (KMS) key that Amazon SageMaker AI uses to encrypt data on the storage volume attached to the ML compute instance(s) that run the model monitoring job. |

### MonitoringInput

- Kind: structure
- The inputs for a monitoring job.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `EndpointInput` | [EndpointInput](shapes-7.md#endpointinput) | no |  | The endpoint for a monitoring job. |
| `BatchTransformInput` | [BatchTransformInput](shapes-7.md#batchtransforminput) | no |  | Input object for the batch transform job. |

### MonitoringOutput

- Kind: structure
- The output object for a monitoring job.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `S3Output` | [MonitoringS3Output](shapes-7.md#monitorings3output) | yes |  | The Amazon S3 storage location where the results of a monitoring job are saved. |

### MonitoringOutputConfig

- Kind: structure
- The output configuration for monitoring jobs.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `MonitoringOutputs` | list<[MonitoringOutput](shapes-7.md#monitoringoutput)> | yes | length 1..1 | Monitoring outputs for monitoring jobs. This is where the output of the periodic monitoring jobs is uploaded. |
| `KmsKeyId` | string | no | length 0..2048; pattern `^[a-zA-Z0-9:/_-]*$` | The Key Management Service (KMS) key that Amazon SageMaker AI uses to encrypt the model artifacts at rest using Amazon S3 server-side encryption. |

### MonitoringResources

- Kind: structure
- Identifies the resources to deploy for a monitoring job.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `ClusterConfig` | [MonitoringClusterConfig](shapes-7.md#monitoringclusterconfig) | yes |  | The configuration for the cluster resources used to run the processing job. |

### MonitoringS3Output

- Kind: structure
- Information about where and how you want to store the results of a monitoring job.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `S3Uri` | string | yes | length 0..512; pattern `^(https\|s3)://([^/]+)/?(.*)$` | A URI that identifies the Amazon S3 storage location where Amazon SageMaker AI saves the results of a monitoring job. |
| `LocalPath` | string | yes | length 0..256; pattern `.*` | The local path to the Amazon S3 storage location where Amazon SageMaker AI saves the results of a monitoring job. LocalPath is an absolute path for the output data. |
| `S3UploadMode` | [ProcessingS3UploadMode](shapes-7.md#processings3uploadmode) | no |  | Whether to upload the results of the monitoring job continuously or after the job completes. |

### NestedFilters

- Kind: structure
- A list of nested [Filter](https://docs.aws.amazon.com/sagemaker/latest/APIReference/API_Filter.html) objects. A resource must satisfy the conditions of all filters to be included in the results returned from the [Search](https://docs.aws.amazon.com/sagemaker/latest/APIReference/API_Search.html) API.<br>For example, to filter on a training job's `InputDataConfig` property with a specific channel name and `S3Uri` prefix, define the following filters:<br>- `'{Name:"InputDataConfig.ChannelName", "Operator":"Equals", "Value":"train"}',`<br>- `'{Name:"InputDataConfig.DataSource.S3DataSource.S3Uri", "Operator":"Contains", "Value":"mybucket/catdata"}'`

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `NestedPropertyName` | string | yes | length 1..255; pattern `^.+$` | The name of the property to use in the nested filters. The value must match a listed property name, such as `InputDataConfig`. |
| `Filters` | list<[Filter](shapes-7.md#filter)> | yes | length 1..20 | A list of filters. Each filter acts on a property. Filters must contain at least one `Filters` value. For example, a `NestedFilters` call might include a filter on the `PropertyName` parameter of the `InputDataConfig` property: `InputDataConfig.DataSource.S3DataSource.S3Uri`. |

### NotebookInstanceAcceleratorType

- Kind: enum

| Value | Description |
|---|---|
| `ml.eia1.medium` |  |
| `ml.eia1.large` |  |
| `ml.eia1.xlarge` |  |
| `ml.eia2.medium` |  |
| `ml.eia2.large` |  |
| `ml.eia2.xlarge` |  |

### NotebookInstanceLifecycleConfigSortKey

- Kind: enum

| Value | Description |
|---|---|
| `Name` |  |
| `CreationTime` |  |
| `LastModifiedTime` |  |

### NotebookInstanceLifecycleConfigSortOrder

- Kind: enum

| Value | Description |
|---|---|
| `Ascending` |  |
| `Descending` |  |

### NotebookInstanceLifecycleConfigSummary

- Kind: structure
- Provides a summary of a notebook instance lifecycle configuration.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `NotebookInstanceLifecycleConfigName` | string | yes | length 0..63; pattern `^[a-zA-Z0-9](-*[a-zA-Z0-9])*$` | The name of the lifecycle configuration. |
| `NotebookInstanceLifecycleConfigArn` | string | yes | length 0..256 | The Amazon Resource Name (ARN) of the lifecycle configuration. |
| `CreationTime` | timestamp | no |  | A timestamp that tells when the lifecycle configuration was created. |
| `LastModifiedTime` | timestamp | no |  | A timestamp that tells when the lifecycle configuration was last modified. |

### NotebookInstanceLifecycleHook

- Kind: structure
- Contains the notebook instance lifecycle configuration script.<br>Each lifecycle configuration script has a limit of 16384 characters.<br>The value of the `$PATH` environment variable that is available to both scripts is `/sbin:bin:/usr/sbin:/usr/bin`.<br>View Amazon CloudWatch Logs for notebook instance lifecycle configurations in log group `/aws/sagemaker/NotebookInstances` in log stream `[notebook-instance-name]/[LifecycleConfigHook]`.<br>Lifecycle configuration scripts cannot run for longer than 5 minutes. If a script runs for longer than 5 minutes, it fails and the notebook instance is not created or started.<br>For information about notebook instance lifestyle configurations, see [Step 2.1: (Optional) Customize a Notebook Instance](https://docs.aws.amazon.com/sagemaker/latest/dg/notebook-lifecycle-config.html).

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Content` | string | no | length 1..16384; pattern `^[\S\s]+$` | A base64-encoded string that contains a shell script for a notebook instance lifecycle configuration. |

### NotebookInstanceSortKey

- Kind: enum

| Value | Description |
|---|---|
| `Name` |  |
| `CreationTime` |  |
| `Status` |  |

### NotebookInstanceSortOrder

- Kind: enum

| Value | Description |
|---|---|
| `Ascending` |  |
| `Descending` |  |

### NotebookInstanceStatus

- Kind: enum

| Value | Description |
|---|---|
| `Pending` |  |
| `InService` |  |
| `Stopping` |  |
| `Stopped` |  |
| `Failed` |  |
| `Deleting` |  |
| `Updating` |  |
| `PendingMaintenance` |  |
| `InMaintenance` |  |

### NotebookInstanceSummary

- Kind: structure
- Provides summary information for an SageMaker AI notebook instance.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `NotebookInstanceName` | string | yes | length 0..63; pattern `^[a-zA-Z0-9](-*[a-zA-Z0-9])*$` | The name of the notebook instance that you want a summary for. |
| `NotebookInstanceArn` | string | yes | length 0..256 | The Amazon Resource Name (ARN) of the notebook instance. |
| `NotebookInstanceStatus` | [NotebookInstanceStatus](shapes-7.md#notebookinstancestatus) | no |  | The status of the notebook instance. |
| `Url` | string | no |  | The URL that you use to connect to the Jupyter notebook running in your notebook instance. |
| `InstanceType` | [InstanceType](shapes-5.md#instancetype) | no |  | The type of ML compute instance that the notebook instance is running on. |
| `CreationTime` | timestamp | no |  | A timestamp that shows when the notebook instance was created. |
| `LastModifiedTime` | timestamp | no |  | A timestamp that shows when the notebook instance was last modified. |
| `NotebookInstanceLifecycleConfigName` | string | no | length 0..63; pattern `^[a-zA-Z0-9](-*[a-zA-Z0-9])*$` | The name of a notebook instance lifecycle configuration associated with this notebook instance.<br>For information about notebook instance lifestyle configurations, see [Step 2.1: (Optional) Customize a Notebook Instance](https://docs.aws.amazon.com/sagemaker/latest/dg/notebook-lifecycle-config.html). |
| `DefaultCodeRepository` | string | no | length 1..1024; pattern `^https://([^/]+)/?(.*)$\|^[a-zA-Z0-9](-*[a-zA-Z0-9])*$` | The Git repository associated with the notebook instance as its default code repository. This can be either the name of a Git repository stored as a resource in your account, or the URL of a Git repository in [Amazon Web Services CodeCommit](https://docs.aws.amazon.com/codecommit/latest/userguide/welcome.html) or in any other Git repository. When you open a notebook instance, it opens in the directory that contains this repository. For more information, see [Associating Git Repositories with SageMaker AI Notebook Instances](https://docs.aws.amazon.com/sagemaker/latest/dg/nbi-git-repo.html). |
| `AdditionalCodeRepositories` | list<string> | no | length 0..3 | An array of up to three Git repositories associated with the notebook instance. These can be either the names of Git repositories stored as resources in your account, or the URL of Git repositories in [Amazon Web Services CodeCommit](https://docs.aws.amazon.com/codecommit/latest/userguide/welcome.html) or in any other Git repository. These repositories are cloned at the same level as the default repository of your notebook instance. For more information, see [Associating Git Repositories with SageMaker AI Notebook Instances](https://docs.aws.amazon.com/sagemaker/latest/dg/nbi-git-repo.html). |

### NotebookOutputOption

- Kind: enum

| Value | Description |
|---|---|
| `Allowed` |  |
| `Disabled` |  |

### NotificationConfiguration

- Kind: structure
- Configures Amazon SNS notifications of available or expiring work items for work teams.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `NotificationTopicArn` | string | no | pattern `^arn:aws[a-z\-]*:sns:[a-z0-9\-]*:[0-9]{12}:[a-zA-Z0-9_.-]*$` | The ARN for the Amazon SNS topic to which notifications should be published. |

### ObjectiveStatus

- Kind: enum

| Value | Description |
|---|---|
| `Succeeded` |  |
| `Pending` |  |
| `Failed` |  |

### ObjectiveStatusCounters

- Kind: structure
- Specifies the number of training jobs that this hyperparameter tuning job launched, categorized by the status of their objective metric. The objective metric status shows whether the final objective metric for the training job has been evaluated by the tuning job and used in the hyperparameter tuning process.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Succeeded` | integer | no | range 0.. | The number of training jobs whose final objective metric was evaluated by the hyperparameter tuning job and used in the hyperparameter tuning process. |
| `Pending` | integer | no | range 0.. | The number of training jobs that are in progress and pending evaluation of their final objective metric. |
| `Failed` | integer | no | range 0.. | The number of training jobs whose final objective metric was not evaluated and used in the hyperparameter tuning process. This typically occurs when the training job failed or did not emit an objective metric. |

### OfflineStoreStatus

- Kind: structure
- The status of `OfflineStore`.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Status` | [OfflineStoreStatusValue](shapes-7.md#offlinestorestatusvalue) | yes |  | An `OfflineStore` status. |
| `BlockedReason` | string | no | length 0..1024 | The justification for why the OfflineStoreStatus is Blocked (if applicable). |

### OfflineStoreStatusValue

- Kind: enum

| Value | Description |
|---|---|
| `Active` |  |
| `Blocked` |  |
| `Disabled` |  |

### OidcConfig

- Kind: structure
- Use this parameter to configure your OIDC Identity Provider (IdP).

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `ClientId` | string | yes | length 1..1024; pattern `^[ -~]+$` | The OIDC IdP client ID used to configure your private workforce. |
| `ClientSecret` | string | yes | length 1..1024; pattern `^[ -~]+$`; sensitive | The OIDC IdP client secret used to configure your private workforce. |
| `Issuer` | string | yes | length 0..500; pattern `^https://\S+$` | The OIDC IdP issuer used to configure your private workforce. |
| `AuthorizationEndpoint` | string | yes | length 0..500; pattern `^https://\S+$` | The OIDC IdP authorization endpoint used to configure your private workforce. |
| `TokenEndpoint` | string | yes | length 0..500; pattern `^https://\S+$` | The OIDC IdP token endpoint used to configure your private workforce. |
| `UserInfoEndpoint` | string | yes | length 0..500; pattern `^https://\S+$` | The OIDC IdP user information endpoint used to configure your private workforce. |
| `LogoutEndpoint` | string | yes | length 0..500; pattern `^https://\S+$` | The OIDC IdP logout endpoint used to configure your private workforce. |
| `JwksUri` | string | yes | length 0..500; pattern `^https://\S+$` | The OIDC IdP JSON Web Key Set (Jwks) URI used to configure your private workforce. |
| `Scope` | string | no | length 0..1024; pattern `^[!#-\[\]-~]+( [!#-\[\]-~]+)*$` | An array of string identifiers used to refer to the specific pieces of user data or claims that the client application wants to access. |
| `AuthenticationRequestExtraParams` | map<string, string> | no | length 0..10 | A string to string map of identifiers specific to the custom identity provider (IdP) being used. |

### OidcConfigForResponse

- Kind: structure
- Your OIDC IdP workforce configuration.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `ClientId` | string | no | length 1..1024; pattern `^[ -~]+$` | The OIDC IdP client ID used to configure your private workforce. |
| `Issuer` | string | no | length 0..500; pattern `^https://\S+$` | The OIDC IdP issuer used to configure your private workforce. |
| `AuthorizationEndpoint` | string | no | length 0..500; pattern `^https://\S+$` | The OIDC IdP authorization endpoint used to configure your private workforce. |
| `TokenEndpoint` | string | no | length 0..500; pattern `^https://\S+$` | The OIDC IdP token endpoint used to configure your private workforce. |
| `UserInfoEndpoint` | string | no | length 0..500; pattern `^https://\S+$` | The OIDC IdP user information endpoint used to configure your private workforce. |
| `LogoutEndpoint` | string | no | length 0..500; pattern `^https://\S+$` | The OIDC IdP logout endpoint used to configure your private workforce. |
| `JwksUri` | string | no | length 0..500; pattern `^https://\S+$` | The OIDC IdP JSON Web Key Set (Jwks) URI used to configure your private workforce. |
| `Scope` | string | no | length 0..1024; pattern `^[!#-\[\]-~]+( [!#-\[\]-~]+)*$` | An array of string identifiers used to refer to the specific pieces of user data or claims that the client application wants to access. |
| `AuthenticationRequestExtraParams` | map<string, string> | no | length 0..10 | A string to string map of identifiers specific to the custom identity provider (IdP) being used. |

### OidcMemberDefinition

- Kind: structure
- A list of user groups that exist in your OIDC Identity Provider (IdP). One to ten groups can be used to create a single private work team. When you add a user group to the list of `Groups`, you can add that user group to one or more private work teams. If you add a user group to a private work team, all workers in that user group are added to the work team.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Groups` | list<string> | no | length 1..10 | A list of comma seperated strings that identifies user groups in your OIDC IdP. Each user group is made up of a group of private workers. |

### OnlineStoreSecurityConfig

- Kind: structure
- The security configuration for `OnlineStore`.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `KmsKeyId` | string | no | length 0..2048; pattern `^[a-zA-Z0-9:/_-]*$` | The Amazon Web Services Key Management Service (KMS) key ARN that SageMaker Feature Store uses to encrypt the Amazon S3 objects at rest using Amazon S3 server-side encryption.<br>The caller (either user or IAM role) of `CreateFeatureGroup` must have below permissions to the `OnlineStore` `KmsKeyId`:<br>- `"kms:Encrypt"`<br>- `"kms:Decrypt"`<br>- `"kms:DescribeKey"`<br>- `"kms:CreateGrant"`<br>- `"kms:RetireGrant"`<br>- `"kms:ReEncryptFrom"`<br>- `"kms:ReEncryptTo"`<br>- `"kms:GenerateDataKey"`<br>- `"kms:ListAliases"`<br>- `"kms:ListGrants"`<br>- `"kms:RevokeGrant"`<br>The caller (either user or IAM role) to all DataPlane operations (`PutRecord`, `GetRecord`, `DeleteRecord`) must have the following permissions to the `KmsKeyId`:<br>- `"kms:Decrypt"` |

### Operator

- Kind: enum

| Value | Description |
|---|---|
| `Equals` |  |
| `NotEquals` |  |
| `GreaterThan` |  |
| `GreaterThanOrEqualTo` |  |
| `LessThan` |  |
| `LessThanOrEqualTo` |  |
| `Contains` |  |
| `Exists` |  |
| `NotExists` |  |
| `In` |  |

### OptimizationConfig

- Kind: union
- Settings for an optimization technique that you apply with a model optimization job.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `ModelQuantizationConfig` | [ModelQuantizationConfig](shapes-6.md#modelquantizationconfig) | no |  | Settings for the model quantization technique that's applied by a model optimization job. |
| `ModelCompilationConfig` | [ModelCompilationConfig](shapes-6.md#modelcompilationconfig) | no |  | Settings for the model compilation technique that's applied by a model optimization job. |
| `ModelShardingConfig` | [ModelShardingConfig](shapes-6.md#modelshardingconfig) | no |  | Settings for the model sharding technique that's applied by a model optimization job. |
| `ModelSpeculativeDecodingConfig` | [ModelSpeculativeDecodingConfig](shapes-6.md#modelspeculativedecodingconfig) | no |  | Settings for the model speculative decoding technique that's applied by a model optimization job. |

### OptimizationJobDeploymentInstanceType

- Kind: enum

| Value | Description |
|---|---|
| `ml.p4d.24xlarge` |  |
| `ml.p4de.24xlarge` |  |
| `ml.p5.48xlarge` |  |
| `ml.p5e.48xlarge` |  |
| `ml.p5en.48xlarge` |  |
| `ml.g4dn.xlarge` |  |
| `ml.g4dn.2xlarge` |  |
| `ml.g4dn.4xlarge` |  |
| `ml.g4dn.8xlarge` |  |
| `ml.g4dn.12xlarge` |  |
| `ml.g4dn.16xlarge` |  |
| `ml.g5.xlarge` |  |
| `ml.g5.2xlarge` |  |
| `ml.g5.4xlarge` |  |
| `ml.g5.8xlarge` |  |
| `ml.g5.12xlarge` |  |
| `ml.g5.16xlarge` |  |
| `ml.g5.24xlarge` |  |
| `ml.g5.48xlarge` |  |
| `ml.g6.xlarge` |  |
| `ml.g6.2xlarge` |  |
| `ml.g6.4xlarge` |  |
| `ml.g6.8xlarge` |  |
| `ml.g6.12xlarge` |  |
| `ml.g6.16xlarge` |  |
| `ml.g6.24xlarge` |  |
| `ml.g6.48xlarge` |  |
| `ml.g6e.xlarge` |  |
| `ml.g6e.2xlarge` |  |
| `ml.g6e.4xlarge` |  |
| `ml.g6e.8xlarge` |  |
| `ml.g6e.12xlarge` |  |
| `ml.g6e.16xlarge` |  |
| `ml.g6e.24xlarge` |  |
| `ml.g6e.48xlarge` |  |
| `ml.inf2.xlarge` |  |
| `ml.inf2.8xlarge` |  |
| `ml.inf2.24xlarge` |  |
| `ml.inf2.48xlarge` |  |
| `ml.trn1.2xlarge` |  |
| `ml.trn1.32xlarge` |  |
| `ml.trn1n.32xlarge` |  |
| `ml.p6-b200.48xlarge` |  |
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

### OptimizationJobModelSource

- Kind: structure
- The location of the source model to optimize with an optimization job.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `S3` | [OptimizationJobModelSourceS3](shapes-7.md#optimizationjobmodelsources3) | no |  | The Amazon S3 location of a source model to optimize with an optimization job. |
| `SageMakerModel` | [OptimizationSageMakerModel](shapes-7.md#optimizationsagemakermodel) | no |  | The name of an existing SageMaker model to optimize with an optimization job. |

### OptimizationJobModelSourceS3

- Kind: structure
- The Amazon S3 location of a source model to optimize with an optimization job.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `S3Uri` | string | no | length 0..1024; pattern `^(https\|s3)://([^/]+)/?(.*)$` | An Amazon S3 URI that locates a source model to optimize with an optimization job. |
| `ModelAccessConfig` | [OptimizationModelAccessConfig](shapes-7.md#optimizationmodelaccessconfig) | no |  | The access configuration settings for the source ML model for an optimization job, where you can accept the model end-user license agreement (EULA). |

### OptimizationJobOutputConfig

- Kind: structure
- Details for where to store the optimized model that you create with the optimization job.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `KmsKeyId` | string | no | length 0..2048; pattern `^[a-zA-Z0-9:/_-]*$` | The Amazon Resource Name (ARN) of a key in Amazon Web Services KMS. SageMaker uses they key to encrypt the artifacts of the optimized model when SageMaker uploads the model to Amazon S3. |
| `S3OutputLocation` | string | yes | length 0..1024; pattern `^(https\|s3)://([^/]+)/?(.*)$` | The Amazon S3 URI for where to store the optimized model that you create with an optimization job. |
| `SageMakerModel` | [OptimizationSageMakerModel](shapes-7.md#optimizationsagemakermodel) | no |  | The name of a SageMaker model to use as the output destination for an optimization job. |

### OptimizationJobStatus

- Kind: enum

| Value | Description |
|---|---|
| `INPROGRESS` |  |
| `COMPLETED` |  |
| `FAILED` |  |
| `STARTING` |  |
| `STOPPING` |  |
| `STOPPED` |  |

### OptimizationJobSummary

- Kind: structure
- Summarizes an optimization job by providing some of its key properties.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `OptimizationJobName` | string | yes | length 1..63; pattern `^[a-zA-Z0-9](-*[a-zA-Z0-9]){0,62}$` | The name that you assigned to the optimization job. |
| `OptimizationJobArn` | string | yes | length 0..256; pattern `^arn:aws[a-z\-]*:sagemaker:[a-z0-9\-]*:[0-9]{12}:optimization-job/` | The Amazon Resource Name (ARN) of the optimization job. |
| `CreationTime` | timestamp | yes |  | The time when you created the optimization job. |
| `OptimizationJobStatus` | [OptimizationJobStatus](shapes-7.md#optimizationjobstatus) | yes |  | The current status of the optimization job. |
| `OptimizationStartTime` | timestamp | no |  | The time when the optimization job started. |
| `OptimizationEndTime` | timestamp | no |  | The time when the optimization job finished processing. |
| `LastModifiedTime` | timestamp | no |  | The time when the optimization job was last updated. |
| `DeploymentInstanceType` | [OptimizationJobDeploymentInstanceType](shapes-7.md#optimizationjobdeploymentinstancetype) | yes |  | The type of instance that hosts the optimized model that you create with the optimization job. |
| `MaxInstanceCount` | integer | no | range 1.. | The maximum number of instances to use for the optimization job. |
| `OptimizationTypes` | list<string> | yes |  | The optimization techniques that are applied by the optimization job. |

### OptimizationModelAccessConfig

- Kind: structure
- The access configuration settings for the source ML model for an optimization job, where you can accept the model end-user license agreement (EULA).

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `AcceptEula` | boolean | yes |  | Specifies agreement to the model end-user license agreement (EULA). The `AcceptEula` value must be explicitly defined as `True` in order to accept the EULA that this model requires. You are responsible for reviewing and complying with any applicable license terms and making sure they are acceptable for your use case before downloading or using a model. |

### OptimizationOutput

- Kind: structure
- Output values produced by an optimization job.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `RecommendedInferenceImage` | string | no | length 0..255; pattern `^[\S]+$` | The image that SageMaker recommends that you use to host the optimized model that you created with an optimization job. |

### OptimizationSageMakerModel

- Kind: structure
- A SageMaker model to use as the source or destination for an optimization job.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `ModelName` | string | no | length 0..63; pattern `^[a-zA-Z0-9]([\-a-zA-Z0-9]*[a-zA-Z0-9])?$` | The name of a SageMaker model. |

### OptimizationVpcConfig

- Kind: structure
- A VPC in Amazon VPC that's accessible to an optimized that you create with an optimization job. You can control access to and from your resources by configuring a VPC. For more information, see [Give SageMaker Access to Resources in your Amazon VPC](https://docs.aws.amazon.com/sagemaker/latest/dg/infrastructure-give-access.html).

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `SecurityGroupIds` | list<string> | yes | length 1..5 | The VPC security group IDs, in the form `sg-xxxxxxxx`. Specify the security groups for the VPC that is specified in the `Subnets` field. |
| `Subnets` | list<string> | yes | length 1..16 | The ID of the subnets in the VPC to which you want to connect your optimized model. |

### OrderKey

- Kind: enum

| Value | Description |
|---|---|
| `Ascending` |  |
| `Descending` |  |

### OutputCompressionType

- Kind: enum

| Value | Description |
|---|---|
| `GZIP` |  |
| `NONE` |  |

### OutputDataConfig

- Kind: structure
- Provides information about how to store model training results (model artifacts).

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `KmsKeyId` | string | no | length 0..2048; pattern `^[a-zA-Z0-9:/_-]*$` | The Amazon Web Services Key Management Service (Amazon Web Services KMS) key that SageMaker uses to encrypt the model artifacts at rest using Amazon S3 server-side encryption. The `KmsKeyId` can be any of the following formats:<br>- // KMS Key ID<br>`"1234abcd-12ab-34cd-56ef-1234567890ab"`<br>- // Amazon Resource Name (ARN) of a KMS Key<br>`"arn:aws:kms:us-west-2:111122223333:key/1234abcd-12ab-34cd-56ef-1234567890ab"`<br>- // KMS Key Alias<br>`"alias/ExampleAlias"`<br>- // Amazon Resource Name (ARN) of a KMS Key Alias<br>`"arn:aws:kms:us-west-2:111122223333:alias/ExampleAlias"`<br>If you use a KMS key ID or an alias of your KMS key, the SageMaker execution role must include permissions to call `kms:Encrypt`. If you don't provide a KMS key ID, SageMaker uses the default KMS key for Amazon S3 for your role's account. For more information, see [KMS-Managed Encryption Keys](https://docs.aws.amazon.com/AmazonS3/latest/userguide/UsingKMSEncryption.html) in the Amazon Simple Storage Service Developer Guide. If the output data is stored in Amazon S3 Express One Zone, it is encrypted with server-side encryption with Amazon S3 managed keys (SSE-S3). KMS key is not supported for Amazon S3 Express One Zone<br>The KMS key policy must grant permission to the IAM role that you specify in your `CreateTrainingJob`, `CreateTransformJob`, or `CreateHyperParameterTuningJob` requests. For more information, see [Using Key Policies in Amazon Web Services KMS](https://docs.aws.amazon.com/kms/latest/developerguide/key-policies.html) in the Amazon Web Services Key Management Service Developer Guide. |
| `S3OutputPath` | string | yes | length 0..1024; pattern `^(https\|s3)://([^/]+)/?(.*)$` | Identifies the S3 path where you want SageMaker to store the model artifacts. For example, `s3://bucket-name/key-name-prefix`. |
| `CompressionType` | [OutputCompressionType](shapes-7.md#outputcompressiontype) | no |  | The model output compression type. Select `None` to output an uncompressed model, recommended for large model outputs. Defaults to gzip. |

### OutputParameter

- Kind: structure
- An output parameter of a pipeline step.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Name` | string | yes | length 0..256 | The name of the output parameter. |
| `Value` | string | yes | length 0..1024 | The value of the output parameter. |

### OwnershipSettings

- Kind: structure
- The collection of ownership settings for a space.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `OwnerUserProfileName` | string | yes | length 0..63; pattern `^[a-zA-Z0-9](-*[a-zA-Z0-9]){0,62}$` | The user profile who is the owner of the space. |

### OwnershipSettingsSummary

- Kind: structure
- Specifies summary information about the ownership settings.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `OwnerUserProfileName` | string | no | length 0..63; pattern `^[a-zA-Z0-9](-*[a-zA-Z0-9]){0,62}$` | The user profile who is the owner of the space. |

### ParallelismConfiguration

- Kind: structure
- Configuration that controls the parallelism of the pipeline. By default, the parallelism configuration specified applies to all executions of the pipeline unless overridden.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `MaxParallelExecutionSteps` | integer | yes | range 1.. | The max number of steps that can be executed in parallel. |

### Parameter

- Kind: structure
- Assigns a value to a named Pipeline parameter.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Name` | string | yes | length 1..256; pattern `^[A-Za-z0-9\-_]*$` | The name of the parameter to assign a value to. This parameter name must match a named parameter in the pipeline definition. |
| `Value` | string | yes | length 0..1024 | The literal value for the parameter. |

### ParameterRange

- Kind: structure
- Defines the possible values for categorical, continuous, and integer hyperparameters to be used by an algorithm.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `IntegerParameterRangeSpecification` | [IntegerParameterRangeSpecification](shapes-5.md#integerparameterrangespecification) | no |  | A `IntegerParameterRangeSpecification` object that defines the possible values for an integer hyperparameter. |
| `ContinuousParameterRangeSpecification` | [ContinuousParameterRangeSpecification](shapes-3.md#continuousparameterrangespecification) | no |  | A `ContinuousParameterRangeSpecification` object that defines the possible values for a continuous hyperparameter. |
| `CategoricalParameterRangeSpecification` | [CategoricalParameterRangeSpecification](shapes-2.md#categoricalparameterrangespecification) | no |  | A `CategoricalParameterRangeSpecification` object that defines the possible values for a categorical hyperparameter. |

### ParameterRanges

- Kind: structure
- Specifies ranges of integer, continuous, and categorical hyperparameters that a hyperparameter tuning job searches. The hyperparameter tuning job launches training jobs with hyperparameter values within these ranges to find the combination of values that result in the training job with the best performance as measured by the objective metric of the hyperparameter tuning job.<br>Note:<br>The maximum number of items specified for `Array Members` refers to the maximum number of hyperparameters for each range and also the maximum for the hyperparameter tuning job itself. That is, the sum of the number of hyperparameters for all the ranges can't exceed the maximum number specified.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `IntegerParameterRanges` | list<[IntegerParameterRange](shapes-5.md#integerparameterrange)> | no | length 0..30 | The array of [IntegerParameterRange](https://docs.aws.amazon.com/sagemaker/latest/APIReference/API_IntegerParameterRange.html) objects that specify ranges of integer hyperparameters that a hyperparameter tuning job searches. |
| `ContinuousParameterRanges` | list<[ContinuousParameterRange](shapes-4.md#continuousparameterrange)> | no | length 0..30 | The array of [ContinuousParameterRange](https://docs.aws.amazon.com/sagemaker/latest/APIReference/API_ContinuousParameterRange.html) objects that specify ranges of continuous hyperparameters that a hyperparameter tuning job searches. |
| `CategoricalParameterRanges` | list<[CategoricalParameterRange](shapes-2.md#categoricalparameterrange)> | no | length 0..30 | The array of [CategoricalParameterRange](https://docs.aws.amazon.com/sagemaker/latest/APIReference/API_CategoricalParameterRange.html) objects that specify ranges of categorical hyperparameters that a hyperparameter tuning job searches. |
| `AutoParameters` | list<[AutoParameter](shapes-2.md#autoparameter)> | no | length 0..100 | A list containing hyperparameter names and example values to be used by Autotune to determine optimal ranges for your tuning job. |

### ParameterType

- Kind: enum

| Value | Description |
|---|---|
| `Integer` |  |
| `Continuous` |  |
| `Categorical` |  |
| `FreeText` |  |

### Parent

- Kind: structure
- The trial that a trial component is associated with and the experiment the trial is part of. A component might not be associated with a trial. A component can be associated with multiple trials.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `TrialName` | string | no | length 1..120; pattern `^[a-zA-Z0-9](-*[a-zA-Z0-9]){0,119}$` | The name of the trial. |
| `ExperimentName` | string | no | length 1..120; pattern `^[a-zA-Z0-9](-*[a-zA-Z0-9]){0,119}$` | The name of the experiment. |

### ParentHyperParameterTuningJob

- Kind: structure
- A previously completed or stopped hyperparameter tuning job to be used as a starting point for a new hyperparameter tuning job.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `HyperParameterTuningJobName` | string | no | length 1..32; pattern `^[a-zA-Z0-9](-*[a-zA-Z0-9]){0,31}$` | The name of the hyperparameter tuning job to be used as a starting point for a new hyperparameter tuning job. |

### PartnerAppAuthType

- Kind: enum

| Value | Description |
|---|---|
| `IAM` |  |
| `IDC` |  |

### PartnerAppMaintenanceConfig

- Kind: structure
- Maintenance configuration settings for the SageMaker Partner AI App.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `MaintenanceWindowStart` | string | no | length 0..9; pattern `^(Mon\|Tue\|Wed\|Thu\|Fri\|Sat\|Sun):([01]\d\|2[0-3]):([0-5]\d)$` | The day and time of the week in Coordinated Universal Time (UTC) 24-hour standard time that weekly maintenance updates are scheduled. This value must take the following format: `3-letter-day:24-h-hour:minute`. For example: `TUE:03:30`. |

### PartnerAppStatus

- Kind: enum

| Value | Description |
|---|---|
| `Creating` |  |
| `Updating` |  |
| `Deleting` |  |
| `Available` |  |
| `Failed` |  |
| `UpdateFailed` |  |
| `Deleted` |  |

### PartnerAppSummary

- Kind: structure
- A subset of information related to a SageMaker Partner AI App. This information is used as part of the `ListPartnerApps` API response.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Arn` | string | no | length 1..128; pattern `^arn:aws[a-z\-]*:sagemaker:[a-z0-9\-]*:[0-9]{12}:partner-app\/app-[A-Z0-9]{12}$` | The ARN of the SageMaker Partner AI App. |
| `Name` | string | no | length 1..256; pattern `^[a-zA-Z0-9]+$` | The name of the SageMaker Partner AI App. |
| `Type` | [PartnerAppType](shapes-7.md#partnerapptype) | no |  | The type of SageMaker Partner AI App to create. Must be one of the following: `lakera-guard`, `comet`, `deepchecks-llm-evaluation`, or `fiddler`. |
| `Status` | [PartnerAppStatus](shapes-7.md#partnerappstatus) | no |  | The status of the SageMaker Partner AI App. |
| `CreationTime` | timestamp | no |  | The creation time of the SageMaker Partner AI App. |

### PartnerAppType

- Kind: enum

| Value | Description |
|---|---|
| `lakera-guard` |  |
| `comet` |  |
| `deepchecks-llm-evaluation` |  |
| `fiddler` |  |

### Peft

- Kind: enum

| Value | Description |
|---|---|
| `LORA` |  |

### Phase

- Kind: structure
- Defines the traffic pattern.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `InitialNumberOfUsers` | integer | no | range 1.. | Specifies how many concurrent users to start with. The value should be between 1 and 3. |
| `SpawnRate` | integer | no | range 0.. | Specified how many new users to spawn in a minute. |
| `DurationInSeconds` | integer | no | range 1.. | Specifies how long a traffic phase should be. For custom load tests, the value should be between 120 and 3600. This value should not exceed `JobDurationInSeconds`. |

### PipelineDefinitionS3Location

- Kind: structure
- The location of the pipeline definition stored in Amazon S3.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Bucket` | string | yes | length 3..63; pattern `^[a-z0-9][\.\-a-z0-9]{1,61}[a-z0-9]$` | Name of the S3 bucket. |
| `ObjectKey` | string | yes | length 1..1024; pattern `^.+$` | The object key (or key name) uniquely identifies the object in an S3 bucket. |
| `VersionId` | string | no | length 1..1024; pattern `^.+$` | Version Id of the pipeline definition file. If not specified, Amazon SageMaker will retrieve the latest version. |

### PipelineExecutionStatus

- Kind: enum

| Value | Description |
|---|---|
| `Executing` |  |
| `Stopping` |  |
| `Stopped` |  |
| `Failed` |  |
| `Succeeded` |  |
| `CompletedWithFailures` | The pipeline completed all reachable work after one or more steps failed. Every failed step was handled by a scheduled downstream step whose trigger is `Failed` or `Any`. |

### PipelineExecutionSummary

- Kind: structure
- A pipeline execution summary.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `PipelineExecutionArn` | string | no | length 0..2048; pattern `^arn:aws[a-z\-]*:sagemaker:[a-z0-9\-]*:[0-9]{12}:pipeline\/.*\/execution\/.*$` | The Amazon Resource Name (ARN) of the pipeline execution. |
| `StartTime` | timestamp | no |  | The start time of the pipeline execution. |
| `PipelineExecutionStatus` | [PipelineExecutionStatus](shapes-7.md#pipelineexecutionstatus) | no |  | The status of the pipeline execution. |
| `PipelineExecutionDescription` | string | no | length 0..3072; pattern `.*` | The description of the pipeline execution. |
| `PipelineExecutionDisplayName` | string | no | length 1..82; pattern `^[a-zA-Z0-9](-*[a-zA-Z0-9]){0,81}$` | The display name of the pipeline execution. |
| `PipelineExecutionFailureReason` | string | no | length 0..3072 | A message generated by SageMaker Pipelines describing why the pipeline execution failed. |
| `PipelineVersionAliases` | list<string> | no | length 0..10 | The aliases currently assigned to the pipeline version that the execution ran. |

### PipelineExperimentConfig

- Kind: structure
- Specifies the names of the experiment and trial created by a pipeline.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `ExperimentName` | string | no | length 1..120; pattern `^[a-zA-Z0-9](-*[a-zA-Z0-9]){0,119}$` | The name of the experiment. |
| `TrialName` | string | no | length 1..120; pattern `^[a-zA-Z0-9](-*[a-zA-Z0-9]){0,119}$` | The name of the trial. |

### PipelineManagedBy

- Kind: enum

| Value | Description |
|---|---|
| `AWS` |  |
| `CUSTOMER` |  |

### PipelineStatus

- Kind: enum

| Value | Description |
|---|---|
| `Active` |  |
| `Deleting` |  |

### PipelineSummary

- Kind: structure
- A summary of a pipeline.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `PipelineArn` | string | no | length 0..2048; pattern `^arn:aws[a-z\-]*:sagemaker:[a-z0-9\-]*:([0-9]{12}\|aws):pipeline/` | The Amazon Resource Name (ARN) of the pipeline. |
| `PipelineName` | string | no | length 1..256; pattern `^[a-zA-Z0-9](-*[a-zA-Z0-9]){0,255}$` | The name of the pipeline. |
| `PipelineDisplayName` | string | no | length 1..256; pattern `^[a-zA-Z0-9](-*[a-zA-Z0-9]){0,255}$` | The display name of the pipeline. |
| `PipelineDescription` | string | no | length 0..3072; pattern `.*` | The description of the pipeline. |
| `RoleArn` | string | no | length 20..2048; pattern `^arn:aws[a-z\-]*:iam::\d{12}:role/?[a-zA-Z_0-9+=,.@\-_/]+$` | The Amazon Resource Name (ARN) that the pipeline used to execute. |
| `CreationTime` | timestamp | no |  | The creation time of the pipeline. |
| `LastModifiedTime` | timestamp | no |  | The time that the pipeline was last modified. |
| `LastExecutionTime` | timestamp | no |  | The last time that a pipeline execution began. |

### PipelineVersionSummary

- Kind: structure
- The summary of the pipeline version.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `PipelineArn` | string | no | length 0..2048; pattern `^arn:aws[a-z\-]*:sagemaker:[a-z0-9\-]*:([0-9]{12}\|aws):pipeline/` | The Amazon Resource Name (ARN) of the pipeline. |
| `PipelineVersionId` | long | no | range 1.. | The ID of the pipeline version. |
| `CreationTime` | timestamp | no |  | The creation time of the pipeline version. |
| `PipelineVersionDescription` | string | no | length 0..3072; pattern `.*` | The description of the pipeline version. |
| `PipelineVersionDisplayName` | string | no | length 1..82; pattern `^[a-zA-Z0-9](-*[a-zA-Z0-9]){0,81}$` | The display name of the pipeline version. |
| `LastExecutionPipelineExecutionArn` | string | no | length 0..2048; pattern `^arn:aws[a-z\-]*:sagemaker:[a-z0-9\-]*:[0-9]{12}:pipeline\/.*\/execution\/.*$` | The Amazon Resource Name (ARN) of the most recent pipeline execution created from this pipeline version. |
| `PipelineVersionAliases` | list<string> | no | length 0..10 | The aliases assigned to the pipeline version. |

### PlacementSpecification

- Kind: structure
- Specifies how instances should be placed on a specific UltraServer.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `UltraServerId` | string | no | length 0..256 | The unique identifier of the UltraServer where instances should be placed. |
| `InstanceCount` | integer | yes | range 0.. | The number of ML compute instances required to be placed together on the same UltraServer. Minimum value of 1. |

### PredefinedMetricSpecification

- Kind: structure
- A specification for a predefined metric.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `PredefinedMetricType` | string | no |  | The metric type. You can only apply SageMaker metric types to SageMaker endpoints. |

### PreemptTeamTasks

- Kind: enum

| Value | Description |
|---|---|
| `Never` |  |
| `LowerPriority` |  |

### PrefixAwareRoutingConfig

- Kind: structure
- The configuration for prefix-aware routing on a SageMaker real-time inference endpoint. Specify `PrefixLength` and `ConcurrencyThreshold` to control routing behavior.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `PrefixLength` | integer | no | range 1024..65536 | The maximum length of the prefix used for routing decisions. Required when `RoutingStrategy` is `PREFIX_AWARE`.<br>- For the SageMaker Runtime `InvokeEndpoint` and `InvokeEndpointWithResponseStream` APIs, this value specifies the number of bytes from the beginning of the request body.<br>- For OpenAI-compatible API, this value specifies the number of characters from the text content of the messages array.<br>The endpoint routes requests that share the same prefix to the same instance and, when that instance hosts more than one copy of the invoked inference component, to the same copy. Set this value to cover shared content (such as system prompts) plus enough unique content to distribute workloads across instances and copies. |
| `ConcurrencyThreshold` | integer | no | range 1..1024 | The number of in-flight requests on the selected instance or inference component copy at which the endpoint routes a request to another copy or instance. Required when `RoutingStrategy` is `PREFIX_AWARE`.<br>On an endpoint without inference components, the endpoint compares this threshold with the number of in-flight requests on the selected instance. When that number reaches the threshold, the endpoint routes the request to another instance.<br>On an endpoint with inference components, the endpoint compares this threshold with the number of in-flight requests on the selected copy of the invoked inference component. Requests to other inference components on the same instance don't count. When the instance hosts more than one copy of the inference component, the endpoint routes requests that share a prefix to the same copy and, while that copy has reached the threshold, to another copy on the instance that is under the threshold. When every copy on the instance has reached the threshold, the endpoint routes the request to another instance.<br>The threshold applies to every instance and every copy of every inference component in the production variant, so choose a value that suits the instance or copy that can serve the fewest concurrent requests. |

### PresignedUrlAccessConfig

- Kind: structure
- Configuration for accessing hub content through presigned URLs, including license agreement acceptance and URL validation settings.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `AcceptEula` | boolean | no |  | Indicates acceptance of the End User License Agreement (EULA) for gated models. Set to true to acknowledge acceptance of the license terms required for accessing gated content. |
| `ExpectedS3Url` | string | no | length 0..1024; pattern `^(https\|s3)://([^/]+)/?(.*)$` | The expected S3 URL prefix for validation purposes. This parameter helps ensure consistency between the resolved S3 URIs and the deployment configuration, reducing potential compatibility issues. |

### PriorityClass

- Kind: structure
- Priority class configuration. When included in `PriorityClasses`, these class configurations define how tasks are queued.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Name` | string | yes | pattern `^[a-z0-9]([-a-z0-9]*[a-z0-9]){0,39}?$` | Name of the priority class. |
| `Weight` | integer | yes | range 0..100 | Weight of the priority class. The value is within a range from 0 to 100, where 0 is the default.<br>A weight of 0 is the lowest priority and 100 is the highest. Weight 0 is the default. |

### ProblemType

- Kind: enum

| Value | Description |
|---|---|
| `BinaryClassification` |  |
| `MulticlassClassification` |  |
| `Regression` |  |

### ProcessingClusterConfig

- Kind: structure
- Configuration for the cluster used to run a processing job.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `InstanceCount` | integer | no | range 1..100 | The number of ML compute instances to use in the processing job. For distributed processing jobs, specify a value greater than 1. The default value is 1. |
| `InstanceType` | [ProcessingInstanceType](shapes-7.md#processinginstancetype) | no |  | The ML compute instance type for the processing job. |
| `VolumeSizeInGB` | integer | yes | range 1..16384 | The size of the ML storage volume in gigabytes that you want to provision. You must specify sufficient ML storage for your scenario.<br>Note:<br>Certain Nitro-based instances include local storage with a fixed total size, dependent on the instance type. When using these instances for processing, Amazon SageMaker mounts the local instance storage instead of Amazon EBS gp2 storage. You can't request a `VolumeSizeInGB` greater than the total size of the local instance storage.<br>For a list of instance types that support local instance storage, including the total size per instance type, see [Instance Store Volumes](https://docs.aws.amazon.com/AWSEC2/latest/UserGuide/InstanceStorage.html#instance-store-volumes). |
| `VolumeKmsKeyId` | string | no | length 0..2048; pattern `^[a-zA-Z0-9:/_-]*$` | The Amazon Web Services Key Management Service (Amazon Web Services KMS) key that Amazon SageMaker uses to encrypt data on the storage volume attached to the ML compute instance(s) that run the processing job.<br>Note:<br>Certain Nitro-based instances include local storage, dependent on the instance type. Local storage volumes are encrypted using a hardware module on the instance. You can't request a `VolumeKmsKeyId` when using an instance type with local storage.<br>For a list of instance types that support local instance storage, see [Instance Store Volumes](https://docs.aws.amazon.com/AWSEC2/latest/UserGuide/InstanceStorage.html#instance-store-volumes).<br>For more information about local instance storage encryption, see [SSD Instance Store Volumes](https://docs.aws.amazon.com/AWSEC2/latest/UserGuide/ssd-instance-store.html). |
| `InstancePreferences` | list<[ProcessingInstancePreference](shapes-7.md#processinginstancepreference)> | no | length 1..5 | An ordered list of ML compute instance types for the processing job, in priority order. Amazon SageMaker launches the job on the first instance type in the list that has available capacity. If capacity is insufficient, Amazon SageMaker evaluates the next instance type in the list. Exactly one instance type is selected for the job.<br>`InstancePreferences` is mutually exclusive with `InstanceType`. |
| `SelectedInstanceType` | [ProcessingInstanceType](shapes-7.md#processinginstancetype) | no |  | The instance type that Amazon SageMaker selected for the job from `InstancePreferences`. Returned by `[DescribeProcessingJob](https://docs.aws.amazon.com/sagemaker/latest/APIReference/API_DescribeProcessingJob.html)` after an instance type is selected. This field is read-only and isn't accepted in `CreateProcessingJob` requests. |
| `SelectedInstanceCount` | integer | no | range 1..100 | The number of instances of `SelectedInstanceType` that the job launched with. The job is billed for this instance type and count. Returned by `DescribeProcessingJob` after an instance type is selected. This field is read-only and isn't accepted in `CreateProcessingJob` requests. |

### ProcessingFeatureStoreOutput

- Kind: structure
- Configuration for processing job outputs in Amazon SageMaker Feature Store.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `FeatureGroupName` | string | yes | length 1..64; pattern `^[a-zA-Z0-9]([_-]*[a-zA-Z0-9]){0,63}$` | The name of the Amazon SageMaker FeatureGroup to use as the destination for processing job output. Note that your processing script is responsible for putting records into your Feature Store. |

### ProcessingInstancePreference

- Kind: structure
- A candidate instance type preference in a processing `InstancePreferences` list.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `InstanceType` | [ProcessingInstanceType](shapes-7.md#processinginstancetype) | yes |  | The ML compute instance type. An instance type can appear only once in an `InstancePreferences` list. |
| `InstanceCount` | integer | no | range 1..100 | The number of instances to launch if this instance type is selected. Specify the instance count for the processing job in one of the following two ways:<br>- Per preference – Set `InstanceCount` on every preference in the `InstancePreferences` list and don't set `ProcessingClusterConfig$InstanceCount`. Use this when each instance type needs a different number of instances to deliver equivalent compute.<br>- One count for the job – Set `ProcessingClusterConfig$InstanceCount` and omit it from every preference. Amazon SageMaker applies this to all instance types in the list.<br>For example, in a list of five preferences, either all five specify `InstanceCount` or none of them do. Amazon SageMaker rejects requests that set `InstanceCount` on only some preferences, that set it both per preference and in `ProcessingClusterConfig`, or that omit it in both places. |

### ProcessingInstanceType

- Kind: enum

| Value | Description |
|---|---|
| `ml.t3.medium` |  |
| `ml.t3.large` |  |
| `ml.t3.xlarge` |  |
| `ml.t3.2xlarge` |  |
| `ml.m4.xlarge` |  |
| `ml.m4.2xlarge` |  |
| `ml.m4.4xlarge` |  |
| `ml.m4.10xlarge` |  |
| `ml.m4.16xlarge` |  |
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
| `ml.c5.xlarge` |  |
| `ml.c5.2xlarge` |  |
| `ml.c5.4xlarge` |  |
| `ml.c5.9xlarge` |  |
| `ml.c5.18xlarge` |  |
| `ml.m5.large` |  |
| `ml.m5.xlarge` |  |
| `ml.m5.2xlarge` |  |
| `ml.m5.4xlarge` |  |
| `ml.m5.12xlarge` |  |
| `ml.m5.24xlarge` |  |
| `ml.r5.large` |  |
| `ml.r5.xlarge` |  |
| `ml.r5.2xlarge` |  |
| `ml.r5.4xlarge` |  |
| `ml.r5.8xlarge` |  |
| `ml.r5.12xlarge` |  |
| `ml.r5.16xlarge` |  |
| `ml.r5.24xlarge` |  |
| `ml.g4dn.xlarge` |  |
| `ml.g4dn.2xlarge` |  |
| `ml.g4dn.4xlarge` |  |
| `ml.g4dn.8xlarge` |  |
| `ml.g4dn.12xlarge` |  |
| `ml.g4dn.16xlarge` |  |
| `ml.g5.xlarge` |  |
| `ml.g5.2xlarge` |  |
| `ml.g5.4xlarge` |  |
| `ml.g5.8xlarge` |  |
| `ml.g5.16xlarge` |  |
| `ml.g5.12xlarge` |  |
| `ml.g5.24xlarge` |  |
| `ml.g5.48xlarge` |  |
| `ml.r5d.large` |  |
| `ml.r5d.xlarge` |  |
| `ml.r5d.2xlarge` |  |
| `ml.r5d.4xlarge` |  |
| `ml.r5d.8xlarge` |  |
| `ml.r5d.12xlarge` |  |
| `ml.r5d.16xlarge` |  |
| `ml.r5d.24xlarge` |  |
| `ml.g6.xlarge` |  |
| `ml.g6.2xlarge` |  |
| `ml.g6.4xlarge` |  |
| `ml.g6.8xlarge` |  |
| `ml.g6.12xlarge` |  |
| `ml.g6.16xlarge` |  |
| `ml.g6.24xlarge` |  |
| `ml.g6.48xlarge` |  |
| `ml.g6e.xlarge` |  |
| `ml.g6e.2xlarge` |  |
| `ml.g6e.4xlarge` |  |
| `ml.g6e.8xlarge` |  |
| `ml.g6e.12xlarge` |  |
| `ml.g6e.16xlarge` |  |
| `ml.g6e.24xlarge` |  |
| `ml.g6e.48xlarge` |  |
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
| `ml.c6i.4xlarge` |  |
| `ml.c6i.8xlarge` |  |
| `ml.c6i.12xlarge` |  |
| `ml.c6i.16xlarge` |  |
| `ml.c6i.24xlarge` |  |
| `ml.c6i.32xlarge` |  |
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
| `ml.p5.4xlarge` |  |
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

### ProcessingJobStatus

- Kind: enum

| Value | Description |
|---|---|
| `InProgress` |  |
| `Completed` |  |
| `Failed` |  |
| `Stopping` |  |
| `Stopped` |  |

### ProcessingJobStepMetadata

- Kind: structure
- Metadata for a processing job step.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Arn` | string | no | length 0..256; pattern `^arn:aws[a-z\-]*:sagemaker:[a-z0-9\-]*:[0-9]{12}:processing-job/[a-zA-Z0-9](-*[a-zA-Z0-9]){0,62}$` | The Amazon Resource Name (ARN) of the processing job. |

### ProcessingJobSummary

- Kind: structure
- Summary of information about a processing job.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `ProcessingJobName` | string | yes | length 1..63; pattern `^[a-zA-Z0-9](-*[a-zA-Z0-9]){0,62}$` | The name of the processing job. |
| `ProcessingJobArn` | string | yes | length 0..256; pattern `^arn:aws[a-z\-]*:sagemaker:[a-z0-9\-]*:[0-9]{12}:processing-job/[a-zA-Z0-9](-*[a-zA-Z0-9]){0,62}$` | The Amazon Resource Name (ARN) of the processing job.. |
| `CreationTime` | timestamp | yes |  | The time at which the processing job was created. |
| `ProcessingEndTime` | timestamp | no |  | The time at which the processing job completed. |
| `LastModifiedTime` | timestamp | no |  | A timestamp that indicates the last time the processing job was modified. |
| `ProcessingJobStatus` | [ProcessingJobStatus](shapes-7.md#processingjobstatus) | yes |  | The status of the processing job. |
| `FailureReason` | string | no | length 0..1024 | A string, up to one KB in size, that contains the reason a processing job failed, if it failed. |
| `ExitMessage` | string | no | length 0..1024; pattern `^[\S\s]*$` | An optional string, up to one KB in size, that contains metadata from the processing container when the processing job exits. |

### ProcessingOutput

- Kind: structure
- Describes the results of a processing job. The processing output must specify exactly one of either `S3Output` or `FeatureStoreOutput` types.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `OutputName` | string | yes |  | The name for the processing job output. |
| `S3Output` | [ProcessingS3Output](shapes-7.md#processings3output) | no |  | Configuration for processing job outputs in Amazon S3. |
| `FeatureStoreOutput` | [ProcessingFeatureStoreOutput](shapes-7.md#processingfeaturestoreoutput) | no |  | Configuration for processing job outputs in Amazon SageMaker Feature Store. This processing output type is only supported when `AppManaged` is specified. |
| `AppManaged` | boolean | no |  | When `True`, output operations such as data upload are managed natively by the processing job application. When `False` (default), output operations are managed by Amazon SageMaker. |

### ProcessingResources

- Kind: structure
- Identifies the resources, ML compute instances, and ML storage volumes to deploy for a processing job. In distributed training, you specify more than one instance.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `ClusterConfig` | [ProcessingClusterConfig](shapes-7.md#processingclusterconfig) | yes |  | The configuration for the resources in a cluster used to run the processing job. |

### ProcessingS3CompressionType

- Kind: enum

| Value | Description |
|---|---|
| `None` |  |
| `Gzip` |  |

### ProcessingS3DataDistributionType

- Kind: enum

| Value | Description |
|---|---|
| `FullyReplicated` |  |
| `ShardedByS3Key` |  |

### ProcessingS3DataType

- Kind: enum

| Value | Description |
|---|---|
| `ManifestFile` |  |
| `S3Prefix` |  |

### ProcessingS3Input

- Kind: structure
- Configuration for downloading input data from Amazon S3 into the processing container.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `S3Uri` | string | yes | length 0..1024; pattern `^(https\|s3)://([^/]+)/?(.*)$` | The URI of the Amazon S3 prefix Amazon SageMaker downloads data required to run a processing job. |
| `LocalPath` | string | no | length 0..256; pattern `.*` | The local path in your container where you want Amazon SageMaker to write input data to. `LocalPath` is an absolute path to the input data and must begin with `/opt/ml/processing/`. `LocalPath` is a required parameter when `AppManaged` is `False` (default). |
| `S3DataType` | [ProcessingS3DataType](shapes-7.md#processings3datatype) | yes |  | Whether you use an `S3Prefix` or a `ManifestFile` for the data type. If you choose `S3Prefix`, `S3Uri` identifies a key name prefix. Amazon SageMaker uses all objects with the specified key name prefix for the processing job. If you choose `ManifestFile`, `S3Uri` identifies an object that is a manifest file containing a list of object keys that you want Amazon SageMaker to use for the processing job. |
| `S3InputMode` | [ProcessingS3InputMode](shapes-7.md#processings3inputmode) | no |  | Whether to use `File` or `Pipe` input mode. In File mode, Amazon SageMaker copies the data from the input source onto the local ML storage volume before starting your processing container. This is the most commonly used input mode. In `Pipe` mode, Amazon SageMaker streams input data from the source directly to your processing container into named pipes without using the ML storage volume. |
| `S3DataDistributionType` | [ProcessingS3DataDistributionType](shapes-7.md#processings3datadistributiontype) | no |  | Whether to distribute the data from Amazon S3 to all processing instances with `FullyReplicated`, or whether the data from Amazon S3 is sharded by Amazon S3 key, downloading one shard of data to each processing instance. |
| `S3CompressionType` | [ProcessingS3CompressionType](shapes-7.md#processings3compressiontype) | no |  | Whether to GZIP-decompress the data in Amazon S3 as it is streamed into the processing container. `Gzip` can only be used when `Pipe` mode is specified as the `S3InputMode`. In `Pipe` mode, Amazon SageMaker streams input data from the source directly to your container without using the EBS volume. |

### ProcessingS3InputMode

- Kind: enum

| Value | Description |
|---|---|
| `Pipe` |  |
| `File` |  |

### ProcessingS3Output

- Kind: structure
- Configuration for uploading output data to Amazon S3 from the processing container.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `S3Uri` | string | yes | length 0..1024; pattern `^(https\|s3)://([^/]+)/?(.*)$` | A URI that identifies the Amazon S3 bucket where you want Amazon SageMaker to save the results of a processing job. |
| `LocalPath` | string | no | length 0..256; pattern `.*` | The local path of a directory where you want Amazon SageMaker to upload its contents to Amazon S3. `LocalPath` is an absolute path to a directory containing output files. This directory will be created by the platform and exist when your container's entrypoint is invoked. |
| `S3UploadMode` | [ProcessingS3UploadMode](shapes-7.md#processings3uploadmode) | yes |  | Whether to upload the results of the processing job continuously or after the job completes. |

### ProcessingS3UploadMode

- Kind: enum

| Value | Description |
|---|---|
| `Continuous` |  |
| `EndOfJob` |  |

## Notes

- Source: https://github.com/aws/api-models-aws/blob/2db75858fb106a3570a7f936172e785c7b2f12c1/models/sagemaker/service/2017-07-24/sagemaker-2017-07-24.json (api-models-aws commit `2db75858fb106a3570a7f936172e785c7b2f12c1`, 2026-12-23).

## Related

- [README](README.md)
