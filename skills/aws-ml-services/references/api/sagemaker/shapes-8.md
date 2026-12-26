---
source: https://github.com/aws/api-models-aws/blob/2db75858fb106a3570a7f936172e785c7b2f12c1/models/sagemaker/service/2017-07-24/sagemaker-2017-07-24.json
---

# Amazon SageMaker Service data types (sagemaker) (part 8/12)

## Signature / Usage

Structures, unions, enums and errors referenced by the operations of `sagemaker`.

Snippet taken from https://github.com/aws/api-models-aws/blob/2db75858fb106a3570a7f936172e785c7b2f12c1/models/sagemaker/service/2017-07-24/sagemaker-2017-07-24.json#L82937-L82947 (shape `RecommendationStepType`, lines 82937-82947 of the model file, verbatim):

```json
    "com.amazonaws.sagemaker#RecommendationStepType": {
      "type": "enum",
      "members": {
        "BENCHMARK": {
          "target": "smithy.api#Unit",
          "traits": {
            "smithy.api#enumValue": "BENCHMARK"
          }
        }
      }
    },
```

## Options / Props

### AppDetails

- Kind: structure
- Details about an Amazon SageMaker AI app.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `DomainId` | string | no | length 0..63; pattern `^d-(-*[a-z0-9]){1,61}$` | The domain ID. |
| `UserProfileName` | string | no | length 0..63; pattern `^[a-zA-Z0-9](-*[a-zA-Z0-9]){0,62}$` | The user profile name. |
| `SpaceName` | string | no | length 0..63; pattern `^[a-zA-Z0-9](-*[a-zA-Z0-9]){0,62}$` | The name of the space. |
| `AppType` | [AppType](shapes-1.md#apptype) | no |  | The type of app. |
| `AppName` | string | no | length 0..63; pattern `^[a-zA-Z0-9](-*[a-zA-Z0-9]){0,62}$` | The name of the app. |
| `Status` | [AppStatus](shapes-1.md#appstatus) | no |  | The status. |
| `CreationTime` | timestamp | no |  | The creation time. |
| `ResourceSpec` | [ResourceSpec](shapes-8.md#resourcespec) | no |  |  |

### CodeEditorAppSettings

- Kind: structure
- The Code Editor application settings.<br>For more information about Code Editor, see [Get started with Code Editor in Amazon SageMaker](https://docs.aws.amazon.com/sagemaker/latest/dg/code-editor.html).

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `DefaultResourceSpec` | [ResourceSpec](shapes-8.md#resourcespec) | no |  |  |
| `CustomImages` | list<[CustomImage](shapes-3.md#customimage)> | no | length 0..200 | A list of custom SageMaker images that are configured to run as a Code Editor app. |
| `LifecycleConfigArns` | list<string> | no |  | The Amazon Resource Name (ARN) of the Code Editor application lifecycle configuration. |
| `AppLifecycleManagement` | [AppLifecycleManagement](shapes-5.md#applifecyclemanagement) | no |  | Settings that are used to configure and manage the lifecycle of CodeEditor applications. |
| `BuiltInLifecycleConfigArn` | string | no | length 0..256; pattern `^(arn:aws[a-z\-]*:sagemaker:[a-z0-9\-]*:[0-9]{12}:studio-lifecycle-config/.*\|None)$` | The lifecycle configuration that runs before the default lifecycle configuration. It can override changes made in the default lifecycle configuration. |

### ComputeQuotaConfig

- Kind: structure
- Configuration of the compute allocation definition for an entity. This includes the resource sharing option and the setting to preempt low priority tasks.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `ComputeQuotaResources` | list<[ComputeQuotaResourceConfig](shapes-5.md#computequotaresourceconfig)> | no | length 0..15 | Allocate compute resources by instance types. |
| `ResourceSharingConfig` | [ResourceSharingConfig](shapes-8.md#resourcesharingconfig) | no |  | Resource sharing configuration. This defines how an entity can lend and borrow idle compute with other entities within the cluster. |
| `PreemptTeamTasks` | [PreemptTeamTasks](shapes-7.md#preemptteamtasks) | no |  | Allows workloads from within an entity to preempt same-team workloads. When set to `LowerPriority`, the entity's lower priority tasks are preempted by their own higher priority tasks.<br>Default is `LowerPriority`. |

### DatasetDefinition

- Kind: structure
- Configuration for Dataset Definition inputs. The Dataset Definition input must specify exactly one of either `AthenaDatasetDefinition` or `RedshiftDatasetDefinition` types.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `AthenaDatasetDefinition` | [AthenaDatasetDefinition](shapes-1.md#athenadatasetdefinition) | no |  |  |
| `RedshiftDatasetDefinition` | [RedshiftDatasetDefinition](shapes-8.md#redshiftdatasetdefinition) | no |  |  |
| `LocalPath` | string | no | length 0..256; pattern `.*` | The local path where you want Amazon SageMaker to download the Dataset Definition inputs to run a processing job. `LocalPath` is an absolute path to the input data. This is a required parameter when `AppManaged` is `False` (default). |
| `DataDistributionType` | [DataDistributionType](shapes-3.md#datadistributiontype) | no |  | Whether the generated dataset is `FullyReplicated` or `ShardedByS3Key` (default). |
| `InputMode` | [InputMode](shapes-5.md#inputmode) | no |  | Whether to use `File` or `Pipe` input mode. In `File` (default) mode, Amazon SageMaker copies the data from the input source onto the local Amazon Elastic Block Store (Amazon EBS) volumes before starting your training algorithm. This is the most commonly used input mode. In `Pipe` mode, Amazon SageMaker streams input data from the source directly to your algorithm without using the EBS volume. |

### DeploymentRecommendation

- Kind: structure
- A set of recommended deployment configurations for the model. To get more advanced recommendations, see [CreateInferenceRecommendationsJob](https://docs.aws.amazon.com/sagemaker/latest/APIReference/API_CreateInferenceRecommendationsJob.html) to create an inference recommendation job.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `RecommendationStatus` | [RecommendationStatus](shapes-8.md#recommendationstatus) | yes |  | Status of the deployment recommendation. The status `NOT_APPLICABLE` means that SageMaker is unable to provide a default recommendation for the model using the information provided. If the deployment status is `IN_PROGRESS`, retry your API call after a few seconds to get a `COMPLETED` deployment recommendation. |
| `RealTimeInferenceRecommendations` | list<[RealTimeInferenceRecommendation](shapes-8.md#realtimeinferencerecommendation)> | no | length 0..3 | A list of [RealTimeInferenceRecommendation](https://docs.aws.amazon.com/sagemaker/latest/APIReference/API_RealTimeInferenceRecommendation.html) items. |

### DesiredWeightAndCapacity

- Kind: structure
- Specifies weight and capacity values for a production variant.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `VariantName` | string | yes | length 0..63; pattern `^[a-zA-Z0-9](-*[a-zA-Z0-9]){0,62}$` | The name of the variant to update. |
| `DesiredWeight` | float | no | range 0.. | The variant's weight. |
| `DesiredInstanceCount` | integer | no | range 0.. | The variant's capacity. |
| `ServerlessUpdateConfig` | [ProductionVariantServerlessUpdateConfig](shapes-8.md#productionvariantserverlessupdateconfig) | no |  | Specifies the serverless update concurrency configuration for an endpoint variant. |

### EndpointInputConfiguration

- Kind: structure
- The endpoint configuration for the load test.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `InstanceType` | [ProductionVariantInstanceType](shapes-8.md#productionvariantinstancetype) | no |  | The instance types to use for the load test. |
| `ServerlessConfig` | [ProductionVariantServerlessConfig](shapes-8.md#productionvariantserverlessconfig) | no |  |  |
| `InferenceSpecificationName` | string | no | length 1..63; pattern `^[a-zA-Z0-9](-*[a-zA-Z0-9]){0,62}$` | The inference specification name in the model package version. |
| `EnvironmentParameterRanges` | [EnvironmentParameterRanges](shapes-3.md#environmentparameterranges) | no |  | The parameter you want to benchmark against. |

### EndpointOutputConfiguration

- Kind: structure
- The endpoint configuration made by Inference Recommender during a recommendation job.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `EndpointName` | string | yes |  | The name of the endpoint made during a recommendation job. |
| `VariantName` | string | yes |  | The name of the production variant (deployed model) made during a recommendation job. |
| `InstanceType` | [ProductionVariantInstanceType](shapes-8.md#productionvariantinstancetype) | no |  | The instance type recommended by Amazon SageMaker Inference Recommender. |
| `InitialInstanceCount` | integer | no | range 1.. | The number of instances recommended to launch initially. |
| `ServerlessConfig` | [ProductionVariantServerlessConfig](shapes-8.md#productionvariantserverlessconfig) | no |  |  |

### ImageConfig

- Kind: structure
- Specifies whether the model container is in Amazon ECR or a private Docker registry accessible from your Amazon Virtual Private Cloud (VPC).

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `RepositoryAccessMode` | [RepositoryAccessMode](shapes-8.md#repositoryaccessmode) | yes |  | Set this to one of the following values:<br>- `Platform` - The model image is hosted in Amazon ECR.<br>- `Vpc` - The model image is hosted in a private Docker registry in your VPC. |
| `RepositoryAuthConfig` | [RepositoryAuthConfig](shapes-8.md#repositoryauthconfig) | no |  | (Optional) Specifies an authentication configuration for the private docker registry where your model image is hosted. Specify a value for this property only if you specified `Vpc` as the value for the `RepositoryAccessMode` field, and the private Docker registry where the model image is hosted requires authentication. |

### InferenceComponentPlacementStatus

- Kind: structure
- The placement status of an inference component on a specific instance type. Shows the number of inference component copies currently placed on instances of a given type.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `InstanceType` | [ProductionVariantInstanceType](shapes-8.md#productionvariantinstancetype) | yes |  | The ML compute instance type where the inference component copies are placed. |
| `CurrentCopyCount` | integer | yes | range 0.. | The number of inference component copies currently placed on instances of this type. |

### InferenceComponentRuntimeConfigSummary

- Kind: structure
- Details about the runtime settings for the model that is deployed with the inference component.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `DesiredCopyCount` | integer | no | range 0.. | The number of runtime copies of the model container that you requested to deploy with the inference component. |
| `CurrentCopyCount` | integer | no | range 0.. | The number of runtime copies of the model container that are currently deployed. |
| `PlacementStatus` | list<[InferenceComponentPlacementStatus](shapes-8.md#inferencecomponentplacementstatus)> | no | length 1.. | The placement status of the inference component across instance types. Shows how the inference component copies are distributed across instance types. |

### InferenceComponentSpecification

- Kind: structure
- Details about the resources to deploy with this inference component, including the model, container, and compute resources.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `InstanceType` | [ProductionVariantInstanceType](shapes-8.md#productionvariantinstancetype) | no |  | The ML compute instance type for the inference component specification. Specifies which instance type this specification applies to. Required when using the `Specifications` parameter with multiple entries. |
| `ModelName` | string | no | length 0..63; pattern `^[a-zA-Z0-9]([\-a-zA-Z0-9]*[a-zA-Z0-9])?$` | The name of an existing SageMaker AI model object in your account that you want to deploy with the inference component. |
| `Container` | [InferenceComponentContainerSpecification](shapes-6.md#inferencecomponentcontainerspecification) | no |  | Defines a container that provides the runtime environment for a model that you deploy with an inference component. |
| `StartupParameters` | [InferenceComponentStartupParameters](shapes-5.md#inferencecomponentstartupparameters) | no |  | Settings that take effect while the model container starts up. |
| `ComputeResourceRequirements` | [InferenceComponentComputeResourceRequirements](shapes-4.md#inferencecomponentcomputeresourcerequirements) | no |  | The compute resources allocated to run the model, plus any adapter models, that you assign to the inference component.<br>Omit this parameter if your request is meant to create an adapter inference component. An adapter inference component is loaded by a base inference component, and it uses the compute resources of the base inference component. |
| `BaseInferenceComponentName` | string | no | length 0..63; pattern `^[a-zA-Z0-9]([\-a-zA-Z0-9]*[a-zA-Z0-9])?$` | The name of an existing inference component that is to contain the inference component that you're creating with your request.<br>Specify this parameter only if your request is meant to create an adapter inference component. An adapter inference component contains the path to an adapter model. The purpose of the adapter model is to tailor the inference output of a base foundation model, which is hosted by the base inference component. The adapter inference component uses the compute resources that you assigned to the base inference component.<br>When you create an adapter inference component, use the `Container` parameter to specify the location of the adapter artifacts. In the parameter value, use the `ArtifactUrl` parameter of the `InferenceComponentContainerSpecification` data type.<br>Before you can create an adapter inference component, you must have an existing inference component that contains the foundation model that you want to adapt. |
| `DataCacheConfig` | [InferenceComponentDataCacheConfig](shapes-4.md#inferencecomponentdatacacheconfig) | no |  | Settings that affect how the inference component caches data. |
| `SchedulingConfig` | [InferenceComponentSchedulingConfig](shapes-4.md#inferencecomponentschedulingconfig) | no |  | The scheduling configuration that determines how inference component copies are placed across available instances when copies are added or removed. |

### InferenceComponentSpecificationSummary

- Kind: structure
- Details about the resources that are deployed with this inference component.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `InstanceType` | [ProductionVariantInstanceType](shapes-8.md#productionvariantinstancetype) | no |  | The ML compute instance type associated with this inference component specification. |
| `ModelName` | string | no | length 0..63; pattern `^[a-zA-Z0-9]([\-a-zA-Z0-9]*[a-zA-Z0-9])?$` | The name of the SageMaker AI model object that is deployed with the inference component. |
| `Container` | [InferenceComponentContainerSpecificationSummary](shapes-6.md#inferencecomponentcontainerspecificationsummary) | no |  | Details about the container that provides the runtime environment for the model that is deployed with the inference component. |
| `StartupParameters` | [InferenceComponentStartupParameters](shapes-5.md#inferencecomponentstartupparameters) | no |  | Settings that take effect while the model container starts up. |
| `ComputeResourceRequirements` | [InferenceComponentComputeResourceRequirements](shapes-4.md#inferencecomponentcomputeresourcerequirements) | no |  | The compute resources allocated to run the model, plus any adapter models, that you assign to the inference component. |
| `BaseInferenceComponentName` | string | no | length 0..63; pattern `^[a-zA-Z0-9]([\-a-zA-Z0-9]*[a-zA-Z0-9])?$` | The name of the base inference component that contains this inference component. |
| `DataCacheConfig` | [InferenceComponentDataCacheConfigSummary](shapes-4.md#inferencecomponentdatacacheconfigsummary) | no |  | Settings that affect how the inference component caches data. |
| `SchedulingConfig` | [InferenceComponentSchedulingConfig](shapes-4.md#inferencecomponentschedulingconfig) | no |  | The scheduling configuration that determines how inference component copies are placed across available instances when copies are added or removed. |

### InferenceRecommendation

- Kind: structure
- A list of recommendations made by Amazon SageMaker Inference Recommender.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `RecommendationId` | string | no |  | The recommendation ID which uniquely identifies each recommendation. |
| `Metrics` | [RecommendationMetrics](shapes-8.md#recommendationmetrics) | no |  | The metrics used to decide what recommendation to make. |
| `EndpointConfiguration` | [EndpointOutputConfiguration](shapes-8.md#endpointoutputconfiguration) | yes |  | Defines the endpoint configuration parameters. |
| `ModelConfiguration` | [ModelConfiguration](shapes-6.md#modelconfiguration) | yes |  | Defines the model configuration. |
| `InvocationEndTime` | timestamp | no |  | A timestamp that shows when the benchmark completed. |
| `InvocationStartTime` | timestamp | no |  | A timestamp that shows when the benchmark started. |

### InferenceRecommendationsJob

- Kind: structure
- A structure that contains a list of recommendation jobs.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `JobName` | string | yes | length 1..64; pattern `^[a-zA-Z0-9](-*[a-zA-Z0-9]){0,63}$` | The name of the job. |
| `JobDescription` | string | yes | length 0..128 | The job description. |
| `JobType` | [RecommendationJobType](shapes-8.md#recommendationjobtype) | yes |  | The recommendation job type. |
| `JobArn` | string | yes | length 0..256; pattern `^arn:aws[a-z\-]*:sagemaker:[a-z0-9\-]*:[0-9]{12}:inference-recommendations-job/` | The Amazon Resource Name (ARN) of the recommendation job. |
| `Status` | [RecommendationJobStatus](shapes-8.md#recommendationjobstatus) | yes |  | The status of the job. |
| `CreationTime` | timestamp | yes |  | A timestamp that shows when the job was created. |
| `CompletionTime` | timestamp | no |  | A timestamp that shows when the job completed. |
| `RoleArn` | string | yes | length 20..2048; pattern `^arn:aws[a-z\-]*:iam::\d{12}:role/?[a-zA-Z_0-9+=,.@\-_/]+$` | The Amazon Resource Name (ARN) of an IAM role that enables Amazon SageMaker to perform tasks on your behalf. |
| `LastModifiedTime` | timestamp | yes |  | A timestamp that shows when the job was last modified. |
| `FailureReason` | string | no | length 0..1024 | If the job fails, provides information why the job failed. |
| `ModelName` | string | no | length 0..63; pattern `^[a-zA-Z0-9]([\-a-zA-Z0-9]*[a-zA-Z0-9])?$` | The name of the created model. |
| `SamplePayloadUrl` | string | no | length 0..1024; pattern `^(https\|s3)://([^/]+)/?(.*)$` | The Amazon Simple Storage Service (Amazon S3) path where the sample payload is stored. This path must point to a single gzip compressed tar archive (.tar.gz suffix). |
| `ModelPackageVersionArn` | string | no | length 1..2048; pattern `^arn:aws[a-z\-]*:sagemaker:[a-z0-9\-]{9,16}:[0-9]{12}:model-package/[\S]{1,2048}$` | The Amazon Resource Name (ARN) of a versioned model package. |

### InferenceRecommendationsJobStep

- Kind: structure
- A returned array object for the `Steps` response field in the [ListInferenceRecommendationsJobSteps](https://docs.aws.amazon.com/sagemaker/latest/APIReference/API_ListInferenceRecommendationsJobSteps.html) API command.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `StepType` | [RecommendationStepType](shapes-8.md#recommendationsteptype) | yes |  | The type of the subtask.<br>`BENCHMARK`: Evaluate the performance of your model on different instance types. |
| `JobName` | string | yes | length 1..64; pattern `^[a-zA-Z0-9](-*[a-zA-Z0-9]){0,63}$` | The name of the Inference Recommender job. |
| `Status` | [RecommendationJobStatus](shapes-8.md#recommendationjobstatus) | yes |  | The current status of the benchmark. |
| `InferenceBenchmark` | [RecommendationJobInferenceBenchmark](shapes-8.md#recommendationjobinferencebenchmark) | no |  | The details for a specific benchmark. |

### InstancePool

- Kind: structure
- Specifies an instance type and its priority for a heterogeneous endpoint. Use instance pools to configure a production variant with multiple instance types, enabling the endpoint to provision instances across different types based on priority.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `InstanceType` | [ProductionVariantInstanceType](shapes-8.md#productionvariantinstancetype) | yes |  | The ML compute instance type for the instance pool. |
| `ModelNameOverride` | string | no | length 0..63; pattern `^[a-zA-Z0-9]([\-a-zA-Z0-9]*[a-zA-Z0-9])?$` | The name of a SageMaker model to use for this instance pool instead of the model specified for the production variant. Use this to deploy a different model optimized for the instance type in this pool. |
| `Priority` | integer | yes | range 1..5 | The priority for the instance pool. SageMaker attempts to provision instances in order of priority, starting with the lowest value. If instances for a higher-priority pool are unavailable, SageMaker attempts to provision from the next pool.<br>Valid values: 1 to 5, where 1 is the highest priority. |

### InstancePoolSummary

- Kind: structure
- A summary of an instance pool for a production variant, including the instance type and the current number of instances.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `InstanceType` | [ProductionVariantInstanceType](shapes-8.md#productionvariantinstancetype) | yes |  | The ML compute instance type for the instance pool. |
| `CurrentInstanceCount` | integer | yes | range 0.. | The current number of instances of this type in the instance pool. |

### ModelInfrastructureConfig

- Kind: structure
- The configuration for the infrastructure that the model will be deployed to.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `InfrastructureType` | [ModelInfrastructureType](shapes-6.md#modelinfrastructuretype) | yes |  | The inference option to which to deploy your model. Possible values are the following:<br>- `RealTime`: Deploy to real-time inference. |
| `RealTimeInferenceConfig` | [RealTimeInferenceConfig](shapes-8.md#realtimeinferenceconfig) | yes |  | The infrastructure configuration for deploying the model to real-time inference. |

### ModelVariantConfig

- Kind: structure
- Contains information about the deployment options of a model.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `ModelName` | string | yes | length 0..63; pattern `^[a-zA-Z0-9]([\-a-zA-Z0-9]*[a-zA-Z0-9])?$` | The name of the Amazon SageMaker Model entity. |
| `VariantName` | string | yes | length 0..63; pattern `^[a-zA-Z0-9]([\-a-zA-Z0-9]*[a-zA-Z0-9])?$` | The name of the variant. |
| `InfrastructureConfig` | [ModelInfrastructureConfig](shapes-8.md#modelinfrastructureconfig) | yes |  | The configuration for the infrastructure that the model will be deployed to. |

### ModelVariantConfigSummary

- Kind: structure
- Summary of the deployment configuration of a model.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `ModelName` | string | yes | length 0..63; pattern `^[a-zA-Z0-9]([\-a-zA-Z0-9]*[a-zA-Z0-9])?$` | The name of the Amazon SageMaker Model entity. |
| `VariantName` | string | yes | length 0..63; pattern `^[a-zA-Z0-9]([\-a-zA-Z0-9]*[a-zA-Z0-9])?$` | The name of the variant. |
| `InfrastructureConfig` | [ModelInfrastructureConfig](shapes-8.md#modelinfrastructureconfig) | yes |  | The configuration of the infrastructure that the model has been deployed to. |
| `Status` | [ModelVariantStatus](shapes-6.md#modelvariantstatus) | yes |  | The status of deployment for the model variant on the hosted inference endpoint.<br>- `Creating` - Amazon SageMaker is preparing the model variant on the hosted inference endpoint.<br>- `InService` - The model variant is running on the hosted inference endpoint.<br>- `Updating` - Amazon SageMaker is updating the model variant on the hosted inference endpoint.<br>- `Deleting` - Amazon SageMaker is deleting the model variant on the hosted inference endpoint.<br>- `Deleted` - The model variant has been deleted on the hosted inference endpoint. This can only happen after stopping the experiment. |

### ProcessingInput

- Kind: structure
- The inputs for a processing job. The processing input must specify exactly one of either `S3Input` or `DatasetDefinition` types.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `InputName` | string | yes |  | The name for the processing job input. |
| `AppManaged` | boolean | no |  | When `True`, input operations such as data download are managed natively by the processing job application. When `False` (default), input operations are managed by Amazon SageMaker. |
| `S3Input` | [ProcessingS3Input](shapes-7.md#processings3input) | no |  | Configuration for downloading input data from Amazon S3 into the processing container. |
| `DatasetDefinition` | [DatasetDefinition](shapes-8.md#datasetdefinition) | no |  | Configuration for a Dataset Definition input. |

### ProcessingOutputConfig

- Kind: structure
- Configuration for uploading output from the processing container.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Outputs` | list<[ProcessingOutput](shapes-7.md#processingoutput)> | yes | length 0..10 | An array of outputs configuring the data to upload from the processing container. |
| `KmsKeyId` | string | no | length 0..2048; pattern `^[a-zA-Z0-9:/_-]*$` | The Amazon Web Services Key Management Service (Amazon Web Services KMS) key that Amazon SageMaker uses to encrypt the processing job output. `KmsKeyId` can be an ID of a KMS key, ARN of a KMS key, or alias of a KMS key. The `KmsKeyId` is applied to all outputs. |

### ProcessingStoppingCondition

- Kind: structure
- Configures conditions under which the processing job should be stopped, such as how long the processing job has been running. After the condition is met, the processing job is stopped.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `MaxRuntimeInSeconds` | integer | yes | range 1..777600 | Specifies the maximum runtime in seconds. |

### Processor

- Kind: enum

| Value | Description |
|---|---|
| `CPU` |  |
| `GPU` |  |

### ProductionVariantAcceleratorType

- Kind: enum

| Value | Description |
|---|---|
| `ml.eia1.medium` |  |
| `ml.eia1.large` |  |
| `ml.eia1.xlarge` |  |
| `ml.eia2.medium` |  |
| `ml.eia2.large` |  |
| `ml.eia2.xlarge` |  |

### ProductionVariantCapacityReservationConfig

- Kind: structure
- Settings for the capacity reservation for the compute instances that SageMaker AI reserves for an endpoint.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `CapacityReservationPreference` | [CapacityReservationPreference](shapes-2.md#capacityreservationpreference) | no |  | Options that you can choose for the capacity reservation. SageMaker AI supports the following options:<br>capacity-reservations-only<br>SageMaker AI launches instances only into an ML capacity reservation. If no capacity is available, the instances fail to launch. |
| `MlReservationArn` | string | no | length 20..258; pattern `^arn:aws[a-z\-]*:sagemaker:[a-z0-9\-]*:[0-9]{12}:[a-z0-9\-]{1,14}/` | The Amazon Resource Name (ARN) that uniquely identifies the ML capacity reservation that SageMaker AI applies when it deploys the endpoint. |

### ProductionVariantCapacityReservationSummary

- Kind: structure
- Details about an ML capacity reservation.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `MlReservationArn` | string | no | length 20..258; pattern `^arn:aws[a-z\-]*:sagemaker:[a-z0-9\-]*:[0-9]{12}:[a-z0-9\-]{1,14}/` | The Amazon Resource Name (ARN) that uniquely identifies the ML capacity reservation that SageMaker AI applies when it deploys the endpoint. |
| `CapacityReservationPreference` | [CapacityReservationPreference](shapes-2.md#capacityreservationpreference) | no |  | The option that you chose for the capacity reservation. SageMaker AI supports the following options:<br>capacity-reservations-only<br>SageMaker AI launches instances only into an ML capacity reservation. If no capacity is available, the instances fail to launch. |
| `TotalInstanceCount` | integer | no | range 0.. | The number of instances that you allocated to the ML capacity reservation. |
| `AvailableInstanceCount` | integer | no | range 0.. | The number of instances that are currently available in the ML capacity reservation. |
| `UsedByCurrentEndpoint` | integer | no | range 0.. | The number of instances from the ML capacity reservation that are being used by the endpoint. |
| `Ec2CapacityReservations` | list<[Ec2CapacityReservation](shapes-3.md#ec2capacityreservation)> | no |  | The EC2 capacity reservations that are shared to this ML capacity reservation, if any. |

### ProductionVariantCoreDumpConfig

- Kind: structure
- Specifies configuration for a core dump from the model container when the process crashes.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `DestinationS3Uri` | string | yes | length 0..512; pattern `^(https\|s3)://([^/])/?(.*)$` | The Amazon S3 bucket to send the core dump to. |
| `KmsKeyId` | string | no | length 0..2048; pattern `^[a-zA-Z0-9:/_-]*$` | The Amazon Web Services Key Management Service (Amazon Web Services KMS) key that SageMaker uses to encrypt the core dump data at rest using Amazon S3 server-side encryption. The `KmsKeyId` can be any of the following formats:<br>- // KMS Key ID<br>`"1234abcd-12ab-34cd-56ef-1234567890ab"`<br>- // Amazon Resource Name (ARN) of a KMS Key<br>`"arn:aws:kms:us-west-2:111122223333:key/1234abcd-12ab-34cd-56ef-1234567890ab"`<br>- // KMS Key Alias<br>`"alias/ExampleAlias"`<br>- // Amazon Resource Name (ARN) of a KMS Key Alias<br>`"arn:aws:kms:us-west-2:111122223333:alias/ExampleAlias"`<br>If you use a KMS key ID or an alias of your KMS key, the SageMaker execution role must include permissions to call `kms:Encrypt`. If you don't provide a KMS key ID, SageMaker uses the default KMS key for Amazon S3 for your role's account. SageMaker uses server-side encryption with KMS-managed keys for `OutputDataConfig`. If you use a bucket policy with an `s3:PutObject` permission that only allows objects with server-side encryption, set the condition key of `s3:x-amz-server-side-encryption` to `"aws:kms"`. For more information, see [KMS-Managed Encryption Keys](https://docs.aws.amazon.com/AmazonS3/latest/dev/UsingKMSEncryption.html) in the Amazon Simple Storage Service Developer Guide.<br>The KMS key policy must grant permission to the IAM role that you specify in your `CreateEndpoint` and `UpdateEndpoint` requests. For more information, see [Using Key Policies in Amazon Web Services KMS](https://docs.aws.amazon.com/kms/latest/developerguide/key-policies.html) in the Amazon Web Services Key Management Service Developer Guide. |

### ProductionVariantInferenceAmiVersion

- Kind: enum

| Value | Description |
|---|---|
| `al2-ami-sagemaker-inference-gpu-2` |  |
| `al2-ami-sagemaker-inference-gpu-2-1` |  |
| `al2-ami-sagemaker-inference-gpu-3-1` |  |
| `al2-ami-sagemaker-inference-neuron-2` |  |
| `al2023-ami-sagemaker-inference-gpu-4-1` |  |

### ProductionVariantInstanceType

- Kind: enum

| Value | Description |
|---|---|
| `ml.t2.medium` |  |
| `ml.t2.large` |  |
| `ml.t2.xlarge` |  |
| `ml.t2.2xlarge` |  |
| `ml.m4.xlarge` |  |
| `ml.m4.2xlarge` |  |
| `ml.m4.4xlarge` |  |
| `ml.m4.10xlarge` |  |
| `ml.m4.16xlarge` |  |
| `ml.m5.large` |  |
| `ml.m5.xlarge` |  |
| `ml.m5.2xlarge` |  |
| `ml.m5.4xlarge` |  |
| `ml.m5.12xlarge` |  |
| `ml.m5.24xlarge` |  |
| `ml.m5d.large` |  |
| `ml.m5d.xlarge` |  |
| `ml.m5d.2xlarge` |  |
| `ml.m5d.4xlarge` |  |
| `ml.m5d.12xlarge` |  |
| `ml.m5d.24xlarge` |  |
| `ml.c4.large` |  |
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
| `ml.c5.large` |  |
| `ml.c5.xlarge` |  |
| `ml.c5.2xlarge` |  |
| `ml.c5.4xlarge` |  |
| `ml.c5.9xlarge` |  |
| `ml.c5.18xlarge` |  |
| `ml.c5d.large` |  |
| `ml.c5d.xlarge` |  |
| `ml.c5d.2xlarge` |  |
| `ml.c5d.4xlarge` |  |
| `ml.c5d.9xlarge` |  |
| `ml.c5d.18xlarge` |  |
| `ml.g4dn.xlarge` |  |
| `ml.g4dn.2xlarge` |  |
| `ml.g4dn.4xlarge` |  |
| `ml.g4dn.8xlarge` |  |
| `ml.g4dn.12xlarge` |  |
| `ml.g4dn.16xlarge` |  |
| `ml.r5.large` |  |
| `ml.r5.xlarge` |  |
| `ml.r5.2xlarge` |  |
| `ml.r5.4xlarge` |  |
| `ml.r5.12xlarge` |  |
| `ml.r5.24xlarge` |  |
| `ml.r5d.large` |  |
| `ml.r5d.xlarge` |  |
| `ml.r5d.2xlarge` |  |
| `ml.r5d.4xlarge` |  |
| `ml.r5d.12xlarge` |  |
| `ml.r5d.24xlarge` |  |
| `ml.inf1.xlarge` |  |
| `ml.inf1.2xlarge` |  |
| `ml.inf1.6xlarge` |  |
| `ml.inf1.24xlarge` |  |
| `ml.dl1.24xlarge` |  |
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
| `ml.r8g.medium` |  |
| `ml.r8g.large` |  |
| `ml.r8g.xlarge` |  |
| `ml.r8g.2xlarge` |  |
| `ml.r8g.4xlarge` |  |
| `ml.r8g.8xlarge` |  |
| `ml.r8g.12xlarge` |  |
| `ml.r8g.16xlarge` |  |
| `ml.r8g.24xlarge` |  |
| `ml.r8g.48xlarge` |  |
| `ml.g6e.xlarge` |  |
| `ml.g6e.2xlarge` |  |
| `ml.g6e.4xlarge` |  |
| `ml.g6e.8xlarge` |  |
| `ml.g6e.12xlarge` |  |
| `ml.g6e.16xlarge` |  |
| `ml.g6e.24xlarge` |  |
| `ml.g6e.48xlarge` |  |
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
| `ml.p4d.24xlarge` |  |
| `ml.c7g.large` |  |
| `ml.c7g.xlarge` |  |
| `ml.c7g.2xlarge` |  |
| `ml.c7g.4xlarge` |  |
| `ml.c7g.8xlarge` |  |
| `ml.c7g.12xlarge` |  |
| `ml.c7g.16xlarge` |  |
| `ml.m6g.large` |  |
| `ml.m6g.xlarge` |  |
| `ml.m6g.2xlarge` |  |
| `ml.m6g.4xlarge` |  |
| `ml.m6g.8xlarge` |  |
| `ml.m6g.12xlarge` |  |
| `ml.m6g.16xlarge` |  |
| `ml.m6gd.large` |  |
| `ml.m6gd.xlarge` |  |
| `ml.m6gd.2xlarge` |  |
| `ml.m6gd.4xlarge` |  |
| `ml.m6gd.8xlarge` |  |
| `ml.m6gd.12xlarge` |  |
| `ml.m6gd.16xlarge` |  |
| `ml.c6g.large` |  |
| `ml.c6g.xlarge` |  |
| `ml.c6g.2xlarge` |  |
| `ml.c6g.4xlarge` |  |
| `ml.c6g.8xlarge` |  |
| `ml.c6g.12xlarge` |  |
| `ml.c6g.16xlarge` |  |
| `ml.c6gd.large` |  |
| `ml.c6gd.xlarge` |  |
| `ml.c6gd.2xlarge` |  |
| `ml.c6gd.4xlarge` |  |
| `ml.c6gd.8xlarge` |  |
| `ml.c6gd.12xlarge` |  |
| `ml.c6gd.16xlarge` |  |
| `ml.c6gn.large` |  |
| `ml.c6gn.xlarge` |  |
| `ml.c6gn.2xlarge` |  |
| `ml.c6gn.4xlarge` |  |
| `ml.c6gn.8xlarge` |  |
| `ml.c6gn.12xlarge` |  |
| `ml.c6gn.16xlarge` |  |
| `ml.r6g.large` |  |
| `ml.r6g.xlarge` |  |
| `ml.r6g.2xlarge` |  |
| `ml.r6g.4xlarge` |  |
| `ml.r6g.8xlarge` |  |
| `ml.r6g.12xlarge` |  |
| `ml.r6g.16xlarge` |  |
| `ml.r6gd.large` |  |
| `ml.r6gd.xlarge` |  |
| `ml.r6gd.2xlarge` |  |
| `ml.r6gd.4xlarge` |  |
| `ml.r6gd.8xlarge` |  |
| `ml.r6gd.12xlarge` |  |
| `ml.r6gd.16xlarge` |  |
| `ml.p4de.24xlarge` |  |
| `ml.trn1.2xlarge` |  |
| `ml.trn1.32xlarge` |  |
| `ml.trn1n.32xlarge` |  |
| `ml.trn2.48xlarge` |  |
| `ml.inf2.xlarge` |  |
| `ml.inf2.8xlarge` |  |
| `ml.inf2.24xlarge` |  |
| `ml.inf2.48xlarge` |  |
| `ml.p5.48xlarge` |  |
| `ml.p5e.48xlarge` |  |
| `ml.p5en.48xlarge` |  |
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
| `ml.r7gd.medium` |  |
| `ml.r7gd.large` |  |
| `ml.r7gd.xlarge` |  |
| `ml.r7gd.2xlarge` |  |
| `ml.r7gd.4xlarge` |  |
| `ml.r7gd.8xlarge` |  |
| `ml.r7gd.12xlarge` |  |
| `ml.r7gd.16xlarge` |  |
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
| `ml.c6in.large` |  |
| `ml.c6in.xlarge` |  |
| `ml.c6in.2xlarge` |  |
| `ml.c6in.4xlarge` |  |
| `ml.c6in.8xlarge` |  |
| `ml.c6in.12xlarge` |  |
| `ml.c6in.16xlarge` |  |
| `ml.c6in.24xlarge` |  |
| `ml.c6in.32xlarge` |  |
| `ml.p6-b200.48xlarge` |  |
| `ml.p6-b300.48xlarge` |  |
| `ml.p6e-gb200.36xlarge` |  |
| `ml.p5.4xlarge` |  |

### ProductionVariantManagedInstanceScaling

- Kind: structure
- Settings that control the range in the number of instances that the endpoint provisions as it scales up or down to accommodate traffic.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Status` | [ManagedInstanceScalingStatus](shapes-5.md#managedinstancescalingstatus) | no |  | Indicates whether managed instance scaling is enabled. |
| `MinInstanceCount` | integer | no | range 0.. | The minimum number of instances that the endpoint must retain when it scales down to accommodate a decrease in traffic. |
| `MaxInstanceCount` | integer | no | range 1.. | The maximum number of instances that the endpoint can provision when it scales up to accommodate an increase in traffic. |
| `ScaleInPolicy` | [ProductionVariantManagedInstanceScalingScaleInPolicy](shapes-8.md#productionvariantmanagedinstancescalingscaleinpolicy) | no |  | Configures the scale-in behavior for managed instance scaling. |

### ProductionVariantManagedInstanceScalingScaleInPolicy

- Kind: structure
- Configures the scale-in behavior for managed instance scaling.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Strategy` | [ManagedInstanceScalingScaleInStrategy](shapes-5.md#managedinstancescalingscaleinstrategy) | yes |  | The strategy for scaling in instances.<br>IDLE_RELEASE<br>Releases instances that have no hosted inference component copies.<br>CONSOLIDATION<br>Consolidates inference component copies onto fewer instances to release more instances. Consolidation honors the scheduling configuration of each inference component. For example, if an inference component specifies Availability Zone balance, consolidation only proceeds when the resulting distribution does not increase the imbalance. |
| `MaximumStepSize` | integer | no | range 1..100 | The maximum number of instances that the endpoint can terminate at a time during a consolidation scale-in operation.<br>Default value: `1`. |
| `CooldownInMinutes` | integer | no | range 5..1440 | The cooldown period, in minutes, after the last endpoint operation before the endpoint evaluates consolidation scale-in opportunities.<br>Default value: `20`. |

### ProductionVariantServerlessConfig

- Kind: structure
- Specifies the serverless configuration for an endpoint variant.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `MemorySizeInMB` | integer | yes | range 1024..6144 | The memory size of your serverless endpoint. Valid values are in 1 GB increments: 1024 MB, 2048 MB, 3072 MB, 4096 MB, 5120 MB, or 6144 MB. |
| `MaxConcurrency` | integer | yes | range 1..200 | The maximum number of concurrent invocations your serverless endpoint can process. |
| `ProvisionedConcurrency` | integer | no | range 1..200 | The amount of provisioned concurrency to allocate for the serverless endpoint. Should be less than or equal to `MaxConcurrency`.<br>Note:<br>This field is not supported for serverless endpoint recommendations for Inference Recommender jobs. For more information about creating an Inference Recommender job, see [CreateInferenceRecommendationsJobs](https://docs.aws.amazon.com/sagemaker/latest/APIReference/API_CreateInferenceRecommendationsJob.html). |

### ProductionVariantServerlessUpdateConfig

- Kind: structure
- Specifies the serverless update concurrency configuration for an endpoint variant.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `MaxConcurrency` | integer | no | range 1..200 | The updated maximum number of concurrent invocations your serverless endpoint can process. |
| `ProvisionedConcurrency` | integer | no | range 1..200 | The updated amount of provisioned concurrency to allocate for the serverless endpoint. Should be less than or equal to `MaxConcurrency`. |

### ProfilerConfig

- Kind: structure
- Configuration information for Amazon SageMaker Debugger system monitoring, framework profiling, and storage paths.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `S3OutputPath` | string | no | length 0..1024; pattern `^(https\|s3)://([^/]+)/?(.*)$` | Path to Amazon S3 storage location for system and framework metrics. |
| `ProfilingIntervalInMilliseconds` | long | no |  | A time interval for capturing system metrics in milliseconds. Available values are 100, 200, 500, 1000 (1 second), 5000 (5 seconds), and 60000 (1 minute) milliseconds. The default value is 500 milliseconds. |
| `ProfilingParameters` | map<string, string> | no | length 0..20 | Configuration information for capturing framework metrics. Available key strings for different profiling options are `DetailedProfilingConfig`, `PythonProfilingConfig`, and `DataLoaderProfilingConfig`. The following codes are configuration structures for the `ProfilingParameters` parameter. To learn more about how to configure the `ProfilingParameters` parameter, see [Use the SageMaker and Debugger Configuration API Operations to Create, Update, and Debug Your Training Job](https://docs.aws.amazon.com/sagemaker/latest/dg/debugger-createtrainingjob-api.html). |
| `DisableProfiler` | boolean | no |  | Configuration to turn off Amazon SageMaker Debugger's system monitoring and profiling functionality. To turn it off, set to `True`. |

### ProfilerConfigForUpdate

- Kind: structure
- Configuration information for updating the Amazon SageMaker Debugger profile parameters, system and framework metrics configurations, and storage paths.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `S3OutputPath` | string | no | length 0..1024; pattern `^(https\|s3)://([^/]+)/?(.*)$` | Path to Amazon S3 storage location for system and framework metrics. |
| `ProfilingIntervalInMilliseconds` | long | no |  | A time interval for capturing system metrics in milliseconds. Available values are 100, 200, 500, 1000 (1 second), 5000 (5 seconds), and 60000 (1 minute) milliseconds. The default value is 500 milliseconds. |
| `ProfilingParameters` | map<string, string> | no | length 0..20 | Configuration information for capturing framework metrics. Available key strings for different profiling options are `DetailedProfilingConfig`, `PythonProfilingConfig`, and `DataLoaderProfilingConfig`. The following codes are configuration structures for the `ProfilingParameters` parameter. To learn more about how to configure the `ProfilingParameters` parameter, see [Use the SageMaker and Debugger Configuration API Operations to Create, Update, and Debug Your Training Job](https://docs.aws.amazon.com/sagemaker/latest/dg/debugger-createtrainingjob-api.html). |
| `DisableProfiler` | boolean | no |  | To turn off Amazon SageMaker Debugger monitoring and profiling while a training job is in progress, set to `True`. |

### ProfilerRuleConfiguration

- Kind: structure
- Configuration information for profiling rules.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `RuleConfigurationName` | string | yes | length 1..256; pattern `.*` | The name of the rule configuration. It must be unique relative to other rule configuration names. |
| `LocalPath` | string | no | length 0..4096; pattern `.*` | Path to local storage location for output of rules. Defaults to `/opt/ml/processing/output/rule/`. |
| `S3OutputPath` | string | no | length 0..1024; pattern `^(https\|s3)://([^/]+)/?(.*)$` | Path to Amazon S3 storage location for rules. |
| `RuleEvaluatorImage` | string | yes | length 0..255; pattern `.*` | The Amazon Elastic Container Registry Image for the managed rule evaluation. |
| `InstanceType` | [ProcessingInstanceType](shapes-7.md#processinginstancetype) | no |  | The instance type to deploy a custom rule for profiling a training job. |
| `VolumeSizeInGB` | integer | no | range 0.. | The size, in GB, of the ML storage volume attached to the processing instance. |
| `RuleParameters` | map<string, string> | no | length 0..100 | Runtime configuration for rule container. |

### ProfilingStatus

- Kind: enum

| Value | Description |
|---|---|
| `Enabled` |  |
| `Disabled` |  |

### ProjectConfig

- Kind: structure
- The configuration for a `STANDARD` project.<br>`STANDARD` projects are available only in the US East (N. Virginia) and US West (Oregon) Regions.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `RepositoryConfig` | [RepositoryConfig](shapes-8.md#repositoryconfig) | no |  | The source code repository for the project. If you don't specify a repository, SageMaker creates an Amazon Web Services CodeCommit repository named `sagemaker-` followed by the project ID. |
| `LeaderboardArn` | string | no | length 20..2048; pattern `^arn:(aws\|aws-cn\|aws-us-gov):sagemaker:[a-z0-9-]+:[0-9]{12}:leaderboard/[a-zA-Z0-9/_-]+$` | The Amazon Resource Name (ARN) of an existing leaderboard to use for the project. If you don't specify a leaderboard, SageMaker creates one. |

### ProjectConfigDetails

- Kind: structure
- The configuration of a `STANDARD` project.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `RepositoryConfig` | [RepositoryConfig](shapes-8.md#repositoryconfig) | no |  | The source code repository for the project. |
| `RepositoryUrl` | string | no | length 1..2048 | The HTTPS clone URL of the project's source code repository. |
| `LeaderboardArn` | string | no | length 20..2048; pattern `^arn:(aws\|aws-cn\|aws-us-gov):sagemaker:[a-z0-9-]+:[0-9]{12}:leaderboard/[a-zA-Z0-9/_-]+$` | The Amazon Resource Name (ARN) of the project's leaderboard. |
| `StatusMessage` | string | no | length 0..1024 | The reason that the project failed to be created. SageMaker returns this only when project creation fails. |

### ProjectSortBy

- Kind: enum

| Value | Description |
|---|---|
| `Name` |  |
| `CreationTime` |  |

### ProjectSortOrder

- Kind: enum

| Value | Description |
|---|---|
| `Ascending` |  |
| `Descending` |  |

### ProjectStatus

- Kind: enum

| Value | Description |
|---|---|
| `Pending` |  |
| `CreateInProgress` |  |
| `CreateCompleted` |  |
| `CreateFailed` |  |
| `DeleteInProgress` |  |
| `DeleteFailed` |  |
| `DeleteCompleted` |  |
| `UpdateInProgress` |  |
| `UpdateCompleted` |  |
| `UpdateFailed` |  |

### ProjectSummary

- Kind: structure
- Information about a project.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `ProjectName` | string | yes | length 1..32; pattern `^[a-zA-Z0-9](-*[a-zA-Z0-9]){0,31}$` | The name of the project. |
| `ProjectDescription` | string | no | length 0..1024; pattern `^[\p{L}\p{M}\p{Z}\p{S}\p{N}\p{P}]*$` | The description of the project. |
| `ProjectArn` | string | yes | length 1..2048; pattern `^arn:aws[a-z\-]*:sagemaker:[a-z0-9\-]{9,16}:[0-9]{12}:project/[\S]{1,2048}$` | The Amazon Resource Name (ARN) of the project. |
| `ProjectId` | string | yes | length 1..20; pattern `^[a-zA-Z0-9](-*[a-zA-Z0-9])*$` | The ID of the project. |
| `CreationTime` | timestamp | yes |  | The time that the project was created. |
| `ProjectStatus` | [ProjectStatus](shapes-8.md#projectstatus) | yes |  | The status of the project. |
| `ProjectType` | [ProjectType](shapes-8.md#projecttype) | no |  | The type of the project. |

### ProjectType

- Kind: enum
- The type of a project, `STANDARD` or `CLASSIC`.

| Value | Description |
|---|---|
| `CLASSIC` | A project that provisions resources from an Amazon Web Services Service Catalog product or from template providers. |
| `STANDARD` | A project that SageMaker sets up with an Amazon Web Services CodeCommit repository and a leaderboard. |

### PropertyNameQuery

- Kind: structure
- Part of the `SuggestionQuery` type. Specifies a hint for retrieving property names that begin with the specified text.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `PropertyNameHint` | string | yes | length 0..100; pattern `.*` | Text that begins a property's name. |

### PropertyNameSuggestion

- Kind: structure
- A property name returned from a `GetSearchSuggestions` call that specifies a value in the `PropertyNameQuery` field.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `PropertyName` | string | no | length 1..255; pattern `^.+$` | A suggested property name based on what you entered in the search textbox in the SageMaker console. |

### ProvisioningParameter

- Kind: structure
- A key value pair used when you provision a project as a service catalog product. For information, see [What is Amazon Web Services Service Catalog](https://docs.aws.amazon.com/servicecatalog/latest/adminguide/introduction.html).

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Key` | string | no | length 1..1000; pattern `.*` | The key that identifies a provisioning parameter. |
| `Value` | string | no | length 0..4096; pattern `.*` | The value of the provisioning parameter. |

### QualityCheckStepMetadata

- Kind: structure
- Container for the metadata for a Quality check step. For more information, see the topic on [QualityCheck step](https://docs.aws.amazon.com/sagemaker/latest/dg/build-and-manage-steps.html#step-type-quality-check) in the Amazon SageMaker Developer Guide.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `CheckType` | string | no | length 0..256 | The type of the Quality check step. |
| `BaselineUsedForDriftCheckStatistics` | string | no | length 0..1024 | The Amazon S3 URI of the baseline statistics file used for the drift check. |
| `BaselineUsedForDriftCheckConstraints` | string | no | length 0..1024 | The Amazon S3 URI of the baseline constraints file used for the drift check. |
| `CalculatedBaselineStatistics` | string | no | length 0..1024 | The Amazon S3 URI of the newly calculated baseline statistics file. |
| `CalculatedBaselineConstraints` | string | no | length 0..1024 | The Amazon S3 URI of the newly calculated baseline constraints file. |
| `ModelPackageGroupName` | string | no | length 0..256 | The model package group name. |
| `ViolationReport` | string | no | length 0..1024 | The Amazon S3 URI of violation report if violations are detected. |
| `CheckJobArn` | string | no | length 0..256 | The Amazon Resource Name (ARN) of the Quality check processing job that was run by this step execution. |
| `SkipCheck` | boolean | no |  | This flag indicates if the drift check against the previous baseline will be skipped or not. If it is set to `False`, the previous baseline of the configured check type must be available. |
| `RegisterNewBaseline` | boolean | no |  | This flag indicates if a newly calculated baseline can be accessed through step properties `BaselineUsedForDriftCheckConstraints` and `BaselineUsedForDriftCheckStatistics`. If it is set to `False`, the previous baseline of the configured check type must also be available. These can be accessed through the `BaselineUsedForDriftCheckConstraints` and `BaselineUsedForDriftCheckStatistics` properties. |

### QueryFilters

- Kind: structure
- A set of filters to narrow the set of lineage entities connected to the `StartArn`(s) returned by the `QueryLineage` API action.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Types` | list<string> | no | length 0..5 | Filter the lineage entities connected to the `StartArn` by type. For example: `DataSet`, `Model`, `Endpoint`, or `ModelDeployment`. |
| `LineageTypes` | list<[LineageType](shapes-5.md#lineagetype)> | no | length 0..4 | Filter the lineage entities connected to the `StartArn`(s) by the type of the lineage entity. |
| `CreatedBefore` | timestamp | no |  | Filter the lineage entities connected to the `StartArn`(s) by created date. |
| `CreatedAfter` | timestamp | no |  | Filter the lineage entities connected to the `StartArn`(s) after the create date. |
| `ModifiedBefore` | timestamp | no |  | Filter the lineage entities connected to the `StartArn`(s) before the last modified date. |
| `ModifiedAfter` | timestamp | no |  | Filter the lineage entities connected to the `StartArn`(s) after the last modified date. |
| `Properties` | map<string, string> | no | length 0..5 | Filter the lineage entities connected to the `StartArn`(s) by a set if property key value pairs. If multiple pairs are provided, an entity is included in the results if it matches any of the provided pairs. |

### RStudioServerProAccessStatus

- Kind: enum

| Value | Description |
|---|---|
| `ENABLED` |  |
| `DISABLED` |  |

### RStudioServerProAppSettings

- Kind: structure
- A collection of settings that configure user interaction with the `RStudioServerPro` app.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `AccessStatus` | [RStudioServerProAccessStatus](shapes-8.md#rstudioserverproaccessstatus) | no |  | Indicates whether the current user has access to the `RStudioServerPro` app. |
| `UserGroup` | [RStudioServerProUserGroup](shapes-8.md#rstudioserverprousergroup) | no |  | The level of permissions that the user has within the `RStudioServerPro` app. This value defaults to `User`. The `Admin` value allows the user access to the RStudio Administrative Dashboard. |

### RStudioServerProUserGroup

- Kind: enum

| Value | Description |
|---|---|
| `R_STUDIO_ADMIN` |  |
| `R_STUDIO_USER` |  |

### RealTimeInferenceConfig

- Kind: structure
- The infrastructure configuration for deploying the model to a real-time inference endpoint.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `InstanceType` | [ProductionVariantInstanceType](shapes-8.md#productionvariantinstancetype) | yes |  | The instance type the model is deployed to. |
| `InstanceCount` | integer | yes | range 0.. | The number of instances of the type specified by `InstanceType`. |

### RealTimeInferenceRecommendation

- Kind: structure
- The recommended configuration to use for Real-Time Inference.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `RecommendationId` | string | yes |  | The recommendation ID which uniquely identifies each recommendation. |
| `InstanceType` | [ProductionVariantInstanceType](shapes-8.md#productionvariantinstancetype) | yes |  | The recommended instance type for Real-Time Inference. |
| `Environment` | map<string, string> | no | length 0..100 | The recommended environment variables to set in the model container for Real-Time Inference. |

### RecommendationJobCompiledOutputConfig

- Kind: structure
- Provides information about the output configuration for the compiled model.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `S3OutputUri` | string | no | length 0..1024; pattern `^(https\|s3)://([^/]+)/?(.*)$` | Identifies the Amazon S3 bucket where you want SageMaker to store the compiled model artifacts. |

### RecommendationJobContainerConfig

- Kind: structure
- Specifies mandatory fields for running an Inference Recommender job directly in the [CreateInferenceRecommendationsJob](https://docs.aws.amazon.com/sagemaker/latest/APIReference/API_CreateInferenceRecommendationsJob.html) API. The fields specified in `ContainerConfig` override the corresponding fields in the model package. Use `ContainerConfig` if you want to specify these fields for the recommendation job but don't want to edit them in your model package.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Domain` | string | no |  | The machine learning domain of the model and its components.<br>Valid Values: `COMPUTER_VISION \| NATURAL_LANGUAGE_PROCESSING \| MACHINE_LEARNING` |
| `Task` | string | no |  | The machine learning task that the model accomplishes.<br>Valid Values: `IMAGE_CLASSIFICATION \| OBJECT_DETECTION \| TEXT_GENERATION \| IMAGE_SEGMENTATION \| FILL_MASK \| CLASSIFICATION \| REGRESSION \| OTHER` |
| `Framework` | string | no |  | The machine learning framework of the container image.<br>Valid Values: `TENSORFLOW \| PYTORCH \| XGBOOST \| SAGEMAKER-SCIKIT-LEARN` |
| `FrameworkVersion` | string | no | length 3..10; pattern `^[0-9]\.[A-Za-z0-9.-]+$` | The framework version of the container image. |
| `PayloadConfig` | [RecommendationJobPayloadConfig](shapes-8.md#recommendationjobpayloadconfig) | no |  | Specifies the `SamplePayloadUrl` and all other sample payload-related fields. |
| `NearestModelName` | string | no |  | The name of a pre-trained machine learning model benchmarked by Amazon SageMaker Inference Recommender that matches your model.<br>Valid Values: `efficientnetb7 \| unet \| xgboost \| faster-rcnn-resnet101 \| nasnetlarge \| vgg16 \| inception-v3 \| mask-rcnn \| sagemaker-scikit-learn \| densenet201-gluon \| resnet18v2-gluon \| xception \| densenet201 \| yolov4 \| resnet152 \| bert-base-cased \| xceptionV1-keras \| resnet50 \| retinanet` |
| `SupportedInstanceTypes` | list<string> | no |  | A list of the instance types that are used to generate inferences in real-time. |
| `SupportedEndpointType` | [RecommendationJobSupportedEndpointType](shapes-8.md#recommendationjobsupportedendpointtype) | no |  | The endpoint type to receive recommendations for. By default this is null, and the results of the inference recommendation job return a combined list of both real-time and serverless benchmarks. By specifying a value for this field, you can receive a longer list of benchmarks for the desired endpoint type. |
| `DataInputConfig` | string | no | length 1..1024; pattern `^[\S\s]+$` | Specifies the name and shape of the expected data inputs for your trained model with a JSON dictionary form. This field is used for optimizing your model using SageMaker Neo. For more information, see [DataInputConfig](https://docs.aws.amazon.com/sagemaker/latest/APIReference/API_InputConfig.html#sagemaker-Type-InputConfig-DataInputConfig). |
| `SupportedResponseMIMETypes` | list<string> | no |  | The supported MIME types for the output data. |

### RecommendationJobInferenceBenchmark

- Kind: structure
- The details for a specific benchmark from an Inference Recommender job.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Metrics` | [RecommendationMetrics](shapes-8.md#recommendationmetrics) | no |  |  |
| `EndpointMetrics` | [InferenceMetrics](shapes-5.md#inferencemetrics) | no |  |  |
| `EndpointConfiguration` | [EndpointOutputConfiguration](shapes-8.md#endpointoutputconfiguration) | no |  |  |
| `ModelConfiguration` | [ModelConfiguration](shapes-6.md#modelconfiguration) | yes |  |  |
| `FailureReason` | string | no |  | The reason why a benchmark failed. |
| `InvocationEndTime` | timestamp | no |  | A timestamp that shows when the benchmark completed. |
| `InvocationStartTime` | timestamp | no |  | A timestamp that shows when the benchmark started. |

### RecommendationJobOutputConfig

- Kind: structure
- Provides information about the output configuration for the compiled model.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `KmsKeyId` | string | no | length 0..2048; pattern `^[a-zA-Z0-9:/_-]*$` | The Amazon Resource Name (ARN) of a Amazon Web Services Key Management Service (Amazon Web Services KMS) key that Amazon SageMaker uses to encrypt your output artifacts with Amazon S3 server-side encryption. The SageMaker execution role must have `kms:GenerateDataKey` permission.<br>The `KmsKeyId` can be any of the following formats:<br>- // KMS Key ID<br>`"1234abcd-12ab-34cd-56ef-1234567890ab"`<br>- // Amazon Resource Name (ARN) of a KMS Key<br>`"arn:aws:kms:<region>:<account>:key/<key-id-12ab-34cd-56ef-1234567890ab>"`<br>- // KMS Key Alias<br>`"alias/ExampleAlias"`<br>- // Amazon Resource Name (ARN) of a KMS Key Alias<br>`"arn:aws:kms:<region>:<account>:alias/<ExampleAlias>"`<br>For more information about key identifiers, see [Key identifiers (KeyID)](https://docs.aws.amazon.com/kms/latest/developerguide/concepts.html#key-id-key-id) in the Amazon Web Services Key Management Service (Amazon Web Services KMS) documentation. |
| `CompiledOutputConfig` | [RecommendationJobCompiledOutputConfig](shapes-8.md#recommendationjobcompiledoutputconfig) | no |  | Provides information about the output configuration for the compiled model. |

### RecommendationJobPayloadConfig

- Kind: structure
- The configuration for the payload for a recommendation job.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `SamplePayloadUrl` | string | no | length 0..1024; pattern `^(https\|s3)://([^/]+)/?(.*)$` | The Amazon Simple Storage Service (Amazon S3) path where the sample payload is stored. This path must point to a single gzip compressed tar archive (.tar.gz suffix). |
| `SupportedContentTypes` | list<string> | no |  | The supported MIME types for the input data. |

### RecommendationJobResourceLimit

- Kind: structure
- Specifies the maximum number of jobs that can run in parallel and the maximum number of jobs that can run.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `MaxNumberOfTests` | integer | no | range 1.. | Defines the maximum number of load tests. |
| `MaxParallelOfTests` | integer | no | range 1.. | Defines the maximum number of parallel load tests. |

### RecommendationJobStatus

- Kind: enum

| Value | Description |
|---|---|
| `PENDING` |  |
| `IN_PROGRESS` |  |
| `COMPLETED` |  |
| `FAILED` |  |
| `STOPPING` |  |
| `STOPPED` |  |
| `DELETING` |  |
| `DELETED` |  |

### RecommendationJobStoppingConditions

- Kind: structure
- Specifies conditions for stopping a job. When a job reaches a stopping condition limit, SageMaker ends the job.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `MaxInvocations` | integer | no |  | The maximum number of requests per minute expected for the endpoint. |
| `ModelLatencyThresholds` | list<[ModelLatencyThreshold](shapes-6.md#modellatencythreshold)> | no | length 1..1 | The interval of time taken by a model to respond as viewed from SageMaker. The interval includes the local communication time taken to send the request and to fetch the response from the container of a model and the time taken to complete the inference in the container. |
| `FlatInvocations` | [FlatInvocations](shapes-4.md#flatinvocations) | no |  | Stops a load test when the number of invocations (TPS) peaks and flattens, which means that the instance has reached capacity. The default value is `Stop`. If you want the load test to continue after invocations have flattened, set the value to `Continue`. |

### RecommendationJobSupportedEndpointType

- Kind: enum

| Value | Description |
|---|---|
| `RealTime` |  |
| `Serverless` |  |

### RecommendationJobType

- Kind: enum

| Value | Description |
|---|---|
| `Default` |  |
| `Advanced` |  |

### RecommendationJobVpcConfig

- Kind: structure
- Inference Recommender provisions SageMaker endpoints with access to VPC in the inference recommendation job.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `SecurityGroupIds` | list<string> | yes | length 1..5 | The VPC security group IDs. IDs have the form of `sg-xxxxxxxx`. Specify the security groups for the VPC that is specified in the `Subnets` field. |
| `Subnets` | list<string> | yes | length 1..16 | The ID of the subnets in the VPC to which you want to connect your model. |

### RecommendationMetrics

- Kind: structure
- The metrics of recommendations.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `CostPerHour` | float | no |  | Defines the cost per hour for the instance. |
| `CostPerInference` | float | no |  | Defines the cost per inference for the instance . |
| `MaxInvocations` | integer | no |  | The expected maximum number of requests per minute for the instance. |
| `ModelLatency` | integer | no |  | The expected model latency at maximum invocation per minute for the instance. |
| `CpuUtilization` | float | no | range 0.0.. | The expected CPU utilization at maximum invocations per minute for the instance.<br>`NaN` indicates that the value is not available. |
| `MemoryUtilization` | float | no | range 0.0.. | The expected memory utilization at maximum invocations per minute for the instance.<br>`NaN` indicates that the value is not available. |
| `ModelSetupTime` | integer | no | range 0.. | The time it takes to launch new compute resources for a serverless endpoint. The time can vary depending on the model size, how long it takes to download the model, and the start-up time of the container.<br>`NaN` indicates that the value is not available. |

### RecommendationStatus

- Kind: enum

| Value | Description |
|---|---|
| `IN_PROGRESS` |  |
| `COMPLETED` |  |
| `FAILED` |  |
| `NOT_APPLICABLE` |  |

### RecommendationStepType

- Kind: enum

| Value | Description |
|---|---|
| `BENCHMARK` |  |

### RecordWrapper

- Kind: enum

| Value | Description |
|---|---|
| `None` |  |
| `RecordIO` |  |

### RedshiftDatasetDefinition

- Kind: structure
- Configuration for Redshift Dataset Definition input.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `ClusterId` | string | yes | length 1..63; pattern `.*` |  |
| `Database` | string | yes | length 1..64; pattern `.*` |  |
| `DbUser` | string | yes | length 1..128; pattern `.*` |  |
| `QueryString` | string | yes | length 1..4096; pattern `^[\s\S]+$` |  |
| `ClusterRoleArn` | string | yes | length 20..2048; pattern `^arn:aws[a-z\-]*:iam::\d{12}:role/?[a-zA-Z_0-9+=,.@\-_/]+$` | The IAM role attached to your Redshift cluster that Amazon SageMaker uses to generate datasets. |
| `OutputS3Uri` | string | yes | length 0..1024; pattern `^(https\|s3)://([^/]+)/?(.*)$` | The location in Amazon S3 where the Redshift query results are stored. |
| `KmsKeyId` | string | no | length 0..2048; pattern `^[a-zA-Z0-9:/_-]*$` | The Amazon Web Services Key Management Service (Amazon Web Services KMS) key that Amazon SageMaker uses to encrypt data from a Redshift execution. |
| `OutputFormat` | [RedshiftResultFormat](shapes-8.md#redshiftresultformat) | yes |  |  |
| `OutputCompression` | [RedshiftResultCompressionType](shapes-8.md#redshiftresultcompressiontype) | no |  |  |

### RedshiftResultCompressionType

- Kind: enum
- The compression used for Redshift query results.

| Value | Description |
|---|---|
| `None` |  |
| `GZIP` |  |
| `BZIP2` |  |
| `ZSTD` |  |
| `SNAPPY` |  |

### RedshiftResultFormat

- Kind: enum
- The data storage format for Redshift query results.

| Value | Description |
|---|---|
| `PARQUET` |  |
| `CSV` |  |

### RegisterModelStepMetadata

- Kind: structure
- Metadata for a register model job step.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Arn` | string | no | length 0..256 | The Amazon Resource Name (ARN) of the model package. |

### Relation

- Kind: enum

| Value | Description |
|---|---|
| `EqualTo` |  |
| `GreaterThanOrEqualTo` |  |

### RemoteDebugConfig

- Kind: structure
- Configuration for remote debugging for the [CreateTrainingJob](https://docs.aws.amazon.com/sagemaker/latest/APIReference/API_CreateTrainingJob.html) API. To learn more about the remote debugging functionality of SageMaker, see [Access a training container through Amazon Web Services Systems Manager (SSM) for remote debugging](https://docs.aws.amazon.com/sagemaker/latest/dg/train-remote-debugging.html).

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `EnableRemoteDebug` | boolean | no |  | If set to True, enables remote debugging. |

### RemoteDebugConfigForUpdate

- Kind: structure
- Configuration for remote debugging for the [UpdateTrainingJob](https://docs.aws.amazon.com/sagemaker/latest/APIReference/API_UpdateTrainingJob.html) API. To learn more about the remote debugging functionality of SageMaker, see [Access a training container through Amazon Web Services Systems Manager (SSM) for remote debugging](https://docs.aws.amazon.com/sagemaker/latest/dg/train-remote-debugging.html).

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `EnableRemoteDebug` | boolean | no |  | If set to True, enables remote debugging. |

### RenderableTask

- Kind: structure
- Contains input values for a task.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Input` | string | yes | length 2..128000; pattern `^[\S\s]+$` | A JSON object that contains values for the variables defined in the template. It is made available to the template under the substitution variable `task.input`. For example, if you define a variable `task.input.text` in your template, you can supply the variable in the JSON object as `"text": "sample text"`. |

### RenderingError

- Kind: structure
- A description of an error that occurred while rendering the template.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Code` | string | yes |  | A unique identifier for a specific class of errors. |
| `Message` | string | yes |  | A human-readable message describing the error. |

### RepositoryAccessMode

- Kind: enum

| Value | Description |
|---|---|
| `Platform` |  |
| `Vpc` |  |

### RepositoryAuthConfig

- Kind: structure
- Specifies an authentication configuration for the private docker registry where your model image is hosted. Specify a value for this property only if you specified `Vpc` as the value for the `RepositoryAccessMode` field of the `ImageConfig` object that you passed to a call to `CreateModel` and the private Docker registry where the model image is hosted requires authentication.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `RepositoryCredentialsProviderArn` | string | yes | length 1..2048; pattern `.*` | The Amazon Resource Name (ARN) of an Amazon Web Services Lambda function that provides credentials to authenticate to the private Docker registry where your model image is hosted. For information about how to create an Amazon Web Services Lambda function, see [Create a Lambda function with the console](https://docs.aws.amazon.com/lambda/latest/dg/getting-started-create-function.html) in the Amazon Web Services Lambda Developer Guide. |

### RepositoryConfig

- Kind: structure
- The source code repository configuration for a project. Specify exactly one repository type.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `CodeCommitConfig` | [CodeCommitConfig](shapes-3.md#codecommitconfig) | no |  | An existing Amazon Web Services CodeCommit repository to use for the project. |

### ReservedCapacityInstanceType

- Kind: enum

| Value | Description |
|---|---|
| `ml.p4d.24xlarge` |  |
| `ml.p5.48xlarge` |  |
| `ml.p5e.48xlarge` |  |
| `ml.p5en.48xlarge` |  |
| `ml.trn1.32xlarge` |  |
| `ml.trn2.48xlarge` |  |
| `ml.p6-b200.48xlarge` |  |
| `ml.p4de.24xlarge` |  |
| `ml.p6e-gb200.36xlarge` |  |
| `ml.p5.4xlarge` |  |
| `ml.p6-b300.48xlarge` |  |

### ReservedCapacityOffering

- Kind: structure
- Details about a reserved capacity offering for a training plan offering.<br>For more information about how to reserve GPU capacity for your SageMaker HyperPod clusters using Amazon SageMaker Training Plan, see `[CreateTrainingPlan](https://docs.aws.amazon.com/sagemaker/latest/APIReference/API_CreateTrainingPlan.html)`.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `ReservedCapacityType` | [ReservedCapacityType](shapes-8.md#reservedcapacitytype) | no |  | The type of reserved capacity offering. |
| `UltraServerType` | string | no | length 1..64; pattern `^ml.[a-z0-9\-.]+$` | The type of UltraServer included in this reserved capacity offering, such as ml.u-p6e-gb200x72. |
| `UltraServerCount` | integer | no | range 1.. | The number of UltraServers included in this reserved capacity offering. |
| `InstanceType` | [ReservedCapacityInstanceType](shapes-8.md#reservedcapacityinstancetype) | yes |  | The instance type for the reserved capacity offering. |
| `InstanceCount` | integer | yes | range 0..256 | The number of instances in the reserved capacity offering. |
| `AvailabilityZone` | string | no | length 1..32; pattern `^[a-z]+\-[0-9a-z\-]+$` | The availability zone for the reserved capacity offering. |
| `AvailabilityZoneId` | string | no | pattern `^[a-z]{3}\d-az\d$` | The ID of the Availability Zone for the reserved capacity offering, for example `usw2-az1`. |
| `DurationHours` | long | no | range 0..87600 | The number of whole hours in the total duration for this reserved capacity offering. |
| `DurationMinutes` | long | no | range 0..59 | The additional minutes beyond whole hours in the total duration for this reserved capacity offering. |
| `StartTime` | timestamp | no |  | The start time of the reserved capacity offering. |
| `EndTime` | timestamp | no |  | The end time of the reserved capacity offering. |
| `ExtensionStartTime` | timestamp | no |  | The start time of the extension for the reserved capacity offering. |
| `ExtensionEndTime` | timestamp | no |  | The end time of the extension for the reserved capacity offering. |

### ReservedCapacityStatus

- Kind: enum

| Value | Description |
|---|---|
| `Pending` |  |
| `Active` |  |
| `Scheduled` |  |
| `Expired` |  |
| `Failed` |  |

### ReservedCapacitySummary

- Kind: structure
- Details of a reserved capacity for the training plan.<br>For more information about how to reserve GPU capacity for your SageMaker HyperPod clusters using Amazon SageMaker Training Plan, see `[CreateTrainingPlan](https://docs.aws.amazon.com/sagemaker/latest/APIReference/API_CreateTrainingPlan.html)`.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `ReservedCapacityArn` | string | yes | length 50..2048; pattern `^arn:aws[a-z\-]*:sagemaker:[a-z0-9\-]*:[0-9]{12}:reserved-capacity/` | The Amazon Resource Name (ARN); of the reserved capacity. |
| `ReservedCapacityType` | [ReservedCapacityType](shapes-8.md#reservedcapacitytype) | no |  | The type of reserved capacity. |
| `UltraServerType` | string | no | length 1..64; pattern `^ml.[a-z0-9\-.]+$` | The type of UltraServer included in this reserved capacity, such as ml.u-p6e-gb200x72. |
| `UltraServerCount` | integer | no | range 1.. | The number of UltraServers included in this reserved capacity. |
| `InstanceType` | [ReservedCapacityInstanceType](shapes-8.md#reservedcapacityinstancetype) | yes |  | The instance type for the reserved capacity. |
| `TotalInstanceCount` | integer | yes | range 0.. | The total number of instances in the reserved capacity. |
| `Status` | [ReservedCapacityStatus](shapes-8.md#reservedcapacitystatus) | yes |  | The current status of the reserved capacity. |
| `AvailabilityZone` | string | no | length 1..32; pattern `^[a-z]+\-[0-9a-z\-]+$` | The availability zone for the reserved capacity. |
| `AvailabilityZoneId` | string | no | pattern `^[a-z]{3}\d-az\d$` | The Availability Zone ID of the reserved capacity. |
| `DurationHours` | long | no | range 0..87600 | The number of whole hours in the total duration for this reserved capacity. |
| `DurationMinutes` | long | no | range 0..59 | The additional minutes beyond whole hours in the total duration for this reserved capacity. |
| `StartTime` | timestamp | no |  | The start time of the reserved capacity. |
| `EndTime` | timestamp | no |  | The end time of the reserved capacity. |

### ReservedCapacityType

- Kind: enum

| Value | Description |
|---|---|
| `UltraServer` |  |
| `Instance` |  |

### ResolvedAttributes

- Kind: structure
- The resolved attributes.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `AutoMLJobObjective` | [AutoMLJobObjective](shapes-1.md#automljobobjective) | no |  |  |
| `ProblemType` | [ProblemType](shapes-7.md#problemtype) | no |  | The problem type. |
| `CompletionCriteria` | [AutoMLJobCompletionCriteria](shapes-1.md#automljobcompletioncriteria) | no |  |  |

### ResourceAlreadyExists

- Kind: structure (error, client)
- The resource that you are trying to create already exists. Use a different resource name, or delete the existing resource before retrying.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Message` | string | no | length 0..1024 |  |

### ResourceCatalog

- Kind: structure
- A resource catalog containing all of the resources of a specific resource type within a resource owner account. For an example on sharing the Amazon SageMaker Feature Store `DefaultFeatureGroupCatalog`, see [Share Amazon SageMaker Catalog resource type](https://docs.aws.amazon.com/sagemaker/latest/APIReference/feature-store-cross-account-discoverability-share-sagemaker-catalog.html) in the Amazon SageMaker Developer Guide.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `ResourceCatalogArn` | string | yes | length 0..256; pattern `^arn:aws[a-z\-]*:sagemaker:[a-z0-9\-]*:[0-9]{12}:sagemaker-catalog/` | The Amazon Resource Name (ARN) of the `ResourceCatalog`. |
| `ResourceCatalogName` | string | yes | length 1..64 | The name of the `ResourceCatalog`. |
| `Description` | string | yes | length 0..256 | A free form description of the `ResourceCatalog`. |
| `CreationTime` | timestamp | yes |  | The time the `ResourceCatalog` was created. |

### ResourceCatalogSortBy

- Kind: enum

| Value | Description |
|---|---|
| `CreationTime` |  |

### ResourceCatalogSortOrder

- Kind: enum

| Value | Description |
|---|---|
| `Ascending` |  |
| `Descending` |  |

### ResourceConfigForUpdate

- Kind: structure
- The `ResourceConfig` to update `KeepAlivePeriodInSeconds`. Other fields in the `ResourceConfig` cannot be updated.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `KeepAlivePeriodInSeconds` | integer | yes | range 0..21600 | The `KeepAlivePeriodInSeconds` value specified in the `ResourceConfig` to update. |

### ResourceInUse

- Kind: structure (error, client)
- Resource being accessed is in use.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Message` | string | no | length 0..1024 |  |

### ResourceLimitExceeded

- Kind: structure (error, client)
- You have exceeded an SageMaker resource limit. For example, you might have too many training jobs created.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Message` | string | no | length 0..1024 |  |

### ResourceLimits

- Kind: structure
- Specifies the maximum number of training jobs and parallel training jobs that a hyperparameter tuning job can launch.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `MaxNumberOfTrainingJobs` | integer | no | range 1.. | The maximum number of training jobs that a hyperparameter tuning job can launch. |
| `MaxParallelTrainingJobs` | integer | yes | range 1.. | The maximum number of concurrent training jobs that a hyperparameter tuning job can launch. |
| `MaxRuntimeInSeconds` | integer | no | range 120..15768000 | The maximum time in seconds that a hyperparameter tuning job can run. |

### ResourceNotFound

- Kind: structure (error, client)
- Resource being access is not found.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Message` | string | no | length 0..1024 |  |

### ResourceSharingConfig

- Kind: structure
- Resource sharing configuration.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Strategy` | [ResourceSharingStrategy](shapes-8.md#resourcesharingstrategy) | yes |  | The strategy of how idle compute is shared within the cluster. The following are the options of strategies.<br>- `DontLend`: entities do not lend idle compute.<br>- `Lend`: entities can lend idle compute to entities that can borrow.<br>- `LendandBorrow`: entities can lend idle compute and borrow idle compute from other entities.<br>Default is `LendandBorrow`. |
| `BorrowLimit` | integer | no | range 0..10000 | The limit on how much idle compute can be borrowed.The values can be 1 - 500 percent of idle compute that the team is allowed to borrow.<br>Default is `50`. |
| `AbsoluteBorrowLimits` | list<[ComputeQuotaResourceConfig](shapes-5.md#computequotaresourceconfig)> | no | length 0..15 | The absolute limits on compute resources that can be borrowed from idle compute. When specified, these limits define the maximum amount of specific resource types (such as accelerators, vCPU, or memory) that an entity can borrow, regardless of the percentage-based `BorrowLimit`. |

### ResourceSharingStrategy

- Kind: enum

| Value | Description |
|---|---|
| `Lend` |  |
| `DontLend` |  |
| `LendAndBorrow` |  |

### ResourceSpec

- Kind: structure
- Specifies the ARN's of a SageMaker AI image and SageMaker AI image version, and the instance type that the version runs on.<br>Note:<br>When both `SageMakerImageVersionArn` and `SageMakerImageArn` are passed, `SageMakerImageVersionArn` is used. Any updates to `SageMakerImageArn` will not take effect if `SageMakerImageVersionArn` already exists in the `ResourceSpec` because `SageMakerImageVersionArn` always takes precedence. To clear the value set for `SageMakerImageVersionArn`, pass `None` as the value.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `SageMakerImageArn` | string | no | length 0..256; pattern `^arn:aws(-[\w]+)*:sagemaker:.+:[0-9]{12}:image/[a-zA-Z0-9]([-.]?[a-zA-Z0-9])*$` | The ARN of the SageMaker AI image that the image version belongs to. |
| `SageMakerImageVersionArn` | string | no | length 0..256; pattern `^(arn:aws(-[\w]+)*:sagemaker:.+:[0-9]{12}:image-version/[a-z0-9]([-.]?[a-z0-9])*/[0-9]+\|None)$` | The ARN of the image version created on the instance. To clear the value set for `SageMakerImageVersionArn`, pass `None` as the value. |
| `SageMakerImageVersionAlias` | string | no | length 1..128; pattern `^(^\d+$)\|(^\d+.\d+$)\|(^(0\|[1-9]\d*)\.(0\|[1-9]\d*)\.(0\|[1-9]\d*)(?:-((?:0\|[1-9]\d*\|\d*[a-zA-Z-][0-9a-zA-Z-]*)(?:\.(?:0\|[1-9]\d*\|\d*[a-zA-Z-][0-9a-zA-Z-]*))*))?(?:\+([0-9a-zA-Z-]+(?:\.[0-9a-zA-Z-]+)*))?$)$` | The SageMakerImageVersionAlias of the image to launch with. This value is in SemVer 2.0.0 versioning format. |
| `InstanceType` | [AppInstanceType](shapes-1.md#appinstancetype) | no |  | The instance type that the image version runs on.<br>Note:<br>JupyterServer apps only support the `system` value.<br>For KernelGateway apps, the `system` value is translated to `ml.t3.medium`. KernelGateway apps also support all other values for available instance types. |
| `LifecycleConfigArn` | string | no | length 0..256; pattern `^(arn:aws[a-z\-]*:sagemaker:[a-z0-9\-]*:[0-9]{12}:studio-lifecycle-config/.*\|None)$` | The Amazon Resource Name (ARN) of the Lifecycle Configuration attached to the Resource. |
| `TrainingPlanArn` | string | no | length 0..2048; pattern `^(arn:aws[a-z\-]*:sagemaker:[a-z0-9\-]*:[0-9]{12}:training-plan/.*\|None)$` | The ARN of the SageMaker AI Training Plan to use for this app. When you specify a training plan, the app launches on reserved GPU capacity. This field is supported for JupyterLab and CodeEditor app types.<br>For more information about how to reserve GPU capacity with SageMaker AI Training Plans, see [Using training plans in Studio applications](https://docs.aws.amazon.com/sagemaker/latest/dg/training-plan-utilization-for-studio-apps.html). |

## Notes

- Source: https://github.com/aws/api-models-aws/blob/2db75858fb106a3570a7f936172e785c7b2f12c1/models/sagemaker/service/2017-07-24/sagemaker-2017-07-24.json (api-models-aws commit `2db75858fb106a3570a7f936172e785c7b2f12c1`, 2026-12-23).

## Related

- [README](README.md)
