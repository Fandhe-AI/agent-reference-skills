---
source: https://github.com/aws/api-models-aws/blob/2db75858fb106a3570a7f936172e785c7b2f12c1/models/sagemaker/service/2017-07-24/sagemaker-2017-07-24.json
---

# Amazon SageMaker Service operations (sagemaker) (part 5/9)

## Signature / Usage

Operations of `sagemaker` (sdkId `SageMaker`, protocol `awsJson1_1`), from the Smithy model. Nested types link to `shapes-N.md`.

Generated example (not in the official docs): the request line of `DescribeModelExplainabilityJobDefinition`, built from the `awsJson1_1` protocol (`X-Amz-Target: <service>.<operation>`); no values or body.

```http
POST / HTTP/1.1
X-Amz-Target: SageMaker.DescribeModelExplainabilityJobDefinition
```

## Options / Props

### `DescribeModelExplainabilityJobDefinition`

- Returns a description of a model explainability job definition.
- HTTP: `POST /` with `X-Amz-Target: SageMaker.DescribeModelExplainabilityJobDefinition`
- CLI: `aws sagemaker describe-model-explainability-job-definition`
- boto3: `describe_model_explainability_job_definition` (client `sagemaker`)
- IAM actions: `sagemaker:DescribeModelExplainabilityJobDefinition`

