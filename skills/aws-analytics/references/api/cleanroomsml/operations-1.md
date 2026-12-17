---
source: https://github.com/aws/api-models-aws/blob/5f67801665323ce243c208079783ed895324e99a/models/cleanroomsml/service/2023-09-06/cleanroomsml-2023-09-06.json
---

# AWS Clean Rooms ML operations (cleanroomsml) (part 1/2)

## Signature / Usage

Operations of `cleanroomsml` (sdkId `CleanRoomsML`, protocol `restJson1`), from the Smithy model. Nested types link to `shapes-N.md`.

Generated example (not in the official docs): the request line of `CancelTrainedModel`, built from the `smithy.api#http` trait; no values or body.

```http
PATCH /memberships/{membershipIdentifier}/trained-models/{trainedModelArn} HTTP/1.1
```

## Options / Props

### `CancelTrainedModel`

- Submits a request to cancel the trained model job.
- HTTP: `PATCH /memberships/{membershipIdentifier}/trained-models/{trainedModelArn}` (success 200)
- CLI: `aws cleanroomsml cancel-trained-model`
- boto3: `cancel_trained_model` (client `cleanroomsml`)
- IAM actions: `cleanrooms-ml:CancelTrainedModel`
- Idempotent

Request (`CancelTrainedModelRequest`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `membershipIdentifier` | string | uri | yes | length 36..36; pattern `^[0-9a-f]{8}-[0-9a-f]{4}-[0-9a-f]{4}-[0-9a-f]{4}-[0-9a-f]{12}$` | The membership ID of the trained model job that you want to cancel. |
| `trainedModelArn` | string | uri | yes | length 20..2048; pattern `^arn:aws[-a-z]*:cleanrooms-ml:[-a-z0-9]+:[0-9]{12}:membership/[0-9a-f]{8}-[0-9a-f]{4}-[0-9a-f]{4}-[0-9a-f]{4}-[0-9a-f]{12}/trained-model/[-a-zA-Z0-9_/.]+$` | The Amazon Resource Name (ARN) of the trained model job that you want to cancel. |
| `versionIdentifier` | string | query `versionIdentifier` | no | length 36..36; pattern `^[0-9a-f]{8}-[0-9a-f]{4}-[0-9a-f]{4}-[0-9a-f]{4}-[0-9a-f]{12}$` | The version identifier of the trained model to cancel. This parameter allows you to specify which version of the trained model you want to cancel when multiple versions exist.<br>If `versionIdentifier` is not specified, the base model will be cancelled. |

Response: none

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`ConflictException`](shapes-1.md#conflictexception), [`ResourceNotFoundException`](shapes-1.md#resourcenotfoundexception), [`ThrottlingException`](shapes-1.md#throttlingexception), [`ValidationException`](shapes-1.md#validationexception)

### `CancelTrainedModelInferenceJob`

- Submits a request to cancel a trained model inference job.
- HTTP: `PATCH /memberships/{membershipIdentifier}/trained-model-inference-jobs/{trainedModelInferenceJobArn}` (success 200)
- CLI: `aws cleanroomsml cancel-trained-model-inference-job`
- boto3: `cancel_trained_model_inference_job` (client `cleanroomsml`)
- IAM actions: `cleanrooms-ml:CancelTrainedModelInferenceJob`
- Idempotent

Request (`CancelTrainedModelInferenceJobRequest`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `membershipIdentifier` | string | uri | yes | length 36..36; pattern `^[0-9a-f]{8}-[0-9a-f]{4}-[0-9a-f]{4}-[0-9a-f]{4}-[0-9a-f]{12}$` | The membership ID of the trained model inference job that you want to cancel. |
| `trainedModelInferenceJobArn` | string | uri | yes | length 20..2048; pattern `^arn:aws[-a-z]*:cleanrooms-ml:[-a-z0-9]+:[0-9]{12}:membership/[0-9a-f]{8}-[0-9a-f]{4}-[0-9a-f]{4}-[0-9a-f]{4}-[0-9a-f]{12}/trained-model-inference-job/[-a-zA-Z0-9_/.]+$` | The Amazon Resource Name (ARN) of the trained model inference job that you want to cancel. |

Response: none

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`ConflictException`](shapes-1.md#conflictexception), [`ResourceNotFoundException`](shapes-1.md#resourcenotfoundexception), [`ThrottlingException`](shapes-1.md#throttlingexception), [`ValidationException`](shapes-1.md#validationexception)

### `CreateAudienceModel`

- Defines the information necessary to create an audience model. An audience model is a machine learning model that Clean Rooms ML trains to measure similarity between users. Clean Rooms ML manages training and storing the audience model. The audience model can be used in multiple calls to the StartAudienceGenerationJob API.
- HTTP: `POST /audience-model` (success 200)
- CLI: `aws cleanroomsml create-audience-model`
- boto3: `create_audience_model` (client `cleanroomsml`)
- IAM actions: `cleanrooms-ml:CreateAudienceModel`, `cleanrooms-ml:TagResource`
- Idempotent

Request (`CreateAudienceModelRequest`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `trainingDataStartTime` | timestamp | body | no |  | The start date and time of the training window. |
| `trainingDataEndTime` | timestamp | body | no |  | The end date and time of the training window. |
| `name` | string | body | yes | length 1..63; pattern `^(?!\s*$)[\u0020-\uD7FF\uE000-\uFFFD\uD800\uDBFF-\uDC00\uDFFF\t]*$` | The name of the audience model resource. |
| `trainingDatasetArn` | string | body | yes | length 20..2048; pattern `^arn:aws[-a-z]*:cleanrooms-ml:[-a-z0-9]+:[0-9]{12}:training-dataset/[-a-zA-Z0-9_/.]+$` | The Amazon Resource Name (ARN) of the training dataset for this audience model. |
| `kmsKeyArn` | string | body | no | length 20..2048; pattern `^arn:aws[-a-z]*:kms:[-a-z0-9]+:[0-9]{12}:key/.+$` | The Amazon Resource Name (ARN) of the KMS key. This key is used to encrypt and decrypt customer-owned data in the trained ML model and the associated data. |
| `tags` | map<string, string> | body | no | length 0..200 | The optional metadata that you apply to the resource to help you categorize and organize them. Each tag consists of a key and an optional value, both of which you define.<br>The following basic restrictions apply to tags:<br>- Maximum number of tags per resource - 50.<br>- For each resource, each tag key must be unique, and each tag key can have only one value.<br>- Maximum key length - 128 Unicode characters in UTF-8.<br>- Maximum value length - 256 Unicode characters in UTF-8.<br>- If your tagging schema is used across multiple services and resources, remember that other services may have restrictions on allowed characters. Generally allowed characters are: letters, numbers, and spaces representable in UTF-8, and the following characters: + - = . \_ : / @.<br>- Tag keys and values are case sensitive.<br>- Do not use aws:, AWS:, or any upper or lowercase combination of such as a prefix for keys as it is reserved for AWS use. You cannot edit or delete tag keys with this prefix. Values can have this prefix. If a tag value has aws as its prefix but the key does not, then Clean Rooms ML considers it to be a user tag and will count against the limit of 50 tags. Tags with only the key prefix of aws do not count against your tags per resource limit. |
| `description` | string | body | no | length ..255; pattern `^[\u0020-\uD7FF\uE000-\uFFFD\uD800\uDBFF-\uDC00\uDFFF\t\r\n]*$` | The description of the audience model. |

Response (`CreateAudienceModelResponse`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `audienceModelArn` | string | body | length 20..2048; pattern `^arn:aws[-a-z]*:cleanrooms-ml:[-a-z0-9]+:[0-9]{12}:audience-model/[-a-zA-Z0-9_/.]+$` | The Amazon Resource Name (ARN) of the audience model. |

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`ConflictException`](shapes-1.md#conflictexception), [`ResourceNotFoundException`](shapes-1.md#resourcenotfoundexception), [`ServiceQuotaExceededException`](shapes-1.md#servicequotaexceededexception), [`ThrottlingException`](shapes-1.md#throttlingexception), [`ValidationException`](shapes-1.md#validationexception)

### `CreateConfiguredAudienceModel`

- Defines the information necessary to create a configured audience model.
- HTTP: `POST /configured-audience-model` (success 200)
- CLI: `aws cleanroomsml create-configured-audience-model`
- boto3: `create_configured_audience_model` (client `cleanroomsml`)
- IAM actions: `cleanrooms-ml:CreateConfiguredAudienceModel`, `cleanrooms-ml:TagResource`, `iam:PassRole`
- Idempotent

Request (`CreateConfiguredAudienceModelRequest`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `name` | string | body | yes | length 1..63; pattern `^(?!\s*$)[\u0020-\uD7FF\uE000-\uFFFD\uD800\uDBFF-\uDC00\uDFFF\t]*$` | The name of the configured audience model. |
| `audienceModelArn` | string | body | yes | length 20..2048; pattern `^arn:aws[-a-z]*:cleanrooms-ml:[-a-z0-9]+:[0-9]{12}:audience-model/[-a-zA-Z0-9_/.]+$` | The Amazon Resource Name (ARN) of the audience model to use for the configured audience model. |
| `outputConfig` | [ConfiguredAudienceModelOutputConfig](shapes-1.md#configuredaudiencemodeloutputconfig) | body | yes |  | Configure the Amazon S3 location and IAM Role for audiences created using this configured audience model. Each audience will have a unique location. The IAM Role must have `s3:PutObject` permission on the destination Amazon S3 location. If the destination is protected with Amazon S3 KMS-SSE, then the Role must also have the required KMS permissions. |
| `description` | string | body | no | length ..255; pattern `^[\u0020-\uD7FF\uE000-\uFFFD\uD800\uDBFF-\uDC00\uDFFF\t\r\n]*$` | The description of the configured audience model. |
| `sharedAudienceMetrics` | list<[SharedAudienceMetrics](shapes-1.md#sharedaudiencemetrics)> | body | yes | length 1..1 | Whether audience metrics are shared. |
| `minMatchingSeedSize` | integer | body | no | range 25..500000; model default `500` | The minimum number of users from the seed audience that must match with users in the training data of the audience model. The default value is 500. |
| `audienceSizeConfig` | [AudienceSizeConfig](shapes-1.md#audiencesizeconfig) | body | no |  | Configure the list of output sizes of audiences that can be created using this configured audience model. A request to StartAudienceGenerationJob that uses this configured audience model must have an `audienceSize` selected from this list. You can use the `ABSOLUTE` AudienceSize to configure out audience sizes using the count of identifiers in the output. You can use the `Percentage` AudienceSize to configure sizes in the range 1-100 percent. |
| `tags` | map<string, string> | body | no | length 0..200 | The optional metadata that you apply to the resource to help you categorize and organize them. Each tag consists of a key and an optional value, both of which you define.<br>The following basic restrictions apply to tags:<br>- Maximum number of tags per resource - 50.<br>- For each resource, each tag key must be unique, and each tag key can have only one value.<br>- Maximum key length - 128 Unicode characters in UTF-8.<br>- Maximum value length - 256 Unicode characters in UTF-8.<br>- If your tagging schema is used across multiple services and resources, remember that other services may have restrictions on allowed characters. Generally allowed characters are: letters, numbers, and spaces representable in UTF-8, and the following characters: + - = . \_ : / @.<br>- Tag keys and values are case sensitive.<br>- Do not use aws:, AWS:, or any upper or lowercase combination of such as a prefix for keys as it is reserved for AWS use. You cannot edit or delete tag keys with this prefix. Values can have this prefix. If a tag value has aws as its prefix but the key does not, then Clean Rooms ML considers it to be a user tag and will count against the limit of 50 tags. Tags with only the key prefix of aws do not count against your tags per resource limit. |
| `childResourceTagOnCreatePolicy` | [TagOnCreatePolicy](shapes-1.md#tagoncreatepolicy) | body | no |  | Configure how the service tags audience generation jobs created using this configured audience model. If you specify `NONE`, the tags from the StartAudienceGenerationJob request determine the tags of the audience generation job. If you specify `FROM_PARENT_RESOURCE`, the audience generation job inherits the tags from the configured audience model, by default. Tags in the StartAudienceGenerationJob will override the default.<br>When the client is in a different account than the configured audience model, the tags from the client are never applied to a resource in the caller's account. |

Response (`CreateConfiguredAudienceModelResponse`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `configuredAudienceModelArn` | string | body | length 20..2048; pattern `^arn:aws[-a-z]*:cleanrooms-ml:[-a-z0-9]+:[0-9]{12}:configured-audience-model/[-a-zA-Z0-9_/.]+$` | The Amazon Resource Name (ARN) of the configured audience model. |

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`ConflictException`](shapes-1.md#conflictexception), [`ResourceNotFoundException`](shapes-1.md#resourcenotfoundexception), [`ServiceQuotaExceededException`](shapes-1.md#servicequotaexceededexception), [`ThrottlingException`](shapes-1.md#throttlingexception), [`ValidationException`](shapes-1.md#validationexception)

### `CreateConfiguredModelAlgorithm`

- Creates a configured model algorithm using a container image stored in an ECR repository.
- HTTP: `POST /configured-model-algorithms` (success 200)
- CLI: `aws cleanroomsml create-configured-model-algorithm`
- boto3: `create_configured_model_algorithm` (client `cleanroomsml`)
- IAM actions: `cleanrooms-ml:CreateConfiguredModelAlgorithm`, `cleanrooms-ml:TagResource`, `iam:PassRole`
- Idempotent

Request (`CreateConfiguredModelAlgorithmRequest`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `name` | string | body | yes | length 1..63; pattern `^(?!\s*$)[\u0020-\uD7FF\uE000-\uFFFD\uD800\uDBFF-\uDC00\uDFFF\t]*$` | The name of the configured model algorithm. |
| `description` | string | body | no | length ..255; pattern `^[\u0020-\uD7FF\uE000-\uFFFD\uD800\uDBFF-\uDC00\uDFFF\t\r\n]*$` | The description of the configured model algorithm. |
| `roleArn` | string | body | yes | length 20..2048; pattern `^arn:aws[-a-z]*:iam::[0-9]{12}:role/.+$` | The Amazon Resource Name (ARN) of the role that is used to access the repository. |
| `trainingContainerConfig` | [ContainerConfig](shapes-1.md#containerconfig) | body | no |  | Configuration information for the training container, including entrypoints and arguments. |
| `inferenceContainerConfig` | [InferenceContainerConfig](shapes-1.md#inferencecontainerconfig) | body | no |  | Configuration information for the inference container that is used when you run an inference job on a configured model algorithm. |
| `tags` | map<string, string> | body | no | length 0..200 | The optional metadata that you apply to the resource to help you categorize and organize them. Each tag consists of a key and an optional value, both of which you define.<br>The following basic restrictions apply to tags:<br>- Maximum number of tags per resource - 50.<br>- For each resource, each tag key must be unique, and each tag key can have only one value.<br>- Maximum key length - 128 Unicode characters in UTF-8.<br>- Maximum value length - 256 Unicode characters in UTF-8.<br>- If your tagging schema is used across multiple services and resources, remember that other services may have restrictions on allowed characters. Generally allowed characters are: letters, numbers, and spaces representable in UTF-8, and the following characters: + - = . \_ : / @.<br>- Tag keys and values are case sensitive.<br>- Do not use aws:, AWS:, or any upper or lowercase combination of such as a prefix for keys as it is reserved for AWS use. You cannot edit or delete tag keys with this prefix. Values can have this prefix. If a tag value has aws as its prefix but the key does not, then Clean Rooms ML considers it to be a user tag and will count against the limit of 50 tags. Tags with only the key prefix of aws do not count against your tags per resource limit. |
| `kmsKeyArn` | string | body | no | length 20..2048; pattern `^arn:aws[-a-z]*:kms:[-a-z0-9]+:[0-9]{12}:key/.+$` | The Amazon Resource Name (ARN) of the KMS key. This key is used to encrypt and decrypt customer-owned data in the configured ML model algorithm and associated data. |

Response (`CreateConfiguredModelAlgorithmResponse`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `configuredModelAlgorithmArn` | string | body | length 20..2048; pattern `^arn:aws[-a-z]*:cleanrooms-ml:[-a-z0-9]+:[0-9]{12}:configured-model-algorithm/[-a-zA-Z0-9_/.]+$` | The Amazon Resource Name (ARN) of the configured model algorithm. |

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`ConflictException`](shapes-1.md#conflictexception), [`ServiceQuotaExceededException`](shapes-1.md#servicequotaexceededexception), [`ThrottlingException`](shapes-1.md#throttlingexception), [`ValidationException`](shapes-1.md#validationexception)

### `CreateConfiguredModelAlgorithmAssociation`

- Associates a configured model algorithm to a collaboration for use by any member of the collaboration.
- HTTP: `POST /memberships/{membershipIdentifier}/configured-model-algorithm-associations` (success 200)
- CLI: `aws cleanroomsml create-configured-model-algorithm-association`
- boto3: `create_configured_model_algorithm_association` (client `cleanroomsml`)
- IAM actions: `cleanrooms-ml:CreateConfiguredModelAlgorithmAssociation`, `cleanrooms-ml:TagResource`
- Idempotent

Request (`CreateConfiguredModelAlgorithmAssociationRequest`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `membershipIdentifier` | string | uri | yes | length 36..36; pattern `^[0-9a-f]{8}-[0-9a-f]{4}-[0-9a-f]{4}-[0-9a-f]{4}-[0-9a-f]{12}$` | The membership ID of the member who is associating this configured model algorithm. |
| `configuredModelAlgorithmArn` | string | body | yes | length 20..2048; pattern `^arn:aws[-a-z]*:cleanrooms-ml:[-a-z0-9]+:[0-9]{12}:configured-model-algorithm/[-a-zA-Z0-9_/.]+$` | The Amazon Resource Name (ARN) of the configured model algorithm that you want to associate. |
| `name` | string | body | yes | length 1..63; pattern `^(?!\s*$)[\u0020-\uD7FF\uE000-\uFFFD\uD800\uDBFF-\uDC00\uDFFF\t]*$` | The name of the configured model algorithm association. |
| `description` | string | body | no | length ..255; pattern `^[\u0020-\uD7FF\uE000-\uFFFD\uD800\uDBFF-\uDC00\uDFFF\t\r\n]*$` | The description of the configured model algorithm association. |
| `privacyConfiguration` | [PrivacyConfiguration](shapes-1.md#privacyconfiguration) | body | no |  | Specifies the privacy configuration information for the configured model algorithm association. This information includes the maximum data size that can be exported. |
| `tags` | map<string, string> | body | no | length 0..200 | The optional metadata that you apply to the resource to help you categorize and organize them. Each tag consists of a key and an optional value, both of which you define.<br>The following basic restrictions apply to tags:<br>- Maximum number of tags per resource - 50.<br>- For each resource, each tag key must be unique, and each tag key can have only one value.<br>- Maximum key length - 128 Unicode characters in UTF-8.<br>- Maximum value length - 256 Unicode characters in UTF-8.<br>- If your tagging schema is used across multiple services and resources, remember that other services may have restrictions on allowed characters. Generally allowed characters are: letters, numbers, and spaces representable in UTF-8, and the following characters: + - = . \_ : / @.<br>- Tag keys and values are case sensitive.<br>- Do not use aws:, AWS:, or any upper or lowercase combination of such as a prefix for keys as it is reserved for AWS use. You cannot edit or delete tag keys with this prefix. Values can have this prefix. If a tag value has aws as its prefix but the key does not, then Clean Rooms ML considers it to be a user tag and will count against the limit of 50 tags. Tags with only the key prefix of aws do not count against your tags per resource limit. |

Response (`CreateConfiguredModelAlgorithmAssociationResponse`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `configuredModelAlgorithmAssociationArn` | string | body | length 20..2048; pattern `^arn:aws[-a-z]*:cleanrooms-ml:[-a-z0-9]+:[0-9]{12}:membership/[0-9a-f]{8}-[0-9a-f]{4}-[0-9a-f]{4}-[0-9a-f]{4}-[0-9a-f]{12}/configured-model-algorithm-association/[-a-zA-Z0-9_/.]+$` | The Amazon Resource Name (ARN) of the configured model algorithm association. |

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`ConflictException`](shapes-1.md#conflictexception), [`ResourceNotFoundException`](shapes-1.md#resourcenotfoundexception), [`ServiceQuotaExceededException`](shapes-1.md#servicequotaexceededexception), [`ThrottlingException`](shapes-1.md#throttlingexception), [`ValidationException`](shapes-1.md#validationexception)

### `CreateMLInputChannel`

- Provides the information to create an ML input channel. An ML input channel is the result of a query that can be used for ML modeling.
- HTTP: `POST /memberships/{membershipIdentifier}/ml-input-channels` (success 200)
- CLI: `aws cleanroomsml create-ml-input-channel`
- boto3: `create_ml_input_channel` (client `cleanroomsml`)
- IAM actions: `cleanrooms-ml:CreateMLInputChannel`, `cleanrooms-ml:TagResource`, `iam:PassRole`
- Idempotent

Request (`CreateMLInputChannelRequest`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `membershipIdentifier` | string | uri | yes | length 36..36; pattern `^[0-9a-f]{8}-[0-9a-f]{4}-[0-9a-f]{4}-[0-9a-f]{4}-[0-9a-f]{12}$` | The membership ID of the member that is creating the ML input channel. |
| `configuredModelAlgorithmAssociations` | list<string> | body | yes | length 1..1 | The associated configured model algorithms that are necessary to create this ML input channel. |
| `inputChannel` | [InputChannel](shapes-2.md#inputchannel) | body | yes |  | The input data that is used to create this ML input channel. |
| `name` | string | body | yes | length 1..63; pattern `^(?!\s*$)[\u0020-\uD7FF\uE000-\uFFFD\uD800\uDBFF-\uDC00\uDFFF\t]*$` | The name of the ML input channel. |
| `retentionInDays` | integer | body | yes | range 1..30 | The number of days that the data in the ML input channel is retained. |
| `description` | string | body | no | length ..255; pattern `^[\u0020-\uD7FF\uE000-\uFFFD\uD800\uDBFF-\uDC00\uDFFF\t\r\n]*$` | The description of the ML input channel. |
| `kmsKeyArn` | string | body | no | length 20..2048; pattern `^arn:aws[-a-z]*:kms:[-a-z0-9]+:[0-9]{12}:key/.+$` | The Amazon Resource Name (ARN) of the KMS key that is used to access the input channel. |
| `tags` | map<string, string> | body | no | length 0..200 | The optional metadata that you apply to the resource to help you categorize and organize them. Each tag consists of a key and an optional value, both of which you define.<br>The following basic restrictions apply to tags:<br>- Maximum number of tags per resource - 50.<br>- For each resource, each tag key must be unique, and each tag key can have only one value.<br>- Maximum key length - 128 Unicode characters in UTF-8.<br>- Maximum value length - 256 Unicode characters in UTF-8.<br>- If your tagging schema is used across multiple services and resources, remember that other services may have restrictions on allowed characters. Generally allowed characters are: letters, numbers, and spaces representable in UTF-8, and the following characters: + - = . \_ : / @.<br>- Tag keys and values are case sensitive.<br>- Do not use aws:, AWS:, or any upper or lowercase combination of such as a prefix for keys as it is reserved for AWS use. You cannot edit or delete tag keys with this prefix. Values can have this prefix. If a tag value has aws as its prefix but the key does not, then Clean Rooms ML considers it to be a user tag and will count against the limit of 50 tags. Tags with only the key prefix of aws do not count against your tags per resource limit. |
| `payerConfiguration` | [PayerConfiguration](shapes-1.md#payerconfiguration) | body | no |  | The payer configuration for the ML input channel. Determines which member account pays for compute and synthetic data costs. |

Response (`CreateMLInputChannelResponse`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `mlInputChannelArn` | string | body | length 20..2048; pattern `^arn:aws[-a-z]*:cleanrooms-ml:[-a-z0-9]+:[0-9]{12}:membership/[0-9a-f]{8}-[0-9a-f]{4}-[0-9a-f]{4}-[0-9a-f]{4}-[0-9a-f]{12}/ml-input-channel/[-a-zA-Z0-9_/.]+$` | The Amazon Resource Name (ARN) of the ML input channel. |

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`ConflictException`](shapes-1.md#conflictexception), [`ResourceNotFoundException`](shapes-1.md#resourcenotfoundexception), [`ServiceQuotaExceededException`](shapes-1.md#servicequotaexceededexception), [`ThrottlingException`](shapes-1.md#throttlingexception), [`ValidationException`](shapes-1.md#validationexception)

### `CreateTrainedModel`

- Creates a trained model from an associated configured model algorithm using data from any member of the collaboration.
- HTTP: `POST /memberships/{membershipIdentifier}/trained-models` (success 200)
- CLI: `aws cleanroomsml create-trained-model`
- boto3: `create_trained_model` (client `cleanroomsml`)
- IAM actions: `cleanrooms-ml:CreateTrainedModel`, `cleanrooms-ml:TagResource`
- Idempotent

Request (`CreateTrainedModelRequest`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `membershipIdentifier` | string | uri | yes | length 36..36; pattern `^[0-9a-f]{8}-[0-9a-f]{4}-[0-9a-f]{4}-[0-9a-f]{4}-[0-9a-f]{12}$` | The membership ID of the member that is creating the trained model. |
| `name` | string | body | yes | length 1..63; pattern `^(?!\s*$)[\u0020-\uD7FF\uE000-\uFFFD\uD800\uDBFF-\uDC00\uDFFF\t]*$` | The name of the trained model. |
| `configuredModelAlgorithmAssociationArn` | string | body | yes | length 20..2048; pattern `^arn:aws[-a-z]*:cleanrooms-ml:[-a-z0-9]+:[0-9]{12}:membership/[0-9a-f]{8}-[0-9a-f]{4}-[0-9a-f]{4}-[0-9a-f]{4}-[0-9a-f]{12}/configured-model-algorithm-association/[-a-zA-Z0-9_/.]+$` | The associated configured model algorithm used to train this model. |
| `hyperparameters` | map<string, string> | body | no | length 0..100 | Algorithm-specific parameters that influence the quality of the model. You set hyperparameters before you start the learning process. |
| `environment` | map<string, string> | body | no | length 0..100 | The environment variables to set in the Docker container. |
| `resourceConfig` | [ResourceConfig](shapes-1.md#resourceconfig) | body | yes |  | Information about the EC2 resources that are used to train this model. |
| `stoppingCondition` | [StoppingCondition](shapes-1.md#stoppingcondition) | body | no |  | The criteria that is used to stop model training. |
| `incrementalTrainingDataChannels` | list<[IncrementalTrainingDataChannel](shapes-1.md#incrementaltrainingdatachannel)> | body | no | length 1..1 | Specifies the incremental training data channels for the trained model.<br>Incremental training allows you to create a new trained model with updates without retraining from scratch. You can specify up to one incremental training data channel that references a previously trained model and its version.<br>Limit: Maximum of 20 channels total (including both `incrementalTrainingDataChannels` and `dataChannels`). |
| `dataChannels` | list<[ModelTrainingDataChannel](shapes-1.md#modeltrainingdatachannel)> | body | yes | length 1..20 | Defines the data channels that are used as input for the trained model request.<br>Limit: Maximum of 20 channels total (including both `dataChannels` and `incrementalTrainingDataChannels`). |
| `trainingInputMode` | [TrainingInputMode](shapes-1.md#traininginputmode) | body | no | model default `"File"` | The input mode for accessing the training data. This parameter determines how the training data is made available to the training algorithm. Valid values are:<br>- `File` - The training data is downloaded to the training instance and made available as files.<br>- `FastFile` - The training data is streamed directly from Amazon S3 to the training algorithm, providing faster access for large datasets.<br>- `Pipe` - The training data is streamed to the training algorithm using named pipes, which can improve performance for certain algorithms. |
| `description` | string | body | no | length ..255; pattern `^[\u0020-\uD7FF\uE000-\uFFFD\uD800\uDBFF-\uDC00\uDFFF\t\r\n]*$` | The description of the trained model. |
| `kmsKeyArn` | string | body | no | length 20..2048; pattern `^arn:aws[-a-z]*:kms:[-a-z0-9]+:[0-9]{12}:key/.+$` | The Amazon Resource Name (ARN) of the KMS key. This key is used to encrypt and decrypt customer-owned data in the trained ML model and the associated data. |
| `tags` | map<string, string> | body | no | length 0..200 | The optional metadata that you apply to the resource to help you categorize and organize them. Each tag consists of a key and an optional value, both of which you define.<br>The following basic restrictions apply to tags:<br>- Maximum number of tags per resource - 50.<br>- For each resource, each tag key must be unique, and each tag key can have only one value.<br>- Maximum key length - 128 Unicode characters in UTF-8.<br>- Maximum value length - 256 Unicode characters in UTF-8.<br>- If your tagging schema is used across multiple services and resources, remember that other services may have restrictions on allowed characters. Generally allowed characters are: letters, numbers, and spaces representable in UTF-8, and the following characters: + - = . \_ : / @.<br>- Tag keys and values are case sensitive.<br>- Do not use aws:, AWS:, or any upper or lowercase combination of such as a prefix for keys as it is reserved for AWS use. You cannot edit or delete tag keys with this prefix. Values can have this prefix. If a tag value has aws as its prefix but the key does not, then Clean Rooms ML considers it to be a user tag and will count against the limit of 50 tags. Tags with only the key prefix of aws do not count against your tags per resource limit. |
| `mlModelTrainingPayerAccountId` | string | body | no | length 12..12; pattern `^[0-9]{12}$` | The account ID of the member that is responsible for paying for model training costs. |

Response (`CreateTrainedModelResponse`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `trainedModelArn` | string | body | length 20..2048; pattern `^arn:aws[-a-z]*:cleanrooms-ml:[-a-z0-9]+:[0-9]{12}:membership/[0-9a-f]{8}-[0-9a-f]{4}-[0-9a-f]{4}-[0-9a-f]{4}-[0-9a-f]{12}/trained-model/[-a-zA-Z0-9_/.]+$` | The Amazon Resource Name (ARN) of the trained model. |
| `versionIdentifier` | string | body | length 36..36; pattern `^[0-9a-f]{8}-[0-9a-f]{4}-[0-9a-f]{4}-[0-9a-f]{4}-[0-9a-f]{12}$` | The unique version identifier assigned to the newly created trained model. This identifier can be used to reference this specific version of the trained model in subsequent operations such as inference jobs or incremental training.<br>The initial version identifier for the base version of the trained model is "NULL". |

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`ConflictException`](shapes-1.md#conflictexception), [`InternalServiceException`](shapes-1.md#internalserviceexception), [`ResourceNotFoundException`](shapes-1.md#resourcenotfoundexception), [`ServiceQuotaExceededException`](shapes-1.md#servicequotaexceededexception), [`ThrottlingException`](shapes-1.md#throttlingexception), [`ValidationException`](shapes-1.md#validationexception)

### `CreateTrainingDataset`

- Defines the information necessary to create a training dataset. In Clean Rooms ML, the `TrainingDataset` is metadata that points to a Glue table, which is read only during `AudienceModel` creation.
- HTTP: `POST /training-dataset` (success 200)
- CLI: `aws cleanroomsml create-training-dataset`
- boto3: `create_training_dataset` (client `cleanroomsml`)
- IAM actions: `cleanrooms-ml:CreateTrainingDataset`, `cleanrooms-ml:TagResource`, `iam:PassRole`
- Idempotent

Request (`CreateTrainingDatasetRequest`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `name` | string | body | yes | length 1..63; pattern `^(?!\s*$)[\u0020-\uD7FF\uE000-\uFFFD\uD800\uDBFF-\uDC00\uDFFF\t]*$` | The name of the training dataset. This name must be unique in your account and region. |
| `roleArn` | string | body | yes | length 20..2048; pattern `^arn:aws[-a-z]*:iam::[0-9]{12}:role/.+$` | The ARN of the IAM role that Clean Rooms ML can assume to read the data referred to in the `dataSource` field of each dataset.<br>Passing a role across AWS accounts is not allowed. If you pass a role that isn't in your account, you get an `AccessDeniedException` error. |
| `trainingData` | list<[Dataset](shapes-1.md#dataset)> | body | yes | length 1..1 | An array of information that lists the Dataset objects, which specifies the dataset type and details on its location and schema. You must provide a role that has read access to these tables. |
| `tags` | map<string, string> | body | no | length 0..200 | The optional metadata that you apply to the resource to help you categorize and organize them. Each tag consists of a key and an optional value, both of which you define.<br>The following basic restrictions apply to tags:<br>- Maximum number of tags per resource - 50.<br>- For each resource, each tag key must be unique, and each tag key can have only one value.<br>- Maximum key length - 128 Unicode characters in UTF-8.<br>- Maximum value length - 256 Unicode characters in UTF-8.<br>- If your tagging schema is used across multiple services and resources, remember that other services may have restrictions on allowed characters. Generally allowed characters are: letters, numbers, and spaces representable in UTF-8, and the following characters: + - = . \_ : / @.<br>- Tag keys and values are case sensitive.<br>- Do not use aws:, AWS:, or any upper or lowercase combination of such as a prefix for keys as it is reserved for AWS use. You cannot edit or delete tag keys with this prefix. Values can have this prefix. If a tag value has aws as its prefix but the key does not, then Clean Rooms ML considers it to be a user tag and will count against the limit of 50 tags. Tags with only the key prefix of aws do not count against your tags per resource limit. |
| `description` | string | body | no | length ..255; pattern `^[\u0020-\uD7FF\uE000-\uFFFD\uD800\uDBFF-\uDC00\uDFFF\t\r\n]*$` | The description of the training dataset. |

Response (`CreateTrainingDatasetResponse`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `trainingDatasetArn` | string | body | length 20..2048; pattern `^arn:aws[-a-z]*:cleanrooms-ml:[-a-z0-9]+:[0-9]{12}:training-dataset/[-a-zA-Z0-9_/.]+$` | The Amazon Resource Name (ARN) of the training dataset resource. |

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`ConflictException`](shapes-1.md#conflictexception), [`ThrottlingException`](shapes-1.md#throttlingexception), [`ValidationException`](shapes-1.md#validationexception)

### `DeleteAudienceGenerationJob`

- Deletes the specified audience generation job, and removes all data associated with the job.
- HTTP: `DELETE /audience-generation-job/{audienceGenerationJobArn}` (success 200)
- CLI: `aws cleanroomsml delete-audience-generation-job`
- boto3: `delete_audience_generation_job` (client `cleanroomsml`)
- IAM actions: `cleanrooms-ml:DeleteAudienceGenerationJob`
- Idempotent

Request (`DeleteAudienceGenerationJobRequest`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `audienceGenerationJobArn` | string | uri | yes | length 20..2048; pattern `^arn:aws[-a-z]*:cleanrooms-ml:[-a-z0-9]+:[0-9]{12}:audience-generation-job/[-a-zA-Z0-9_/.]+$` | The Amazon Resource Name (ARN) of the audience generation job that you want to delete. |

Response: none

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`ConflictException`](shapes-1.md#conflictexception), [`ResourceNotFoundException`](shapes-1.md#resourcenotfoundexception), [`ThrottlingException`](shapes-1.md#throttlingexception), [`ValidationException`](shapes-1.md#validationexception)

### `DeleteAudienceModel`

- Specifies an audience model that you want to delete. You can't delete an audience model if there are any configured audience models that depend on the audience model.
- HTTP: `DELETE /audience-model/{audienceModelArn}` (success 200)
- CLI: `aws cleanroomsml delete-audience-model`
- boto3: `delete_audience_model` (client `cleanroomsml`)
- IAM actions: `cleanrooms-ml:DeleteAudienceModel`
- Idempotent

Request (`DeleteAudienceModelRequest`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `audienceModelArn` | string | uri | yes | length 20..2048; pattern `^arn:aws[-a-z]*:cleanrooms-ml:[-a-z0-9]+:[0-9]{12}:audience-model/[-a-zA-Z0-9_/.]+$` | The Amazon Resource Name (ARN) of the audience model that you want to delete. |

Response: none

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`ConflictException`](shapes-1.md#conflictexception), [`ResourceNotFoundException`](shapes-1.md#resourcenotfoundexception), [`ThrottlingException`](shapes-1.md#throttlingexception), [`ValidationException`](shapes-1.md#validationexception)

### `DeleteConfiguredAudienceModel`

- Deletes the specified configured audience model. You can't delete a configured audience model if there are any lookalike models that use the configured audience model. If you delete a configured audience model, it will be removed from any collaborations that it is associated to.
- HTTP: `DELETE /configured-audience-model/{configuredAudienceModelArn}` (success 200)
- CLI: `aws cleanroomsml delete-configured-audience-model`
- boto3: `delete_configured_audience_model` (client `cleanroomsml`)
- IAM actions: `cleanrooms-ml:DeleteConfiguredAudienceModel`
- Idempotent

Request (`DeleteConfiguredAudienceModelRequest`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `configuredAudienceModelArn` | string | uri | yes | length 20..2048; pattern `^arn:aws[-a-z]*:cleanrooms-ml:[-a-z0-9]+:[0-9]{12}:configured-audience-model/[-a-zA-Z0-9_/.]+$` | The Amazon Resource Name (ARN) of the configured audience model that you want to delete. |

Response: none

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`ConflictException`](shapes-1.md#conflictexception), [`ResourceNotFoundException`](shapes-1.md#resourcenotfoundexception), [`ThrottlingException`](shapes-1.md#throttlingexception), [`ValidationException`](shapes-1.md#validationexception)

### `DeleteConfiguredAudienceModelPolicy`

- Deletes the specified configured audience model policy.
- HTTP: `DELETE /configured-audience-model/{configuredAudienceModelArn}/policy` (success 200)
- CLI: `aws cleanroomsml delete-configured-audience-model-policy`
- boto3: `delete_configured_audience_model_policy` (client `cleanroomsml`)
- IAM actions: `cleanrooms-ml:DeleteConfiguredAudienceModelPolicy`
- Idempotent

Request (`DeleteConfiguredAudienceModelPolicyRequest`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `configuredAudienceModelArn` | string | uri | yes | length 20..2048; pattern `^arn:aws[-a-z]*:cleanrooms-ml:[-a-z0-9]+:[0-9]{12}:configured-audience-model/[-a-zA-Z0-9_/.]+$` | The Amazon Resource Name (ARN) of the configured audience model policy that you want to delete. |

Response: none

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`ResourceNotFoundException`](shapes-1.md#resourcenotfoundexception), [`ThrottlingException`](shapes-1.md#throttlingexception), [`ValidationException`](shapes-1.md#validationexception)

### `DeleteConfiguredModelAlgorithm`

- Deletes a configured model algorithm.
- HTTP: `DELETE /configured-model-algorithms/{configuredModelAlgorithmArn}` (success 200)
- CLI: `aws cleanroomsml delete-configured-model-algorithm`
- boto3: `delete_configured_model_algorithm` (client `cleanroomsml`)
- IAM actions: `cleanrooms-ml:DeleteConfiguredModelAlgorithm`
- Idempotent

Request (`DeleteConfiguredModelAlgorithmRequest`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `configuredModelAlgorithmArn` | string | uri | yes | length 20..2048; pattern `^arn:aws[-a-z]*:cleanrooms-ml:[-a-z0-9]+:[0-9]{12}:configured-model-algorithm/[-a-zA-Z0-9_/.]+$` | The Amazon Resource Name (ARN) of the configured model algorithm that you want to delete. |

Response: none

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`ConflictException`](shapes-1.md#conflictexception), [`ResourceNotFoundException`](shapes-1.md#resourcenotfoundexception), [`ThrottlingException`](shapes-1.md#throttlingexception), [`ValidationException`](shapes-1.md#validationexception)

### `DeleteConfiguredModelAlgorithmAssociation`

- Deletes a configured model algorithm association.
- HTTP: `DELETE /memberships/{membershipIdentifier}/configured-model-algorithm-associations/{configuredModelAlgorithmAssociationArn}` (success 200)
- CLI: `aws cleanroomsml delete-configured-model-algorithm-association`
- boto3: `delete_configured_model_algorithm_association` (client `cleanroomsml`)
- IAM actions: `cleanrooms-ml:DeleteConfiguredModelAlgorithmAssociation`
- Idempotent

Request (`DeleteConfiguredModelAlgorithmAssociationRequest`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `configuredModelAlgorithmAssociationArn` | string | uri | yes | length 20..2048; pattern `^arn:aws[-a-z]*:cleanrooms-ml:[-a-z0-9]+:[0-9]{12}:membership/[0-9a-f]{8}-[0-9a-f]{4}-[0-9a-f]{4}-[0-9a-f]{4}-[0-9a-f]{12}/configured-model-algorithm-association/[-a-zA-Z0-9_/.]+$` | The Amazon Resource Name (ARN) of the configured model algorithm association that you want to delete. |
| `membershipIdentifier` | string | uri | yes | length 36..36; pattern `^[0-9a-f]{8}-[0-9a-f]{4}-[0-9a-f]{4}-[0-9a-f]{4}-[0-9a-f]{12}$` | The membership ID of the member that is deleting the configured model algorithm association. |

Response: none

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`ConflictException`](shapes-1.md#conflictexception), [`ResourceNotFoundException`](shapes-1.md#resourcenotfoundexception), [`ThrottlingException`](shapes-1.md#throttlingexception), [`ValidationException`](shapes-1.md#validationexception)

### `DeleteMLConfiguration`

- Deletes a ML modeling configuration.
- HTTP: `DELETE /memberships/{membershipIdentifier}/ml-configurations` (success 200)
- CLI: `aws cleanroomsml delete-ml-configuration`
- boto3: `delete_ml_configuration` (client `cleanroomsml`)
- IAM actions: `cleanrooms-ml:DeleteMLConfiguration`
- Idempotent

Request (`DeleteMLConfigurationRequest`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `membershipIdentifier` | string | uri | yes | length 36..36; pattern `^[0-9a-f]{8}-[0-9a-f]{4}-[0-9a-f]{4}-[0-9a-f]{4}-[0-9a-f]{12}$` | The membership ID of the of the member that is deleting the ML modeling configuration. |

Response: none

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`ResourceNotFoundException`](shapes-1.md#resourcenotfoundexception), [`ThrottlingException`](shapes-1.md#throttlingexception), [`ValidationException`](shapes-1.md#validationexception)

### `DeleteMLInputChannelData`

- Provides the information necessary to delete an ML input channel.
- HTTP: `DELETE /memberships/{membershipIdentifier}/ml-input-channels/{mlInputChannelArn}` (success 200)
- CLI: `aws cleanroomsml delete-ml-input-channel-data`
- boto3: `delete_ml_input_channel_data` (client `cleanroomsml`)
- IAM actions: `cleanrooms-ml:DeleteMLInputChannelData`
- Idempotent

Request (`DeleteMLInputChannelDataRequest`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `mlInputChannelArn` | string | uri | yes | length 20..2048; pattern `^arn:aws[-a-z]*:cleanrooms-ml:[-a-z0-9]+:[0-9]{12}:membership/[0-9a-f]{8}-[0-9a-f]{4}-[0-9a-f]{4}-[0-9a-f]{4}-[0-9a-f]{12}/ml-input-channel/[-a-zA-Z0-9_/.]+$` | The Amazon Resource Name (ARN) of the ML input channel that you want to delete. |
| `membershipIdentifier` | string | uri | yes | length 36..36; pattern `^[0-9a-f]{8}-[0-9a-f]{4}-[0-9a-f]{4}-[0-9a-f]{4}-[0-9a-f]{12}$` | The membership ID of the membership that contains the ML input channel you want to delete. |

Response: none

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`ConflictException`](shapes-1.md#conflictexception), [`ResourceNotFoundException`](shapes-1.md#resourcenotfoundexception), [`ThrottlingException`](shapes-1.md#throttlingexception), [`ValidationException`](shapes-1.md#validationexception)

### `DeleteTrainedModelOutput`

- Deletes the model artifacts stored by the service.
- HTTP: `DELETE /memberships/{membershipIdentifier}/trained-models/{trainedModelArn}` (success 200)
- CLI: `aws cleanroomsml delete-trained-model-output`
- boto3: `delete_trained_model_output` (client `cleanroomsml`)
- IAM actions: `cleanrooms-ml:DeleteTrainedModelOutput`
- Idempotent

Request (`DeleteTrainedModelOutputRequest`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `trainedModelArn` | string | uri | yes | length 20..2048; pattern `^arn:aws[-a-z]*:cleanrooms-ml:[-a-z0-9]+:[0-9]{12}:membership/[0-9a-f]{8}-[0-9a-f]{4}-[0-9a-f]{4}-[0-9a-f]{4}-[0-9a-f]{12}/trained-model/[-a-zA-Z0-9_/.]+$` | The Amazon Resource Name (ARN) of the trained model whose output you want to delete. |
| `membershipIdentifier` | string | uri | yes | length 36..36; pattern `^[0-9a-f]{8}-[0-9a-f]{4}-[0-9a-f]{4}-[0-9a-f]{4}-[0-9a-f]{12}$` | The membership ID of the member that is deleting the trained model output. |
| `versionIdentifier` | string | query `versionIdentifier` | no | length 36..36; pattern `^[0-9a-f]{8}-[0-9a-f]{4}-[0-9a-f]{4}-[0-9a-f]{4}-[0-9a-f]{12}$` | The version identifier of the trained model to delete. If not specified, the operation will delete the base version of the trained model. When specified, only the particular version will be deleted. |

Response: none

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`ConflictException`](shapes-1.md#conflictexception), [`ResourceNotFoundException`](shapes-1.md#resourcenotfoundexception), [`ThrottlingException`](shapes-1.md#throttlingexception), [`ValidationException`](shapes-1.md#validationexception)

### `DeleteTrainingDataset`

- Specifies a training dataset that you want to delete. You can't delete a training dataset if there are any audience models that depend on the training dataset. In Clean Rooms ML, the `TrainingDataset` is metadata that points to a Glue table, which is read only during `AudienceModel` creation. This action deletes the metadata.
- HTTP: `DELETE /training-dataset/{trainingDatasetArn}`
- CLI: `aws cleanroomsml delete-training-dataset`
- boto3: `delete_training_dataset` (client `cleanroomsml`)
- IAM actions: `cleanrooms-ml:DeleteTrainingDataset`
- Idempotent

Request (`DeleteTrainingDatasetRequest`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `trainingDatasetArn` | string | uri | yes | length 20..2048; pattern `^arn:aws[-a-z]*:cleanrooms-ml:[-a-z0-9]+:[0-9]{12}:training-dataset/[-a-zA-Z0-9_/.]+$` | The Amazon Resource Name (ARN) of the training dataset that you want to delete. |

Response: none

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`ConflictException`](shapes-1.md#conflictexception), [`ResourceNotFoundException`](shapes-1.md#resourcenotfoundexception), [`ThrottlingException`](shapes-1.md#throttlingexception), [`ValidationException`](shapes-1.md#validationexception)

### `GetAudienceGenerationJob`

- Returns information about an audience generation job.
- HTTP: `GET /audience-generation-job/{audienceGenerationJobArn}` (success 200)
- CLI: `aws cleanroomsml get-audience-generation-job`
- boto3: `get_audience_generation_job` (client `cleanroomsml`)
- IAM actions: `cleanrooms-ml:GetAudienceGenerationJob`
- Read-only

Request (`GetAudienceGenerationJobRequest`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `audienceGenerationJobArn` | string | uri | yes | length 20..2048; pattern `^arn:aws[-a-z]*:cleanrooms-ml:[-a-z0-9]+:[0-9]{12}:audience-generation-job/[-a-zA-Z0-9_/.]+$` | The Amazon Resource Name (ARN) of the audience generation job that you are interested in. |

Response (`GetAudienceGenerationJobResponse`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `createTime` | timestamp | body |  | The time at which the audience generation job was created. |
| `updateTime` | timestamp | body |  | The most recent time at which the audience generation job was updated. |
| `audienceGenerationJobArn` | string | body | length 20..2048; pattern `^arn:aws[-a-z]*:cleanrooms-ml:[-a-z0-9]+:[0-9]{12}:audience-generation-job/[-a-zA-Z0-9_/.]+$` | The Amazon Resource Name (ARN) of the audience generation job. |
| `name` | string | body | length 1..63; pattern `^(?!\s*$)[\u0020-\uD7FF\uE000-\uFFFD\uD800\uDBFF-\uDC00\uDFFF\t]*$` | The name of the audience generation job. |
| `description` | string | body | length ..255; pattern `^[\u0020-\uD7FF\uE000-\uFFFD\uD800\uDBFF-\uDC00\uDFFF\t\r\n]*$` | The description of the audience generation job. |
| `status` | [AudienceGenerationJobStatus](shapes-1.md#audiencegenerationjobstatus) | body |  | The status of the audience generation job. |
| `statusDetails` | [StatusDetails](shapes-1.md#statusdetails) | body |  | Details about the status of the audience generation job. |
| `configuredAudienceModelArn` | string | body | length 20..2048; pattern `^arn:aws[-a-z]*:cleanrooms-ml:[-a-z0-9]+:[0-9]{12}:configured-audience-model/[-a-zA-Z0-9_/.]+$` | The Amazon Resource Name (ARN) of the configured audience model used for this audience generation job. |
| `seedAudience` | [AudienceGenerationJobDataSource](shapes-2.md#audiencegenerationjobdatasource) | body |  | The seed audience that was used for this audience generation job. This field will be null if the account calling the API is the account that started this audience generation job. |
| `includeSeedInOutput` | boolean | body |  | Configure whether the seed users are included in the output audience. By default, Clean Rooms ML removes seed users from the output audience. If you specify `TRUE`, the seed users will appear first in the output. Clean Rooms ML does not explicitly reveal whether a user was in the seed, but the recipient of the audience will know that the first `minimumSeedSize` count of users are from the seed. |
| `collaborationId` | string | body | length 36..36; pattern `^[0-9a-f]{8}-[0-9a-f]{4}-[0-9a-f]{4}-[0-9a-f]{4}-[0-9a-f]{12}$` | The identifier of the collaboration that this audience generation job is associated with. |
| `metrics` | [AudienceQualityMetrics](shapes-1.md#audiencequalitymetrics) | body |  | The relevance scores for different audience sizes and the recall score of the generated audience. |
| `startedBy` | string | body | length 12..12; pattern `^[0-9]{12}$` | The AWS account that started this audience generation job. |
| `tags` | map<string, string> | body | length 0..200 | The tags that are associated to this audience generation job. |
| `protectedQueryIdentifier` | string | body |  | The unique identifier of the protected query for this audience generation job. |

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`ResourceNotFoundException`](shapes-1.md#resourcenotfoundexception), [`ThrottlingException`](shapes-1.md#throttlingexception), [`ValidationException`](shapes-1.md#validationexception)

### `GetAudienceModel`

- Returns information about an audience model
- HTTP: `GET /audience-model/{audienceModelArn}` (success 200)
- CLI: `aws cleanroomsml get-audience-model`
- boto3: `get_audience_model` (client `cleanroomsml`)
- IAM actions: `cleanrooms-ml:GetAudienceModel`
- Read-only

Request (`GetAudienceModelRequest`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `audienceModelArn` | string | uri | yes | length 20..2048; pattern `^arn:aws[-a-z]*:cleanrooms-ml:[-a-z0-9]+:[0-9]{12}:audience-model/[-a-zA-Z0-9_/.]+$` | The Amazon Resource Name (ARN) of the audience model that you are interested in. |

Response (`GetAudienceModelResponse`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `createTime` | timestamp | body |  | The time at which the audience model was created. |
| `updateTime` | timestamp | body |  | The most recent time at which the audience model was updated. |
| `trainingDataStartTime` | timestamp | body |  | The start date specified for the training window. |
| `trainingDataEndTime` | timestamp | body |  | The end date specified for the training window. |
| `audienceModelArn` | string | body | length 20..2048; pattern `^arn:aws[-a-z]*:cleanrooms-ml:[-a-z0-9]+:[0-9]{12}:audience-model/[-a-zA-Z0-9_/.]+$` | The Amazon Resource Name (ARN) of the audience model. |
| `name` | string | body | length 1..63; pattern `^(?!\s*$)[\u0020-\uD7FF\uE000-\uFFFD\uD800\uDBFF-\uDC00\uDFFF\t]*$` | The name of the audience model. |
| `trainingDatasetArn` | string | body | length 20..2048; pattern `^arn:aws[-a-z]*:cleanrooms-ml:[-a-z0-9]+:[0-9]{12}:training-dataset/[-a-zA-Z0-9_/.]+$` | The Amazon Resource Name (ARN) of the training dataset that was used for this audience model. |
| `status` | [AudienceModelStatus](shapes-1.md#audiencemodelstatus) | body |  | The status of the audience model. |
| `statusDetails` | [StatusDetails](shapes-1.md#statusdetails) | body |  | Details about the status of the audience model. |
| `kmsKeyArn` | string | body | length 20..2048; pattern `^arn:aws[-a-z]*:kms:[-a-z0-9]+:[0-9]{12}:key/.+$` | The KMS key ARN used for the audience model. |
| `tags` | map<string, string> | body | length 0..200 | The tags that are assigned to the audience model. |
| `description` | string | body | length ..255; pattern `^[\u0020-\uD7FF\uE000-\uFFFD\uD800\uDBFF-\uDC00\uDFFF\t\r\n]*$` | The description of the audience model. |

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`ResourceNotFoundException`](shapes-1.md#resourcenotfoundexception), [`ThrottlingException`](shapes-1.md#throttlingexception), [`ValidationException`](shapes-1.md#validationexception)

### `GetCollaborationConfiguredModelAlgorithmAssociation`

- Returns information about the configured model algorithm association in a collaboration.
- HTTP: `GET /collaborations/{collaborationIdentifier}/configured-model-algorithm-associations/{configuredModelAlgorithmAssociationArn}` (success 200)
- CLI: `aws cleanroomsml get-collaboration-configured-model-algorithm-association`
- boto3: `get_collaboration_configured_model_algorithm_association` (client `cleanroomsml`)
- IAM actions: `cleanrooms-ml:GetCollaborationConfiguredModelAlgorithmAssociation`
- Read-only

Request (`GetCollaborationConfiguredModelAlgorithmAssociationRequest`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `configuredModelAlgorithmAssociationArn` | string | uri | yes | length 20..2048; pattern `^arn:aws[-a-z]*:cleanrooms-ml:[-a-z0-9]+:[0-9]{12}:membership/[0-9a-f]{8}-[0-9a-f]{4}-[0-9a-f]{4}-[0-9a-f]{4}-[0-9a-f]{12}/configured-model-algorithm-association/[-a-zA-Z0-9_/.]+$` | The Amazon Resource Name (ARN) of the configured model algorithm association that you want to return information about. |
| `collaborationIdentifier` | string | uri | yes | length 36..36; pattern `^[0-9a-f]{8}-[0-9a-f]{4}-[0-9a-f]{4}-[0-9a-f]{4}-[0-9a-f]{12}$` | The collaboration ID for the collaboration that contains the configured model algorithm association that you want to return information about. |

Response (`GetCollaborationConfiguredModelAlgorithmAssociationResponse`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `createTime` | timestamp | body |  | The time at which the configured model algorithm association was created. |
| `updateTime` | timestamp | body |  | The most recent time at which the configured model algorithm association was updated. |
| `configuredModelAlgorithmAssociationArn` | string | body | length 20..2048; pattern `^arn:aws[-a-z]*:cleanrooms-ml:[-a-z0-9]+:[0-9]{12}:membership/[0-9a-f]{8}-[0-9a-f]{4}-[0-9a-f]{4}-[0-9a-f]{4}-[0-9a-f]{12}/configured-model-algorithm-association/[-a-zA-Z0-9_/.]+$` | The Amazon Resource Name (ARN) of the configured model algorithm association. |
| `membershipIdentifier` | string | body | length 36..36; pattern `^[0-9a-f]{8}-[0-9a-f]{4}-[0-9a-f]{4}-[0-9a-f]{4}-[0-9a-f]{12}$` | The membership ID of the member that created the configured model algorithm association. |
| `collaborationIdentifier` | string | body | length 36..36; pattern `^[0-9a-f]{8}-[0-9a-f]{4}-[0-9a-f]{4}-[0-9a-f]{4}-[0-9a-f]{12}$` | The collaboration ID of the collaboration that contains the configured model algorithm association. |
| `configuredModelAlgorithmArn` | string | body | length 20..2048; pattern `^arn:aws[-a-z]*:cleanrooms-ml:[-a-z0-9]+:[0-9]{12}:configured-model-algorithm/[-a-zA-Z0-9_/.]+$` | The Amazon Resource Name (ARN) of the configured model algorithm association. |
| `name` | string | body | length 1..63; pattern `^(?!\s*$)[\u0020-\uD7FF\uE000-\uFFFD\uD800\uDBFF-\uDC00\uDFFF\t]*$` | The name of the configured model algorithm association. |
| `description` | string | body | length ..255; pattern `^[\u0020-\uD7FF\uE000-\uFFFD\uD800\uDBFF-\uDC00\uDFFF\t\r\n]*$` | The description of the configured model algorithm association. |
| `creatorAccountId` | string | body | length 12..12; pattern `^[0-9]{12}$` | The account ID of the member that created the configured model algorithm association. |
| `privacyConfiguration` | [PrivacyConfiguration](shapes-1.md#privacyconfiguration) | body |  |  |

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`ResourceNotFoundException`](shapes-1.md#resourcenotfoundexception), [`ThrottlingException`](shapes-1.md#throttlingexception), [`ValidationException`](shapes-1.md#validationexception)

### `GetCollaborationMLInputChannel`

- Returns information about a specific ML input channel in a collaboration.
- HTTP: `GET /collaborations/{collaborationIdentifier}/ml-input-channels/{mlInputChannelArn}` (success 200)
- CLI: `aws cleanroomsml get-collaboration-ml-input-channel`
- boto3: `get_collaboration_ml_input_channel` (client `cleanroomsml`)
- IAM actions: `cleanrooms-ml:GetCollaborationMLInputChannel`
- Read-only

Request (`GetCollaborationMLInputChannelRequest`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `mlInputChannelArn` | string | uri | yes | length 20..2048; pattern `^arn:aws[-a-z]*:cleanrooms-ml:[-a-z0-9]+:[0-9]{12}:membership/[0-9a-f]{8}-[0-9a-f]{4}-[0-9a-f]{4}-[0-9a-f]{4}-[0-9a-f]{12}/ml-input-channel/[-a-zA-Z0-9_/.]+$` | The Amazon Resource Name (ARN) of the ML input channel that you want to get. |
| `collaborationIdentifier` | string | uri | yes | length 36..36; pattern `^[0-9a-f]{8}-[0-9a-f]{4}-[0-9a-f]{4}-[0-9a-f]{4}-[0-9a-f]{12}$` | The collaboration ID of the collaboration that contains the ML input channel that you want to get. |

Response (`GetCollaborationMLInputChannelResponse`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `membershipIdentifier` | string | body | length 36..36; pattern `^[0-9a-f]{8}-[0-9a-f]{4}-[0-9a-f]{4}-[0-9a-f]{4}-[0-9a-f]{12}$` | The membership ID of the membership that contains the ML input channel. |
| `collaborationIdentifier` | string | body | length 36..36; pattern `^[0-9a-f]{8}-[0-9a-f]{4}-[0-9a-f]{4}-[0-9a-f]{4}-[0-9a-f]{12}$` | The collaboration ID of the collaboration that contains the ML input channel. |
| `mlInputChannelArn` | string | body | length 20..2048; pattern `^arn:aws[-a-z]*:cleanrooms-ml:[-a-z0-9]+:[0-9]{12}:membership/[0-9a-f]{8}-[0-9a-f]{4}-[0-9a-f]{4}-[0-9a-f]{4}-[0-9a-f]{12}/ml-input-channel/[-a-zA-Z0-9_/.]+$` | The Amazon Resource Name (ARN) of the ML input channel. |
| `name` | string | body | length 1..63; pattern `^(?!\s*$)[\u0020-\uD7FF\uE000-\uFFFD\uD800\uDBFF-\uDC00\uDFFF\t]*$` | The name of the ML input channel. |
| `configuredModelAlgorithmAssociations` | list<string> | body | length 1..1 | The configured model algorithm associations that were used to create the ML input channel. |
| `status` | [MLInputChannelStatus](shapes-1.md#mlinputchannelstatus) | body |  | The status of the ML input channel. |
| `statusDetails` | [StatusDetails](shapes-1.md#statusdetails) | body |  |  |
| `retentionInDays` | integer | body | range 1..30 | The number of days to retain the data for the ML input channel. |
| `numberOfRecords` | long | body | range 0..100000000000 | The number of records in the ML input channel. |
| `privacyBudgets` | [PrivacyBudgets](shapes-1.md#privacybudgets) | body |  | Returns the privacy budgets that control access to this Clean Rooms ML input channel. Use these budgets to monitor and limit resource consumption over specified time periods. |
| `description` | string | body | length ..255; pattern `^[\u0020-\uD7FF\uE000-\uFFFD\uD800\uDBFF-\uDC00\uDFFF\t\r\n]*$` | The description of the ML input channel. |
| `syntheticDataConfiguration` | [SyntheticDataConfiguration](shapes-1.md#syntheticdataconfiguration) | body |  | The synthetic data configuration for this ML input channel, including parameters for generating privacy-preserving synthetic data and evaluation scores for measuring the privacy of the generated data. |
| `payerConfiguration` | [PayerConfiguration](shapes-1.md#payerconfiguration) | body |  | The payer configuration for the ML input channel. |
| `createTime` | timestamp | body |  | The time at which the ML input channel was created. |
| `updateTime` | timestamp | body |  | The most recent time at which the ML input channel was updated. |
| `creatorAccountId` | string | body | length 12..12; pattern `^[0-9]{12}$` | The account ID of the member who created the ML input channel. |

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`ResourceNotFoundException`](shapes-1.md#resourcenotfoundexception), [`ThrottlingException`](shapes-1.md#throttlingexception), [`ValidationException`](shapes-1.md#validationexception)

### `GetCollaborationTrainedModel`

- Returns information about a trained model in a collaboration.
- HTTP: `GET /collaborations/{collaborationIdentifier}/trained-models/{trainedModelArn}` (success 200)
- CLI: `aws cleanroomsml get-collaboration-trained-model`
- boto3: `get_collaboration_trained_model` (client `cleanroomsml`)
- IAM actions: `cleanrooms-ml:GetCollaborationTrainedModel`
- Read-only

Request (`GetCollaborationTrainedModelRequest`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `trainedModelArn` | string | uri | yes | length 20..2048; pattern `^arn:aws[-a-z]*:cleanrooms-ml:[-a-z0-9]+:[0-9]{12}:membership/[0-9a-f]{8}-[0-9a-f]{4}-[0-9a-f]{4}-[0-9a-f]{4}-[0-9a-f]{12}/trained-model/[-a-zA-Z0-9_/.]+$` | The Amazon Resource Name (ARN) of the trained model that you want to return information about. |
| `collaborationIdentifier` | string | uri | yes | length 36..36; pattern `^[0-9a-f]{8}-[0-9a-f]{4}-[0-9a-f]{4}-[0-9a-f]{4}-[0-9a-f]{12}$` | The collaboration ID that contains the trained model that you want to return information about. |
| `versionIdentifier` | string | query `versionIdentifier` | no | length 36..36; pattern `^[0-9a-f]{8}-[0-9a-f]{4}-[0-9a-f]{4}-[0-9a-f]{4}-[0-9a-f]{12}$` | The version identifier of the trained model to retrieve. If not specified, the operation returns information about the latest version of the trained model. |

Response (`GetCollaborationTrainedModelResponse`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `membershipIdentifier` | string | body | length 36..36; pattern `^[0-9a-f]{8}-[0-9a-f]{4}-[0-9a-f]{4}-[0-9a-f]{4}-[0-9a-f]{12}$` | The membership ID of the member that created the trained model. |
| `collaborationIdentifier` | string | body | length 36..36; pattern `^[0-9a-f]{8}-[0-9a-f]{4}-[0-9a-f]{4}-[0-9a-f]{4}-[0-9a-f]{12}$` | The collaboration ID of the collaboration that contains the trained model. |
| `trainedModelArn` | string | body | length 20..2048; pattern `^arn:aws[-a-z]*:cleanrooms-ml:[-a-z0-9]+:[0-9]{12}:membership/[0-9a-f]{8}-[0-9a-f]{4}-[0-9a-f]{4}-[0-9a-f]{4}-[0-9a-f]{12}/trained-model/[-a-zA-Z0-9_/.]+$` | The Amazon Resource Name (ARN) of the trained model. |
| `versionIdentifier` | string | body | length 36..36; pattern `^[0-9a-f]{8}-[0-9a-f]{4}-[0-9a-f]{4}-[0-9a-f]{4}-[0-9a-f]{12}$` | The version identifier of the trained model. This unique identifier distinguishes this version from other versions of the same trained model. |
| `incrementalTrainingDataChannels` | list<[IncrementalTrainingDataChannelOutput](shapes-1.md#incrementaltrainingdatachanneloutput)> | body | length 1..1 | Information about the incremental training data channels used to create this version of the trained model. This includes details about the base model that was used for incremental training and the channel configuration. |
| `name` | string | body | length 1..63; pattern `^(?!\s*$)[\u0020-\uD7FF\uE000-\uFFFD\uD800\uDBFF-\uDC00\uDFFF\t]*$` | The name of the trained model. |
| `description` | string | body | length ..255; pattern `^[\u0020-\uD7FF\uE000-\uFFFD\uD800\uDBFF-\uDC00\uDFFF\t\r\n]*$` | The description of the trained model. |
| `status` | [TrainedModelStatus](shapes-1.md#trainedmodelstatus) | body |  | The status of the trained model. |
| `statusDetails` | [StatusDetails](shapes-1.md#statusdetails) | body |  |  |
| `configuredModelAlgorithmAssociationArn` | string | body | length 20..2048; pattern `^arn:aws[-a-z]*:cleanrooms-ml:[-a-z0-9]+:[0-9]{12}:membership/[0-9a-f]{8}-[0-9a-f]{4}-[0-9a-f]{4}-[0-9a-f]{4}-[0-9a-f]{12}/configured-model-algorithm-association/[-a-zA-Z0-9_/.]+$` | The Amazon Resource Name (ARN) of the configured model algorithm association that was used to create this trained model. |
| `resourceConfig` | [ResourceConfig](shapes-1.md#resourceconfig) | body |  | The EC2 resource configuration that was used to train this model. |
| `trainingInputMode` | [TrainingInputMode](shapes-1.md#traininginputmode) | body |  | The input mode that was used for accessing the training data when this trained model was created. This indicates how the training data was made available to the training algorithm. |
| `stoppingCondition` | [StoppingCondition](shapes-1.md#stoppingcondition) | body |  | The stopping condition that determined when model training ended. |
| `metricsStatus` | [MetricsStatus](shapes-1.md#metricsstatus) | body |  | The status of the model metrics. |
| `metricsStatusDetails` | string | body |  | Details about the status information for the model metrics. |
| `logsStatus` | [LogsStatus](shapes-1.md#logsstatus) | body |  | Status information for the logs. |
| `logsStatusDetails` | string | body |  | Details about the status information for the logs. |
| `trainingContainerImageDigest` | string | body |  | Information about the training container image. |
| `mlModelTrainingPayerAccountId` | string | body | length 12..12; pattern `^[0-9]{12}$` | The account ID of the member that is responsible for paying for model training costs. |
| `createTime` | timestamp | body |  | The time at which the trained model was created. |
| `updateTime` | timestamp | body |  | The most recent time at which the trained model was updated. |
| `creatorAccountId` | string | body | length 12..12; pattern `^[0-9]{12}$` | The account ID of the member that created the trained model. |

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`ResourceNotFoundException`](shapes-1.md#resourcenotfoundexception), [`ThrottlingException`](shapes-1.md#throttlingexception), [`ValidationException`](shapes-1.md#validationexception)

### `GetConfiguredAudienceModel`

- Returns information about a specified configured audience model.
- HTTP: `GET /configured-audience-model/{configuredAudienceModelArn}` (success 200)
- CLI: `aws cleanroomsml get-configured-audience-model`
- boto3: `get_configured_audience_model` (client `cleanroomsml`)
- IAM actions: `cleanrooms-ml:GetConfiguredAudienceModel`
- Read-only

Request (`GetConfiguredAudienceModelRequest`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `configuredAudienceModelArn` | string | uri | yes | length 20..2048; pattern `^arn:aws[-a-z]*:cleanrooms-ml:[-a-z0-9]+:[0-9]{12}:configured-audience-model/[-a-zA-Z0-9_/.]+$` | The Amazon Resource Name (ARN) of the configured audience model that you are interested in. |

Response (`GetConfiguredAudienceModelResponse`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `createTime` | timestamp | body |  | The time at which the configured audience model was created. |
| `updateTime` | timestamp | body |  | The most recent time at which the configured audience model was updated. |
| `configuredAudienceModelArn` | string | body | length 20..2048; pattern `^arn:aws[-a-z]*:cleanrooms-ml:[-a-z0-9]+:[0-9]{12}:configured-audience-model/[-a-zA-Z0-9_/.]+$` | The Amazon Resource Name (ARN) of the configured audience model. |
| `name` | string | body | length 1..63; pattern `^(?!\s*$)[\u0020-\uD7FF\uE000-\uFFFD\uD800\uDBFF-\uDC00\uDFFF\t]*$` | The name of the configured audience model. |
| `audienceModelArn` | string | body | length 20..2048; pattern `^arn:aws[-a-z]*:cleanrooms-ml:[-a-z0-9]+:[0-9]{12}:audience-model/[-a-zA-Z0-9_/.]+$` | The Amazon Resource Name (ARN) of the audience model used for this configured audience model. |
| `outputConfig` | [ConfiguredAudienceModelOutputConfig](shapes-1.md#configuredaudiencemodeloutputconfig) | body |  | The output configuration of the configured audience model |
| `description` | string | body | length ..255; pattern `^[\u0020-\uD7FF\uE000-\uFFFD\uD800\uDBFF-\uDC00\uDFFF\t\r\n]*$` | The description of the configured audience model. |
| `status` | [ConfiguredAudienceModelStatus](shapes-1.md#configuredaudiencemodelstatus) | body |  | The status of the configured audience model. |
| `sharedAudienceMetrics` | list<[SharedAudienceMetrics](shapes-1.md#sharedaudiencemetrics)> | body | length 1..1 | Whether audience metrics are shared. |
| `minMatchingSeedSize` | integer | body | range 25..500000 | The minimum number of users from the seed audience that must match with users in the training data of the audience model. |
| `audienceSizeConfig` | [AudienceSizeConfig](shapes-1.md#audiencesizeconfig) | body |  | The list of output sizes of audiences that can be created using this configured audience model. A request to StartAudienceGenerationJob that uses this configured audience model must have an `audienceSize` selected from this list. You can use the `ABSOLUTE` AudienceSize to configure out audience sizes using the count of identifiers in the output. You can use the `Percentage` AudienceSize to configure sizes in the range 1-100 percent. |
| `tags` | map<string, string> | body | length 0..200 | The tags that are associated to this configured audience model. |
| `childResourceTagOnCreatePolicy` | [TagOnCreatePolicy](shapes-1.md#tagoncreatepolicy) | body |  | Provides the `childResourceTagOnCreatePolicy` that was used for this configured audience model. |

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`ResourceNotFoundException`](shapes-1.md#resourcenotfoundexception), [`ThrottlingException`](shapes-1.md#throttlingexception), [`ValidationException`](shapes-1.md#validationexception)

### `GetConfiguredAudienceModelPolicy`

- Returns information about a configured audience model policy.
- HTTP: `GET /configured-audience-model/{configuredAudienceModelArn}/policy` (success 200)
- CLI: `aws cleanroomsml get-configured-audience-model-policy`
- boto3: `get_configured_audience_model_policy` (client `cleanroomsml`)
- IAM actions: `cleanrooms-ml:GetConfiguredAudienceModelPolicy`
- Read-only

Request (`GetConfiguredAudienceModelPolicyRequest`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `configuredAudienceModelArn` | string | uri | yes | length 20..2048; pattern `^arn:aws[-a-z]*:cleanrooms-ml:[-a-z0-9]+:[0-9]{12}:configured-audience-model/[-a-zA-Z0-9_/.]+$` | The Amazon Resource Name (ARN) of the configured audience model that you are interested in. |

Response (`GetConfiguredAudienceModelPolicyResponse`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `configuredAudienceModelArn` | string | body | length 20..2048; pattern `^arn:aws[-a-z]*:cleanrooms-ml:[-a-z0-9]+:[0-9]{12}:configured-audience-model/[-a-zA-Z0-9_/.]+$` | The Amazon Resource Name (ARN) of the configured audience model. |
| `configuredAudienceModelPolicy` | string | body | length 1..20480 | The configured audience model policy. This is a JSON IAM resource policy. |
| `policyHash` | string | body | length 64..128; pattern `^[0-9a-f]+$` | A cryptographic hash of the contents of the policy used to prevent unexpected concurrent modification of the policy. |

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`ResourceNotFoundException`](shapes-1.md#resourcenotfoundexception), [`ThrottlingException`](shapes-1.md#throttlingexception), [`ValidationException`](shapes-1.md#validationexception)

### `GetConfiguredModelAlgorithm`

- Returns information about a configured model algorithm.
- HTTP: `GET /configured-model-algorithms/{configuredModelAlgorithmArn}` (success 200)
- CLI: `aws cleanroomsml get-configured-model-algorithm`
- boto3: `get_configured_model_algorithm` (client `cleanroomsml`)
- IAM actions: `cleanrooms-ml:GetConfiguredModelAlgorithm`
- Read-only

Request (`GetConfiguredModelAlgorithmRequest`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `configuredModelAlgorithmArn` | string | uri | yes | length 20..2048; pattern `^arn:aws[-a-z]*:cleanrooms-ml:[-a-z0-9]+:[0-9]{12}:configured-model-algorithm/[-a-zA-Z0-9_/.]+$` | The Amazon Resource Name (ARN) of the configured model algorithm that you want to return information about. |

Response (`GetConfiguredModelAlgorithmResponse`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `createTime` | timestamp | body |  | The time at which the configured model algorithm was created. |
| `updateTime` | timestamp | body |  | The most recent time at which the configured model algorithm was updated. |
| `configuredModelAlgorithmArn` | string | body | length 20..2048; pattern `^arn:aws[-a-z]*:cleanrooms-ml:[-a-z0-9]+:[0-9]{12}:configured-model-algorithm/[-a-zA-Z0-9_/.]+$` | The Amazon Resource Name (ARN) of the configured model algorithm. |
| `name` | string | body | length 1..63; pattern `^(?!\s*$)[\u0020-\uD7FF\uE000-\uFFFD\uD800\uDBFF-\uDC00\uDFFF\t]*$` | The name of the configured model algorithm. |
| `trainingContainerConfig` | [ContainerConfig](shapes-1.md#containerconfig) | body |  | The configuration information of the training container for the configured model algorithm. |
| `inferenceContainerConfig` | [InferenceContainerConfig](shapes-1.md#inferencecontainerconfig) | body |  | Configuration information for the inference container. |
| `roleArn` | string | body | length 20..2048; pattern `^arn:aws[-a-z]*:iam::[0-9]{12}:role/.+$` | The Amazon Resource Name (ARN) of the service role that was used to create the configured model algorithm. |
| `description` | string | body | length ..255; pattern `^[\u0020-\uD7FF\uE000-\uFFFD\uD800\uDBFF-\uDC00\uDFFF\t\r\n]*$` | The description of the configured model algorithm. |
| `tags` | map<string, string> | body | length 0..200 | The optional metadata that you applied to the resource to help you categorize and organize them. Each tag consists of a key and an optional value, both of which you define.<br>The following basic restrictions apply to tags:<br>- Maximum number of tags per resource - 50.<br>- For each resource, each tag key must be unique, and each tag key can have only one value.<br>- Maximum key length - 128 Unicode characters in UTF-8.<br>- Maximum value length - 256 Unicode characters in UTF-8.<br>- If your tagging schema is used across multiple services and resources, remember that other services may have restrictions on allowed characters. Generally allowed characters are: letters, numbers, and spaces representable in UTF-8, and the following characters: + - = . \_ : / @.<br>- Tag keys and values are case sensitive.<br>- Do not use aws:, AWS:, or any upper or lowercase combination of such as a prefix for keys as it is reserved for AWS use. You cannot edit or delete tag keys with this prefix. Values can have this prefix. If a tag value has aws as its prefix but the key does not, then Clean Rooms ML considers it to be a user tag and will count against the limit of 50 tags. Tags with only the key prefix of aws do not count against your tags per resource limit. |
| `kmsKeyArn` | string | body | length 20..2048; pattern `^arn:aws[-a-z]*:kms:[-a-z0-9]+:[0-9]{12}:key/.+$` | The Amazon Resource Name (ARN) of the KMS key. This key is used to encrypt and decrypt customer-owned data in the configured ML model and associated data. |

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`ResourceNotFoundException`](shapes-1.md#resourcenotfoundexception), [`ThrottlingException`](shapes-1.md#throttlingexception), [`ValidationException`](shapes-1.md#validationexception)

### `GetConfiguredModelAlgorithmAssociation`

- Returns information about a configured model algorithm association.
- HTTP: `GET /memberships/{membershipIdentifier}/configured-model-algorithm-associations/{configuredModelAlgorithmAssociationArn}` (success 200)
- CLI: `aws cleanroomsml get-configured-model-algorithm-association`
- boto3: `get_configured_model_algorithm_association` (client `cleanroomsml`)
- IAM actions: `cleanrooms-ml:GetConfiguredModelAlgorithmAssociation`
- Read-only

Request (`GetConfiguredModelAlgorithmAssociationRequest`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `configuredModelAlgorithmAssociationArn` | string | uri | yes | length 20..2048; pattern `^arn:aws[-a-z]*:cleanrooms-ml:[-a-z0-9]+:[0-9]{12}:membership/[0-9a-f]{8}-[0-9a-f]{4}-[0-9a-f]{4}-[0-9a-f]{4}-[0-9a-f]{12}/configured-model-algorithm-association/[-a-zA-Z0-9_/.]+$` | The Amazon Resource Name (ARN) of the configured model algorithm association that you want to return information about. |
| `membershipIdentifier` | string | uri | yes | length 36..36; pattern `^[0-9a-f]{8}-[0-9a-f]{4}-[0-9a-f]{4}-[0-9a-f]{4}-[0-9a-f]{12}$` | The membership ID of the member that created the configured model algorithm association. |

Response (`GetConfiguredModelAlgorithmAssociationResponse`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `createTime` | timestamp | body |  | The time at which the configured model algorithm association was created. |
| `updateTime` | timestamp | body |  | The most recent time at which the configured model algorithm association was updated. |
| `configuredModelAlgorithmAssociationArn` | string | body | length 20..2048; pattern `^arn:aws[-a-z]*:cleanrooms-ml:[-a-z0-9]+:[0-9]{12}:membership/[0-9a-f]{8}-[0-9a-f]{4}-[0-9a-f]{4}-[0-9a-f]{4}-[0-9a-f]{12}/configured-model-algorithm-association/[-a-zA-Z0-9_/.]+$` | The Amazon Resource Name (ARN) of the configured model algorithm association. |
| `membershipIdentifier` | string | body | length 36..36; pattern `^[0-9a-f]{8}-[0-9a-f]{4}-[0-9a-f]{4}-[0-9a-f]{4}-[0-9a-f]{12}$` | The membership ID of the member that created the configured model algorithm association. |
| `collaborationIdentifier` | string | body | length 36..36; pattern `^[0-9a-f]{8}-[0-9a-f]{4}-[0-9a-f]{4}-[0-9a-f]{4}-[0-9a-f]{12}$` | The collaboration ID of the collaboration that contains the configured model algorithm association. |
| `configuredModelAlgorithmArn` | string | body | length 20..2048; pattern `^arn:aws[-a-z]*:cleanrooms-ml:[-a-z0-9]+:[0-9]{12}:configured-model-algorithm/[-a-zA-Z0-9_/.]+$` | The Amazon Resource Name (ARN) of the configured model algorithm that was associated to the collaboration. |
| `name` | string | body | length 1..63; pattern `^(?!\s*$)[\u0020-\uD7FF\uE000-\uFFFD\uD800\uDBFF-\uDC00\uDFFF\t]*$` | The name of the configured model algorithm association. |
| `privacyConfiguration` | [PrivacyConfiguration](shapes-1.md#privacyconfiguration) | body |  | The privacy configuration information for the configured model algorithm association. |
| `description` | string | body | length ..255; pattern `^[\u0020-\uD7FF\uE000-\uFFFD\uD800\uDBFF-\uDC00\uDFFF\t\r\n]*$` | The description of the configured model algorithm association. |
| `tags` | map<string, string> | body | length 0..200 | The optional metadata that you applied to the resource to help you categorize and organize them. Each tag consists of a key and an optional value, both of which you define.<br>The following basic restrictions apply to tags:<br>- Maximum number of tags per resource - 50.<br>- For each resource, each tag key must be unique, and each tag key can have only one value.<br>- Maximum key length - 128 Unicode characters in UTF-8.<br>- Maximum value length - 256 Unicode characters in UTF-8.<br>- If your tagging schema is used across multiple services and resources, remember that other services may have restrictions on allowed characters. Generally allowed characters are: letters, numbers, and spaces representable in UTF-8, and the following characters: + - = . \_ : / @.<br>- Tag keys and values are case sensitive.<br>- Do not use aws:, AWS:, or any upper or lowercase combination of such as a prefix for keys as it is reserved for AWS use. You cannot edit or delete tag keys with this prefix. Values can have this prefix. If a tag value has aws as its prefix but the key does not, then Clean Rooms ML considers it to be a user tag and will count against the limit of 50 tags. Tags with only the key prefix of aws do not count against your tags per resource limit. |

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`ResourceNotFoundException`](shapes-1.md#resourcenotfoundexception), [`ThrottlingException`](shapes-1.md#throttlingexception), [`ValidationException`](shapes-1.md#validationexception)

### `GetMLConfiguration`

- Returns information about a specific ML configuration.
- HTTP: `GET /memberships/{membershipIdentifier}/ml-configurations` (success 200)
- CLI: `aws cleanroomsml get-ml-configuration`
- boto3: `get_ml_configuration` (client `cleanroomsml`)
- IAM actions: `cleanrooms-ml:GetMLConfiguration`
- Read-only

Request (`GetMLConfigurationRequest`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `membershipIdentifier` | string | uri | yes | length 36..36; pattern `^[0-9a-f]{8}-[0-9a-f]{4}-[0-9a-f]{4}-[0-9a-f]{4}-[0-9a-f]{12}$` | The membership ID of the member that owns the ML configuration you want to return information about. |

Response (`GetMLConfigurationResponse`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `membershipIdentifier` | string | body | length 36..36; pattern `^[0-9a-f]{8}-[0-9a-f]{4}-[0-9a-f]{4}-[0-9a-f]{4}-[0-9a-f]{12}$` | The membership ID of the member that owns the ML configuration you requested. |
| `defaultOutputLocation` | [MLOutputConfiguration](shapes-1.md#mloutputconfiguration) | body |  | The Amazon S3 location where ML model output is stored. |
| `createTime` | timestamp | body |  | The time at which the ML configuration was created. |
| `updateTime` | timestamp | body |  | The most recent time at which the ML configuration was updated. |

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`ResourceNotFoundException`](shapes-1.md#resourcenotfoundexception), [`ThrottlingException`](shapes-1.md#throttlingexception), [`ValidationException`](shapes-1.md#validationexception)

### `GetMLInputChannel`

- Returns information about an ML input channel.
- HTTP: `GET /memberships/{membershipIdentifier}/ml-input-channels/{mlInputChannelArn}` (success 200)
- CLI: `aws cleanroomsml get-ml-input-channel`
- boto3: `get_ml_input_channel` (client `cleanroomsml`)
- IAM actions: `cleanrooms-ml:GetMLInputChannel`
- Read-only

Request (`GetMLInputChannelRequest`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `mlInputChannelArn` | string | uri | yes | length 20..2048; pattern `^arn:aws[-a-z]*:cleanrooms-ml:[-a-z0-9]+:[0-9]{12}:membership/[0-9a-f]{8}-[0-9a-f]{4}-[0-9a-f]{4}-[0-9a-f]{4}-[0-9a-f]{12}/ml-input-channel/[-a-zA-Z0-9_/.]+$` | The Amazon Resource Name (ARN) of the ML input channel that you want to get. |
| `membershipIdentifier` | string | uri | yes | length 36..36; pattern `^[0-9a-f]{8}-[0-9a-f]{4}-[0-9a-f]{4}-[0-9a-f]{4}-[0-9a-f]{12}$` | The membership ID of the membership that contains the ML input channel that you want to get. |

Response (`GetMLInputChannelResponse`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `membershipIdentifier` | string | body | length 36..36; pattern `^[0-9a-f]{8}-[0-9a-f]{4}-[0-9a-f]{4}-[0-9a-f]{4}-[0-9a-f]{12}$` | The membership ID of the membership that contains the ML input channel. |
| `collaborationIdentifier` | string | body | length 36..36; pattern `^[0-9a-f]{8}-[0-9a-f]{4}-[0-9a-f]{4}-[0-9a-f]{4}-[0-9a-f]{12}$` | The collaboration ID of the collaboration that contains the ML input channel. |
| `mlInputChannelArn` | string | body | length 20..2048; pattern `^arn:aws[-a-z]*:cleanrooms-ml:[-a-z0-9]+:[0-9]{12}:membership/[0-9a-f]{8}-[0-9a-f]{4}-[0-9a-f]{4}-[0-9a-f]{4}-[0-9a-f]{12}/ml-input-channel/[-a-zA-Z0-9_/.]+$` | The Amazon Resource Name (ARN) of the ML input channel. |
| `name` | string | body | length 1..63; pattern `^(?!\s*$)[\u0020-\uD7FF\uE000-\uFFFD\uD800\uDBFF-\uDC00\uDFFF\t]*$` | The name of the ML input channel. |
| `configuredModelAlgorithmAssociations` | list<string> | body | length 1..1 | The configured model algorithm associations that were used to create the ML input channel. |
| `status` | [MLInputChannelStatus](shapes-1.md#mlinputchannelstatus) | body |  | The status of the ML input channel. |
| `statusDetails` | [StatusDetails](shapes-1.md#statusdetails) | body |  |  |
| `retentionInDays` | integer | body | range 1..30 | The number of days to keep the data in the ML input channel. |
| `numberOfRecords` | long | body | range 0..100000000000 | The number of records in the ML input channel. |
| `privacyBudgets` | [PrivacyBudgets](shapes-1.md#privacybudgets) | body |  | Returns the privacy budgets that control access to this Clean Rooms ML input channel. Use these budgets to monitor and limit resource consumption over specified time periods. |
| `description` | string | body | length ..255; pattern `^[\u0020-\uD7FF\uE000-\uFFFD\uD800\uDBFF-\uDC00\uDFFF\t\r\n]*$` | The description of the ML input channel. |
| `syntheticDataConfiguration` | [SyntheticDataConfiguration](shapes-1.md#syntheticdataconfiguration) | body |  | The synthetic data configuration for this ML input channel, including parameters for generating privacy-preserving synthetic data and evaluation scores for measuring the privacy of the generated data. |
| `payerConfiguration` | [PayerConfiguration](shapes-1.md#payerconfiguration) | body |  | The payer configuration for the ML input channel. |
| `createTime` | timestamp | body |  | The time at which the ML input channel was created. |
| `updateTime` | timestamp | body |  | The most recent time at which the ML input channel was updated. |
| `inputChannel` | [InputChannel](shapes-2.md#inputchannel) | body |  | The input channel that was used to create the ML input channel. |
| `protectedQueryIdentifier` | string | body | length 36..36; pattern `^[0-9a-f]{8}-[0-9a-f]{4}-[0-9a-f]{4}-[0-9a-f]{4}-[0-9a-f]{12}$` | The ID of the protected query that was used to create the ML input channel. |
| `numberOfFiles` | double | body | range 0..1000000 | The number of files in the ML input channel. |
| `sizeInGb` | double | body | range 0..1000000 | The size, in GB, of the ML input channel. |
| `kmsKeyArn` | string | body | length 20..2048; pattern `^arn:aws[-a-z]*:kms:[-a-z0-9]+:[0-9]{12}:key/.+$` | The Amazon Resource Name (ARN) of the KMS key that was used to create the ML input channel. |
| `tags` | map<string, string> | body | length 0..200 | The optional metadata that you applied to the resource to help you categorize and organize them. Each tag consists of a key and an optional value, both of which you define.<br>The following basic restrictions apply to tags:<br>- Maximum number of tags per resource - 50.<br>- For each resource, each tag key must be unique, and each tag key can have only one value.<br>- Maximum key length - 128 Unicode characters in UTF-8.<br>- Maximum value length - 256 Unicode characters in UTF-8.<br>- If your tagging schema is used across multiple services and resources, remember that other services may have restrictions on allowed characters. Generally allowed characters are: letters, numbers, and spaces representable in UTF-8, and the following characters: + - = . \_ : / @.<br>- Tag keys and values are case sensitive.<br>- Do not use aws:, AWS:, or any upper or lowercase combination of such as a prefix for keys as it is reserved for AWS use. You cannot edit or delete tag keys with this prefix. Values can have this prefix. If a tag value has aws as its prefix but the key does not, then Clean Rooms ML considers it to be a user tag and will count against the limit of 50 tags. Tags with only the key prefix of aws do not count against your tags per resource limit. |

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`ResourceNotFoundException`](shapes-1.md#resourcenotfoundexception), [`ThrottlingException`](shapes-1.md#throttlingexception), [`ValidationException`](shapes-1.md#validationexception)

### `GetTrainedModel`

- Returns information about a trained model.
- HTTP: `GET /memberships/{membershipIdentifier}/trained-models/{trainedModelArn}` (success 200)
- CLI: `aws cleanroomsml get-trained-model`
- boto3: `get_trained_model` (client `cleanroomsml`)
- IAM actions: `cleanrooms-ml:GetTrainedModel`
- Read-only

Request (`GetTrainedModelRequest`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `trainedModelArn` | string | uri | yes | length 20..2048; pattern `^arn:aws[-a-z]*:cleanrooms-ml:[-a-z0-9]+:[0-9]{12}:membership/[0-9a-f]{8}-[0-9a-f]{4}-[0-9a-f]{4}-[0-9a-f]{4}-[0-9a-f]{12}/trained-model/[-a-zA-Z0-9_/.]+$` | The Amazon Resource Name (ARN) of the trained model that you are interested in. |
| `membershipIdentifier` | string | uri | yes | length 36..36; pattern `^[0-9a-f]{8}-[0-9a-f]{4}-[0-9a-f]{4}-[0-9a-f]{4}-[0-9a-f]{12}$` | The membership ID of the member that created the trained model that you are interested in. |
| `versionIdentifier` | string | query `versionIdentifier` | no | length 36..36; pattern `^[0-9a-f]{8}-[0-9a-f]{4}-[0-9a-f]{4}-[0-9a-f]{4}-[0-9a-f]{12}$` | The version identifier of the trained model to retrieve. If not specified, the operation returns information about the latest version of the trained model. |

Response (`GetTrainedModelResponse`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `membershipIdentifier` | string | body | length 36..36; pattern `^[0-9a-f]{8}-[0-9a-f]{4}-[0-9a-f]{4}-[0-9a-f]{4}-[0-9a-f]{12}$` | The membership ID of the member that created the trained model. |
| `collaborationIdentifier` | string | body | length 36..36; pattern `^[0-9a-f]{8}-[0-9a-f]{4}-[0-9a-f]{4}-[0-9a-f]{4}-[0-9a-f]{12}$` | The collaboration ID of the collaboration that contains the trained model. |
| `trainedModelArn` | string | body | length 20..2048; pattern `^arn:aws[-a-z]*:cleanrooms-ml:[-a-z0-9]+:[0-9]{12}:membership/[0-9a-f]{8}-[0-9a-f]{4}-[0-9a-f]{4}-[0-9a-f]{4}-[0-9a-f]{12}/trained-model/[-a-zA-Z0-9_/.]+$` | The Amazon Resource Name (ARN) of the trained model. |
| `versionIdentifier` | string | body | length 36..36; pattern `^[0-9a-f]{8}-[0-9a-f]{4}-[0-9a-f]{4}-[0-9a-f]{4}-[0-9a-f]{12}$` | The version identifier of the trained model. This unique identifier distinguishes this version from other versions of the same trained model. |
| `incrementalTrainingDataChannels` | list<[IncrementalTrainingDataChannelOutput](shapes-1.md#incrementaltrainingdatachanneloutput)> | body | length 1..1 | Information about the incremental training data channels used to create this version of the trained model. This includes details about the base model that was used for incremental training and the channel configuration. |
| `name` | string | body | length 1..63; pattern `^(?!\s*$)[\u0020-\uD7FF\uE000-\uFFFD\uD800\uDBFF-\uDC00\uDFFF\t]*$` | The name of the trained model. |
| `description` | string | body | length ..255; pattern `^[\u0020-\uD7FF\uE000-\uFFFD\uD800\uDBFF-\uDC00\uDFFF\t\r\n]*$` | The description of the trained model. |
| `status` | [TrainedModelStatus](shapes-1.md#trainedmodelstatus) | body |  | The status of the trained model. |
| `statusDetails` | [StatusDetails](shapes-1.md#statusdetails) | body |  |  |
| `configuredModelAlgorithmAssociationArn` | string | body | length 20..2048; pattern `^arn:aws[-a-z]*:cleanrooms-ml:[-a-z0-9]+:[0-9]{12}:membership/[0-9a-f]{8}-[0-9a-f]{4}-[0-9a-f]{4}-[0-9a-f]{4}-[0-9a-f]{12}/configured-model-algorithm-association/[-a-zA-Z0-9_/.]+$` | The Amazon Resource Name (ARN) of the configured model algorithm association that was used to create the trained model. |
| `resourceConfig` | [ResourceConfig](shapes-1.md#resourceconfig) | body |  | The EC2 resource configuration that was used to create the trained model. |
| `trainingInputMode` | [TrainingInputMode](shapes-1.md#traininginputmode) | body |  | The input mode that was used for accessing the training data when this trained model was created. This indicates how the training data was made available to the training algorithm. |
| `stoppingCondition` | [StoppingCondition](shapes-1.md#stoppingcondition) | body |  | The stopping condition that was used to terminate model training. |
| `metricsStatus` | [MetricsStatus](shapes-1.md#metricsstatus) | body |  | The status of the model metrics. |
| `metricsStatusDetails` | string | body |  | Details about the metrics status for the trained model. |
| `logsStatus` | [LogsStatus](shapes-1.md#logsstatus) | body |  | The logs status for the trained model. |
| `logsStatusDetails` | string | body |  | Details about the logs status for the trained model. |
| `trainingContainerImageDigest` | string | body |  | Information about the training image container. |
| `mlModelTrainingPayerAccountId` | string | body | length 12..12; pattern `^[0-9]{12}$` | The account ID of the member that is responsible for paying for model training costs. |
| `createTime` | timestamp | body |  | The time at which the trained model was created. |
| `updateTime` | timestamp | body |  | The most recent time at which the trained model was updated. |
| `hyperparameters` | map<string, string> | body | length 0..100 | The hyperparameters that were used to create the trained model. |
| `environment` | map<string, string> | body | length 0..100 | The EC2 environment that was used to create the trained model. |
| `kmsKeyArn` | string | body | length 20..2048; pattern `^arn:aws[-a-z]*:kms:[-a-z0-9]+:[0-9]{12}:key/.+$` | The Amazon Resource Name (ARN) of the KMS key. This key is used to encrypt and decrypt customer-owned data in the trained ML model and associated data. |
| `tags` | map<string, string> | body | length 0..200 | The optional metadata that you applied to the resource to help you categorize and organize them. Each tag consists of a key and an optional value, both of which you define.<br>The following basic restrictions apply to tags:<br>- Maximum number of tags per resource - 50.<br>- For each resource, each tag key must be unique, and each tag key can have only one value.<br>- Maximum key length - 128 Unicode characters in UTF-8.<br>- Maximum value length - 256 Unicode characters in UTF-8.<br>- If your tagging schema is used across multiple services and resources, remember that other services may have restrictions on allowed characters. Generally allowed characters are: letters, numbers, and spaces representable in UTF-8, and the following characters: + - = . \_ : / @.<br>- Tag keys and values are case sensitive.<br>- Do not use aws:, AWS:, or any upper or lowercase combination of such as a prefix for keys as it is reserved for AWS use. You cannot edit or delete tag keys with this prefix. Values can have this prefix. If a tag value has aws as its prefix but the key does not, then Clean Rooms ML considers it to be a user tag and will count against the limit of 50 tags. Tags with only the key prefix of aws do not count against your tags per resource limit. |
| `dataChannels` | list<[ModelTrainingDataChannel](shapes-1.md#modeltrainingdatachannel)> | body | length 1..20 | The data channels that were used for the trained model. |

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`ResourceNotFoundException`](shapes-1.md#resourcenotfoundexception), [`ThrottlingException`](shapes-1.md#throttlingexception), [`ValidationException`](shapes-1.md#validationexception)

### `GetTrainedModelInferenceJob`

- Returns information about a trained model inference job.
- HTTP: `GET /memberships/{membershipIdentifier}/trained-model-inference-jobs/{trainedModelInferenceJobArn}` (success 200)
- CLI: `aws cleanroomsml get-trained-model-inference-job`
- boto3: `get_trained_model_inference_job` (client `cleanroomsml`)
- IAM actions: `cleanrooms-ml:GetTrainedModelInferenceJob`
- Read-only

Request (`GetTrainedModelInferenceJobRequest`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `membershipIdentifier` | string | uri | yes | length 36..36; pattern `^[0-9a-f]{8}-[0-9a-f]{4}-[0-9a-f]{4}-[0-9a-f]{4}-[0-9a-f]{12}$` | Provides the membership ID of the membership that contains the trained model inference job that you are interested in. |
| `trainedModelInferenceJobArn` | string | uri | yes | length 20..2048; pattern `^arn:aws[-a-z]*:cleanrooms-ml:[-a-z0-9]+:[0-9]{12}:membership/[0-9a-f]{8}-[0-9a-f]{4}-[0-9a-f]{4}-[0-9a-f]{4}-[0-9a-f]{12}/trained-model-inference-job/[-a-zA-Z0-9_/.]+$` | Provides the Amazon Resource Name (ARN) of the trained model inference job that you are interested in. |

Response (`GetTrainedModelInferenceJobResponse`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `createTime` | timestamp | body |  | The time at which the trained model inference job was created. |
| `updateTime` | timestamp | body |  | The most recent time at which the trained model inference job was updated. |
| `trainedModelInferenceJobArn` | string | body | length 20..2048; pattern `^arn:aws[-a-z]*:cleanrooms-ml:[-a-z0-9]+:[0-9]{12}:membership/[0-9a-f]{8}-[0-9a-f]{4}-[0-9a-f]{4}-[0-9a-f]{4}-[0-9a-f]{12}/trained-model-inference-job/[-a-zA-Z0-9_/.]+$` | The Amazon Resource Name (ARN) of the trained model inference job. |
| `configuredModelAlgorithmAssociationArn` | string | body | length 20..2048; pattern `^arn:aws[-a-z]*:cleanrooms-ml:[-a-z0-9]+:[0-9]{12}:membership/[0-9a-f]{8}-[0-9a-f]{4}-[0-9a-f]{4}-[0-9a-f]{4}-[0-9a-f]{12}/configured-model-algorithm-association/[-a-zA-Z0-9_/.]+$` | The Amazon Resource Name (ARN) of the configured model algorithm association that was used for the trained model inference job. |
| `name` | string | body | length 1..63; pattern `^(?!\s*$)[\u0020-\uD7FF\uE000-\uFFFD\uD800\uDBFF-\uDC00\uDFFF\t]*$` | The name of the trained model inference job. |
| `status` | [TrainedModelInferenceJobStatus](shapes-1.md#trainedmodelinferencejobstatus) | body |  | The status of the trained model inference job. |
| `trainedModelArn` | string | body | length 20..2048; pattern `^arn:aws[-a-z]*:cleanrooms-ml:[-a-z0-9]+:[0-9]{12}:membership/[0-9a-f]{8}-[0-9a-f]{4}-[0-9a-f]{4}-[0-9a-f]{4}-[0-9a-f]{12}/trained-model/[-a-zA-Z0-9_/.]+$` | The Amazon Resource Name (ARN) for the trained model that was used for the trained model inference job. |
| `trainedModelVersionIdentifier` | string | body | length 36..36; pattern `^[0-9a-f]{8}-[0-9a-f]{4}-[0-9a-f]{4}-[0-9a-f]{4}-[0-9a-f]{12}$` | The version identifier of the trained model used for this inference job. This identifies the specific version of the trained model that was used to generate the inference results. |
| `resourceConfig` | [InferenceResourceConfig](shapes-1.md#inferenceresourceconfig) | body |  | The resource configuration information for the trained model inference job. |
| `outputConfiguration` | [InferenceOutputConfiguration](shapes-1.md#inferenceoutputconfiguration) | body |  | The output configuration information for the trained model inference job. |
| `membershipIdentifier` | string | body | length 36..36; pattern `^[0-9a-f]{8}-[0-9a-f]{4}-[0-9a-f]{4}-[0-9a-f]{4}-[0-9a-f]{12}$` | The membership ID of the membership that contains the trained model inference job. |
| `dataSource` | [ModelInferenceDataSource](shapes-1.md#modelinferencedatasource) | body |  | The data source that was used for the trained model inference job. |
| `containerExecutionParameters` | [InferenceContainerExecutionParameters](shapes-1.md#inferencecontainerexecutionparameters) | body |  | The execution parameters for the model inference job container. |
| `statusDetails` | [StatusDetails](shapes-1.md#statusdetails) | body |  |  |
| `description` | string | body | length ..255; pattern `^[\u0020-\uD7FF\uE000-\uFFFD\uD800\uDBFF-\uDC00\uDFFF\t\r\n]*$` | The description of the trained model inference job. |
| `inferenceContainerImageDigest` | string | body |  | Information about the training container image. |
| `environment` | map<string, string> | body | length 0..16 | The environment variables to set in the Docker container. |
| `kmsKeyArn` | string | body | length 20..2048; pattern `^arn:aws[-a-z]*:kms:[-a-z0-9]+:[0-9]{12}:key/.+$` | The Amazon Resource Name (ARN) of the KMS key. This key is used to encrypt and decrypt customer-owned data in the ML inference job and associated data. |
| `metricsStatus` | [MetricsStatus](shapes-1.md#metricsstatus) | body |  | The metrics status for the trained model inference job. |
| `metricsStatusDetails` | string | body |  | Details about the metrics status for the trained model inference job. |
| `logsStatus` | [LogsStatus](shapes-1.md#logsstatus) | body |  | The logs status for the trained model inference job. |
| `logsStatusDetails` | string | body |  | Details about the logs status for the trained model inference job. |
| `tags` | map<string, string> | body | length 0..200 | The optional metadata that you applied to the resource to help you categorize and organize them. Each tag consists of a key and an optional value, both of which you define.<br>The following basic restrictions apply to tags:<br>- Maximum number of tags per resource - 50.<br>- For each resource, each tag key must be unique, and each tag key can have only one value.<br>- Maximum key length - 128 Unicode characters in UTF-8.<br>- Maximum value length - 256 Unicode characters in UTF-8.<br>- If your tagging schema is used across multiple services and resources, remember that other services may have restrictions on allowed characters. Generally allowed characters are: letters, numbers, and spaces representable in UTF-8, and the following characters: + - = . \_ : / @.<br>- Tag keys and values are case sensitive.<br>- Do not use aws:, AWS:, or any upper or lowercase combination of such as a prefix for keys as it is reserved for AWS use. You cannot edit or delete tag keys with this prefix. Values can have this prefix. If a tag value has aws as its prefix but the key does not, then Clean Rooms ML considers it to be a user tag and will count against the limit of 50 tags. Tags with only the key prefix of aws do not count against your tags per resource limit. |
| `mlModelInferencePayerAccountId` | string | body | length 12..12; pattern `^[0-9]{12}$` | The account ID of the member that is responsible for paying for model inference costs. |

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`ResourceNotFoundException`](shapes-1.md#resourcenotfoundexception), [`ThrottlingException`](shapes-1.md#throttlingexception), [`ValidationException`](shapes-1.md#validationexception)

### `GetTrainingDataset`

- Returns information about a training dataset.
- HTTP: `GET /training-dataset/{trainingDatasetArn}` (success 200)
- CLI: `aws cleanroomsml get-training-dataset`
- boto3: `get_training_dataset` (client `cleanroomsml`)
- IAM actions: `cleanrooms-ml:GetTrainingDataset`
- Read-only

Request (`GetTrainingDatasetRequest`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `trainingDatasetArn` | string | uri | yes | length 20..2048; pattern `^arn:aws[-a-z]*:cleanrooms-ml:[-a-z0-9]+:[0-9]{12}:training-dataset/[-a-zA-Z0-9_/.]+$` | The Amazon Resource Name (ARN) of the training dataset that you are interested in. |

Response (`GetTrainingDatasetResponse`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `createTime` | timestamp | body |  | The time at which the training dataset was created. |
| `updateTime` | timestamp | body |  | The most recent time at which the training dataset was updated. |
| `trainingDatasetArn` | string | body | length 20..2048; pattern `^arn:aws[-a-z]*:cleanrooms-ml:[-a-z0-9]+:[0-9]{12}:training-dataset/[-a-zA-Z0-9_/.]+$` | The Amazon Resource Name (ARN) of the training dataset. |
| `name` | string | body | length 1..63; pattern `^(?!\s*$)[\u0020-\uD7FF\uE000-\uFFFD\uD800\uDBFF-\uDC00\uDFFF\t]*$` | The name of the training dataset. |
| `trainingData` | list<[Dataset](shapes-1.md#dataset)> | body |  | Metadata about the requested training data. |
| `status` | [TrainingDatasetStatus](shapes-1.md#trainingdatasetstatus) | body |  | The status of the training dataset. |
| `roleArn` | string | body | length 20..2048; pattern `^arn:aws[-a-z]*:iam::[0-9]{12}:role/.+$` | The IAM role used to read the training data. |
| `tags` | map<string, string> | body | length 0..200 | The tags that are assigned to this training dataset. |
| `description` | string | body | length ..255; pattern `^[\u0020-\uD7FF\uE000-\uFFFD\uD800\uDBFF-\uDC00\uDFFF\t\r\n]*$` | The description of the training dataset. |

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`ResourceNotFoundException`](shapes-1.md#resourcenotfoundexception), [`ThrottlingException`](shapes-1.md#throttlingexception), [`ValidationException`](shapes-1.md#validationexception)

### `ListAudienceExportJobs`

- Returns a list of the audience export jobs.
- HTTP: `GET /audience-export-job` (success 200)
- CLI: `aws cleanroomsml list-audience-export-jobs`
- boto3: `list_audience_export_jobs` (client `cleanroomsml`)
- IAM actions: `cleanrooms-ml:ListAudienceExportJobs`
- Paginated: inputToken `nextToken`, outputToken `nextToken`, pageSize `maxResults`, items `audienceExportJobs`
- Read-only

Request (`ListAudienceExportJobsRequest`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `nextToken` | string | query `nextToken` | no | length 1..10240 | The token value retrieved from a previous call to access the next page of results. |
| `maxResults` | integer | query `maxResults` | no | range 1..100 | The maximum size of the results that is returned per call. |
| `audienceGenerationJobArn` | string | query `audienceGenerationJobArn` | no | length 20..2048; pattern `^arn:aws[-a-z]*:cleanrooms-ml:[-a-z0-9]+:[0-9]{12}:audience-generation-job/[-a-zA-Z0-9_/.]+$` | The Amazon Resource Name (ARN) of the audience generation job that you are interested in. |

Response (`ListAudienceExportJobsResponse`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `nextToken` | string | body | length 1..10240 | The token value used to access the next page of results. |
| `audienceExportJobs` | list<[AudienceExportJobSummary](shapes-1.md#audienceexportjobsummary)> | body |  | The audience export jobs that match the request. |

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`ThrottlingException`](shapes-1.md#throttlingexception), [`ValidationException`](shapes-1.md#validationexception)

### `ListAudienceGenerationJobs`

- Returns a list of audience generation jobs.
- HTTP: `GET /audience-generation-job` (success 200)
- CLI: `aws cleanroomsml list-audience-generation-jobs`
- boto3: `list_audience_generation_jobs` (client `cleanroomsml`)
- IAM actions: `cleanrooms-ml:ListAudienceGenerationJobs`
- Paginated: inputToken `nextToken`, outputToken `nextToken`, pageSize `maxResults`, items `audienceGenerationJobs`
- Read-only

Request (`ListAudienceGenerationJobsRequest`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `nextToken` | string | query `nextToken` | no | length 1..10240 | The token value retrieved from a previous call to access the next page of results. |
| `maxResults` | integer | query `maxResults` | no | range 1..100 | The maximum size of the results that is returned per call. |
| `configuredAudienceModelArn` | string | query `configuredAudienceModelArn` | no | length 20..2048; pattern `^arn:aws[-a-z]*:cleanrooms-ml:[-a-z0-9]+:[0-9]{12}:configured-audience-model/[-a-zA-Z0-9_/.]+$` | The Amazon Resource Name (ARN) of the configured audience model that was used for the audience generation jobs that you are interested in. |
| `collaborationId` | string | query `collaborationId` | no | length 36..36; pattern `^[0-9a-f]{8}-[0-9a-f]{4}-[0-9a-f]{4}-[0-9a-f]{4}-[0-9a-f]{12}$` | The identifier of the collaboration that contains the audience generation jobs that you are interested in. |

Response (`ListAudienceGenerationJobsResponse`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `nextToken` | string | body | length 1..10240 | The token value used to access the next page of results. |
| `audienceGenerationJobs` | list<[AudienceGenerationJobSummary](shapes-1.md#audiencegenerationjobsummary)> | body |  | The audience generation jobs that match the request. |

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`ThrottlingException`](shapes-1.md#throttlingexception), [`ValidationException`](shapes-1.md#validationexception)

### `ListAudienceModels`

- Returns a list of audience models.
- HTTP: `GET /audience-model` (success 200)
- CLI: `aws cleanroomsml list-audience-models`
- boto3: `list_audience_models` (client `cleanroomsml`)
- IAM actions: `cleanrooms-ml:ListAudienceModels`
- Paginated: inputToken `nextToken`, outputToken `nextToken`, pageSize `maxResults`, items `audienceModels`
- Read-only

Request (`ListAudienceModelsRequest`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `nextToken` | string | query `nextToken` | no | length 1..10240 | The token value retrieved from a previous call to access the next page of results. |
| `maxResults` | integer | query `maxResults` | no | range 1..100 | The maximum size of the results that is returned per call. |

Response (`ListAudienceModelsResponse`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `nextToken` | string | body | length 1..10240 | The token value used to access the next page of results. |
| `audienceModels` | list<[AudienceModelSummary](shapes-1.md#audiencemodelsummary)> | body |  | The audience models that match the request. |

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`ThrottlingException`](shapes-1.md#throttlingexception), [`ValidationException`](shapes-1.md#validationexception)

### `ListCollaborationConfiguredModelAlgorithmAssociations`

- Returns a list of the configured model algorithm associations in a collaboration.
- HTTP: `GET /collaborations/{collaborationIdentifier}/configured-model-algorithm-associations` (success 200)
- CLI: `aws cleanroomsml list-collaboration-configured-model-algorithm-associations`
- boto3: `list_collaboration_configured_model_algorithm_associations` (client `cleanroomsml`)
- IAM actions: `cleanrooms-ml:ListCollaborationConfiguredModelAlgorithmAssociations`
- Paginated: inputToken `nextToken`, outputToken `nextToken`, pageSize `maxResults`, items `collaborationConfiguredModelAlgorithmAssociations`
- Read-only

Request (`ListCollaborationConfiguredModelAlgorithmAssociationsRequest`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `nextToken` | string | query `nextToken` | no | length 1..10240 | The token value retrieved from a previous call to access the next page of results. |
| `maxResults` | integer | query `maxResults` | no | range 1..100 | The maximum size of the results that is returned per call. |
| `collaborationIdentifier` | string | uri | yes | length 36..36; pattern `^[0-9a-f]{8}-[0-9a-f]{4}-[0-9a-f]{4}-[0-9a-f]{4}-[0-9a-f]{12}$` | The collaboration ID of the collaboration that contains the configured model algorithm associations that you are interested in. |

Response (`ListCollaborationConfiguredModelAlgorithmAssociationsResponse`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `nextToken` | string | body | length 1..10240 | The token value used to access the next page of results. |
| `collaborationConfiguredModelAlgorithmAssociations` | list<[CollaborationConfiguredModelAlgorithmAssociationSummary](shapes-1.md#collaborationconfiguredmodelalgorithmassociationsummary)> | body |  | The configured model algorithm associations that belong to this collaboration. |

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`ThrottlingException`](shapes-1.md#throttlingexception), [`ValidationException`](shapes-1.md#validationexception)

### `ListCollaborationMLInputChannels`

- Returns a list of the ML input channels in a collaboration.
- HTTP: `GET /collaborations/{collaborationIdentifier}/ml-input-channels` (success 200)
- CLI: `aws cleanroomsml list-collaboration-ml-input-channels`
- boto3: `list_collaboration_ml_input_channels` (client `cleanroomsml`)
- IAM actions: `cleanrooms-ml:ListCollaborationMLInputChannels`
- Paginated: inputToken `nextToken`, outputToken `nextToken`, pageSize `maxResults`, items `collaborationMLInputChannelsList`
- Read-only

Request (`ListCollaborationMLInputChannelsRequest`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `nextToken` | string | query `nextToken` | no | length 1..10240 | The token value retrieved from a previous call to access the next page of results. |
| `maxResults` | integer | query `maxResults` | no | range 1..100 | The maximum number of results to return. |
| `collaborationIdentifier` | string | uri | yes | length 36..36; pattern `^[0-9a-f]{8}-[0-9a-f]{4}-[0-9a-f]{4}-[0-9a-f]{4}-[0-9a-f]{12}$` | The collaboration ID of the collaboration that contains the ML input channels that you want to list. |

Response (`ListCollaborationMLInputChannelsResponse`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `nextToken` | string | body | length 1..10240 | The token value used to access the next page of results. |
| `collaborationMLInputChannelsList` | list<[CollaborationMLInputChannelSummary](shapes-1.md#collaborationmlinputchannelsummary)> | body |  | The list of ML input channels that you wanted. |

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`ThrottlingException`](shapes-1.md#throttlingexception), [`ValidationException`](shapes-1.md#validationexception)

### `ListCollaborationTrainedModelExportJobs`

- Returns a list of the export jobs for a trained model in a collaboration.
- HTTP: `GET /collaborations/{collaborationIdentifier}/trained-models/{trainedModelArn}/export-jobs` (success 200)
- CLI: `aws cleanroomsml list-collaboration-trained-model-export-jobs`
- boto3: `list_collaboration_trained_model_export_jobs` (client `cleanroomsml`)
- IAM actions: `cleanrooms-ml:ListCollaborationTrainedModelExportJobs`
- Paginated: inputToken `nextToken`, outputToken `nextToken`, pageSize `maxResults`, items `collaborationTrainedModelExportJobs`
- Read-only

Request (`ListCollaborationTrainedModelExportJobsRequest`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `nextToken` | string | query `nextToken` | no | length 1..10240 | The token value retrieved from a previous call to access the next page of results. |
| `maxResults` | integer | query `maxResults` | no | range 1..100 | The maximum size of the results that is returned per call. |
| `collaborationIdentifier` | string | uri | yes | length 36..36; pattern `^[0-9a-f]{8}-[0-9a-f]{4}-[0-9a-f]{4}-[0-9a-f]{4}-[0-9a-f]{12}$` | The collaboration ID of the collaboration that contains the trained model export jobs that you are interested in. |
| `trainedModelArn` | string | uri | yes | length 20..2048; pattern `^arn:aws[-a-z]*:cleanrooms-ml:[-a-z0-9]+:[0-9]{12}:membership/[0-9a-f]{8}-[0-9a-f]{4}-[0-9a-f]{4}-[0-9a-f]{4}-[0-9a-f]{12}/trained-model/[-a-zA-Z0-9_/.]+$` | The Amazon Resource Name (ARN) of the trained model that was used to create the export jobs that you are interested in. |
| `trainedModelVersionIdentifier` | string | query `trainedModelVersionIdentifier` | no | length 36..36; pattern `^[0-9a-f]{8}-[0-9a-f]{4}-[0-9a-f]{4}-[0-9a-f]{4}-[0-9a-f]{12}$` | The version identifier of the trained model to filter export jobs by. When specified, only export jobs for this specific version of the trained model are returned. |

Response (`ListCollaborationTrainedModelExportJobsResponse`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `nextToken` | string | body | length 1..10240 | The token value used to access the next page of results. |
| `collaborationTrainedModelExportJobs` | list<[CollaborationTrainedModelExportJobSummary](shapes-1.md#collaborationtrainedmodelexportjobsummary)> | body |  | The exports jobs that exist for the requested trained model in the requested collaboration. |

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`ThrottlingException`](shapes-1.md#throttlingexception), [`ValidationException`](shapes-1.md#validationexception)

### `ListCollaborationTrainedModelInferenceJobs`

- Returns a list of trained model inference jobs in a specified collaboration.
- HTTP: `GET /collaborations/{collaborationIdentifier}/trained-model-inference-jobs` (success 200)
- CLI: `aws cleanroomsml list-collaboration-trained-model-inference-jobs`
- boto3: `list_collaboration_trained_model_inference_jobs` (client `cleanroomsml`)
- IAM actions: `cleanrooms-ml:ListCollaborationTrainedModelInferenceJobs`
- Paginated: inputToken `nextToken`, outputToken `nextToken`, pageSize `maxResults`, items `collaborationTrainedModelInferenceJobs`
- Read-only

Request (`ListCollaborationTrainedModelInferenceJobsRequest`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `nextToken` | string | query `nextToken` | no | length 1..10240 | The token value retrieved from a previous call to access the next page of results. |
| `maxResults` | integer | query `maxResults` | no | range 1..100 | The maximum size of the results that is returned per call. |
| `collaborationIdentifier` | string | uri | yes | length 36..36; pattern `^[0-9a-f]{8}-[0-9a-f]{4}-[0-9a-f]{4}-[0-9a-f]{4}-[0-9a-f]{12}$` | The collaboration ID of the collaboration that contains the trained model inference jobs that you are interested in. |
| `trainedModelArn` | string | query `trainedModelArn` | no | length 20..2048; pattern `^arn:aws[-a-z]*:cleanrooms-ml:[-a-z0-9]+:[0-9]{12}:membership/[0-9a-f]{8}-[0-9a-f]{4}-[0-9a-f]{4}-[0-9a-f]{4}-[0-9a-f]{12}/trained-model/[-a-zA-Z0-9_/.]+$` | The Amazon Resource Name (ARN) of the trained model that was used to create the trained model inference jobs that you are interested in. |
| `trainedModelVersionIdentifier` | string | query `trainedModelVersionIdentifier` | no | length 36..36; pattern `^[0-9a-f]{8}-[0-9a-f]{4}-[0-9a-f]{4}-[0-9a-f]{4}-[0-9a-f]{12}$` | The version identifier of the trained model to filter inference jobs by. When specified, only inference jobs that used this specific version of the trained model are returned. |

Response (`ListCollaborationTrainedModelInferenceJobsResponse`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `nextToken` | string | body | length 1..10240 | The token value used to access the next page of results. |
| `collaborationTrainedModelInferenceJobs` | list<[CollaborationTrainedModelInferenceJobSummary](shapes-1.md#collaborationtrainedmodelinferencejobsummary)> | body |  | The trained model inference jobs that you are interested in. |

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`ThrottlingException`](shapes-1.md#throttlingexception), [`ValidationException`](shapes-1.md#validationexception)

### `ListCollaborationTrainedModels`

- Returns a list of the trained models in a collaboration.
- HTTP: `GET /collaborations/{collaborationIdentifier}/trained-models` (success 200)
- CLI: `aws cleanroomsml list-collaboration-trained-models`
- boto3: `list_collaboration_trained_models` (client `cleanroomsml`)
- IAM actions: `cleanrooms-ml:ListCollaborationTrainedModels`
- Paginated: inputToken `nextToken`, outputToken `nextToken`, pageSize `maxResults`, items `collaborationTrainedModels`
- Read-only

Request (`ListCollaborationTrainedModelsRequest`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `nextToken` | string | query `nextToken` | no | length 1..10240 | The token value retrieved from a previous call to access the next page of results. |
| `maxResults` | integer | query `maxResults` | no | range 1..100 | The maximum size of the results that is returned per call. |
| `collaborationIdentifier` | string | uri | yes | length 36..36; pattern `^[0-9a-f]{8}-[0-9a-f]{4}-[0-9a-f]{4}-[0-9a-f]{4}-[0-9a-f]{12}$` | The collaboration ID of the collaboration that contains the trained models you are interested in. |

Response (`ListCollaborationTrainedModelsResponse`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `nextToken` | string | body | length 1..10240 | The token value used to access the next page of results. |
| `collaborationTrainedModels` | list<[CollaborationTrainedModelSummary](shapes-1.md#collaborationtrainedmodelsummary)> | body |  | The trained models in the collaboration that you requested. |

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`ThrottlingException`](shapes-1.md#throttlingexception), [`ValidationException`](shapes-1.md#validationexception)

### `ListConfiguredAudienceModels`

- Returns a list of the configured audience models.
- HTTP: `GET /configured-audience-model` (success 200)
- CLI: `aws cleanroomsml list-configured-audience-models`
- boto3: `list_configured_audience_models` (client `cleanroomsml`)
- IAM actions: `cleanrooms-ml:ListConfiguredAudienceModels`
- Paginated: inputToken `nextToken`, outputToken `nextToken`, pageSize `maxResults`, items `configuredAudienceModels`
- Read-only

Request (`ListConfiguredAudienceModelsRequest`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `nextToken` | string | query `nextToken` | no | length 1..10240 | The token value retrieved from a previous call to access the next page of results. |
| `maxResults` | integer | query `maxResults` | no | range 1..100 | The maximum size of the results that is returned per call. |

Response (`ListConfiguredAudienceModelsResponse`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `nextToken` | string | body | length 1..10240 | The token value used to access the next page of results. |
| `configuredAudienceModels` | list<[ConfiguredAudienceModelSummary](shapes-1.md#configuredaudiencemodelsummary)> | body |  | The configured audience models. |

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`ThrottlingException`](shapes-1.md#throttlingexception), [`ValidationException`](shapes-1.md#validationexception)

### `ListConfiguredModelAlgorithmAssociations`

- Returns a list of configured model algorithm associations.
- HTTP: `GET /memberships/{membershipIdentifier}/configured-model-algorithm-associations` (success 200)
- CLI: `aws cleanroomsml list-configured-model-algorithm-associations`
- boto3: `list_configured_model_algorithm_associations` (client `cleanroomsml`)
- IAM actions: `cleanrooms-ml:ListConfiguredModelAlgorithmAssociations`
- Paginated: inputToken `nextToken`, outputToken `nextToken`, pageSize `maxResults`, items `configuredModelAlgorithmAssociations`
- Read-only

Request (`ListConfiguredModelAlgorithmAssociationsRequest`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `nextToken` | string | query `nextToken` | no | length 1..10240 | The token value retrieved from a previous call to access the next page of results. |
| `maxResults` | integer | query `maxResults` | no | range 1..100 | The maximum size of the results that is returned per call. |
| `membershipIdentifier` | string | uri | yes | length 36..36; pattern `^[0-9a-f]{8}-[0-9a-f]{4}-[0-9a-f]{4}-[0-9a-f]{4}-[0-9a-f]{12}$` | The membership ID of the member that created the configured model algorithm associations you are interested in. |

Response (`ListConfiguredModelAlgorithmAssociationsResponse`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `nextToken` | string | body | length 1..10240 | The token value used to access the next page of results. |
| `configuredModelAlgorithmAssociations` | list<[ConfiguredModelAlgorithmAssociationSummary](shapes-1.md#configuredmodelalgorithmassociationsummary)> | body |  | The list of configured model algorithm associations. |

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`ThrottlingException`](shapes-1.md#throttlingexception), [`ValidationException`](shapes-1.md#validationexception)

### `ListConfiguredModelAlgorithms`

- Returns a list of configured model algorithms.
- HTTP: `GET /configured-model-algorithms` (success 200)
- CLI: `aws cleanroomsml list-configured-model-algorithms`
- boto3: `list_configured_model_algorithms` (client `cleanroomsml`)
- IAM actions: `cleanrooms-ml:ListConfiguredModelAlgorithms`
- Paginated: inputToken `nextToken`, outputToken `nextToken`, pageSize `maxResults`, items `configuredModelAlgorithms`
- Read-only

Request (`ListConfiguredModelAlgorithmsRequest`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `nextToken` | string | query `nextToken` | no | length 1..10240 | The token value retrieved from a previous call to access the next page of results. |
| `maxResults` | integer | query `maxResults` | no | range 1..100 | The maximum size of the results that is returned per call. |

Response (`ListConfiguredModelAlgorithmsResponse`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `nextToken` | string | body | length 1..10240 | The token value used to access the next page of results. |
| `configuredModelAlgorithms` | list<[ConfiguredModelAlgorithmSummary](shapes-1.md#configuredmodelalgorithmsummary)> | body |  | The list of configured model algorithms. |

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`ThrottlingException`](shapes-1.md#throttlingexception), [`ValidationException`](shapes-1.md#validationexception)

### `ListMLInputChannels`

- Returns a list of ML input channels.
- HTTP: `GET /memberships/{membershipIdentifier}/ml-input-channels` (success 200)
- CLI: `aws cleanroomsml list-ml-input-channels`
- boto3: `list_ml_input_channels` (client `cleanroomsml`)
- IAM actions: `cleanrooms-ml:ListMLInputChannels`
- Paginated: inputToken `nextToken`, outputToken `nextToken`, pageSize `maxResults`, items `mlInputChannelsList`
- Read-only

Request (`ListMLInputChannelsRequest`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `nextToken` | string | query `nextToken` | no | length 1..10240 | The token value retrieved from a previous call to access the next page of results. |
| `maxResults` | integer | query `maxResults` | no | range 1..100 | The maximum number of ML input channels to return. |
| `membershipIdentifier` | string | uri | yes | length 36..36; pattern `^[0-9a-f]{8}-[0-9a-f]{4}-[0-9a-f]{4}-[0-9a-f]{4}-[0-9a-f]{12}$` | The membership ID of the membership that contains the ML input channels that you want to list. |

Response (`ListMLInputChannelsResponse`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `nextToken` | string | body | length 1..10240 | The token value used to access the next page of results. |
| `mlInputChannelsList` | list<[MLInputChannelSummary](shapes-1.md#mlinputchannelsummary)> | body |  | The list of ML input channels that you wanted. |

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`ThrottlingException`](shapes-1.md#throttlingexception), [`ValidationException`](shapes-1.md#validationexception)

### `ListTagsForResource`

- Returns a list of tags for a provided resource.
- HTTP: `GET /tags/{resourceArn}`
- CLI: `aws cleanroomsml list-tags-for-resource`
- boto3: `list_tags_for_resource` (client `cleanroomsml`)
- IAM actions: `cleanrooms-ml:ListTagsForResource`
- Read-only

Request (`ListTagsForResourceRequest`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `resourceArn` | string | uri | yes | length 20..2048; pattern `^arn:aws[-a-z]*:cleanrooms-ml:[-a-z0-9]+:[0-9]{12}:((membership/[0-9a-f]{8}-[0-9a-f]{4}-[0-9a-f]{4}-[0-9a-f]{4}-[0-9a-f]{12}/(configured-model-algorithm-association\|trained-model\|trained-model-inference-job\|ml-input-channel))\|training-dataset\|audience-model\|configured-audience-model\|audience-generation-job\|configured-model-algorithm)/[-a-zA-Z0-9_/.]+$` | The Amazon Resource Name (ARN) of the resource that you are interested in. |

Response (`ListTagsForResourceResponse`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `tags` | map<string, string> | body | length 0..200 | The tags that are associated with the resource. |

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`ResourceNotFoundException`](shapes-1.md#resourcenotfoundexception), [`ValidationException`](shapes-1.md#validationexception)

### `ListTrainedModelInferenceJobs`

- Returns a list of trained model inference jobs that match the request parameters.
- HTTP: `GET /memberships/{membershipIdentifier}/trained-model-inference-jobs` (success 200)
- CLI: `aws cleanroomsml list-trained-model-inference-jobs`
- boto3: `list_trained_model_inference_jobs` (client `cleanroomsml`)
- IAM actions: `cleanrooms-ml:ListTrainedModelInferenceJobs`
- Paginated: inputToken `nextToken`, outputToken `nextToken`, pageSize `maxResults`, items `trainedModelInferenceJobs`
- Read-only

Request (`ListTrainedModelInferenceJobsRequest`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `nextToken` | string | query `nextToken` | no | length 1..10240 | The token value retrieved from a previous call to access the next page of results. |
| `maxResults` | integer | query `maxResults` | no | range 1..100 | The maximum size of the results that is returned per call. |
| `membershipIdentifier` | string | uri | yes | length 36..36; pattern `^[0-9a-f]{8}-[0-9a-f]{4}-[0-9a-f]{4}-[0-9a-f]{4}-[0-9a-f]{12}$` | The membership |
| `trainedModelArn` | string | query `trainedModelArn` | no | length 20..2048; pattern `^arn:aws[-a-z]*:cleanrooms-ml:[-a-z0-9]+:[0-9]{12}:membership/[0-9a-f]{8}-[0-9a-f]{4}-[0-9a-f]{4}-[0-9a-f]{4}-[0-9a-f]{12}/trained-model/[-a-zA-Z0-9_/.]+$` | The Amazon Resource Name (ARN) of a trained model that was used to create the trained model inference jobs that you are interested in. |
| `trainedModelVersionIdentifier` | string | query `trainedModelVersionIdentifier` | no | length 36..36; pattern `^[0-9a-f]{8}-[0-9a-f]{4}-[0-9a-f]{4}-[0-9a-f]{4}-[0-9a-f]{12}$` | The version identifier of the trained model to filter inference jobs by. When specified, only inference jobs that used this specific version of the trained model are returned. |

Response (`ListTrainedModelInferenceJobsResponse`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `nextToken` | string | body | length 1..10240 | The token value used to access the next page of results. |
| `trainedModelInferenceJobs` | list<[TrainedModelInferenceJobSummary](shapes-1.md#trainedmodelinferencejobsummary)> | body |  | Returns the requested trained model inference jobs. |

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`ThrottlingException`](shapes-1.md#throttlingexception), [`ValidationException`](shapes-1.md#validationexception)

### `ListTrainedModelVersions`

- Returns a list of trained model versions for a specified trained model. This operation allows you to view all versions of a trained model, including information about their status and creation details. You can use this to track the evolution of your trained models and select specific versions for inference or further training.
- HTTP: `GET /memberships/{membershipIdentifier}/trained-models/{trainedModelArn}/versions` (success 200)
- CLI: `aws cleanroomsml list-trained-model-versions`
- boto3: `list_trained_model_versions` (client `cleanroomsml`)
- IAM actions: `cleanrooms-ml:ListTrainedModelVersions`
- Paginated: inputToken `nextToken`, outputToken `nextToken`, pageSize `maxResults`, items `trainedModels`
- Read-only

Request (`ListTrainedModelVersionsRequest`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `nextToken` | string | query `nextToken` | no | length 1..10240 | The pagination token from a previous `ListTrainedModelVersions` request. Use this token to retrieve the next page of results. |
| `maxResults` | integer | query `maxResults` | no | range 1..100 | The maximum number of trained model versions to return in a single page. The default value is 10, and the maximum value is 100. |
| `membershipIdentifier` | string | uri | yes | length 36..36; pattern `^[0-9a-f]{8}-[0-9a-f]{4}-[0-9a-f]{4}-[0-9a-f]{4}-[0-9a-f]{12}$` | The membership identifier for the collaboration that contains the trained model. |
| `trainedModelArn` | string | uri | yes | length 20..2048; pattern `^arn:aws[-a-z]*:cleanrooms-ml:[-a-z0-9]+:[0-9]{12}:membership/[0-9a-f]{8}-[0-9a-f]{4}-[0-9a-f]{4}-[0-9a-f]{4}-[0-9a-f]{12}/trained-model/[-a-zA-Z0-9_/.]+$` | The Amazon Resource Name (ARN) of the trained model for which to list versions. |
| `status` | [TrainedModelStatus](shapes-1.md#trainedmodelstatus) | query `status` | no |  | Filter the results to only include trained model versions with the specified status. Valid values include `CREATE_PENDING`, `CREATE_IN_PROGRESS`, `ACTIVE`, `CREATE_FAILED`, and others. |

Response (`ListTrainedModelVersionsResponse`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `nextToken` | string | body | length 1..10240 | The pagination token to use in a subsequent `ListTrainedModelVersions` request to retrieve the next page of results. This value is null when there are no more results to return. |
| `trainedModels` | list<[TrainedModelSummary](shapes-1.md#trainedmodelsummary)> | body |  | A list of trained model versions that match the specified criteria. Each entry contains summary information about a trained model version, including its version identifier, status, and creation details. |

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`ResourceNotFoundException`](shapes-1.md#resourcenotfoundexception), [`ThrottlingException`](shapes-1.md#throttlingexception), [`ValidationException`](shapes-1.md#validationexception)

### `ListTrainedModels`

- Returns a list of trained models.
- HTTP: `GET /memberships/{membershipIdentifier}/trained-models` (success 200)
- CLI: `aws cleanroomsml list-trained-models`
- boto3: `list_trained_models` (client `cleanroomsml`)
- IAM actions: `cleanrooms-ml:ListTrainedModels`
- Paginated: inputToken `nextToken`, outputToken `nextToken`, pageSize `maxResults`, items `trainedModels`
- Read-only

Request (`ListTrainedModelsRequest`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `nextToken` | string | query `nextToken` | no | length 1..10240 | The token value retrieved from a previous call to access the next page of results. |
| `maxResults` | integer | query `maxResults` | no | range 1..100 | The maximum size of the results that is returned per call. |
| `membershipIdentifier` | string | uri | yes | length 36..36; pattern `^[0-9a-f]{8}-[0-9a-f]{4}-[0-9a-f]{4}-[0-9a-f]{4}-[0-9a-f]{12}$` | The membership ID of the member that created the trained models you are interested in. |

Response (`ListTrainedModelsResponse`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `nextToken` | string | body | length 1..10240 | The token value used to access the next page of results. |
| `trainedModels` | list<[TrainedModelSummary](shapes-1.md#trainedmodelsummary)> | body |  | The list of trained models. |

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`ThrottlingException`](shapes-1.md#throttlingexception), [`ValidationException`](shapes-1.md#validationexception)

### `ListTrainingDatasets`

- Returns a list of training datasets.
- HTTP: `GET /training-dataset` (success 200)
- CLI: `aws cleanroomsml list-training-datasets`
- boto3: `list_training_datasets` (client `cleanroomsml`)
- IAM actions: `cleanrooms-ml:ListTrainingDatasets`
- Paginated: inputToken `nextToken`, outputToken `nextToken`, pageSize `maxResults`, items `trainingDatasets`
- Read-only

Request (`ListTrainingDatasetsRequest`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `nextToken` | string | query `nextToken` | no | length 1..10240 | The token value retrieved from a previous call to access the next page of results. |
| `maxResults` | integer | query `maxResults` | no | range 1..100 | The maximum size of the results that is returned per call. |

Response (`ListTrainingDatasetsResponse`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `nextToken` | string | body | length 1..10240 | The token value used to access the next page of results. |
| `trainingDatasets` | list<[TrainingDatasetSummary](shapes-1.md#trainingdatasetsummary)> | body |  | The training datasets that match the request. |

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`ThrottlingException`](shapes-1.md#throttlingexception), [`ValidationException`](shapes-1.md#validationexception)

### `PutConfiguredAudienceModelPolicy`

- Create or update the resource policy for a configured audience model.
- HTTP: `PUT /configured-audience-model/{configuredAudienceModelArn}/policy` (success 200)
- CLI: `aws cleanroomsml put-configured-audience-model-policy`
- boto3: `put_configured_audience_model_policy` (client `cleanroomsml`)
- IAM actions: `cleanrooms-ml:PutConfiguredAudienceModelPolicy`
- Idempotent

Request (`PutConfiguredAudienceModelPolicyRequest`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `configuredAudienceModelArn` | string | uri | yes | length 20..2048; pattern `^arn:aws[-a-z]*:cleanrooms-ml:[-a-z0-9]+:[0-9]{12}:configured-audience-model/[-a-zA-Z0-9_/.]+$` | The Amazon Resource Name (ARN) of the configured audience model that the resource policy will govern. |
| `configuredAudienceModelPolicy` | string | body | yes | length 1..20480 | The IAM resource policy. |
| `previousPolicyHash` | string | body | no | length 64..128; pattern `^[0-9a-f]+$` | A cryptographic hash of the contents of the policy used to prevent unexpected concurrent modification of the policy. |
| `policyExistenceCondition` | [PolicyExistenceCondition](shapes-1.md#policyexistencecondition) | body | no |  | Use this to prevent unexpected concurrent modification of the policy. |

Response (`PutConfiguredAudienceModelPolicyResponse`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `configuredAudienceModelPolicy` | string | body | length 1..20480 | The IAM resource policy. |
| `policyHash` | string | body | length 64..128; pattern `^[0-9a-f]+$` | A cryptographic hash of the contents of the policy used to prevent unexpected concurrent modification of the policy. |

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`ResourceNotFoundException`](shapes-1.md#resourcenotfoundexception), [`ThrottlingException`](shapes-1.md#throttlingexception), [`ValidationException`](shapes-1.md#validationexception)

## Notes

- Source: https://github.com/aws/api-models-aws/blob/5f67801665323ce243c208079783ed895324e99a/models/cleanroomsml/service/2023-09-06/cleanroomsml-2023-09-06.json (api-models-aws commit `5f67801665323ce243c208079783ed895324e99a`, 2026-11-30). Generated from the Smithy JSON AST; descriptions are the model's `smithy.api#documentation` converted from HTML (paragraphs and list items joined with `<br>`).
- Source: https://docs.aws.amazon.com/service-authorization/latest/reference/list_cleanroomsml.html (Service Authorization Reference, retrieved 2026-12-01 as the Markdown twin https://docs.aws.amazon.com/service-authorization/latest/reference/full.md; CC BY-SA 4.0). IAM actions are the "IAM action" entries of the operation in the section "API operations defined by ..."; "not listed" means the documentation does not map the operation.
- Source: https://github.com/boto/botocore/blob/ba3471b9469e977642d72aea8df476b4dd26b2d1/botocore/data/cleanroomsml/2023-09-06/service-2.json (botocore 1.44.15: tag object `5fcd9d76a0711fdd02f93b0a402971921fdc2d9d`, commit `ba3471b9469e977642d72aea8df476b4dd26b2d1`; Apache-2.0). boto3 method names are botocore's `xform_name(operation, "_")` for operations present in that file.
- Not published: none for this service. The Service Authorization Reference JSON is used only for a local cross-check (it states no license); it maps no operation that the documentation leaves unmapped.
- Source: https://docs.aws.amazon.com/cli/latest/reference/cleanroomsml/index.html (AWS CLI v2 command reference 2.42.7, retrieved 2026-12-01). CLI commands are shown only when the reference lists them.

## Related

- [README](README.md)
