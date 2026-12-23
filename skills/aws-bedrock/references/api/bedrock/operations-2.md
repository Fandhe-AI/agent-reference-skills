---
source: https://github.com/aws/api-models-aws/blob/b62fee37db08daa9e8155b8217b59c755bf40ea0/models/bedrock/service/2023-04-20/bedrock-2023-04-20.json
---

# Amazon Bedrock operations (bedrock) (part 2/3)

## Signature / Usage

Operations of `bedrock` (sdkId `Bedrock`, protocol `restJson1`), from the Smithy model. Nested types link to `shapes-N.md`.

Generated example (not in the official docs): the request line of `GetCustomModel`, built from the `smithy.api#http` trait; no values or body.

```http
GET /custom-models/{modelIdentifier} HTTP/1.1
```

## Options / Props

### `GetCustomModel`

- Get the properties associated with a Amazon Bedrock custom model that you have created. For more information, see [Custom models](https://docs.aws.amazon.com/bedrock/latest/userguide/custom-models.html) in the [Amazon Bedrock User Guide](https://docs.aws.amazon.com/bedrock/latest/userguide/what-is-service.html).
- HTTP: `GET /custom-models/{modelIdentifier}` (success 200)
- CLI: `aws bedrock get-custom-model`
- boto3: `get_custom_model` (client `bedrock`)
- IAM actions: `bedrock:CallWithBearerToken`, `bedrock:GetCustomModel`
- Read-only

Request (`GetCustomModelRequest`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `modelIdentifier` | string | uri | yes | length 1..2048; pattern `^arn:aws(-[^:]+)?:bedrock:[a-z0-9-]{1,20}:(([0-9]{12}:custom-model/((imported)\|([a-z0-9-]{1,63}[.]{1}[a-z0-9-]{1,63}))(([:][a-z0-9-]{1,63}){0,2})?/[a-z0-9]{12})\|(:foundation-model/([a-z0-9-]{1,63}[.]{1}[a-z0-9-]{1,63}([.]?[a-z0-9-]{1,63})([:][a-z0-9-]{1,63}){0,2})))\|(([a-z0-9-]{1,63}[.]{1}[a-z0-9-]{1,63}([.]?[a-z0-9-]{1,63})([:][a-z0-9-]{1,63}){0,2}))\|(([0-9a-zA-Z][_-]?)+)$` | Name or Amazon Resource Name (ARN) of the custom model. |

Response (`GetCustomModelResponse`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `modelArn` | string | body | length 20..1011; pattern `^arn:aws(-[^:]+)?:bedrock:[a-z0-9-]{1,20}:(([0-9]{12}:custom-model/((imported)\|([a-z0-9-]{1,63}[.]{1}[a-z0-9-]{1,63}))(([:][a-z0-9-]{1,63}){0,2})?/[a-z0-9]{12})\|(:foundation-model/[a-z0-9-]{1,63}[.]{1}([a-z0-9-]{1,63}[.]){0,2}[a-z0-9-]{1,63}([:][a-z0-9-]{1,63}){0,2}))$` | Amazon Resource Name (ARN) associated with this model. |
| `modelName` | string | body | length 1..63; pattern `^([0-9a-zA-Z][_-]?){1,63}$` | Model name associated with this model. |
| `jobName` | string | body | length 1..63; pattern `^[a-zA-Z0-9](-*[a-zA-Z0-9\+\-\.])*$` | Job name associated with this model. |
| `jobArn` | string | body | length ..1011; pattern `^arn:aws(-[^:]+)?:bedrock:[a-z0-9-]{1,20}:[0-9]{12}:model-customization-job/[a-z0-9-]{1,63}[.]{1}[a-z0-9-]{1,63}([a-z0-9-]{1,63}[.]){0,2}[a-z0-9-]{1,63}([:][a-z0-9-]{1,63}){0,2}/[a-z0-9]{12}$` | Job Amazon Resource Name (ARN) associated with this model. For models that you create with the [CreateCustomModel](https://docs.aws.amazon.com/bedrock/latest/APIReference/API_CreateCustomModel.html) API operation, this is `NULL`. |
| `baseModelArn` | string | body | length 20..1011; pattern `^arn:aws(-[^:]+)?:bedrock:[a-z0-9-]{1,20}:(([0-9]{12}:custom-model/((imported)\|([a-z0-9-]{1,63}[.]{1}[a-z0-9-]{1,63}))(([:][a-z0-9-]{1,63}){0,2})?/[a-z0-9]{12})\|(:foundation-model/[a-z0-9-]{1,63}[.]{1}([a-z0-9-]{1,63}[.]){0,2}[a-z0-9-]{1,63}([:][a-z0-9-]{1,63}){0,2}))$` | Amazon Resource Name (ARN) of the base model. |
| `customizationType` | [CustomizationType](shapes-1.md#customizationtype) | body |  | The type of model customization. |
| `modelKmsKeyArn` | string | body | length 1..2048; pattern `^arn:aws(-[^:]+)?:kms:[a-zA-Z0-9-]*:[0-9]{12}:key/[a-zA-Z0-9-]{36}$` | The custom model is encrypted at rest using this key. |
| `hyperParameters` | map<string, string> | body |  | Hyperparameter values associated with this model. For details on the format for different models, see [Custom model hyperparameters](https://docs.aws.amazon.com/bedrock/latest/userguide/custom-models-hp.html). |
| `trainingDataConfig` | [TrainingDataConfig](shapes-3.md#trainingdataconfig) | body |  | Contains information about the training dataset. |
| `validationDataConfig` | [ValidationDataConfig](shapes-3.md#validationdataconfig) | body |  | Contains information about the validation dataset. |
| `outputDataConfig` | [OutputDataConfig](shapes-2.md#outputdataconfig) | body |  | Output data configuration associated with this custom model. |
| `trainingMetrics` | [TrainingMetrics](shapes-3.md#trainingmetrics) | body |  | Contains training metrics from the job creation. |
| `validationMetrics` | list<[ValidatorMetric](shapes-3.md#validatormetric)> | body |  | The validation metrics from the job creation. |
| `creationTime` | timestamp | body |  | Creation time of the model. |
| `customizationConfig` | [CustomizationConfig](shapes-3.md#customizationconfig) | body |  | The customization configuration for the custom model. |
| `modelStatus` | [ModelStatus](shapes-2.md#modelstatus) | body |  | The current status of the custom model. Possible values include:<br>- `Creating` - The model is being created and validated.<br>- `Active` - The model has been successfully created and is ready for use.<br>- `Failed` - The model creation process failed. Check the `failureMessage` field for details. |
| `failureMessage` | string | body | length ..2048 | A failure message for any issues that occurred when creating the custom model. This is included for only a failed CreateCustomModel operation. |

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`InternalServerException`](shapes-2.md#internalserverexception), [`ResourceNotFoundException`](shapes-3.md#resourcenotfoundexception), [`ThrottlingException`](shapes-3.md#throttlingexception), [`ValidationException`](shapes-3.md#validationexception)

### `GetCustomModelDeployment`

- Retrieves information about a custom model deployment, including its status, configuration, and metadata. Use this operation to monitor the deployment status and retrieve details needed for inference requests.<br>The following actions are related to the `GetCustomModelDeployment` operation:<br>- [CreateCustomModelDeployment](https://docs.aws.amazon.com/bedrock/latest/APIReference/API_CreateCustomModelDeployment.html)<br>- [ListCustomModelDeployments](https://docs.aws.amazon.com/bedrock/latest/APIReference/API_ListCustomModelDeployments.html)<br>- [DeleteCustomModelDeployment](https://docs.aws.amazon.com/bedrock/latest/APIReference/API_DeleteCustomModelDeployment.html)
- HTTP: `GET /model-customization/custom-model-deployments/{customModelDeploymentIdentifier}` (success 200)
- CLI: `aws bedrock get-custom-model-deployment`
- boto3: `get_custom_model_deployment` (client `bedrock`)
- IAM actions: `bedrock:CallWithBearerToken`, `bedrock:GetCustomModelDeployment`
- Read-only

Request (`GetCustomModelDeploymentRequest`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `customModelDeploymentIdentifier` | string | uri | yes | length 1..93; pattern `^(arn:aws(\|-us-gov\|-cn\|-iso\|-iso-b):bedrock:[a-z0-9-]{1,20}:[0-9]{12}:custom-model-deployment/[a-z0-9]{12})\|^([0-9a-zA-Z][_-]?){1,63}$` | The Amazon Resource Name (ARN) or name of the custom model deployment to retrieve information about. |

Response (`GetCustomModelDeploymentResponse`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `customModelDeploymentArn` | string | body | length ..1011; pattern `^arn:aws(-[^:]+)?:bedrock:[a-z0-9-]{1,20}:[0-9]{12}:custom-model-deployment/[a-z0-9]{12}$` | The Amazon Resource Name (ARN) of the custom model deployment. |
| `modelDeploymentName` | string | body | length 1..63; pattern `^([0-9a-zA-Z][_-]?){1,63}$` | The name of the custom model deployment. |
| `modelArn` | string | body | length 20..1011; pattern `^arn:aws(\|-us-gov\|-cn\|-iso\|-iso-b):bedrock:[a-z0-9-]{1,20}:[0-9]{12}:custom-model/(imported\|[a-z0-9-]{1,63}[.]{1}[a-z0-9-]{1,63}([a-z0-9-]{1,63}[.]){0,2}[a-z0-9-]{1,63}([:][a-z0-9-]{1,63}){0,2})/[a-z0-9]{12}$` | The Amazon Resource Name (ARN) of the custom model associated with this deployment. |
| `createdAt` | timestamp | body |  | The date and time when the custom model deployment was created. |
| `status` | [CustomModelDeploymentStatus](shapes-1.md#custommodeldeploymentstatus) | body |  | The status of the custom model deployment. Possible values are:<br>- `CREATING` - The deployment is being set up and prepared for inference.<br>- `ACTIVE` - The deployment is ready and available for inference requests.<br>- `FAILED` - The deployment failed to be created or became unavailable. |
| `description` | string | body | length 1..2048; pattern `^.*$` | The description of the custom model deployment. |
| `updateDetails` | [CustomModelDeploymentUpdateDetails](shapes-1.md#custommodeldeploymentupdatedetails) | body |  | Details about any pending or completed updates to the custom model deployment, including the new model ARN and update status. |
| `failureMessage` | string | body | length ..2048 | If the deployment status is `FAILED`, this field contains a message describing the failure reason. |
| `lastUpdatedAt` | timestamp | body |  | The date and time when the custom model deployment was last updated. |

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`InternalServerException`](shapes-2.md#internalserverexception), [`ResourceNotFoundException`](shapes-3.md#resourcenotfoundexception), [`ThrottlingException`](shapes-3.md#throttlingexception), [`ValidationException`](shapes-3.md#validationexception)

### `GetEvaluationJob`

- Gets information about an evaluation job, such as the status of the job.
- HTTP: `GET /evaluation-jobs/{jobIdentifier}` (success 200)
- CLI: `aws bedrock get-evaluation-job`
- boto3: `get_evaluation_job` (client `bedrock`)
- IAM actions: `bedrock:GetEvaluationJob`
- Read-only

Request (`GetEvaluationJobRequest`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `jobIdentifier` | string | uri | yes | length ..1011; pattern `^(arn:aws(-[^:]+)?:bedrock:[a-z0-9-]{1,20}:[0-9]{12}:evaluation-job/[a-z0-9]{12})$`; sensitive | The Amazon Resource Name (ARN) of the evaluation job you want get information on. |

Response (`GetEvaluationJobResponse`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `jobName` | string | body | length 1..63; pattern `^[a-z0-9](-*[a-z0-9]){0,62}$` | The name for the evaluation job. |
| `status` | [EvaluationJobStatus](shapes-1.md#evaluationjobstatus) | body |  | The current status of the evaluation job. |
| `jobArn` | string | body | length ..1011; pattern `^arn:aws(-[^:]+)?:bedrock:[a-z0-9-]{1,20}:[0-9]{12}:evaluation-job/[a-z0-9]{12}$` | The Amazon Resource Name (ARN) of the evaluation job. |
| `jobDescription` | string | body | length 1..200; pattern `^.+$`; sensitive | The description of the evaluation job. |
| `roleArn` | string | body | length ..2048; pattern `^arn:aws(-[^:]+)?:iam::([0-9]{12})?:role/.+$` | The Amazon Resource Name (ARN) of the IAM service role used in the evaluation job. |
| `customerEncryptionKeyId` | string | body | length 1..2048; pattern `^(arn:aws(-[^:]+)?:kms:[a-zA-Z0-9-]*:[0-9]{12}:((key/[a-zA-Z0-9-]{36})\|(alias/[a-zA-Z0-9-_/]+)))\|([a-zA-Z0-9-]{36})\|(alias/[a-zA-Z0-9-_/]+)$` | The Amazon Resource Name (ARN) of the customer managed encryption key specified when the evaluation job was created. |
| `jobType` | [EvaluationJobType](shapes-2.md#evaluationjobtype) | body |  | Specifies whether the evaluation job is automated or human-based. |
| `applicationType` | [ApplicationType](shapes-1.md#applicationtype) | body |  | Specifies whether the evaluation job is for evaluating a model or evaluating a knowledge base (retrieval and response generation). |
| `evaluationConfig` | [EvaluationConfig](shapes-3.md#evaluationconfig) | body |  | Contains the configuration details of either an automated or human-based evaluation job. |
| `inferenceConfig` | [EvaluationInferenceConfig](shapes-3.md#evaluationinferenceconfig) | body |  | Contains the configuration details of the inference model used for the evaluation job. |
| `outputDataConfig` | [EvaluationOutputDataConfig](shapes-2.md#evaluationoutputdataconfig) | body |  | Contains the configuration details of the Amazon S3 bucket for storing the results of the evaluation job. |
| `creationTime` | timestamp | body |  | The time the evaluation job was created. |
| `lastModifiedTime` | timestamp | body |  | The time the evaluation job was last modified. |
| `failureMessages` | list<string> | body | length ..20 | A list of strings that specify why the evaluation job failed to create. |

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`InternalServerException`](shapes-2.md#internalserverexception), [`ResourceNotFoundException`](shapes-3.md#resourcenotfoundexception), [`ThrottlingException`](shapes-3.md#throttlingexception), [`ValidationException`](shapes-3.md#validationexception)

### `GetFoundationModel`

- Get details about a Amazon Bedrock foundation model.
- HTTP: `GET /foundation-models/{modelIdentifier}` (success 200)
- CLI: `aws bedrock get-foundation-model`
- boto3: `get_foundation_model` (client `bedrock`)
- IAM actions: `bedrock:CallWithBearerToken`, `bedrock:GetFoundationModel`
- Read-only

Request (`GetFoundationModelRequest`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `modelIdentifier` | string | uri | yes | length 1..2048; pattern `^(arn:aws(-[^:]+)?:bedrock:[a-z0-9-]{1,20}::foundation-model/[a-z0-9-]{1,63}[.]{1}([a-z0-9-]{1,63}[.]){0,2}[a-z0-9-]{1,63}([:][a-z0-9-]{1,63}){0,2})\|([a-z0-9-]{1,63}[.]{1}[a-z0-9-]{1,63}([.]?[a-z0-9-]{1,63})([:][a-z0-9-]{1,63}){0,2})$` | The model identifier. |
| `projectIdentifier` | string | query `projectIdentifier` | no | length 1..2048; pattern `^([a-zA-Z0-9_-]+\|arn:aws(-[^:]+)?:bedrock:[0-9a-z-]{1,20}:[0-9]{12}:project/[a-zA-Z0-9_-]+)$` | The ID or Amazon Resource Name (ARN) of a project. Amazon Bedrock uses the project's trusted access program participation when determining whether to return the model. The project must belong to your account in the same AWS Region and partition as the request.<br>If you omit this parameter or specify `default`, Amazon Bedrock uses your account's participation, including organization inheritance.<br>A project that doesn't exist or is archived causes a `ValidationException`. A model outside the project's available model catalog causes a `ResourceNotFoundException`. |

Response (`GetFoundationModelResponse`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `modelDetails` | [FoundationModelDetails](shapes-2.md#foundationmodeldetails) | body |  | Information about the foundation model. |

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`InternalServerException`](shapes-2.md#internalserverexception), [`ResourceNotFoundException`](shapes-3.md#resourcenotfoundexception), [`ThrottlingException`](shapes-3.md#throttlingexception), [`ValidationException`](shapes-3.md#validationexception)

### `GetFoundationModelAvailability`

- Get information about the Foundation model availability.
- HTTP: `GET /foundation-model-availability/{modelId}` (success 200)
- CLI: `aws bedrock get-foundation-model-availability`
- boto3: `get_foundation_model_availability` (client `bedrock`)
- IAM actions: `bedrock:CallWithBearerToken`, `bedrock:GetFoundationModelAvailability`
- Read-only

Request (`GetFoundationModelAvailabilityRequest`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `modelId` | string | uri | yes | length ..140; pattern `^[a-z0-9-]{1,63}[.]{1}[a-z0-9-]{1,63}([a-z0-9-]{1,63}[.]){0,2}[a-z0-9-]{1,63}([:][a-z0-9-]{1,63}){0,2}(/[a-z0-9]{12}\|)$` | The model Id of the foundation model. |

Response (`GetFoundationModelAvailabilityResponse`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `modelId` | string | body | length ..140; pattern `^[a-z0-9-]{1,63}[.]{1}[a-z0-9-]{1,63}([a-z0-9-]{1,63}[.]){0,2}[a-z0-9-]{1,63}([:][a-z0-9-]{1,63}){0,2}(/[a-z0-9]{12}\|)$` | The model Id of the foundation model. |
| `agreementAvailability` | [AgreementAvailability](shapes-1.md#agreementavailability) | body |  | Agreement availability. |
| `authorizationStatus` | [AuthorizationStatus](shapes-1.md#authorizationstatus) | body |  | Authorization status. |
| `entitlementAvailability` | [EntitlementAvailability](shapes-1.md#entitlementavailability) | body |  | Entitlement availability. |
| `regionAvailability` | [RegionAvailability](shapes-3.md#regionavailability) | body |  | Region availability. |

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`InternalServerException`](shapes-2.md#internalserverexception), [`ResourceNotFoundException`](shapes-3.md#resourcenotfoundexception), [`ThrottlingException`](shapes-3.md#throttlingexception), [`ValidationException`](shapes-3.md#validationexception)

### `GetGuardrail`

- Gets details about a guardrail. If you don't specify a version, the response returns details for the `DRAFT` version.
- HTTP: `GET /guardrails/{guardrailIdentifier}` (success 200)
- CLI: `aws bedrock get-guardrail`
- boto3: `get_guardrail` (client `bedrock`)
- IAM actions: `bedrock:CallWithBearerToken`, `bedrock:GetGuardrail`
- Read-only

Request (`GetGuardrailRequest`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `guardrailIdentifier` | string | uri | yes | length ..2048; pattern `^(([a-z0-9]+)\|(arn:aws(-[^:]+)?:bedrock:[a-z0-9-]{1,20}:[0-9]{12}:guardrail/[a-z0-9]+))$` | The unique identifier of the guardrail for which to get details. This can be an ID or the ARN. |
| `guardrailVersion` | string | query `guardrailVersion` | no | pattern `^(([1-9][0-9]{0,7})\|(DRAFT))$` | The version of the guardrail for which to get details. If you don't specify a version, the response returns details for the `DRAFT` version. |

Response (`GetGuardrailResponse`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `name` | string | body | length 1..50; pattern `^[0-9a-zA-Z-_]+$`; sensitive | The name of the guardrail. |
| `description` | string | body | length 1..200; sensitive | The description of the guardrail. |
| `guardrailId` | string | body | length ..64; pattern `^[a-z0-9]+$` | The unique identifier of the guardrail. |
| `guardrailArn` | string | body | length ..2048; pattern `^arn:aws(-[^:]+)?:bedrock:[a-z0-9-]{1,20}:[0-9]{12}:guardrail/[a-z0-9]+$` | The ARN of the guardrail. |
| `version` | string | body | pattern `^(([1-9][0-9]{0,7})\|(DRAFT))$` | The version of the guardrail. |
| `status` | [GuardrailStatus](shapes-2.md#guardrailstatus) | body |  | The status of the guardrail. |
| `topicPolicy` | [GuardrailTopicPolicy](shapes-2.md#guardrailtopicpolicy) | body |  | The topic policy that was configured for the guardrail. |
| `contentPolicy` | [GuardrailContentPolicy](shapes-2.md#guardrailcontentpolicy) | body |  | The content policy that was configured for the guardrail. |
| `wordPolicy` | [GuardrailWordPolicy](shapes-2.md#guardrailwordpolicy) | body |  | The word policy that was configured for the guardrail. |
| `sensitiveInformationPolicy` | [GuardrailSensitiveInformationPolicy](shapes-2.md#guardrailsensitiveinformationpolicy) | body |  | The sensitive information policy that was configured for the guardrail. |
| `contextualGroundingPolicy` | [GuardrailContextualGroundingPolicy](shapes-2.md#guardrailcontextualgroundingpolicy) | body |  | The contextual grounding policy used in the guardrail. |
| `automatedReasoningPolicy` | [GuardrailAutomatedReasoningPolicy](shapes-2.md#guardrailautomatedreasoningpolicy) | body |  | The current Automated Reasoning policy configuration for the guardrail, if any is configured. |
| `crossRegionDetails` | [GuardrailCrossRegionDetails](shapes-2.md#guardrailcrossregiondetails) | body |  | Details about the system-defined guardrail profile that you're using with your guardrail, including the guardrail profile ID and Amazon Resource Name (ARN). |
| `createdAt` | timestamp | body |  | The date and time at which the guardrail was created. |
| `updatedAt` | timestamp | body |  | The date and time at which the guardrail was updated. |
| `statusReasons` | list<string> | body | length ..100 | Appears if the `status` is `FAILED`. A list of reasons for why the guardrail failed to be created, updated, versioned, or deleted. |
| `failureRecommendations` | list<string> | body | length ..100 | Appears if the `status` of the guardrail is `FAILED`. A list of recommendations to carry out before retrying the request. |
| `blockedInputMessaging` | string | body | length 1..500; sensitive | The message that the guardrail returns when it blocks a prompt. |
| `blockedOutputsMessaging` | string | body | length 1..500; sensitive | The message that the guardrail returns when it blocks a model response. |
| `kmsKeyArn` | string | body | length 1..2048; pattern `^arn:aws(-[^:]+)?:kms:[a-zA-Z0-9-]*:[0-9]{12}:key/[a-zA-Z0-9-]{36}$` | The ARN of the KMS key that encrypts the guardrail. |

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`InternalServerException`](shapes-2.md#internalserverexception), [`ResourceNotFoundException`](shapes-3.md#resourcenotfoundexception), [`ThrottlingException`](shapes-3.md#throttlingexception), [`ValidationException`](shapes-3.md#validationexception)

### `GetImportedModel`

- Gets properties associated with a customized model you imported.
- HTTP: `GET /imported-models/{modelIdentifier}` (success 200)
- CLI: `aws bedrock get-imported-model`
- boto3: `get_imported_model` (client `bedrock`)
- IAM actions: `bedrock:CallWithBearerToken`, `bedrock:GetImportedModel`
- Read-only

Request (`GetImportedModelRequest`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `modelIdentifier` | string | uri | yes | length 1..1011; pattern `^(arn:aws(-[^:]+)?:bedrock:[a-z0-9-]{1,20}:[0-9]{12}:imported-model/[a-z0-9]{12})\|(([0-9a-zA-Z][_-]?)+)$` | Name or Amazon Resource Name (ARN) of the imported model. |

Response (`GetImportedModelResponse`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `modelArn` | string | body | length 20..1011; pattern `^arn:aws(-[^:]+)?:bedrock:[a-z0-9-]{1,20}:[0-9]{12}:imported-model/[a-z0-9]{12}$` | The Amazon Resource Name (ARN) associated with this imported model. |
| `modelName` | string | body | length 1..63; pattern `^([0-9a-zA-Z][_-]?)+$` | The name of the imported model. |
| `jobName` | string | body | length 1..63; pattern `^[a-zA-Z0-9](-*[a-zA-Z0-9\+\-\.])*$` | Job name associated with the imported model. |
| `jobArn` | string | body | length ..1011; pattern `^arn:aws(-[^:]+)?:bedrock:[a-z0-9-]{1,20}:[0-9]{12}:model-import-job/[a-z0-9]{12}$` | Job Amazon Resource Name (ARN) associated with the imported model. |
| `modelDataSource` | [ModelDataSource](shapes-3.md#modeldatasource) | body |  | The data source for this imported model. |
| `creationTime` | timestamp | body |  | Creation time of the imported model. |
| `modelArchitecture` | string | body |  | The architecture of the imported model. |
| `modelKmsKeyArn` | string | body | length 1..2048; pattern `^arn:aws(-[^:]+)?:kms:[a-zA-Z0-9-]*:[0-9]{12}:key/[a-zA-Z0-9-]{36}$` | The imported model is encrypted at rest using this key. |
| `instructSupported` | boolean | body |  | Specifies if the imported model supports converse. |
| `customModelUnits` | [CustomModelUnits](shapes-1.md#custommodelunits) | body |  | Information about the hardware utilization for a single copy of the model. |

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`InternalServerException`](shapes-2.md#internalserverexception), [`ResourceNotFoundException`](shapes-3.md#resourcenotfoundexception), [`ThrottlingException`](shapes-3.md#throttlingexception), [`ValidationException`](shapes-3.md#validationexception)

### `GetInferenceProfile`

- Gets information about an inference profile. For more information, see [Increase throughput and resilience with cross-region inference in Amazon Bedrock](https://docs.aws.amazon.com/bedrock/latest/userguide/cross-region-inference.html). in the Amazon Bedrock User Guide.
- HTTP: `GET /inference-profiles/{inferenceProfileIdentifier}` (success 200)
- CLI: `aws bedrock get-inference-profile`
- boto3: `get_inference_profile` (client `bedrock`)
- IAM actions: `bedrock:CallWithBearerToken`, `bedrock:GetInferenceProfile`
- Read-only

Request (`GetInferenceProfileRequest`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `inferenceProfileIdentifier` | string | uri | yes | length 1..2048; pattern `^(arn:aws(\|-us-gov\|-cn\|-iso\|-iso-b):bedrock:(\|[0-9a-z-]{0,20}):(\|[0-9]{12}):(inference-profile\|application-inference-profile)/)?[a-zA-Z0-9-:.]+$` | The ID or Amazon Resource Name (ARN) of the inference profile. |
| `projectIdentifier` | string | query `projectIdentifier` | no | length 1..2048; pattern `^([a-zA-Z0-9_-]+\|arn:aws(-[^:]+)?:bedrock:[0-9a-z-]{1,20}:[0-9]{12}:project/[a-zA-Z0-9_-]+)$` | The ID or Amazon Resource Name (ARN) of a project. Amazon Bedrock uses the project's trusted access program participation when determining whether to return a system-defined inference profile. The project must belong to your account in the same AWS Region and partition as the request.<br>If you omit this parameter or specify `default`, Amazon Bedrock uses your account's participation, including organization inheritance.<br>A project that doesn't exist or is archived causes a `ValidationException`. Specifying a project other than `default` for an application inference profile also causes a `ValidationException`. |

Response (`GetInferenceProfileResponse`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `inferenceProfileName` | string | body | length 1..64; pattern `^([0-9a-zA-Z][ _-]?)+$` | The name of the inference profile. |
| `description` | string | body | length 1..200; pattern `^([0-9a-zA-Z:.][ _-]?)+$`; sensitive | The description of the inference profile. |
| `createdAt` | timestamp | body |  | The time at which the inference profile was created. |
| `updatedAt` | timestamp | body |  | The time at which the inference profile was last updated. |
| `inferenceProfileArn` | string | body | length 1..2048; pattern `^arn:aws(\|-us-gov\|-cn\|-iso\|-iso-b):bedrock:(\|[0-9a-z-]{0,20}):(\|[0-9]{12}):(inference-profile\|application-inference-profile)/[a-zA-Z0-9-:.]+$` | The Amazon Resource Name (ARN) of the inference profile. |
| `models` | list<[InferenceProfileModel](shapes-2.md#inferenceprofilemodel)> | body | length 1..5 | A list of information about each model in the inference profile. |
| `inferenceProfileId` | string | body | length 1..64; pattern `^[a-zA-Z0-9-:.]+$` | The unique identifier of the inference profile. |
| `status` | [InferenceProfileStatus](shapes-2.md#inferenceprofilestatus) | body |  | The status of the inference profile. `ACTIVE` means that the inference profile is ready to be used. |
| `type` | [InferenceProfileType](shapes-2.md#inferenceprofiletype) | body |  | The type of the inference profile. The following types are possible:<br>- `SYSTEM_DEFINED` – The inference profile is defined by Amazon Bedrock. You can route inference requests across regions with these inference profiles.<br>- `APPLICATION` – The inference profile was created by a user. This type of inference profile can track metrics and costs when invoking the model in it. The inference profile may route requests to one or multiple regions. |

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`InternalServerException`](shapes-2.md#internalserverexception), [`ResourceNotFoundException`](shapes-3.md#resourcenotfoundexception), [`ThrottlingException`](shapes-3.md#throttlingexception), [`ValidationException`](shapes-3.md#validationexception)

### `GetMarketplaceModelEndpoint`

- Retrieves details about a specific endpoint for a model from Amazon Bedrock Marketplace.
- HTTP: `GET /marketplace-model/endpoints/{endpointArn}` (success 200)
- CLI: `aws bedrock get-marketplace-model-endpoint`
- boto3: `get_marketplace_model_endpoint` (client `bedrock`)
- IAM actions: `bedrock:CallWithBearerToken`, `bedrock:GetMarketplaceModelEndpoint`
- Read-only

Request (`GetMarketplaceModelEndpointRequest`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `endpointArn` | string | uri | yes | length ..2048 | The Amazon Resource Name (ARN) of the endpoint you want to get information about. |

Response (`GetMarketplaceModelEndpointResponse`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `marketplaceModelEndpoint` | [MarketplaceModelEndpoint](shapes-3.md#marketplacemodelendpoint) | body |  | Details about the requested endpoint. |

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`InternalServerException`](shapes-2.md#internalserverexception), [`ResourceNotFoundException`](shapes-3.md#resourcenotfoundexception), [`ThrottlingException`](shapes-3.md#throttlingexception), [`ValidationException`](shapes-3.md#validationexception)

### `GetModelCopyJob`

- Retrieves information about a model copy job. For more information, see [Copy models to be used in other regions](https://docs.aws.amazon.com/bedrock/latest/userguide/copy-model.html) in the [Amazon Bedrock User Guide](https://docs.aws.amazon.com/bedrock/latest/userguide/what-is-service.html).
- HTTP: `GET /model-copy-jobs/{jobArn}` (success 200)
- CLI: `aws bedrock get-model-copy-job`
- boto3: `get_model_copy_job` (client `bedrock`)
- IAM actions: `bedrock:CallWithBearerToken`, `bedrock:GetModelCopyJob`
- Read-only

Request (`GetModelCopyJobRequest`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `jobArn` | string | uri | yes | length ..1011; pattern `^arn:aws(-[^:]+)?:bedrock:[a-z0-9-]{1,20}:[0-9]{12}:model-copy-job/[a-z0-9]{12}$` | The Amazon Resource Name (ARN) of the model copy job. |

Response (`GetModelCopyJobResponse`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `jobArn` | string | body | length ..1011; pattern `^arn:aws(-[^:]+)?:bedrock:[a-z0-9-]{1,20}:[0-9]{12}:model-copy-job/[a-z0-9]{12}$` | The Amazon Resource Name (ARN) of the model copy job. |
| `status` | [ModelCopyJobStatus](shapes-2.md#modelcopyjobstatus) | body |  | The status of the model copy job. |
| `creationTime` | timestamp | body |  | The time at which the model copy job was created. |
| `targetModelArn` | string | body | length 20..1011; pattern `^arn:aws(\|-us-gov\|-cn\|-iso\|-iso-b):bedrock:[a-z0-9-]{1,20}:[0-9]{12}:custom-model/(imported\|[a-z0-9-]{1,63}[.]{1}[a-z0-9-]{1,63}([a-z0-9-]{1,63}[.]){0,2}[a-z0-9-]{1,63}([:][a-z0-9-]{1,63}){0,2})/[a-z0-9]{12}$` | The Amazon Resource Name (ARN) of the copied model. |
| `targetModelName` | string | body | length 1..63; pattern `^([0-9a-zA-Z][_-]?){1,63}$` | The name of the copied model. |
| `sourceAccountId` | string | body | pattern `^[0-9]{12}$` | The unique identifier of the account that the model being copied originated from. |
| `sourceModelArn` | string | body | length 20..1011; pattern `^arn:aws(-[^:]+)?:bedrock:[a-z0-9-]{1,20}:(([0-9]{12}:custom-model/((imported)\|([a-z0-9-]{1,63}[.]{1}[a-z0-9-]{1,63}))(([:][a-z0-9-]{1,63}){0,2})?/[a-z0-9]{12})\|(:foundation-model/[a-z0-9-]{1,63}[.]{1}([a-z0-9-]{1,63}[.]){0,2}[a-z0-9-]{1,63}([:][a-z0-9-]{1,63}){0,2}))$` | The Amazon Resource Name (ARN) of the original model being copied. |
| `targetModelKmsKeyArn` | string | body | length 1..2048; pattern `^arn:aws(-[^:]+)?:kms:[a-zA-Z0-9-]*:[0-9]{12}:key/[a-zA-Z0-9-]{36}$` | The Amazon Resource Name (ARN) of the KMS key encrypting the copied model. |
| `targetModelTags` | list<[Tag](shapes-3.md#tag)> | body | length 0..200 | The tags associated with the copied model. |
| `failureMessage` | string | body | length ..2048 | An error message for why the model copy job failed. |
| `sourceModelName` | string | body | length 1..63; pattern `^([0-9a-zA-Z][_-]?){1,63}$` | The name of the original model being copied. |

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`InternalServerException`](shapes-2.md#internalserverexception), [`ResourceNotFoundException`](shapes-3.md#resourcenotfoundexception), [`ThrottlingException`](shapes-3.md#throttlingexception), [`ValidationException`](shapes-3.md#validationexception)

### `GetModelCustomizationJob`

- Retrieves the properties associated with a model-customization job, including the status of the job. For more information, see [Custom models](https://docs.aws.amazon.com/bedrock/latest/userguide/custom-models.html) in the [Amazon Bedrock User Guide](https://docs.aws.amazon.com/bedrock/latest/userguide/what-is-service.html).
- HTTP: `GET /model-customization-jobs/{jobIdentifier}` (success 200)
- CLI: `aws bedrock get-model-customization-job`
- boto3: `get_model_customization_job` (client `bedrock`)
- IAM actions: `bedrock:CallWithBearerToken`, `bedrock:GetModelCustomizationJob`
- Read-only

Request (`GetModelCustomizationJobRequest`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `jobIdentifier` | string | uri | yes | length ..1011; pattern `^(arn:aws(-[^:]+)?:bedrock:[a-z0-9-]{1,20}:[0-9]{12}:model-customization-job/[a-z0-9-]{1,63}[.]{1}[a-z0-9-]{1,63}([a-z0-9-]{1,63}[.]){0,2}[a-z0-9-]{1,63}([:][a-z0-9-]{1,63}){0,2}/[a-z0-9]{12})\|([a-zA-Z0-9](-*[a-zA-Z0-9\+\-\.])*)$` | Identifier for the customization job. |

Response (`GetModelCustomizationJobResponse`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `jobArn` | string | body | length ..1011; pattern `^arn:aws(-[^:]+)?:bedrock:[a-z0-9-]{1,20}:[0-9]{12}:model-customization-job/[a-z0-9-]{1,63}[.]{1}[a-z0-9-]{1,63}([a-z0-9-]{1,63}[.]){0,2}[a-z0-9-]{1,63}([:][a-z0-9-]{1,63}){0,2}/[a-z0-9]{12}$` | The Amazon Resource Name (ARN) of the customization job. |
| `jobName` | string | body | length 1..63; pattern `^[a-zA-Z0-9](-*[a-zA-Z0-9\+\-\.])*$` | The name of the customization job. |
| `outputModelName` | string | body | length 1..63; pattern `^([0-9a-zA-Z][_-]?){1,63}$` | The name of the output model. |
| `outputModelArn` | string | body | length 20..1011; pattern `^arn:aws(\|-us-gov\|-cn\|-iso\|-iso-b):bedrock:[a-z0-9-]{1,20}:[0-9]{12}:custom-model/(imported\|[a-z0-9-]{1,63}[.]{1}[a-z0-9-]{1,63}([a-z0-9-]{1,63}[.]){0,2}[a-z0-9-]{1,63}([:][a-z0-9-]{1,63}){0,2})/[a-z0-9]{12}$` | The Amazon Resource Name (ARN) of the output model. |
| `clientRequestToken` | string | body | length 1..256; pattern `^[a-zA-Z0-9]([-a-zA-Z0-9]{0,254}[a-zA-Z0-9])?$` | The token that you specified in the `CreateCustomizationJob` request. |
| `roleArn` | string | body | length ..2048; pattern `^arn:aws(-[^:]+)?:iam::([0-9]{12})?:role/.+$` | The Amazon Resource Name (ARN) of the IAM role. |
| `status` | [ModelCustomizationJobStatus](shapes-2.md#modelcustomizationjobstatus) | body |  | The status of the job. A successful job transitions from in-progress to completed when the output model is ready to use. If the job failed, the failure message contains information about why the job failed. |
| `statusDetails` | [StatusDetails](shapes-3.md#statusdetails) | body |  | For a Distillation job, the details about the statuses of the sub-tasks of the customization job. |
| `failureMessage` | string | body | length ..2048 | Information about why the job failed. |
| `creationTime` | timestamp | body |  | Time that the resource was created. |
| `lastModifiedTime` | timestamp | body |  | Time that the resource was last modified. |
| `endTime` | timestamp | body |  | Time that the resource transitioned to terminal state. |
| `baseModelArn` | string | body | pattern `^arn:aws(-[^:]+)?:bedrock:[a-z0-9-]{1,20}::foundation-model/[a-z0-9-]{1,63}[.]{1}([a-z0-9-]{1,63}[.]){0,2}[a-z0-9-]{1,63}([:][a-z0-9-]{1,63}){0,2}$` | Amazon Resource Name (ARN) of the base model. |
| `hyperParameters` | map<string, string> | body |  | The hyperparameter values for the job. For details on the format for different models, see [Custom model hyperparameters](https://docs.aws.amazon.com/bedrock/latest/userguide/custom-models-hp.html). |
| `trainingDataConfig` | [TrainingDataConfig](shapes-3.md#trainingdataconfig) | body |  | Contains information about the training dataset. |
| `validationDataConfig` | [ValidationDataConfig](shapes-3.md#validationdataconfig) | body |  | Contains information about the validation dataset. |
| `outputDataConfig` | [OutputDataConfig](shapes-2.md#outputdataconfig) | body |  | Output data configuration |
| `customizationType` | [CustomizationType](shapes-1.md#customizationtype) | body |  | The type of model customization. |
| `outputModelKmsKeyArn` | string | body | length 1..2048; pattern `^arn:aws(-[^:]+)?:kms:[a-zA-Z0-9-]*:[0-9]{12}:key/[a-zA-Z0-9-]{36}$` | The custom model is encrypted at rest using this key. |
| `trainingMetrics` | [TrainingMetrics](shapes-3.md#trainingmetrics) | body |  | Contains training metrics from the job creation. |
| `validationMetrics` | list<[ValidatorMetric](shapes-3.md#validatormetric)> | body |  | The loss metric for each validator that you provided in the createjob request. |
| `vpcConfig` | [VpcConfig](shapes-3.md#vpcconfig) | body |  | VPC configuration for the custom model job. |
| `customizationConfig` | [CustomizationConfig](shapes-3.md#customizationconfig) | body |  | The customization configuration for the model customization job. |

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`InternalServerException`](shapes-2.md#internalserverexception), [`ResourceNotFoundException`](shapes-3.md#resourcenotfoundexception), [`ThrottlingException`](shapes-3.md#throttlingexception), [`ValidationException`](shapes-3.md#validationexception)

### `GetModelImportJob`

- Retrieves the properties associated with import model job, including the status of the job. For more information, see [Import a customized model](https://docs.aws.amazon.com/bedrock/latest/userguide/model-customization-import-model.html) in the [Amazon Bedrock User Guide](https://docs.aws.amazon.com/bedrock/latest/userguide/what-is-service.html).
- HTTP: `GET /model-import-jobs/{jobIdentifier}` (success 200)
- CLI: `aws bedrock get-model-import-job`
- boto3: `get_model_import_job` (client `bedrock`)
- IAM actions: `bedrock:CallWithBearerToken`, `bedrock:GetModelImportJob`
- Read-only

Request (`GetModelImportJobRequest`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `jobIdentifier` | string | uri | yes | length ..1011; pattern `^(arn:aws(-[^:]+)?:bedrock:[a-z0-9-]{1,20}:[0-9]{12}:model-import-job/[a-z0-9]{12})\|([a-zA-Z0-9](-*[a-zA-Z0-9\+\-\.])*)$` | The identifier of the import job. |

Response (`GetModelImportJobResponse`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `jobArn` | string | body | length ..1011; pattern `^arn:aws(-[^:]+)?:bedrock:[a-z0-9-]{1,20}:[0-9]{12}:model-import-job/[a-z0-9]{12}$` | The Amazon Resource Name (ARN) of the import job. |
| `jobName` | string | body | length 1..63; pattern `^[a-zA-Z0-9](-*[a-zA-Z0-9\+\-\.])*$` | The name of the import job. |
| `importedModelName` | string | body | length 1..63; pattern `^([0-9a-zA-Z][_-]?)+$` | The name of the imported model. |
| `importedModelArn` | string | body | length 20..1011; pattern `^arn:aws(-[^:]+)?:bedrock:[a-z0-9-]{1,20}:[0-9]{12}:imported-model/[a-z0-9]{12}$` | The Amazon Resource Name (ARN) of the imported model. |
| `roleArn` | string | body | length ..2048; pattern `^arn:aws(-[^:]+)?:iam::([0-9]{12})?:role/.+$` | The Amazon Resource Name (ARN) of the IAM role associated with this job. |
| `modelDataSource` | [ModelDataSource](shapes-3.md#modeldatasource) | body |  | The data source for the imported model. |
| `status` | [ModelImportJobStatus](shapes-2.md#modelimportjobstatus) | body |  | The status of the job. A successful job transitions from in-progress to completed when the imported model is ready to use. If the job failed, the failure message contains information about why the job failed. |
| `failureMessage` | string | body | length ..2048 | Information about why the import job failed. |
| `creationTime` | timestamp | body |  | The time the resource was created. |
| `lastModifiedTime` | timestamp | body |  | Time the resource was last modified. |
| `endTime` | timestamp | body |  | Time that the resource transitioned to terminal state. |
| `vpcConfig` | [VpcConfig](shapes-3.md#vpcconfig) | body |  | The Virtual Private Cloud (VPC) configuration of the import model job. |
| `importedModelKmsKeyArn` | string | body | length 1..2048; pattern `^arn:aws(-[^:]+)?:kms:[a-zA-Z0-9-]*:[0-9]{12}:key/[a-zA-Z0-9-]{36}$` | The imported model is encrypted at rest using this key. |

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`InternalServerException`](shapes-2.md#internalserverexception), [`ResourceNotFoundException`](shapes-3.md#resourcenotfoundexception), [`ThrottlingException`](shapes-3.md#throttlingexception), [`ValidationException`](shapes-3.md#validationexception)

### `GetModelInvocationJob`

- Gets details about a batch inference job. For more information, see [Monitor batch inference jobs](https://docs.aws.amazon.com/bedrock/latest/userguide/batch-inference-monitor)
- HTTP: `GET /model-invocation-job/{jobIdentifier}` (success 200)
- CLI: `aws bedrock get-model-invocation-job`
- boto3: `get_model_invocation_job` (client `bedrock`)
- IAM actions: `bedrock:CallWithBearerToken`, `bedrock:GetModelInvocationJob`
- Read-only

Request (`GetModelInvocationJobRequest`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `jobIdentifier` | string | uri | yes | length ..1011; pattern `^((arn:aws(-[^:]+)?:bedrock:[a-z0-9-]{1,20}:[0-9]{12}:model-invocation-job/)?[a-z0-9]{12})$` | The Amazon Resource Name (ARN) of the batch inference job. |

Response (`GetModelInvocationJobResponse`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `jobArn` | string | body | length ..1011; pattern `^(arn:aws(-[^:]+)?:bedrock:[a-z0-9-]{1,20}:[0-9]{12}:model-invocation-job/[a-z0-9]{12})$` | The Amazon Resource Name (ARN) of the batch inference job. |
| `jobName` | string | body | length 1..63; pattern `^[a-zA-Z0-9]{1,63}(-*[a-zA-Z0-9\+\-\.]){0,63}$` | The name of the batch inference job. |
| `modelId` | string | body | length 1..2048; pattern `^(arn:aws(-[^:]+)?:bedrock:[a-z0-9-]{1,20}:(([0-9]{12}:custom-model/[a-z0-9-]{1,63}[.]{1}[a-z0-9-:]{1,63}/[a-z0-9]{12}$)\|(:foundation-model/([a-z0-9-]{1,63}[.]{1}[a-z0-9-]{1,63}([.]?[a-z0-9-]{1,63})([:][a-z0-9-]{1,63}){0,2})\|(([0-9a-zA-Z][_-]?)+)$)\|([0-9]{12}:(inference-profile\|application-inference-profile)/[a-zA-Z0-9-:.]+$)))\|([a-z0-9-]{1,63}[.]{1}[a-z0-9-]{1,63}([.]?[a-z0-9-]{1,63})([:][a-z0-9-]{1,63}){0,2})\|(([0-9a-zA-Z][_-]?)+)$` | The unique identifier of the foundation model used for model inference. |
| `clientRequestToken` | string | body | length 1..256; pattern `^[a-zA-Z0-9]{1,256}(-*[a-zA-Z0-9]){0,256}$` | A unique, case-sensitive identifier to ensure that the API request completes no more than one time. If this token matches a previous request, Amazon Bedrock ignores the request, but does not return an error. For more information, see [Ensuring idempotency](https://docs.aws.amazon.com/AWSEC2/latest/APIReference/Run_Instance_Idempotency.html). |
| `roleArn` | string | body | length ..2048; pattern `^arn:aws(-[^:]+)?:iam::([0-9]{12})?:role/.+$` | The Amazon Resource Name (ARN) of the service role with permissions to carry out and manage batch inference. You can use the console to create a default service role or follow the steps at [Create a service role for batch inference](https://docs.aws.amazon.com/bedrock/latest/userguide/batch-iam-sr.html). |
| `status` | [ModelInvocationJobStatus](shapes-2.md#modelinvocationjobstatus) | body |  | The status of the batch inference job.<br>The following statuses are possible:<br>- Submitted – This job has been submitted to a queue for validation.<br>- Validating – This job is being validated for the requirements described in [Format and upload your batch inference data](https://docs.aws.amazon.com/bedrock/latest/userguide/batch-inference-data.html). The criteria include the following:<br>- Your IAM service role has access to the Amazon S3 buckets containing your files.<br>- Your files are .jsonl files and each individual record is a JSON object in the correct format. Note that validation doesn't check if the `modelInput` value matches the request body for the model.<br>- Your files fulfill the requirements for file size and number of records. For more information, see [Quotas for Amazon Bedrock](https://docs.aws.amazon.com/bedrock/latest/userguide/quotas.html).<br>- Scheduled – This job has been validated and is now in a queue. The job will automatically start when it reaches its turn.<br>- Expired – This job timed out because it was scheduled but didn't begin before the set timeout duration. Submit a new job request.<br>- InProgress – This job has begun. You can start viewing the results in the output S3 location.<br>- Completed – This job has successfully completed. View the output files in the output S3 location.<br>- PartiallyCompleted – This job has partially completed. Not all of your records could be processed in time. View the output files in the output S3 location.<br>- Failed – This job has failed. Check the failure message for any further details. For further assistance, reach out to the [Amazon Web Services Support Center](https://console.aws.amazon.com/support/home/).<br>- Stopped – This job was stopped by a user.<br>- Stopping – This job is being stopped by a user. |
| `message` | string | body | length ..2048; sensitive | If the batch inference job failed, this field contains a message describing why the job failed. |
| `submitTime` | timestamp | body |  | The time at which the batch inference job was submitted. |
| `lastModifiedTime` | timestamp | body |  | The time at which the batch inference job was last modified. |
| `endTime` | timestamp | body |  | The time at which the batch inference job ended. |
| `inputDataConfig` | [ModelInvocationJobInputDataConfig](shapes-3.md#modelinvocationjobinputdataconfig) | body |  | Details about the location of the input to the batch inference job. |
| `outputDataConfig` | [ModelInvocationJobOutputDataConfig](shapes-2.md#modelinvocationjoboutputdataconfig) | body |  | Details about the location of the output of the batch inference job. |
| `vpcConfig` | [VpcConfig](shapes-3.md#vpcconfig) | body |  | The configuration of the Virtual Private Cloud (VPC) for the data in the batch inference job. For more information, see [Protect batch inference jobs using a VPC](https://docs.aws.amazon.com/bedrock/latest/userguide/batch-vpc). |
| `timeoutDurationInHours` | integer | body | range 24..168 | The number of hours after which batch inference job was set to time out. |
| `jobExpirationTime` | timestamp | body |  | The time at which the batch inference job times or timed out. |
| `modelInvocationType` | [ModelInvocationType](shapes-2.md#modelinvocationtype) | body |  | The invocation endpoint for ModelInvocationJob |
| `totalRecordCount` | long | body | range 0.. | The total number of records in the batch inference job. |
| `processedRecordCount` | long | body | range 0.. | The number of records that have been processed in the batch inference job. |
| `successRecordCount` | long | body | range 0.. | The number of records that were successfully processed in the batch inference job. |
| `errorRecordCount` | long | body | range 0.. | The number of records that failed to process in the batch inference job. |

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`InternalServerException`](shapes-2.md#internalserverexception), [`ResourceNotFoundException`](shapes-3.md#resourcenotfoundexception), [`ThrottlingException`](shapes-3.md#throttlingexception), [`ValidationException`](shapes-3.md#validationexception)

### `GetModelInvocationLoggingConfiguration`

- Get the current configuration values for model invocation logging.
- HTTP: `GET /logging/modelinvocations` (success 200)
- CLI: `aws bedrock get-model-invocation-logging-configuration`
- boto3: `get_model_invocation_logging_configuration` (client `bedrock`)
- IAM actions: `bedrock:CallWithBearerToken`, `bedrock:GetModelInvocationLoggingConfiguration`
- Read-only

Request (`GetModelInvocationLoggingConfigurationRequest`):

(no members)

Response (`GetModelInvocationLoggingConfigurationResponse`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `loggingConfig` | [LoggingConfig](shapes-3.md#loggingconfig) | body |  | The current configuration values. |

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`InternalServerException`](shapes-2.md#internalserverexception), [`ThrottlingException`](shapes-3.md#throttlingexception)

### `GetOrganizationDataRetentionStorage`

- Returns the organization's retention storage configuration for a model provider. The caller must be the organization's management account or a delegated administrator. Returns ResourceNotFoundException when no configuration exists.
- HTTP: `GET /v1/data_retention/organization-storage/{modelProvider}` (success 200)
- CLI: `aws bedrock get-organization-data-retention-storage`
- boto3: `get_organization_data_retention_storage` (client `bedrock`)
- IAM actions: `bedrock:GetOrganizationDataRetentionStorage`
- Read-only

Request (`GetOrganizationDataRetentionStorageRequest`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `modelProvider` | [DataRetentionStorageModelProvider](shapes-1.md#dataretentionstoragemodelprovider) | uri | yes |  | The model provider whose retention storage configuration is addressed by this request. |

Response (`GetOrganizationDataRetentionStorageResponse`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `scope` | [DataRetentionStorageScope](shapes-1.md#dataretentionstoragescope) | body |  | Scope addressed by the operation that returned this record. |
| `modelProvider` | [DataRetentionStorageModelProvider](shapes-1.md#dataretentionstoragemodelprovider) | body |  | Model provider this configuration applies to. |
| `storageDestination` | [DataRetentionStorageDestination](shapes-1.md#dataretentionstoragedestination) | body |  | Where this record delivers retained data. |
| `storageConfiguration` | [DataRetentionStorageConfiguration](shapes-1.md#dataretentionstorageconfiguration) | body |  | The stored destination and key. Present only when storageDestination is customer_managed. |
| `updatedAt` | timestamp | body |  | Time the stored record last changed. |
| `kmsKeyStatus` | [DataRetentionStorageResourceStatus](shapes-1.md#dataretentionstorageresourcestatus) | body |  | Validation state of the KMS key. Present only when storageDestination is customer_managed. |
| `s3BucketStatus` | [DataRetentionStorageResourceStatus](shapes-1.md#dataretentionstorageresourcestatus) | body |  | Validation state of the bucket. Present only when storageDestination is customer_managed. |

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`InternalServerException`](shapes-2.md#internalserverexception), [`ResourceNotFoundException`](shapes-3.md#resourcenotfoundexception), [`ThrottlingException`](shapes-3.md#throttlingexception), [`ValidationException`](shapes-3.md#validationexception)

### `GetProject`

- Retrieves a project.
- HTTP: `GET /projects/{projectIdentifier}` (success 200)
- CLI: `aws bedrock get-project`
- boto3: `get_project` (client `bedrock`)
- IAM actions: `bedrock:CallWithBearerToken`, `bedrock:GetProject`
- Read-only

Request (`GetProjectRequest`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `projectIdentifier` | string | uri | yes | length 1..2048; pattern `^([a-zA-Z0-9_-]+\|arn:aws(-[^:]+)?:bedrock:[0-9a-z-]{1,20}:[0-9]{12}:project/[a-zA-Z0-9_-]+)$` | The id or ARN of the project to retrieve. |

Response (`GetProjectResponse`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `id` | string | body | length 1..64; pattern `^[a-zA-Z0-9_-]+$` | The project ID. The account's default project uses `default`; a named project's generated ID starts with `proj_`. |
| `arn` | string | body | length 1..2048; pattern `^arn:aws(-[^:]+)?:bedrock:[0-9a-z-]{1,20}:[0-9]{12}:project/[a-zA-Z0-9_-]+$` | The Amazon Resource Name (ARN) of the project. |
| `name` | string | body | length 1..127; pattern `\S`; sensitive | The project's display name. Project names do not have to be unique. |
| `status` | [ProjectStatus](shapes-2.md#projectstatus) | body |  | The project's lifecycle status. |
| `createdAt` | timestamp | body |  | The time the project was created. |
| `archivedAt` | timestamp | body |  | The time the project was archived. |
| `dataRetention` | [ProjectDataRetention](shapes-2.md#projectdataretention) | body |  | The project's data retention setting. A mode of `inherit` defers to the account setting or model default. |

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`InternalServerException`](shapes-2.md#internalserverexception), [`ResourceNotFoundException`](shapes-3.md#resourcenotfoundexception), [`ThrottlingException`](shapes-3.md#throttlingexception), [`ValidationException`](shapes-3.md#validationexception)

### `GetProjectDataRetentionStorage`

- Returns a project's retention storage configuration for a model provider. Returns ResourceNotFoundException when the project does not exist, is not owned by the calling account, or has no configuration.
- HTTP: `GET /v1/projects/{projectIdentifier}/data_retention/storage/{modelProvider}` (success 200)
- CLI: `aws bedrock get-project-data-retention-storage`
- boto3: `get_project_data_retention_storage` (client `bedrock`)
- IAM actions: `bedrock:CallWithBearerToken`, `bedrock:GetProjectDataRetentionStorage`
- Read-only

Request (`GetProjectDataRetentionStorageRequest`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `projectIdentifier` | string | uri | yes | length 1..2048; pattern `^([a-zA-Z0-9_-]+\|arn:aws(-[^:]+)?:bedrock:[0-9a-z-]{1,20}:[0-9]{12}:project/[a-zA-Z0-9_-]+)$` | The ID or ARN of a named project owned by the calling account in this AWS Region. The default project is not supported; use the account-level retention storage operations instead. |
| `modelProvider` | [DataRetentionStorageModelProvider](shapes-1.md#dataretentionstoragemodelprovider) | uri | yes |  | The model provider whose retention storage configuration is addressed by this request. |

Response (`GetProjectDataRetentionStorageResponse`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `scope` | [DataRetentionStorageScope](shapes-1.md#dataretentionstoragescope) | body |  | Scope addressed by the operation that returned this record. |
| `modelProvider` | [DataRetentionStorageModelProvider](shapes-1.md#dataretentionstoragemodelprovider) | body |  | Model provider this configuration applies to. |
| `storageDestination` | [DataRetentionStorageDestination](shapes-1.md#dataretentionstoragedestination) | body |  | Where this record delivers retained data. |
| `storageConfiguration` | [DataRetentionStorageConfiguration](shapes-1.md#dataretentionstorageconfiguration) | body |  | The stored destination and key. Present only when storageDestination is customer_managed. |
| `updatedAt` | timestamp | body |  | Time the stored record last changed. |
| `kmsKeyStatus` | [DataRetentionStorageResourceStatus](shapes-1.md#dataretentionstorageresourcestatus) | body |  | Validation state of the KMS key. Present only when storageDestination is customer_managed. |
| `s3BucketStatus` | [DataRetentionStorageResourceStatus](shapes-1.md#dataretentionstorageresourcestatus) | body |  | Validation state of the bucket. Present only when storageDestination is customer_managed. |
| `projectArn` | string | body | length 1..2048; pattern `^arn:aws(-[^:]+)?:bedrock:[0-9a-z-]{1,20}:[0-9]{12}:project/[a-zA-Z0-9_-]+$` | ARN of the configured project. |

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`InternalServerException`](shapes-2.md#internalserverexception), [`ResourceNotFoundException`](shapes-3.md#resourcenotfoundexception), [`ThrottlingException`](shapes-3.md#throttlingexception), [`ValidationException`](shapes-3.md#validationexception)

### `GetPromptRouter`

- Retrieves details about a prompt router.
- HTTP: `GET /prompt-routers/{promptRouterArn}` (success 200)
- CLI: `aws bedrock get-prompt-router`
- boto3: `get_prompt_router` (client `bedrock`)
- IAM actions: `bedrock:CallWithBearerToken`, `bedrock:GetPromptRouter`
- Read-only

Request (`GetPromptRouterRequest`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `promptRouterArn` | string | uri | yes | length 1..2048; pattern `^arn:aws(-[^:]+)?:bedrock:[a-z0-9-]{1,20}:[0-9]{12}:default-prompt-router/[a-zA-Z0-9-:.]+$` | The prompt router's ARN |

Response (`GetPromptRouterResponse`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `promptRouterName` | string | body | length 1..64; pattern `^([0-9a-zA-Z][ _-]?)+$` | The router's name. |
| `routingCriteria` | [RoutingCriteria](shapes-3.md#routingcriteria) | body |  | The router's routing criteria. |
| `description` | string | body | length 1..200; pattern `^([0-9a-zA-Z:.][ _-]?)+$`; sensitive | The router's description. |
| `createdAt` | timestamp | body |  | When the router was created. |
| `updatedAt` | timestamp | body |  | When the router was updated. |
| `promptRouterArn` | string | body | length 1..2048; pattern `^arn:aws(-[^:]+)?:bedrock:[a-z0-9-]{1,20}:[0-9]{12}:default-prompt-router/[a-zA-Z0-9-:.]+$` | The prompt router's ARN |
| `models` | list<[PromptRouterTargetModel](shapes-2.md#promptroutertargetmodel)> | body |  | The router's models. |
| `fallbackModel` | [PromptRouterTargetModel](shapes-2.md#promptroutertargetmodel) | body |  | The router's fallback model. |
| `status` | [PromptRouterStatus](shapes-2.md#promptrouterstatus) | body |  | The router's status. |
| `type` | [PromptRouterType](shapes-2.md#promptroutertype) | body |  | The router's type. |

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`InternalServerException`](shapes-2.md#internalserverexception), [`ResourceNotFoundException`](shapes-3.md#resourcenotfoundexception), [`ThrottlingException`](shapes-3.md#throttlingexception), [`ValidationException`](shapes-3.md#validationexception)

### `GetProvisionedModelThroughput`

- Returns details for a Provisioned Throughput. For more information, see [Provisioned Throughput](https://docs.aws.amazon.com/bedrock/latest/userguide/prov-throughput.html) in the [Amazon Bedrock User Guide](https://docs.aws.amazon.com/bedrock/latest/userguide/what-is-service.html).
- HTTP: `GET /provisioned-model-throughput/{provisionedModelId}` (success 200)
- CLI: `aws bedrock get-provisioned-model-throughput`
- boto3: `get_provisioned_model_throughput` (client `bedrock`)
- IAM actions: `bedrock:CallWithBearerToken`, `bedrock:GetProvisionedModelThroughput`
- Read-only

Request (`GetProvisionedModelThroughputRequest`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `provisionedModelId` | string | uri | yes | pattern `^((([0-9a-zA-Z][_-]?)+)\|(arn:aws(-[^:]+)?:bedrock:[a-z0-9-]{1,20}:[0-9]{12}:provisioned-model/[a-z0-9]{12}))$` | The Amazon Resource Name (ARN) or name of the Provisioned Throughput. |

Response (`GetProvisionedModelThroughputResponse`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `modelUnits` | integer | body | range 1.. | The number of model units allocated to this Provisioned Throughput. |
| `desiredModelUnits` | integer | body | range 1.. | The number of model units that was requested for this Provisioned Throughput. |
| `provisionedModelName` | string | body | length 1..63; pattern `^([0-9a-zA-Z][_-]?)+$` | The name of the Provisioned Throughput. |
| `provisionedModelArn` | string | body | pattern `^arn:aws(-[^:]+)?:bedrock:[a-z0-9-]{1,20}:[0-9]{12}:provisioned-model/[a-z0-9]{12}$` | The Amazon Resource Name (ARN) of the Provisioned Throughput. |
| `modelArn` | string | body | length 20..1011; pattern `^arn:aws(-[^:]+)?:bedrock:[a-z0-9-]{1,20}:(([0-9]{12}:custom-model/((imported)\|([a-z0-9-]{1,63}[.]{1}[a-z0-9-]{1,63}))(([:][a-z0-9-]{1,63}){0,2})?/[a-z0-9]{12})\|(:foundation-model/[a-z0-9-]{1,63}[.]{1}([a-z0-9-]{1,63}[.]){0,2}[a-z0-9-]{1,63}([:][a-z0-9-]{1,63}){0,2}))$` | The Amazon Resource Name (ARN) of the model associated with this Provisioned Throughput. |
| `desiredModelArn` | string | body | length 20..1011; pattern `^arn:aws(-[^:]+)?:bedrock:[a-z0-9-]{1,20}:(([0-9]{12}:custom-model/((imported)\|([a-z0-9-]{1,63}[.]{1}[a-z0-9-]{1,63}))(([:][a-z0-9-]{1,63}){0,2})?/[a-z0-9]{12})\|(:foundation-model/[a-z0-9-]{1,63}[.]{1}([a-z0-9-]{1,63}[.]){0,2}[a-z0-9-]{1,63}([:][a-z0-9-]{1,63}){0,2}))$` | The Amazon Resource Name (ARN) of the model requested to be associated to this Provisioned Throughput. This value differs from the `modelArn` if updating hasn't completed. |
| `foundationModelArn` | string | body | pattern `^arn:aws(-[^:]+)?:bedrock:[a-z0-9-]{1,20}::foundation-model/[a-z0-9-]{1,63}[.]{1}([a-z0-9-]{1,63}[.]){0,2}[a-z0-9-]{1,63}([:][a-z0-9-]{1,63}){0,2}$` | The Amazon Resource Name (ARN) of the base model for which the Provisioned Throughput was created, or of the base model that the custom model for which the Provisioned Throughput was created was customized. |
| `status` | [ProvisionedModelStatus](shapes-2.md#provisionedmodelstatus) | body |  | The status of the Provisioned Throughput. |
| `creationTime` | timestamp | body |  | The timestamp of the creation time for this Provisioned Throughput. |
| `lastModifiedTime` | timestamp | body |  | The timestamp of the last time that this Provisioned Throughput was modified. |
| `failureMessage` | string | body | length ..2048 | A failure message for any issues that occurred during creation, updating, or deletion of the Provisioned Throughput. |
| `commitmentDuration` | [CommitmentDuration](shapes-1.md#commitmentduration) | body |  | Commitment duration of the Provisioned Throughput. |
| `commitmentExpirationTime` | timestamp | body |  | The timestamp for when the commitment term for the Provisioned Throughput expires. |

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`InternalServerException`](shapes-2.md#internalserverexception), [`ResourceNotFoundException`](shapes-3.md#resourcenotfoundexception), [`ThrottlingException`](shapes-3.md#throttlingexception), [`ValidationException`](shapes-3.md#validationexception)

### `GetResourcePolicy`

- Gets the resource policy document for a Bedrock resource
- HTTP: `GET /resource-policy/{resourceArn}` (success 200)
- CLI: `aws bedrock get-resource-policy`
- boto3: `get_resource_policy` (client `bedrock`)
- IAM actions: `bedrock:GetResourcePolicy`
- Read-only

Request (`GetResourcePolicyRequest`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `resourceArn` | string | uri | yes | length 1..255 | The ARN of the Bedrock resource to which this resource policy applies. |

Response (`GetResourcePolicyResponse`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `resourcePolicy` | string | body | length 1..20480; pattern `^[\t\n\r -ÿ]+$` | The JSON string representing the Bedrock resource policy. |

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`InternalServerException`](shapes-2.md#internalserverexception), [`ResourceNotFoundException`](shapes-3.md#resourcenotfoundexception), [`ThrottlingException`](shapes-3.md#throttlingexception), [`ValidationException`](shapes-3.md#validationexception)

### `GetTrustedAccessProgram`

- Gets trusted access program details and resolves participation for your account and its current organization. If you specify a project, Amazon Bedrock resolves participation for the project, including inheritance from the account and organization. Archived projects remain readable until they expire. Returns the same flat summary as a ListTrustedAccessPrograms item. An absent or invisible program returns ResourceNotFoundException.
- HTTP: `GET /trusted-access-programs/{programIdentifier}` (success 200)
- CLI: `aws bedrock get-trusted-access-program`
- boto3: `get_trusted_access_program` (client `bedrock`)
- IAM actions: `bedrock:CallWithBearerToken`, `bedrock:GetTrustedAccessProgram`
- Read-only

Request (`GetTrustedAccessProgramRequest`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `programIdentifier` | string | uri | yes | length 3..115; pattern `^([a-z0-9]+-[a-z0-9-]+\|arn:aws(-[^:]+)?:bedrock::aws:trusted-access-program/[a-z0-9]+-[a-z0-9-]+)$` | Identifier of the trusted access program. |
| `projectIdentifier` | string | query `projectIdentifier` | no | length 1..2048; pattern `^([a-zA-Z0-9_-]+\|arn:aws(-[^:]+)?:bedrock:[0-9a-z-]{1,20}:[0-9]{12}:project/[a-zA-Z0-9_-]+)$` | The ID or ARN of a named Bedrock project owned by the calling account in this Region. When omitted, resolves participation for the calling account, including participation inherited from its current organization. When specified, resolves participation for the project, including participation inherited from the account and its current organization. You cannot specify the default project. Omit this field to resolve its inherited participation. An ARN from another account, Region, or partition returns ValidationException. A project that does not exist in the calling account returns ResourceNotFoundException. |

Response (`GetTrustedAccessProgramResponse`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `programId` | string | body | length 3..64; pattern `^[a-z0-9]+-[a-z0-9-]+$` | Identifier of the trusted access program. |
| `name` | string | body | length 1..128 | Display name of the program. |
| `description` | string | body |  | Description of the program and its effects on model access or data handling. |
| `providerName` | string | body | length 1..20; pattern `^.*$` | Name of the model provider offering the program. |
| `detailsUrl` | string | body | length 1..4096; pattern `^https://[^\s]+$` | URL with program details, terms, and instructions for obtaining access. |
| `enrollmentUrl` | string | body | length 1..4096; pattern `^https://[^\s]+$` | Provider application intake URL. Omitted when the program has no customer-facing intake URL. |
| `status` | [TrustedAccessProgramStatus](shapes-3.md#trustedaccessprogramstatus) | body |  | Participation status resolved for the account and optional project context. |
| `statusReason` | string | body |  | Nonempty explanation for requestable or revoked status. Omitted for other statuses. |
| `source` | [TrustedAccessProgramScope](shapes-3.md#trustedaccessprogramscope) | body |  | Scope deciding the status. This can differ from the scope supplying the resolved opt-in preference and enrollment timestamps. |
| `eligibilityScope` | [TrustedAccessProgramScope](shapes-3.md#trustedaccessprogramscope) | body |  | Scope supplying the applicable approval or most-specific revocation. Omitted when no approval or revocation applies. |
| `resolvedFor` | [TrustedAccessResolutionContext](shapes-3.md#trustedaccessresolutioncontext) | body |  | Account and optional project context for which participation was resolved. |
| `optIn` | [TrustedAccessProgramOptIn](shapes-3.md#trustedaccessprogramoptin) | body |  | Resolved customer preference, preserved independently of eligibility, including while revoked. |
| `updatedAt` | timestamp | body |  | Last change to the enrollment supplying the resolved opt-in. Present for enabled or disabled, including while revoked; omitted for inherit. |

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`InternalServerException`](shapes-2.md#internalserverexception), [`ResourceNotFoundException`](shapes-3.md#resourcenotfoundexception), [`ThrottlingException`](shapes-3.md#throttlingexception), [`ValidationException`](shapes-3.md#validationexception)

### `GetTrustedAccessProgramAccountEnrollment`

- Gets the calling account's stored enrollment setting for a trusted access program. The account is derived from the authenticated caller. Use GetTrustedAccessProgram to retrieve the resolved participation status, including organization inheritance. If no enrollment is stored, returns inherit without timestamps.
- HTTP: `GET /trusted-access-programs/{programIdentifier}/account-enrollment` (success 200)
- CLI: `aws bedrock get-trusted-access-program-account-enrollment`
- boto3: `get_trusted_access_program_account_enrollment` (client `bedrock`)
- IAM actions: `bedrock:GetTrustedAccessProgramAccountEnrollment`
- Read-only

Request (`GetTrustedAccessProgramAccountEnrollmentRequest`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `programIdentifier` | string | uri | yes | length 3..115; pattern `^([a-z0-9]+-[a-z0-9-]+\|arn:aws(-[^:]+)?:bedrock::aws:trusted-access-program/[a-z0-9]+-[a-z0-9-]+)$` | The identifier of the trusted access program. |

Response (`GetTrustedAccessProgramAccountEnrollmentResponse`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `optIn` | [TrustedAccessProgramOptIn](shapes-3.md#trustedaccessprogramoptin) | body |  | Stored preference at the addressed scope. A missing enrollment returns inherit without updatedAt. |
| `updatedAt` | timestamp | body |  | Last change to the stored enrollment. Present whenever a row exists, including an explicitly stored inherit setting. |

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`InternalServerException`](shapes-2.md#internalserverexception), [`ResourceNotFoundException`](shapes-3.md#resourcenotfoundexception), [`ThrottlingException`](shapes-3.md#throttlingexception), [`ValidationException`](shapes-3.md#validationexception)

### `GetTrustedAccessProgramOrganizationEnrollment`

- Gets the current organization's stored enrollment setting for a trusted access program. The organization and payer account are derived from the authenticated context. Requires operation permission and management-account or Bedrock-specific delegated-administrator authority. The setting can differ from the caller's resolved status returned by GetTrustedAccessProgram. If no enrollment is stored, returns inherit without timestamps.
- HTTP: `GET /trusted-access-programs/{programIdentifier}/organization-enrollment` (success 200)
- CLI: `aws bedrock get-trusted-access-program-organization-enrollment`
- boto3: `get_trusted_access_program_organization_enrollment` (client `bedrock`)
- IAM actions: `bedrock:GetTrustedAccessProgramOrganizationEnrollment`
- Read-only

Request (`GetTrustedAccessProgramOrganizationEnrollmentRequest`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `programIdentifier` | string | uri | yes | length 3..115; pattern `^([a-z0-9]+-[a-z0-9-]+\|arn:aws(-[^:]+)?:bedrock::aws:trusted-access-program/[a-z0-9]+-[a-z0-9-]+)$` | The identifier of the trusted access program. |

Response (`GetTrustedAccessProgramOrganizationEnrollmentResponse`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `optIn` | [TrustedAccessProgramOptIn](shapes-3.md#trustedaccessprogramoptin) | body |  | Stored preference at the addressed scope. A missing enrollment returns inherit without updatedAt. |
| `updatedAt` | timestamp | body |  | Last change to the stored enrollment. Present whenever a row exists, including an explicitly stored inherit setting. |

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`InternalServerException`](shapes-2.md#internalserverexception), [`ResourceNotFoundException`](shapes-3.md#resourcenotfoundexception), [`ThrottlingException`](shapes-3.md#throttlingexception), [`ValidationException`](shapes-3.md#validationexception)

### `GetTrustedAccessProgramProjectEnrollment`

- Gets a named project's stored enrollment setting for a trusted access program. The project must exist in this Region and be owned by the calling account. Archived projects remain readable until they expire. Use GetTrustedAccessProgram with projectIdentifier to retrieve resolved participation, including account and organization inheritance. If no enrollment is stored, returns inherit without timestamps.
- HTTP: `GET /trusted-access-programs/{programIdentifier}/project-enrollment/{projectIdentifier}` (success 200)
- CLI: `aws bedrock get-trusted-access-program-project-enrollment`
- boto3: `get_trusted_access_program_project_enrollment` (client `bedrock`)
- IAM actions: `bedrock:GetTrustedAccessProgramProjectEnrollment`
- Read-only

Request (`GetTrustedAccessProgramProjectEnrollmentRequest`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `programIdentifier` | string | uri | yes | length 3..115; pattern `^([a-z0-9]+-[a-z0-9-]+\|arn:aws(-[^:]+)?:bedrock::aws:trusted-access-program/[a-z0-9]+-[a-z0-9-]+)$` | The identifier of the trusted access program. |
| `projectIdentifier` | string | uri | yes | length 1..2048; pattern `^([a-zA-Z0-9_-]+\|arn:aws(-[^:]+)?:bedrock:[0-9a-z-]{1,20}:[0-9]{12}:project/[a-zA-Z0-9_-]+)$` | The id or ARN of the named Bedrock project. The default project is not supported; use GetTrustedAccessProgramAccountEnrollment for account-level enrollment. An ARN from another account, Region, or partition returns ValidationException. A project that does not exist in the calling account returns ResourceNotFoundException. |

Response (`GetTrustedAccessProgramProjectEnrollmentResponse`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `optIn` | [TrustedAccessProgramOptIn](shapes-3.md#trustedaccessprogramoptin) | body |  | Stored preference at the addressed scope. A missing enrollment returns inherit without updatedAt. |
| `updatedAt` | timestamp | body |  | Last change to the stored enrollment. Present whenever a row exists, including an explicitly stored inherit setting. |

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`InternalServerException`](shapes-2.md#internalserverexception), [`ResourceNotFoundException`](shapes-3.md#resourcenotfoundexception), [`ThrottlingException`](shapes-3.md#throttlingexception), [`ValidationException`](shapes-3.md#validationexception)

### `GetUseCaseForModelAccess`

- Get usecase for model access.
- HTTP: `GET /use-case-for-model-access` (success 200)
- CLI: `aws bedrock get-use-case-for-model-access`
- boto3: `get_use_case_for_model_access` (client `bedrock`)
- IAM actions: `bedrock:CallWithBearerToken`, `bedrock:GetUseCaseForModelAccess`
- Read-only

Request (`GetUseCaseForModelAccessRequest`):

(no members)

Response (`GetUseCaseForModelAccessResponse`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `formData` | blob | body | length 10..16384 | Get customer profile Response. |

Errors: [`InternalServerException`](shapes-2.md#internalserverexception), [`ResourceNotFoundException`](shapes-3.md#resourcenotfoundexception), [`ThrottlingException`](shapes-3.md#throttlingexception), [`ValidationException`](shapes-3.md#validationexception)

### `ListAdvancedPromptOptimizationJobs`

- Lists the advanced prompt optimization jobs in your account.
- HTTP: `GET /advanced-prompt-optimization-jobs` (success 200)
- CLI: `aws bedrock list-advanced-prompt-optimization-jobs`
- boto3: `list_advanced_prompt_optimization_jobs` (client `bedrock`)
- IAM actions: `bedrock:CallWithBearerToken`, `bedrock:ListAdvancedPromptOptimizationJobs`
- Paginated: inputToken `nextToken`, outputToken `nextToken`, pageSize `maxResults`, items `jobSummaries`
- Read-only

Request (`ListAdvancedPromptOptimizationJobsRequest`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `maxResults` | integer | query `maxResults` | no | range 1..1000 | The maximum number of results to return in the response. |
| `nextToken` | string | query `nextToken` | no | length 1..2048; pattern `^\S*$` | If the total number of results is greater than the `maxResults` value provided in the request, use this token in a subsequent request to get the next set of results. |
| `sortBy` | [SortJobsBy](shapes-3.md#sortjobsby) | query `sortBy` | no |  | The field to sort the results by. |
| `sortOrder` | [SortOrder](shapes-3.md#sortorder) | query `sortOrder` | no |  | The sort order for the results. |

Response (`ListAdvancedPromptOptimizationJobsResponse`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `jobSummaries` | list<[AdvancedPromptOptimizationJobSummary](shapes-1.md#advancedpromptoptimizationjobsummary)> | body |  | A list of advanced prompt optimization job summaries. |
| `nextToken` | string | body | length 1..2048; pattern `^\S*$` | If the total number of results is greater than the `maxResults` value provided in the request, use this token in a subsequent request to get the next set of results. |

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`InternalServerException`](shapes-2.md#internalserverexception), [`ThrottlingException`](shapes-3.md#throttlingexception), [`ValidationException`](shapes-3.md#validationexception)

### `ListAutomatedReasoningPolicies`

- Lists all Automated Reasoning policies in your account, with optional filtering by policy ARN. This helps you manage and discover existing policies.
- HTTP: `GET /automated-reasoning-policies` (success 200)
- CLI: `aws bedrock list-automated-reasoning-policies`
- boto3: `list_automated_reasoning_policies` (client `bedrock`)
- IAM actions: `bedrock:CallWithBearerToken`, `bedrock:ListAutomatedReasoningPolicies`
- Paginated: inputToken `nextToken`, items `automatedReasoningPolicySummaries`, outputToken `nextToken`, pageSize `maxResults`
- Read-only

Request (`ListAutomatedReasoningPoliciesRequest`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `policyArn` | string | query `policyArn` | no | length 1..2048; pattern `^arn:aws(-[^:]+)?:bedrock:[a-z0-9-]{1,20}:[0-9]{12}:automated-reasoning-policy/[a-z0-9]{12}(:([1-9][0-9]{0,11}))?$` | Optional filter to list only the policy versions with the specified Amazon Resource Name (ARN). If not provided, the DRAFT versions for all policies are listed. |
| `nextToken` | string | query `nextToken` | no | length 1..2048; pattern `^\S*$` | The pagination token from a previous request to retrieve the next page of results. |
| `maxResults` | integer | query `maxResults` | no | range 1..1000; model default `25` | The maximum number of policies to return in a single call. |

Response (`ListAutomatedReasoningPoliciesResponse`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `automatedReasoningPolicySummaries` | list<[AutomatedReasoningPolicySummary](shapes-1.md#automatedreasoningpolicysummary)> | body | length 0..1000 | A list of Automated Reasoning policy summaries. |
| `nextToken` | string | body | length 1..2048; pattern `^\S*$` | The pagination token to use in a subsequent request to retrieve the next page of results. |

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`InternalServerException`](shapes-2.md#internalserverexception), [`ResourceNotFoundException`](shapes-3.md#resourcenotfoundexception), [`ThrottlingException`](shapes-3.md#throttlingexception), [`ValidationException`](shapes-3.md#validationexception)

### `ListAutomatedReasoningPolicyBuildWorkflows`

- Lists all build workflows for an Automated Reasoning policy, showing the history of policy creation and modification attempts.
- HTTP: `GET /automated-reasoning-policies/{policyArn}/build-workflows` (success 200)
- CLI: `aws bedrock list-automated-reasoning-policy-build-workflows`
- boto3: `list_automated_reasoning_policy_build_workflows` (client `bedrock`)
- IAM actions: `bedrock:ListAutomatedReasoningPolicyBuildWorkflows`
- Paginated: inputToken `nextToken`, items `automatedReasoningPolicyBuildWorkflowSummaries`, outputToken `nextToken`, pageSize `maxResults`
- Read-only

Request (`ListAutomatedReasoningPolicyBuildWorkflowsRequest`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `policyArn` | string | uri | yes | length 1..2048; pattern `^arn:aws(-[^:]+)?:bedrock:[a-z0-9-]{1,20}:[0-9]{12}:automated-reasoning-policy/[a-z0-9]{12}(:([1-9][0-9]{0,11}))?$` | The Amazon Resource Name (ARN) of the Automated Reasoning policy whose build workflows you want to list. |
| `nextToken` | string | query `nextToken` | no | length 1..2048; pattern `^\S*$` | A pagination token from a previous request to continue listing build workflows from where the previous request left off. |
| `maxResults` | integer | query `maxResults` | no | range 1..1000; model default `25` | The maximum number of build workflows to return in a single response. Valid range is 1-100. |

Response (`ListAutomatedReasoningPolicyBuildWorkflowsResponse`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `automatedReasoningPolicyBuildWorkflowSummaries` | list<[AutomatedReasoningPolicyBuildWorkflowSummary](shapes-1.md#automatedreasoningpolicybuildworkflowsummary)> | body | length 0..1000 | A list of build workflow summaries, each containing key information about a build workflow including its status and timestamps. |
| `nextToken` | string | body | length 1..2048; pattern `^\S*$` | A pagination token to use in subsequent requests to retrieve additional build workflows. |

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`InternalServerException`](shapes-2.md#internalserverexception), [`ResourceNotFoundException`](shapes-3.md#resourcenotfoundexception), [`ThrottlingException`](shapes-3.md#throttlingexception), [`ValidationException`](shapes-3.md#validationexception)

### `ListAutomatedReasoningPolicyTestCases`

- Lists tests for an Automated Reasoning policy. We recommend using pagination to ensure that the operation returns quickly and successfully.
- HTTP: `GET /automated-reasoning-policies/{policyArn}/test-cases` (success 200)
- CLI: `aws bedrock list-automated-reasoning-policy-test-cases`
- boto3: `list_automated_reasoning_policy_test_cases` (client `bedrock`)
- IAM actions: `bedrock:ListAutomatedReasoningPolicyTestCases`
- Paginated: inputToken `nextToken`, items `testCases`, outputToken `nextToken`, pageSize `maxResults`
- Read-only

Request (`ListAutomatedReasoningPolicyTestCasesRequest`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `policyArn` | string | uri | yes | length 1..2048; pattern `^arn:aws(-[^:]+)?:bedrock:[a-z0-9-]{1,20}:[0-9]{12}:automated-reasoning-policy/[a-z0-9]{12}(:([1-9][0-9]{0,11}))?$` | The Amazon Resource Name (ARN) of the Automated Reasoning policy for which to list tests. |
| `nextToken` | string | query `nextToken` | no | length 1..2048; pattern `^\S*$` | The pagination token from a previous request to retrieve the next page of results. |
| `maxResults` | integer | query `maxResults` | no | range 1..1000; model default `25` | The maximum number of tests to return in a single call. |

Response (`ListAutomatedReasoningPolicyTestCasesResponse`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `testCases` | list<[AutomatedReasoningPolicyTestCase](shapes-1.md#automatedreasoningpolicytestcase)> | body | length 0..1000 | A list of tests for the specified policy. |
| `nextToken` | string | body | length 1..2048; pattern `^\S*$` | The pagination token to use in a subsequent request to retrieve the next page of results. |

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`InternalServerException`](shapes-2.md#internalserverexception), [`ResourceNotFoundException`](shapes-3.md#resourcenotfoundexception), [`ThrottlingException`](shapes-3.md#throttlingexception), [`ValidationException`](shapes-3.md#validationexception)

### `ListAutomatedReasoningPolicyTestResults`

- Lists test results for an Automated Reasoning policy, showing how the policy performed against various test scenarios and validation checks.
- HTTP: `GET /automated-reasoning-policies/{policyArn}/build-workflows/{buildWorkflowId}/test-results` (success 200)
- CLI: `aws bedrock list-automated-reasoning-policy-test-results`
- boto3: `list_automated_reasoning_policy_test_results` (client `bedrock`)
- IAM actions: `bedrock:ListAutomatedReasoningPolicyTestResults`
- Paginated: inputToken `nextToken`, items `testResults`, outputToken `nextToken`, pageSize `maxResults`
- Read-only

Request (`ListAutomatedReasoningPolicyTestResultsRequest`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `policyArn` | string | uri | yes | length 1..2048; pattern `^arn:aws(-[^:]+)?:bedrock:[a-z0-9-]{1,20}:[0-9]{12}:automated-reasoning-policy/[a-z0-9]{12}(:([1-9][0-9]{0,11}))?$` | The Amazon Resource Name (ARN) of the Automated Reasoning policy whose test results you want to list. |
| `buildWorkflowId` | string | uri | yes | length ..36; pattern `^[a-f0-9]{8}-?[a-f0-9]{4}-?4[a-f0-9]{3}-?[89ab][a-f0-9]{3}-?[a-f0-9]{12}$` | The unique identifier of the build workflow whose test results you want to list. |
| `nextToken` | string | query `nextToken` | no | length 1..2048; pattern `^\S*$` | A pagination token from a previous request to continue listing test results from where the previous request left off. |
| `maxResults` | integer | query `maxResults` | no | range 1..1000; model default `25` | The maximum number of test results to return in a single response. Valid range is 1-100. |

Response (`ListAutomatedReasoningPolicyTestResultsResponse`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `testResults` | list<[AutomatedReasoningPolicyTestResult](shapes-1.md#automatedreasoningpolicytestresult)> | body | length 0..5000 | A list of test results, each containing information about how the policy performed on specific test scenarios. |
| `nextToken` | string | body | length 1..2048; pattern `^\S*$` | A pagination token to use in subsequent requests to retrieve additional test results. |

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`InternalServerException`](shapes-2.md#internalserverexception), [`ResourceNotFoundException`](shapes-3.md#resourcenotfoundexception), [`ServiceQuotaExceededException`](shapes-3.md#servicequotaexceededexception), [`ThrottlingException`](shapes-3.md#throttlingexception), [`ValidationException`](shapes-3.md#validationexception)

### `ListCustomModelDeployments`

- Lists custom model deployments in your account. You can filter the results by creation time, name, status, and associated model. Use this operation to manage and monitor your custom model deployments.<br>We recommend using pagination to ensure that the operation returns quickly and successfully.<br>The following actions are related to the `ListCustomModelDeployments` operation:<br>- [CreateCustomModelDeployment](https://docs.aws.amazon.com/bedrock/latest/APIReference/API_CreateCustomModelDeployment.html)<br>- [GetCustomModelDeployment](https://docs.aws.amazon.com/bedrock/latest/APIReference/API_GetCustomModelDeployment.html)<br>- [DeleteCustomModelDeployment](https://docs.aws.amazon.com/bedrock/latest/APIReference/API_DeleteCustomModelDeployment.html)
- HTTP: `GET /model-customization/custom-model-deployments` (success 200)
- CLI: `aws bedrock list-custom-model-deployments`
- boto3: `list_custom_model_deployments` (client `bedrock`)
- IAM actions: `bedrock:CallWithBearerToken`, `bedrock:ListCustomModelDeployments`
- Paginated: inputToken `nextToken`, outputToken `nextToken`, pageSize `maxResults`, items `modelDeploymentSummaries`
- Read-only

Request (`ListCustomModelDeploymentsRequest`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `createdBefore` | timestamp | query `createdBefore` | no |  | Filters deployments created before the specified date and time. |
| `createdAfter` | timestamp | query `createdAfter` | no |  | Filters deployments created after the specified date and time. |
| `nameContains` | string | query `nameContains` | no | length 1..63; pattern `^([0-9a-zA-Z][_-]?){1,63}$` | Filters deployments whose names contain the specified string. |
| `maxResults` | integer | query `maxResults` | no | range 1..1000 | The maximum number of results to return in a single call. |
| `nextToken` | string | query `nextToken` | no | length 1..2048; pattern `^\S*$` | The token for the next set of results. Use this token to retrieve additional results when the response is truncated. |
| `sortBy` | [SortModelsBy](shapes-3.md#sortmodelsby) | query `sortBy` | no |  | The field to sort the results by. The only supported value is `CreationTime`. |
| `sortOrder` | [SortOrder](shapes-3.md#sortorder) | query `sortOrder` | no |  | The sort order for the results. Valid values are `Ascending` and `Descending`. Default is `Descending`. |
| `statusEquals` | [CustomModelDeploymentStatus](shapes-1.md#custommodeldeploymentstatus) | query `statusEquals` | no |  | Filters deployments by status. Valid values are `CREATING`, `ACTIVE`, and `FAILED`. |
| `modelArnEquals` | string | query `modelArnEquals` | no | length 20..1011; pattern `^arn:aws(\|-us-gov\|-cn\|-iso\|-iso-b):bedrock:[a-z0-9-]{1,20}:[0-9]{12}:custom-model/(imported\|[a-z0-9-]{1,63}[.]{1}[a-z0-9-]{1,63}([a-z0-9-]{1,63}[.]){0,2}[a-z0-9-]{1,63}([:][a-z0-9-]{1,63}){0,2})/[a-z0-9]{12}$` | Filters deployments by the Amazon Resource Name (ARN) of the associated custom model. |

Response (`ListCustomModelDeploymentsResponse`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `nextToken` | string | body | length 1..2048; pattern `^\S*$` | The token for the next set of results. This value is null when there are no more results to return. |
| `modelDeploymentSummaries` | list<[CustomModelDeploymentSummary](shapes-1.md#custommodeldeploymentsummary)> | body |  | A list of custom model deployment summaries. |

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`InternalServerException`](shapes-2.md#internalserverexception), [`ThrottlingException`](shapes-3.md#throttlingexception), [`ValidationException`](shapes-3.md#validationexception)

### `ListCustomModels`

- Returns a list of the custom models that you have created with the `CreateModelCustomizationJob` operation.<br>For more information, see [Custom models](https://docs.aws.amazon.com/bedrock/latest/userguide/custom-models.html) in the [Amazon Bedrock User Guide](https://docs.aws.amazon.com/bedrock/latest/userguide/what-is-service.html).
- HTTP: `GET /custom-models` (success 200)
- CLI: `aws bedrock list-custom-models`
- boto3: `list_custom_models` (client `bedrock`)
- IAM actions: `bedrock:CallWithBearerToken`, `bedrock:ListCustomModels`
- Paginated: inputToken `nextToken`, outputToken `nextToken`, pageSize `maxResults`, items `modelSummaries`
- Read-only

Request (`ListCustomModelsRequest`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `creationTimeBefore` | timestamp | query `creationTimeBefore` | no |  | Return custom models created before the specified time. |
| `creationTimeAfter` | timestamp | query `creationTimeAfter` | no |  | Return custom models created after the specified time. |
| `nameContains` | string | query `nameContains` | no | length 1..63; pattern `^([0-9a-zA-Z][_-]?){1,63}$` | Return custom models only if the job name contains these characters. |
| `baseModelArnEquals` | string | query `baseModelArnEquals` | no | length 20..1011; pattern `^arn:aws(-[^:]+)?:bedrock:[a-z0-9-]{1,20}:(([0-9]{12}:custom-model/((imported)\|([a-z0-9-]{1,63}[.]{1}[a-z0-9-]{1,63}))(([:][a-z0-9-]{1,63}){0,2})?/[a-z0-9]{12})\|(:foundation-model/[a-z0-9-]{1,63}[.]{1}([a-z0-9-]{1,63}[.]){0,2}[a-z0-9-]{1,63}([:][a-z0-9-]{1,63}){0,2}))$` | Return custom models only if the base model Amazon Resource Name (ARN) matches this parameter. |
| `foundationModelArnEquals` | string | query `foundationModelArnEquals` | no | pattern `^arn:aws(-[^:]+)?:bedrock:[a-z0-9-]{1,20}::foundation-model/[a-z0-9-]{1,63}[.]{1}([a-z0-9-]{1,63}[.]){0,2}[a-z0-9-]{1,63}([:][a-z0-9-]{1,63}){0,2}$` | Return custom models only if the foundation model Amazon Resource Name (ARN) matches this parameter. |
| `maxResults` | integer | query `maxResults` | no | range 1..1000 | The maximum number of results to return in the response. If the total number of results is greater than this value, use the token returned in the response in the `nextToken` field when making another request to return the next batch of results. |
| `nextToken` | string | query `nextToken` | no | length 1..2048; pattern `^\S*$` | If the total number of results is greater than the `maxResults` value provided in the request, enter the token returned in the `nextToken` field in the response in this field to return the next batch of results. |
| `sortBy` | [SortModelsBy](shapes-3.md#sortmodelsby) | query `sortBy` | no |  | The field to sort by in the returned list of models. |
| `sortOrder` | [SortOrder](shapes-3.md#sortorder) | query `sortOrder` | no |  | The sort order of the results. |
| `isOwned` | boolean | query `isOwned` | no |  | Return custom models depending on if the current account owns them (`true`) or if they were shared with the current account (`false`). |
| `modelStatus` | [ModelStatus](shapes-2.md#modelstatus) | query `modelStatus` | no |  | The status of them model to filter results by. Possible values include:<br>- `Creating` - Include only models that are currently being created and validated.<br>- `Active` - Include only models that have been successfully created and are ready for use.<br>- `Failed` - Include only models where the creation process failed.<br>If you don't specify a status, the API returns models in all states. |

Response (`ListCustomModelsResponse`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `nextToken` | string | body | length 1..2048; pattern `^\S*$` | If the total number of results is greater than the `maxResults` value provided in the request, use this token when making another request in the `nextToken` field to return the next batch of results. |
| `modelSummaries` | list<[CustomModelSummary](shapes-2.md#custommodelsummary)> | body |  | Model summaries. |

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`InternalServerException`](shapes-2.md#internalserverexception), [`ThrottlingException`](shapes-3.md#throttlingexception), [`ValidationException`](shapes-3.md#validationexception)

### `ListEnforcedGuardrailsConfiguration`

- Lists the account-level enforced guardrail configurations.
- HTTP: `GET /enforcedGuardrailsConfiguration` (success 200)
- CLI: `aws bedrock list-enforced-guardrails-configuration`
- boto3: `list_enforced_guardrails_configuration` (client `bedrock`)
- IAM actions: `bedrock:ListEnforcedGuardrailsConfiguration`
- Paginated: inputToken `nextToken`, outputToken `nextToken`, items `guardrailsConfig`
- Read-only

Request (`ListEnforcedGuardrailsConfigurationRequest`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `nextToken` | string | query `nextToken` | no | length 1..2048; pattern `^\S*$` | Opaque continuation token of previous paginated response. |

Response (`ListEnforcedGuardrailsConfigurationResponse`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `guardrailsConfig` | list<[AccountEnforcedGuardrailOutputConfiguration](shapes-3.md#accountenforcedguardrailoutputconfiguration)> | body | length 0..1 | Array of AccountEnforcedGuardrailOutputConfiguration objects. |
| `nextToken` | string | body | length 1..2048; pattern `^\S*$` | Opaque continuation token of previous paginated response. |

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`InternalServerException`](shapes-2.md#internalserverexception), [`ResourceNotFoundException`](shapes-3.md#resourcenotfoundexception), [`ThrottlingException`](shapes-3.md#throttlingexception), [`ValidationException`](shapes-3.md#validationexception)

### `ListEvaluationJobs`

- Lists all existing evaluation jobs.
- HTTP: `GET /evaluation-jobs` (success 200)
- CLI: `aws bedrock list-evaluation-jobs`
- boto3: `list_evaluation_jobs` (client `bedrock`)
- IAM actions: `bedrock:ListEvaluationJobs`
- Paginated: inputToken `nextToken`, outputToken `nextToken`, pageSize `maxResults`, items `jobSummaries`
- Read-only

Request (`ListEvaluationJobsRequest`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `creationTimeAfter` | timestamp | query `creationTimeAfter` | no |  | A filter to only list evaluation jobs created after a specified time. |
| `creationTimeBefore` | timestamp | query `creationTimeBefore` | no |  | A filter to only list evaluation jobs created before a specified time. |
| `statusEquals` | [EvaluationJobStatus](shapes-1.md#evaluationjobstatus) | query `statusEquals` | no |  | A filter to only list evaluation jobs that are of a certain status. |
| `applicationTypeEquals` | [ApplicationType](shapes-1.md#applicationtype) | query `applicationTypeEquals` | no |  | A filter to only list evaluation jobs that are either model evaluations or knowledge base evaluations. |
| `nameContains` | string | query `nameContains` | no | length 1..63; pattern `^[a-z0-9](-*[a-z0-9]){0,62}$` | A filter to only list evaluation jobs that contain a specified string in the job name. |
| `maxResults` | integer | query `maxResults` | no | range 1..1000 | The maximum number of results to return. |
| `nextToken` | string | query `nextToken` | no | length 1..2048; pattern `^\S*$` | Continuation token from the previous response, for Amazon Bedrock to list the next set of results. |
| `sortBy` | [SortJobsBy](shapes-3.md#sortjobsby) | query `sortBy` | no |  | Specifies a creation time to sort the list of evaluation jobs by when they were created. |
| `sortOrder` | [SortOrder](shapes-3.md#sortorder) | query `sortOrder` | no |  | Specifies whether to sort the list of evaluation jobs by either ascending or descending order. |

Response (`ListEvaluationJobsResponse`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `nextToken` | string | body | length 1..2048; pattern `^\S*$` | Continuation token from the previous response, for Amazon Bedrock to list the next set of results. |
| `jobSummaries` | list<[EvaluationSummary](shapes-2.md#evaluationsummary)> | body | length 1..5 | A list of summaries of the evaluation jobs. |

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`InternalServerException`](shapes-2.md#internalserverexception), [`ThrottlingException`](shapes-3.md#throttlingexception), [`ValidationException`](shapes-3.md#validationexception)

### `ListFoundationModelAgreementOffers`

- Get the offers associated with the specified model.
- HTTP: `GET /list-foundation-model-agreement-offers/{modelId}` (success 200)
- CLI: `aws bedrock list-foundation-model-agreement-offers`
- boto3: `list_foundation_model_agreement_offers` (client `bedrock`)
- IAM actions: `bedrock:CallWithBearerToken`, `bedrock:ListFoundationModelAgreementOffers`
- Read-only

Request (`ListFoundationModelAgreementOffersRequest`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `modelId` | string | uri | yes | length ..140; pattern `^[a-z0-9-]{1,63}[.]{1}[a-z0-9-]{1,63}([a-z0-9-]{1,63}[.]){0,2}[a-z0-9-]{1,63}([:][a-z0-9-]{1,63}){0,2}(/[a-z0-9]{12}\|)$` | Model Id of the foundation model. |
| `offerType` | [OfferType](shapes-2.md#offertype) | query `offerType` | no |  | Type of offer associated with the model. |

Response (`ListFoundationModelAgreementOffersResponse`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `modelId` | string | body | length ..140; pattern `^[a-z0-9-]{1,63}[.]{1}[a-z0-9-]{1,63}([a-z0-9-]{1,63}[.]){0,2}[a-z0-9-]{1,63}([:][a-z0-9-]{1,63}){0,2}(/[a-z0-9]{12}\|)$` | Model Id of the foundation model. |
| `offers` | list<[Offer](shapes-3.md#offer)> | body |  | List of the offers associated with the specified model. |

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`InternalServerException`](shapes-2.md#internalserverexception), [`ResourceNotFoundException`](shapes-3.md#resourcenotfoundexception), [`ThrottlingException`](shapes-3.md#throttlingexception), [`ValidationException`](shapes-3.md#validationexception)

### `ListFoundationModels`

- Lists Amazon Bedrock foundation models that you can use. You can filter the results with the request parameters. For more information, see [Foundation models](https://docs.aws.amazon.com/bedrock/latest/userguide/foundation-models.html) in the [Amazon Bedrock User Guide](https://docs.aws.amazon.com/bedrock/latest/userguide/what-is-service.html).
- HTTP: `GET /foundation-models` (success 200)
- CLI: `aws bedrock list-foundation-models`
- boto3: `list_foundation_models` (client `bedrock`)
- IAM actions: `bedrock:CallWithBearerToken`, `bedrock:ListFoundationModels`
- Read-only

Request (`ListFoundationModelsRequest`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `byProvider` | string | query `byProvider` | no | pattern `^[A-Za-z0-9- ]{1,63}$` | Return models belonging to the model provider that you specify. |
| `byCustomizationType` | [ModelCustomization](shapes-2.md#modelcustomization) | query `byCustomizationType` | no |  | Return models that support the customization type that you specify. For more information, see [Custom models](https://docs.aws.amazon.com/bedrock/latest/userguide/custom-models.html) in the [Amazon Bedrock User Guide](https://docs.aws.amazon.com/bedrock/latest/userguide/what-is-service.html). |
| `byOutputModality` | [ModelModality](shapes-2.md#modelmodality) | query `byOutputModality` | no |  | Return models that support the output modality that you specify. |
| `byInferenceType` | [InferenceType](shapes-2.md#inferencetype) | query `byInferenceType` | no |  | Return models that support the inference type that you specify. For more information, see [Provisioned Throughput](https://docs.aws.amazon.com/bedrock/latest/userguide/prov-throughput.html) in the [Amazon Bedrock User Guide](https://docs.aws.amazon.com/bedrock/latest/userguide/what-is-service.html). |
| `projectIdentifier` | string | query `projectIdentifier` | no | length 1..2048; pattern `^([a-zA-Z0-9_-]+\|arn:aws(-[^:]+)?:bedrock:[0-9a-z-]{1,20}:[0-9]{12}:project/[a-zA-Z0-9_-]+)$` | The ID or Amazon Resource Name (ARN) of a project. Amazon Bedrock uses the project's trusted access program participation when determining which models to return. The project must belong to your account in the same AWS Region and partition as the request.<br>If you omit this parameter or specify `default`, Amazon Bedrock uses your account's participation, including organization inheritance. A project that doesn't exist or is archived causes a `ValidationException`. |

Response (`ListFoundationModelsResponse`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `modelSummaries` | list<[FoundationModelSummary](shapes-2.md#foundationmodelsummary)> | body |  | A list of Amazon Bedrock foundation models. |

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`InternalServerException`](shapes-2.md#internalserverexception), [`ThrottlingException`](shapes-3.md#throttlingexception), [`ValidationException`](shapes-3.md#validationexception)

### `ListGuardrails`

- Lists details about all the guardrails in an account. To list the `DRAFT` version of all your guardrails, don't specify the `guardrailIdentifier` field. To list all versions of a guardrail, specify the ARN of the guardrail in the `guardrailIdentifier` field.<br>You can set the maximum number of results to return in a response in the `maxResults` field. If there are more results than the number you set, the response returns a `nextToken` that you can send in another `ListGuardrails` request to see the next batch of results.
- HTTP: `GET /guardrails` (success 200)
- CLI: `aws bedrock list-guardrails`
- boto3: `list_guardrails` (client `bedrock`)
- IAM actions: `bedrock:CallWithBearerToken`, `bedrock:ListGuardrails`
- Paginated: inputToken `nextToken`, outputToken `nextToken`, pageSize `maxResults`, items `guardrails`
- Read-only

Request (`ListGuardrailsRequest`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `guardrailIdentifier` | string | query `guardrailIdentifier` | no | length ..2048; pattern `^(([a-z0-9]+)\|(arn:aws(-[^:]+)?:bedrock:[a-z0-9-]{1,20}:[0-9]{12}:guardrail/[a-z0-9]+))$` | The unique identifier of the guardrail. This can be an ID or the ARN. |
| `maxResults` | integer | query `maxResults` | no | range 1..1000 | The maximum number of results to return in the response. |
| `nextToken` | string | query `nextToken` | no | length 1..2048; pattern `^\S*$` | If there are more results than were returned in the response, the response returns a `nextToken` that you can send in another `ListGuardrails` request to see the next batch of results. |

Response (`ListGuardrailsResponse`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `guardrails` | list<[GuardrailSummary](shapes-2.md#guardrailsummary)> | body | length ..1000 | A list of objects, each of which contains details about a guardrail. |
| `nextToken` | string | body | length 1..2048; pattern `^\S*$` | If there are more results than were returned in the response, the response returns a `nextToken` that you can send in another `ListGuardrails` request to see the next batch of results. |

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`InternalServerException`](shapes-2.md#internalserverexception), [`ResourceNotFoundException`](shapes-3.md#resourcenotfoundexception), [`ThrottlingException`](shapes-3.md#throttlingexception), [`ValidationException`](shapes-3.md#validationexception)

### `ListImportedModels`

- Returns a list of models you've imported. You can filter the results to return based on one or more criteria. For more information, see [Import a customized model](https://docs.aws.amazon.com/bedrock/latest/userguide/model-customization-import-model.html) in the [Amazon Bedrock User Guide](https://docs.aws.amazon.com/bedrock/latest/userguide/what-is-service.html).
- HTTP: `GET /imported-models` (success 200)
- CLI: `aws bedrock list-imported-models`
- boto3: `list_imported_models` (client `bedrock`)
- IAM actions: `bedrock:ListImportedModels`
- Paginated: inputToken `nextToken`, outputToken `nextToken`, pageSize `maxResults`, items `modelSummaries`
- Read-only

Request (`ListImportedModelsRequest`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `creationTimeBefore` | timestamp | query `creationTimeBefore` | no |  | Return imported models that created before the specified time. |
| `creationTimeAfter` | timestamp | query `creationTimeAfter` | no |  | Return imported models that were created after the specified time. |
| `nameContains` | string | query `nameContains` | no | length 1..63; pattern `^([0-9a-zA-Z][_-]?)+$` | Return imported models only if the model name contains these characters. |
| `maxResults` | integer | query `maxResults` | no | range 1..1000 | The maximum number of results to return in the response. If the total number of results is greater than this value, use the token returned in the response in the `nextToken` field when making another request to return the next batch of results. |
| `nextToken` | string | query `nextToken` | no | length 1..2048; pattern `^\S*$` | If the total number of results is greater than the `maxResults` value provided in the request, enter the token returned in the `nextToken` field in the response in this field to return the next batch of results. |
| `sortBy` | [SortModelsBy](shapes-3.md#sortmodelsby) | query `sortBy` | no |  | The field to sort by in the returned list of imported models. |
| `sortOrder` | [SortOrder](shapes-3.md#sortorder) | query `sortOrder` | no |  | Specifies whetehr to sort the results in ascending or descending order. |

Response (`ListImportedModelsResponse`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `nextToken` | string | body | length 1..2048; pattern `^\S*$` | If the total number of results is greater than the `maxResults` value provided in the request, use this token when making another request in the `nextToken` field to return the next batch of results. |
| `modelSummaries` | list<[ImportedModelSummary](shapes-2.md#importedmodelsummary)> | body |  | Model summaries. |

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`InternalServerException`](shapes-2.md#internalserverexception), [`ThrottlingException`](shapes-3.md#throttlingexception), [`ValidationException`](shapes-3.md#validationexception)

### `ListInferenceProfiles`

- Returns a list of inference profiles that you can use. For more information, see [Increase throughput and resilience with cross-region inference in Amazon Bedrock](https://docs.aws.amazon.com/bedrock/latest/userguide/cross-region-inference.html). in the Amazon Bedrock User Guide.
- HTTP: `GET /inference-profiles` (success 200)
- CLI: `aws bedrock list-inference-profiles`
- boto3: `list_inference_profiles` (client `bedrock`)
- IAM actions: `bedrock:CallWithBearerToken`, `bedrock:ListInferenceProfiles`
- Paginated: inputToken `nextToken`, outputToken `nextToken`, pageSize `maxResults`, items `inferenceProfileSummaries`
- Read-only

Request (`ListInferenceProfilesRequest`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `maxResults` | integer | query `maxResults` | no | range 1..1000 | The maximum number of results to return in the response. If the total number of results is greater than this value, use the token returned in the response in the `nextToken` field when making another request to return the next batch of results. |
| `nextToken` | string | query `nextToken` | no | length 1..2048; pattern `^\S*$` | If the total number of results is greater than the `maxResults` value provided in the request, enter the token returned in the `nextToken` field in the response in this field to return the next batch of results. |
| `typeEquals` | [InferenceProfileType](shapes-2.md#inferenceprofiletype) | query `type` | no |  | Filters for inference profiles that match the type you specify.<br>- `SYSTEM_DEFINED` – The inference profile is defined by Amazon Bedrock. You can route inference requests across regions with these inference profiles.<br>- `APPLICATION` – The inference profile was created by a user. This type of inference profile can track metrics and costs when invoking the model in it. The inference profile may route requests to one or multiple regions. |
| `projectIdentifier` | string | query `projectIdentifier` | no | length 1..2048; pattern `^([a-zA-Z0-9_-]+\|arn:aws(-[^:]+)?:bedrock:[0-9a-z-]{1,20}:[0-9]{12}:project/[a-zA-Z0-9_-]+)$` | The ID or Amazon Resource Name (ARN) of a project. Amazon Bedrock uses the project's trusted access program participation when determining which system-defined inference profiles to return. The project must belong to your account in the same AWS Region and partition as the request.<br>If you omit this parameter or specify `default`, Amazon Bedrock uses your account's participation, including organization inheritance.<br>A project that doesn't exist or is archived causes a `ValidationException`. Specifying a project other than `default` with `typeEquals` set to `APPLICATION` also causes a `ValidationException`. Omit `typeEquals` or set it to `SYSTEM_DEFINED` to list system-defined inference profiles for the project. |

Response (`ListInferenceProfilesResponse`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `inferenceProfileSummaries` | list<[InferenceProfileSummary](shapes-2.md#inferenceprofilesummary)> | body |  | A list of information about each inference profile that you can use. |
| `nextToken` | string | body | length 1..2048; pattern `^\S*$` | If the total number of results is greater than the `maxResults` value provided in the request, use this token when making another request in the `nextToken` field to return the next batch of results. |

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`InternalServerException`](shapes-2.md#internalserverexception), [`ThrottlingException`](shapes-3.md#throttlingexception), [`ValidationException`](shapes-3.md#validationexception)

### `ListMarketplaceModelEndpoints`

- Lists the endpoints for models from Amazon Bedrock Marketplace in your Amazon Web Services account.
- HTTP: `GET /marketplace-model/endpoints` (success 200)
- CLI: `aws bedrock list-marketplace-model-endpoints`
- boto3: `list_marketplace_model_endpoints` (client `bedrock`)
- IAM actions: `bedrock:CallWithBearerToken`, `bedrock:ListMarketplaceModelEndpoints`
- Paginated: inputToken `nextToken`, outputToken `nextToken`, pageSize `maxResults`, items `marketplaceModelEndpoints`
- Read-only

Request (`ListMarketplaceModelEndpointsRequest`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `maxResults` | integer | query `maxResults` | no | range 1..1000 | The maximum number of results to return in a single call. If more results are available, the operation returns a `NextToken` value. |
| `nextToken` | string | query `nextToken` | no | length 1..2048; pattern `^\S*$` | The token for the next set of results. You receive this token from a previous `ListMarketplaceModelEndpoints` call. |
| `modelSourceEquals` | string | query `modelSourceIdentifier` | no | length ..2048; pattern `arn:aws:sagemaker:.*:hub-content/SageMakerPublicHub/Model/.*` | If specified, only endpoints for the given model source identifier are returned. |

Response (`ListMarketplaceModelEndpointsResponse`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `marketplaceModelEndpoints` | list<[MarketplaceModelEndpointSummary](shapes-3.md#marketplacemodelendpointsummary)> | body | length ..1000 | An array of endpoint summaries. |
| `nextToken` | string | body | length 1..2048; pattern `^\S*$` | The token for the next set of results. Use this token to get the next set of results. |

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`InternalServerException`](shapes-2.md#internalserverexception), [`ResourceNotFoundException`](shapes-3.md#resourcenotfoundexception), [`ThrottlingException`](shapes-3.md#throttlingexception), [`ValidationException`](shapes-3.md#validationexception)

### `ListModelCopyJobs`

- Returns a list of model copy jobs that you have submitted. You can filter the jobs to return based on one or more criteria. For more information, see [Copy models to be used in other regions](https://docs.aws.amazon.com/bedrock/latest/userguide/copy-model.html) in the [Amazon Bedrock User Guide](https://docs.aws.amazon.com/bedrock/latest/userguide/what-is-service.html).
- HTTP: `GET /model-copy-jobs` (success 200)
- CLI: `aws bedrock list-model-copy-jobs`
- boto3: `list_model_copy_jobs` (client `bedrock`)
- IAM actions: `bedrock:CallWithBearerToken`, `bedrock:ListModelCopyJobs`
- Paginated: inputToken `nextToken`, outputToken `nextToken`, pageSize `maxResults`, items `modelCopyJobSummaries`
- Read-only

Request (`ListModelCopyJobsRequest`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `creationTimeAfter` | timestamp | query `creationTimeAfter` | no |  | Filters for model copy jobs created after the specified time. |
| `creationTimeBefore` | timestamp | query `creationTimeBefore` | no |  | Filters for model copy jobs created before the specified time. |
| `statusEquals` | [ModelCopyJobStatus](shapes-2.md#modelcopyjobstatus) | query `statusEquals` | no |  | Filters for model copy jobs whose status matches the value that you specify. |
| `sourceAccountEquals` | string | query `sourceAccountEquals` | no | pattern `^[0-9]{12}$` | Filters for model copy jobs in which the account that the source model belongs to is equal to the value that you specify. |
| `sourceModelArnEquals` | string | query `sourceModelArnEquals` | no | length 20..1011; pattern `^arn:aws(-[^:]+)?:bedrock:[a-z0-9-]{1,20}:(([0-9]{12}:custom-model/((imported)\|([a-z0-9-]{1,63}[.]{1}[a-z0-9-]{1,63}))(([:][a-z0-9-]{1,63}){0,2})?/[a-z0-9]{12})\|(:foundation-model/[a-z0-9-]{1,63}[.]{1}([a-z0-9-]{1,63}[.]){0,2}[a-z0-9-]{1,63}([:][a-z0-9-]{1,63}){0,2}))$` | Filters for model copy jobs in which the Amazon Resource Name (ARN) of the source model to is equal to the value that you specify. |
| `targetModelNameContains` | string | query `outputModelNameContains` | no | length 1..63; pattern `^([0-9a-zA-Z][_-]?){1,63}$` | Filters for model copy jobs in which the name of the copied model contains the string that you specify. |
| `maxResults` | integer | query `maxResults` | no | range 1..1000 | The maximum number of results to return in the response. If the total number of results is greater than this value, use the token returned in the response in the `nextToken` field when making another request to return the next batch of results. |
| `nextToken` | string | query `nextToken` | no | length 1..2048; pattern `^\S*$` | If the total number of results is greater than the `maxResults` value provided in the request, enter the token returned in the `nextToken` field in the response in this field to return the next batch of results. |
| `sortBy` | [SortJobsBy](shapes-3.md#sortjobsby) | query `sortBy` | no |  | The field to sort by in the returned list of model copy jobs. |
| `sortOrder` | [SortOrder](shapes-3.md#sortorder) | query `sortOrder` | no |  | Specifies whether to sort the results in ascending or descending order. |

Response (`ListModelCopyJobsResponse`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `nextToken` | string | body | length 1..2048; pattern `^\S*$` | If the total number of results is greater than the `maxResults` value provided in the request, use this token when making another request in the `nextToken` field to return the next batch of results. |
| `modelCopyJobSummaries` | list<[ModelCopyJobSummary](shapes-3.md#modelcopyjobsummary)> | body |  | A list of information about each model copy job. |

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`InternalServerException`](shapes-2.md#internalserverexception), [`ResourceNotFoundException`](shapes-3.md#resourcenotfoundexception), [`ThrottlingException`](shapes-3.md#throttlingexception), [`ValidationException`](shapes-3.md#validationexception)

### `ListModelCustomizationJobs`

- Returns a list of model customization jobs that you have submitted. You can filter the jobs to return based on one or more criteria.<br>For more information, see [Custom models](https://docs.aws.amazon.com/bedrock/latest/userguide/custom-models.html) in the [Amazon Bedrock User Guide](https://docs.aws.amazon.com/bedrock/latest/userguide/what-is-service.html).
- HTTP: `GET /model-customization-jobs` (success 200)
- CLI: `aws bedrock list-model-customization-jobs`
- boto3: `list_model_customization_jobs` (client `bedrock`)
- IAM actions: `bedrock:CallWithBearerToken`, `bedrock:ListModelCustomizationJobs`
- Paginated: inputToken `nextToken`, outputToken `nextToken`, pageSize `maxResults`, items `modelCustomizationJobSummaries`
- Read-only

Request (`ListModelCustomizationJobsRequest`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `creationTimeAfter` | timestamp | query `creationTimeAfter` | no |  | Return customization jobs created after the specified time. |
| `creationTimeBefore` | timestamp | query `creationTimeBefore` | no |  | Return customization jobs created before the specified time. |
| `statusEquals` | [FineTuningJobStatus](shapes-2.md#finetuningjobstatus) | query `statusEquals` | no |  | Return customization jobs with the specified status. |
| `nameContains` | string | query `nameContains` | no | length 1..63; pattern `^[a-zA-Z0-9](-*[a-zA-Z0-9\+\-\.])*$` | Return customization jobs only if the job name contains these characters. |
| `maxResults` | integer | query `maxResults` | no | range 1..1000 | The maximum number of results to return in the response. If the total number of results is greater than this value, use the token returned in the response in the `nextToken` field when making another request to return the next batch of results. |
| `nextToken` | string | query `nextToken` | no | length 1..2048; pattern `^\S*$` | If the total number of results is greater than the `maxResults` value provided in the request, enter the token returned in the `nextToken` field in the response in this field to return the next batch of results. |
| `sortBy` | [SortJobsBy](shapes-3.md#sortjobsby) | query `sortBy` | no |  | The field to sort by in the returned list of jobs. |
| `sortOrder` | [SortOrder](shapes-3.md#sortorder) | query `sortOrder` | no |  | The sort order of the results. |

Response (`ListModelCustomizationJobsResponse`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `nextToken` | string | body | length 1..2048; pattern `^\S*$` | If the total number of results is greater than the `maxResults` value provided in the request, use this token when making another request in the `nextToken` field to return the next batch of results. |
| `modelCustomizationJobSummaries` | list<[ModelCustomizationJobSummary](shapes-3.md#modelcustomizationjobsummary)> | body |  | Job summaries. |

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`InternalServerException`](shapes-2.md#internalserverexception), [`ThrottlingException`](shapes-3.md#throttlingexception), [`ValidationException`](shapes-3.md#validationexception)

### `ListModelImportJobs`

- Returns a list of import jobs you've submitted. You can filter the results to return based on one or more criteria. For more information, see [Import a customized model](https://docs.aws.amazon.com/bedrock/latest/userguide/model-customization-import-model.html) in the [Amazon Bedrock User Guide](https://docs.aws.amazon.com/bedrock/latest/userguide/what-is-service.html).
- HTTP: `GET /model-import-jobs` (success 200)
- CLI: `aws bedrock list-model-import-jobs`
- boto3: `list_model_import_jobs` (client `bedrock`)
- IAM actions: `bedrock:ListModelImportJobs`
- Paginated: inputToken `nextToken`, outputToken `nextToken`, pageSize `maxResults`, items `modelImportJobSummaries`
- Read-only

Request (`ListModelImportJobsRequest`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `creationTimeAfter` | timestamp | query `creationTimeAfter` | no |  | Return import jobs that were created after the specified time. |
| `creationTimeBefore` | timestamp | query `creationTimeBefore` | no |  | Return import jobs that were created before the specified time. |
| `statusEquals` | [ModelImportJobStatus](shapes-2.md#modelimportjobstatus) | query `statusEquals` | no |  | Return imported jobs with the specified status. |
| `nameContains` | string | query `nameContains` | no | length 1..63; pattern `^[a-zA-Z0-9](-*[a-zA-Z0-9\+\-\.])*$` | Return imported jobs only if the job name contains these characters. |
| `maxResults` | integer | query `maxResults` | no | range 1..1000 | The maximum number of results to return in the response. If the total number of results is greater than this value, use the token returned in the response in the `nextToken` field when making another request to return the next batch of results. |
| `nextToken` | string | query `nextToken` | no | length 1..2048; pattern `^\S*$` | If the total number of results is greater than the `maxResults` value provided in the request, enter the token returned in the `nextToken` field in the response in this field to return the next batch of results. |
| `sortBy` | [SortJobsBy](shapes-3.md#sortjobsby) | query `sortBy` | no |  | The field to sort by in the returned list of imported jobs. |
| `sortOrder` | [SortOrder](shapes-3.md#sortorder) | query `sortOrder` | no |  | Specifies whether to sort the results in ascending or descending order. |

Response (`ListModelImportJobsResponse`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `nextToken` | string | body | length 1..2048; pattern `^\S*$` | If the total number of results is greater than the `maxResults` value provided in the request, enter the token returned in the `nextToken` field in the response in this field to return the next batch of results. |
| `modelImportJobSummaries` | list<[ModelImportJobSummary](shapes-2.md#modelimportjobsummary)> | body |  | Import job summaries. |

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`InternalServerException`](shapes-2.md#internalserverexception), [`ThrottlingException`](shapes-3.md#throttlingexception), [`ValidationException`](shapes-3.md#validationexception)

### `ListModelInvocationJobs`

- Lists all batch inference jobs in the account. For more information, see [View details about a batch inference job](https://docs.aws.amazon.com/bedrock/latest/userguide/batch-inference-view.html).
- HTTP: `GET /model-invocation-jobs` (success 200)
- CLI: `aws bedrock list-model-invocation-jobs`
- boto3: `list_model_invocation_jobs` (client `bedrock`)
- IAM actions: `bedrock:ListModelInvocationJobs`
- Paginated: inputToken `nextToken`, outputToken `nextToken`, pageSize `maxResults`, items `invocationJobSummaries`
- Read-only

Request (`ListModelInvocationJobsRequest`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `submitTimeAfter` | timestamp | query `submitTimeAfter` | no |  | Specify a time to filter for batch inference jobs that were submitted after the time you specify. |
| `submitTimeBefore` | timestamp | query `submitTimeBefore` | no |  | Specify a time to filter for batch inference jobs that were submitted before the time you specify. |
| `statusEquals` | [ModelInvocationJobStatus](shapes-2.md#modelinvocationjobstatus) | query `statusEquals` | no |  | Specify a status to filter for batch inference jobs whose statuses match the string you specify.<br>The following statuses are possible:<br>- Submitted – This job has been submitted to a queue for validation.<br>- Validating – This job is being validated for the requirements described in [Format and upload your batch inference data](https://docs.aws.amazon.com/bedrock/latest/userguide/batch-inference-data.html). The criteria include the following:<br>- Your IAM service role has access to the Amazon S3 buckets containing your files.<br>- Your files are .jsonl files and each individual record is a JSON object in the correct format. Note that validation doesn't check if the `modelInput` value matches the request body for the model.<br>- Your files fulfill the requirements for file size and number of records. For more information, see [Quotas for Amazon Bedrock](https://docs.aws.amazon.com/bedrock/latest/userguide/quotas.html).<br>- Scheduled – This job has been validated and is now in a queue. The job will automatically start when it reaches its turn.<br>- Expired – This job timed out because it was scheduled but didn't begin before the set timeout duration. Submit a new job request.<br>- InProgress – This job has begun. You can start viewing the results in the output S3 location.<br>- Completed – This job has successfully completed. View the output files in the output S3 location.<br>- PartiallyCompleted – This job has partially completed. Not all of your records could be processed in time. View the output files in the output S3 location.<br>- Failed – This job has failed. Check the failure message for any further details. For further assistance, reach out to the [Amazon Web Services Support Center](https://console.aws.amazon.com/support/home/).<br>- Stopped – This job was stopped by a user.<br>- Stopping – This job is being stopped by a user. |
| `nameContains` | string | query `nameContains` | no | length 1..63; pattern `^[a-zA-Z0-9]{1,63}(-*[a-zA-Z0-9\+\-\.]){0,63}$` | Specify a string to filter for batch inference jobs whose names contain the string. |
| `maxResults` | integer | query `maxResults` | no | range 1..1000 | The maximum number of results to return. If there are more results than the number that you specify, a `nextToken` value is returned. Use the `nextToken` in a request to return the next batch of results. |
| `nextToken` | string | query `nextToken` | no | length 1..2048; pattern `^\S*$` | If there were more results than the value you specified in the `maxResults` field in a previous `ListModelInvocationJobs` request, the response would have returned a `nextToken` value. To see the next batch of results, send the `nextToken` value in another request. |
| `sortBy` | [SortJobsBy](shapes-3.md#sortjobsby) | query `sortBy` | no |  | An attribute by which to sort the results. |
| `sortOrder` | [SortOrder](shapes-3.md#sortorder) | query `sortOrder` | no |  | Specifies whether to sort the results by ascending or descending order. |

Response (`ListModelInvocationJobsResponse`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `nextToken` | string | body | length 1..2048; pattern `^\S*$` | If there are more results than can fit in the response, a `nextToken` is returned. Use the `nextToken` in a request to return the next batch of results. |
| `invocationJobSummaries` | list<[ModelInvocationJobSummary](shapes-3.md#modelinvocationjobsummary)> | body |  | A list of items, each of which contains a summary about a batch inference job. |

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`InternalServerException`](shapes-2.md#internalserverexception), [`ThrottlingException`](shapes-3.md#throttlingexception), [`ValidationException`](shapes-3.md#validationexception)

### `ListProjects`

- Lists the account's projects. Results are paginated: when the response includes `nextToken`, pass it in the next request to fetch the following page. Page size is 1-100, default 20. By default every project is returned regardless of status; set `statusFilter` to list only active or only archived projects.
- HTTP: `GET /projects` (success 200)
- CLI: `aws bedrock list-projects`
- boto3: `list_projects` (client `bedrock`)
- IAM actions: `bedrock:ListProjects`
- Paginated: inputToken `nextToken`, outputToken `nextToken`, pageSize `maxResults`, items `projectSummaries`
- Read-only

Request (`ListProjectsRequest`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `nextToken` | string | query `nextToken` | no | length 1..2048; pattern `^\S*$` | Continuation token from a previous ListProjects response. |
| `maxResults` | integer | query `maxResults` | no | range 1..100 | The maximum number of projects to return in one response, from 1 to 100. The default is 20. |
| `statusFilter` | [ProjectStatus](shapes-2.md#projectstatus) | query `statusFilter` | no |  | Returns only the projects in this lifecycle status. When absent, no status filtering is applied and every project is returned. New lifecycle states extend the `ProjectStatus` enum, and with it this filter, compatibly. |

Response (`ListProjectsResponse`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `projectSummaries` | list<[ProjectSummary](shapes-2.md#projectsummary)> | body |  | The projects returned for this page, including their details and data retention settings. |
| `nextToken` | string | body | length 1..2048; pattern `^\S*$` | Continuation token; present only when more results exist. Pass it in the next request to fetch the following page. |

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`InternalServerException`](shapes-2.md#internalserverexception), [`ThrottlingException`](shapes-3.md#throttlingexception), [`ValidationException`](shapes-3.md#validationexception)

### `ListPromptRouters`

- Retrieves a list of prompt routers.
- HTTP: `GET /prompt-routers` (success 200)
- CLI: `aws bedrock list-prompt-routers`
- boto3: `list_prompt_routers` (client `bedrock`)
- IAM actions: `bedrock:CallWithBearerToken`, `bedrock:ListPromptRouters`
- Paginated: inputToken `nextToken`, outputToken `nextToken`, pageSize `maxResults`, items `promptRouterSummaries`
- Read-only

Request (`ListPromptRoutersRequest`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `maxResults` | integer | query `maxResults` | no | range 1..1000 | The maximum number of prompt routers to return in one page of results. |
| `nextToken` | string | query `nextToken` | no | length 1..2048; pattern `^\S*$` | Specify the pagination token from a previous request to retrieve the next page of results. |
| `type` | [PromptRouterType](shapes-2.md#promptroutertype) | query `type` | no | model default `"default"` | The type of the prompt routers, such as whether it's default or custom. |

Response (`ListPromptRoutersResponse`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `promptRouterSummaries` | list<[PromptRouterSummary](shapes-3.md#promptroutersummary)> | body |  | A list of prompt router summaries. |
| `nextToken` | string | body | length 1..2048; pattern `^\S*$` | Specify the pagination token from a previous request to retrieve the next page of results. |

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`InternalServerException`](shapes-2.md#internalserverexception), [`ThrottlingException`](shapes-3.md#throttlingexception), [`ValidationException`](shapes-3.md#validationexception)

### `ListProvisionedModelThroughputs`

- Lists the Provisioned Throughputs in the account. For more information, see [Provisioned Throughput](https://docs.aws.amazon.com/bedrock/latest/userguide/prov-throughput.html) in the [Amazon Bedrock User Guide](https://docs.aws.amazon.com/bedrock/latest/userguide/what-is-service.html).
- HTTP: `GET /provisioned-model-throughputs` (success 200)
- CLI: `aws bedrock list-provisioned-model-throughputs`
- boto3: `list_provisioned_model_throughputs` (client `bedrock`)
- IAM actions: `bedrock:CallWithBearerToken`, `bedrock:ListProvisionedModelThroughputs`
- Paginated: inputToken `nextToken`, outputToken `nextToken`, pageSize `maxResults`, items `provisionedModelSummaries`
- Read-only

Request (`ListProvisionedModelThroughputsRequest`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `creationTimeAfter` | timestamp | query `creationTimeAfter` | no |  | A filter that returns Provisioned Throughputs created after the specified time. |
| `creationTimeBefore` | timestamp | query `creationTimeBefore` | no |  | A filter that returns Provisioned Throughputs created before the specified time. |
| `statusEquals` | [ProvisionedModelStatus](shapes-2.md#provisionedmodelstatus) | query `statusEquals` | no |  | A filter that returns Provisioned Throughputs if their statuses matches the value that you specify. |
| `modelArnEquals` | string | query `modelArnEquals` | no | length 20..1011; pattern `^arn:aws(-[^:]+)?:bedrock:[a-z0-9-]{1,20}:(([0-9]{12}:custom-model/((imported)\|([a-z0-9-]{1,63}[.]{1}[a-z0-9-]{1,63}))(([:][a-z0-9-]{1,63}){0,2})?/[a-z0-9]{12})\|(:foundation-model/[a-z0-9-]{1,63}[.]{1}([a-z0-9-]{1,63}[.]){0,2}[a-z0-9-]{1,63}([:][a-z0-9-]{1,63}){0,2}))$` | A filter that returns Provisioned Throughputs whose model Amazon Resource Name (ARN) is equal to the value that you specify. |
| `nameContains` | string | query `nameContains` | no | length 1..63; pattern `^([0-9a-zA-Z][_-]?)+$` | A filter that returns Provisioned Throughputs if their name contains the expression that you specify. |
| `maxResults` | integer | query `maxResults` | no | range 1..1000 | THe maximum number of results to return in the response. If there are more results than the number you specified, the response returns a `nextToken` value. To see the next batch of results, send the `nextToken` value in another list request. |
| `nextToken` | string | query `nextToken` | no | length 1..2048; pattern `^\S*$` | If there are more results than the number you specified in the `maxResults` field, the response returns a `nextToken` value. To see the next batch of results, specify the `nextToken` value in this field. |
| `sortBy` | [SortByProvisionedModels](shapes-3.md#sortbyprovisionedmodels) | query `sortBy` | no |  | The field by which to sort the returned list of Provisioned Throughputs. |
| `sortOrder` | [SortOrder](shapes-3.md#sortorder) | query `sortOrder` | no |  | The sort order of the results. |

Response (`ListProvisionedModelThroughputsResponse`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `nextToken` | string | body | length 1..2048; pattern `^\S*$` | If there are more results than the number you specified in the `maxResults` field, this value is returned. To see the next batch of results, include this value in the `nextToken` field in another list request. |
| `provisionedModelSummaries` | list<[ProvisionedModelSummary](shapes-2.md#provisionedmodelsummary)> | body |  | A list of summaries, one for each Provisioned Throughput in the response. |

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`InternalServerException`](shapes-2.md#internalserverexception), [`ThrottlingException`](shapes-3.md#throttlingexception), [`ValidationException`](shapes-3.md#validationexception)

### `ListTagsForResource`

- List the tags associated with the specified resource.<br>For more information, see [Tagging resources](https://docs.aws.amazon.com/bedrock/latest/userguide/what-is-service.html) in the [Amazon Bedrock User Guide](https://docs.aws.amazon.com/bedrock/latest/userguide/what-is-service.html).
- HTTP: `POST /listTagsForResource` (success 200)
- CLI: `aws bedrock list-tags-for-resource`
- boto3: `list_tags_for_resource` (client `bedrock`)
- IAM actions: `bedrock:CallWithBearerToken`, `bedrock:ListTagsForResource`

Request (`ListTagsForResourceRequest`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `resourceARN` | string | body | yes | length 20..1011; pattern `(^[a-zA-Z0-9][a-zA-Z0-9\-]*$)\|(^arn:aws(-[^:]+)?:bedrock:[a-z0-9-]{1,20}:[0-9]{12}:custom-model/(imported)/[a-z0-9]{12}$)\|(^arn:aws(-[^:]+)?:bedrock:[a-z0-9-]{1,20}:([0-9]{12}\|)((:(fine-tuning-job\|model-customization-job\|custom-model)/[a-z0-9-]{1,63}[.]{1}[a-z0-9-]{1,63}([a-z0-9-]{1,63}[.]){0,2}[a-z0-9-]{1,63}([:][a-z0-9-]{1,63}){0,2}(/[a-z0-9]{12})$)\|(:guardrail/[a-z0-9]+$)\|(:automated-reasoning-policy/[a-zA-Z0-9]+(:[a-zA-Z0-9]+)?$)\|(:(inference-profile\|application-inference-profile)/[a-zA-Z0-9-:.]+$)\|(:project/(proj_[a-z2-7]{20}\|default)$)\|(:(provisioned-model\|model-invocation-job\|model-evaluation-job\|evaluation-job\|model-import-job\|imported-model\|async-invoke\|provisioned-model-v2\|provisioned-model-reservation\|prompt-router\|custom-model-deployment)/[a-z0-9]{12}$)))` | The Amazon Resource Name (ARN) of the resource. |

Response (`ListTagsForResourceResponse`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `tags` | list<[Tag](shapes-3.md#tag)> | body | length 0..200 | An array of the tags associated with this resource. |

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`InternalServerException`](shapes-2.md#internalserverexception), [`ResourceNotFoundException`](shapes-3.md#resourcenotfoundexception), [`ThrottlingException`](shapes-3.md#throttlingexception), [`ValidationException`](shapes-3.md#validationexception)

## Notes

- Source: https://github.com/aws/api-models-aws/blob/b62fee37db08daa9e8155b8217b59c755bf40ea0/models/bedrock/service/2023-04-20/bedrock-2023-04-20.json (api-models-aws commit `b62fee37db08daa9e8155b8217b59c755bf40ea0`, 2026-12-22). Generated from the Smithy JSON AST; descriptions are the model's `smithy.api#documentation` converted from HTML (paragraphs and list items joined with `<br>`).
- Source: https://docs.aws.amazon.com/service-authorization/latest/reference/list_bedrock.html (Service Authorization Reference, retrieved 2026-12-23 as the Markdown twin https://docs.aws.amazon.com/service-authorization/latest/reference/full.md; CC BY-SA 4.0). IAM actions are the "IAM action" entries of the operation in the section "API operations defined by ..."; "not listed" means the documentation does not map the operation.
- Source: https://github.com/boto/botocore/blob/a2a57e6d3e9d0e176424a80cb34ec8d8eb2239bd/botocore/data/bedrock/2023-04-20/service-2.json (botocore 1.45.7: tag object `e15e6d897a32b07eaad1bc46ad59e1cc2ede079a`, commit `a2a57e6d3e9d0e176424a80cb34ec8d8eb2239bd`; Apache-2.0). boto3 method names are botocore's `xform_name(operation, "_")` for operations present in that file.
- Not published: none for this service. The Service Authorization Reference JSON is used only for a local cross-check (it states no license); it maps no operation that the documentation leaves unmapped.
- Source: https://docs.aws.amazon.com/cli/latest/reference/bedrock/index.html (AWS CLI v2 command reference 2.44.7, retrieved 2026-12-23). CLI commands are shown only when the reference lists them.

## Related

- [README](README.md)
