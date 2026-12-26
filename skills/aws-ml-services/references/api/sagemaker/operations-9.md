---
source: https://github.com/aws/api-models-aws/blob/2db75858fb106a3570a7f936172e785c7b2f12c1/models/sagemaker/service/2017-07-24/sagemaker-2017-07-24.json
---

# Amazon SageMaker Service operations (sagemaker) (part 9/9)

## Signature / Usage

Operations of `sagemaker` (sdkId `SageMaker`, protocol `awsJson1_1`), from the Smithy model. Nested types link to `shapes-N.md`.

Generated example (not in the official docs): the request line of `UpdateHub`, built from the `awsJson1_1` protocol (`X-Amz-Target: <service>.<operation>`); no values or body.

```http
POST / HTTP/1.1
X-Amz-Target: SageMaker.UpdateHub
```

## Options / Props

### `UpdateHub`

- Update a hub.
- HTTP: `POST /` with `X-Amz-Target: SageMaker.UpdateHub`
- CLI: `aws sagemaker update-hub`
- boto3: `update_hub` (client `sagemaker`)
- IAM actions: `sagemaker:UpdateHub`

Request (`UpdateHubRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `HubName` | string | yes | pattern `^(arn:[a-z0-9-\.]{1,63}:sagemaker:\w+(?:-\w+)+:(\d{12}\|aws):hub\/)?[a-zA-Z0-9](-*[a-zA-Z0-9]){0,62}$` | The name of the hub to update. |
| `HubDescription` | string | no | length 0..1023; pattern `.*` | A description of the updated hub. |
| `HubDisplayName` | string | no | length 0..255; pattern `.*` | The display name of the hub. |
| `HubSearchKeywords` | list<string> | no | length 0..50 | The searchable keywords for the hub. |

Response (`UpdateHubResponse`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `HubArn` | string | length 0..255; pattern `.*` | The Amazon Resource Name (ARN) of the updated hub. |

Errors: [`ResourceNotFound`](shapes-8.md#resourcenotfound)

### `UpdateHubContent`

- Updates SageMaker hub content (either a `Model` or `Notebook` resource).<br>You can update the metadata that describes the resource. In addition to the required request fields, specify at least one of the following fields to update:<br>- `HubContentDescription`<br>- `HubContentDisplayName`<br>- `HubContentMarkdown`<br>- `HubContentSearchKeywords`<br>- `SupportStatus`<br>For more information about hubs, see [Private curated hubs for foundation model access control in JumpStart](https://docs.aws.amazon.com/sagemaker/latest/dg/jumpstart-curated-hubs.html).<br>Note:<br>If you want to update a `ModelReference` resource in your hub, use the `UpdateHubContentResource` API instead.
- HTTP: `POST /` with `X-Amz-Target: SageMaker.UpdateHubContent`
- CLI: `aws sagemaker update-hub-content`
- boto3: `update_hub_content` (client `sagemaker`)
- IAM actions: `sagemaker:UpdateHubContent`

Request (`UpdateHubContentRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `HubName` | string | yes | pattern `^(arn:[a-z0-9-\.]{1,63}:sagemaker:\w+(?:-\w+)+:(\d{12}\|aws):hub\/)?[a-zA-Z0-9](-*[a-zA-Z0-9]){0,62}$` | The name of the SageMaker hub that contains the hub content you want to update. You can optionally use the hub ARN instead. |
| `HubContentName` | string | yes | length 0..63; pattern `^[a-zA-Z0-9](-*[a-zA-Z0-9]){0,62}$` | The name of the hub content resource that you want to update. |
| `HubContentType` | [HubContentType](shapes-4.md#hubcontenttype) | yes |  | The content type of the resource that you want to update. Only specify a `Model` or `Notebook` resource for this API. To update a `ModelReference`, use the `UpdateHubContentReference` API instead. |
| `HubContentVersion` | string | yes | length 5..14; pattern `^\d{1,4}.\d{1,4}.\d{1,4}$` | The hub content version that you want to update. For example, if you have two versions of a resource in your hub, you can update the second version. |
| `HubContentDisplayName` | string | no | length 0..255; pattern `.*` | The display name of the hub content. |
| `HubContentDescription` | string | no | length 0..1023; pattern `.*` | The description of the hub content. |
| `HubContentMarkdown` | string | no | length 0..170391 | A string that provides a description of the hub content. This string can include links, tables, and standard markdown formatting. |
| `HubContentSearchKeywords` | list<string> | no | length 0..50 | The searchable keywords of the hub content. |
| `SupportStatus` | [HubContentSupportStatus](shapes-4.md#hubcontentsupportstatus) | no |  | Indicates the current status of the hub content resource. |

Response (`UpdateHubContentResponse`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `HubArn` | string | length 0..255; pattern `.*` | The ARN of the private model hub that contains the updated hub content. |
| `HubContentArn` | string | length 0..255; pattern `.*` | The ARN of the hub content resource that was updated. |

Errors: [`ResourceInUse`](shapes-8.md#resourceinuse), [`ResourceNotFound`](shapes-8.md#resourcenotfound)

### `UpdateHubContentReference`

- Updates the contents of a SageMaker hub for a `ModelReference` resource. A `ModelReference` allows you to access public SageMaker JumpStart models from within your private hub.<br>When using this API, you can update the `MinVersion` field for additional flexibility in the model version. You shouldn't update any additional fields when using this API, because the metadata in your private hub should match the public JumpStart model's metadata.<br>Note:<br>If you want to update a `Model` or `Notebook` resource in your hub, use the `UpdateHubContent` API instead.<br>For more information about adding model references to your hub, see [Add models to a private hub](https://docs.aws.amazon.com/sagemaker/latest/dg/jumpstart-curated-hubs-admin-guide-add-models.html).
- HTTP: `POST /` with `X-Amz-Target: SageMaker.UpdateHubContentReference`
- CLI: `aws sagemaker update-hub-content-reference`
- boto3: `update_hub_content_reference` (client `sagemaker`)
- IAM actions: `sagemaker:UpdateHubContentReference`

Request (`UpdateHubContentReferenceRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `HubName` | string | yes | pattern `^(arn:[a-z0-9-\.]{1,63}:sagemaker:\w+(?:-\w+)+:(\d{12}\|aws):hub\/)?[a-zA-Z0-9](-*[a-zA-Z0-9]){0,62}$` | The name of the SageMaker hub that contains the hub content you want to update. You can optionally use the hub ARN instead. |
| `HubContentName` | string | yes | length 0..63; pattern `^[a-zA-Z0-9](-*[a-zA-Z0-9]){0,62}$` | The name of the hub content resource that you want to update. |
| `HubContentType` | [HubContentType](shapes-4.md#hubcontenttype) | yes |  | The content type of the resource that you want to update. Only specify a `ModelReference` resource for this API. To update a `Model` or `Notebook` resource, use the `UpdateHubContent` API instead. |
| `MinVersion` | string | no | length 5..14; pattern `^\d{1,4}.\d{1,4}.\d{1,4}$` | The minimum hub content version of the referenced model that you want to use. The minimum version must be older than the latest available version of the referenced model. To support all versions of a model, set the value to `1.0.0`. |

Response (`UpdateHubContentReferenceResponse`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `HubArn` | string | length 0..255; pattern `.*` | The ARN of the private model hub that contains the updated hub content. |
| `HubContentArn` | string | length 0..255; pattern `.*` | The ARN of the hub content resource that was updated. |

Errors: [`ResourceInUse`](shapes-8.md#resourceinuse), [`ResourceNotFound`](shapes-8.md#resourcenotfound)

### `UpdateImage`

- Updates the properties of a SageMaker AI image. To change the image's tags, use the [AddTags](https://docs.aws.amazon.com/sagemaker/latest/APIReference/API_AddTags.html) and [DeleteTags](https://docs.aws.amazon.com/sagemaker/latest/APIReference/API_DeleteTags.html) APIs.
- HTTP: `POST /` with `X-Amz-Target: SageMaker.UpdateImage`
- CLI: `aws sagemaker update-image`
- boto3: `update_image` (client `sagemaker`)
- IAM actions: `sagemaker:UpdateImage`, `iam:PassRole`

Request (`UpdateImageRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `DeleteProperties` | list<string> | no | length 0..2 | A list of properties to delete. Only the `Description` and `DisplayName` properties can be deleted. |
| `Description` | string | no | length 1..512; pattern `.*` | The new description for the image. |
| `DisplayName` | string | no | length 1..128; pattern `^\S(.*\S)?$` | The new display name for the image. |
| `ImageName` | string | yes | length 1..63; pattern `^[a-zA-Z0-9]([-.]?[a-zA-Z0-9]){0,62}$` | The name of the image to update. |
| `RoleArn` | string | no | length 20..2048; pattern `^arn:aws[a-z\-]*:iam::\d{12}:role/?[a-zA-Z_0-9+=,.@\-_/]+$` | The new ARN for the IAM role that enables Amazon SageMaker AI to perform tasks on your behalf. |

Response (`UpdateImageResponse`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `ImageArn` | string | length 0..256; pattern `^arn:aws(-[\w]+)*:sagemaker:.+:[0-9]{12}:image/[a-zA-Z0-9]([-.]?[a-zA-Z0-9])*$` | The ARN of the image. |

Errors: [`ResourceInUse`](shapes-8.md#resourceinuse), [`ResourceNotFound`](shapes-8.md#resourcenotfound)

### `UpdateImageVersion`

- Updates the properties of a SageMaker AI image version.
- HTTP: `POST /` with `X-Amz-Target: SageMaker.UpdateImageVersion`
- CLI: `aws sagemaker update-image-version`
- boto3: `update_image_version` (client `sagemaker`)
- IAM actions: `sagemaker:UpdateImageVersion`

Request (`UpdateImageVersionRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `ImageName` | string | yes | length 1..63; pattern `^[a-zA-Z0-9]([-.]?[a-zA-Z0-9]){0,62}$` | The name of the image. |
| `Alias` | string | no | length 1..128; pattern `^(?!^[.-])^([a-zA-Z0-9-_.]+)$` | The alias of the image version. |
| `Version` | integer | no | range 0.. | The version of the image. |
| `AliasesToAdd` | list<string> | no |  | A list of aliases to add. |
| `AliasesToDelete` | list<string> | no |  | A list of aliases to delete. |
| `VendorGuidance` | [VendorGuidance](shapes-11.md#vendorguidance) | no |  | The availability of the image version specified by the maintainer.<br>- `NOT_PROVIDED`: The maintainers did not provide a status for image version stability.<br>- `STABLE`: The image version is stable.<br>- `TO_BE_ARCHIVED`: The image version is set to be archived. Custom image versions that are set to be archived are automatically archived after three months.<br>- `ARCHIVED`: The image version is archived. Archived image versions are not searchable and are no longer actively supported. |
| `JobType` | [JobType](shapes-5.md#jobtype) | no |  | Indicates SageMaker AI job type compatibility.<br>- `TRAINING`: The image version is compatible with SageMaker AI training jobs.<br>- `INFERENCE`: The image version is compatible with SageMaker AI inference jobs.<br>- `NOTEBOOK_KERNEL`: The image version is compatible with SageMaker AI notebook kernels. |
| `MLFramework` | string | no | length 1..128; pattern `^[a-zA-Z]+ ?\d+\.\d+(\.\d+)?$` | The machine learning framework vended in the image version. |
| `ProgrammingLang` | string | no | length 1..128; pattern `^[a-zA-Z]+ ?\d+\.\d+(\.\d+)?$` | The supported programming language and its version. |
| `Processor` | [Processor](shapes-8.md#processor) | no |  | Indicates CPU or GPU compatibility.<br>- `CPU`: The image version is compatible with CPU.<br>- `GPU`: The image version is compatible with GPU. |
| `Horovod` | boolean | no |  | Indicates Horovod compatibility. |
| `ReleaseNotes` | string | no | length 1..255; pattern `.*` | The maintainer description of the image version. |

Response (`UpdateImageVersionResponse`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `ImageVersionArn` | string | length 0..256; pattern `^(arn:aws(-[\w]+)*:sagemaker:.+:[0-9]{12}:image-version/[a-z0-9]([-.]?[a-z0-9])*/[0-9]+\|None)$` | The ARN of the image version. |

Errors: [`ResourceInUse`](shapes-8.md#resourceinuse), [`ResourceNotFound`](shapes-8.md#resourcenotfound)

### `UpdateInferenceComponent`

- Updates an inference component.
- HTTP: `POST /` with `X-Amz-Target: SageMaker.UpdateInferenceComponent`
- CLI: `aws sagemaker update-inference-component`
- boto3: `update_inference_component` (client `sagemaker`)
- IAM actions: `sagemaker:UpdateInferenceComponent`

Request (`UpdateInferenceComponentInput`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `InferenceComponentName` | string | yes | length 0..63; pattern `^[a-zA-Z0-9]([\-a-zA-Z0-9]*[a-zA-Z0-9])?$` | The name of the inference component. |
| `Specification` | [InferenceComponentSpecification](shapes-8.md#inferencecomponentspecification) | no |  | Details about the resources to deploy with this inference component, including the model, container, and compute resources. |
| `Specifications` | list<[InferenceComponentSpecification](shapes-8.md#inferencecomponentspecification)> | no | length 1..5 | A list of specification objects for the inference component, one per instance type. Use this parameter when you want to specify different model or resource configurations for the inference component on each instance type. You can use either this parameter or the singular `Specification` parameter, but not both. |
| `RuntimeConfig` | [InferenceComponentRuntimeConfig](shapes-4.md#inferencecomponentruntimeconfig) | no |  | Runtime settings for a model that is deployed with an inference component. |
| `DeploymentConfig` | [InferenceComponentDeploymentConfig](shapes-4.md#inferencecomponentdeploymentconfig) | no |  | The deployment configuration for the inference component. The configuration contains the desired deployment strategy and rollback settings. |

Response (`UpdateInferenceComponentOutput`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `InferenceComponentArn` | string | length 20..2048 | The Amazon Resource Name (ARN) of the inference component. |

Errors: [`ResourceLimitExceeded`](shapes-8.md#resourcelimitexceeded)

### `UpdateInferenceComponentRuntimeConfig`

- Runtime settings for a model that is deployed with an inference component.
- HTTP: `POST /` with `X-Amz-Target: SageMaker.UpdateInferenceComponentRuntimeConfig`
- CLI: `aws sagemaker update-inference-component-runtime-config`
- boto3: `update_inference_component_runtime_config` (client `sagemaker`)
- IAM actions: `sagemaker:UpdateInferenceComponentRuntimeConfig`

Request (`UpdateInferenceComponentRuntimeConfigInput`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `InferenceComponentName` | string | yes | length 0..63; pattern `^[a-zA-Z0-9]([\-a-zA-Z0-9]*[a-zA-Z0-9])?$` | The name of the inference component to update. |
| `DesiredRuntimeConfig` | [InferenceComponentRuntimeConfig](shapes-4.md#inferencecomponentruntimeconfig) | yes |  | Runtime settings for a model that is deployed with an inference component. |

Response (`UpdateInferenceComponentRuntimeConfigOutput`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `InferenceComponentArn` | string | length 20..2048 | The Amazon Resource Name (ARN) of the inference component. |

Errors: [`ResourceLimitExceeded`](shapes-8.md#resourcelimitexceeded)

### `UpdateInferenceExperiment`

- Updates an inference experiment that you created. The status of the inference experiment has to be either `Created`, `Running`. For more information on the status of an inference experiment, see [DescribeInferenceExperiment](https://docs.aws.amazon.com/sagemaker/latest/APIReference/API_DescribeInferenceExperiment.html).
- HTTP: `POST /` with `X-Amz-Target: SageMaker.UpdateInferenceExperiment`
- CLI: `aws sagemaker update-inference-experiment`
- boto3: `update_inference_experiment` (client `sagemaker`)
- IAM actions: `sagemaker:UpdateInferenceExperiment`

Request (`UpdateInferenceExperimentRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Name` | string | yes | length 1..120; pattern `^[a-zA-Z0-9](-*[a-zA-Z0-9]){0,119}$` | The name of the inference experiment to be updated. |
| `Schedule` | [InferenceExperimentSchedule](shapes-5.md#inferenceexperimentschedule) | no |  | The duration for which the inference experiment will run. If the status of the inference experiment is `Created`, then you can update both the start and end dates. If the status of the inference experiment is `Running`, then you can update only the end date. |
| `Description` | string | no | length 0..1024; pattern `.*` | The description of the inference experiment. |
| `ModelVariants` | list<[ModelVariantConfig](shapes-8.md#modelvariantconfig)> | no | length 1..2 | An array of `ModelVariantConfig` objects. There is one for each variant, whose infrastructure configuration you want to update. |
| `DataStorageConfig` | [InferenceExperimentDataStorageConfig](shapes-5.md#inferenceexperimentdatastorageconfig) | no |  | The Amazon S3 location and configuration for storing inference request and response data. |
| `ShadowModeConfig` | [ShadowModeConfig](shapes-9.md#shadowmodeconfig) | no |  | The configuration of `ShadowMode` inference experiment type. Use this field to specify a production variant which takes all the inference requests, and a shadow variant to which Amazon SageMaker replicates a percentage of the inference requests. For the shadow variant also specify the percentage of requests that Amazon SageMaker replicates. |

Response (`UpdateInferenceExperimentResponse`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `InferenceExperimentArn` | string | length 0..256; pattern `^arn:aws[a-z\-]*:sagemaker:[a-z0-9\-]*:[0-9]{12}:inference-experiment/` | The ARN of the updated inference experiment. |

Errors: [`ConflictException`](shapes-3.md#conflictexception), [`ResourceNotFound`](shapes-8.md#resourcenotfound)

### `UpdateInferenceRouter`

- Updates the routing targets of an inference router. The routing targets that you specify replace all of the router's existing routing targets. To change one routing target, call [DescribeInferenceRouter](https://docs.aws.amazon.com/sagemaker/latest/APIReference/API_DescribeInferenceRouter.html), edit the routing targets, and send all of them.<br>The update is applied in full or not at all, and each request uses either the previous configuration or the new one. Updates typically take effect within about 2 minutes.<br>If the router is being created, updated, or deleted, or another request changes it at the same time, you get a `ConflictException`. Describe the router, and then send your update again.
- HTTP: `POST /` with `X-Amz-Target: SageMaker.UpdateInferenceRouter`
- CLI: `aws sagemaker update-inference-router`
- boto3: `update_inference_router` (client `sagemaker`)
- IAM actions: `sagemaker:UpdateInferenceRouter`
- Idempotent

Request (`UpdateInferenceRouterInput`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `InferenceRouterName` | string | yes | length 1..63; pattern `^[a-zA-Z0-9](-*[a-zA-Z0-9]){0,62}$` | The name of the inference router to update. |
| `RoutingTargets` | list<[RoutingTarget](shapes-9.md#routingtarget)> | yes | length 1..20 | The complete list of routing targets for the inference router. To remove the last routing target, delete the router. |

Response (`UpdateInferenceRouterOutput`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `InferenceRouterArn` | string | length 20..2048; pattern `^arn:aws[a-z-]*:sagemaker:[a-z0-9-]+:[0-9]{12}:inference-router/[a-zA-Z0-9](-*[a-zA-Z0-9]){0,62}$` | The Amazon Resource Name (ARN) of the inference router. |

Errors: [`ConflictException`](shapes-3.md#conflictexception), [`ResourceLimitExceeded`](shapes-8.md#resourcelimitexceeded), [`ResourceNotFound`](shapes-8.md#resourcenotfound)

### `UpdateMlflowApp`

- Updates an MLflow App.
- HTTP: `POST /` with `X-Amz-Target: SageMaker.UpdateMlflowApp`
- CLI: `aws sagemaker update-mlflow-app`
- boto3: `update_mlflow_app` (client `sagemaker`)
- IAM actions: `sagemaker:UpdateMlflowApp`

Request (`UpdateMlflowAppRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Arn` | string | yes | length 1..128; pattern `^arn:aws[a-z\-]*:sagemaker:[a-z0-9\-]*:[0-9]{12}:mlflow-app/` | The ARN of the MLflow App to update. |
| `Name` | string | no | length 1..256; pattern `^[a-zA-Z0-9](-*[a-zA-Z0-9]){0,255}$` | The name of the MLflow App to update. |
| `ArtifactStoreUri` | string | no | length 0..1024; pattern `^(https\|s3)://([^/]+)/?(.*)$` | The new S3 URI for the general purpose bucket to use as the artifact store for the MLflow App. |
| `ModelRegistrationMode` | [ModelRegistrationMode](shapes-6.md#modelregistrationmode) | no |  | Whether to enable or disable automatic registration of new MLflow models to the SageMaker Model Registry. To enable automatic model registration, set this value to `AutoModelRegistrationEnabled`. To disable automatic model registration, set this value to `AutoModelRegistrationDisabled`. If not specified, `AutomaticModelRegistration` defaults to `AutoModelRegistrationEnabled` |
| `WeeklyMaintenanceWindowStart` | string | no | length 0..9; pattern `^(Mon\|Tue\|Wed\|Thu\|Fri\|Sat\|Sun):([01]\d\|2[0-3]):([0-5]\d)$` | The new weekly maintenance window start day and time to update. The maintenance window day and time should be in Coordinated Universal Time (UTC) 24-hour standard time. For example: TUE:03:30. |
| `DefaultDomainIdList` | list<string> | no |  | List of SageMaker Domain IDs for which this MLflow App is the default. |
| `AccountDefaultStatus` | [AccountDefaultStatus](shapes-1.md#accountdefaultstatus) | no |  | Indicates whether this this MLflow App is the default for the account. |
| `AccessControlConfiguration` | [AccessControlConfiguration](shapes-1.md#accesscontrolconfiguration) | no |  | Specifies the fine-grained access control (FGAC) configuration for the MLflow App. Use this parameter to enable or disable FGAC, or to change the Platform Admin. Enable FGAC when you need to control which IAM principals can access specific MLflow resources in the app. If you disable FGAC, the app stops enforcing permissions. If you re-enable FGAC, the app enforces the permissions that you configured before you disabled it. |

Response (`UpdateMlflowAppResponse`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `Arn` | string | length 1..128; pattern `^arn:aws[a-z\-]*:sagemaker:[a-z0-9\-]*:[0-9]{12}:mlflow-app/` | The ARN of the updated MLflow App. |

Errors: [`ConflictException`](shapes-3.md#conflictexception), [`ResourceNotFound`](shapes-8.md#resourcenotfound)

### `UpdateMlflowTrackingServer`

- Updates properties of an existing MLflow Tracking Server.
- HTTP: `POST /` with `X-Amz-Target: SageMaker.UpdateMlflowTrackingServer`
- CLI: `aws sagemaker update-mlflow-tracking-server`
- boto3: `update_mlflow_tracking_server` (client `sagemaker`)
- IAM actions: `sagemaker:UpdateMlflowTrackingServer`

Request (`UpdateMlflowTrackingServerRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `TrackingServerName` | string | yes | length 1..256; pattern `^[a-zA-Z0-9](-*[a-zA-Z0-9]){0,255}$` | The name of the MLflow Tracking Server to update. |
| `ArtifactStoreUri` | string | no | length 0..1024; pattern `^(https\|s3)://([^/]+)/?(.*)$` | The new S3 URI for the general purpose bucket to use as the artifact store for the MLflow Tracking Server. |
| `TrackingServerSize` | [TrackingServerSize](shapes-10.md#trackingserversize) | no |  | The new size for the MLflow Tracking Server. |
| `AutomaticModelRegistration` | boolean | no |  | Whether to enable or disable automatic registration of new MLflow models to the SageMaker Model Registry. To enable automatic model registration, set this value to `True`. To disable automatic model registration, set this value to `False`. If not specified, `AutomaticModelRegistration` defaults to `False` |
| `WeeklyMaintenanceWindowStart` | string | no | length 0..9; pattern `^(Mon\|Tue\|Wed\|Thu\|Fri\|Sat\|Sun):([01]\d\|2[0-3]):([0-5]\d)$` | The new weekly maintenance window start day and time to update. The maintenance window day and time should be in Coordinated Universal Time (UTC) 24-hour standard time. For example: TUE:03:30. |
| `S3BucketOwnerAccountId` | string | no | length 12..12; pattern `^\d+$` | The new expected Amazon Web Services account ID that owns the Amazon S3 bucket for artifact storage. |
| `S3BucketOwnerVerification` | boolean | no |  | Whether to enable or disable Amazon S3 Bucket Owenrship Verifaction whenever the MLflow Tracking Server interacts with Amazon Amazon S3. |

Response (`UpdateMlflowTrackingServerResponse`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `TrackingServerArn` | string | length 0..2048; pattern `^arn:aws[a-z\-]*:sagemaker:[a-z0-9\-]*:[0-9]{12}:mlflow-tracking-server/` | The ARN of the updated MLflow Tracking Server. |

Errors: [`ConflictException`](shapes-3.md#conflictexception), [`ResourceLimitExceeded`](shapes-8.md#resourcelimitexceeded), [`ResourceNotFound`](shapes-8.md#resourcenotfound)

### `UpdateModelCard`

- Update an Amazon SageMaker Model Card.<br>Important:<br>You cannot update both model card content and model card status in a single call.
- HTTP: `POST /` with `X-Amz-Target: SageMaker.UpdateModelCard`
- CLI: `aws sagemaker update-model-card`
- boto3: `update_model_card` (client `sagemaker`)
- IAM actions: `sagemaker:UpdateModelCard`

Request (`UpdateModelCardRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `ModelCardName` | string | yes | length 1..256; pattern `^(arn:aws[a-z\-]*:sagemaker:[a-z0-9\-]*:[0-9]{12}:model-card/.*)?([a-zA-Z0-9](-*[a-zA-Z0-9]){0,62})$` | The name or Amazon Resource Name (ARN) of the model card to update. |
| `Content` | string | no | length 0..100000; pattern `.*`; sensitive | The updated model card content. Content must be in [model card JSON schema](https://docs.aws.amazon.com/sagemaker/latest/dg/model-cards.html#model-cards-json-schema) and provided as a string.<br>When updating model card content, be sure to include the full content and not just updated content. |
| `ModelCardStatus` | [ModelCardStatus](shapes-6.md#modelcardstatus) | no |  | The approval status of the model card within your organization. Different organizations might have different criteria for model card review and approval.<br>- `Draft`: The model card is a work in progress.<br>- `PendingReview`: The model card is pending review.<br>- `Approved`: The model card is approved.<br>- `Archived`: The model card is archived. No more updates should be made to the model card, but it can still be exported. |

Response (`UpdateModelCardResponse`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `ModelCardArn` | string | length 0..256; pattern `^arn:aws[a-z\-]*:sagemaker:[a-z0-9\-]{9,16}:[0-9]{12}:model-card/[a-zA-Z0-9](-*[a-zA-Z0-9]){0,62}$` | The Amazon Resource Name (ARN) of the updated model card. |

Errors: [`ConflictException`](shapes-3.md#conflictexception), [`ResourceLimitExceeded`](shapes-8.md#resourcelimitexceeded), [`ResourceNotFound`](shapes-8.md#resourcenotfound)

### `UpdateModelMonitorConfig`

- Updates a model monitor configuration. Parameters that you don't specify keep their current values. If another request modifies the configuration at the same time, you get a `ConflictException`.<br>The operation runs synchronously and is idempotent. If you retry the request with the same `ClientToken`, you get the result of the original request.
- HTTP: `POST /` with `X-Amz-Target: SageMaker.UpdateModelMonitorConfig`
- CLI: `aws sagemaker update-model-monitor-config`
- boto3: `update_model_monitor_config` (client `sagemaker`)
- IAM actions: `sagemaker:UpdateModelMonitorConfig`, `iam:PassRole`

Request (`UpdateModelMonitorConfigRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `ModelMonitorConfigNameOrArn` | string | yes | length 1..2048; pattern `^(arn:aws[a-z\-]*:sagemaker:[a-z0-9\-]*:[0-9]{12}:model-monitor-config/\S+\|[a-zA-Z][a-zA-Z0-9-_]{0,127})$` | The name or Amazon Resource Name (ARN) of the model monitor configuration. Specify one of the following:<br>- The name of the model monitor configuration.<br>- The Amazon Resource Name (ARN) of the model monitor configuration. |
| `EvaluationConfig` | [EvaluationConfig](shapes-6.md#evaluationconfig) | no |  | The evaluation monitoring settings. The settings that you specify replace the current evaluation settings. If you omit this parameter, the current value doesn't change. |
| `ScheduleConfig` | [ModelMonitorScheduleConfig](shapes-6.md#modelmonitorscheduleconfig) | no |  | The schedule on which the model monitor configuration runs. If you omit this parameter, the current value doesn't change. |
| `RoleArn` | string | no | length 20..2048; pattern `^arn:aws[a-z\-]*:iam::\d{12}:role/?[a-zA-Z_0-9+=,.@\-_/]+$` | The Amazon Resource Name (ARN) of the IAM role that the model monitor configuration uses. If you omit this parameter, the current value doesn't change. |
| `Enabled` | boolean | no |  | Specifies whether the model monitor configuration is enabled. Use this parameter to pause or resume the configuration.<br>- `true` - Resume the configuration. The status becomes `Active`, and the configuration runs on its schedule.<br>- `false` - Pause the configuration. The status becomes `Inactive`. The configuration keeps its schedule but doesn't run.<br>If you omit this parameter, the configuration stays enabled or disabled as it is. You can enable or disable a configuration only when its status is `Active` or `Inactive`. Otherwise, you get a `ConflictException`. |
| `ClientToken` | string | no | length 1..64; pattern `^[\x21-\x7E]+$` | A unique, case-sensitive identifier that you provide to ensure that the operation completes no more than one time. If you retry a request with the same client token, you get the result of the original request and no error. |

Response (`UpdateModelMonitorConfigResponse`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `ModelMonitorConfigArn` | string | length 20..2048; pattern `^arn:aws[a-z\-]*:sagemaker:[a-z0-9\-]*:[0-9]{12}:model-monitor-config/\S+$` | The Amazon Resource Name (ARN) of the model monitor configuration. |
| `Version` | long | range 1.. | The version of the model monitor configuration after the update is applied. |
| `Status` | [ModelMonitorConfigStatus](shapes-6.md#modelmonitorconfigstatus) |  | The status of the model monitor configuration after the update is applied: `Active` if the configuration is enabled, or `Inactive` if it's disabled. Use this field to confirm that a pause or resume took effect. |

Errors: [`ConflictException`](shapes-3.md#conflictexception), [`ResourceNotFound`](shapes-8.md#resourcenotfound)

### `UpdateModelPackage`

- Updates a versioned model.
- HTTP: `POST /` with `X-Amz-Target: SageMaker.UpdateModelPackage`
- CLI: `aws sagemaker update-model-package`
- boto3: `update_model_package` (client `sagemaker`)
- IAM actions: `sagemaker:UpdateModelPackage`

Request (`UpdateModelPackageInput`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `ModelPackageArn` | string | yes | length 1..2048; pattern `^arn:aws[a-z\-]*:sagemaker:[a-z0-9\-]{9,16}:[0-9]{12}:model-package/[\S]{1,2048}$` | The Amazon Resource Name (ARN) of the model package. |
| `ModelApprovalStatus` | [ModelApprovalStatus](shapes-6.md#modelapprovalstatus) | no |  | The approval status of the model. |
| `ModelPackageRegistrationType` | [ModelPackageRegistrationType](shapes-6.md#modelpackageregistrationtype) | no |  | The package registration type of the model package input. |
| `ApprovalDescription` | string | no | length 0..1024; pattern `.*` | A description for the approval status of the model. |
| `CustomerMetadataProperties` | map<string, string> | no | length 1..50 | The metadata properties associated with the model package versions. |
| `CustomerMetadataPropertiesToRemove` | list<string> | no |  | The metadata properties associated with the model package versions to remove. |
| `AdditionalInferenceSpecificationsToAdd` | list<[AdditionalInferenceSpecificationDefinition](shapes-11.md#additionalinferencespecificationdefinition)> | no | length 1..15 | An array of additional Inference Specification objects to be added to the existing array additional Inference Specification. Total number of additional Inference Specifications can not exceed 15. Each additional Inference Specification specifies artifacts based on this model package that can be used on inference endpoints. Generally used with SageMaker Neo to store the compiled artifacts. |
| `InferenceSpecification` | [InferenceSpecification](shapes-11.md#inferencespecification) | no |  | Specifies details about inference jobs that you can run with models based on this model package, including the following information:<br>- The Amazon ECR paths of containers that contain the inference code and model artifacts.<br>- The instance types that the model package supports for transform jobs and real-time endpoints used for inference.<br>- The input and output content formats that the model package supports for inference. |
| `SourceUri` | string | no | length 0..1024; pattern `^[\p{L}\p{M}\p{Z}\p{N}\p{P}]{0,1024}$` | The URI of the source for the model package. |
| `ModelCard` | [ModelPackageModelCard](shapes-6.md#modelpackagemodelcard) | no |  | The model card associated with the model package. Since `ModelPackageModelCard` is tied to a model package, it is a specific usage of a model card and its schema is simplified compared to the schema of `ModelCard`. The `ModelPackageModelCard` schema does not include `model_package_details`, and `model_overview` is composed of the `model_creator` and `model_artifact` properties. For more information about the model package model card schema, see [Model package model card schema](https://docs.aws.amazon.com/sagemaker/latest/dg/model-registry-details.html#model-card-schema). For more information about the model card associated with the model package, see [View the Details of a Model Version](https://docs.aws.amazon.com/sagemaker/latest/dg/model-registry-details.html). |
| `ModelLifeCycle` | [ModelLifeCycle](shapes-6.md#modellifecycle) | no |  | A structure describing the current state of the model in its life cycle. |
| `ClientToken` | string | no | length 1..36; pattern `^[a-zA-Z0-9-]+$` | A unique token that guarantees that the call to this API is idempotent. |

Response (`UpdateModelPackageOutput`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `ModelPackageArn` | string | length 1..2048; pattern `^arn:aws[a-z\-]*:sagemaker:[a-z0-9\-]{9,16}:[0-9]{12}:model-package/[\S]{1,2048}$` | The Amazon Resource Name (ARN) of the model. |

Errors: [`ConflictException`](shapes-3.md#conflictexception)

### `UpdateMonitoringAlert`

- Update the parameters of a model monitor alert.
- HTTP: `POST /` with `X-Amz-Target: SageMaker.UpdateMonitoringAlert`
- CLI: `aws sagemaker update-monitoring-alert`
- boto3: `update_monitoring_alert` (client `sagemaker`)
- IAM actions: `sagemaker:UpdateMonitoringAlert`

Request (`UpdateMonitoringAlertRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `MonitoringScheduleName` | string | yes | length 1..63; pattern `^[a-zA-Z0-9](-*[a-zA-Z0-9]){0,62}$` | The name of a monitoring schedule. |
| `MonitoringAlertName` | string | yes | length 1..63; pattern `^[a-zA-Z0-9](-*[a-zA-Z0-9]){0,62}$` | The name of a monitoring alert. |
| `DatapointsToAlert` | integer | yes | range 1..100 | Within `EvaluationPeriod`, how many execution failures will raise an alert. |
| `EvaluationPeriod` | integer | yes | range 1..100 | The number of most recent monitoring executions to consider when evaluating alert status. |

Response (`UpdateMonitoringAlertResponse`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `MonitoringScheduleArn` | string | length 0..256; pattern `.*` | The Amazon Resource Name (ARN) of the monitoring schedule. |
| `MonitoringAlertName` | string | length 1..63; pattern `^[a-zA-Z0-9](-*[a-zA-Z0-9]){0,62}$` | The name of a monitoring alert. |

Errors: [`ResourceLimitExceeded`](shapes-8.md#resourcelimitexceeded), [`ResourceNotFound`](shapes-8.md#resourcenotfound)

### `UpdateMonitoringSchedule`

- Updates a previously created schedule.
- HTTP: `POST /` with `X-Amz-Target: SageMaker.UpdateMonitoringSchedule`
- CLI: `aws sagemaker update-monitoring-schedule`
- boto3: `update_monitoring_schedule` (client `sagemaker`)
- IAM actions: `sagemaker:UpdateMonitoringSchedule`, `iam:PassRole`

Request (`UpdateMonitoringScheduleRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `MonitoringScheduleName` | string | yes | length 1..63; pattern `^[a-zA-Z0-9](-*[a-zA-Z0-9]){0,62}$` | The name of the monitoring schedule. The name must be unique within an Amazon Web Services Region within an Amazon Web Services account. |
| `MonitoringScheduleConfig` | [MonitoringScheduleConfig](shapes-12.md#monitoringscheduleconfig) | yes |  | The configuration object that specifies the monitoring schedule and defines the monitoring job. |

Response (`UpdateMonitoringScheduleResponse`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `MonitoringScheduleArn` | string | length 0..256; pattern `.*` | The Amazon Resource Name (ARN) of the monitoring schedule. |

Errors: [`ResourceLimitExceeded`](shapes-8.md#resourcelimitexceeded), [`ResourceNotFound`](shapes-8.md#resourcenotfound)

### `UpdateNotebookInstance`

- Updates a notebook instance. NotebookInstance updates include upgrading or downgrading the ML compute instance used for your notebook instance to accommodate changes in your workload requirements.<br>Note:<br>This API can attach lifecycle configurations to notebook instances. Lifecycle configuration scripts execute with root access and the notebook instance's IAM execution role privileges. Principals with this permission and access to lifecycle configurations can execute code with the execution role's credentials. See [Customize a Notebook Instance Using a Lifecycle Configuration Script](https://docs.aws.amazon.com/sagemaker/latest/dg/notebook-lifecycle-config.html) for security best practices.
- HTTP: `POST /` with `X-Amz-Target: SageMaker.UpdateNotebookInstance`
- CLI: `aws sagemaker update-notebook-instance`
- boto3: `update_notebook_instance` (client `sagemaker`)
- IAM actions: `sagemaker:UpdateNotebookInstance`, `iam:PassRole`

Request (`UpdateNotebookInstanceInput`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `NotebookInstanceName` | string | yes | length 0..63; pattern `^[a-zA-Z0-9](-*[a-zA-Z0-9])*$` | The name of the notebook instance to update. |
| `InstanceType` | [InstanceType](shapes-5.md#instancetype) | no |  | The Amazon ML compute instance type. |
| `IpAddressType` | [IPAddressType](shapes-4.md#ipaddresstype) | no |  | The IP address type for the notebook instance. Specify `ipv4` for IPv4-only connectivity or `dualstack` for both IPv4 and IPv6 connectivity. The notebook instance must be stopped before updating this setting. When you specify `dualstack`, the subnet must support IPv6 addressing. |
| `PlatformIdentifier` | string | no | length 0..20; pattern `^(notebook-al1-v1\|notebook-al2-v1\|notebook-al2-v2\|notebook-al2-v3\|notebook-al2023-v1\|notebook-al2023-v2)$` | The platform identifier of the notebook instance runtime environment. |
| `RoleArn` | string | no | length 20..2048; pattern `^arn:aws[a-z\-]*:iam::\d{12}:role/?[a-zA-Z_0-9+=,.@\-_/]+$` | The Amazon Resource Name (ARN) of the IAM role that SageMaker AI can assume to access the notebook instance. For more information, see [SageMaker AI Roles](https://docs.aws.amazon.com/sagemaker/latest/dg/sagemaker-roles.html).<br>Note:<br>To be able to pass this role to SageMaker AI, the caller of this API must have the `iam:PassRole` permission. |
| `LifecycleConfigName` | string | no | length 0..63; pattern `^[a-zA-Z0-9](-*[a-zA-Z0-9])*$` | The name of a lifecycle configuration to associate with the notebook instance. For information about lifestyle configurations, see [Step 2.1: (Optional) Customize a Notebook Instance](https://docs.aws.amazon.com/sagemaker/latest/dg/notebook-lifecycle-config.html). |
| `DisassociateLifecycleConfig` | boolean | no |  | Set to `true` to remove the notebook instance lifecycle configuration currently associated with the notebook instance. This operation is idempotent. If you specify a lifecycle configuration that is not associated with the notebook instance when you call this method, it does not throw an error. |
| `VolumeSizeInGB` | integer | no | range 5..16384 | The size, in GB, of the ML storage volume to attach to the notebook instance. The default value is 5 GB. ML storage volumes are encrypted, so SageMaker AI can't determine the amount of available free space on the volume. Because of this, you can increase the volume size when you update a notebook instance, but you can't decrease the volume size. If you want to decrease the size of the ML storage volume in use, create a new notebook instance with the desired size. |
| `DefaultCodeRepository` | string | no | length 1..1024; pattern `^https://([^/]+)/?(.*)$\|^[a-zA-Z0-9](-*[a-zA-Z0-9])*$` | The Git repository to associate with the notebook instance as its default code repository. This can be either the name of a Git repository stored as a resource in your account, or the URL of a Git repository in [Amazon Web Services CodeCommit](https://docs.aws.amazon.com/codecommit/latest/userguide/welcome.html) or in any other Git repository. When you open a notebook instance, it opens in the directory that contains this repository. For more information, see [Associating Git Repositories with SageMaker AI Notebook Instances](https://docs.aws.amazon.com/sagemaker/latest/dg/nbi-git-repo.html). |
| `AdditionalCodeRepositories` | list<string> | no | length 0..3 | An array of up to three Git repositories to associate with the notebook instance. These can be either the names of Git repositories stored as resources in your account, or the URL of Git repositories in [Amazon Web Services CodeCommit](https://docs.aws.amazon.com/codecommit/latest/userguide/welcome.html) or in any other Git repository. These repositories are cloned at the same level as the default repository of your notebook instance. For more information, see [Associating Git Repositories with SageMaker AI Notebook Instances](https://docs.aws.amazon.com/sagemaker/latest/dg/nbi-git-repo.html). |
| `AcceleratorTypes` | list<[NotebookInstanceAcceleratorType](shapes-7.md#notebookinstanceacceleratortype)> | no |  | This parameter is no longer supported. Elastic Inference (EI) is no longer available.<br>This parameter was used to specify a list of the EI instance types to associate with this notebook instance. |
| `DisassociateAcceleratorTypes` | boolean | no |  | This parameter is no longer supported. Elastic Inference (EI) is no longer available.<br>This parameter was used to specify a list of the EI instance types to remove from this notebook instance. |
| `DisassociateDefaultCodeRepository` | boolean | no |  | The name or URL of the default Git repository to remove from this notebook instance. This operation is idempotent. If you specify a Git repository that is not associated with the notebook instance when you call this method, it does not throw an error. |
| `DisassociateAdditionalCodeRepositories` | boolean | no |  | A list of names or URLs of the default Git repositories to remove from this notebook instance. This operation is idempotent. If you specify a Git repository that is not associated with the notebook instance when you call this method, it does not throw an error. |
| `RootAccess` | [RootAccess](shapes-9.md#rootaccess) | no |  | Whether root access is enabled or disabled for users of the notebook instance. The default value is `Enabled`.<br>Note:<br>If you set this to `Disabled`, users don't have root access on the notebook instance, but lifecycle configuration scripts still run with root permissions. |
| `InstanceMetadataServiceConfiguration` | [InstanceMetadataServiceConfiguration](shapes-5.md#instancemetadataserviceconfiguration) | no |  | Information on the IMDS configuration of the notebook instance |

Response (`UpdateNotebookInstanceOutput`):

(no members)

Errors: [`ResourceLimitExceeded`](shapes-8.md#resourcelimitexceeded)

### `UpdateNotebookInstanceLifecycleConfig`

- Updates a notebook instance lifecycle configuration created with the [CreateNotebookInstanceLifecycleConfig](https://docs.aws.amazon.com/sagemaker/latest/APIReference/API_CreateNotebookInstanceLifecycleConfig.html) API.<br>Note:<br>Updates to lifecycle configurations affect all notebook instances using that configuration upon their next start. Lifecycle configuration scripts execute with root access and the notebook instance's IAM execution role privileges. Grant this permission only to trusted principals. See [Customize a Notebook Instance Using a Lifecycle Configuration Script](https://docs.aws.amazon.com/sagemaker/latest/dg/notebook-lifecycle-config.html) for security best practices.
- HTTP: `POST /` with `X-Amz-Target: SageMaker.UpdateNotebookInstanceLifecycleConfig`
- CLI: `aws sagemaker update-notebook-instance-lifecycle-config`
- boto3: `update_notebook_instance_lifecycle_config` (client `sagemaker`)
- IAM actions: `sagemaker:UpdateNotebookInstanceLifecycleConfig`

Request (`UpdateNotebookInstanceLifecycleConfigInput`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `NotebookInstanceLifecycleConfigName` | string | yes | length 0..63; pattern `^[a-zA-Z0-9](-*[a-zA-Z0-9])*$` | The name of the lifecycle configuration. |
| `OnCreate` | list<[NotebookInstanceLifecycleHook](shapes-7.md#notebookinstancelifecyclehook)> | no | length 0..1 | The shell script that runs only once, when you create a notebook instance. The shell script must be a base64-encoded string. |
| `OnStart` | list<[NotebookInstanceLifecycleHook](shapes-7.md#notebookinstancelifecyclehook)> | no | length 0..1 | The shell script that runs every time you start a notebook instance, including when you create the notebook instance. The shell script must be a base64-encoded string. |

Response (`UpdateNotebookInstanceLifecycleConfigOutput`):

(no members)

Errors: [`ResourceLimitExceeded`](shapes-8.md#resourcelimitexceeded)

### `UpdatePartnerApp`

- Updates all of the SageMaker Partner AI Apps in an account.
- HTTP: `POST /` with `X-Amz-Target: SageMaker.UpdatePartnerApp`
- CLI: `aws sagemaker update-partner-app`
- boto3: `update_partner_app` (client `sagemaker`)
- IAM actions: `sagemaker:AddTags`, `sagemaker:UpdatePartnerApp`

Request (`UpdatePartnerAppRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Arn` | string | yes | length 1..128; pattern `^arn:aws[a-z\-]*:sagemaker:[a-z0-9\-]*:[0-9]{12}:partner-app\/app-[A-Z0-9]{12}$` | The ARN of the SageMaker Partner AI App to update. |
| `MaintenanceConfig` | [PartnerAppMaintenanceConfig](shapes-7.md#partnerappmaintenanceconfig) | no |  | Maintenance configuration settings for the SageMaker Partner AI App. |
| `Tier` | string | no | length 0..64; pattern `^(?!\s*$).+$` | Indicates the instance type and size of the cluster attached to the SageMaker Partner AI App. |
| `ApplicationConfig` | [PartnerAppConfig](shapes-9.md#partnerappconfig) | no |  | Configuration settings for the SageMaker Partner AI App. |
| `IdcConfig` | [IdcConfigInput](shapes-4.md#idcconfiginput) | no |  | Specifies the Amazon Web Services IAM Identity Center configuration for the SageMaker Partner AI App. Specify this parameter when `AuthType` is `IDC`. Apps that use `IAM` authorization don't use this parameter. |
| `AuthType` | [PartnerAppAuthType](shapes-7.md#partnerappauthtype) | no |  | The authorization type that users use to access the SageMaker Partner AI App. Use this parameter to migrate an existing SageMaker Partner AI App from `IAM` authorization to `IDC` authorization. Valid values:<br>- `IAM`: Users access the SageMaker Partner AI App with their Amazon Web Services IAM identity.<br>- `IDC`: Users access the SageMaker Partner AI App with their Amazon Web Services IAM Identity Center identity. Specify the Identity Center instance to use in `IdcConfig`. |
| `EnableIamSessionBasedIdentity` | boolean | no |  | When set to `TRUE`, the SageMaker Partner AI App sets the Amazon Web Services IAM session name or the authenticated IAM user as the identity of the SageMaker Partner AI App user. |
| `EnableAutoMinorVersionUpgrade` | boolean | no |  | When set to `TRUE`, the SageMaker Partner AI App is automatically upgraded to the latest minor version during the next scheduled maintenance window, if one is available. |
| `AppVersion` | string | no | length 0..64; pattern `^\d+\.\d+$` | The semantic version to upgrade the SageMaker Partner AI App to. Must be the same semantic version returned in the `AvailableUpgrade` field from `DescribePartnerApp`. Version skipping and downgrades are not supported. |
| `ClientToken` | string | no | length 1..36; pattern `^[a-zA-Z0-9-]+$` | A unique token that guarantees that the call to this API is idempotent. |
| `Tags` | list<[Tag](shapes-10.md#tag)> | no | length 0..50 | Each tag consists of a key and an optional value. Tag keys must be unique per resource. |

Response (`UpdatePartnerAppResponse`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `Arn` | string | length 1..128; pattern `^arn:aws[a-z\-]*:sagemaker:[a-z0-9\-]*:[0-9]{12}:partner-app\/app-[A-Z0-9]{12}$` | The ARN of the SageMaker Partner AI App that was updated. |

Errors: [`ConflictException`](shapes-3.md#conflictexception), [`ResourceNotFound`](shapes-8.md#resourcenotfound)

### `UpdatePipeline`

- Updates a pipeline.
- HTTP: `POST /` with `X-Amz-Target: SageMaker.UpdatePipeline`
- CLI: `aws sagemaker update-pipeline`
- boto3: `update_pipeline` (client `sagemaker`)
- IAM actions: `sagemaker:UpdatePipeline`, `iam:PassRole`

Request (`UpdatePipelineRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `PipelineName` | string | yes | length 1..256; pattern `^[a-zA-Z0-9](-*[a-zA-Z0-9]){0,255}$` | The name of the pipeline to update. |
| `PipelineDisplayName` | string | no | length 1..256; pattern `^[a-zA-Z0-9](-*[a-zA-Z0-9]){0,255}$` | The display name of the pipeline. |
| `PipelineDefinition` | string | no | length 1..1048576; pattern `(?:[ \r\n\t].*)*$` | The JSON pipeline definition. |
| `PipelineDefinitionS3Location` | [PipelineDefinitionS3Location](shapes-7.md#pipelinedefinitions3location) | no |  | The location of the pipeline definition stored in Amazon S3. If specified, SageMaker will retrieve the pipeline definition from this location. |
| `PipelineDescription` | string | no | length 0..3072; pattern `.*` | The description of the pipeline. |
| `RoleArn` | string | no | length 20..2048; pattern `^arn:aws[a-z\-]*:iam::\d{12}:role/?[a-zA-Z_0-9+=,.@\-_/]+$` | The Amazon Resource Name (ARN) that the pipeline uses to execute. |
| `ParallelismConfiguration` | [ParallelismConfiguration](shapes-7.md#parallelismconfiguration) | no |  | If specified, it applies to all executions of this pipeline by default. |
| `PipelineVersionAliases` | list<string> | no | length 0..10 | The aliases to assign to the new pipeline version that this update creates. You can specify aliases only when the update changes the pipeline definition. To change the aliases of an existing version, use `UpdatePipelineVersion`.<br>An alias must be unique within the pipeline. To move an alias from an existing version to the new version, first remove the alias from the existing version with `UpdatePipelineVersion`. |

Response (`UpdatePipelineResponse`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `PipelineArn` | string | length 0..2048; pattern `^arn:aws[a-z\-]*:sagemaker:[a-z0-9\-]*:([0-9]{12}\|aws):pipeline/` | The Amazon Resource Name (ARN) of the updated pipeline. |
| `PipelineVersionId` | long | range 1.. | The ID of the pipeline version. |

Errors: [`ConflictException`](shapes-3.md#conflictexception), [`ResourceNotFound`](shapes-8.md#resourcenotfound)

### `UpdatePipelineExecution`

- Updates a pipeline execution.
- HTTP: `POST /` with `X-Amz-Target: SageMaker.UpdatePipelineExecution`
- CLI: `aws sagemaker update-pipeline-execution`
- boto3: `update_pipeline_execution` (client `sagemaker`)
- IAM actions: `sagemaker:UpdatePipelineExecution`

Request (`UpdatePipelineExecutionRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `PipelineExecutionArn` | string | yes | length 0..2048; pattern `^arn:aws[a-z\-]*:sagemaker:[a-z0-9\-]*:[0-9]{12}:pipeline\/.*\/execution\/.*$` | The Amazon Resource Name (ARN) of the pipeline execution. |
| `PipelineExecutionDescription` | string | no | length 0..3072; pattern `.*` | The description of the pipeline execution. |
| `PipelineExecutionDisplayName` | string | no | length 1..82; pattern `^[a-zA-Z0-9](-*[a-zA-Z0-9]){0,81}$` | The display name of the pipeline execution. |
| `ParallelismConfiguration` | [ParallelismConfiguration](shapes-7.md#parallelismconfiguration) | no |  | This configuration, if specified, overrides the parallelism configuration of the parent pipeline for this specific run. |

Response (`UpdatePipelineExecutionResponse`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `PipelineExecutionArn` | string | length 0..2048; pattern `^arn:aws[a-z\-]*:sagemaker:[a-z0-9\-]*:[0-9]{12}:pipeline\/.*\/execution\/.*$` | The Amazon Resource Name (ARN) of the updated pipeline execution. |

Errors: [`ConflictException`](shapes-3.md#conflictexception), [`ResourceNotFound`](shapes-8.md#resourcenotfound)

### `UpdatePipelineVersion`

- Updates a pipeline version.
- HTTP: `POST /` with `X-Amz-Target: SageMaker.UpdatePipelineVersion`
- CLI: `aws sagemaker update-pipeline-version`
- boto3: `update_pipeline_version` (client `sagemaker`)
- IAM actions: `sagemaker:UpdatePipelineVersion`

Request (`UpdatePipelineVersionRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `PipelineArn` | string | yes | length 0..2048; pattern `^arn:aws[a-z\-]*:sagemaker:[a-z0-9\-]*:([0-9]{12}\|aws):pipeline/` | The Amazon Resource Name (ARN) of the pipeline. |
| `PipelineVersionId` | long | yes | range 1.. | The pipeline version ID to update. |
| `PipelineVersionDisplayName` | string | no | length 1..82; pattern `^[a-zA-Z0-9](-*[a-zA-Z0-9]){0,81}$` | The display name of the pipeline version. |
| `PipelineVersionDescription` | string | no | length 0..3072; pattern `.*` | The description of the pipeline version. |
| `PipelineVersionAliasOperations` | [AliasOperations](shapes-1.md#aliasoperations) | no |  | The aliases to add to or remove from the pipeline version. |

Response (`UpdatePipelineVersionResponse`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `PipelineArn` | string | length 0..2048; pattern `^arn:aws[a-z\-]*:sagemaker:[a-z0-9\-]*:([0-9]{12}\|aws):pipeline/` | The Amazon Resource Name (ARN) of the pipeline. |
| `PipelineVersionId` | long | range 1.. | The ID of the pipeline version. |

Errors: [`ConflictException`](shapes-3.md#conflictexception), [`ResourceNotFound`](shapes-8.md#resourcenotfound)

### `UpdateProject`

- Updates a machine learning (ML) project that is created from a template that sets up an ML pipeline from training to deploying an approved model.<br>Note:<br>You must not update a project that is in use. If you update the `ServiceCatalogProvisioningUpdateDetails` of a project that is active or being created, or updated, you may lose resources already created by the project.
- HTTP: `POST /` with `X-Amz-Target: SageMaker.UpdateProject`
- CLI: `aws sagemaker update-project`
- boto3: `update_project` (client `sagemaker`)
- IAM actions: `sagemaker:AddTags`, `sagemaker:UpdateProject`

Request (`UpdateProjectInput`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `ProjectName` | string | yes | length 1..32; pattern `^[a-zA-Z0-9](-*[a-zA-Z0-9]){0,31}$` | The name of the project. |
| `ProjectDescription` | string | no | length 0..1024; pattern `^[\p{L}\p{M}\p{Z}\p{S}\p{N}\p{P}]*$` | The description for the project. |
| `ServiceCatalogProvisioningUpdateDetails` | [ServiceCatalogProvisioningUpdateDetails](shapes-9.md#servicecatalogprovisioningupdatedetails) | no |  | The product ID and provisioning artifact ID to provision a service catalog. The provisioning artifact ID will default to the latest provisioning artifact ID of the product, if you don't provide the provisioning artifact ID. For more information, see [What is Amazon Web Services Service Catalog](https://docs.aws.amazon.com/servicecatalog/latest/adminguide/introduction.html). |
| `Tags` | list<[Tag](shapes-10.md#tag)> | no | length 0..50 | An array of key-value pairs. You can use tags to categorize your Amazon Web Services resources in different ways, for example, by purpose, owner, or environment. For more information, see [Tagging Amazon Web Services Resources](https://docs.aws.amazon.com/general/latest/gr/aws_tagging.html). In addition, the project must have tag update constraints set in order to include this parameter in the request. For more information, see [Amazon Web Services Service Catalog Tag Update Constraints](https://docs.aws.amazon.com/servicecatalog/latest/adminguide/constraints-resourceupdate.html). |
| `TemplateProvidersToUpdate` | list<[UpdateTemplateProvider](shapes-11.md#updatetemplateprovider)> | no | length 1..1 | The template providers to update in the project. |

Response (`UpdateProjectOutput`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `ProjectArn` | string | length 1..2048; pattern `^arn:aws[a-z\-]*:sagemaker:[a-z0-9\-]{9,16}:[0-9]{12}:project/[\S]{1,2048}$` | The Amazon Resource Name (ARN) of the project. |

Errors: [`ConflictException`](shapes-3.md#conflictexception)

### `UpdateSpace`

- Updates the settings of a space.<br>Note:<br>You can't edit the app type of a space in the `SpaceSettings`.
- HTTP: `POST /` with `X-Amz-Target: SageMaker.UpdateSpace`
- CLI: `aws sagemaker update-space`
- boto3: `update_space` (client `sagemaker`)
- IAM actions: `sagemaker:UpdateSpace`

Request (`UpdateSpaceRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `DomainId` | string | yes | length 0..63; pattern `^d-(-*[a-z0-9]){1,61}$` | The ID of the associated domain. |
| `SpaceName` | string | yes | length 0..63; pattern `^[a-zA-Z0-9](-*[a-zA-Z0-9]){0,62}$` | The name of the space. |
| `SpaceSettings` | [SpaceSettings](shapes-9.md#spacesettings) | no |  | A collection of space settings. |
| `SpaceDisplayName` | string | no | length 0..64; pattern `^(?!\s*$).+$` | The name of the space that appears in the Amazon SageMaker Studio UI. |

Response (`UpdateSpaceResponse`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `SpaceArn` | string | length 0..256; pattern `^arn:aws[a-z\-]*:sagemaker:[a-z0-9\-]*:[0-9]{12}:space/` | The space's Amazon Resource Name (ARN). |

Errors: [`ResourceInUse`](shapes-8.md#resourceinuse), [`ResourceLimitExceeded`](shapes-8.md#resourcelimitexceeded), [`ResourceNotFound`](shapes-8.md#resourcenotfound)

### `UpdateTrainingJob`

- Update a model training job to request a new Debugger profiling configuration or to change warm pool retention length.
- HTTP: `POST /` with `X-Amz-Target: SageMaker.UpdateTrainingJob`
- CLI: `aws sagemaker update-training-job`
- boto3: `update_training_job` (client `sagemaker`)
- IAM actions: `sagemaker:UpdateTrainingJob`

Request (`UpdateTrainingJobRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `TrainingJobName` | string | yes | length 1..63; pattern `^[a-zA-Z0-9](-*[a-zA-Z0-9]){0,62}$` | The name of a training job to update the Debugger profiling configuration. |
| `ProfilerConfig` | [ProfilerConfigForUpdate](shapes-8.md#profilerconfigforupdate) | no |  | Configuration information for Amazon SageMaker Debugger system monitoring, framework profiling, and storage paths. |
| `ProfilerRuleConfigurations` | list<[ProfilerRuleConfiguration](shapes-8.md#profilerruleconfiguration)> | no | length 0..20 | Configuration information for Amazon SageMaker Debugger rules for profiling system and framework metrics. |
| `ResourceConfig` | [ResourceConfigForUpdate](shapes-8.md#resourceconfigforupdate) | no |  | The training job `ResourceConfig` to update warm pool retention length. |
| `RemoteDebugConfig` | [RemoteDebugConfigForUpdate](shapes-8.md#remotedebugconfigforupdate) | no |  | Configuration for remote debugging while the training job is running. You can update the remote debugging configuration when the `SecondaryStatus` of the job is `Downloading` or `Training`.To learn more about the remote debugging functionality of SageMaker, see [Access a training container through Amazon Web Services Systems Manager (SSM) for remote debugging](https://docs.aws.amazon.com/sagemaker/latest/dg/train-remote-debugging.html). |

Response (`UpdateTrainingJobResponse`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `TrainingJobArn` | string | length 0..256; pattern `^arn:aws[a-z\-]*:sagemaker:[a-z0-9\-]*:[0-9]{12}:training-job/[a-zA-Z0-9](-*[a-zA-Z0-9]){0,62}$` | The Amazon Resource Name (ARN) of the training job. |

Errors: [`ResourceLimitExceeded`](shapes-8.md#resourcelimitexceeded), [`ResourceNotFound`](shapes-8.md#resourcenotfound)

### `UpdateTrainingPlan`

- Use this operation to update a training plan. You can update the target resources that the plan is associated with: add a target resource so that more than one type of workload can use the plan's capacity, or remove one. Specify the complete list of target resources that you want the plan to have. Your list must differ from the plan's current list by exactly one target resource.<br>When you add a target resource, the status of its association is `Pending` until the target resource can use the plan's capacity, and then `Active`. If the association fails, its status is `Failed`. To try again, call UpdateTrainingPlan with the same list. To check the status, call [DescribeTrainingPlan](https://docs.aws.amazon.com/sagemaker/latest/APIReference/API_DescribeTrainingPlan.html) and look at `ResourceAssociations`. To find which target resources a training plan offering supports, see `EligibleResources` in the response of [SearchTrainingPlanOfferings](https://docs.aws.amazon.com/sagemaker/latest/APIReference/API_SearchTrainingPlanOfferings.html).<br>The following rules apply:<br>- Only the account that owns the training plan can update it.<br>- The plan's status must be `Scheduled` (bought, and waiting for its start time) or `Active` (its capacity is available now).<br>- You can't remove the target resource that the plan was bought for.<br>- You can't change the target resources of an UltraServer plan.
- HTTP: `POST /` with `X-Amz-Target: SageMaker.UpdateTrainingPlan`
- CLI: `aws sagemaker update-training-plan`
- boto3: `update_training_plan` (client `sagemaker`)
- IAM actions: `sagemaker:UpdateTrainingPlan`

Request (`UpdateTrainingPlanRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `TrainingPlanArn` | string | yes | length 50..2048; pattern `^arn:aws[a-z\-]*:sagemaker:[a-z0-9\-]*:[0-9]{12}:training-plan/` | The Amazon Resource Name (ARN); of the training plan to update. |
| `TargetResources` | list<[SageMakerResourceName](shapes-9.md#sagemakerresourcename)> | yes | length 1.. | The complete list of target resources that you want the training plan to have. Include the plan's current target resources and add or remove exactly one target resource. |

Response (`UpdateTrainingPlanResponse`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `TrainingPlanArn` | string | length 50..2048; pattern `^arn:aws[a-z\-]*:sagemaker:[a-z0-9\-]*:[0-9]{12}:training-plan/` | The Amazon Resource Name (ARN); of the updated training plan. |
| `Status` | [TrainingPlanStatus](shapes-10.md#trainingplanstatus) |  | The current status of the training plan. |
| `TargetResources` | list<[SageMakerResourceName](shapes-9.md#sagemakerresourcename)> | length 1.. | The target resources that can use the training plan now. The first value is the target resource that the plan was bought for. A target resource that you just added appears here once it can use the plan's capacity. |
| `ResourceAssociations` | list<[ResourceAssociation](shapes-12.md#resourceassociation)> | length 0.. | The target resources associated with the training plan and the status of each association. |

Errors: [`ConflictException`](shapes-3.md#conflictexception), [`ResourceNotFound`](shapes-8.md#resourcenotfound)

### `UpdateTrial`

- Updates the display name of a trial.
- HTTP: `POST /` with `X-Amz-Target: SageMaker.UpdateTrial`
- CLI: `aws sagemaker update-trial`
- boto3: `update_trial` (client `sagemaker`)
- IAM actions: `sagemaker:UpdateTrial`

Request (`UpdateTrialRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `TrialName` | string | yes | length 1..120; pattern `^[a-zA-Z0-9](-*[a-zA-Z0-9]){0,119}$` | The name of the trial to update. |
| `DisplayName` | string | no | length 1..120; pattern `^[a-zA-Z0-9](-*[a-zA-Z0-9]){0,119}$` | The name of the trial as displayed. The name doesn't need to be unique. If `DisplayName` isn't specified, `TrialName` is displayed. |

Response (`UpdateTrialResponse`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `TrialArn` | string | length 0..256; pattern `^arn:aws[a-z\-]*:sagemaker:[a-z0-9\-]*:[0-9]{12}:experiment-trial/` | The Amazon Resource Name (ARN) of the trial. |

Errors: [`ConflictException`](shapes-3.md#conflictexception), [`ResourceNotFound`](shapes-8.md#resourcenotfound)

### `UpdateTrialComponent`

- Updates one or more properties of a trial component.
- HTTP: `POST /` with `X-Amz-Target: SageMaker.UpdateTrialComponent`
- CLI: `aws sagemaker update-trial-component`
- boto3: `update_trial_component` (client `sagemaker`)
- IAM actions: `sagemaker:UpdateTrialComponent`

Request (`UpdateTrialComponentRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `TrialComponentName` | string | yes | length 1..120; pattern `^[a-zA-Z0-9](-*[a-zA-Z0-9]){0,119}$` | The name of the component to update. |
| `DisplayName` | string | no | length 1..120; pattern `^[a-zA-Z0-9](-*[a-zA-Z0-9]){0,119}$` | The name of the component as displayed. The name doesn't need to be unique. If `DisplayName` isn't specified, `TrialComponentName` is displayed. |
| `Status` | [TrialComponentStatus](shapes-11.md#trialcomponentstatus) | no |  | The new status of the component. |
| `StartTime` | timestamp | no |  | When the component started. |
| `EndTime` | timestamp | no |  | When the component ended. |
| `Parameters` | map<string, [TrialComponentParameterValue](shapes-11.md#trialcomponentparametervalue)> | no | length 0..300 | Replaces all of the component's hyperparameters with the specified hyperparameters or add new hyperparameters. Existing hyperparameters are replaced if the trial component is updated with an identical hyperparameter key. |
| `ParametersToRemove` | list<string> | no |  | The hyperparameters to remove from the component. |
| `InputArtifacts` | map<string, [TrialComponentArtifact](shapes-11.md#trialcomponentartifact)> | no | length 0..60 | Replaces all of the component's input artifacts with the specified artifacts or adds new input artifacts. Existing input artifacts are replaced if the trial component is updated with an identical input artifact key. |
| `InputArtifactsToRemove` | list<string> | no |  | The input artifacts to remove from the component. |
| `OutputArtifacts` | map<string, [TrialComponentArtifact](shapes-11.md#trialcomponentartifact)> | no | length 0..60 | Replaces all of the component's output artifacts with the specified artifacts or adds new output artifacts. Existing output artifacts are replaced if the trial component is updated with an identical output artifact key. |
| `OutputArtifactsToRemove` | list<string> | no |  | The output artifacts to remove from the component. |

Response (`UpdateTrialComponentResponse`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `TrialComponentArn` | string | length 0..256; pattern `^arn:aws[a-z\-]*:sagemaker:[a-z0-9\-]*:[0-9]{12}:experiment-trial-component/` | The Amazon Resource Name (ARN) of the trial component. |

Errors: [`ConflictException`](shapes-3.md#conflictexception), [`ResourceNotFound`](shapes-8.md#resourcenotfound)

### `UpdateUserProfile`

- Updates a user profile.
- HTTP: `POST /` with `X-Amz-Target: SageMaker.UpdateUserProfile`
- CLI: `aws sagemaker update-user-profile`
- boto3: `update_user_profile` (client `sagemaker`)
- IAM actions: `sagemaker:UpdateUserProfile`, `iam:PassRole`

Request (`UpdateUserProfileRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `DomainId` | string | yes | length 0..63; pattern `^d-(-*[a-z0-9]){1,61}$` | The domain ID. |
| `UserProfileName` | string | yes | length 0..63; pattern `^[a-zA-Z0-9](-*[a-zA-Z0-9]){0,62}$` | The user profile name. |
| `UserSettings` | [UserSettings](shapes-12.md#usersettings) | no |  | A collection of settings. |

Response (`UpdateUserProfileResponse`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `UserProfileArn` | string | length 0..256; pattern `^arn:aws[a-z\-]*:sagemaker:[a-z0-9\-]*:[0-9]{12}:user-profile/` | The user profile Amazon Resource Name (ARN). |

Errors: [`ResourceInUse`](shapes-8.md#resourceinuse), [`ResourceLimitExceeded`](shapes-8.md#resourcelimitexceeded), [`ResourceNotFound`](shapes-8.md#resourcenotfound)

### `UpdateWorkforce`

- Use this operation to update your workforce. You can use this operation to require that workers use specific IP addresses to work on tasks and to update your OpenID Connect (OIDC) Identity Provider (IdP) workforce configuration.<br>The worker portal is now supported in VPC and public internet.<br>Use `SourceIpConfig` to restrict worker access to tasks to a specific range of IP addresses. You specify allowed IP addresses by creating a list of up to ten [CIDRs](https://docs.aws.amazon.com/vpc/latest/userguide/VPC_Subnets.html). By default, a workforce isn't restricted to specific IP addresses. If you specify a range of IP addresses, workers who attempt to access tasks using any IP address outside the specified range are denied and get a `Not Found` error message on the worker portal.<br>To restrict public internet access for all workers, configure the `SourceIpConfig` CIDR value. For example, when using `SourceIpConfig` with an `IpAddressType` of `IPv4`, you can restrict access to the IPv4 CIDR block "10.0.0.0/16". When using an `IpAddressType` of `dualstack`, you can specify both the IPv4 and IPv6 CIDR blocks, such as "10.0.0.0/16" for IPv4 only, "2001:db8:1234:1a00::/56" for IPv6 only, or "10.0.0.0/16" and "2001:db8:1234:1a00::/56" for dual stack.<br>Important:<br>Amazon SageMaker does not support Source Ip restriction for worker portals in VPC.<br>Use `OidcConfig` to update the configuration of a workforce created using your own OIDC IdP.<br>Important:<br>You can only update your OIDC IdP configuration when there are no work teams associated with your workforce. You can delete work teams using the [DeleteWorkteam](https://docs.aws.amazon.com/sagemaker/latest/APIReference/API_DeleteWorkteam.html) operation.<br>After restricting access to a range of IP addresses or updating your OIDC IdP configuration with this operation, you can view details about your update workforce using the [DescribeWorkforce](https://docs.aws.amazon.com/sagemaker/latest/APIReference/API_DescribeWorkforce.html) operation.<br>Important:<br>This operation only applies to private workforces.
- HTTP: `POST /` with `X-Amz-Target: SageMaker.UpdateWorkforce`
- CLI: `aws sagemaker update-workforce`
- boto3: `update_workforce` (client `sagemaker`)
- IAM actions: `sagemaker:UpdateWorkforce`

Request (`UpdateWorkforceRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `WorkforceName` | string | yes | length 1..63; pattern `^[a-zA-Z0-9]([a-zA-Z0-9\-]){0,62}$` | The name of the private workforce that you want to update. You can find your workforce name by using the [ListWorkforces](https://docs.aws.amazon.com/sagemaker/latest/APIReference/API_ListWorkforces.html) operation. |
| `SourceIpConfig` | [SourceIpConfig](shapes-9.md#sourceipconfig) | no |  | A list of one to ten worker IP address ranges ([CIDRs](https://docs.aws.amazon.com/vpc/latest/userguide/VPC_Subnets.html)) that can be used to access tasks assigned to this workforce.<br>Maximum: Ten CIDR values |
| `OidcConfig` | [OidcConfig](shapes-7.md#oidcconfig) | no |  | Use this parameter to update your OIDC Identity Provider (IdP) configuration for a workforce made using your own IdP. |
| `WorkforceVpcConfig` | [WorkforceVpcConfigRequest](shapes-12.md#workforcevpcconfigrequest) | no |  | Use this parameter to update your VPC configuration for a workforce. |
| `IpAddressType` | [WorkforceIpAddressType](shapes-12.md#workforceipaddresstype) | no |  | Use this parameter to specify whether you want `IPv4` only or `dualstack` (`IPv4` and `IPv6`) to support your labeling workforce. |

Response (`UpdateWorkforceResponse`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `Workforce` | [Workforce](shapes-12.md#workforce) |  | A single private workforce. You can create one private work force in each Amazon Web Services Region. By default, any workforce-related API operation used in a specific region will apply to the workforce created in that region. To learn how to create a private workforce, see [Create a Private Workforce](https://docs.aws.amazon.com/sagemaker/latest/dg/sms-workforce-create-private.html). |

Errors: [`ConflictException`](shapes-3.md#conflictexception)

### `UpdateWorkteam`

- Updates an existing work team with new member definitions or description.
- HTTP: `POST /` with `X-Amz-Target: SageMaker.UpdateWorkteam`
- CLI: `aws sagemaker update-workteam`
- boto3: `update_workteam` (client `sagemaker`)
- IAM actions: `sagemaker:UpdateWorkteam`

Request (`UpdateWorkteamRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `WorkteamName` | string | yes | length 1..63; pattern `^[a-zA-Z0-9](-*[a-zA-Z0-9]){0,62}$` | The name of the work team to update. |
| `MemberDefinitions` | list<[MemberDefinition](shapes-7.md#memberdefinition)> | no | length 1..10 | A list of `MemberDefinition` objects that contains objects that identify the workers that make up the work team.<br>Workforces can be created using Amazon Cognito or your own OIDC Identity Provider (IdP). For private workforces created using Amazon Cognito use `CognitoMemberDefinition`. For workforces created using your own OIDC identity provider (IdP) use `OidcMemberDefinition`. You should not provide input for both of these parameters in a single request.<br>For workforces created using Amazon Cognito, private work teams correspond to Amazon Cognito user groups within the user pool used to create a workforce. All of the `CognitoMemberDefinition` objects that make up the member definition must have the same `ClientId` and `UserPool` values. To add a Amazon Cognito user group to an existing worker pool, see Adding groups to a User Pool. For more information about user pools, see [Amazon Cognito User Pools](https://docs.aws.amazon.com/cognito/latest/developerguide/cognito-user-identity-pools.html).<br>For workforces created using your own OIDC IdP, specify the user groups that you want to include in your private work team in `OidcMemberDefinition` by listing those groups in `Groups`. Be aware that user groups that are already in the work team must also be listed in `Groups` when you make this request to remain on the work team. If you do not include these user groups, they will no longer be associated with the work team you update. |
| `Description` | string | no | length 1..200; pattern `^.+$` | An updated description for the work team. |
| `NotificationConfiguration` | [NotificationConfiguration](shapes-7.md#notificationconfiguration) | no |  | Configures SNS topic notifications for available or expiring work items |
| `WorkerAccessConfiguration` | [WorkerAccessConfiguration](shapes-12.md#workeraccessconfiguration) | no |  | Use this optional parameter to constrain access to an Amazon S3 resource based on the IP address using supported IAM global condition keys. The Amazon S3 resource is accessed in the worker portal using a Amazon S3 presigned URL. |

Response (`UpdateWorkteamResponse`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `Workteam` | [Workteam](shapes-12.md#workteam) |  | A `Workteam` object that describes the updated work team. |

Errors: [`ResourceLimitExceeded`](shapes-8.md#resourcelimitexceeded)

## Notes

- Source: https://github.com/aws/api-models-aws/blob/2db75858fb106a3570a7f936172e785c7b2f12c1/models/sagemaker/service/2017-07-24/sagemaker-2017-07-24.json (api-models-aws commit `2db75858fb106a3570a7f936172e785c7b2f12c1`, 2026-12-23). Generated from the Smithy JSON AST; descriptions are the model's `smithy.api#documentation` converted from HTML (paragraphs and list items joined with `<br>`).
- Deprecated: input members of the operation `UpdateNotebookInstance`: the model description of `AcceleratorTypes` says "This parameter is no longer supported. Elastic Inference (EI) is no longer available."; the model description of `DisassociateAcceleratorTypes` says "This parameter is no longer supported. Elastic Inference (EI) is no longer available.".
- Source: https://docs.aws.amazon.com/service-authorization/latest/reference/list_sagemaker.html (Service Authorization Reference, retrieved 2026-12-26 as the Markdown twin https://docs.aws.amazon.com/service-authorization/latest/reference/full.md; CC BY-SA 4.0). IAM actions are the "IAM action" entries of the operation in the section "API operations defined by ..."; "not listed" means the documentation does not map the operation.
- Source: https://github.com/boto/botocore/blob/93adfcc4416bbc214dd719b54710844bd8b16394/botocore/data/sagemaker/2017-07-24/service-2.json (botocore 1.45.8: tag object `8b3527426eb0010989a84c5932a38b68700aa79c`, commit `93adfcc4416bbc214dd719b54710844bd8b16394`; Apache-2.0). boto3 method names are botocore's `xform_name(operation, "_")` for operations present in that file.
- Not published: none for this service. The Service Authorization Reference JSON is used only for a local cross-check (it states no license); it maps no operation that the documentation leaves unmapped.
- Source: https://docs.aws.amazon.com/cli/latest/reference/sagemaker/index.html (AWS CLI v2 command reference 2.44.8, retrieved 2026-12-26). CLI commands are shown only when the reference lists them.

## Related

- [README](README.md)
