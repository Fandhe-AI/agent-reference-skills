---
source: https://github.com/aws/api-models-aws/blob/5f67801665323ce243c208079783ed895324e99a/models/cleanroomsml/service/2023-09-06/cleanroomsml-2023-09-06.json
---

# AWS Clean Rooms ML operations (cleanroomsml) (part 2/2)

## Signature / Usage

Operations of `cleanroomsml` (sdkId `CleanRoomsML`, protocol `restJson1`), from the Smithy model. Nested types link to `shapes-N.md`.

Generated example (not in the official docs): the request line of `PutMLConfiguration`, built from the `smithy.api#http` trait; no values or body.

```http
PUT /memberships/{membershipIdentifier}/ml-configurations HTTP/1.1
```

## Options / Props

### `PutMLConfiguration`

- Assigns information about an ML configuration.
- HTTP: `PUT /memberships/{membershipIdentifier}/ml-configurations` (success 200)
- CLI: `aws cleanroomsml put-ml-configuration`
- boto3: `put_ml_configuration` (client `cleanroomsml`)
- IAM actions: `cleanrooms-ml:PutMLConfiguration`, `iam:PassRole`
- Idempotent

Request (`PutMLConfigurationRequest`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `membershipIdentifier` | string | uri | yes | length 36..36; pattern `^[0-9a-f]{8}-[0-9a-f]{4}-[0-9a-f]{4}-[0-9a-f]{4}-[0-9a-f]{12}$` | The membership ID of the member that is being configured. |
| `defaultOutputLocation` | [MLOutputConfiguration](shapes-1.md#mloutputconfiguration) | body | yes |  | The default Amazon S3 location where ML output is stored for the specified member. |

Response: none

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`ThrottlingException`](shapes-1.md#throttlingexception), [`ValidationException`](shapes-1.md#validationexception)

### `StartAudienceExportJob`

- Export an audience of a specified size after you have generated an audience.
- HTTP: `POST /audience-export-job` (success 200)
- CLI: `aws cleanroomsml start-audience-export-job`
- boto3: `start_audience_export_job` (client `cleanroomsml`)
- IAM actions: `cleanrooms-ml:StartAudienceExportJob`
- Idempotent

Request (`StartAudienceExportJobRequest`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `name` | string | body | yes | length 1..63; pattern `^(?!\s*$)[\u0020-\uD7FF\uE000-\uFFFD\uD800\uDBFF-\uDC00\uDFFF\t]*$` | The name of the audience export job. |
| `audienceGenerationJobArn` | string | body | yes | length 20..2048; pattern `^arn:aws[-a-z]*:cleanrooms-ml:[-a-z0-9]+:[0-9]{12}:audience-generation-job/[-a-zA-Z0-9_/.]+$` | The Amazon Resource Name (ARN) of the audience generation job that you want to export. |
| `audienceSize` | [AudienceSize](shapes-1.md#audiencesize) | body | yes |  |  |
| `description` | string | body | no | length ..255; pattern `^[\u0020-\uD7FF\uE000-\uFFFD\uD800\uDBFF-\uDC00\uDFFF\t\r\n]*$` | The description of the audience export job. |

Response: none

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`ConflictException`](shapes-1.md#conflictexception), [`ResourceNotFoundException`](shapes-1.md#resourcenotfoundexception), [`ServiceQuotaExceededException`](shapes-1.md#servicequotaexceededexception), [`ThrottlingException`](shapes-1.md#throttlingexception), [`ValidationException`](shapes-1.md#validationexception)

### `StartAudienceGenerationJob`

- Information necessary to start the audience generation job.
- HTTP: `POST /audience-generation-job` (success 200)
- CLI: `aws cleanroomsml start-audience-generation-job`
- boto3: `start_audience_generation_job` (client `cleanroomsml`)
- IAM actions: `cleanrooms-ml:StartAudienceGenerationJob`, `cleanrooms-ml:TagResource`, `iam:PassRole`
- Idempotent

Request (`StartAudienceGenerationJobRequest`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `name` | string | body | yes | length 1..63; pattern `^(?!\s*$)[\u0020-\uD7FF\uE000-\uFFFD\uD800\uDBFF-\uDC00\uDFFF\t]*$` | The name of the audience generation job. |
| `configuredAudienceModelArn` | string | body | yes | length 20..2048; pattern `^arn:aws[-a-z]*:cleanrooms-ml:[-a-z0-9]+:[0-9]{12}:configured-audience-model/[-a-zA-Z0-9_/.]+$` | The Amazon Resource Name (ARN) of the configured audience model that is used for this audience generation job. |
| `seedAudience` | [AudienceGenerationJobDataSource](shapes-2.md#audiencegenerationjobdatasource) | body | yes |  | The seed audience that is used to generate the audience. |
| `includeSeedInOutput` | boolean | body | no | model default `false` | Whether the seed audience is included in the audience generation output. |
| `collaborationId` | string | body | no | length 36..36; pattern `^[0-9a-f]{8}-[0-9a-f]{4}-[0-9a-f]{4}-[0-9a-f]{4}-[0-9a-f]{12}$` | The identifier of the collaboration that contains the audience generation job. |
| `description` | string | body | no | length ..255; pattern `^[\u0020-\uD7FF\uE000-\uFFFD\uD800\uDBFF-\uDC00\uDFFF\t\r\n]*$` | The description of the audience generation job. |
| `tags` | map<string, string> | body | no | length 0..200 | The optional metadata that you apply to the resource to help you categorize and organize them. Each tag consists of a key and an optional value, both of which you define.<br>The following basic restrictions apply to tags:<br>- Maximum number of tags per resource - 50.<br>- For each resource, each tag key must be unique, and each tag key can have only one value.<br>- Maximum key length - 128 Unicode characters in UTF-8.<br>- Maximum value length - 256 Unicode characters in UTF-8.<br>- If your tagging schema is used across multiple services and resources, remember that other services may have restrictions on allowed characters. Generally allowed characters are: letters, numbers, and spaces representable in UTF-8, and the following characters: + - = . \_ : / @.<br>- Tag keys and values are case sensitive.<br>- Do not use aws:, AWS:, or any upper or lowercase combination of such as a prefix for keys as it is reserved for AWS use. You cannot edit or delete tag keys with this prefix. Values can have this prefix. If a tag value has aws as its prefix but the key does not, then Clean Rooms ML considers it to be a user tag and will count against the limit of 50 tags. Tags with only the key prefix of aws do not count against your tags per resource limit. |

Response (`StartAudienceGenerationJobResponse`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `audienceGenerationJobArn` | string | body | length 20..2048; pattern `^arn:aws[-a-z]*:cleanrooms-ml:[-a-z0-9]+:[0-9]{12}:audience-generation-job/[-a-zA-Z0-9_/.]+$` | The Amazon Resource Name (ARN) of the audience generation job. |

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`ConflictException`](shapes-1.md#conflictexception), [`ResourceNotFoundException`](shapes-1.md#resourcenotfoundexception), [`ServiceQuotaExceededException`](shapes-1.md#servicequotaexceededexception), [`ThrottlingException`](shapes-1.md#throttlingexception), [`ValidationException`](shapes-1.md#validationexception)

### `StartTrainedModelExportJob`

- Provides the information necessary to start a trained model export job.
- HTTP: `POST /memberships/{membershipIdentifier}/trained-models/{trainedModelArn}/export-jobs` (success 200)
- CLI: `aws cleanroomsml start-trained-model-export-job`
- boto3: `start_trained_model_export_job` (client `cleanroomsml`)
- IAM actions: `cleanrooms-ml:StartTrainedModelExportJob`
- Idempotent

Request (`StartTrainedModelExportJobRequest`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `name` | string | body | yes | length 1..63; pattern `^(?!\s*$)[\u0020-\uD7FF\uE000-\uFFFD\uD800\uDBFF-\uDC00\uDFFF\t]*$` | The name of the trained model export job. |
| `trainedModelArn` | string | uri | yes | length 20..2048; pattern `^arn:aws[-a-z]*:cleanrooms-ml:[-a-z0-9]+:[0-9]{12}:membership/[0-9a-f]{8}-[0-9a-f]{4}-[0-9a-f]{4}-[0-9a-f]{4}-[0-9a-f]{12}/trained-model/[-a-zA-Z0-9_/.]+$` | The Amazon Resource Name (ARN) of the trained model that you want to export. |
| `trainedModelVersionIdentifier` | string | body | no | length 36..36; pattern `^[0-9a-f]{8}-[0-9a-f]{4}-[0-9a-f]{4}-[0-9a-f]{4}-[0-9a-f]{12}$` | The version identifier of the trained model to export. This specifies which version of the trained model should be exported to the specified destination. |
| `membershipIdentifier` | string | uri | yes | length 36..36; pattern `^[0-9a-f]{8}-[0-9a-f]{4}-[0-9a-f]{4}-[0-9a-f]{4}-[0-9a-f]{12}$` | The membership ID of the member that is receiving the exported trained model artifacts. |
| `outputConfiguration` | [TrainedModelExportOutputConfiguration](shapes-1.md#trainedmodelexportoutputconfiguration) | body | yes |  | The output configuration information for the trained model export job. |
| `description` | string | body | no | length ..255; pattern `^[\u0020-\uD7FF\uE000-\uFFFD\uD800\uDBFF-\uDC00\uDFFF\t\r\n]*$` | The description of the trained model export job. |

Response: none

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`ConflictException`](shapes-1.md#conflictexception), [`ResourceNotFoundException`](shapes-1.md#resourcenotfoundexception), [`ThrottlingException`](shapes-1.md#throttlingexception), [`ValidationException`](shapes-1.md#validationexception)

### `StartTrainedModelInferenceJob`

- Defines the information necessary to begin a trained model inference job.
- HTTP: `POST /memberships/{membershipIdentifier}/trained-model-inference-jobs` (success 200)
- CLI: `aws cleanroomsml start-trained-model-inference-job`
- boto3: `start_trained_model_inference_job` (client `cleanroomsml`)
- IAM actions: `cleanrooms-ml:StartTrainedModelInferenceJob`, `cleanrooms-ml:TagResource`
- Idempotent

Request (`StartTrainedModelInferenceJobRequest`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `membershipIdentifier` | string | uri | yes | length 36..36; pattern `^[0-9a-f]{8}-[0-9a-f]{4}-[0-9a-f]{4}-[0-9a-f]{4}-[0-9a-f]{12}$` | The membership ID of the membership that contains the trained model inference job. |
| `name` | string | body | yes | length 1..63; pattern `^(?!\s*$)[\u0020-\uD7FF\uE000-\uFFFD\uD800\uDBFF-\uDC00\uDFFF\t]*$` | The name of the trained model inference job. |
| `trainedModelArn` | string | body | yes | length 20..2048; pattern `^arn:aws[-a-z]*:cleanrooms-ml:[-a-z0-9]+:[0-9]{12}:membership/[0-9a-f]{8}-[0-9a-f]{4}-[0-9a-f]{4}-[0-9a-f]{4}-[0-9a-f]{12}/trained-model/[-a-zA-Z0-9_/.]+$` | The Amazon Resource Name (ARN) of the trained model that is used for this trained model inference job. |
| `trainedModelVersionIdentifier` | string | body | no | length 36..36; pattern `^[0-9a-f]{8}-[0-9a-f]{4}-[0-9a-f]{4}-[0-9a-f]{4}-[0-9a-f]{12}$` | The version identifier of the trained model to use for inference. This specifies which version of the trained model should be used to generate predictions on the input data. |
| `configuredModelAlgorithmAssociationArn` | string | body | no | length 20..2048; pattern `^arn:aws[-a-z]*:cleanrooms-ml:[-a-z0-9]+:[0-9]{12}:membership/[0-9a-f]{8}-[0-9a-f]{4}-[0-9a-f]{4}-[0-9a-f]{4}-[0-9a-f]{12}/configured-model-algorithm-association/[-a-zA-Z0-9_/.]+$` | The Amazon Resource Name (ARN) of the configured model algorithm association that is used for this trained model inference job. |
| `resourceConfig` | [InferenceResourceConfig](shapes-1.md#inferenceresourceconfig) | body | yes |  | Defines the resource configuration for the trained model inference job. |
| `outputConfiguration` | [InferenceOutputConfiguration](shapes-1.md#inferenceoutputconfiguration) | body | yes |  | Defines the output configuration information for the trained model inference job. |
| `dataSource` | [ModelInferenceDataSource](shapes-1.md#modelinferencedatasource) | body | yes |  | Defines the data source that is used for the trained model inference job. |
| `description` | string | body | no | length ..255; pattern `^[\u0020-\uD7FF\uE000-\uFFFD\uD800\uDBFF-\uDC00\uDFFF\t\r\n]*$` | The description of the trained model inference job. |
| `containerExecutionParameters` | [InferenceContainerExecutionParameters](shapes-1.md#inferencecontainerexecutionparameters) | body | no |  | The execution parameters for the container. |
| `environment` | map<string, string> | body | no | length 0..16 | The environment variables to set in the Docker container. |
| `kmsKeyArn` | string | body | no | length 20..2048; pattern `^arn:aws[-a-z]*:kms:[-a-z0-9]+:[0-9]{12}:key/.+$` | The Amazon Resource Name (ARN) of the KMS key. This key is used to encrypt and decrypt customer-owned data in the ML inference job and associated data. |
| `tags` | map<string, string> | body | no | length 0..200 | The optional metadata that you apply to the resource to help you categorize and organize them. Each tag consists of a key and an optional value, both of which you define.<br>The following basic restrictions apply to tags:<br>- Maximum number of tags per resource - 50.<br>- For each resource, each tag key must be unique, and each tag key can have only one value.<br>- Maximum key length - 128 Unicode characters in UTF-8.<br>- Maximum value length - 256 Unicode characters in UTF-8.<br>- If your tagging schema is used across multiple services and resources, remember that other services may have restrictions on allowed characters. Generally allowed characters are: letters, numbers, and spaces representable in UTF-8, and the following characters: + - = . \_ : / @.<br>- Tag keys and values are case sensitive.<br>- Do not use aws:, AWS:, or any upper or lowercase combination of such as a prefix for keys as it is reserved for AWS use. You cannot edit or delete tag keys with this prefix. Values can have this prefix. If a tag value has aws as its prefix but the key does not, then Clean Rooms ML considers it to be a user tag and will count against the limit of 50 tags. Tags with only the key prefix of aws do not count against your tags per resource limit. |
| `mlModelInferencePayerAccountId` | string | body | no | length 12..12; pattern `^[0-9]{12}$` | The account ID of the member that is responsible for paying for model inference costs. |

Response (`StartTrainedModelInferenceJobResponse`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `trainedModelInferenceJobArn` | string | body | length 20..2048; pattern `^arn:aws[-a-z]*:cleanrooms-ml:[-a-z0-9]+:[0-9]{12}:membership/[0-9a-f]{8}-[0-9a-f]{4}-[0-9a-f]{4}-[0-9a-f]{4}-[0-9a-f]{12}/trained-model-inference-job/[-a-zA-Z0-9_/.]+$` | The Amazon Resource Name (ARN) of the trained model inference job. |

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`ConflictException`](shapes-1.md#conflictexception), [`ResourceNotFoundException`](shapes-1.md#resourcenotfoundexception), [`ServiceQuotaExceededException`](shapes-1.md#servicequotaexceededexception), [`ThrottlingException`](shapes-1.md#throttlingexception), [`ValidationException`](shapes-1.md#validationexception)

### `TagResource`

- Adds metadata tags to a specified resource.
- HTTP: `POST /tags/{resourceArn}`
- CLI: `aws cleanroomsml tag-resource`
- boto3: `tag_resource` (client `cleanroomsml`)
- IAM actions: `cleanrooms-ml:TagResource`

Request (`TagResourceRequest`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `resourceArn` | string | uri | yes | length 20..2048; pattern `^arn:aws[-a-z]*:cleanrooms-ml:[-a-z0-9]+:[0-9]{12}:((membership/[0-9a-f]{8}-[0-9a-f]{4}-[0-9a-f]{4}-[0-9a-f]{4}-[0-9a-f]{12}/(configured-model-algorithm-association\|trained-model\|trained-model-inference-job\|ml-input-channel))\|training-dataset\|audience-model\|configured-audience-model\|audience-generation-job\|configured-model-algorithm)/[-a-zA-Z0-9_/.]+$` | The Amazon Resource Name (ARN) of the resource that you want to assign tags. |
| `tags` | map<string, string> | body | yes | length 0..200 | The optional metadata that you apply to the resource to help you categorize and organize them. Each tag consists of a key and an optional value, both of which you define.<br>The following basic restrictions apply to tags:<br>- Maximum number of tags per resource - 50.<br>- For each resource, each tag key must be unique, and each tag key can have only one value.<br>- Maximum key length - 128 Unicode characters in UTF-8.<br>- Maximum value length - 256 Unicode characters in UTF-8.<br>- If your tagging schema is used across multiple services and resources, remember that other services may have restrictions on allowed characters. Generally allowed characters are: letters, numbers, and spaces representable in UTF-8, and the following characters: + - = . \_ : / @.<br>- Tag keys and values are case sensitive.<br>- Do not use aws:, AWS:, or any upper or lowercase combination of such as a prefix for keys as it is reserved for AWS use. You cannot edit or delete tag keys with this prefix. Values can have this prefix. If a tag value has aws as its prefix but the key does not, then Clean Rooms considers it to be a user tag and will count against the limit of 50 tags. Tags with only the key prefix of aws do not count against your tags per resource limit. |

Response (`TagResourceResponse`):

(no members)

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`ResourceNotFoundException`](shapes-1.md#resourcenotfoundexception), [`ValidationException`](shapes-1.md#validationexception)

### `UntagResource`

- Removes metadata tags from a specified resource.
- HTTP: `DELETE /tags/{resourceArn}`
- CLI: `aws cleanroomsml untag-resource`
- boto3: `untag_resource` (client `cleanroomsml`)
- IAM actions: `cleanrooms-ml:UnTagResource`
- Idempotent

Request (`UntagResourceRequest`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `resourceArn` | string | uri | yes | length 20..2048; pattern `^arn:aws[-a-z]*:cleanrooms-ml:[-a-z0-9]+:[0-9]{12}:((membership/[0-9a-f]{8}-[0-9a-f]{4}-[0-9a-f]{4}-[0-9a-f]{4}-[0-9a-f]{12}/(configured-model-algorithm-association\|trained-model\|trained-model-inference-job\|ml-input-channel))\|training-dataset\|audience-model\|configured-audience-model\|audience-generation-job\|configured-model-algorithm)/[-a-zA-Z0-9_/.]+$` | The Amazon Resource Name (ARN) of the resource that you want to remove tags from. |
| `tagKeys` | list<string> | query `tagKeys` | yes | length 0..200 | The key values of tags that you want to remove. |

Response (`UntagResourceResponse`):

(no members)

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`ResourceNotFoundException`](shapes-1.md#resourcenotfoundexception), [`ValidationException`](shapes-1.md#validationexception)

### `UpdateConfiguredAudienceModel`

- Provides the information necessary to update a configured audience model. Updates that impact audience generation jobs take effect when a new job starts, but do not impact currently running jobs.
- HTTP: `PATCH /configured-audience-model/{configuredAudienceModelArn}` (success 200)
- CLI: `aws cleanroomsml update-configured-audience-model`
- boto3: `update_configured_audience_model` (client `cleanroomsml`)
- IAM actions: `cleanrooms-ml:UpdateConfiguredAudienceModel`, `iam:PassRole`
- Idempotent

Request (`UpdateConfiguredAudienceModelRequest`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `configuredAudienceModelArn` | string | uri | yes | length 20..2048; pattern `^arn:aws[-a-z]*:cleanrooms-ml:[-a-z0-9]+:[0-9]{12}:configured-audience-model/[-a-zA-Z0-9_/.]+$` | The Amazon Resource Name (ARN) of the configured audience model that you want to update. |
| `outputConfig` | [ConfiguredAudienceModelOutputConfig](shapes-1.md#configuredaudiencemodeloutputconfig) | body | no |  | The new output configuration. |
| `audienceModelArn` | string | body | no | length 20..2048; pattern `^arn:aws[-a-z]*:cleanrooms-ml:[-a-z0-9]+:[0-9]{12}:audience-model/[-a-zA-Z0-9_/.]+$` | The Amazon Resource Name (ARN) of the new audience model that you want to use. |
| `sharedAudienceMetrics` | list<[SharedAudienceMetrics](shapes-1.md#sharedaudiencemetrics)> | body | no | length 1..1 | The new value for whether to share audience metrics. |
| `minMatchingSeedSize` | integer | body | no | range 25..500000 | The minimum number of users from the seed audience that must match with users in the training data of the audience model. |
| `audienceSizeConfig` | [AudienceSizeConfig](shapes-1.md#audiencesizeconfig) | body | no |  | The new audience size configuration. |
| `description` | string | body | no | length ..255; pattern `^[\u0020-\uD7FF\uE000-\uFFFD\uD800\uDBFF-\uDC00\uDFFF\t\r\n]*$` | The new description of the configured audience model. |

Response (`UpdateConfiguredAudienceModelResponse`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `configuredAudienceModelArn` | string | body | length 20..2048; pattern `^arn:aws[-a-z]*:cleanrooms-ml:[-a-z0-9]+:[0-9]{12}:configured-audience-model/[-a-zA-Z0-9_/.]+$` | The Amazon Resource Name (ARN) of the configured audience model that was updated. |

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`ConflictException`](shapes-1.md#conflictexception), [`ResourceNotFoundException`](shapes-1.md#resourcenotfoundexception), [`ThrottlingException`](shapes-1.md#throttlingexception), [`ValidationException`](shapes-1.md#validationexception)

## Notes

- Source: https://github.com/aws/api-models-aws/blob/5f67801665323ce243c208079783ed895324e99a/models/cleanroomsml/service/2023-09-06/cleanroomsml-2023-09-06.json (api-models-aws commit `5f67801665323ce243c208079783ed895324e99a`, 2026-11-30). Generated from the Smithy JSON AST; descriptions are the model's `smithy.api#documentation` converted from HTML (paragraphs and list items joined with `<br>`).
- Source: https://docs.aws.amazon.com/service-authorization/latest/reference/list_cleanroomsml.html (Service Authorization Reference, retrieved 2026-12-01 as the Markdown twin https://docs.aws.amazon.com/service-authorization/latest/reference/full.md; CC BY-SA 4.0). IAM actions are the "IAM action" entries of the operation in the section "API operations defined by ..."; "not listed" means the documentation does not map the operation.
- Source: https://github.com/boto/botocore/blob/ba3471b9469e977642d72aea8df476b4dd26b2d1/botocore/data/cleanroomsml/2023-09-06/service-2.json (botocore 1.44.15: tag object `5fcd9d76a0711fdd02f93b0a402971921fdc2d9d`, commit `ba3471b9469e977642d72aea8df476b4dd26b2d1`; Apache-2.0). boto3 method names are botocore's `xform_name(operation, "_")` for operations present in that file.
- Not published: none for this service. The Service Authorization Reference JSON is used only for a local cross-check (it states no license); it maps no operation that the documentation leaves unmapped.
- Source: https://docs.aws.amazon.com/cli/latest/reference/cleanroomsml/index.html (AWS CLI v2 command reference 2.42.7, retrieved 2026-12-01). CLI commands are shown only when the reference lists them.

## Related

- [README](README.md)