Request (`DescribeModelExplainabilityJobDefinitionRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `JobDefinitionName` | string | yes | length 1..63; pattern `^[a-zA-Z0-9](-*[a-zA-Z0-9]){0,62}$` | The name of the model explainability job definition. The name must be unique within an Amazon Web Services Region in the Amazon Web Services account. |

Response (`DescribeModelExplainabilityJobDefinitionResponse`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `JobDefinitionArn` | string | length 0..256; pattern `.*` | The Amazon Resource Name (ARN) of the model explainability job. |
| `JobDefinitionName` | string | length 1..63; pattern `^[a-zA-Z0-9](-*[a-zA-Z0-9]){0,62}$` | The name of the explainability job definition. The name must be unique within an Amazon Web Services Region in the Amazon Web Services account. |
| `CreationTime` | timestamp |  | The time at which the model explainability job was created. |
| `ModelExplainabilityBaselineConfig` | [ModelExplainabilityBaselineConfig](shapes-6.md#modelexplainabilitybaselineconfig) |  | The baseline configuration for a model explainability job. |
| `ModelExplainabilityAppSpecification` | [ModelExplainabilityAppSpecification](shapes-6.md#modelexplainabilityappspecification) |  | Configures the model explainability job to run a specified Docker container image. |
| `ModelExplainabilityJobInput` | [ModelExplainabilityJobInput](shapes-7.md#modelexplainabilityjobinput) |  | Inputs for the model explainability job. |
| `ModelExplainabilityJobOutputConfig` | [MonitoringOutputConfig](shapes-7.md#monitoringoutputconfig) |  |  |
| `JobResources` | [MonitoringResources](shapes-7.md#monitoringresources) |  |  |
| `NetworkConfig` | [MonitoringNetworkConfig](shapes-12.md#monitoringnetworkconfig) |  | Networking options for a model explainability job. |
| `RoleArn` | string | length 20..2048; pattern `^arn:aws[a-z\-]*:iam::\d{12}:role/?[a-zA-Z_0-9+=,.@\-_/]+$` | The Amazon Resource Name (ARN) of the IAM role that has read permission to the input data location and write permission to the output data location in Amazon S3. |
| `StoppingCondition` | [MonitoringStoppingCondition](shapes-6.md#monitoringstoppingcondition) |  |  |

Errors: [`ResourceNotFound`](shapes-8.md#resourcenotfound)

### `DescribeModelPackage`

- Returns a description of the specified model package, which is used to create SageMaker models or list them on Amazon Web Services Marketplace.<br>Important:<br>If you provided a KMS Key ID when you created your model package, you will see the [KMS Decrypt](https://docs.aws.amazon.com/kms/latest/APIReference/API_Decrypt.html) API call in your CloudTrail logs when you use this API. To call this operation without requiring `kms:Decrypt` permission on the customer-managed key, set `IncludedData` to `MetadataOnly`; the response is returned with the embedded `ModelCard.ModelCardContent` field sanitized.<br>To create models in SageMaker, buyers can subscribe to model packages listed on Amazon Web Services Marketplace.
- HTTP: `POST /` with `X-Amz-Target: SageMaker.DescribeModelPackage`
- CLI: `aws sagemaker describe-model-package`
- boto3: `describe_model_package` (client `sagemaker`)
- IAM actions: `sagemaker:DescribeModelPackage`
- Also named in the description (not mapped to this operation by the Service Authorization Reference): `kms:Decrypt`

Request (`DescribeModelPackageInput`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `ModelPackageName` | string | yes | length 1..176; pattern `^(arn:aws[a-z\-]*:sagemaker:[a-z0-9\-]*:[0-9]{12}:[a-z\-]*\/)?([a-zA-Z0-9]([a-zA-Z0-9-]){0,62})(?<!-)(\/[0-9]{1,9})?$` | The name or Amazon Resource Name (ARN) of the model package to describe.<br>When you specify a name, the name must have 1 to 63 characters. Valid characters are a-z, A-Z, 0-9, and - (hyphen). |
| `IncludedData` | [IncludedData](shapes-4.md#includeddata) | no |  | Specifies the level of model package data to include in the response. Use this parameter to call `DescribeModelPackage` on a model package that has an associated model card without requiring `kms:Decrypt` permission on the customer-managed KMS key associated with the embedded model card.<br>- `AllData`: Returns the full model package response, including the unredacted `ModelCard.ModelCardContent`. This option requires `kms:Decrypt` permission on the customer-managed key, if one is associated with the embedded model card. This is the default.<br>- `MetadataOnly`: Returns the full model package response, but with the embedded `ModelCard.ModelCardContent` sanitized to include only a small set of unencrypted metadata fields. This option does not require `kms:Decrypt` permission. All other top-level response fields, including `InferenceSpecification`, `ModelMetrics`, `DriftCheckBaselines`, and `SecurityConfig`, are returned unchanged. For the list of fields preserved within `ModelCardContent`, see [ModelCard](https://docs.aws.amazon.com/sagemaker/latest/APIReference/API_DescribeModelPackage.html#sagemaker-DescribeModelPackage-response-ModelCard).<br>If you don't specify a value, SageMaker returns `AllData`. |

Response (`DescribeModelPackageOutput`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `ModelPackageName` | string | length 1..63; pattern `^[a-zA-Z0-9](-*[a-zA-Z0-9]){0,62}$` | The name of the model package being described. |
| `ModelPackageGroupName` | string | length 1..63; pattern `^[a-zA-Z0-9](-*[a-zA-Z0-9]){0,62}$` | If the model is a versioned model, the name of the model group that the versioned model belongs to. |
| `ModelPackageVersion` | integer | range 1.. | The version of the model package. |
| `ModelPackageRegistrationType` | [ModelPackageRegistrationType](shapes-6.md#modelpackageregistrationtype) |  | The package registration type of the model package output. |
| `ModelPackageArn` | string | length 1..2048; pattern `^arn:aws[a-z\-]*:sagemaker:[a-z0-9\-]{9,16}:[0-9]{12}:model-package/[\S]{1,2048}$` | The Amazon Resource Name (ARN) of the model package. |
| `ModelPackageDescription` | string | length 0..1024; pattern `^[\p{L}\p{M}\p{Z}\p{S}\p{N}\p{P}]*$` | A brief summary of the model package. |
| `CreationTime` | timestamp |  | A timestamp specifying when the model package was created. |
| `InferenceSpecification` | [InferenceSpecification](shapes-11.md#inferencespecification) |  | Details about inference jobs that you can run with models based on this model package. |
| `SourceAlgorithmSpecification` | [SourceAlgorithmSpecification](shapes-9.md#sourcealgorithmspecification) |  | Details about the algorithm that was used to create the model package. |
| `ValidationSpecification` | [ModelPackageValidationSpecification](shapes-11.md#modelpackagevalidationspecification) |  | Configurations for one or more transform jobs that SageMaker runs to test the model package. |
| `ModelPackageStatus` | [ModelPackageStatus](shapes-6.md#modelpackagestatus) |  | The current status of the model package. |
| `ModelPackageStatusDetails` | [ModelPackageStatusDetails](shapes-6.md#modelpackagestatusdetails) |  | Details about the current status of the model package. |
| `CertifyForMarketplace` | boolean |  | Whether the model package is certified for listing on Amazon Web Services Marketplace. |
| `ModelApprovalStatus` | [ModelApprovalStatus](shapes-6.md#modelapprovalstatus) |  | The approval status of the model package. |
| `CreatedBy` | [UserContext](shapes-11.md#usercontext) |  |  |
| `MetadataProperties` | [MetadataProperties](shapes-5.md#metadataproperties) |  |  |
| `ModelMetrics` | [ModelMetrics](shapes-6.md#modelmetrics) |  | Metrics for the model. |
| `LastModifiedTime` | timestamp |  | The last time that the model package was modified. |
| `LastModifiedBy` | [UserContext](shapes-11.md#usercontext) |  |  |
| `ApprovalDescription` | string | length 0..1024; pattern `.*` | A description provided for the model approval. |
| `Domain` | string |  | The machine learning domain of the model package you specified. Common machine learning domains include computer vision and natural language processing. |
| `Task` | string |  | The machine learning task you specified that your model package accomplishes. Common machine learning tasks include object detection and image classification. |
| `SamplePayloadUrl` | string |  | The Amazon Simple Storage Service (Amazon S3) path where the sample payload are stored. This path points to a single gzip compressed tar archive (.tar.gz suffix). |
| `CustomerMetadataProperties` | map<string, string> | length 1..50 | The metadata properties associated with the model package versions. |
| `DriftCheckBaselines` | [DriftCheckBaselines](shapes-6.md#driftcheckbaselines) |  | Represents the drift check baselines that can be used when the model monitor is set using the model package. For more information, see the topic on [Drift Detection against Previous Baselines in SageMaker Pipelines](https://docs.aws.amazon.com/sagemaker/latest/dg/pipelines-quality-clarify-baseline-lifecycle.html#pipelines-quality-clarify-baseline-drift-detection) in the Amazon SageMaker Developer Guide. |
| `AdditionalInferenceSpecifications` | list<[AdditionalInferenceSpecificationDefinition](shapes-11.md#additionalinferencespecificationdefinition)> | length 1..15 | An array of additional Inference Specification objects. Each additional Inference Specification specifies artifacts based on this model package that can be used on inference endpoints. Generally used with SageMaker Neo to store the compiled artifacts. |
| `SkipModelValidation` | [SkipModelValidation](shapes-9.md#skipmodelvalidation) |  | Indicates if you want to skip model validation. |
| `SourceUri` | string | length 0..1024; pattern `^[\p{L}\p{M}\p{Z}\p{N}\p{P}]{0,1024}$` | The URI of the source for the model package. |
| `SecurityConfig` | [ModelPackageSecurityConfig](shapes-6.md#modelpackagesecurityconfig) |  | The KMS Key ID (`KMSKeyId`) used for encryption of model package information. |
| `ModelCard` | [ModelPackageModelCard](shapes-6.md#modelpackagemodelcard) |  | The model card associated with the model package. Since `ModelPackageModelCard` is tied to a model package, it is a specific usage of a model card and its schema is simplified compared to the schema of `ModelCard`. The `ModelPackageModelCard` schema does not include `model_package_details`, and `model_overview` is composed of the `model_creator` and `model_artifact` properties. For more information about the model package model card schema, see [Model package model card schema](https://docs.aws.amazon.com/sagemaker/latest/dg/model-registry-details.html#model-card-schema). For more information about the model card associated with the model package, see [View the Details of a Model Version](https://docs.aws.amazon.com/sagemaker/latest/dg/model-registry-details.html).<br>When you set `IncludedData` to `MetadataOnly` in the request, `ModelCardStatus` is preserved and `ModelCardContent` is sanitized to include only the following JSON paths, when present in the model card:<br>- `model_overview.model_id`<br>- `model_overview.model_name`<br>- `intended_uses.risk_rating`<br>- `model_package_details.model_package_group_name`<br>- `model_package_details.model_package_arn`<br>Because the `ModelPackageModelCard` schema does not include `model_package_details` and limits `model_overview` to `model_creator` and `model_artifact`, the sanitized `ModelCardContent` for a model package typically contains only `intended_uses.risk_rating` if it was provided when the model card was created. To retrieve the complete `ModelCardContent`, set `IncludedData` to `AllData` or omit the parameter. |
| `ModelLifeCycle` | [ModelLifeCycle](shapes-6.md#modellifecycle) |  | A structure describing the current state of the model in its life cycle. |
| `ManagedStorageType` | [ManagedStorageType](shapes-5.md#managedstoragetype) |  | The storage type of the model package. |

### `DescribeModelPackageGroup`

- Gets a description for the specified model group.
- HTTP: `POST /` with `X-Amz-Target: SageMaker.DescribeModelPackageGroup`
- CLI: `aws sagemaker describe-model-package-group`
- boto3: `describe_model_package_group` (client `sagemaker`)
- IAM actions: `sagemaker:DescribeModelPackageGroup`

Request (`DescribeModelPackageGroupInput`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `ModelPackageGroupName` | string | yes | length 1..170; pattern `^(arn:aws[a-z\-]*:sagemaker:[a-z0-9\-]*:[0-9]{12}:[a-z\-]*\/)?([a-zA-Z0-9]([a-zA-Z0-9-]){0,62})(?<!-)$` | The name of the model group to describe. |

Response (`DescribeModelPackageGroupOutput`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `ModelPackageGroupName` | string | length 1..63; pattern `^[a-zA-Z0-9](-*[a-zA-Z0-9]){0,62}$` | The name of the model group. |
| `ModelPackageGroupArn` | string | length 1..2048; pattern `^arn:aws[a-z\-]*:sagemaker:[a-z0-9\-]{9,16}:[0-9]{12}:model-package-group/[\S]{1,2048}$` | The Amazon Resource Name (ARN) of the model group. |
| `ModelPackageGroupDescription` | string | length 0..1024; pattern `^[\p{L}\p{M}\p{Z}\p{S}\p{N}\p{P}]*$` | A description of the model group. |
| `CreationTime` | timestamp |  | The time that the model group was created. |
| `CreatedBy` | [UserContext](shapes-11.md#usercontext) |  |  |
| `ModelPackageGroupStatus` | [ModelPackageGroupStatus](shapes-6.md#modelpackagegroupstatus) |  | The status of the model group. |
| `ManagedConfiguration` | [ManagedConfiguration](shapes-5.md#managedconfiguration) |  | The managed configuration of the model package group. |

### `DescribeModelQualityJobDefinition`

- Returns a description of a model quality job definition.
- HTTP: `POST /` with `X-Amz-Target: SageMaker.DescribeModelQualityJobDefinition`
- CLI: `aws sagemaker describe-model-quality-job-definition`
- boto3: `describe_model_quality_job_definition` (client `sagemaker`)
- IAM actions: `sagemaker:DescribeModelQualityJobDefinition`

Request (`DescribeModelQualityJobDefinitionRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `JobDefinitionName` | string | yes | length 1..63; pattern `^[a-zA-Z0-9](-*[a-zA-Z0-9]){0,62}$` | The name of the model quality job. The name must be unique within an Amazon Web Services Region in the Amazon Web Services account. |

Response (`DescribeModelQualityJobDefinitionResponse`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `JobDefinitionArn` | string | length 0..256; pattern `.*` | The Amazon Resource Name (ARN) of the model quality job. |
| `JobDefinitionName` | string | length 1..63; pattern `^[a-zA-Z0-9](-*[a-zA-Z0-9]){0,62}$` | The name of the quality job definition. The name must be unique within an Amazon Web Services Region in the Amazon Web Services account. |
| `CreationTime` | timestamp |  | The time at which the model quality job was created. |
| `ModelQualityBaselineConfig` | [ModelQualityBaselineConfig](shapes-6.md#modelqualitybaselineconfig) |  | The baseline configuration for a model quality job. |
| `ModelQualityAppSpecification` | [ModelQualityAppSpecification](shapes-6.md#modelqualityappspecification) |  | Configures the model quality job to run a specified Docker container image. |
| `ModelQualityJobInput` | [ModelQualityJobInput](shapes-7.md#modelqualityjobinput) |  | Inputs for the model quality job. |
| `ModelQualityJobOutputConfig` | [MonitoringOutputConfig](shapes-7.md#monitoringoutputconfig) |  |  |
| `JobResources` | [MonitoringResources](shapes-7.md#monitoringresources) |  |  |
| `NetworkConfig` | [MonitoringNetworkConfig](shapes-12.md#monitoringnetworkconfig) |  | Networking options for a model quality job. |
| `RoleArn` | string | length 20..2048; pattern `^arn:aws[a-z\-]*:iam::\d{12}:role/?[a-zA-Z_0-9+=,.@\-_/]+$` | The Amazon Resource Name (ARN) of an IAM role that Amazon SageMaker AI can assume to perform tasks on your behalf. |
| `StoppingCondition` | [MonitoringStoppingCondition](shapes-6.md#monitoringstoppingcondition) |  |  |

Errors: [`ResourceNotFound`](shapes-8.md#resourcenotfound)

### `DescribeMonitoringSchedule`

- Describes the schedule for a monitoring job.
- HTTP: `POST /` with `X-Amz-Target: SageMaker.DescribeMonitoringSchedule`
- CLI: `aws sagemaker describe-monitoring-schedule`
- boto3: `describe_monitoring_schedule` (client `sagemaker`)
- IAM actions: `sagemaker:DescribeMonitoringSchedule`

Request (`DescribeMonitoringScheduleRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `MonitoringScheduleName` | string | yes | length 1..63; pattern `^[a-zA-Z0-9](-*[a-zA-Z0-9]){0,62}$` | Name of a previously created monitoring schedule. |

Response (`DescribeMonitoringScheduleResponse`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `MonitoringScheduleArn` | string | length 0..256; pattern `.*` | The Amazon Resource Name (ARN) of the monitoring schedule. |
| `MonitoringScheduleName` | string | length 1..63; pattern `^[a-zA-Z0-9](-*[a-zA-Z0-9]){0,62}$` | Name of the monitoring schedule. |
| `MonitoringScheduleStatus` | [ScheduleStatus](shapes-9.md#schedulestatus) |  | The status of an monitoring job. |
| `MonitoringType` | [MonitoringType](shapes-6.md#monitoringtype) |  | The type of the monitoring job that this schedule runs. This is one of the following values.<br>- `DATA_QUALITY` - The schedule is for a data quality monitoring job.<br>- `MODEL_QUALITY` - The schedule is for a model quality monitoring job.<br>- `MODEL_BIAS` - The schedule is for a bias monitoring job.<br>- `MODEL_EXPLAINABILITY` - The schedule is for an explainability monitoring job. |
| `FailureReason` | string | length 0..1024 | A string, up to one KB in size, that contains the reason a monitoring job failed, if it failed. |
| `CreationTime` | timestamp |  | The time at which the monitoring job was created. |
| `LastModifiedTime` | timestamp |  | The time at which the monitoring job was last modified. |
| `MonitoringScheduleConfig` | [MonitoringScheduleConfig](shapes-12.md#monitoringscheduleconfig) |  | The configuration object that specifies the monitoring schedule and defines the monitoring job. |
| `EndpointName` | string | length 0..63; pattern `^[a-zA-Z0-9](-*[a-zA-Z0-9]){0,62}$` | The name of the endpoint for the monitoring job. |
| `LastMonitoringExecutionSummary` | [MonitoringExecutionSummary](shapes-6.md#monitoringexecutionsummary) |  | Describes metadata on the last execution to run, if there was one. |

Errors: [`ResourceNotFound`](shapes-8.md#resourcenotfound)

### `DescribeNotebookInstance`

- Returns information about a notebook instance.
- HTTP: `POST /` with `X-Amz-Target: SageMaker.DescribeNotebookInstance`
- CLI: `aws sagemaker describe-notebook-instance`
- boto3: `describe_notebook_instance` (client `sagemaker`)
- IAM actions: `sagemaker:DescribeNotebookInstance`

Request (`DescribeNotebookInstanceInput`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `NotebookInstanceName` | string | yes | length 0..63; pattern `^[a-zA-Z0-9](-*[a-zA-Z0-9])*$` | The name of the notebook instance that you want information about. |

Response (`DescribeNotebookInstanceOutput`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `NotebookInstanceArn` | string | length 0..256 | The Amazon Resource Name (ARN) of the notebook instance. |
| `NotebookInstanceName` | string | length 0..63; pattern `^[a-zA-Z0-9](-*[a-zA-Z0-9])*$` | The name of the SageMaker AI notebook instance. |
| `NotebookInstanceStatus` | [NotebookInstanceStatus](shapes-7.md#notebookinstancestatus) |  | The status of the notebook instance. |
| `FailureReason` | string | length 0..1024 | If status is `Failed`, the reason it failed. |
| `Url` | string |  | The URL that you use to connect to the Jupyter notebook that is running in your notebook instance. |
| `InstanceType` | [InstanceType](shapes-5.md#instancetype) |  | The type of ML compute instance running on the notebook instance. |
| `IpAddressType` | [IPAddressType](shapes-4.md#ipaddresstype) |  | The IP address type configured for the notebook instance. Returns `ipv4` for IPv4-only connectivity or `dualstack` for both IPv4 and IPv6 connectivity. |
| `SubnetId` | string | length 0..32; pattern `^[-0-9a-zA-Z]+$` | The ID of the VPC subnet. |
| `SecurityGroups` | list<string> | length 0..5 | The IDs of the VPC security groups. |
| `RoleArn` | string | length 20..2048; pattern `^arn:aws[a-z\-]*:iam::\d{12}:role/?[a-zA-Z_0-9+=,.@\-_/]+$` | The Amazon Resource Name (ARN) of the IAM role associated with the instance. |
| `KmsKeyId` | string | length 0..2048; pattern `^[a-zA-Z0-9:/_-]*$` | The Amazon Web Services KMS key ID SageMaker AI uses to encrypt data when storing it on the ML storage volume attached to the instance. |
| `NetworkInterfaceId` | string |  | The network interface IDs that SageMaker AI created at the time of creating the instance. |
| `LastModifiedTime` | timestamp |  | A timestamp. Use this parameter to retrieve the time when the notebook instance was last modified. |
| `CreationTime` | timestamp |  | A timestamp. Use this parameter to return the time when the notebook instance was created |
| `NotebookInstanceLifecycleConfigName` | string | length 0..63; pattern `^[a-zA-Z0-9](-*[a-zA-Z0-9])*$` | Returns the name of a notebook instance lifecycle configuration.<br>For information about notebook instance lifestyle configurations, see [Step 2.1: (Optional) Customize a Notebook Instance](https://docs.aws.amazon.com/sagemaker/latest/dg/notebook-lifecycle-config.html) |
| `DirectInternetAccess` | [DirectInternetAccess](shapes-3.md#directinternetaccess) |  | Describes whether SageMaker AI provides internet access to the notebook instance. If this value is set to Disabled, the notebook instance does not have internet access, and cannot connect to SageMaker AI training and endpoint services.<br>For more information, see [Notebook Instances Are Internet-Enabled by Default](https://docs.aws.amazon.com/sagemaker/latest/dg/appendix-additional-considerations.html#appendix-notebook-and-internet-access). |
| `VolumeSizeInGB` | integer | range 5..16384 | The size, in GB, of the ML storage volume attached to the notebook instance. |
| `AcceleratorTypes` | list<[NotebookInstanceAcceleratorType](shapes-7.md#notebookinstanceacceleratortype)> |  | This parameter is no longer supported. Elastic Inference (EI) is no longer available.<br>This parameter was used to specify a list of the EI instance types associated with this notebook instance. |
| `DefaultCodeRepository` | string | length 1..1024; pattern `^https://([^/]+)/?(.*)$\|^[a-zA-Z0-9](-*[a-zA-Z0-9])*$` | The Git repository associated with the notebook instance as its default code repository. This can be either the name of a Git repository stored as a resource in your account, or the URL of a Git repository in [Amazon Web Services CodeCommit](https://docs.aws.amazon.com/codecommit/latest/userguide/welcome.html) or in any other Git repository. When you open a notebook instance, it opens in the directory that contains this repository. For more information, see [Associating Git Repositories with SageMaker AI Notebook Instances](https://docs.aws.amazon.com/sagemaker/latest/dg/nbi-git-repo.html). |
| `AdditionalCodeRepositories` | list<string> | length 0..3 | An array of up to three Git repositories associated with the notebook instance. These can be either the names of Git repositories stored as resources in your account, or the URL of Git repositories in [Amazon Web Services CodeCommit](https://docs.aws.amazon.com/codecommit/latest/userguide/welcome.html) or in any other Git repository. These repositories are cloned at the same level as the default repository of your notebook instance. For more information, see [Associating Git Repositories with SageMaker AI Notebook Instances](https://docs.aws.amazon.com/sagemaker/latest/dg/nbi-git-repo.html). |
| `RootAccess` | [RootAccess](shapes-9.md#rootaccess) |  | Whether root access is enabled or disabled for users of the notebook instance.<br>Note:<br>Lifecycle configurations need root access to be able to set up a notebook instance. Because of this, lifecycle configurations associated with a notebook instance always run with root access even if you disable root access for users. |
| `PlatformIdentifier` | string | length 0..20; pattern `^(notebook-al1-v1\|notebook-al2-v1\|notebook-al2-v2\|notebook-al2-v3\|notebook-al2023-v1\|notebook-al2023-v2)$` | The platform identifier of the notebook instance runtime environment. |
| `InstanceMetadataServiceConfiguration` | [InstanceMetadataServiceConfiguration](shapes-5.md#instancemetadataserviceconfiguration) |  | Information on the IMDS configuration of the notebook instance |

### `DescribeNotebookInstanceLifecycleConfig`

- Returns a description of a notebook instance lifecycle configuration.<br>For information about notebook instance lifestyle configurations, see [Step 2.1: (Optional) Customize a Notebook Instance](https://docs.aws.amazon.com/sagemaker/latest/dg/notebook-lifecycle-config.html).
- HTTP: `POST /` with `X-Amz-Target: SageMaker.DescribeNotebookInstanceLifecycleConfig`
- CLI: `aws sagemaker describe-notebook-instance-lifecycle-config`
- boto3: `describe_notebook_instance_lifecycle_config` (client `sagemaker`)
- IAM actions: `sagemaker:DescribeNotebookInstanceLifecycleConfig`

Request (`DescribeNotebookInstanceLifecycleConfigInput`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `NotebookInstanceLifecycleConfigName` | string | yes | length 0..63; pattern `^[a-zA-Z0-9](-*[a-zA-Z0-9])*$` | The name of the lifecycle configuration to describe. |

Response (`DescribeNotebookInstanceLifecycleConfigOutput`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `NotebookInstanceLifecycleConfigArn` | string | length 0..256 | The Amazon Resource Name (ARN) of the lifecycle configuration. |
| `NotebookInstanceLifecycleConfigName` | string | length 0..63; pattern `^[a-zA-Z0-9](-*[a-zA-Z0-9])*$` | The name of the lifecycle configuration. |
| `OnCreate` | list<[NotebookInstanceLifecycleHook](shapes-7.md#notebookinstancelifecyclehook)> | length 0..1 | The shell script that runs only once, when you create a notebook instance. |
| `OnStart` | list<[NotebookInstanceLifecycleHook](shapes-7.md#notebookinstancelifecyclehook)> | length 0..1 | The shell script that runs every time you start a notebook instance, including when you create the notebook instance. |
| `LastModifiedTime` | timestamp |  | A timestamp that tells when the lifecycle configuration was last modified. |
| `CreationTime` | timestamp |  | A timestamp that tells when the lifecycle configuration was created. |

### `DescribeOptimizationJob`

- Provides the properties of the specified optimization job.
- HTTP: `POST /` with `X-Amz-Target: SageMaker.DescribeOptimizationJob`
- CLI: `aws sagemaker describe-optimization-job`
- boto3: `describe_optimization_job` (client `sagemaker`)
- IAM actions: `sagemaker:DescribeOptimizationJob`

Request (`DescribeOptimizationJobRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `OptimizationJobName` | string | yes | length 1..63; pattern `^[a-zA-Z0-9](-*[a-zA-Z0-9]){0,62}$` | The name that you assigned to the optimization job. |

Response (`DescribeOptimizationJobResponse`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `OptimizationJobArn` | string | length 0..256; pattern `^arn:aws[a-z\-]*:sagemaker:[a-z0-9\-]*:[0-9]{12}:optimization-job/` | The Amazon Resource Name (ARN) of the optimization job. |
| `OptimizationJobStatus` | [OptimizationJobStatus](shapes-7.md#optimizationjobstatus) |  | The current status of the optimization job. |
| `OptimizationStartTime` | timestamp |  | The time when the optimization job started. |
| `OptimizationEndTime` | timestamp |  | The time when the optimization job finished processing. |
| `CreationTime` | timestamp |  | The time when you created the optimization job. |
| `LastModifiedTime` | timestamp |  | The time when the optimization job was last updated. |
| `FailureReason` | string | length 0..1024 | If the optimization job status is `FAILED`, the reason for the failure. |
| `OptimizationJobName` | string | length 1..63; pattern `^[a-zA-Z0-9](-*[a-zA-Z0-9]){0,62}$` | The name that you assigned to the optimization job. |
| `ModelSource` | [OptimizationJobModelSource](shapes-7.md#optimizationjobmodelsource) |  | The location of the source model to optimize with an optimization job. |
| `OptimizationEnvironment` | map<string, string> | length 0..25 | The environment variables to set in the model container. |
| `DeploymentInstanceType` | [OptimizationJobDeploymentInstanceType](shapes-7.md#optimizationjobdeploymentinstancetype) |  | The type of instance that hosts the optimized model that you create with the optimization job. |
| `MaxInstanceCount` | integer | range 1.. | The maximum number of instances to use for the optimization job. |
| `OptimizationConfigs` | list<[OptimizationConfig](shapes-7.md#optimizationconfig)> | length 0..10 | Settings for each of the optimization techniques that the job applies. |
| `OutputConfig` | [OptimizationJobOutputConfig](shapes-7.md#optimizationjoboutputconfig) |  | Details for where to store the optimized model that you create with the optimization job. |
| `OptimizationOutput` | [OptimizationOutput](shapes-7.md#optimizationoutput) |  | Output values produced by an optimization job. |
| `RoleArn` | string | length 20..2048; pattern `^arn:aws[a-z\-]*:iam::\d{12}:role/?[a-zA-Z_0-9+=,.@\-_/]+$` | The ARN of the IAM role that you assigned to the optimization job. |
| `StoppingCondition` | [StoppingCondition](shapes-10.md#stoppingcondition) |  |  |
| `VpcConfig` | [OptimizationVpcConfig](shapes-7.md#optimizationvpcconfig) |  | A VPC in Amazon VPC that your optimized model has access to. |
| `TrainingPlanArns` | list<string> | length 0..1 | The Amazon Resource Name (ARN) of the training plan associated with this optimization job. This field appears only when you specified a training plan when you created the job. Optimization jobs that use on-demand capacity don't return this field. |

Errors: [`ResourceNotFound`](shapes-8.md#resourcenotfound)

### `DescribePartnerApp`

- Gets information about a SageMaker Partner AI App.
- HTTP: `POST /` with `X-Amz-Target: SageMaker.DescribePartnerApp`
- CLI: `aws sagemaker describe-partner-app`
- boto3: `describe_partner_app` (client `sagemaker`)
- IAM actions: `sagemaker:DescribePartnerApp`

Request (`DescribePartnerAppRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Arn` | string | yes | length 1..128; pattern `^arn:aws[a-z\-]*:sagemaker:[a-z0-9\-]*:[0-9]{12}:partner-app\/app-[A-Z0-9]{12}$` | The ARN of the SageMaker Partner AI App to describe. |
| `IncludeAvailableUpgrade` | boolean | no |  | When set to `TRUE`, the response includes available upgrade information for the SageMaker Partner AI App. Default is `FALSE`. |

Response (`DescribePartnerAppResponse`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `Arn` | string | length 1..128; pattern `^arn:aws[a-z\-]*:sagemaker:[a-z0-9\-]*:[0-9]{12}:partner-app\/app-[A-Z0-9]{12}$` | The ARN of the SageMaker Partner AI App that was described. |
| `Name` | string | length 1..256; pattern `^[a-zA-Z0-9]+$` | The name of the SageMaker Partner AI App. |
| `Type` | [PartnerAppType](shapes-7.md#partnerapptype) |  | The type of SageMaker Partner AI App. Must be one of the following: `lakera-guard`, `comet`, `deepchecks-llm-evaluation`, or `fiddler`. |
| `Status` | [PartnerAppStatus](shapes-7.md#partnerappstatus) |  | The status of the SageMaker Partner AI App.<br>- Creating: SageMaker AI is creating the partner AI app. The partner AI app is not available during creation.<br>- Updating: SageMaker AI is updating the partner AI app. The partner AI app is not available when updating.<br>- Deleting: SageMaker AI is deleting the partner AI app. The partner AI app is not available during deletion.<br>- Available: The partner AI app is provisioned and accessible.<br>- Failed: The partner AI app is in a failed state and isn't available. SageMaker AI is investigating the issue. For further guidance, contact Amazon Web Services Support.<br>- UpdateFailed: The partner AI app couldn't be updated but is available.<br>- Deleted: The partner AI app is permanently deleted and not available. |
| `CreationTime` | timestamp |  | The time that the SageMaker Partner AI App was created. |
| `LastModifiedTime` | timestamp |  | The time that the SageMaker Partner AI App was last modified. |
| `ExecutionRoleArn` | string | length 20..2048; pattern `^arn:aws[a-z\-]*:iam::\d{12}:role/?[a-zA-Z_0-9+=,.@\-_/]+$` | The ARN of the IAM role associated with the SageMaker Partner AI App. |
| `KmsKeyId` | string | length 0..2048; pattern `^[a-zA-Z0-9:/_-]*$` | The Amazon Web Services KMS customer managed key used to encrypt the data at rest associated with SageMaker Partner AI Apps. |
| `BaseUrl` | string | length 0..2048 | The URL of the SageMaker Partner AI App that the Application SDK uses to support in-app calls for the user. |
| `MaintenanceConfig` | [PartnerAppMaintenanceConfig](shapes-7.md#partnerappmaintenanceconfig) |  | Maintenance configuration settings for the SageMaker Partner AI App. |
| `Tier` | string | length 0..64; pattern `^(?!\s*$).+$` | The instance type and size of the cluster attached to the SageMaker Partner AI App. |
| `Version` | string | length 0..64; pattern `^(?!\s*$).+$` | The version of the SageMaker Partner AI App. |
| `ApplicationConfig` | [PartnerAppConfig](shapes-9.md#partnerappconfig) |  | Configuration settings for the SageMaker Partner AI App. |
| `AuthType` | [PartnerAppAuthType](shapes-7.md#partnerappauthtype) |  | The authorization type that users use to access the SageMaker Partner AI App. Valid values:<br>- `IAM`: Users access the SageMaker Partner AI App with their Amazon Web Services IAM identity.<br>- `IDC`: Users access the SageMaker Partner AI App with their Amazon Web Services IAM Identity Center identity. |
| `EnableIamSessionBasedIdentity` | boolean |  | When set to `TRUE`, the SageMaker Partner AI App sets the Amazon Web Services IAM session name or the authenticated IAM user as the identity of the SageMaker Partner AI App user. |
| `Error` | [ErrorInfo](shapes-3.md#errorinfo) |  | This is an error field object that contains the error code and the reason for an operation failure. |
| `EnableAutoMinorVersionUpgrade` | boolean |  | Indicates whether the SageMaker Partner AI App is configured for automatic minor version upgrades during scheduled maintenance windows. |
| `CurrentVersionEolDate` | timestamp |  | The end-of-life date for the current version of the SageMaker Partner AI App. |
| `AvailableUpgrade` | [AvailableUpgrade](shapes-2.md#availableupgrade) |  | A map of available minor version upgrades for the SageMaker Partner AI App. The key is the semantic version number, and the value is a list of release notes for that version. A null value indicates no upgrades are available. |
| `IdcConfig` | [IdcConfigOutput](shapes-4.md#idcconfigoutput) |  | Contains the Amazon Web Services IAM Identity Center configuration for the SageMaker Partner AI App, including the Identity Center instance and the Identity Center application that SageMaker creates for the app. The service returns this field for apps that use `IDC` authorization. |

Errors: [`ResourceNotFound`](shapes-8.md#resourcenotfound)

### `DescribePipeline`

- Describes the details of a pipeline.
- HTTP: `POST /` with `X-Amz-Target: SageMaker.DescribePipeline`
- CLI: `aws sagemaker describe-pipeline`
- boto3: `describe_pipeline` (client `sagemaker`)
- IAM actions: `sagemaker:DescribePipeline`

Request (`DescribePipelineRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `PipelineName` | string | yes | length 1..2048; pattern `^(arn:aws[a-z\-]*:sagemaker:[a-z0-9\-]*:([0-9]{12}\|aws):pipeline/.*)?([a-zA-Z0-9](-*[a-zA-Z0-9]){0,255})$` | The name or Amazon Resource Name (ARN) of the pipeline to describe. |
| `PipelineVersionId` | long | no | range 1.. | The ID of the pipeline version to describe. You can't specify this with `PipelineVersionAlias`. |
| `PipelineVersionAlias` | string | no | length 1..128; pattern `^[a-zA-Z0-9._\-]{1,128}$` | The alias of the pipeline version to describe. You can't specify this with `PipelineVersionId`. If no version of the pipeline has this alias, the request fails with a `ResourceNotFound` error. If you specify neither, SageMaker describes the latest version of the pipeline. |

Response (`DescribePipelineResponse`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `PipelineArn` | string | length 0..2048; pattern `^arn:aws[a-z\-]*:sagemaker:[a-z0-9\-]*:([0-9]{12}\|aws):pipeline/` | The Amazon Resource Name (ARN) of the pipeline. |
| `PipelineName` | string | length 1..256; pattern `^[a-zA-Z0-9](-*[a-zA-Z0-9]){0,255}$` | The name of the pipeline. |
| `PipelineDisplayName` | string | length 1..256; pattern `^[a-zA-Z0-9](-*[a-zA-Z0-9]){0,255}$` | The display name of the pipeline. |
| `PipelineDefinition` | string | length 1..1048576; pattern `(?:[ \r\n\t].*)*$` | The JSON pipeline definition. |
| `PipelineDescription` | string | length 0..3072; pattern `.*` | The description of the pipeline. |
| `RoleArn` | string | length 20..2048; pattern `^arn:aws[a-z\-]*:iam::\d{12}:role/?[a-zA-Z_0-9+=,.@\-_/]+$` | The Amazon Resource Name (ARN) that the pipeline uses to execute. |
| `PipelineStatus` | [PipelineStatus](shapes-7.md#pipelinestatus) |  | The status of the pipeline execution. |
| `CreationTime` | timestamp |  | The time when the pipeline was created. |
| `LastModifiedTime` | timestamp |  | The time when the pipeline was last modified. |
| `LastRunTime` | timestamp |  | The time when the pipeline was last run. |
| `CreatedBy` | [UserContext](shapes-11.md#usercontext) |  |  |
| `LastModifiedBy` | [UserContext](shapes-11.md#usercontext) |  |  |
| `ParallelismConfiguration` | [ParallelismConfiguration](shapes-7.md#parallelismconfiguration) |  | Lists the parallelism configuration applied to the pipeline. |
| `PipelineVersionDisplayName` | string | length 1..82; pattern `^[a-zA-Z0-9](-*[a-zA-Z0-9]){0,81}$` | The display name of the pipeline version. |
| `PipelineVersionDescription` | string | length 0..3072; pattern `.*` | The description of the pipeline version. |
| `PipelineVersionAliases` | list<string> | length 0..10 | The aliases assigned to the pipeline version. |

Errors: [`ResourceNotFound`](shapes-8.md#resourcenotfound)

### `DescribePipelineDefinitionForExecution`

- Describes the details of an execution's pipeline definition.
- HTTP: `POST /` with `X-Amz-Target: SageMaker.DescribePipelineDefinitionForExecution`
- CLI: `aws sagemaker describe-pipeline-definition-for-execution`
- boto3: `describe_pipeline_definition_for_execution` (client `sagemaker`)
- IAM actions: `sagemaker:DescribePipelineDefinitionForExecution`

Request (`DescribePipelineDefinitionForExecutionRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `PipelineExecutionArn` | string | yes | length 0..2048; pattern `^arn:aws[a-z\-]*:sagemaker:[a-z0-9\-]*:[0-9]{12}:pipeline\/.*\/execution\/.*$` | The Amazon Resource Name (ARN) of the pipeline execution. |

Response (`DescribePipelineDefinitionForExecutionResponse`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `PipelineDefinition` | string | length 1..1048576; pattern `(?:[ \r\n\t].*)*$` | The JSON pipeline definition. |
| `CreationTime` | timestamp |  | The time when the pipeline was created. |

Errors: [`ResourceNotFound`](shapes-8.md#resourcenotfound)

### `DescribePipelineExecution`

- Describes the details of a pipeline execution.
- HTTP: `POST /` with `X-Amz-Target: SageMaker.DescribePipelineExecution`
- CLI: `aws sagemaker describe-pipeline-execution`
- boto3: `describe_pipeline_execution` (client `sagemaker`)
- IAM actions: `sagemaker:DescribePipelineExecution`

Request (`DescribePipelineExecutionRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `PipelineExecutionArn` | string | yes | length 0..2048; pattern `^arn:aws[a-z\-]*:sagemaker:[a-z0-9\-]*:[0-9]{12}:pipeline\/.*\/execution\/.*$` | The Amazon Resource Name (ARN) of the pipeline execution. |

Response (`DescribePipelineExecutionResponse`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `PipelineArn` | string | length 0..2048; pattern `^arn:aws[a-z\-]*:sagemaker:[a-z0-9\-]*:([0-9]{12}\|aws):pipeline/` | The Amazon Resource Name (ARN) of the pipeline. |
| `PipelineExecutionArn` | string | length 0..2048; pattern `^arn:aws[a-z\-]*:sagemaker:[a-z0-9\-]*:[0-9]{12}:pipeline\/.*\/execution\/.*$` | The Amazon Resource Name (ARN) of the pipeline execution. |
| `PipelineExecutionDisplayName` | string | length 1..82; pattern `^[a-zA-Z0-9](-*[a-zA-Z0-9]){0,81}$` | The display name of the pipeline execution. |
| `PipelineExecutionStatus` | [PipelineExecutionStatus](shapes-7.md#pipelineexecutionstatus) |  | The status of the pipeline execution. |
| `PipelineExecutionDescription` | string | length 0..3072; pattern `.*` | The description of the pipeline execution. |
| `PipelineExperimentConfig` | [PipelineExperimentConfig](shapes-7.md#pipelineexperimentconfig) |  |  |
| `FailureReason` | string | length 0..1300; pattern `.*` | If the execution failed, a message describing why. |
| `CreationTime` | timestamp |  | The time when the pipeline execution was created. |
| `LastModifiedTime` | timestamp |  | The time when the pipeline execution was modified last. |
| `CreatedBy` | [UserContext](shapes-11.md#usercontext) |  |  |
| `LastModifiedBy` | [UserContext](shapes-11.md#usercontext) |  |  |
| `ParallelismConfiguration` | [ParallelismConfiguration](shapes-7.md#parallelismconfiguration) |  | The parallelism configuration applied to the pipeline. |
| `SelectiveExecutionConfig` | [SelectiveExecutionConfig](shapes-9.md#selectiveexecutionconfig) |  | The selective execution configuration applied to the pipeline run. |
| `PipelineVersionId` | long | range 1.. | The ID of the pipeline version. |
| `MLflowConfig` | [MLflowConfiguration](shapes-5.md#mlflowconfiguration) |  | The MLflow configuration of the pipeline execution. |
| `PipelineVersionAliases` | list<string> | length 0..10 | The aliases currently assigned to the pipeline version that the execution ran. |
| `RoleArn` | string | length 20..2048; pattern `^arn:aws[a-z\-]*:iam::\d{12}:role/?[a-zA-Z_0-9+=,.@\-_/]+$` | The Amazon Resource Name (ARN) of the IAM role that the execution uses. SageMaker returns this value only for executions of pipelines that Amazon Web Services manages. |

Errors: [`ResourceNotFound`](shapes-8.md#resourcenotfound)

### `DescribeProcessingJob`

- Returns a description of a processing job.
- HTTP: `POST /` with `X-Amz-Target: SageMaker.DescribeProcessingJob`
- CLI: `aws sagemaker describe-processing-job`
- boto3: `describe_processing_job` (client `sagemaker`)
- IAM actions: `sagemaker:DescribeProcessingJob`

Request (`DescribeProcessingJobRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `ProcessingJobName` | string | yes | length 1..63; pattern `^[a-zA-Z0-9](-*[a-zA-Z0-9]){0,62}$` | The name of the processing job. The name must be unique within an Amazon Web Services Region in the Amazon Web Services account. |

Response (`DescribeProcessingJobResponse`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `ProcessingInputs` | list<[ProcessingInput](shapes-8.md#processinginput)> | length 0..10 | The inputs for a processing job. |
| `ProcessingOutputConfig` | [ProcessingOutputConfig](shapes-8.md#processingoutputconfig) |  | Output configuration for the processing job. |
| `ProcessingJobName` | string | length 1..63; pattern `^[a-zA-Z0-9](-*[a-zA-Z0-9]){0,62}$` | The name of the processing job. The name must be unique within an Amazon Web Services Region in the Amazon Web Services account. |
| `ProcessingResources` | [ProcessingResources](shapes-7.md#processingresources) |  | Identifies the resources, ML compute instances, and ML storage volumes to deploy for a processing job. In distributed training, you specify more than one instance. |
| `StoppingCondition` | [ProcessingStoppingCondition](shapes-8.md#processingstoppingcondition) |  | The time limit for how long the processing job is allowed to run. |
| `AppSpecification` | [AppSpecification](shapes-1.md#appspecification) |  | Configures the processing job to run a specified container image. |
| `Environment` | map<string, string> | length 0..100 | The environment variables set in the Docker container. |
| `NetworkConfig` | [NetworkConfig](shapes-12.md#networkconfig) |  | Networking options for a processing job. |
| `RoleArn` | string | length 20..2048; pattern `^arn:aws[a-z\-]*:iam::\d{12}:role/?[a-zA-Z_0-9+=,.@\-_/]+$` | The Amazon Resource Name (ARN) of an IAM role that Amazon SageMaker can assume to perform tasks on your behalf. |
| `ExperimentConfig` | [ExperimentConfig](shapes-4.md#experimentconfig) |  | The configuration information used to create an experiment. |
| `ProcessingJobArn` | string | length 0..256; pattern `^arn:aws[a-z\-]*:sagemaker:[a-z0-9\-]*:[0-9]{12}:processing-job/[a-zA-Z0-9](-*[a-zA-Z0-9]){0,62}$` | The Amazon Resource Name (ARN) of the processing job. |
| `ProcessingJobStatus` | [ProcessingJobStatus](shapes-7.md#processingjobstatus) |  | Provides the status of a processing job. |
| `ExitMessage` | string | length 0..1024; pattern `^[\S\s]*$` | An optional string, up to one KB in size, that contains metadata from the processing container when the processing job exits. |
| `FailureReason` | string | length 0..1024 | A string, up to one KB in size, that contains the reason a processing job failed, if it failed. |
| `ProcessingEndTime` | timestamp |  | The time at which the processing job completed. |
| `ProcessingStartTime` | timestamp |  | The time at which the processing job started. |
| `LastModifiedTime` | timestamp |  | The time at which the processing job was last modified. |
| `CreationTime` | timestamp |  | The time at which the processing job was created. |
| `MonitoringScheduleArn` | string | length 0..256; pattern `.*` | The ARN of a monitoring schedule for an endpoint associated with this processing job. |
| `AutoMLJobArn` | string | length 1..256; pattern `^arn:aws[a-z\-]*:sagemaker:[a-z0-9\-]*:[0-9]{12}:automl-job/` | The ARN of an AutoML job associated with this processing job. |
| `TrainingJobArn` | string | length 0..256; pattern `^arn:aws[a-z\-]*:sagemaker:[a-z0-9\-]*:[0-9]{12}:training-job/[a-zA-Z0-9](-*[a-zA-Z0-9]){0,62}$` | The ARN of a training job associated with this processing job. |

Errors: [`ResourceNotFound`](shapes-8.md#resourcenotfound)

### `DescribeProject`

- Describes the details of a project.
- HTTP: `POST /` with `X-Amz-Target: SageMaker.DescribeProject`
- CLI: `aws sagemaker describe-project`
- boto3: `describe_project` (client `sagemaker`)
- IAM actions: `sagemaker:DescribeProject`

Request (`DescribeProjectInput`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `ProjectName` | string | yes | length 1..32; pattern `^[a-zA-Z0-9](-*[a-zA-Z0-9]){0,31}$` | The name of the project to describe. |

Response (`DescribeProjectOutput`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `ProjectArn` | string | length 1..2048; pattern `^arn:aws[a-z\-]*:sagemaker:[a-z0-9\-]{9,16}:[0-9]{12}:project/[\S]{1,2048}$` | The Amazon Resource Name (ARN) of the project. |
| `ProjectName` | string | length 1..32; pattern `^[a-zA-Z0-9](-*[a-zA-Z0-9]){0,31}$` | The name of the project. |
| `ProjectId` | string | length 1..20; pattern `^[a-zA-Z0-9](-*[a-zA-Z0-9])*$` | The ID of the project. |
| `ProjectDescription` | string | length 0..1024; pattern `^[\p{L}\p{M}\p{Z}\p{S}\p{N}\p{P}]*$` | The description of the project. |
| `ServiceCatalogProvisioningDetails` | [ServiceCatalogProvisioningDetails](shapes-9.md#servicecatalogprovisioningdetails) |  | Information used to provision a service catalog product. For information, see [What is Amazon Web Services Service Catalog](https://docs.aws.amazon.com/servicecatalog/latest/adminguide/introduction.html). |
| `ServiceCatalogProvisionedProductDetails` | [ServiceCatalogProvisionedProductDetails](shapes-9.md#servicecatalogprovisionedproductdetails) |  | Information about a provisioned service catalog product. |
| `ProjectStatus` | [ProjectStatus](shapes-8.md#projectstatus) |  | The status of the project. |
| `TemplateProviderDetails` | list<[TemplateProviderDetail](shapes-10.md#templateproviderdetail)> | length 1..1 | An array of template providers associated with the project. |
| `CreatedBy` | [UserContext](shapes-11.md#usercontext) |  |  |
| `CreationTime` | timestamp |  | The time when the project was created. |
| `LastModifiedTime` | timestamp |  | The timestamp when project was last modified. |
| `LastModifiedBy` | [UserContext](shapes-11.md#usercontext) |  |  |
| `ProjectType` | [ProjectType](shapes-8.md#projecttype) |  | The type of the project. If this value is not returned, the project is a `CLASSIC` project. |
| `ProjectConfigDetails` | [ProjectConfigDetails](shapes-8.md#projectconfigdetails) |  | The configuration of a `STANDARD` project. Returned only for `STANDARD` projects. |

### `DescribeReservedCapacity`

- Retrieves details about a reserved capacity.
- HTTP: `POST /` with `X-Amz-Target: SageMaker.DescribeReservedCapacity`
- CLI: `aws sagemaker describe-reserved-capacity`
- boto3: `describe_reserved_capacity` (client `sagemaker`)
- IAM actions: `sagemaker:DescribeReservedCapacity`

Request (`DescribeReservedCapacityRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `ReservedCapacityArn` | string | yes | length 50..2048; pattern `^arn:aws[a-z\-]*:sagemaker:[a-z0-9\-]*:[0-9]{12}:reserved-capacity/` | ARN of the reserved capacity to describe. |

Response (`DescribeReservedCapacityResponse`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `ReservedCapacityArn` | string | length 50..2048; pattern `^arn:aws[a-z\-]*:sagemaker:[a-z0-9\-]*:[0-9]{12}:reserved-capacity/` | ARN of the reserved capacity. |
| `ReservedCapacityType` | [ReservedCapacityType](shapes-8.md#reservedcapacitytype) |  | The type of reserved capacity. |
| `Status` | [ReservedCapacityStatus](shapes-8.md#reservedcapacitystatus) |  | The current status of the reserved capacity. |
| `AvailabilityZone` | string | length 1..32; pattern `^[a-z]+\-[0-9a-z\-]+$` | The Availability Zone where the reserved capacity is provisioned. |
| `AvailabilityZoneId` | string | pattern `^[a-z]{3}\d-az\d$` | The ID of the Availability Zone where the reserved capacity is provisioned, for example `usw2-az1`. |
| `DurationHours` | long | range 0..87600 | The total duration of the reserved capacity in hours. |
| `DurationMinutes` | long | range 0..59 | The number of minutes for the duration of the reserved capacity. For example, if a reserved capacity starts at 08:55 and ends at 11:30, the minutes field would be 35. |
| `StartTime` | timestamp |  | The timestamp when the reserved capacity becomes active. |
| `EndTime` | timestamp |  | The timestamp when the reserved capacity expires. |
| `InstanceType` | [ReservedCapacityInstanceType](shapes-8.md#reservedcapacityinstancetype) |  | The Amazon EC2 instance type used in the reserved capacity. |
| `TotalInstanceCount` | integer | range 0.. | The total number of instances allocated to this reserved capacity. |
| `AvailableInstanceCount` | integer | range 0.. | The number of instances currently available for use in this reserved capacity. |
| `InUseInstanceCount` | integer | range 0.. | The number of instances currently in use from this reserved capacity. |
| `UltraServerSummary` | [UltraServerSummary](shapes-11.md#ultraserversummary) |  | A summary of the UltraServer associated with this reserved capacity. |

Errors: [`ResourceNotFound`](shapes-8.md#resourcenotfound)

### `DescribeResourceAssociations`

- Returns the resources in your account that are associated with a SageMaker Capacity Reservation and the status of each association. Resources include SageMaker AI HyperPod clusters and SageMaker AI endpoints.
- HTTP: `POST /` with `X-Amz-Target: SageMaker.DescribeResourceAssociations`
- CLI: `aws sagemaker describe-resource-associations`
- boto3: `describe_resource_associations` (client `sagemaker`)
- IAM actions: `sagemaker:DescribeResourceAssociations`
- Paginated: inputToken `NextToken`, outputToken `NextToken`, items `ResourceAssociations`, pageSize `MaxResults`

Request (`DescribeResourceAssociationsRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `SMCapacityReservationArn` | string | yes | length 1..256; pattern `^arn:aws[a-z\-]*:sagemaker:[a-z0-9\-]+:[0-9]{12}:sm-capacity-reservation/smcr-[0-9a-z]{12}$` | The Amazon Resource Name (ARN) of the SageMaker Capacity Reservation. The ARN has the format `arn:aws:sagemaker:region:account-id:sm-capacity-reservation/smcr-id`. |
| `MaxResults` | integer | no | range 1..100 | The maximum number of results to return in the response. If more results are available, the response includes a `NextToken` value. |
| `NextToken` | string | no | length 0..8192; pattern `.*` | If the previous response was truncated, the response includes a `NextToken` value. To retrieve the next set of results, use that token in your next request. |

Response (`DescribeResourceAssociationsResponse`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `SMCapacityReservationArn` | string | length 1..256; pattern `^arn:aws[a-z\-]*:sagemaker:[a-z0-9\-]+:[0-9]{12}:sm-capacity-reservation/smcr-[0-9a-z]{12}$` | The Amazon Resource Name (ARN) of the SageMaker Capacity Reservation. |
| `SMCapacityReservationId` | string | pattern `^smcr-[0-9a-z]{12}$` | The ID of the SageMaker Capacity Reservation. The ID is the last part of the ARN and starts with `smcr-`. |
| `ResourceAssociations` | list<[CapacityReservationResourceAssociation](shapes-2.md#capacityreservationresourceassociation)> |  | The associations between resources in your account and the SageMaker Capacity Reservation. The list is empty when your account has no associations with the reservation. |
| `NextToken` | string | length 0..8192; pattern `.*` | If the response is truncated, SageMaker AI returns this token. To retrieve the next set of results, use this token in your next request. |

Errors: [`ResourceNotFound`](shapes-8.md#resourcenotfound)

### `DescribeSpace`

- Describes the space.
- HTTP: `POST /` with `X-Amz-Target: SageMaker.DescribeSpace`
- CLI: `aws sagemaker describe-space`
- boto3: `describe_space` (client `sagemaker`)
- IAM actions: `sagemaker:DescribeSpace`

Request (`DescribeSpaceRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `DomainId` | string | yes | length 0..63; pattern `^d-(-*[a-z0-9]){1,61}$` | The ID of the associated domain. |
| `SpaceName` | string | yes | length 0..63; pattern `^[a-zA-Z0-9](-*[a-zA-Z0-9]){0,62}$` | The name of the space. |

Response (`DescribeSpaceResponse`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `DomainId` | string | length 0..63; pattern `^d-(-*[a-z0-9]){1,61}$` | The ID of the associated domain. |
| `SpaceArn` | string | length 0..256; pattern `^arn:aws[a-z\-]*:sagemaker:[a-z0-9\-]*:[0-9]{12}:space/` | The space's Amazon Resource Name (ARN). |
| `SpaceName` | string | length 0..63; pattern `^[a-zA-Z0-9](-*[a-zA-Z0-9]){0,62}$` | The name of the space. |
| `HomeEfsFileSystemUid` | string | length 0..10; pattern `^\d+$` | The ID of the space's profile in the Amazon EFS volume. |
| `Status` | [SpaceStatus](shapes-9.md#spacestatus) |  | The status. |
| `LastModifiedTime` | timestamp |  | The last modified time. |
| `CreationTime` | timestamp |  | The creation time. |
| `FailureReason` | string | length 0..1024 | The failure reason. |
| `SpaceSettings` | [SpaceSettings](shapes-9.md#spacesettings) |  | A collection of space settings. |
| `OwnershipSettings` | [OwnershipSettings](shapes-7.md#ownershipsettings) |  | The collection of ownership settings for a space. |
| `SpaceSharingSettings` | [SpaceSharingSettings](shapes-9.md#spacesharingsettings) |  | The collection of space sharing settings for a space. |
| `SpaceDisplayName` | string | length 0..64; pattern `^(?!\s*$).+$` | The name of the space that appears in the Amazon SageMaker Studio UI. |
| `Url` | string | length 0..1024 | Returns the URL of the space. If the space is created with Amazon Web Services IAM Identity Center (Successor to Amazon Web Services Single Sign-On) authentication, users can navigate to the URL after appending the respective redirect parameter for the application type to be federated through Amazon Web Services IAM Identity Center.<br>The following application types are supported:<br>- Studio Classic: `&redirect=JupyterServer`<br>- JupyterLab: `&redirect=JupyterLab`<br>- Code Editor, based on Code-OSS, Visual Studio Code - Open Source: `&redirect=CodeEditor` |

Errors: [`ResourceNotFound`](shapes-8.md#resourcenotfound)

### `DescribeStudioLifecycleConfig`

- Describes the Amazon SageMaker AI Studio Lifecycle Configuration.
- HTTP: `POST /` with `X-Amz-Target: SageMaker.DescribeStudioLifecycleConfig`
- CLI: `aws sagemaker describe-studio-lifecycle-config`
- boto3: `describe_studio_lifecycle_config` (client `sagemaker`)
- IAM actions: `sagemaker:DescribeStudioLifecycleConfig`

Request (`DescribeStudioLifecycleConfigRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `StudioLifecycleConfigName` | string | yes | length 0..63; pattern `^[a-zA-Z0-9](-*[a-zA-Z0-9]){0,62}$` | The name of the Amazon SageMaker AI Studio Lifecycle Configuration to describe. |

Response (`DescribeStudioLifecycleConfigResponse`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `StudioLifecycleConfigArn` | string | length 0..256; pattern `^(arn:aws[a-z\-]*:sagemaker:[a-z0-9\-]*:[0-9]{12}:studio-lifecycle-config/.*\|None)$` | The ARN of the Lifecycle Configuration to describe. |
| `StudioLifecycleConfigName` | string | length 0..63; pattern `^[a-zA-Z0-9](-*[a-zA-Z0-9]){0,62}$` | The name of the Amazon SageMaker AI Studio Lifecycle Configuration that is described. |
| `CreationTime` | timestamp |  | The creation time of the Amazon SageMaker AI Studio Lifecycle Configuration. |
| `LastModifiedTime` | timestamp |  | This value is equivalent to CreationTime because Amazon SageMaker AI Studio Lifecycle Configurations are immutable. |
| `StudioLifecycleConfigContent` | string | length 1..16384; pattern `^[\S\s]+$` | The content of your Amazon SageMaker AI Studio Lifecycle Configuration script. |
| `StudioLifecycleConfigAppType` | [StudioLifecycleConfigAppType](shapes-10.md#studiolifecycleconfigapptype) |  | The App type that the Lifecycle Configuration is attached to. |

Errors: [`ResourceNotFound`](shapes-8.md#resourcenotfound)

### `DescribeSubscribedWorkteam`

- Gets information about a work team provided by a vendor. It returns details about the subscription with a vendor in the Amazon Web Services Marketplace.
- HTTP: `POST /` with `X-Amz-Target: SageMaker.DescribeSubscribedWorkteam`
- CLI: `aws sagemaker describe-subscribed-workteam`
- boto3: `describe_subscribed_workteam` (client `sagemaker`)
- IAM actions: `sagemaker:DescribeSubscribedWorkteam`

Request (`DescribeSubscribedWorkteamRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `WorkteamArn` | string | yes | length 0..256; pattern `^arn:aws[a-z\-]*:sagemaker:[a-z0-9\-]*:[0-9]{12}:workteam/` | The Amazon Resource Name (ARN) of the subscribed work team to describe. |

Response (`DescribeSubscribedWorkteamResponse`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `SubscribedWorkteam` | [SubscribedWorkteam](shapes-10.md#subscribedworkteam) |  | A `Workteam` instance that contains information about the work team. |

### `DescribeTrainingJob`

- Returns information about a training job.<br>Some of the attributes below only appear if the training job successfully starts. If the training job fails, `TrainingJobStatus` is `Failed` and, depending on the `FailureReason`, attributes like `TrainingStartTime`, `TrainingTimeInSeconds`, `TrainingEndTime`, and `BillableTimeInSeconds` may not be present in the response.
- HTTP: `POST /` with `X-Amz-Target: SageMaker.DescribeTrainingJob`
- CLI: `aws sagemaker describe-training-job`
- boto3: `describe_training_job` (client `sagemaker`)
- IAM actions: `sagemaker:DescribeTrainingJob`

Request (`DescribeTrainingJobRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `TrainingJobName` | string | yes | length 1..63; pattern `^[a-zA-Z0-9](-*[a-zA-Z0-9]){0,62}$` | The name of the training job. |

Response (`DescribeTrainingJobResponse`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `TrainingJobName` | string | length 1..63; pattern `^[a-zA-Z0-9](-*[a-zA-Z0-9]){0,62}$` | Name of the model training job. |
| `TrainingJobArn` | string | length 0..256; pattern `^arn:aws[a-z\-]*:sagemaker:[a-z0-9\-]*:[0-9]{12}:training-job/[a-zA-Z0-9](-*[a-zA-Z0-9]){0,62}$` | The Amazon Resource Name (ARN) of the training job. |
| `TuningJobArn` | string | length 0..256; pattern `^arn:aws[a-z\-]*:sagemaker:[a-z0-9\-]*:[0-9]{12}:hyper-parameter-tuning-job/` | The Amazon Resource Name (ARN) of the associated hyperparameter tuning job if the training job was launched by a hyperparameter tuning job. |
| `LabelingJobArn` | string | length 0..2048; pattern `^arn:aws[a-z\-]*:sagemaker:[a-z0-9\-]*:[0-9]{12}:labeling-job/` | The Amazon Resource Name (ARN) of the SageMaker Ground Truth labeling job that created the transform or training job. |
| `AutoMLJobArn` | string | length 1..256; pattern `^arn:aws[a-z\-]*:sagemaker:[a-z0-9\-]*:[0-9]{12}:automl-job/` | The Amazon Resource Name (ARN) of an AutoML job. |
| `ModelArtifacts` | [ModelArtifacts](shapes-6.md#modelartifacts) |  | Information about the Amazon S3 location that is configured for storing model artifacts. |
| `TrainingJobStatus` | [TrainingJobStatus](shapes-10.md#trainingjobstatus) |  | The status of the training job.<br>SageMaker provides the following training job statuses:<br>- `InProgress` - The training is in progress.<br>- `Completed` - The training job has completed.<br>- `Failed` - The training job has failed. To see the reason for the failure, see the `FailureReason` field in the response to a `DescribeTrainingJobResponse` call.<br>- `Stopping` - The training job is stopping.<br>- `Stopped` - The training job has stopped.<br>For more detailed information, see `SecondaryStatus`. |
| `SecondaryStatus` | [SecondaryStatus](shapes-9.md#secondarystatus) |  | Provides detailed information about the state of the training job. For detailed information on the secondary status of the training job, see `StatusMessage` under [SecondaryStatusTransition](https://docs.aws.amazon.com/sagemaker/latest/APIReference/API_SecondaryStatusTransition.html).<br>SageMaker provides primary statuses and secondary statuses that apply to each of them:<br>InProgress<br>- `Starting` - Starting the training job.<br>- `Pending` - The training job is waiting for compute capacity or compute resource provision.<br>- `Downloading` - An optional stage for algorithms that support `File` training input mode. It indicates that data is being downloaded to the ML storage volumes.<br>- `Training` - Training is in progress.<br>- `Interrupted` - The job stopped because the managed spot training instances were interrupted.<br>- `Uploading` - Training is complete and the model artifacts are being uploaded to the S3 location.<br>Completed<br>- `Completed` - The training job has completed.<br>Failed<br>- `Failed` - The training job has failed. The reason for the failure is returned in the `FailureReason` field of `DescribeTrainingJobResponse`.<br>Stopped<br>- `MaxRuntimeExceeded` - The job stopped because it exceeded the maximum allowed runtime.<br>- `MaxWaitTimeExceeded` - The job stopped because it exceeded the maximum allowed wait time.<br>- `Stopped` - The training job has stopped.<br>Stopping<br>- `Stopping` - Stopping the training job.<br>Important:<br>Valid values for `SecondaryStatus` are subject to change.<br>We no longer support the following secondary statuses:<br>- `LaunchingMLInstances`<br>- `PreparingTraining`<br>- `DownloadingTrainingImage` |
| `FailureReason` | string | length 0..1024 | If the training job failed, the reason it failed. |
| `HyperParameters` | map<string, string> | length 0..100 | Algorithm-specific parameters. |
| `AlgorithmSpecification` | [AlgorithmSpecification](shapes-10.md#algorithmspecification) |  | Information about the algorithm used for training, and algorithm metadata. |
| `RoleArn` | string | length 20..2048; pattern `^arn:aws[a-z\-]*:iam::\d{12}:role/?[a-zA-Z_0-9+=,.@\-_/]+$` | The Amazon Web Services Identity and Access Management (IAM) role configured for the training job. |
| `InputDataConfig` | list<[Channel](shapes-10.md#channel)> | length 1..20 | An array of `Channel` objects that describes each data input channel. |
| `OutputDataConfig` | [OutputDataConfig](shapes-7.md#outputdataconfig) |  | The S3 path where model artifacts that you configured when creating the job are stored. SageMaker creates subfolders for model artifacts. |
| `ResourceConfig` | [ResourceConfig](shapes-10.md#resourceconfig) |  | Resources, including ML compute instances and ML storage volumes, that are configured for model training. |
| `WarmPoolStatus` | [WarmPoolStatus](shapes-12.md#warmpoolstatus) |  | The status of the warm pool associated with the training job. |
| `VpcConfig` | [VpcConfig](shapes-12.md#vpcconfig) |  | A [VpcConfig](https://docs.aws.amazon.com/sagemaker/latest/APIReference/API_VpcConfig.html) object that specifies the VPC that this training job has access to. For more information, see [Protect Training Jobs by Using an Amazon Virtual Private Cloud](https://docs.aws.amazon.com/sagemaker/latest/dg/train-vpc.html). |
| `StoppingCondition` | [StoppingCondition](shapes-10.md#stoppingcondition) |  | Specifies a limit to how long a model training job can run. It also specifies how long a managed Spot training job has to complete. When the job reaches the time limit, SageMaker ends the training job. Use this API to cap model training costs.<br>To stop a job, SageMaker sends the algorithm the `SIGTERM` signal, which delays job termination for 120 seconds. Algorithms can use this 120-second window to save the model artifacts, so the results of training are not lost. |
| `CreationTime` | timestamp |  | A timestamp that indicates when the training job was created. |
| `TrainingStartTime` | timestamp |  | Indicates the time when the training job starts on training instances. You are billed for the time interval between this time and the value of `TrainingEndTime`. The start time in CloudWatch Logs might be later than this time. The difference is due to the time it takes to download the training data and to the size of the training container. |
| `TrainingEndTime` | timestamp |  | Indicates the time when the training job ends on training instances. You are billed for the time interval between the value of `TrainingStartTime` and this time. For successful jobs and stopped jobs, this is the time after model artifacts are uploaded. For failed jobs, this is the time when SageMaker detects a job failure. |
| `LastModifiedTime` | timestamp |  | A timestamp that indicates when the status of the training job was last modified. |
| `SecondaryStatusTransitions` | list<[SecondaryStatusTransition](shapes-9.md#secondarystatustransition)> |  | A history of all of the secondary statuses that the training job has transitioned through. |
| `FinalMetricDataList` | list<[MetricData](shapes-5.md#metricdata)> | length 0..40 | A collection of `MetricData` objects that specify the names, values, and dates and times that the training algorithm emitted to Amazon CloudWatch. |
| `EnableNetworkIsolation` | boolean |  | If you want to allow inbound or outbound network calls, except for calls between peers within a training cluster for distributed training, choose `True`. If you enable network isolation for training jobs that are configured to use a VPC, SageMaker downloads and uploads customer data and model artifacts through the specified VPC, but the training container does not have network access. |
| `EnableInterContainerTrafficEncryption` | boolean |  | To encrypt all communications between ML compute instances in distributed training, choose `True`. Encryption provides greater security for distributed training, but training might take longer. How long it takes depends on the amount of communication between compute instances, especially if you use a deep learning algorithms in distributed training. |
| `EnableManagedSpotTraining` | boolean |  | A Boolean indicating whether managed spot training is enabled (`True`) or not (`False`). |
| `CheckpointConfig` | [CheckpointConfig](shapes-2.md#checkpointconfig) |  |  |
| `TrainingTimeInSeconds` | integer | range 1.. | The training time in seconds. |
| `BillableTimeInSeconds` | integer | range 1.. | The billable time in seconds. Billable time refers to the absolute wall-clock time.<br>Multiply `BillableTimeInSeconds` by the number of instances (`InstanceCount`) in your training cluster to get the total compute time SageMaker bills you if you run distributed training. The formula is as follows: `BillableTimeInSeconds * InstanceCount` .<br>You can calculate the savings from using managed spot training using the formula `(1 - BillableTimeInSeconds / TrainingTimeInSeconds) * 100`. For example, if `BillableTimeInSeconds` is 100 and `TrainingTimeInSeconds` is 500, the savings is 80%. |
| `BillableTokenCount` | long | range 0.. | The billable token count for eligible serverless training jobs. |
| `DebugHookConfig` | [DebugHookConfig](shapes-3.md#debughookconfig) |  |  |
| `ExperimentConfig` | [ExperimentConfig](shapes-4.md#experimentconfig) |  |  |
| `DebugRuleConfigurations` | list<[DebugRuleConfiguration](shapes-7.md#debugruleconfiguration)> | length 0..20 | Configuration information for Amazon SageMaker Debugger rules for debugging output tensors. |
| `TensorBoardOutputConfig` | [TensorBoardOutputConfig](shapes-10.md#tensorboardoutputconfig) |  |  |
| `DebugRuleEvaluationStatuses` | list<[DebugRuleEvaluationStatus](shapes-9.md#debugruleevaluationstatus)> | length 0..20 | Evaluation status of Amazon SageMaker Debugger rules for debugging on a training job. |
| `ProfilerConfig` | [ProfilerConfig](shapes-8.md#profilerconfig) |  |  |
| `ProfilerRuleConfigurations` | list<[ProfilerRuleConfiguration](shapes-8.md#profilerruleconfiguration)> | length 0..20 | Configuration information for Amazon SageMaker Debugger rules for profiling system and framework metrics. |
| `ProfilerRuleEvaluationStatuses` | list<[ProfilerRuleEvaluationStatus](shapes-9.md#profilerruleevaluationstatus)> | length 0..20 | Evaluation status of Amazon SageMaker Debugger rules for profiling on a training job. |
| `ProfilingStatus` | [ProfilingStatus](shapes-8.md#profilingstatus) |  | Profiling status of a training job. |
| `Environment` | map<string, string> | length 0..100 | The environment variables to set in the Docker container.<br>Important:<br>Do not include any security-sensitive information including account access IDs, secrets, or tokens in any environment fields. As part of the shared responsibility model, you are responsible for any potential exposure, unauthorized access, or compromise of your sensitive data if caused by security-sensitive information included in the request environment variable or plain text fields. |
| `RetryStrategy` | [RetryStrategy](shapes-9.md#retrystrategy) |  | The number of times to retry the job when the job fails due to an `InternalServerError`. |
| `RemoteDebugConfig` | [RemoteDebugConfig](shapes-8.md#remotedebugconfig) |  | Configuration for remote debugging. To learn more about the remote debugging functionality of SageMaker, see [Access a training container through Amazon Web Services Systems Manager (SSM) for remote debugging](https://docs.aws.amazon.com/sagemaker/latest/dg/train-remote-debugging.html). |
| `InfraCheckConfig` | [InfraCheckConfig](shapes-5.md#infracheckconfig) |  | Contains information about the infrastructure health check configuration for the training job. |
| `ServerlessJobConfig` | [ServerlessJobConfig](shapes-9.md#serverlessjobconfig) |  | The configuration for serverless training jobs. |
| `MlflowConfig` | [MlflowConfig](shapes-6.md#mlflowconfig) |  | The MLflow configuration using SageMaker managed MLflow. |
| `ModelPackageConfig` | [ModelPackageConfig](shapes-6.md#modelpackageconfig) |  | The configuration for the model package. |
| `MlflowDetails` | [MlflowDetails](shapes-6.md#mlflowdetails) |  | The MLflow details of this job. |
| `ProgressInfo` | [TrainingProgressInfo](shapes-10.md#trainingprogressinfo) |  | The Serverless training job progress information. |
| `OutputModelPackageArn` | string | length 1..2048; pattern `^arn:aws[a-z\-]*:sagemaker:[a-z0-9\-]{9,16}:[0-9]{12}:model-package/[\S]{1,2048}$` | The Amazon Resource Name (ARN) of the output model package containing model weights or checkpoints. |
| `DetailedObservabilityConfig` | [DetailedObservabilityConfig](shapes-12.md#detailedobservabilityconfig) |  | The detailed metrics configuration of the training job. |

Errors: [`ResourceNotFound`](shapes-8.md#resourcenotfound)

### `DescribeTrainingPlan`

- Retrieves detailed information about a specific training plan.
- HTTP: `POST /` with `X-Amz-Target: SageMaker.DescribeTrainingPlan`
- CLI: `aws sagemaker describe-training-plan`
- boto3: `describe_training_plan` (client `sagemaker`)
- IAM actions: `sagemaker:DescribeTrainingPlan`

Request (`DescribeTrainingPlanRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `TrainingPlanName` | string | yes | length 1..2048; pattern `^(arn:aws[a-z\-]*:sagemaker:[a-z0-9\-]*:[0-9]{12}:training-plan/)?[a-zA-Z0-9](-*[a-zA-Z0-9]){0,63}$` | The name of the training plan to describe. |

Response (`DescribeTrainingPlanResponse`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `TrainingPlanArn` | string | length 50..2048; pattern `^arn:aws[a-z\-]*:sagemaker:[a-z0-9\-]*:[0-9]{12}:training-plan/` | The Amazon Resource Name (ARN); of the training plan. |
| `TrainingPlanName` | string | length 1..64; pattern `^[a-zA-Z0-9](-*[a-zA-Z0-9]){0,63}$` | The name of the training plan. |
| `Status` | [TrainingPlanStatus](shapes-10.md#trainingplanstatus) |  | The current status of the training plan (e.g., Pending, Active, Expired). To see the complete list of status values available for a training plan, refer to the `Status` attribute within the `[TrainingPlanSummary](https://docs.aws.amazon.com/sagemaker/latest/APIReference/API_TrainingPlanSummary.html)` object. |
| `StatusMessage` | string | length 0..1024 | A message providing additional information about the current status of the training plan. |
| `DurationHours` | long | range 0..87600 | The number of whole hours in the total duration for this training plan. |
| `DurationMinutes` | long | range 0..59 | The additional minutes beyond whole hours in the total duration for this training plan. |
| `StartTime` | timestamp |  | The start time of the training plan. |
| `EndTime` | timestamp |  | The end time of the training plan. |
| `UpfrontFee` | string | length 0..256 | The upfront fee for the training plan. |
| `CurrencyCode` | string |  | The currency code for the upfront fee (e.g., USD). |
| `TotalInstanceCount` | integer | range 0.. | The total number of instances reserved in this training plan. |
| `AvailableInstanceCount` | integer | range 0.. | The number of instances currently available for use in this training plan. |
| `InUseInstanceCount` | integer | range 0.. | The number of instances currently in use from this training plan. |
| `UnhealthyInstanceCount` | integer | range 0.. | The number of instances in the training plan that are currently in an unhealthy state. |
| `AvailableSpareInstanceCount` | integer | range 0.. | The number of available spare instances in the training plan. |
| `TotalUltraServerCount` | integer | range 1.. | The total number of UltraServers reserved to this training plan. |
| `TargetResources` | list<[SageMakerResourceName](shapes-9.md#sagemakerresourcename)> | length 1.. | The target resources (e.g., SageMaker Training Jobs, SageMaker HyperPod, SageMaker Endpoints, Studio apps) that can use this training plan.<br>You buy a training plan for one target resource. After you buy it, you can associate the plan with other target resources by using [UpdateTrainingPlan](https://docs.aws.amazon.com/sagemaker/latest/APIReference/API_UpdateTrainingPlan.html).<br>- SageMaker training jobs use the capacity to schedule and run training jobs.<br>- HyperPod clusters use the capacity to provide compute resources to a cluster's instance group.<br>- SageMaker endpoints use the capacity to provide compute resources for model deployment.<br>- Studio apps use the capacity to launch JupyterLab and Code Editor apps.<br>The first value is the target resource that the plan was bought for. The other values are the other target resources that can use the plan's capacity. |
| `ResourceAssociations` | list<[ResourceAssociation](shapes-12.md#resourceassociation)> | length 0.. | The target resources that the training plan is associated with by using `[UpdateTrainingPlan](https://docs.aws.amazon.com/sagemaker/latest/APIReference/API_UpdateTrainingPlan.html)`, and the status of each association. The target resource that the plan was bought for isn't included. A target resource that can use the plan's capacity without an association appears only in `TargetResources`. |
| `ReservedCapacitySummaries` | list<[ReservedCapacitySummary](shapes-8.md#reservedcapacitysummary)> | length 0..5 | The list of Reserved Capacity providing the underlying compute resources of the plan. |

Errors: [`ResourceNotFound`](shapes-8.md#resourcenotfound)

### `DescribeTrainingPlanExtensionHistory`

- Retrieves the extension history for a specified training plan. The response includes details about each extension, such as the offering ID, start and end dates, status, payment status, and cost information.
- HTTP: `POST /` with `X-Amz-Target: SageMaker.DescribeTrainingPlanExtensionHistory`
- CLI: `aws sagemaker describe-training-plan-extension-history`
- boto3: `describe_training_plan_extension_history` (client `sagemaker`)
- IAM actions: `sagemaker:DescribeTrainingPlanExtensionHistory`
- Paginated: inputToken `NextToken`, outputToken `NextToken`, pageSize `MaxResults`, items `TrainingPlanExtensions`

Request (`DescribeTrainingPlanExtensionHistoryRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `TrainingPlanArn` | string | yes | length 50..2048; pattern `^arn:aws[a-z\-]*:sagemaker:[a-z0-9\-]*:[0-9]{12}:training-plan/` | The Amazon Resource Name (ARN); of the training plan to retrieve extension history for. |
| `NextToken` | string | no | length 0..8192; pattern `.*` | A token to continue pagination if more results are available. |
| `MaxResults` | integer | no | range 1..100 | The maximum number of extensions to return in the response. |

Response (`DescribeTrainingPlanExtensionHistoryResponse`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `TrainingPlanExtensions` | list<[TrainingPlanExtension](shapes-10.md#trainingplanextension)> | length 0.. | A list of extensions for the specified training plan. |
| `NextToken` | string | length 0..8192; pattern `.*` | A token to continue pagination if more results are available. |

Errors: [`ResourceNotFound`](shapes-8.md#resourcenotfound)

### `DescribeTrainingSession`

- Retrieves detailed information about a training session, including its current status, model configuration, Low-Rank Adaptation (LoRA) parameters, and timestamps.<br>The following operations are related to `DescribeTrainingSession`:<br>- `CreateTrainingSession`<br>- `ListTrainingSessions`<br>- `StopTrainingSession`<br>- `DeleteTrainingSession`
- HTTP: `POST /` with `X-Amz-Target: SageMaker.DescribeTrainingSession`
- CLI: `aws sagemaker describe-training-session`
- boto3: `describe_training_session` (client `sagemaker`)
- IAM actions: `sagemaker:DescribeTrainingSession`
- Read-only

Request (`DescribeTrainingSessionRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `TrainingSessionName` | string | yes | length 1..63; pattern `^[a-zA-Z0-9](-*[a-zA-Z0-9]){0,62}$` | The name of the training session to describe. |

Response (`DescribeTrainingSessionResponse`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `TrainingSessionDetail` | [TrainingSessionDetail](shapes-12.md#trainingsessiondetail) |  | The detailed information about the training session. |

Errors: [`ResourceNotFound`](shapes-8.md#resourcenotfound)

### `DescribeTransformJob`

- Returns information about a transform job.
- HTTP: `POST /` with `X-Amz-Target: SageMaker.DescribeTransformJob`
- CLI: `aws sagemaker describe-transform-job`
- boto3: `describe_transform_job` (client `sagemaker`)
- IAM actions: `sagemaker:DescribeTransformJob`

Request (`DescribeTransformJobRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `TransformJobName` | string | yes | length 1..63; pattern `^[a-zA-Z0-9](-*[a-zA-Z0-9]){0,62}$` | The name of the transform job that you want to view details of. |

Response (`DescribeTransformJobResponse`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `TransformJobName` | string | length 1..63; pattern `^[a-zA-Z0-9](-*[a-zA-Z0-9]){0,62}$` | The name of the transform job. |
| `TransformJobArn` | string | length 0..256; pattern `^arn:aws[a-z\-]*:sagemaker:[a-z0-9\-]*:[0-9]{12}:transform-job/` | The Amazon Resource Name (ARN) of the transform job. |
| `TransformJobStatus` | [TransformJobStatus](shapes-11.md#transformjobstatus) |  | The status of the transform job. If the transform job failed, the reason is returned in the `FailureReason` field. |
| `FailureReason` | string | length 0..1024 | If the transform job failed, `FailureReason` describes why it failed. A transform job creates a log file, which includes error messages, and stores it as an Amazon S3 object. For more information, see [Log Amazon SageMaker Events with Amazon CloudWatch](https://docs.aws.amazon.com/sagemaker/latest/dg/logging-cloudwatch.html). |
| `ModelName` | string | length 0..63; pattern `^[a-zA-Z0-9]([\-a-zA-Z0-9]*[a-zA-Z0-9])?$` | The name of the model used in the transform job. |
| `MaxConcurrentTransforms` | integer | range 0.. | The maximum number of parallel requests on each instance node that can be launched in a transform job. The default value is 1. |
| `ModelClientConfig` | [ModelClientConfig](shapes-6.md#modelclientconfig) |  | The timeout and maximum number of retries for processing a transform job invocation. |
| `MaxPayloadInMB` | integer | range 0.. | The maximum payload size, in MB, used in the transform job. |
| `BatchStrategy` | [BatchStrategy](shapes-2.md#batchstrategy) |  | Specifies the number of records to include in a mini-batch for an HTTP inference request. A record is a single unit of input data that inference can be made on. For example, a single line in a CSV file is a record.<br>To enable the batch strategy, you must set `SplitType` to `Line`, `RecordIO`, or `TFRecord`. |
| `Environment` | map<string, string> | length 0..16 | The environment variables to set in the Docker container. We support up to 16 key and values entries in the map. |
| `TransformInput` | [TransformInput](shapes-11.md#transforminput) |  | Describes the dataset to be transformed and the Amazon S3 location where it is stored. |
| `TransformOutput` | [TransformOutput](shapes-11.md#transformoutput) |  | Identifies the Amazon S3 location where you want Amazon SageMaker to save the results from the transform job. |
| `DataCaptureConfig` | [BatchDataCaptureConfig](shapes-2.md#batchdatacaptureconfig) |  | Configuration to control how SageMaker captures inference data. |
| `TransformResources` | [TransformResources](shapes-11.md#transformresources) |  | Describes the resources, including ML instance types and ML instance count, to use for the transform job. |
| `CreationTime` | timestamp |  | A timestamp that shows when the transform Job was created. |
| `TransformStartTime` | timestamp |  | Indicates when the transform job starts on ML instances. You are billed for the time interval between this time and the value of `TransformEndTime`. |
| `TransformEndTime` | timestamp |  | Indicates when the transform job has been completed, or has stopped or failed. You are billed for the time interval between this time and the value of `TransformStartTime`. |
| `LabelingJobArn` | string | length 0..2048; pattern `^arn:aws[a-z\-]*:sagemaker:[a-z0-9\-]*:[0-9]{12}:labeling-job/` | The Amazon Resource Name (ARN) of the Amazon SageMaker Ground Truth labeling job that created the transform or training job. |
| `AutoMLJobArn` | string | length 1..256; pattern `^arn:aws[a-z\-]*:sagemaker:[a-z0-9\-]*:[0-9]{12}:automl-job/` | The Amazon Resource Name (ARN) of the AutoML transform job. |
| `DataProcessing` | [DataProcessing](shapes-5.md#dataprocessing) |  |  |
| `ExperimentConfig` | [ExperimentConfig](shapes-4.md#experimentconfig) |  |  |

Errors: [`ResourceNotFound`](shapes-8.md#resourcenotfound)

### `DescribeTrial`

- Provides a list of a trial's properties.
- HTTP: `POST /` with `X-Amz-Target: SageMaker.DescribeTrial`
- CLI: `aws sagemaker describe-trial`
- boto3: `describe_trial` (client `sagemaker`)
- IAM actions: `sagemaker:DescribeTrial`

Request (`DescribeTrialRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `TrialName` | string | yes | length 1..120; pattern `^[a-zA-Z0-9](-*[a-zA-Z0-9]){0,119}$` | The name of the trial to describe. |

Response (`DescribeTrialResponse`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `TrialName` | string | length 1..120; pattern `^[a-zA-Z0-9](-*[a-zA-Z0-9]){0,119}$` | The name of the trial. |
| `TrialArn` | string | length 0..256; pattern `^arn:aws[a-z\-]*:sagemaker:[a-z0-9\-]*:[0-9]{12}:experiment-trial/` | The Amazon Resource Name (ARN) of the trial. |
| `DisplayName` | string | length 1..120; pattern `^[a-zA-Z0-9](-*[a-zA-Z0-9]){0,119}$` | The name of the trial as displayed. If `DisplayName` isn't specified, `TrialName` is displayed. |
| `ExperimentName` | string | length 1..120; pattern `^[a-zA-Z0-9](-*[a-zA-Z0-9]){0,119}$` | The name of the experiment the trial is part of. |
| `Source` | [TrialSource](shapes-11.md#trialsource) |  | The Amazon Resource Name (ARN) of the source and, optionally, the job type. |
| `CreationTime` | timestamp |  | When the trial was created. |
| `CreatedBy` | [UserContext](shapes-11.md#usercontext) |  | Who created the trial. |
| `LastModifiedTime` | timestamp |  | When the trial was last modified. |
| `LastModifiedBy` | [UserContext](shapes-11.md#usercontext) |  | Who last modified the trial. |
| `MetadataProperties` | [MetadataProperties](shapes-5.md#metadataproperties) |  |  |

Errors: [`ResourceNotFound`](shapes-8.md#resourcenotfound)

### `DescribeTrialComponent`

- Provides a list of a trials component's properties.
- HTTP: `POST /` with `X-Amz-Target: SageMaker.DescribeTrialComponent`
- CLI: `aws sagemaker describe-trial-component`
- boto3: `describe_trial_component` (client `sagemaker`)
- IAM actions: `sagemaker:DescribeTrialComponent`

Request (`DescribeTrialComponentRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `TrialComponentName` | string | yes | length 1..256; pattern `^(arn:aws[a-z\-]*:sagemaker:[a-z0-9\-]*:[0-9]{12}:(experiment\|experiment-trial\|experiment-trial-component\|artifact\|action\|context)\/)?([a-zA-Z0-9](-*[a-zA-Z0-9]){0,119})$` | The name of the trial component to describe. |

Response (`DescribeTrialComponentResponse`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `TrialComponentName` | string | length 1..120; pattern `^[a-zA-Z0-9](-*[a-zA-Z0-9]){0,119}$` | The name of the trial component. |
| `TrialComponentArn` | string | length 0..256; pattern `^arn:aws[a-z\-]*:sagemaker:[a-z0-9\-]*:[0-9]{12}:experiment-trial-component/` | The Amazon Resource Name (ARN) of the trial component. |
| `DisplayName` | string | length 1..120; pattern `^[a-zA-Z0-9](-*[a-zA-Z0-9]){0,119}$` | The name of the component as displayed. If `DisplayName` isn't specified, `TrialComponentName` is displayed. |
| `Source` | [TrialComponentSource](shapes-11.md#trialcomponentsource) |  | The Amazon Resource Name (ARN) of the source and, optionally, the job type. |
| `Status` | [TrialComponentStatus](shapes-11.md#trialcomponentstatus) |  | The status of the component. States include:<br>- InProgress<br>- Completed<br>- Failed |
| `StartTime` | timestamp |  | When the component started. |
| `EndTime` | timestamp |  | When the component ended. |
| `CreationTime` | timestamp |  | When the component was created. |
| `CreatedBy` | [UserContext](shapes-11.md#usercontext) |  | Who created the trial component. |
| `LastModifiedTime` | timestamp |  | When the component was last modified. |
| `LastModifiedBy` | [UserContext](shapes-11.md#usercontext) |  | Who last modified the component. |
| `Parameters` | map<string, [TrialComponentParameterValue](shapes-11.md#trialcomponentparametervalue)> | length 0..300 | The hyperparameters of the component. |
| `InputArtifacts` | map<string, [TrialComponentArtifact](shapes-11.md#trialcomponentartifact)> | length 0..60 | The input artifacts of the component. |
| `OutputArtifacts` | map<string, [TrialComponentArtifact](shapes-11.md#trialcomponentartifact)> | length 0..60 | The output artifacts of the component. |
| `MetadataProperties` | [MetadataProperties](shapes-5.md#metadataproperties) |  |  |
| `Metrics` | list<[TrialComponentMetricSummary](shapes-11.md#trialcomponentmetricsummary)> |  | The metrics for the component. |
| `LineageGroupArn` | string | length 0..256; pattern `^arn:aws[a-z\-]*:sagemaker:[a-z0-9\-]*:[0-9]{12}:lineage-group/` | The Amazon Resource Name (ARN) of the lineage group. |
| `Sources` | list<[TrialComponentSource](shapes-11.md#trialcomponentsource)> |  | A list of ARNs and, if applicable, job types for multiple sources of an experiment run. |

Errors: [`ResourceNotFound`](shapes-8.md#resourcenotfound)

### `DescribeUserProfile`

- Describes a user profile. For more information, see `CreateUserProfile`.
- HTTP: `POST /` with `X-Amz-Target: SageMaker.DescribeUserProfile`
- CLI: `aws sagemaker describe-user-profile`
- boto3: `describe_user_profile` (client `sagemaker`)
- IAM actions: `sagemaker:DescribeUserProfile`

Request (`DescribeUserProfileRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `DomainId` | string | yes | length 0..63; pattern `^d-(-*[a-z0-9]){1,61}$` | The domain ID. |
| `UserProfileName` | string | yes | length 0..63; pattern `^[a-zA-Z0-9](-*[a-zA-Z0-9]){0,62}$` | The user profile name. This value is not case sensitive. |

Response (`DescribeUserProfileResponse`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `DomainId` | string | length 0..63; pattern `^d-(-*[a-z0-9]){1,61}$` | The ID of the domain that contains the profile. |
| `UserProfileArn` | string | length 0..256; pattern `^arn:aws[a-z\-]*:sagemaker:[a-z0-9\-]*:[0-9]{12}:user-profile/` | The user profile Amazon Resource Name (ARN). |
| `UserProfileName` | string | length 0..63; pattern `^[a-zA-Z0-9](-*[a-zA-Z0-9]){0,62}$` | The user profile name. |
| `HomeEfsFileSystemUid` | string | length 0..10; pattern `^\d+$` | The ID of the user's profile in the Amazon Elastic File System volume. |
| `Status` | [UserProfileStatus](shapes-11.md#userprofilestatus) |  | The status. |
| `LastModifiedTime` | timestamp |  | The last modified time. |
| `CreationTime` | timestamp |  | The creation time. |
| `FailureReason` | string | length 0..1024 | The failure reason. |
| `SingleSignOnUserIdentifier` | string | pattern `^UserName$` | The IAM Identity Center user identifier. |
| `SingleSignOnUserValue` | string | length 0..256 | The IAM Identity Center user value. |
| `UserSettings` | [UserSettings](shapes-12.md#usersettings) |  | A collection of settings. |

Errors: [`ResourceLimitExceeded`](shapes-8.md#resourcelimitexceeded), [`ResourceNotFound`](shapes-8.md#resourcenotfound)

### `DescribeWorkforce`

- Lists private workforce information, including workforce name, Amazon Resource Name (ARN), and, if applicable, allowed IP address ranges ([CIDRs](https://docs.aws.amazon.com/vpc/latest/userguide/VPC_Subnets.html)). Allowable IP address ranges are the IP addresses that workers can use to access tasks.<br>Important:<br>This operation applies only to private workforces.
- HTTP: `POST /` with `X-Amz-Target: SageMaker.DescribeWorkforce`
- CLI: `aws sagemaker describe-workforce`
- boto3: `describe_workforce` (client `sagemaker`)
- IAM actions: `sagemaker:DescribeWorkforce`

Request (`DescribeWorkforceRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `WorkforceName` | string | yes | length 1..63; pattern `^[a-zA-Z0-9]([a-zA-Z0-9\-]){0,62}$` | The name of the private workforce whose access you want to restrict. `WorkforceName` is automatically set to `default` when a workforce is created and cannot be modified. |

Response (`DescribeWorkforceResponse`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `Workforce` | [Workforce](shapes-12.md#workforce) |  | A single private workforce, which is automatically created when you create your first private work team. You can create one private work force in each Amazon Web Services Region. By default, any workforce-related API operation used in a specific region will apply to the workforce created in that region. To learn how to create a private workforce, see [Create a Private Workforce](https://docs.aws.amazon.com/sagemaker/latest/dg/sms-workforce-create-private.html). |

### `DescribeWorkteam`

- Gets information about a specific work team. You can see information such as the creation date, the last updated date, membership information, and the work team's Amazon Resource Name (ARN).
- HTTP: `POST /` with `X-Amz-Target: SageMaker.DescribeWorkteam`
- CLI: `aws sagemaker describe-workteam`
- boto3: `describe_workteam` (client `sagemaker`)
- IAM actions: `sagemaker:DescribeWorkteam`

Request (`DescribeWorkteamRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `WorkteamName` | string | yes | length 1..63; pattern `^[a-zA-Z0-9](-*[a-zA-Z0-9]){0,62}$` | The name of the work team to return a description of. |

Response (`DescribeWorkteamResponse`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `Workteam` | [Workteam](shapes-12.md#workteam) |  | A `Workteam` instance that contains information about the work team. |

### `DetachClusterNodeVolume`

- Detaches your Amazon Elastic Block Store (Amazon EBS) volume from a node in your EKS orchestrated SageMaker HyperPod cluster.<br>This API works with the Amazon Elastic Block Store (Amazon EBS) Container Storage Interface (CSI) driver to manage the lifecycle of persistent storage in your HyperPod EKS clusters.
- HTTP: `POST /` with `X-Amz-Target: SageMaker.DetachClusterNodeVolume`
- CLI: `aws sagemaker detach-cluster-node-volume`
- boto3: `detach_cluster_node_volume` (client `sagemaker`)
- IAM actions: `sagemaker:DetachClusterNodeVolume`

Request (`DetachClusterNodeVolumeRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `ClusterArn` | string | yes | length 0..256; pattern `^arn:aws[a-z\-]*:sagemaker:[a-z0-9\-]*:[0-9]{12}:cluster/[a-z0-9]{12}$` | The Amazon Resource Name (ARN) of your SageMaker HyperPod cluster containing the target node. Your cluster must use EKS as the orchestration and be in the `InService` state. |
| `NodeId` | string | yes | length 1..256; pattern `^i-[a-f0-9]{8}(?:[a-f0-9]{9})?$` | The unique identifier of the cluster node from which you want to detach the volume. |
| `VolumeId` | string | yes | length 1..256; pattern `^vol-[a-f0-9]{8}(?:[a-f0-9]{9})?$` | The unique identifier of your EBS volume that you want to detach. Your volume must be currently attached to the specified node. |

Response (`DetachClusterNodeVolumeResponse`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `ClusterArn` | string | length 0..256; pattern `^arn:aws[a-z\-]*:sagemaker:[a-z0-9\-]*:[0-9]{12}:cluster/[a-z0-9]{12}$` | The Amazon Resource Name (ARN) of your SageMaker HyperPod cluster where the volume detachment operation was performed. |
| `NodeId` | string | length 1..256; pattern `^i-[a-f0-9]{8}(?:[a-f0-9]{9})?$` | The unique identifier of the cluster node from which your volume was detached. |
| `VolumeId` | string | length 1..256; pattern `^vol-[a-f0-9]{8}(?:[a-f0-9]{9})?$` | The unique identifier of your EBS volume that was detached. |
| `AttachTime` | timestamp |  | The original timestamp when your volume was initially attached to the node. |
| `Status` | [VolumeAttachmentStatus](shapes-11.md#volumeattachmentstatus) |  | The current status of your volume detachment operation. |
| `DeviceName` | string | length 1..32; pattern `^/dev/(xvd[a-z]\|sd[b-z]\|sd[f-p][1-6])$` | The device name assigned to your attached volume on the target instance. |

Errors: [`ResourceNotFound`](shapes-8.md#resourcenotfound)

### `DisableSagemakerServicecatalogPortfolio`

- Disables using Service Catalog in SageMaker. Service Catalog is used to create SageMaker projects.
- HTTP: `POST /` with `X-Amz-Target: SageMaker.DisableSagemakerServicecatalogPortfolio`
- CLI: `aws sagemaker disable-sagemaker-servicecatalog-portfolio`
- boto3: `disable_sagemaker_servicecatalog_portfolio` (client `sagemaker`)
- IAM actions: `sagemaker:DisableSagemakerServicecatalogPortfolio`

Request (`DisableSagemakerServicecatalogPortfolioInput`):

(no members)

Response (`DisableSagemakerServicecatalogPortfolioOutput`):

(no members)

### `DisassociateTrialComponent`

- Disassociates a trial component from a trial. This doesn't effect other trials the component is associated with. Before you can delete a component, you must disassociate the component from all trials it is associated with. To associate a trial component with a trial, call the [AssociateTrialComponent](https://docs.aws.amazon.com/sagemaker/latest/APIReference/API_AssociateTrialComponent.html) API.<br>To get a list of the trials a component is associated with, use the [Search](https://docs.aws.amazon.com/sagemaker/latest/APIReference/API_Search.html) API. Specify `ExperimentTrialComponent` for the `Resource` parameter. The list appears in the response under `Results.TrialComponent.Parents`.
- HTTP: `POST /` with `X-Amz-Target: SageMaker.DisassociateTrialComponent`
- CLI: `aws sagemaker disassociate-trial-component`
- boto3: `disassociate_trial_component` (client `sagemaker`)
- IAM actions: `sagemaker:DisassociateTrialComponent`

Request (`DisassociateTrialComponentRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `TrialComponentName` | string | yes | length 1..120; pattern `^[a-zA-Z0-9](-*[a-zA-Z0-9]){0,119}$` | The name of the component to disassociate from the trial. |
| `TrialName` | string | yes | length 1..120; pattern `^[a-zA-Z0-9](-*[a-zA-Z0-9]){0,119}$` | The name of the trial to disassociate from. |

Response (`DisassociateTrialComponentResponse`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `TrialComponentArn` | string | length 0..256; pattern `^arn:aws[a-z\-]*:sagemaker:[a-z0-9\-]*:[0-9]{12}:experiment-trial-component/` | The Amazon Resource Name (ARN) of the trial component. |
| `TrialArn` | string | length 0..256; pattern `^arn:aws[a-z\-]*:sagemaker:[a-z0-9\-]*:[0-9]{12}:experiment-trial/` | The Amazon Resource Name (ARN) of the trial. |

Errors: [`ResourceNotFound`](shapes-8.md#resourcenotfound)

### `EnableSagemakerServicecatalogPortfolio`

- Enables using Service Catalog in SageMaker. Service Catalog is used to create SageMaker projects.
- HTTP: `POST /` with `X-Amz-Target: SageMaker.EnableSagemakerServicecatalogPortfolio`
- CLI: `aws sagemaker enable-sagemaker-servicecatalog-portfolio`
- boto3: `enable_sagemaker_servicecatalog_portfolio` (client `sagemaker`)
- IAM actions: `sagemaker:EnableSagemakerServicecatalogPortfolio`

Request (`EnableSagemakerServicecatalogPortfolioInput`):

(no members)

Response (`EnableSagemakerServicecatalogPortfolioOutput`):

(no members)

### `ExtendTrainingPlan`

- Extends an existing training plan by purchasing an extension offering. This allows you to add additional compute capacity time to your training plan without creating a new plan or reconfiguring your workloads.<br>To find available extension offerings, use the `[SearchTrainingPlanOfferings](https://docs.aws.amazon.com/sagemaker/latest/APIReference/API_SearchTrainingPlanOfferings.html)` API with the `TrainingPlanArn` parameter.<br>To view the history of extensions for a training plan, use the `[DescribeTrainingPlanExtensionHistory](https://docs.aws.amazon.com/sagemaker/latest/APIReference/API_DescribeTrainingPlanExtensionHistory.html)` API.
- HTTP: `POST /` with `X-Amz-Target: SageMaker.ExtendTrainingPlan`
- CLI: `aws sagemaker extend-training-plan`
- boto3: `extend_training_plan` (client `sagemaker`)
- IAM actions: `sagemaker:ExtendTrainingPlan`

Request (`ExtendTrainingPlanRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `TrainingPlanExtensionOfferingId` | string | yes |  | The unique identifier of the extension offering to purchase. You can retrieve this ID from the `TrainingPlanExtensionOfferings` in the response of the `SearchTrainingPlanOfferings` API. |

Response (`ExtendTrainingPlanResponse`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `TrainingPlanExtensions` | list<[TrainingPlanExtension](shapes-10.md#trainingplanextension)> | length 0.. | The list of extensions for the training plan, including the newly created extension. |

Errors: [`ResourceNotFound`](shapes-8.md#resourcenotfound)

### `GetCandidate`

- Returns information about a candidate on a leaderboard, including all of its evaluation metrics.
- HTTP: `POST /` with `X-Amz-Target: SageMaker.GetCandidate`
- CLI: `aws sagemaker get-candidate`
- boto3: `get_candidate` (client `sagemaker`)
- IAM actions: `sagemaker:GetCandidate`

Request (`GetCandidateRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `LeaderboardArn` | string | yes | length 20..2048; pattern `^arn:(aws\|aws-cn\|aws-us-gov):sagemaker:[a-z0-9-]+:[0-9]{12}:leaderboard/[a-zA-Z0-9/_-]+$` | The Amazon Resource Name (ARN) of the leaderboard that the candidate belongs to. |
| `CandidateId` | string | yes | length 1..64; pattern `^[a-zA-Z0-9][a-zA-Z0-9\-]{0,63}$` | The ID of the candidate. |

Response (`GetCandidateResponse`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `CandidateId` | string | length 1..64; pattern `^[a-zA-Z0-9][a-zA-Z0-9\-]{0,63}$` | The ID of the candidate. |
| `LeaderboardArn` | string | length 20..2048; pattern `^arn:(aws\|aws-cn\|aws-us-gov):sagemaker:[a-z0-9-]+:[0-9]{12}:leaderboard/[a-zA-Z0-9/_-]+$` | The Amazon Resource Name (ARN) of the leaderboard that the candidate belongs to. |
| `DisplayName` | string | length 0..256; pattern `^[\p{L}\p{M}\p{Z}\p{S}\p{N}\p{P}]*$` | The display name of the candidate. |
| `Labels` | map<string, string> | length 0..50 | The labels of the candidate. |
| `CandidateConfig` | [LeaderboardCandidateConfig](shapes-5.md#leaderboardcandidateconfig) |  | The configuration that identifies the candidate. |
| `EvaluationResults` | list<[LeaderboardEvaluationResult](shapes-5.md#leaderboardevaluationresult)> | length 1..100 | All of the evaluation metrics that were added to the candidate, grouped by evaluation criterion. |
| `CreationTime` | timestamp |  | When the candidate was added to the leaderboard. |
| `LastModifiedTime` | timestamp |  | When the candidate was last modified. |

Errors: [`ResourceNotFound`](shapes-8.md#resourcenotfound)

### `GetCapacityReservationUsage`

- Returns the number of instances in use from a SageMaker Capacity Reservation, for each account that uses them.<br>SageMaker AI refreshes the usage counts periodically. The `LastRefreshTime` value shows when the counts were last refreshed.
- HTTP: `POST /` with `X-Amz-Target: SageMaker.GetCapacityReservationUsage`
- CLI: `aws sagemaker get-capacity-reservation-usage`
- boto3: `get_capacity_reservation_usage` (client `sagemaker`)
- IAM actions: `sagemaker:GetCapacityReservationUsage`
- Paginated: inputToken `NextToken`, outputToken `NextToken`, items `InstanceUsageSet`, pageSize `MaxResults`

Request (`GetCapacityReservationUsageRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `SMCapacityReservationArn` | string | yes | length 1..256; pattern `^arn:aws[a-z\-]*:sagemaker:[a-z0-9\-]+:[0-9]{12}:sm-capacity-reservation/smcr-[0-9a-z]{12}$` | The Amazon Resource Name (ARN) of the SageMaker Capacity Reservation. The ARN has the format `arn:aws:sagemaker:region:account-id:sm-capacity-reservation/smcr-id`. |
| `MaxResults` | integer | no | range 1..100 | The maximum number of results to return in the response. If more results are available, the response includes a `NextToken` value. |
| `NextToken` | string | no | length 0..8192; pattern `.*` | If the previous response was truncated, the response includes a `NextToken` value. To retrieve the next set of results, use that token in your next request. |

Response (`GetCapacityReservationUsageResponse`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `SMCapacityReservationId` | string | pattern `^smcr-[0-9a-z]{12}$` | The ID of the SageMaker Capacity Reservation. The ID is the last part of the ARN and starts with `smcr-`. |
| `TotalInstanceCount` | integer | range 0.. | The number of instances in the SageMaker Capacity Reservation. |
| `AvailableInstanceCount` | integer | range 0.. | The number of instances in the SageMaker Capacity Reservation that are not in use. |
| `LastRefreshTime` | timestamp |  | The time when SageMaker AI last refreshed the usage counts in this response. |
| `InstanceUsageSet` | list<[CapacityReservationInstanceUsage](shapes-2.md#capacityreservationinstanceusage)> |  | The instance usage for each account that uses instances from the SageMaker Capacity Reservation, sorted by account ID. Each account appears at most once across all pages. The list is empty when no instances are in use. |
| `NextToken` | string | length 0..8192; pattern `.*` | If the response is truncated, SageMaker AI returns this token. To retrieve the next set of results, use this token in your next request. |

Errors: [`ResourceNotFound`](shapes-8.md#resourcenotfound)

### `GetDeviceFleetReport`

- Describes a fleet.
- HTTP: `POST /` with `X-Amz-Target: SageMaker.GetDeviceFleetReport`
- CLI: `aws sagemaker get-device-fleet-report`
- boto3: `get_device_fleet_report` (client `sagemaker`)
- IAM actions: `sagemaker:GetDeviceFleetReport`

Request (`GetDeviceFleetReportRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `DeviceFleetName` | string | yes | length 1..63; pattern `^[a-zA-Z0-9](-*[a-zA-Z0-9]){0,62}$` | The name of the fleet. |

Response (`GetDeviceFleetReportResponse`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `DeviceFleetArn` | string | pattern `^arn:aws[a-z\-]*:iam::\d{12}:device-fleet/?[a-zA-Z_0-9+=,.@\-_/]+$` | The Amazon Resource Name (ARN) of the device. |
| `DeviceFleetName` | string | length 1..63; pattern `^[a-zA-Z0-9](-*[a-zA-Z0-9]){0,62}$` | The name of the fleet. |
| `OutputConfig` | [EdgeOutputConfig](shapes-3.md#edgeoutputconfig) |  | The output configuration for storing sample data collected by the fleet. |
| `Description` | string | length 1..800; pattern `^[-a-zA-Z0-9_.,;:! ]*$` | Description of the fleet. |
| `ReportGenerated` | timestamp |  | Timestamp of when the report was generated. |
| `DeviceStats` | [DeviceStats](shapes-3.md#devicestats) |  | Status of devices. |
| `AgentVersions` | list<[AgentVersion](shapes-1.md#agentversion)> |  | The versions of Edge Manager agent deployed on the fleet. |
| `ModelStats` | list<[EdgeModelStat](shapes-3.md#edgemodelstat)> |  | Status of model on device. |

### `GetEndpointPolicy`

- Returns the resource-based policy that is attached to an endpoint. If the endpoint doesn't have a policy, you get a `ValidationException`.
- HTTP: `POST /` with `X-Amz-Target: SageMaker.GetEndpointPolicy`
- CLI: `aws sagemaker get-endpoint-policy`
- boto3: `get_endpoint_policy` (client `sagemaker`)
- IAM actions: `sagemaker:GetEndpointPolicy`

Request (`GetEndpointPolicyRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `EndpointName` | string | yes | length 0..63; pattern `^[a-zA-Z0-9](-*[a-zA-Z0-9]){0,62}$` | The name of the endpoint. The endpoint must be in your account and in the current Amazon Web Services Region. |

Response (`GetEndpointPolicyResponse`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `EndpointName` | string | length 0..63; pattern `^[a-zA-Z0-9](-*[a-zA-Z0-9]){0,62}$` | The name of the endpoint. |
| `EndpointArn` | string | length 20..2048; pattern `^arn:aws[a-z\-]*:sagemaker:[a-z0-9\-]*:[0-9]{12}:endpoint/` | The Amazon Resource Name (ARN) of the endpoint. |
| `ResourcePolicy` | string | length 1..20480; pattern `.*(?:[ \r\n\t].*)*` | The endpoint policy, as a JSON policy document. |

Errors: [`ResourceNotFound`](shapes-8.md#resourcenotfound)

### `GetLeaderboard`

- Returns information about a leaderboard.
- HTTP: `POST /` with `X-Amz-Target: SageMaker.GetLeaderboard`
- CLI: `aws sagemaker get-leaderboard`
- boto3: `get_leaderboard` (client `sagemaker`)
- IAM actions: `sagemaker:GetLeaderboard`

Request (`GetLeaderboardRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Arn` | string | yes | length 20..2048; pattern `^arn:(aws\|aws-cn\|aws-us-gov):sagemaker:[a-z0-9-]+:[0-9]{12}:leaderboard/[a-zA-Z0-9/_-]+$` | The Amazon Resource Name (ARN) of the leaderboard. |

Response (`GetLeaderboardResponse`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `Arn` | string | length 20..2048; pattern `^arn:(aws\|aws-cn\|aws-us-gov):sagemaker:[a-z0-9-]+:[0-9]{12}:leaderboard/[a-zA-Z0-9/_-]+$` | The Amazon Resource Name (ARN) of the leaderboard. |
| `Name` | string | length 1..63; pattern `^[a-zA-Z0-9](-*[a-zA-Z0-9]){0,62}$` | The name of the leaderboard. |
| `Type` | [LeaderboardType](shapes-5.md#leaderboardtype) |  | The type of the leaderboard. |
| `Description` | string | length ..1024; pattern `^[\p{L}\p{M}\p{Z}\p{S}\p{N}\p{P}]*$` | The description of the leaderboard. |
| `RequiredMetrics` | list<[LeaderboardRequiredMetric](shapes-5.md#leaderboardrequiredmetric)> | length 1..100 | The metrics that you specified for the leaderboard when you created it, grouped by evaluation criterion. |
| `Tags` | list<[Tag](shapes-10.md#tag)> | length 0..50 | `GetLeaderboard` doesn't return this field. To get the tags of a leaderboard, use `ListTags`. |
| `CreationTime` | timestamp |  | When the leaderboard was created. |

Errors: [`ResourceNotFound`](shapes-8.md#resourcenotfound)

### `GetLineageGroupPolicy`

- The resource policy for the lineage group.
- HTTP: `POST /` with `X-Amz-Target: SageMaker.GetLineageGroupPolicy`
- CLI: `aws sagemaker get-lineage-group-policy`
- boto3: `get_lineage_group_policy` (client `sagemaker`)
- IAM actions: `sagemaker:GetLineageGroupPolicy`

Request (`GetLineageGroupPolicyRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `LineageGroupName` | string | yes | length 1..256; pattern `^(arn:aws[a-z\-]*:sagemaker:[a-z0-9\-]*:[0-9]{12}:lineage-group\/)?([a-zA-Z0-9](-*[a-zA-Z0-9]){0,119})$` | The name or Amazon Resource Name (ARN) of the lineage group. |

Response (`GetLineageGroupPolicyResponse`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `LineageGroupArn` | string | length 0..256; pattern `^arn:aws[a-z\-]*:sagemaker:[a-z0-9\-]*:[0-9]{12}:lineage-group/` | The Amazon Resource Name (ARN) of the lineage group. |
| `ResourcePolicy` | string | length 0..20480; pattern `(?:[ \r\n\t].*)*$` | The resource policy that gives access to the lineage group in another account. |

Errors: [`ResourceNotFound`](shapes-8.md#resourcenotfound)

### `GetModelMonitorConfig`

- Returns information about a model monitor configuration. You identify the configuration by its name or Amazon Resource Name (ARN).
- HTTP: `POST /` with `X-Amz-Target: SageMaker.GetModelMonitorConfig`
- CLI: `aws sagemaker get-model-monitor-config`
- boto3: `get_model_monitor_config` (client `sagemaker`)
- IAM actions: `sagemaker:GetModelMonitorConfig`
- Read-only

Request (`GetModelMonitorConfigRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `ModelMonitorConfigNameOrArn` | string | yes | length 1..2048; pattern `^(arn:aws[a-z\-]*:sagemaker:[a-z0-9\-]*:[0-9]{12}:model-monitor-config/\S+\|[a-zA-Z][a-zA-Z0-9-_]{0,127})$` | The name or Amazon Resource Name (ARN) of the model monitor configuration. Specify one of the following:<br>- The name of the model monitor configuration.<br>- The Amazon Resource Name (ARN) of the model monitor configuration. |

Response (`GetModelMonitorConfigResponse`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `ModelMonitorConfigArn` | string | length 20..2048; pattern `^arn:aws[a-z\-]*:sagemaker:[a-z0-9\-]*:[0-9]{12}:model-monitor-config/\S+$` | The Amazon Resource Name (ARN) of the model monitor configuration. |
| `ModelMonitorConfigName` | string | length 1..128; pattern `^[a-zA-Z][a-zA-Z0-9-_]{0,127}$` | The name of the model monitor configuration. |
| `MonitoringSource` | [MonitoringSource](shapes-9.md#monitoringsource) |  | The source that the model monitor configuration monitors. |
| `EvaluationConfig` | [EvaluationConfig](shapes-6.md#evaluationconfig) |  | The evaluation monitoring settings. This field is present for an evaluation monitor. |
| `ScheduleConfig` | [ModelMonitorScheduleConfig](shapes-6.md#modelmonitorscheduleconfig) |  | The schedule on which the model monitor configuration runs. |
| `Status` | [ModelMonitorConfigStatus](shapes-6.md#modelmonitorconfigstatus) |  | The status of the model monitor configuration. |
| `StatusReason` | string | length 1..1024 | Details about the failure, if the status of the model monitor configuration is `Failed` or `DeleteFailed`. |
| `Version` | long | range 1.. | The version of the model monitor configuration. The version increments each time you update the configuration, so you can trace results to the configuration that produced them. |
| `RoleArn` | string | length 20..2048; pattern `^arn:aws[a-z\-]*:iam::\d{12}:role/?[a-zA-Z_0-9+=,.@\-_/]+$` | The Amazon Resource Name (ARN) of the IAM role that the model monitor configuration uses. |
| `CreatedAt` | timestamp |  | The date and time that the model monitor configuration was created. |
| `UpdatedAt` | timestamp |  | The date and time that the model monitor configuration was last updated. |

Errors: [`ResourceNotFound`](shapes-8.md#resourcenotfound)

### `GetModelMonitorExecution`

- Returns information about one execution of a model monitor configuration. You identify the execution by the name or Amazon Resource Name (ARN) of the configuration and the time that the execution was scheduled to run.
- HTTP: `POST /` with `X-Amz-Target: SageMaker.GetModelMonitorExecution`
- CLI: `aws sagemaker get-model-monitor-execution`
- boto3: `get_model_monitor_execution` (client `sagemaker`)
- IAM actions: `sagemaker:GetModelMonitorExecution`
- Read-only

Request (`GetModelMonitorExecutionRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `ModelMonitorConfigNameOrArn` | string | yes | length 1..2048; pattern `^(arn:aws[a-z\-]*:sagemaker:[a-z0-9\-]*:[0-9]{12}:model-monitor-config/\S+\|[a-zA-Z][a-zA-Z0-9-_]{0,127})$` | The name or Amazon Resource Name (ARN) of the model monitor configuration. Specify one of the following:<br>- The name of the model monitor configuration.<br>- The Amazon Resource Name (ARN) of the model monitor configuration. |
| `ScheduledAt` | timestamp | yes |  | The date and time that the execution was scheduled to run. |

Response (`GetModelMonitorExecutionResponse`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `ModelMonitorConfigArn` | string | length 20..2048; pattern `^arn:aws[a-z\-]*:sagemaker:[a-z0-9\-]*:[0-9]{12}:model-monitor-config/\S+$` | The Amazon Resource Name (ARN) of the model monitor configuration. |
| `ModelMonitorConfigName` | string | length 1..128; pattern `^[a-zA-Z][a-zA-Z0-9-_]{0,127}$` | The name of the model monitor configuration. |
| `ConfigVersion` | long | range 1.. | The version of the model monitor configuration that the execution used. |
| `ScheduledAt` | timestamp |  | The date and time that the execution was scheduled to run. |
| `StartedAt` | timestamp |  | The date and time that the execution started. |
| `EndedAt` | timestamp |  | The date and time that the execution ended. |
| `Status` | [ModelMonitorExecutionStatus](shapes-6.md#modelmonitorexecutionstatus) |  | The status of the execution. |
| `FailureReason` | string | length 1..1024 | The reason that the execution failed, if it failed. |
| `ReasonCode` | [ModelMonitorExecutionReasonCode](shapes-6.md#modelmonitorexecutionreasoncode) |  | The reason that the execution produced no scored result. This field is absent when the execution produced a scored result. |
| `TracesRead` | long | range 0.. | The number of traces that the execution read. |
| `TracesSampled` | long | range 0.. | The number of traces that the execution sampled. |
| `ScorerCount` | integer | range 0.. | The number of scorers that the execution used. |
| `ScorerInvocationsRun` | long | range 0.. | The number of scorer invocations that ran. |
| `ScorerInvocationsSucceeded` | long | range 0.. | The number of scorer invocations that succeeded. |
| `ScorerInvocationsFailed` | long | range 0.. | The number of scorer invocations that failed. |
| `PerScorer` | list<[ModelMonitorScorerStat](shapes-6.md#modelmonitorscorerstat)> | length ..100 | The invocation counts for each scorer in the execution. |
| `EvalCriteriaVersion` | string | length 1..64 | The version of the Eval Criteria that the execution used. |

Errors: [`ResourceNotFound`](shapes-8.md#resourcenotfound)

### `GetModelPackageGroupPolicy`

- Gets a resource policy that manages access for a model group. For information about resource policies, see [Identity-based policies and resource-based policies](https://docs.aws.amazon.com/IAM/latest/UserGuide/access_policies_identity-vs-resource.html) in the Amazon Web Services Identity and Access Management User Guide..
- HTTP: `POST /` with `X-Amz-Target: SageMaker.GetModelPackageGroupPolicy`
- CLI: `aws sagemaker get-model-package-group-policy`
- boto3: `get_model_package_group_policy` (client `sagemaker`)
- IAM actions: `sagemaker:GetModelPackageGroupPolicy`

Request (`GetModelPackageGroupPolicyInput`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `ModelPackageGroupName` | string | yes | length 1..63; pattern `^[a-zA-Z0-9](-*[a-zA-Z0-9]){0,62}$` | The name of the model group for which to get the resource policy. |

Response (`GetModelPackageGroupPolicyOutput`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `ResourcePolicy` | string | length 1..20480; pattern `.*` | The resource policy for the model group. |

### `GetSagemakerServicecatalogPortfolioStatus`

- Gets the status of Service Catalog in SageMaker. Service Catalog is used to create SageMaker projects.
- HTTP: `POST /` with `X-Amz-Target: SageMaker.GetSagemakerServicecatalogPortfolioStatus`
- CLI: `aws sagemaker get-sagemaker-servicecatalog-portfolio-status`
- boto3: `get_sagemaker_servicecatalog_portfolio_status` (client `sagemaker`)
- IAM actions: `sagemaker:GetSagemakerServicecatalogPortfolioStatus`

Request (`GetSagemakerServicecatalogPortfolioStatusInput`):

(no members)

Response (`GetSagemakerServicecatalogPortfolioStatusOutput`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `Status` | [SagemakerServicecatalogStatus](shapes-9.md#sagemakerservicecatalogstatus) |  | Whether Service Catalog is enabled or disabled in SageMaker. |

### `GetScalingConfigurationRecommendation`

- Starts an Amazon SageMaker Inference Recommender autoscaling recommendation job. Returns recommendations for autoscaling policies that you can apply to your SageMaker endpoint.
- HTTP: `POST /` with `X-Amz-Target: SageMaker.GetScalingConfigurationRecommendation`
- CLI: `aws sagemaker get-scaling-configuration-recommendation`
- boto3: `get_scaling_configuration_recommendation` (client `sagemaker`)
- IAM actions: `sagemaker:GetScalingConfigurationRecommendation`

Request (`GetScalingConfigurationRecommendationRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `InferenceRecommendationsJobName` | string | yes | length 1..64; pattern `^[a-zA-Z0-9](-*[a-zA-Z0-9]){0,63}$` | The name of a previously completed Inference Recommender job. |
| `RecommendationId` | string | no |  | The recommendation ID of a previously completed inference recommendation. This ID should come from one of the recommendations returned by the job specified in the `InferenceRecommendationsJobName` field.<br>Specify either this field or the `EndpointName` field. |
| `EndpointName` | string | no | length 0..63; pattern `^[a-zA-Z0-9](-*[a-zA-Z0-9]){0,62}$` | The name of an endpoint benchmarked during a previously completed inference recommendation job. This name should come from one of the recommendations returned by the job specified in the `InferenceRecommendationsJobName` field.<br>Specify either this field or the `RecommendationId` field. |
| `TargetCpuUtilizationPerCore` | integer | no | range 1..100 | The percentage of how much utilization you want an instance to use before autoscaling. The default value is 50%. |
| `ScalingPolicyObjective` | [ScalingPolicyObjective](shapes-9.md#scalingpolicyobjective) | no |  | An object where you specify the anticipated traffic pattern for an endpoint. |

Response (`GetScalingConfigurationRecommendationResponse`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `InferenceRecommendationsJobName` | string | length 1..64; pattern `^[a-zA-Z0-9](-*[a-zA-Z0-9]){0,63}$` | The name of a previously completed Inference Recommender job. |
| `RecommendationId` | string |  | The recommendation ID of a previously completed inference recommendation. |
| `EndpointName` | string | length 0..63; pattern `^[a-zA-Z0-9](-*[a-zA-Z0-9]){0,62}$` | The name of an endpoint benchmarked during a previously completed Inference Recommender job. |
| `TargetCpuUtilizationPerCore` | integer | range 1..100 | The percentage of how much utilization you want an instance to use before autoscaling, which you specified in the request. The default value is 50%. |
| `ScalingPolicyObjective` | [ScalingPolicyObjective](shapes-9.md#scalingpolicyobjective) |  | An object representing the anticipated traffic pattern for an endpoint that you specified in the request. |
| `Metric` | [ScalingPolicyMetric](shapes-9.md#scalingpolicymetric) |  | An object with a list of metrics that were benchmarked during the previously completed Inference Recommender job. |
| `DynamicScalingConfiguration` | [DynamicScalingConfiguration](shapes-10.md#dynamicscalingconfiguration) |  | An object with the recommended values for you to specify when creating an autoscaling policy. |

Errors: [`ResourceNotFound`](shapes-8.md#resourcenotfound)

### `GetSearchSuggestions`

- An auto-complete API for the search functionality in the SageMaker console. It returns suggestions of possible matches for the property name to use in `Search` queries. Provides suggestions for `HyperParameters`, `Tags`, and `Metrics`.
- HTTP: `POST /` with `X-Amz-Target: SageMaker.GetSearchSuggestions`
- CLI: `aws sagemaker get-search-suggestions`
- boto3: `get_search_suggestions` (client `sagemaker`)
- IAM actions: `sagemaker:GetSearchSuggestions`

Request (`GetSearchSuggestionsRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Resource` | [ResourceType](shapes-9.md#resourcetype) | yes |  | The name of the SageMaker resource to search for. |
| `SuggestionQuery` | [SuggestionQuery](shapes-10.md#suggestionquery) | no |  | Limits the property names that are included in the response. |

Response (`GetSearchSuggestionsResponse`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `PropertyNameSuggestions` | list<[PropertyNameSuggestion](shapes-8.md#propertynamesuggestion)> |  | A list of property names for a `Resource` that match a `SuggestionQuery`. |

### `ImportHubContent`

- Import hub content.
- HTTP: `POST /` with `X-Amz-Target: SageMaker.ImportHubContent`
- CLI: `aws sagemaker import-hub-content`
- boto3: `import_hub_content` (client `sagemaker`)
- IAM actions: `sagemaker:AddTags`, `sagemaker:DescribeHubContent`, `sagemaker:ImportHubContent`, `iam:PassRole`

Request (`ImportHubContentRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `HubContentName` | string | yes | length 0..63; pattern `^[a-zA-Z0-9](-*[a-zA-Z0-9]){0,62}$` | The name of the hub content to import. |
| `HubContentVersion` | string | no | length 5..14; pattern `^\d{1,4}.\d{1,4}.\d{1,4}$` | The version of the hub content to import. |
| `HubContentType` | [HubContentType](shapes-4.md#hubcontenttype) | yes |  | The type of hub content to import. |
| `DocumentSchemaVersion` | string | yes | length 5..14; pattern `^\d{1,4}.\d{1,4}.\d{1,4}$` | The version of the hub content schema to import. |
| `HubName` | string | yes | pattern `^(arn:[a-z0-9-\.]{1,63}:sagemaker:\w+(?:-\w+)+:(\d{12}\|aws):hub\/)?[a-zA-Z0-9](-*[a-zA-Z0-9]){0,62}$` | The name of the hub to import content into. |
| `HubContentDisplayName` | string | no | length 0..255; pattern `.*` | The display name of the hub content to import. |
| `HubContentDescription` | string | no | length 0..1023; pattern `.*` | A description of the hub content to import. |
| `HubContentMarkdown` | string | no | length 0..170391 | A string that provides a description of the hub content. This string can include links, tables, and standard markdown formating. |
| `HubContentDocument` | string | yes | length 0..327680; pattern `.*` | The hub content document that describes information about the hub content such as type, associated containers, scripts, and more. |
| `SupportStatus` | [HubContentSupportStatus](shapes-4.md#hubcontentsupportstatus) | no |  | The status of the hub content resource. |
| `HubContentSearchKeywords` | list<string> | no | length 0..50 | The searchable keywords of the hub content. |
| `Tags` | list<[Tag](shapes-10.md#tag)> | no | length 0..50 | Any tags associated with the hub content. |

Response (`ImportHubContentResponse`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `HubArn` | string | length 0..255; pattern `.*` | The ARN of the hub that the content was imported into. |
| `HubContentArn` | string | length 0..255; pattern `.*` | The ARN of the hub content that was imported. |

Errors: [`ResourceInUse`](shapes-8.md#resourceinuse), [`ResourceLimitExceeded`](shapes-8.md#resourcelimitexceeded), [`ResourceNotFound`](shapes-8.md#resourcenotfound)

## Notes

- Source: https://github.com/aws/api-models-aws/blob/2db75858fb106a3570a7f936172e785c7b2f12c1/models/sagemaker/service/2017-07-24/sagemaker-2017-07-24.json (api-models-aws commit `2db75858fb106a3570a7f936172e785c7b2f12c1`, 2026-12-23). Generated from the Smithy JSON AST; descriptions are the model's `smithy.api#documentation` converted from HTML (paragraphs and list items joined with `<br>`).
- Deprecated: output members of the operation `DescribeNotebookInstance`: the model description of `AcceleratorTypes` says "This parameter is no longer supported. Elastic Inference (EI) is no longer available.".
- Source: https://docs.aws.amazon.com/service-authorization/latest/reference/list_sagemaker.html (Service Authorization Reference, retrieved 2026-12-26 as the Markdown twin https://docs.aws.amazon.com/service-authorization/latest/reference/full.md; CC BY-SA 4.0). IAM actions are the "IAM action" entries of the operation in the section "API operations defined by ..."; "not listed" means the documentation does not map the operation. "Also named in the description" lists permissions that the operation's own description names but the reference does not map to it.
- Added from the actions table of the Service Authorization Reference: the "API operations defined by" entry does not list these actions, but their own entries in the actions table link to the operation's API Reference page. `GetDeviceFleetReport`: `sagemaker:GetDeviceFleetReport` (linked to https://docs.aws.amazon.com/sagemaker/latest/APIReference/API_GetDeviceFleetReport.html).
- Source: https://github.com/boto/botocore/blob/93adfcc4416bbc214dd719b54710844bd8b16394/botocore/data/sagemaker/2017-07-24/service-2.json (botocore 1.45.8: tag object `8b3527426eb0010989a84c5932a38b68700aa79c`, commit `93adfcc4416bbc214dd719b54710844bd8b16394`; Apache-2.0). boto3 method names are botocore's `xform_name(operation, "_")` for operations present in that file.
- Source inconsistency: the model documentation of `DescribeTrainingJobResponse.EnableNetworkIsolation` says "If you want to allow inbound or outbound network calls, except for calls between peers within a training cluster for distributed training, choose `True`", which reads as if `True` allows network calls. The model documentation of `CreateTrainingJobRequest.EnableNetworkIsolation` in the same model says "Isolates the training container. No inbound or outbound network calls can be made, except for calls between peers within a training cluster for distributed training", and the next sentence of the same `DescribeTrainingJobResponse.EnableNetworkIsolation` text says that the training container does not have network access when network isolation is enabled. Read `True` as network isolation enabled (no inbound or outbound network calls except between peers within a training cluster). The table keeps the model text.
- Not published: none for this service. The Service Authorization Reference JSON is used only for a local cross-check (it states no license); it maps no operation that the documentation leaves unmapped.
- Source: https://docs.aws.amazon.com/cli/latest/reference/sagemaker/index.html (AWS CLI v2 command reference 2.44.8, retrieved 2026-12-26). CLI commands are shown only when the reference lists them.

## Related

- [README](README.md)
