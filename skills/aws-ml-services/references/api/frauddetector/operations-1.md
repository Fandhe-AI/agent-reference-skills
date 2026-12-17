---
source: https://github.com/aws/api-models-aws/blob/5f67801665323ce243c208079783ed895324e99a/models/frauddetector/service/2019-11-15/frauddetector-2019-11-15.json
---

# Amazon Fraud Detector operations (frauddetector) (part 1/2)

## Signature / Usage

Operations of `frauddetector` (sdkId `FraudDetector`, protocol `awsJson1_1`), from the Smithy model. Nested types link to `shapes-N.md`.

Generated example (not in the official docs): the request line of `BatchCreateVariable`, built from the `awsJson1_1` protocol (`X-Amz-Target: <service>.<operation>`); no values or body.

```http
POST / HTTP/1.1
X-Amz-Target: AWSHawksNestServiceFacade.BatchCreateVariable
```

## Options / Props

### `BatchCreateVariable`

- Creates a batch of variables.
- HTTP: `POST /` with `X-Amz-Target: AWSHawksNestServiceFacade.BatchCreateVariable`
- CLI: `aws frauddetector batch-create-variable`
- boto3: `batch_create_variable` (client `frauddetector`)
- IAM actions: `frauddetector:BatchCreateVariable`, `frauddetector:TagResource`

Request (`BatchCreateVariableRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `variableEntries` | list<[VariableEntry](shapes-1.md#variableentry)> | yes | length 1..25 | The list of variables for the batch create variable request. |
| `tags` | list<[Tag](shapes-1.md#tag)> | no | length 0..200 | A collection of key and value pairs. |

Response (`BatchCreateVariableResult`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `errors` | list<[BatchCreateVariableError](shapes-1.md#batchcreatevariableerror)> |  | Provides the errors for the `BatchCreateVariable` request. |

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`InternalServerException`](shapes-1.md#internalserverexception), [`ThrottlingException`](shapes-1.md#throttlingexception), [`ValidationException`](shapes-1.md#validationexception)

### `BatchGetVariable`

- Gets a batch of variables.
- HTTP: `POST /` with `X-Amz-Target: AWSHawksNestServiceFacade.BatchGetVariable`
- CLI: `aws frauddetector batch-get-variable`
- boto3: `batch_get_variable` (client `frauddetector`)
- IAM actions: `frauddetector:BatchGetVariable`

Request (`BatchGetVariableRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `names` | list<string> | yes | length 1..100 | The list of variable names to get. |

Response (`BatchGetVariableResult`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `variables` | list<[Variable](shapes-1.md#variable)> |  | The returned variables. |
| `errors` | list<[BatchGetVariableError](shapes-1.md#batchgetvariableerror)> |  | The errors from the request. |

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`InternalServerException`](shapes-1.md#internalserverexception), [`ThrottlingException`](shapes-1.md#throttlingexception), [`ValidationException`](shapes-1.md#validationexception)

### `CancelBatchImportJob`

- Cancels an in-progress batch import job.
- HTTP: `POST /` with `X-Amz-Target: AWSHawksNestServiceFacade.CancelBatchImportJob`
- CLI: `aws frauddetector cancel-batch-import-job`
- boto3: `cancel_batch_import_job` (client `frauddetector`)
- IAM actions: `frauddetector:CancelBatchImportJob`

Request (`CancelBatchImportJobRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `jobId` | string | yes | length 1..64; pattern `^[0-9a-z_-]+$` | The ID of an in-progress batch import job to cancel.<br>Amazon Fraud Detector will throw an error if the batch import job is in `FAILED`, `CANCELED`, or `COMPLETED` state. |

Response (`CancelBatchImportJobResult`):

(no members)

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`InternalServerException`](shapes-1.md#internalserverexception), [`ResourceNotFoundException`](shapes-1.md#resourcenotfoundexception), [`ThrottlingException`](shapes-1.md#throttlingexception), [`ValidationException`](shapes-1.md#validationexception)

### `CancelBatchPredictionJob`

- Cancels the specified batch prediction job.
- HTTP: `POST /` with `X-Amz-Target: AWSHawksNestServiceFacade.CancelBatchPredictionJob`
- CLI: `aws frauddetector cancel-batch-prediction-job`
- boto3: `cancel_batch_prediction_job` (client `frauddetector`)
- IAM actions: `frauddetector:CancelBatchPredictionJob`

Request (`CancelBatchPredictionJobRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `jobId` | string | yes | length 1..64; pattern `^[0-9a-z_-]+$` | The ID of the batch prediction job to cancel. |

Response (`CancelBatchPredictionJobResult`):

(no members)

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`InternalServerException`](shapes-1.md#internalserverexception), [`ResourceNotFoundException`](shapes-1.md#resourcenotfoundexception), [`ThrottlingException`](shapes-1.md#throttlingexception), [`ValidationException`](shapes-1.md#validationexception)

### `CreateBatchImportJob`

- Creates a batch import job.
- HTTP: `POST /` with `X-Amz-Target: AWSHawksNestServiceFacade.CreateBatchImportJob`
- CLI: `aws frauddetector create-batch-import-job`
- boto3: `create_batch_import_job` (client `frauddetector`)
- IAM actions: `frauddetector:CreateBatchImportJob`, `frauddetector:TagResource`, `iam:PassRole`

Request (`CreateBatchImportJobRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `jobId` | string | yes | length 1..64; pattern `^[0-9a-z_-]+$` | The ID of the batch import job. The ID cannot be of a past job, unless the job exists in `CREATE_FAILED` state. |
| `inputPath` | string | yes | length 1..512; pattern `^s3:\/\/(.+)$` | The URI that points to the Amazon S3 location of your data file. |
| `outputPath` | string | yes | length 1..512; pattern `^s3:\/\/(.+)$` | The URI that points to the Amazon S3 location for storing your results. |
| `eventTypeName` | string | yes | length 1..64; pattern `^[0-9a-z_-]+$` | The name of the event type. |
| `iamRoleArn` | string | yes | length 1..256; pattern `^arn\:aws[a-z-]{0,15}\:iam\:\:[0-9]{12}\:role\/[^\s]{2,64}$` | The ARN of the IAM role created for Amazon S3 bucket that holds your data file.<br>The IAM role must have read permissions to your input S3 bucket and write permissions to your output S3 bucket. For more information about bucket permissions, see [User policy examples](https://docs.aws.amazon.com/AmazonS3/latest/userguide/example-policies-s3.html) in the Amazon S3 User Guide. |
| `tags` | list<[Tag](shapes-1.md#tag)> | no | length 0..200 | A collection of key-value pairs associated with this request. |

Response (`CreateBatchImportJobResult`):

(no members)

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`InternalServerException`](shapes-1.md#internalserverexception), [`ResourceNotFoundException`](shapes-1.md#resourcenotfoundexception), [`ThrottlingException`](shapes-1.md#throttlingexception), [`ValidationException`](shapes-1.md#validationexception)

### `CreateBatchPredictionJob`

- Creates a batch prediction job.
- HTTP: `POST /` with `X-Amz-Target: AWSHawksNestServiceFacade.CreateBatchPredictionJob`
- CLI: `aws frauddetector create-batch-prediction-job`
- boto3: `create_batch_prediction_job` (client `frauddetector`)
- IAM actions: `frauddetector:CreateBatchPredictionJob`, `frauddetector:TagResource`, `iam:PassRole`

Request (`CreateBatchPredictionJobRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `jobId` | string | yes | length 1..64; pattern `^[0-9a-z_-]+$` | The ID of the batch prediction job. |
| `inputPath` | string | yes | length 1..512; pattern `^s3:\/\/(.+)$` | The Amazon S3 location of your training file. |
| `outputPath` | string | yes | length 1..512; pattern `^s3:\/\/(.+)$` | The Amazon S3 location of your output file. |
| `eventTypeName` | string | yes | length 1..64; pattern `^[0-9a-z_-]+$` | The name of the event type. |
| `detectorName` | string | yes | length 1..64; pattern `^[0-9a-z_-]+$` | The name of the detector. |
| `detectorVersion` | string | no | length 1..5; pattern `^([1-9][0-9]*)$` | The detector version. |
| `iamRoleArn` | string | yes | length 1..256; pattern `^arn\:aws[a-z-]{0,15}\:iam\:\:[0-9]{12}\:role\/[^\s]{2,64}$` | The ARN of the IAM role to use for this job request.<br>The IAM Role must have read permissions to your input S3 bucket and write permissions to your output S3 bucket. For more information about bucket permissions, see [User policy examples](https://docs.aws.amazon.com/AmazonS3/latest/userguide/example-policies-s3.html) in the Amazon S3 User Guide. |
| `tags` | list<[Tag](shapes-1.md#tag)> | no | length 0..200 | A collection of key and value pairs. |

Response (`CreateBatchPredictionJobResult`):

(no members)

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`InternalServerException`](shapes-1.md#internalserverexception), [`ResourceNotFoundException`](shapes-1.md#resourcenotfoundexception), [`ThrottlingException`](shapes-1.md#throttlingexception), [`ValidationException`](shapes-1.md#validationexception)

### `CreateDetectorVersion`

- Creates a detector version. The detector version starts in a `DRAFT` status.
- HTTP: `POST /` with `X-Amz-Target: AWSHawksNestServiceFacade.CreateDetectorVersion`
- CLI: `aws frauddetector create-detector-version`
- boto3: `create_detector_version` (client `frauddetector`)
- IAM actions: `frauddetector:CreateDetectorVersion`, `frauddetector:TagResource`

Request (`CreateDetectorVersionRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `detectorId` | string | yes | length 1..64; pattern `^[0-9a-z_-]+$` | The ID of the detector under which you want to create a new version. |
| `description` | string | no | length 1..128 | The description of the detector version. |
| `externalModelEndpoints` | list<string> | no |  | The Amazon Sagemaker model endpoints to include in the detector version. |
| `rules` | list<[Rule](shapes-1.md#rule)> | yes |  | The rules to include in the detector version. |
| `modelVersions` | list<[ModelVersion](shapes-1.md#modelversion)> | no |  | The model versions to include in the detector version. |
| `ruleExecutionMode` | [RuleExecutionMode](shapes-1.md#ruleexecutionmode) | no |  | The rule execution mode for the rules included in the detector version.<br>You can define and edit the rule mode at the detector version level, when it is in draft status.<br>If you specify `FIRST_MATCHED`, Amazon Fraud Detector evaluates rules sequentially, first to last, stopping at the first matched rule. Amazon Fraud dectector then provides the outcomes for that single rule.<br>If you specifiy `ALL_MATCHED`, Amazon Fraud Detector evaluates all rules and returns the outcomes for all matched rules.<br>The default behavior is `FIRST_MATCHED`. |
| `tags` | list<[Tag](shapes-1.md#tag)> | no | length 0..200 | A collection of key and value pairs. |

Response (`CreateDetectorVersionResult`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `detectorId` | string | length 1..64; pattern `^[0-9a-z_-]+$` | The ID for the created version's parent detector. |
| `detectorVersionId` | string | length 1..5; pattern `^([1-9][0-9]*)$` | The ID for the created detector. |
| `status` | [DetectorVersionStatus](shapes-1.md#detectorversionstatus) |  | The status of the detector version. |

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`InternalServerException`](shapes-1.md#internalserverexception), [`ResourceNotFoundException`](shapes-1.md#resourcenotfoundexception), [`ThrottlingException`](shapes-1.md#throttlingexception), [`ValidationException`](shapes-1.md#validationexception)

### `CreateList`

- Creates a list.<br>List is a set of input data for a variable in your event dataset. You use the input data in a rule that's associated with your detector. For more information, see [Lists](https://docs.aws.amazon.com/frauddetector/latest/ug/lists.html).
- HTTP: `POST /` with `X-Amz-Target: AWSHawksNestServiceFacade.CreateList`
- CLI: `aws frauddetector create-list`
- boto3: `create_list` (client `frauddetector`)
- IAM actions: `frauddetector:CreateList`, `frauddetector:TagResource`

Request (`CreateListRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `name` | string | yes | length 1..64; pattern `^[0-9a-z_]+$` | The name of the list. |
| `elements` | list<string> | no | length 0..100000 | The names of the elements, if providing. You can also create an empty list and add elements later using the [UpdateList](https://docs.aws.amazon.com/frauddetector/latest/api/API_Updatelist.html) API. |
| `variableType` | string | no | length 1..64; pattern `^[A-Z_]{1,64}$` | The variable type of the list. You can only assign the variable type with String data type. For more information, see [Variable types](https://docs.aws.amazon.com/frauddetector/latest/ug/create-a-variable.html#variable-types). |
| `description` | string | no | length 1..128 | The description of the list. |
| `tags` | list<[Tag](shapes-1.md#tag)> | no | length 0..200 | A collection of the key and value pairs. |

Response (`CreateListResult`):

(no members)

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`InternalServerException`](shapes-1.md#internalserverexception), [`ThrottlingException`](shapes-1.md#throttlingexception), [`ValidationException`](shapes-1.md#validationexception)

### `CreateModel`

- Creates a model using the specified model type.
- HTTP: `POST /` with `X-Amz-Target: AWSHawksNestServiceFacade.CreateModel`
- CLI: `aws frauddetector create-model`
- boto3: `create_model` (client `frauddetector`)
- IAM actions: `frauddetector:CreateModel`, `frauddetector:TagResource`

Request (`CreateModelRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `modelId` | string | yes | length 1..64; pattern `^[0-9a-z_]+$` | The model ID. |
| `modelType` | [ModelTypeEnum](shapes-1.md#modeltypeenum) | yes |  | The model type. |
| `description` | string | no | length 1..128 | The model description. |
| `eventTypeName` | string | yes |  | The name of the event type. |
| `tags` | list<[Tag](shapes-1.md#tag)> | no | length 0..200 | A collection of key and value pairs. |

Response (`CreateModelResult`):

(no members)

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`InternalServerException`](shapes-1.md#internalserverexception), [`ThrottlingException`](shapes-1.md#throttlingexception), [`ValidationException`](shapes-1.md#validationexception)

### `CreateModelVersion`

- Creates a version of the model using the specified model type and model id.
- HTTP: `POST /` with `X-Amz-Target: AWSHawksNestServiceFacade.CreateModelVersion`
- CLI: `aws frauddetector create-model-version`
- boto3: `create_model_version` (client `frauddetector`)
- IAM actions: `frauddetector:CreateModelVersion`, `frauddetector:TagResource`, `iam:PassRole`

Request (`CreateModelVersionRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `modelId` | string | yes | length 1..64; pattern `^[0-9a-z_]+$` | The model ID. |
| `modelType` | [ModelTypeEnum](shapes-1.md#modeltypeenum) | yes |  | The model type. |
| `trainingDataSource` | [TrainingDataSourceEnum](shapes-1.md#trainingdatasourceenum) | yes |  | The training data source location in Amazon S3. |
| `trainingDataSchema` | [TrainingDataSchema](shapes-1.md#trainingdataschema) | yes |  | The training data schema. |
| `externalEventsDetail` | [ExternalEventsDetail](shapes-1.md#externaleventsdetail) | no |  | Details of the external events data used for model version training. Required if `trainingDataSource` is `EXTERNAL_EVENTS`. |
| `ingestedEventsDetail` | [IngestedEventsDetail](shapes-1.md#ingestedeventsdetail) | no |  | Details of the ingested events data used for model version training. Required if `trainingDataSource` is `INGESTED_EVENTS`. |
| `tags` | list<[Tag](shapes-1.md#tag)> | no | length 0..200 | A collection of key and value pairs. |

Response (`CreateModelVersionResult`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `modelId` | string | length 1..64; pattern `^[0-9a-z_]+$` | The model ID. |
| `modelType` | [ModelTypeEnum](shapes-1.md#modeltypeenum) |  | The model type. |
| `modelVersionNumber` | string | length 3..7; pattern `^[1-9][0-9]{0,3}\.[0-9]{1,2}$` | The model version number of the model version created. |
| `status` | string |  | The model version status. |

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`InternalServerException`](shapes-1.md#internalserverexception), [`ResourceNotFoundException`](shapes-1.md#resourcenotfoundexception), [`ThrottlingException`](shapes-1.md#throttlingexception), [`ValidationException`](shapes-1.md#validationexception)

### `CreateRule`

- Creates a rule for use with the specified detector.
- HTTP: `POST /` with `X-Amz-Target: AWSHawksNestServiceFacade.CreateRule`
- CLI: `aws frauddetector create-rule`
- boto3: `create_rule` (client `frauddetector`)
- IAM actions: `frauddetector:CreateRule`, `frauddetector:TagResource`

Request (`CreateRuleRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `ruleId` | string | yes | length 1..64; pattern `^[0-9a-z_-]+$` | The rule ID. |
| `detectorId` | string | yes | length 1..64; pattern `^[0-9a-z_-]+$` | The detector ID for the rule's parent detector. |
| `description` | string | no | length 1..128 | The rule description. |
| `expression` | string | yes | length 1..4096; sensitive | The rule expression. |
| `language` | [Language](shapes-1.md#language) | yes |  | The language of the rule. |
| `outcomes` | list<string> | yes | length 1.. | The outcome or outcomes returned when the rule expression matches. |
| `tags` | list<[Tag](shapes-1.md#tag)> | no | length 0..200 | A collection of key and value pairs. |

Response (`CreateRuleResult`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `rule` | [Rule](shapes-1.md#rule) |  | The created rule. |

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`InternalServerException`](shapes-1.md#internalserverexception), [`ThrottlingException`](shapes-1.md#throttlingexception), [`ValidationException`](shapes-1.md#validationexception)

### `CreateVariable`

- Creates a variable.
- HTTP: `POST /` with `X-Amz-Target: AWSHawksNestServiceFacade.CreateVariable`
- CLI: `aws frauddetector create-variable`
- boto3: `create_variable` (client `frauddetector`)
- IAM actions: `frauddetector:CreateVariable`, `frauddetector:TagResource`

Request (`CreateVariableRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `name` | string | yes |  | The name of the variable. |
| `dataType` | [DataType](shapes-1.md#datatype) | yes |  | The data type of the variable. |
| `dataSource` | [DataSource](shapes-1.md#datasource) | yes |  | The source of the data. |
| `defaultValue` | string | yes |  | The default value for the variable when no value is received. |
| `description` | string | no |  | The description. |
| `variableType` | string | no |  | The variable type. For more information see [Variable types](https://docs.aws.amazon.com/frauddetector/latest/ug/create-a-variable.html#variable-types).<br>Valid Values: `AUTH_CODE \| AVS \| BILLING_ADDRESS_L1 \| BILLING_ADDRESS_L2 \| BILLING_CITY \| BILLING_COUNTRY \| BILLING_NAME \| BILLING_PHONE \| BILLING_STATE \| BILLING_ZIP \| CARD_BIN \| CATEGORICAL \| CURRENCY_CODE \| EMAIL_ADDRESS \| FINGERPRINT \| FRAUD_LABEL \| FREE_FORM_TEXT \| IP_ADDRESS \| NUMERIC \| ORDER_ID \| PAYMENT_TYPE \| PHONE_NUMBER \| PRICE \| PRODUCT_CATEGORY \| SHIPPING_ADDRESS_L1 \| SHIPPING_ADDRESS_L2 \| SHIPPING_CITY \| SHIPPING_COUNTRY \| SHIPPING_NAME \| SHIPPING_PHONE \| SHIPPING_STATE \| SHIPPING_ZIP \| USERAGENT` |
| `tags` | list<[Tag](shapes-1.md#tag)> | no | length 0..200 | A collection of key and value pairs. |

Response (`CreateVariableResult`):

(no members)

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`InternalServerException`](shapes-1.md#internalserverexception), [`ThrottlingException`](shapes-1.md#throttlingexception), [`ValidationException`](shapes-1.md#validationexception)

### `DeleteBatchImportJob`

- Deletes the specified batch import job ID record. This action does not delete the data that was batch imported.
- HTTP: `POST /` with `X-Amz-Target: AWSHawksNestServiceFacade.DeleteBatchImportJob`
- CLI: `aws frauddetector delete-batch-import-job`
- boto3: `delete_batch_import_job` (client `frauddetector`)
- IAM actions: `frauddetector:DeleteBatchImportJob`

Request (`DeleteBatchImportJobRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `jobId` | string | yes | length 1..64; pattern `^[0-9a-z_-]+$` | The ID of the batch import job to delete. |

Response (`DeleteBatchImportJobResult`):

(no members)

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`InternalServerException`](shapes-1.md#internalserverexception), [`ThrottlingException`](shapes-1.md#throttlingexception), [`ValidationException`](shapes-1.md#validationexception)

### `DeleteBatchPredictionJob`

- Deletes a batch prediction job.
- HTTP: `POST /` with `X-Amz-Target: AWSHawksNestServiceFacade.DeleteBatchPredictionJob`
- CLI: `aws frauddetector delete-batch-prediction-job`
- boto3: `delete_batch_prediction_job` (client `frauddetector`)
- IAM actions: `frauddetector:DeleteBatchPredictionJob`

Request (`DeleteBatchPredictionJobRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `jobId` | string | yes | length 1..64; pattern `^[0-9a-z_-]+$` | The ID of the batch prediction job to delete. |

Response (`DeleteBatchPredictionJobResult`):

(no members)

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`InternalServerException`](shapes-1.md#internalserverexception), [`ThrottlingException`](shapes-1.md#throttlingexception), [`ValidationException`](shapes-1.md#validationexception)

### `DeleteDetector`

- Deletes the detector. Before deleting a detector, you must first delete all detector versions and rule versions associated with the detector.<br>When you delete a detector, Amazon Fraud Detector permanently deletes the detector and the data is no longer stored in Amazon Fraud Detector.
- HTTP: `POST /` with `X-Amz-Target: AWSHawksNestServiceFacade.DeleteDetector`
- CLI: `aws frauddetector delete-detector`
- boto3: `delete_detector` (client `frauddetector`)
- IAM actions: `frauddetector:DeleteDetector`

Request (`DeleteDetectorRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `detectorId` | string | yes | length 1..64; pattern `^[0-9a-z_-]+$` | The ID of the detector to delete. |

Response (`DeleteDetectorResult`):

(no members)

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`ConflictException`](shapes-1.md#conflictexception), [`InternalServerException`](shapes-1.md#internalserverexception), [`ThrottlingException`](shapes-1.md#throttlingexception), [`ValidationException`](shapes-1.md#validationexception)

### `DeleteDetectorVersion`

- Deletes the detector version. You cannot delete detector versions that are in `ACTIVE` status.<br>When you delete a detector version, Amazon Fraud Detector permanently deletes the detector and the data is no longer stored in Amazon Fraud Detector.
- HTTP: `POST /` with `X-Amz-Target: AWSHawksNestServiceFacade.DeleteDetectorVersion`
- CLI: `aws frauddetector delete-detector-version`
- boto3: `delete_detector_version` (client `frauddetector`)
- IAM actions: `frauddetector:DeleteDetectorVersion`

Request (`DeleteDetectorVersionRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `detectorId` | string | yes | length 1..64; pattern `^[0-9a-z_-]+$` | The ID of the parent detector for the detector version to delete. |
| `detectorVersionId` | string | yes | length 1..5; pattern `^([1-9][0-9]*)$` | The ID of the detector version to delete. |

Response (`DeleteDetectorVersionResult`):

(no members)

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`ConflictException`](shapes-1.md#conflictexception), [`InternalServerException`](shapes-1.md#internalserverexception), [`ResourceNotFoundException`](shapes-1.md#resourcenotfoundexception), [`ThrottlingException`](shapes-1.md#throttlingexception), [`ValidationException`](shapes-1.md#validationexception)

### `DeleteEntityType`

- Deletes an entity type.<br>You cannot delete an entity type that is included in an event type.<br>When you delete an entity type, Amazon Fraud Detector permanently deletes that entity type and the data is no longer stored in Amazon Fraud Detector.
- HTTP: `POST /` with `X-Amz-Target: AWSHawksNestServiceFacade.DeleteEntityType`
- CLI: `aws frauddetector delete-entity-type`
- boto3: `delete_entity_type` (client `frauddetector`)
- IAM actions: `frauddetector:DeleteEntityType`

Request (`DeleteEntityTypeRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `name` | string | yes | length 1..64; pattern `^[0-9a-z_-]+$` | The name of the entity type to delete. |

Response (`DeleteEntityTypeResult`):

(no members)

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`ConflictException`](shapes-1.md#conflictexception), [`InternalServerException`](shapes-1.md#internalserverexception), [`ThrottlingException`](shapes-1.md#throttlingexception), [`ValidationException`](shapes-1.md#validationexception)

### `DeleteEvent`

- Deletes the specified event.<br>When you delete an event, Amazon Fraud Detector permanently deletes that event and the event data is no longer stored in Amazon Fraud Detector. If `deleteAuditHistory` is `True`, event data is available through search for up to 30 seconds after the delete operation is completed.
- HTTP: `POST /` with `X-Amz-Target: AWSHawksNestServiceFacade.DeleteEvent`
- CLI: `aws frauddetector delete-event`
- boto3: `delete_event` (client `frauddetector`)
- IAM actions: `frauddetector:DeleteEvent`

Request (`DeleteEventRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `eventId` | string | yes | length 1..64; pattern `^[0-9a-z_-]+$` | The ID of the event to delete. |
| `eventTypeName` | string | yes | length 1..64; pattern `^[0-9a-z_-]+$` | The name of the event type. |
| `deleteAuditHistory` | boolean | no |  | Specifies whether or not to delete any predictions associated with the event. If set to `True`, |

Response (`DeleteEventResult`):

(no members)

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`InternalServerException`](shapes-1.md#internalserverexception), [`ThrottlingException`](shapes-1.md#throttlingexception), [`ValidationException`](shapes-1.md#validationexception)

### `DeleteEventType`

- Deletes an event type.<br>You cannot delete an event type that is used in a detector or a model.<br>When you delete an event type, Amazon Fraud Detector permanently deletes that event type and the data is no longer stored in Amazon Fraud Detector.
- HTTP: `POST /` with `X-Amz-Target: AWSHawksNestServiceFacade.DeleteEventType`
- CLI: `aws frauddetector delete-event-type`
- boto3: `delete_event_type` (client `frauddetector`)
- IAM actions: `frauddetector:DeleteEventType`

Request (`DeleteEventTypeRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `name` | string | yes | length 1..64; pattern `^[0-9a-z_-]+$` | The name of the event type to delete. |

Response (`DeleteEventTypeResult`):

(no members)

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`ConflictException`](shapes-1.md#conflictexception), [`InternalServerException`](shapes-1.md#internalserverexception), [`ThrottlingException`](shapes-1.md#throttlingexception), [`ValidationException`](shapes-1.md#validationexception)

### `DeleteEventsByEventType`

- Deletes all events of a particular event type.
- HTTP: `POST /` with `X-Amz-Target: AWSHawksNestServiceFacade.DeleteEventsByEventType`
- CLI: `aws frauddetector delete-events-by-event-type`
- boto3: `delete_events_by_event_type` (client `frauddetector`)
- IAM actions: `frauddetector:DeleteEventsByEventType`

Request (`DeleteEventsByEventTypeRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `eventTypeName` | string | yes | length 1..64; pattern `^[0-9a-z_-]+$` | The name of the event type. |

Response (`DeleteEventsByEventTypeResult`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `eventTypeName` | string | length 1..64; pattern `^[0-9a-z_-]+$` | Name of event type for which to delete the events. |
| `eventsDeletionStatus` | string |  | The status of the delete request. |

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`ConflictException`](shapes-1.md#conflictexception), [`InternalServerException`](shapes-1.md#internalserverexception), [`ResourceNotFoundException`](shapes-1.md#resourcenotfoundexception), [`ThrottlingException`](shapes-1.md#throttlingexception), [`ValidationException`](shapes-1.md#validationexception)

### `DeleteExternalModel`

- Removes a SageMaker model from Amazon Fraud Detector.<br>You can remove an Amazon SageMaker model if it is not associated with a detector version. Removing a SageMaker model disconnects it from Amazon Fraud Detector, but the model remains available in SageMaker.
- HTTP: `POST /` with `X-Amz-Target: AWSHawksNestServiceFacade.DeleteExternalModel`
- CLI: `aws frauddetector delete-external-model`
- boto3: `delete_external_model` (client `frauddetector`)
- IAM actions: `frauddetector:DeleteExternalModel`

Request (`DeleteExternalModelRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `modelEndpoint` | string | yes | length 1..63; pattern `^[0-9A-Za-z_-]+$` | The endpoint of the Amazon Sagemaker model to delete. |

Response (`DeleteExternalModelResult`):

(no members)

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`ConflictException`](shapes-1.md#conflictexception), [`InternalServerException`](shapes-1.md#internalserverexception), [`ThrottlingException`](shapes-1.md#throttlingexception), [`ValidationException`](shapes-1.md#validationexception)

### `DeleteLabel`

- Deletes a label.<br>You cannot delete labels that are included in an event type in Amazon Fraud Detector.<br>You cannot delete a label assigned to an event ID. You must first delete the relevant event ID.<br>When you delete a label, Amazon Fraud Detector permanently deletes that label and the data is no longer stored in Amazon Fraud Detector.
- HTTP: `POST /` with `X-Amz-Target: AWSHawksNestServiceFacade.DeleteLabel`
- CLI: `aws frauddetector delete-label`
- boto3: `delete_label` (client `frauddetector`)
- IAM actions: `frauddetector:DeleteLabel`

Request (`DeleteLabelRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `name` | string | yes | length 1..64; pattern `^[0-9a-z_-]+$` | The name of the label to delete. |

Response (`DeleteLabelResult`):

(no members)

Errors: [`ConflictException`](shapes-1.md#conflictexception), [`InternalServerException`](shapes-1.md#internalserverexception), [`ThrottlingException`](shapes-1.md#throttlingexception), [`ValidationException`](shapes-1.md#validationexception)

### `DeleteList`

- Deletes the list, provided it is not used in a rule.<br>When you delete a list, Amazon Fraud Detector permanently deletes that list and the elements in the list.
- HTTP: `POST /` with `X-Amz-Target: AWSHawksNestServiceFacade.DeleteList`
- CLI: `aws frauddetector delete-list`
- boto3: `delete_list` (client `frauddetector`)
- IAM actions: `frauddetector:DeleteList`

Request (`DeleteListRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `name` | string | yes | length 1..64; pattern `^[0-9a-z_]+$` | The name of the list to delete. |

Response (`DeleteListResult`):

(no members)

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`ConflictException`](shapes-1.md#conflictexception), [`InternalServerException`](shapes-1.md#internalserverexception), [`ThrottlingException`](shapes-1.md#throttlingexception), [`ValidationException`](shapes-1.md#validationexception)

### `DeleteModel`

- Deletes a model.<br>You can delete models and model versions in Amazon Fraud Detector, provided that they are not associated with a detector version.<br>When you delete a model, Amazon Fraud Detector permanently deletes that model and the data is no longer stored in Amazon Fraud Detector.
- HTTP: `POST /` with `X-Amz-Target: AWSHawksNestServiceFacade.DeleteModel`
- CLI: `aws frauddetector delete-model`
- boto3: `delete_model` (client `frauddetector`)
- IAM actions: `frauddetector:DeleteModel`

Request (`DeleteModelRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `modelId` | string | yes | length 1..64; pattern `^[0-9a-z_]+$` | The model ID of the model to delete. |
| `modelType` | [ModelTypeEnum](shapes-1.md#modeltypeenum) | yes |  | The model type of the model to delete. |

Response (`DeleteModelResult`):

(no members)

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`ConflictException`](shapes-1.md#conflictexception), [`InternalServerException`](shapes-1.md#internalserverexception), [`ThrottlingException`](shapes-1.md#throttlingexception), [`ValidationException`](shapes-1.md#validationexception)

### `DeleteModelVersion`

- Deletes a model version.<br>You can delete models and model versions in Amazon Fraud Detector, provided that they are not associated with a detector version.<br>When you delete a model version, Amazon Fraud Detector permanently deletes that model version and the data is no longer stored in Amazon Fraud Detector.
- HTTP: `POST /` with `X-Amz-Target: AWSHawksNestServiceFacade.DeleteModelVersion`
- CLI: `aws frauddetector delete-model-version`
- boto3: `delete_model_version` (client `frauddetector`)
- IAM actions: `frauddetector:DeleteModelVersion`

Request (`DeleteModelVersionRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `modelId` | string | yes | length 1..64; pattern `^[0-9a-z_]+$` | The model ID of the model version to delete. |
| `modelType` | [ModelTypeEnum](shapes-1.md#modeltypeenum) | yes |  | The model type of the model version to delete. |
| `modelVersionNumber` | string | yes | length 3..7; pattern `^[1-9][0-9]{0,3}\.[0-9]{1,2}$` | The model version number of the model version to delete. |

Response (`DeleteModelVersionResult`):

(no members)

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`ConflictException`](shapes-1.md#conflictexception), [`InternalServerException`](shapes-1.md#internalserverexception), [`ThrottlingException`](shapes-1.md#throttlingexception), [`ValidationException`](shapes-1.md#validationexception)

### `DeleteOutcome`

- Deletes an outcome.<br>You cannot delete an outcome that is used in a rule version.<br>When you delete an outcome, Amazon Fraud Detector permanently deletes that outcome and the data is no longer stored in Amazon Fraud Detector.
- HTTP: `POST /` with `X-Amz-Target: AWSHawksNestServiceFacade.DeleteOutcome`
- CLI: `aws frauddetector delete-outcome`
- boto3: `delete_outcome` (client `frauddetector`)
- IAM actions: `frauddetector:DeleteOutcome`

Request (`DeleteOutcomeRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `name` | string | yes | length 1..64; pattern `^[0-9a-z_-]+$` | The name of the outcome to delete. |

Response (`DeleteOutcomeResult`):

(no members)

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`ConflictException`](shapes-1.md#conflictexception), [`InternalServerException`](shapes-1.md#internalserverexception), [`ThrottlingException`](shapes-1.md#throttlingexception), [`ValidationException`](shapes-1.md#validationexception)

### `DeleteRule`

- Deletes the rule. You cannot delete a rule if it is used by an `ACTIVE` or `INACTIVE` detector version.<br>When you delete a rule, Amazon Fraud Detector permanently deletes that rule and the data is no longer stored in Amazon Fraud Detector.
- HTTP: `POST /` with `X-Amz-Target: AWSHawksNestServiceFacade.DeleteRule`
- CLI: `aws frauddetector delete-rule`
- boto3: `delete_rule` (client `frauddetector`)
- IAM actions: `frauddetector:DeleteRule`

Request (`DeleteRuleRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `rule` | [Rule](shapes-1.md#rule) | yes |  |  |

Response (`DeleteRuleResult`):

(no members)

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`ConflictException`](shapes-1.md#conflictexception), [`InternalServerException`](shapes-1.md#internalserverexception), [`ThrottlingException`](shapes-1.md#throttlingexception), [`ValidationException`](shapes-1.md#validationexception)

### `DeleteVariable`

- Deletes a variable.<br>You can't delete variables that are included in an event type in Amazon Fraud Detector.<br>Amazon Fraud Detector automatically deletes model output variables and SageMaker model output variables when you delete the model. You can't delete these variables manually.<br>When you delete a variable, Amazon Fraud Detector permanently deletes that variable and the data is no longer stored in Amazon Fraud Detector.
- HTTP: `POST /` with `X-Amz-Target: AWSHawksNestServiceFacade.DeleteVariable`
- CLI: `aws frauddetector delete-variable`
- boto3: `delete_variable` (client `frauddetector`)
- IAM actions: `frauddetector:DeleteVariable`

Request (`DeleteVariableRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `name` | string | yes |  | The name of the variable to delete. |

Response (`DeleteVariableResult`):

(no members)

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`ConflictException`](shapes-1.md#conflictexception), [`InternalServerException`](shapes-1.md#internalserverexception), [`ThrottlingException`](shapes-1.md#throttlingexception), [`ValidationException`](shapes-1.md#validationexception)

### `DescribeDetector`

- Gets all versions for a specified detector.
- HTTP: `POST /` with `X-Amz-Target: AWSHawksNestServiceFacade.DescribeDetector`
- CLI: `aws frauddetector describe-detector`
- boto3: `describe_detector` (client `frauddetector`)
- IAM actions: `frauddetector:DescribeDetector`

Request (`DescribeDetectorRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `detectorId` | string | yes | length 1..64; pattern `^[0-9a-z_-]+$` | The detector ID. |
| `nextToken` | string | no |  | The next token from the previous response. |
| `maxResults` | integer | no | range 1000..2500 | The maximum number of results to return for the request. |

Response (`DescribeDetectorResult`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `detectorId` | string | length 1..64; pattern `^[0-9a-z_-]+$` | The detector ID. |
| `detectorVersionSummaries` | list<[DetectorVersionSummary](shapes-1.md#detectorversionsummary)> |  | The status and description for each detector version. |
| `nextToken` | string |  | The next token to be used for subsequent requests. |
| `arn` | string | length 1..256; pattern `^arn\:aws[a-z-]{0,15}\:frauddetector\:[a-z0-9-]{3,20}\:[0-9]{12}\:[^\s]{2,128}$` | The detector ARN. |

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`InternalServerException`](shapes-1.md#internalserverexception), [`ResourceNotFoundException`](shapes-1.md#resourcenotfoundexception), [`ThrottlingException`](shapes-1.md#throttlingexception), [`ValidationException`](shapes-1.md#validationexception)

### `DescribeModelVersions`

- Gets all of the model versions for the specified model type or for the specified model type and model ID. You can also get details for a single, specified model version.
- HTTP: `POST /` with `X-Amz-Target: AWSHawksNestServiceFacade.DescribeModelVersions`
- CLI: `aws frauddetector describe-model-versions`
- boto3: `describe_model_versions` (client `frauddetector`)
- IAM actions: `frauddetector:DescribeModelVersions`
- Paginated: inputToken `nextToken`, outputToken `nextToken`, pageSize `maxResults`

Request (`DescribeModelVersionsRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `modelId` | string | no | length 1..64; pattern `^[0-9a-z_]+$` | The model ID. |
| `modelVersionNumber` | string | no | length 3..7; pattern `^[1-9][0-9]{0,3}\.[0-9]{1,2}$` | The model version number. |
| `modelType` | [ModelTypeEnum](shapes-1.md#modeltypeenum) | no |  | The model type. |
| `nextToken` | string | no |  | The next token from the previous results. |
| `maxResults` | integer | no | range 1..10 | The maximum number of results to return. |

Response (`DescribeModelVersionsResult`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `modelVersionDetails` | list<[ModelVersionDetail](shapes-1.md#modelversiondetail)> |  | The model version details. |
| `nextToken` | string |  | The next token. |

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`InternalServerException`](shapes-1.md#internalserverexception), [`ResourceNotFoundException`](shapes-1.md#resourcenotfoundexception), [`ThrottlingException`](shapes-1.md#throttlingexception), [`ValidationException`](shapes-1.md#validationexception)

### `GetBatchImportJobs`

- Gets all batch import jobs or a specific job of the specified ID. This is a paginated API. If you provide a null `maxResults`, this action retrieves a maximum of 50 records per page. If you provide a `maxResults`, the value must be between 1 and 50. To get the next page results, provide the pagination token from the `GetBatchImportJobsResponse` as part of your request. A null pagination token fetches the records from the beginning.
- HTTP: `POST /` with `X-Amz-Target: AWSHawksNestServiceFacade.GetBatchImportJobs`
- CLI: `aws frauddetector get-batch-import-jobs`
- boto3: `get_batch_import_jobs` (client `frauddetector`)
- IAM actions: `frauddetector:GetBatchImportJobs`
- Paginated: inputToken `nextToken`, outputToken `nextToken`, pageSize `maxResults`

Request (`GetBatchImportJobsRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `jobId` | string | no | length 1..64; pattern `^[0-9a-z_-]+$` | The ID of the batch import job to get. |
| `maxResults` | integer | no | range 1..50 | The maximum number of objects to return for request. |
| `nextToken` | string | no |  | The next token from the previous request. |

Response (`GetBatchImportJobsResult`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `batchImports` | list<[BatchImport](shapes-1.md#batchimport)> |  | An array containing the details of each batch import job. |
| `nextToken` | string |  | The next token for the subsequent resquest. |

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`InternalServerException`](shapes-1.md#internalserverexception), [`ResourceNotFoundException`](shapes-1.md#resourcenotfoundexception), [`ThrottlingException`](shapes-1.md#throttlingexception), [`ValidationException`](shapes-1.md#validationexception)

### `GetBatchPredictionJobs`

- Gets all batch prediction jobs or a specific job if you specify a job ID. This is a paginated API. If you provide a null maxResults, this action retrieves a maximum of 50 records per page. If you provide a maxResults, the value must be between 1 and 50. To get the next page results, provide the pagination token from the GetBatchPredictionJobsResponse as part of your request. A null pagination token fetches the records from the beginning.
- HTTP: `POST /` with `X-Amz-Target: AWSHawksNestServiceFacade.GetBatchPredictionJobs`
- CLI: `aws frauddetector get-batch-prediction-jobs`
- boto3: `get_batch_prediction_jobs` (client `frauddetector`)
- IAM actions: `frauddetector:GetBatchPredictionJobs`
- Paginated: inputToken `nextToken`, outputToken `nextToken`, pageSize `maxResults`

Request (`GetBatchPredictionJobsRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `jobId` | string | no | length 1..64; pattern `^[0-9a-z_-]+$` | The batch prediction job for which to get the details. |
| `maxResults` | integer | no | range 1..50 | The maximum number of objects to return for the request. |
| `nextToken` | string | no |  | The next token from the previous request. |

Response (`GetBatchPredictionJobsResult`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `batchPredictions` | list<[BatchPrediction](shapes-1.md#batchprediction)> |  | An array containing the details of each batch prediction job. |
| `nextToken` | string |  | The next token for the subsequent request. |

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`InternalServerException`](shapes-1.md#internalserverexception), [`ResourceNotFoundException`](shapes-1.md#resourcenotfoundexception), [`ThrottlingException`](shapes-1.md#throttlingexception), [`ValidationException`](shapes-1.md#validationexception)

### `GetDeleteEventsByEventTypeStatus`

- Retrieves the status of a `DeleteEventsByEventType` action.
- HTTP: `POST /` with `X-Amz-Target: AWSHawksNestServiceFacade.GetDeleteEventsByEventTypeStatus`
- CLI: `aws frauddetector get-delete-events-by-event-type-status`
- boto3: `get_delete_events_by_event_type_status` (client `frauddetector`)
- IAM actions: `frauddetector:GetDeleteEventsByEventTypeStatus`

Request (`GetDeleteEventsByEventTypeStatusRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `eventTypeName` | string | yes | length 1..64; pattern `^[0-9a-z_-]+$` | Name of event type for which to get the deletion status. |

Response (`GetDeleteEventsByEventTypeStatusResult`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `eventTypeName` | string | length 1..64; pattern `^[0-9a-z_-]+$` | The event type name. |
| `eventsDeletionStatus` | [AsyncJobStatus](shapes-1.md#asyncjobstatus) |  | The deletion status. |

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`InternalServerException`](shapes-1.md#internalserverexception), [`ResourceNotFoundException`](shapes-1.md#resourcenotfoundexception), [`ThrottlingException`](shapes-1.md#throttlingexception), [`ValidationException`](shapes-1.md#validationexception)

### `GetDetectorVersion`

- Gets a particular detector version.
- HTTP: `POST /` with `X-Amz-Target: AWSHawksNestServiceFacade.GetDetectorVersion`
- CLI: `aws frauddetector get-detector-version`
- boto3: `get_detector_version` (client `frauddetector`)
- IAM actions: `frauddetector:GetDetectorVersion`

Request (`GetDetectorVersionRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `detectorId` | string | yes | length 1..64; pattern `^[0-9a-z_-]+$` | The detector ID. |
| `detectorVersionId` | string | yes | length 1..5; pattern `^([1-9][0-9]*)$` | The detector version ID. |

Response (`GetDetectorVersionResult`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `detectorId` | string | length 1..64; pattern `^[0-9a-z_-]+$` | The detector ID. |
| `detectorVersionId` | string | length 1..5; pattern `^([1-9][0-9]*)$` | The detector version ID. |
| `description` | string | length 1..128 | The detector version description. |
| `externalModelEndpoints` | list<string> |  | The Amazon SageMaker model endpoints included in the detector version. |
| `modelVersions` | list<[ModelVersion](shapes-1.md#modelversion)> |  | The model versions included in the detector version. |
| `rules` | list<[Rule](shapes-1.md#rule)> |  | The rules included in the detector version. |
| `status` | [DetectorVersionStatus](shapes-1.md#detectorversionstatus) |  | The status of the detector version. |
| `lastUpdatedTime` | string | length 11..30 | The timestamp when the detector version was last updated. |
| `createdTime` | string | length 11..30 | The timestamp when the detector version was created. |
| `ruleExecutionMode` | [RuleExecutionMode](shapes-1.md#ruleexecutionmode) |  | The execution mode of the rule in the dectector<br>`FIRST_MATCHED` indicates that Amazon Fraud Detector evaluates rules sequentially, first to last, stopping at the first matched rule. Amazon Fraud dectector then provides the outcomes for that single rule.<br>`ALL_MATCHED` indicates that Amazon Fraud Detector evaluates all rules and returns the outcomes for all matched rules. You can define and edit the rule mode at the detector version level, when it is in draft status. |
| `arn` | string | length 1..256; pattern `^arn\:aws[a-z-]{0,15}\:frauddetector\:[a-z0-9-]{3,20}\:[0-9]{12}\:[^\s]{2,128}$` | The detector version ARN. |

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`InternalServerException`](shapes-1.md#internalserverexception), [`ResourceNotFoundException`](shapes-1.md#resourcenotfoundexception), [`ThrottlingException`](shapes-1.md#throttlingexception), [`ValidationException`](shapes-1.md#validationexception)

### `GetDetectors`

- Gets all detectors or a single detector if a `detectorId` is specified. This is a paginated API. If you provide a null `maxResults`, this action retrieves a maximum of 10 records per page. If you provide a `maxResults`, the value must be between 5 and 10. To get the next page results, provide the pagination token from the `GetDetectorsResponse` as part of your request. A null pagination token fetches the records from the beginning.
- HTTP: `POST /` with `X-Amz-Target: AWSHawksNestServiceFacade.GetDetectors`
- CLI: `aws frauddetector get-detectors`
- boto3: `get_detectors` (client `frauddetector`)
- IAM actions: `frauddetector:GetDetectors`
- Paginated: inputToken `nextToken`, outputToken `nextToken`, pageSize `maxResults`

Request (`GetDetectorsRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `detectorId` | string | no | length 1..64; pattern `^[0-9a-z_-]+$` | The detector ID. |
| `nextToken` | string | no |  | The next token for the subsequent request. |
| `maxResults` | integer | no | range 5..10 | The maximum number of objects to return for the request. |

Response (`GetDetectorsResult`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `detectors` | list<[Detector](shapes-1.md#detector)> |  | The detectors. |
| `nextToken` | string |  | The next page token. |

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`InternalServerException`](shapes-1.md#internalserverexception), [`ResourceNotFoundException`](shapes-1.md#resourcenotfoundexception), [`ThrottlingException`](shapes-1.md#throttlingexception), [`ValidationException`](shapes-1.md#validationexception)

### `GetEntityTypes`

- Gets all entity types or a specific entity type if a name is specified. This is a paginated API. If you provide a null `maxResults`, this action retrieves a maximum of 10 records per page. If you provide a `maxResults`, the value must be between 5 and 10. To get the next page results, provide the pagination token from the `GetEntityTypesResponse` as part of your request. A null pagination token fetches the records from the beginning.
- HTTP: `POST /` with `X-Amz-Target: AWSHawksNestServiceFacade.GetEntityTypes`
- CLI: `aws frauddetector get-entity-types`
- boto3: `get_entity_types` (client `frauddetector`)
- IAM actions: `frauddetector:GetEntityTypes`
- Paginated: inputToken `nextToken`, outputToken `nextToken`, pageSize `maxResults`

Request (`GetEntityTypesRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `name` | string | no | length 1..64; pattern `^[0-9a-z_-]+$` | The name. |
| `nextToken` | string | no |  | The next token for the subsequent request. |
| `maxResults` | integer | no | range 5..10 | The maximum number of objects to return for the request. |

Response (`GetEntityTypesResult`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `entityTypes` | list<[EntityType](shapes-1.md#entitytype)> |  | An array of entity types. |
| `nextToken` | string |  | The next page token. |

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`InternalServerException`](shapes-1.md#internalserverexception), [`ResourceNotFoundException`](shapes-1.md#resourcenotfoundexception), [`ThrottlingException`](shapes-1.md#throttlingexception), [`ValidationException`](shapes-1.md#validationexception)

### `GetEvent`

- Retrieves details of events stored with Amazon Fraud Detector. This action does not retrieve prediction results.
- HTTP: `POST /` with `X-Amz-Target: AWSHawksNestServiceFacade.GetEvent`
- CLI: `aws frauddetector get-event`
- boto3: `get_event` (client `frauddetector`)
- IAM actions: `frauddetector:GetEvent`

Request (`GetEventRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `eventId` | string | yes |  | The ID of the event to retrieve. |
| `eventTypeName` | string | yes |  | The event type of the event to retrieve. |

Response (`GetEventResult`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `event` | [Event](shapes-1.md#event) |  | The details of the event. |

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`InternalServerException`](shapes-1.md#internalserverexception), [`ResourceNotFoundException`](shapes-1.md#resourcenotfoundexception), [`ThrottlingException`](shapes-1.md#throttlingexception), [`ValidationException`](shapes-1.md#validationexception)

### `GetEventPrediction`

- Evaluates an event against a detector version. If a version ID is not provided, the detector’s (`ACTIVE`) version is used.
- HTTP: `POST /` with `X-Amz-Target: AWSHawksNestServiceFacade.GetEventPrediction`
- CLI: `aws frauddetector get-event-prediction`
- boto3: `get_event_prediction` (client `frauddetector`)
- IAM actions: `frauddetector:GetEventPrediction`

Request (`GetEventPredictionRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `detectorId` | string | yes |  | The detector ID. |
| `detectorVersionId` | string | no | length 1..5; pattern `^([1-9][0-9]*)$` | The detector version ID. |
| `eventId` | string | yes |  | The unique ID used to identify the event. |
| `eventTypeName` | string | yes |  | The event type associated with the detector specified for the prediction. |
| `entities` | list<[Entity](shapes-1.md#entity)> | yes |  | The entity type (associated with the detector's event type) and specific entity ID representing who performed the event. If an entity id is not available, use "UNKNOWN." |
| `eventTimestamp` | string | yes | length 10..30 | Timestamp that defines when the event under evaluation occurred. The timestamp must be specified using ISO 8601 standard in UTC. |
| `eventVariables` | map<string, string> | yes | length 1.. | Names of the event type's variables you defined in Amazon Fraud Detector to represent data elements and their corresponding values for the event you are sending for evaluation.<br>Important:<br>You must provide at least one eventVariable<br>To ensure most accurate fraud prediction and to simplify your data preparation, Amazon Fraud Detector will replace all missing variables or values as follows:<br>For Amazon Fraud Detector trained models:<br>If a null value is provided explicitly for a variable or if a variable is missing, model will replace the null value or the missing variable (no variable name in the eventVariables map) with calculated default mean/medians for numeric variables and with special values for categorical variables.<br>For imported SageMaker models:<br>If a null value is provided explicitly for a variable, the model and rules will use “null” as the value. If a variable is not provided (no variable name in the eventVariables map), model and rules will use the default value that is provided for the variable. |
| `externalModelEndpointDataBlobs` | map<string, [ModelEndpointDataBlob](shapes-1.md#modelendpointdatablob)> | no | sensitive | The Amazon SageMaker model endpoint input data blobs. |

Response (`GetEventPredictionResult`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `modelScores` | list<[ModelScores](shapes-1.md#modelscores)> |  | The model scores. Amazon Fraud Detector generates model scores between 0 and 1000, where 0 is low fraud risk and 1000 is high fraud risk. Model scores are directly related to the false positive rate (FPR). For example, a score of 600 corresponds to an estimated 10% false positive rate whereas a score of 900 corresponds to an estimated 2% false positive rate. |
| `ruleResults` | list<[RuleResult](shapes-1.md#ruleresult)> |  | The results from the rules. |
| `externalModelOutputs` | list<[ExternalModelOutputs](shapes-1.md#externalmodeloutputs)> |  | The model scores for Amazon SageMaker models. |

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`ConflictException`](shapes-1.md#conflictexception), [`InternalServerException`](shapes-1.md#internalserverexception), [`ResourceNotFoundException`](shapes-1.md#resourcenotfoundexception), [`ResourceUnavailableException`](shapes-1.md#resourceunavailableexception), [`ThrottlingException`](shapes-1.md#throttlingexception), [`ValidationException`](shapes-1.md#validationexception)

### `GetEventPredictionMetadata`

- Gets details of the past fraud predictions for the specified event ID, event type, detector ID, and detector version ID that was generated in the specified time period.
- HTTP: `POST /` with `X-Amz-Target: AWSHawksNestServiceFacade.GetEventPredictionMetadata`
- CLI: `aws frauddetector get-event-prediction-metadata`
- boto3: `get_event_prediction_metadata` (client `frauddetector`)
- IAM actions: `frauddetector:GetEventPredictionMetadata`

Request (`GetEventPredictionMetadataRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `eventId` | string | yes | length 1..64; pattern `^[0-9a-z_-]+$` | The event ID. |
| `eventTypeName` | string | yes | length 1..64; pattern `^[0-9a-z_-]+$` | The event type associated with the detector specified for the prediction. |
| `detectorId` | string | yes | length 1..64; pattern `^[0-9a-z_-]+$` | The detector ID. |
| `detectorVersionId` | string | yes | length 1..5; pattern `^([1-9][0-9]*)$` | The detector version ID. |
| `predictionTimestamp` | string | yes | length 11..30 | The timestamp that defines when the prediction was generated. The timestamp must be specified using ISO 8601 standard in UTC.<br>We recommend calling [ListEventPredictions](https://docs.aws.amazon.com/frauddetector/latest/api/API_ListEventPredictions.html) first, and using the `predictionTimestamp` value in the response to provide an accurate prediction timestamp value. |

Response (`GetEventPredictionMetadataResult`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `eventId` | string | length 1..64; pattern `^[0-9a-z_-]+$` | The event ID. |
| `eventTypeName` | string | length 1..64; pattern `^[0-9a-z_-]+$` | The event type associated with the detector specified for this prediction. |
| `entityId` | string |  | The entity ID. |
| `entityType` | string |  | The entity type. |
| `eventTimestamp` | string | length 11..30 | The timestamp for when the prediction was generated for the associated event ID. |
| `detectorId` | string | length 1..64; pattern `^[0-9a-z_-]+$` | The detector ID. |
| `detectorVersionId` | string | length 1..5; pattern `^([1-9][0-9]*)$` | The detector version ID. |
| `detectorVersionStatus` | string |  | The status of the detector version. |
| `eventVariables` | list<[EventVariableSummary](shapes-1.md#eventvariablesummary)> |  | A list of event variables that influenced the prediction scores. |
| `rules` | list<[EvaluatedRule](shapes-1.md#evaluatedrule)> |  | List of rules associated with the detector version that were used for evaluating variable values. |
| `ruleExecutionMode` | [RuleExecutionMode](shapes-1.md#ruleexecutionmode) |  | The execution mode of the rule used for evaluating variable values. |
| `outcomes` | list<string> |  | The outcomes of the matched rule, based on the rule execution mode. |
| `evaluatedModelVersions` | list<[EvaluatedModelVersion](shapes-1.md#evaluatedmodelversion)> |  | Model versions that were evaluated for generating predictions. |
| `evaluatedExternalModels` | list<[EvaluatedExternalModel](shapes-1.md#evaluatedexternalmodel)> |  | External (Amazon SageMaker) models that were evaluated for generating predictions. |
| `predictionTimestamp` | string | length 11..30 | The timestamp that defines when the prediction was generated. |

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`InternalServerException`](shapes-1.md#internalserverexception), [`ResourceNotFoundException`](shapes-1.md#resourcenotfoundexception), [`ThrottlingException`](shapes-1.md#throttlingexception), [`ValidationException`](shapes-1.md#validationexception)

### `GetEventTypes`

- Gets all event types or a specific event type if name is provided. This is a paginated API. If you provide a null `maxResults`, this action retrieves a maximum of 10 records per page. If you provide a `maxResults`, the value must be between 5 and 10. To get the next page results, provide the pagination token from the `GetEventTypesResponse` as part of your request. A null pagination token fetches the records from the beginning.
- HTTP: `POST /` with `X-Amz-Target: AWSHawksNestServiceFacade.GetEventTypes`
- CLI: `aws frauddetector get-event-types`
- boto3: `get_event_types` (client `frauddetector`)
- IAM actions: `frauddetector:GetEventTypes`
- Paginated: inputToken `nextToken`, outputToken `nextToken`, pageSize `maxResults`

Request (`GetEventTypesRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `name` | string | no | length 1..64; pattern `^[0-9a-z_-]+$` | The name. |
| `nextToken` | string | no |  | The next token for the subsequent request. |
| `maxResults` | integer | no | range 5..10 | The maximum number of objects to return for the request. |

Response (`GetEventTypesResult`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `eventTypes` | list<[EventType](shapes-1.md#eventtype)> |  | An array of event types. |
| `nextToken` | string |  | The next page token. |

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`InternalServerException`](shapes-1.md#internalserverexception), [`ResourceNotFoundException`](shapes-1.md#resourcenotfoundexception), [`ThrottlingException`](shapes-1.md#throttlingexception), [`ValidationException`](shapes-1.md#validationexception)

### `GetExternalModels`

- Gets the details for one or more Amazon SageMaker models that have been imported into the service. This is a paginated API. If you provide a null `maxResults`, this actions retrieves a maximum of 10 records per page. If you provide a `maxResults`, the value must be between 5 and 10. To get the next page results, provide the pagination token from the `GetExternalModelsResult` as part of your request. A null pagination token fetches the records from the beginning.
- HTTP: `POST /` with `X-Amz-Target: AWSHawksNestServiceFacade.GetExternalModels`
- CLI: `aws frauddetector get-external-models`
- boto3: `get_external_models` (client `frauddetector`)
- IAM actions: `frauddetector:GetExternalModels`
- Paginated: inputToken `nextToken`, outputToken `nextToken`, pageSize `maxResults`

Request (`GetExternalModelsRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `modelEndpoint` | string | no |  | The Amazon SageMaker model endpoint. |
| `nextToken` | string | no |  | The next page token for the request. |
| `maxResults` | integer | no | range 5..10 | The maximum number of objects to return for the request. |

Response (`GetExternalModelsResult`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `externalModels` | list<[ExternalModel](shapes-1.md#externalmodel)> |  | Gets the Amazon SageMaker models. |
| `nextToken` | string |  | The next page token to be used in subsequent requests. |

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`InternalServerException`](shapes-1.md#internalserverexception), [`ResourceNotFoundException`](shapes-1.md#resourcenotfoundexception), [`ThrottlingException`](shapes-1.md#throttlingexception), [`ValidationException`](shapes-1.md#validationexception)

### `GetKMSEncryptionKey`

- Gets the encryption key if a KMS key has been specified to be used to encrypt content in Amazon Fraud Detector.
- HTTP: `POST /` with `X-Amz-Target: AWSHawksNestServiceFacade.GetKMSEncryptionKey`
- CLI: `aws frauddetector get-kms-encryption-key`
- boto3: `get_kms_encryption_key` (client `frauddetector`)
- IAM actions: `frauddetector:GetKMSEncryptionKey`

Request: none

Response (`GetKMSEncryptionKeyResult`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `kmsKey` | [KMSKey](shapes-1.md#kmskey) |  | The KMS encryption key. |

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`InternalServerException`](shapes-1.md#internalserverexception), [`ResourceNotFoundException`](shapes-1.md#resourcenotfoundexception), [`ThrottlingException`](shapes-1.md#throttlingexception)

### `GetLabels`

- Gets all labels or a specific label if name is provided. This is a paginated API. If you provide a null `maxResults`, this action retrieves a maximum of 50 records per page. If you provide a `maxResults`, the value must be between 10 and 50. To get the next page results, provide the pagination token from the `GetGetLabelsResponse` as part of your request. A null pagination token fetches the records from the beginning.
- HTTP: `POST /` with `X-Amz-Target: AWSHawksNestServiceFacade.GetLabels`
- CLI: `aws frauddetector get-labels`
- boto3: `get_labels` (client `frauddetector`)
- IAM actions: `frauddetector:GetLabels`
- Paginated: inputToken `nextToken`, outputToken `nextToken`, pageSize `maxResults`

Request (`GetLabelsRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `name` | string | no | length 1..64; pattern `^[0-9a-z_-]+$` | The name of the label or labels to get. |
| `nextToken` | string | no |  | The next token for the subsequent request. |
| `maxResults` | integer | no | range 10..50 | The maximum number of objects to return for the request. |

Response (`GetLabelsResult`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `labels` | list<[Label](shapes-1.md#label)> |  | An array of labels. |
| `nextToken` | string |  | The next page token. |

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`InternalServerException`](shapes-1.md#internalserverexception), [`ResourceNotFoundException`](shapes-1.md#resourcenotfoundexception), [`ThrottlingException`](shapes-1.md#throttlingexception), [`ValidationException`](shapes-1.md#validationexception)

### `GetListElements`

- Gets all the elements in the specified list.
- HTTP: `POST /` with `X-Amz-Target: AWSHawksNestServiceFacade.GetListElements`
- CLI: `aws frauddetector get-list-elements`
- boto3: `get_list_elements` (client `frauddetector`)
- IAM actions: `frauddetector:GetListElements`
- Paginated: inputToken `nextToken`, outputToken `nextToken`, pageSize `maxResults`

Request (`GetListElementsRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `name` | string | yes | length 1..64; pattern `^[0-9a-z_]+$` | The name of the list. |
| `nextToken` | string | no | length 0..8192; pattern `.*` | The next token for the subsequent request. |
| `maxResults` | integer | no | range 500..5000 | The maximum number of objects to return for the request. |

Response (`GetListElementsResult`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `elements` | list<string> | length 0..100000 | The list elements. |
| `nextToken` | string | length 0..8192; pattern `.*` | The next page token. |

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`InternalServerException`](shapes-1.md#internalserverexception), [`ResourceNotFoundException`](shapes-1.md#resourcenotfoundexception), [`ThrottlingException`](shapes-1.md#throttlingexception), [`ValidationException`](shapes-1.md#validationexception)

### `GetListsMetadata`

- Gets the metadata of either all the lists under the account or the specified list.
- HTTP: `POST /` with `X-Amz-Target: AWSHawksNestServiceFacade.GetListsMetadata`
- CLI: `aws frauddetector get-lists-metadata`
- boto3: `get_lists_metadata` (client `frauddetector`)
- IAM actions: `frauddetector:GetListsMetadata`
- Paginated: inputToken `nextToken`, outputToken `nextToken`, pageSize `maxResults`

Request (`GetListsMetadataRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `name` | string | no | length 1..64; pattern `^[0-9a-z_]+$` | The name of the list. |
| `nextToken` | string | no | length 0..8192; pattern `.*` | The next token for the subsequent request. |
| `maxResults` | integer | no | range 5..50 | The maximum number of objects to return for the request. |

Response (`GetListsMetadataResult`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `lists` | list<[AllowDenyList](shapes-1.md#allowdenylist)> |  | The metadata of the specified list or all lists under the account. |
| `nextToken` | string | length 0..8192; pattern `.*` | The next page token. |

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`InternalServerException`](shapes-1.md#internalserverexception), [`ResourceNotFoundException`](shapes-1.md#resourcenotfoundexception), [`ThrottlingException`](shapes-1.md#throttlingexception), [`ValidationException`](shapes-1.md#validationexception)

### `GetModelVersion`

- Gets the details of the specified model version.
- HTTP: `POST /` with `X-Amz-Target: AWSHawksNestServiceFacade.GetModelVersion`
- CLI: `aws frauddetector get-model-version`
- boto3: `get_model_version` (client `frauddetector`)
- IAM actions: `frauddetector:GetModelVersion`

Request (`GetModelVersionRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `modelId` | string | yes | length 1..64; pattern `^[0-9a-z_]+$` | The model ID. |
| `modelType` | [ModelTypeEnum](shapes-1.md#modeltypeenum) | yes |  | The model type. |
| `modelVersionNumber` | string | yes | length 3..7; pattern `^[1-9][0-9]{0,3}\.[0-9]{1,2}$` | The model version number. |

Response (`GetModelVersionResult`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `modelId` | string | length 1..64; pattern `^[0-9a-z_]+$` | The model ID. |
| `modelType` | [ModelTypeEnum](shapes-1.md#modeltypeenum) |  | The model type. |
| `modelVersionNumber` | string | length 3..7; pattern `^[1-9][0-9]{0,3}\.[0-9]{1,2}$` | The model version number. |
| `trainingDataSource` | [TrainingDataSourceEnum](shapes-1.md#trainingdatasourceenum) |  | The training data source. |
| `trainingDataSchema` | [TrainingDataSchema](shapes-1.md#trainingdataschema) |  | The training data schema. |
| `externalEventsDetail` | [ExternalEventsDetail](shapes-1.md#externaleventsdetail) |  | The details of the external events data used for training the model version. This will be populated if the `trainingDataSource` is `EXTERNAL_EVENTS` |
| `ingestedEventsDetail` | [IngestedEventsDetail](shapes-1.md#ingestedeventsdetail) |  | The details of the ingested events data used for training the model version. This will be populated if the `trainingDataSource` is `INGESTED_EVENTS`. |
| `status` | string |  | The model version status.<br>Possible values are:<br>- `TRAINING_IN_PROGRESS`<br>- `TRAINING_COMPLETE`<br>- `ACTIVATE_REQUESTED`<br>- `ACTIVATE_IN_PROGRESS`<br>- `ACTIVE`<br>- `INACTIVATE_REQUESTED`<br>- `INACTIVATE_IN_PROGRESS`<br>- `INACTIVE`<br>- `ERROR` |
| `arn` | string | length 1..256; pattern `^arn\:aws[a-z-]{0,15}\:frauddetector\:[a-z0-9-]{3,20}\:[0-9]{12}\:[^\s]{2,128}$` | The model version ARN. |

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`InternalServerException`](shapes-1.md#internalserverexception), [`ResourceNotFoundException`](shapes-1.md#resourcenotfoundexception), [`ThrottlingException`](shapes-1.md#throttlingexception), [`ValidationException`](shapes-1.md#validationexception)

### `GetModels`

- Gets one or more models. Gets all models for the Amazon Web Services account if no model type and no model id provided. Gets all models for the Amazon Web Services account and model type, if the model type is specified but model id is not provided. Gets a specific model if (model type, model id) tuple is specified.<br>This is a paginated API. If you provide a null `maxResults`, this action retrieves a maximum of 10 records per page. If you provide a `maxResults`, the value must be between 1 and 10. To get the next page results, provide the pagination token from the response as part of your request. A null pagination token fetches the records from the beginning.
- HTTP: `POST /` with `X-Amz-Target: AWSHawksNestServiceFacade.GetModels`
- CLI: `aws frauddetector get-models`
- boto3: `get_models` (client `frauddetector`)
- IAM actions: `frauddetector:GetModels`
- Paginated: inputToken `nextToken`, outputToken `nextToken`, pageSize `maxResults`

Request (`GetModelsRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `modelId` | string | no | length 1..64; pattern `^[0-9a-z_]+$` | The model ID. |
| `modelType` | [ModelTypeEnum](shapes-1.md#modeltypeenum) | no |  | The model type. |
| `nextToken` | string | no |  | The next token for the subsequent request. |
| `maxResults` | integer | no | range 1..10 | The maximum number of objects to return for the request. |

Response (`GetModelsResult`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `nextToken` | string |  | The next page token to be used in subsequent requests. |
| `models` | list<[Model](shapes-1.md#model)> |  | The array of models. |

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`InternalServerException`](shapes-1.md#internalserverexception), [`ResourceNotFoundException`](shapes-1.md#resourcenotfoundexception), [`ThrottlingException`](shapes-1.md#throttlingexception), [`ValidationException`](shapes-1.md#validationexception)

### `GetOutcomes`

- Gets one or more outcomes. This is a paginated API. If you provide a null `maxResults`, this actions retrieves a maximum of 100 records per page. If you provide a `maxResults`, the value must be between 50 and 100. To get the next page results, provide the pagination token from the `GetOutcomesResult` as part of your request. A null pagination token fetches the records from the beginning.
- HTTP: `POST /` with `X-Amz-Target: AWSHawksNestServiceFacade.GetOutcomes`
- CLI: `aws frauddetector get-outcomes`
- boto3: `get_outcomes` (client `frauddetector`)
- IAM actions: `frauddetector:GetOutcomes`
- Paginated: inputToken `nextToken`, outputToken `nextToken`, pageSize `maxResults`

Request (`GetOutcomesRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `name` | string | no | length 1..64; pattern `^[0-9a-z_-]+$` | The name of the outcome or outcomes to get. |
| `nextToken` | string | no |  | The next page token for the request. |
| `maxResults` | integer | no | range 50..100 | The maximum number of objects to return for the request. |

Response (`GetOutcomesResult`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `outcomes` | list<[Outcome](shapes-1.md#outcome)> |  | The outcomes. |
| `nextToken` | string |  | The next page token for subsequent requests. |

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`InternalServerException`](shapes-1.md#internalserverexception), [`ResourceNotFoundException`](shapes-1.md#resourcenotfoundexception), [`ThrottlingException`](shapes-1.md#throttlingexception), [`ValidationException`](shapes-1.md#validationexception)

### `GetRules`

- Get all rules for a detector (paginated) if `ruleId` and `ruleVersion` are not specified. Gets all rules for the detector and the `ruleId` if present (paginated). Gets a specific rule if both the `ruleId` and the `ruleVersion` are specified.<br>This is a paginated API. Providing null maxResults results in retrieving maximum of 100 records per page. If you provide maxResults the value must be between 50 and 100. To get the next page result, a provide a pagination token from GetRulesResult as part of your request. Null pagination token fetches the records from the beginning.
- HTTP: `POST /` with `X-Amz-Target: AWSHawksNestServiceFacade.GetRules`
- CLI: `aws frauddetector get-rules`
- boto3: `get_rules` (client `frauddetector`)
- IAM actions: `frauddetector:GetRules`
- Paginated: inputToken `nextToken`, outputToken `nextToken`, pageSize `maxResults`

Request (`GetRulesRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `ruleId` | string | no | length 1..64; pattern `^[0-9a-z_-]+$` | The rule ID. |
| `detectorId` | string | yes | length 1..64; pattern `^[0-9a-z_-]+$` | The detector ID. |
| `ruleVersion` | string | no | length 1..5; pattern `^([1-9][0-9]*)$` | The rule version. |
| `nextToken` | string | no |  | The next page token. |
| `maxResults` | integer | no | range 50..100 | The maximum number of rules to return for the request. |

Response (`GetRulesResult`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `ruleDetails` | list<[RuleDetail](shapes-1.md#ruledetail)> |  | The details of the requested rule. |
| `nextToken` | string |  | The next page token to be used in subsequent requests. |

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`InternalServerException`](shapes-1.md#internalserverexception), [`ResourceNotFoundException`](shapes-1.md#resourcenotfoundexception), [`ThrottlingException`](shapes-1.md#throttlingexception), [`ValidationException`](shapes-1.md#validationexception)

### `GetVariables`

- Gets all of the variables or the specific variable. This is a paginated API. Providing null `maxSizePerPage` results in retrieving maximum of 100 records per page. If you provide `maxSizePerPage` the value must be between 50 and 100. To get the next page result, a provide a pagination token from `GetVariablesResult` as part of your request. Null pagination token fetches the records from the beginning.
- HTTP: `POST /` with `X-Amz-Target: AWSHawksNestServiceFacade.GetVariables`
- CLI: `aws frauddetector get-variables`
- boto3: `get_variables` (client `frauddetector`)
- IAM actions: `frauddetector:GetVariables`
- Paginated: inputToken `nextToken`, outputToken `nextToken`, pageSize `maxResults`

Request (`GetVariablesRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `name` | string | no |  | The name of the variable. |
| `nextToken` | string | no |  | The next page token of the get variable request. |
| `maxResults` | integer | no | range 50..100 | The max size per page determined for the get variable request. |

Response (`GetVariablesResult`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `variables` | list<[Variable](shapes-1.md#variable)> |  | The names of the variables returned. |
| `nextToken` | string |  | The next page token to be used in subsequent requests. |

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`InternalServerException`](shapes-1.md#internalserverexception), [`ResourceNotFoundException`](shapes-1.md#resourcenotfoundexception), [`ThrottlingException`](shapes-1.md#throttlingexception), [`ValidationException`](shapes-1.md#validationexception)

### `ListEventPredictions`

- Gets a list of past predictions. The list can be filtered by detector ID, detector version ID, event ID, event type, or by specifying a time period. If filter is not specified, the most recent prediction is returned.<br>For example, the following filter lists all past predictions for `xyz` event type - `{ "eventType":{ "value": "xyz" }” }`<br>This is a paginated API. If you provide a null `maxResults`, this action will retrieve a maximum of 10 records per page. If you provide a `maxResults`, the value must be between 50 and 100. To get the next page results, provide the `nextToken` from the response as part of your request. A null `nextToken` fetches the records from the beginning.
- HTTP: `POST /` with `X-Amz-Target: AWSHawksNestServiceFacade.ListEventPredictions`
- CLI: `aws frauddetector list-event-predictions`
- boto3: `list_event_predictions` (client `frauddetector`)
- IAM actions: `frauddetector:ListEventPredictions`
- Paginated: inputToken `nextToken`, outputToken `nextToken`, pageSize `maxResults`

Request (`ListEventPredictionsRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `eventId` | [FilterCondition](shapes-1.md#filtercondition) | no |  | The event ID. |
| `eventType` | [FilterCondition](shapes-1.md#filtercondition) | no |  | The event type associated with the detector. |
| `detectorId` | [FilterCondition](shapes-1.md#filtercondition) | no |  | The detector ID. |
| `detectorVersionId` | [FilterCondition](shapes-1.md#filtercondition) | no |  | The detector version ID. |
| `predictionTimeRange` | [PredictionTimeRange](shapes-1.md#predictiontimerange) | no |  | The time period for when the predictions were generated. |
| `nextToken` | string | no |  | Identifies the next page of results to return. Use the token to make the call again to retrieve the next page. Keep all other arguments unchanged. Each pagination token expires after 24 hours. |
| `maxResults` | integer | no | range 50..100 | The maximum number of predictions to return for the request. |

Response (`ListEventPredictionsResult`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `eventPredictionSummaries` | list<[EventPredictionSummary](shapes-1.md#eventpredictionsummary)> |  | The summary of the past predictions. |
| `nextToken` | string |  | Identifies the next page of results to return. Use the token to make the call again to retrieve the next page. Keep all other arguments unchanged. Each pagination token expires after 24 hours. |

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`InternalServerException`](shapes-1.md#internalserverexception), [`ThrottlingException`](shapes-1.md#throttlingexception), [`ValidationException`](shapes-1.md#validationexception)

### `ListTagsForResource`

- Lists all tags associated with the resource. This is a paginated API. To get the next page results, provide the pagination token from the response as part of your request. A null pagination token fetches the records from the beginning.
- HTTP: `POST /` with `X-Amz-Target: AWSHawksNestServiceFacade.ListTagsForResource`
- CLI: `aws frauddetector list-tags-for-resource`
- boto3: `list_tags_for_resource` (client `frauddetector`)
- IAM actions: `frauddetector:ListTagsForResource`
- Paginated: inputToken `nextToken`, outputToken `nextToken`, pageSize `maxResults`

Request (`ListTagsForResourceRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `resourceARN` | string | yes | length 1..256; pattern `^arn\:aws[a-z-]{0,15}\:frauddetector\:[a-z0-9-]{3,20}\:[0-9]{12}\:[^\s]{2,128}$` | The ARN that specifies the resource whose tags you want to list. |
| `nextToken` | string | no |  | The next token from the previous results. |
| `maxResults` | integer | no | range 50..50 | The maximum number of objects to return for the request. |

Response (`ListTagsForResourceResult`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `tags` | list<[Tag](shapes-1.md#tag)> | length 0..200 | A collection of key and value pairs. |
| `nextToken` | string |  | The next token for subsequent requests. |

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`ResourceNotFoundException`](shapes-1.md#resourcenotfoundexception), [`ThrottlingException`](shapes-1.md#throttlingexception), [`ValidationException`](shapes-1.md#validationexception)

### `PutDetector`

- Creates or updates a detector.
- HTTP: `POST /` with `X-Amz-Target: AWSHawksNestServiceFacade.PutDetector`
- CLI: `aws frauddetector put-detector`
- boto3: `put_detector` (client `frauddetector`)
- IAM actions: `frauddetector:PutDetector`, `frauddetector:TagResource`

Request (`PutDetectorRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `detectorId` | string | yes | length 1..64; pattern `^[0-9a-z_-]+$` | The detector ID. |
| `description` | string | no | length 1..128 | The description of the detector. |
| `eventTypeName` | string | yes | length 1..64; pattern `^[0-9a-z_-]+$` | The name of the event type. |
| `tags` | list<[Tag](shapes-1.md#tag)> | no | length 0..200 | A collection of key and value pairs. |

Response (`PutDetectorResult`):

(no members)

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`ConflictException`](shapes-1.md#conflictexception), [`InternalServerException`](shapes-1.md#internalserverexception), [`ThrottlingException`](shapes-1.md#throttlingexception), [`ValidationException`](shapes-1.md#validationexception)

### `PutEntityType`

- Creates or updates an entity type. An entity represents who is performing the event. As part of a fraud prediction, you pass the entity ID to indicate the specific entity who performed the event. An entity type classifies the entity. Example classifications include customer, merchant, or account.
- HTTP: `POST /` with `X-Amz-Target: AWSHawksNestServiceFacade.PutEntityType`
- CLI: `aws frauddetector put-entity-type`
- boto3: `put_entity_type` (client `frauddetector`)
- IAM actions: `frauddetector:PutEntityType`, `frauddetector:TagResource`

Request (`PutEntityTypeRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `name` | string | yes | length 1..64; pattern `^[0-9a-z_-]+$` | The name of the entity type. |
| `description` | string | no | length 1..128 | The description. |
| `tags` | list<[Tag](shapes-1.md#tag)> | no | length 0..200 | A collection of key and value pairs. |

Response (`PutEntityTypeResult`):

(no members)

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`ConflictException`](shapes-1.md#conflictexception), [`InternalServerException`](shapes-1.md#internalserverexception), [`ThrottlingException`](shapes-1.md#throttlingexception), [`ValidationException`](shapes-1.md#validationexception)

### `PutEventType`

- Creates or updates an event type. An event is a business activity that is evaluated for fraud risk. With Amazon Fraud Detector, you generate fraud predictions for events. An event type defines the structure for an event sent to Amazon Fraud Detector. This includes the variables sent as part of the event, the entity performing the event (such as a customer), and the labels that classify the event. Example event types include online payment transactions, account registrations, and authentications.
- HTTP: `POST /` with `X-Amz-Target: AWSHawksNestServiceFacade.PutEventType`
- CLI: `aws frauddetector put-event-type`
- boto3: `put_event_type` (client `frauddetector`)
- IAM actions: `frauddetector:PutEventType`, `frauddetector:TagResource`

Request (`PutEventTypeRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `name` | string | yes | length 1..64; pattern `^[0-9a-z_-]+$` | The name. |
| `description` | string | no | length 1..128 | The description of the event type. |
| `eventVariables` | list<string> | yes | length 1.. | The event type variables. |
| `labels` | list<string> | no |  | The event type labels. |
| `entityTypes` | list<string> | yes | length 1.. | The entity type for the event type. Example entity types: customer, merchant, account. |
| `eventIngestion` | [EventIngestion](shapes-1.md#eventingestion) | no |  | Specifies if ingestion is enabled or disabled. |
| `tags` | list<[Tag](shapes-1.md#tag)> | no | length 0..200 | A collection of key and value pairs. |
| `eventOrchestration` | [EventOrchestration](shapes-1.md#eventorchestration) | no |  | Enables or disables event orchestration. If enabled, you can send event predictions to select AWS services for downstream processing of the events. |

Response (`PutEventTypeResult`):

(no members)

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`ConflictException`](shapes-1.md#conflictexception), [`InternalServerException`](shapes-1.md#internalserverexception), [`ThrottlingException`](shapes-1.md#throttlingexception), [`ValidationException`](shapes-1.md#validationexception)

### `PutExternalModel`

- Creates or updates an Amazon SageMaker model endpoint. You can also use this action to update the configuration of the model endpoint, including the IAM role and/or the mapped variables.
- HTTP: `POST /` with `X-Amz-Target: AWSHawksNestServiceFacade.PutExternalModel`
- CLI: `aws frauddetector put-external-model`
- boto3: `put_external_model` (client `frauddetector`)
- IAM actions: `frauddetector:PutExternalModel`, `frauddetector:TagResource`, `iam:PassRole`

Request (`PutExternalModelRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `modelEndpoint` | string | yes | length 1..63; pattern `^[0-9A-Za-z_-]+$` | The model endpoints name. |
| `modelSource` | [ModelSource](shapes-1.md#modelsource) | yes |  | The source of the model. |
| `invokeModelEndpointRoleArn` | string | yes |  | The IAM role used to invoke the model endpoint. |
| `inputConfiguration` | [ModelInputConfiguration](shapes-1.md#modelinputconfiguration) | yes |  | The model endpoint input configuration. |
| `outputConfiguration` | [ModelOutputConfiguration](shapes-1.md#modeloutputconfiguration) | yes |  | The model endpoint output configuration. |
| `modelEndpointStatus` | [ModelEndpointStatus](shapes-1.md#modelendpointstatus) | yes |  | The model endpoint’s status in Amazon Fraud Detector. |
| `tags` | list<[Tag](shapes-1.md#tag)> | no | length 0..200 | A collection of key and value pairs. |

Response (`PutExternalModelResult`):

(no members)

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`ConflictException`](shapes-1.md#conflictexception), [`InternalServerException`](shapes-1.md#internalserverexception), [`ThrottlingException`](shapes-1.md#throttlingexception), [`ValidationException`](shapes-1.md#validationexception)

### `PutKMSEncryptionKey`

- Specifies the KMS key to be used to encrypt content in Amazon Fraud Detector.
- HTTP: `POST /` with `X-Amz-Target: AWSHawksNestServiceFacade.PutKMSEncryptionKey`
- CLI: `aws frauddetector put-kms-encryption-key`
- boto3: `put_kms_encryption_key` (client `frauddetector`)
- IAM actions: `frauddetector:PutKMSEncryptionKey`

Request (`PutKMSEncryptionKeyRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `kmsEncryptionKeyArn` | string | yes | length 7..90; pattern `^DEFAULT\|arn:[a-zA-Z0-9-]+:kms:[a-zA-Z0-9-]+:\d{12}:key\/\w{8}-\w{4}-\w{4}-\w{4}-\w{12}$` | The KMS encryption key ARN.<br>The KMS key must be single-Region key. Amazon Fraud Detector does not support multi-Region KMS key. |

Response (`PutKMSEncryptionKeyResult`):

(no members)

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`ConflictException`](shapes-1.md#conflictexception), [`InternalServerException`](shapes-1.md#internalserverexception), [`ResourceNotFoundException`](shapes-1.md#resourcenotfoundexception), [`ThrottlingException`](shapes-1.md#throttlingexception), [`ValidationException`](shapes-1.md#validationexception)

### `PutLabel`

- Creates or updates label. A label classifies an event as fraudulent or legitimate. Labels are associated with event types and used to train supervised machine learning models in Amazon Fraud Detector.
- HTTP: `POST /` with `X-Amz-Target: AWSHawksNestServiceFacade.PutLabel`
- CLI: `aws frauddetector put-label`
- boto3: `put_label` (client `frauddetector`)
- IAM actions: `frauddetector:PutLabel`, `frauddetector:TagResource`

Request (`PutLabelRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `name` | string | yes | length 1..64; pattern `^[0-9a-z_-]+$` | The label name. |
| `description` | string | no | length 1..128 | The label description. |
| `tags` | list<[Tag](shapes-1.md#tag)> | no | length 0..200 | A collection of key and value pairs. |

Response (`PutLabelResult`):

(no members)

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`ConflictException`](shapes-1.md#conflictexception), [`InternalServerException`](shapes-1.md#internalserverexception), [`ThrottlingException`](shapes-1.md#throttlingexception), [`ValidationException`](shapes-1.md#validationexception)

### `PutOutcome`

- Creates or updates an outcome.
- HTTP: `POST /` with `X-Amz-Target: AWSHawksNestServiceFacade.PutOutcome`
- CLI: `aws frauddetector put-outcome`
- boto3: `put_outcome` (client `frauddetector`)
- IAM actions: `frauddetector:PutOutcome`, `frauddetector:TagResource`

Request (`PutOutcomeRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `name` | string | yes | length 1..64; pattern `^[0-9a-z_-]+$` | The name of the outcome. |
| `description` | string | no | length 1..128 | The outcome description. |
| `tags` | list<[Tag](shapes-1.md#tag)> | no | length 0..200 | A collection of key and value pairs. |

Response (`PutOutcomeResult`):

(no members)

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`ConflictException`](shapes-1.md#conflictexception), [`InternalServerException`](shapes-1.md#internalserverexception), [`ThrottlingException`](shapes-1.md#throttlingexception), [`ValidationException`](shapes-1.md#validationexception)

## Notes

- Source: https://github.com/aws/api-models-aws/blob/5f67801665323ce243c208079783ed895324e99a/models/frauddetector/service/2019-11-15/frauddetector-2019-11-15.json (api-models-aws commit `5f67801665323ce243c208079783ed895324e99a`, 2026-11-30). Generated from the Smithy JSON AST; descriptions are the model's `smithy.api#documentation` converted from HTML (paragraphs and list items joined with `<br>`).
- Source: https://docs.aws.amazon.com/service-authorization/latest/reference/list_frauddetector.html (Service Authorization Reference, retrieved 2026-12-01 as the Markdown twin https://docs.aws.amazon.com/service-authorization/latest/reference/full.md; CC BY-SA 4.0). IAM actions are the "IAM action" entries of the operation in the section "API operations defined by ..."; "not listed" means the documentation does not map the operation.
- Added from the actions table of the Service Authorization Reference: the "API operations defined by" entry does not list these actions, but their own entries in the actions table link to the operation's API Reference page. `PutKMSEncryptionKey`: `frauddetector:PutKMSEncryptionKey` (linked to https://docs.aws.amazon.com/frauddetector/latest/api/API_PutKMSEncryptionKey.html).
- Source: https://github.com/boto/botocore/blob/ba3471b9469e977642d72aea8df476b4dd26b2d1/botocore/data/frauddetector/2019-11-15/service-2.json (botocore 1.44.15: tag object `5fcd9d76a0711fdd02f93b0a402971921fdc2d9d`, commit `ba3471b9469e977642d72aea8df476b4dd26b2d1`; Apache-2.0). boto3 method names are botocore's `xform_name(operation, "_")` for operations present in that file.
- Not published: none for this service. The Service Authorization Reference JSON is used only for a local cross-check (it states no license); it maps no operation that the documentation leaves unmapped.
- Source: https://docs.aws.amazon.com/cli/latest/reference/frauddetector/index.html (AWS CLI v2 command reference 2.42.7, retrieved 2026-12-01). CLI commands are shown only when the reference lists them.

## Related

- [README](README.md)
