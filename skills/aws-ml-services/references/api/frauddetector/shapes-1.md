---
source: https://github.com/aws/api-models-aws/blob/5f67801665323ce243c208079783ed895324e99a/models/frauddetector/service/2019-11-15/frauddetector-2019-11-15.json
---

# Amazon Fraud Detector data types (frauddetector)

## Signature / Usage

Structures, unions, enums and errors referenced by the operations of `frauddetector`.

Snippet taken from https://github.com/aws/api-models-aws/blob/5f67801665323ce243c208079783ed895324e99a/models/frauddetector/service/2019-11-15/frauddetector-2019-11-15.json#L6513-L6523 (shape `Language`, lines 6513-6523 of the model file, verbatim):

```json
    "com.amazonaws.frauddetector#Language": {
      "type": "enum",
      "members": {
        "DETECTORPL": {
          "target": "smithy.api#Unit",
          "traits": {
            "smithy.api#enumValue": "DETECTORPL"
          }
        }
      }
    },
```

## Options / Props

### ATIMetricDataPoint

- Kind: structure
- The Account Takeover Insights (ATI) model performance metrics data points.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `cr` | float | no |  | The challenge rate. This indicates the percentage of login events that the model recommends to challenge such as one-time password, multi-factor authentication, and investigations. |
| `adr` | float | no |  | The anomaly discovery rate. This metric quantifies the percentage of anomalies that can be detected by the model at the selected score threshold. A lower score threshold increases the percentage of anomalies captured by the model, but would also require challenging a larger percentage of login events, leading to a higher customer friction. |
| `threshold` | float | no |  | The model's threshold that specifies an acceptable fraud capture rate. For example, a threshold of 500 means any model score 500 or above is labeled as fraud. |
| `atodr` | float | no |  | The account takeover discovery rate. This metric quantifies the percentage of account compromise events that can be detected by the model at the selected score threshold. This metric is only available if 50 or more entities with at-least one labeled account takeover event is present in the ingested dataset. |

### ATIModelPerformance

- Kind: structure
- The Account Takeover Insights (ATI) model performance score.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `asi` | float | no |  | The anomaly separation index (ASI) score. This metric summarizes the overall ability of the model to separate anomalous activities from the normal behavior. Depending on the business, a large fraction of these anomalous activities can be malicious and correspond to the account takeover attacks. A model with no separability power will have the lowest possible ASI score of 0.5, whereas the a model with a high separability power will have the highest possible ASI score of 1.0 |

### ATITrainingMetricsValue

- Kind: structure
- The Account Takeover Insights (ATI) model training metric details.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `metricDataPoints` | list<[ATIMetricDataPoint](shapes-1.md#atimetricdatapoint)> | no |  | The model's performance metrics data points. |
| `modelPerformance` | [ATIModelPerformance](shapes-1.md#atimodelperformance) | no |  | The model's overall performance scores. |

### AccessDeniedException

- Kind: structure (error, client, HTTP 403)
- An exception indicating Amazon Fraud Detector does not have the needed permissions. This can occur if you submit a request, such as `PutExternalModel`, that specifies a role that is not in your account.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `message` | string | yes |  |  |

### AggregatedLogOddsMetric

- Kind: structure
- The log odds metric details.<br>Account Takeover Insights (ATI) model uses event variables from the login data you provide to continuously calculate a set of variables (aggregated variables) based on historical events. For example, your ATI model might calculate the number of times an user has logged in using the same IP address. In this case, event variables used to derive the aggregated variables are `IP address` and `user`.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `variableNames` | list<string> | yes |  | The names of all the variables. |
| `aggregatedVariablesImportance` | float | yes |  | The relative importance of the variables in the list to the other event variable. |

### AggregatedVariablesImpactExplanation

- Kind: structure
- The details of the impact of aggregated variables on the prediction score.<br>Account Takeover Insights (ATI) model uses the login data you provide to continuously calculate a set of variables (aggregated variables) based on historical events. For example, the model might calculate the number of times an user has logged in using the same IP address. In this case, event variables used to derive the aggregated variables are `IP address` and `user`.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `eventVariableNames` | list<string> | no |  | The names of all the event variables that were used to derive the aggregated variables. |
| `relativeImpact` | string | no |  | The relative impact of the aggregated variables in terms of magnitude on the prediction scores. |
| `logOddsImpact` | float | no |  | The raw, uninterpreted value represented as log-odds of the fraud. These values are usually between -10 to +10, but range from -infinity to +infinity.<br>- A positive value indicates that the variables drove the risk score up.<br>- A negative value indicates that the variables drove the risk score down. |

### AggregatedVariablesImportanceMetrics

- Kind: structure
- The details of the relative importance of the aggregated variables.<br>Account Takeover Insights (ATI) model uses event variables from the login data you provide to continuously calculate a set of variables (aggregated variables) based on historical events. For example, your ATI model might calculate the number of times an user has logged in using the same IP address. In this case, event variables used to derive the aggregated variables are `IP address` and `user`.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `logOddsMetrics` | list<[AggregatedLogOddsMetric](shapes-1.md#aggregatedlogoddsmetric)> | no |  | List of variables' metrics. |

### AllowDenyList

- Kind: structure
- The metadata of a list.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `name` | string | yes | length 1..64; pattern `^[0-9a-z_]+$` | The name of the list. |
| `description` | string | no | length 1..128 | The description of the list. |
| `variableType` | string | no | length 1..64; pattern `^[A-Z_]{1,64}$` | The variable type of the list. |
| `createdTime` | string | no | length 11..30 | The time the list was created. |
| `updatedTime` | string | no | length 11..30 | The time the list was last updated. |
| `arn` | string | no | length 1..256; pattern `^arn\:aws[a-z-]{0,15}\:frauddetector\:[a-z0-9-]{3,20}\:[0-9]{12}\:[^\s]{2,128}$` | The ARN of the list. |

### AsyncJobStatus

- Kind: enum

| Value | Description |
|---|---|
| `IN_PROGRESS_INITIALIZING` |  |
| `IN_PROGRESS` |  |
| `CANCEL_IN_PROGRESS` |  |
| `CANCELED` |  |
| `COMPLETE` |  |
| `FAILED` |  |

### BatchCreateVariableError

- Kind: structure
- Provides the error of the batch create variable API.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `name` | string | no |  | The name. |
| `code` | integer | no | model default `0` | The error code. |
| `message` | string | no |  | The error message. |

### BatchGetVariableError

- Kind: structure
- Provides the error of the batch get variable API.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `name` | string | no |  | The error name. |
| `code` | integer | no | model default `0` | The error code. |
| `message` | string | no |  | The error message. |

### BatchImport

- Kind: structure
- The batch import job details.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `jobId` | string | no | length 1..64; pattern `^[0-9a-z_-]+$` | The ID of the batch import job. |
| `status` | [AsyncJobStatus](shapes-1.md#asyncjobstatus) | no |  | The status of the batch import job. |
| `failureReason` | string | no |  | The reason batch import job failed. |
| `startTime` | string | no | length 11..30 | Timestamp of when the batch import job started. |
| `completionTime` | string | no | length 11..30 | Timestamp of when batch import job completed. |
| `inputPath` | string | no | length 1..512; pattern `^s3:\/\/(.+)$` | The Amazon S3 location of your data file for batch import. |
| `outputPath` | string | no | length 1..512; pattern `^s3:\/\/(.+)$` | The Amazon S3 location of your output file. |
| `eventTypeName` | string | no | length 1..64; pattern `^[0-9a-z_-]+$` | The name of the event type. |
| `iamRoleArn` | string | no | length 1..256; pattern `^arn\:aws[a-z-]{0,15}\:iam\:\:[0-9]{12}\:role\/[^\s]{2,64}$` | The ARN of the IAM role to use for this job request. |
| `arn` | string | no | length 1..256; pattern `^arn\:aws[a-z-]{0,15}\:frauddetector\:[a-z0-9-]{3,20}\:[0-9]{12}\:[^\s]{2,128}$` | The ARN of the batch import job. |
| `processedRecordsCount` | integer | no |  | The number of records processed by batch import job. |
| `failedRecordsCount` | integer | no |  | The number of records that failed to import. |
| `totalRecordsCount` | integer | no |  | The total number of records in the batch import job. |

### BatchPrediction

- Kind: structure
- The batch prediction details.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `jobId` | string | no | length 1..64; pattern `^[0-9a-z_-]+$` | The job ID for the batch prediction. |
| `status` | [AsyncJobStatus](shapes-1.md#asyncjobstatus) | no |  | The batch prediction status. |
| `failureReason` | string | no |  | The reason a batch prediction job failed. |
| `startTime` | string | no | length 11..30 | Timestamp of when the batch prediction job started. |
| `completionTime` | string | no | length 11..30 | Timestamp of when the batch prediction job completed. |
| `lastHeartbeatTime` | string | no | length 11..30 | Timestamp of most recent heartbeat indicating the batch prediction job was making progress. |
| `inputPath` | string | no | length 1..512; pattern `^s3:\/\/(.+)$` | The Amazon S3 location of your training file. |
| `outputPath` | string | no | length 1..512; pattern `^s3:\/\/(.+)$` | The Amazon S3 location of your output file. |
| `eventTypeName` | string | no | length 1..64; pattern `^[0-9a-z_-]+$` | The name of the event type. |
| `detectorName` | string | no | length 1..64; pattern `^[0-9a-z_-]+$` | The name of the detector. |
| `detectorVersion` | string | no | length 3..7; pattern `^[1-9][0-9]{0,3}\.[0-9]{1,2}$` | The detector version. |
| `iamRoleArn` | string | no | length 1..256; pattern `^arn\:aws[a-z-]{0,15}\:iam\:\:[0-9]{12}\:role\/[^\s]{2,64}$` | The ARN of the IAM role to use for this job request. |
| `arn` | string | no | length 1..256; pattern `^arn\:aws[a-z-]{0,15}\:frauddetector\:[a-z0-9-]{3,20}\:[0-9]{12}\:[^\s]{2,128}$` | The ARN of batch prediction job. |
| `processedRecordsCount` | integer | no |  | The number of records processed by the batch prediction job. |
| `totalRecordsCount` | integer | no |  | The total number of records in the batch prediction job. |

### ConflictException

- Kind: structure (error, client, HTTP 409)
- An exception indicating there was a conflict during a delete operation.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `message` | string | yes |  |  |

### DataSource

- Kind: enum

| Value | Description |
|---|---|
| `EVENT` |  |
| `MODEL_SCORE` |  |
| `EXTERNAL_MODEL_SCORE` |  |

### DataType

- Kind: enum

| Value | Description |
|---|---|
| `STRING` |  |
| `INTEGER` |  |
| `FLOAT` |  |
| `BOOLEAN` |  |
| `DATETIME` |  |

### DataValidationMetrics

- Kind: structure
- The model training data validation metrics.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `fileLevelMessages` | list<[FileValidationMessage](shapes-1.md#filevalidationmessage)> | no |  | The file-specific model training data validation messages. |
| `fieldLevelMessages` | list<[FieldValidationMessage](shapes-1.md#fieldvalidationmessage)> | no |  | The field-specific model training validation messages. |

### Detector

- Kind: structure
- The detector.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `detectorId` | string | no | length 1..64; pattern `^[0-9a-z_-]+$` | The detector ID. |
| `description` | string | no | length 1..128 | The detector description. |
| `eventTypeName` | string | no | length 1..64; pattern `^[0-9a-z_-]+$` | The name of the event type. |
| `lastUpdatedTime` | string | no | length 11..30 | Timestamp of when the detector was last updated. |
| `createdTime` | string | no | length 11..30 | Timestamp of when the detector was created. |
| `arn` | string | no | length 1..256; pattern `^arn\:aws[a-z-]{0,15}\:frauddetector\:[a-z0-9-]{3,20}\:[0-9]{12}\:[^\s]{2,128}$` | The detector ARN. |

### DetectorVersionStatus

- Kind: enum

| Value | Description |
|---|---|
| `DRAFT` |  |
| `ACTIVE` |  |
| `INACTIVE` |  |

### DetectorVersionSummary

- Kind: structure
- The summary of the detector version.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `detectorVersionId` | string | no | length 1..5; pattern `^([1-9][0-9]*)$` | The detector version ID. |
| `status` | [DetectorVersionStatus](shapes-1.md#detectorversionstatus) | no |  | The detector version status. |
| `description` | string | no | length 1..128 | The detector version description. |
| `lastUpdatedTime` | string | no | length 11..30 | Timestamp of when the detector version was last updated. |

### Entity

- Kind: structure
- The entity details.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `entityType` | string | yes |  | The entity type. |
| `entityId` | string | yes | length 1..256; pattern `^[0-9A-Za-z_.@+-]+$` | The entity ID. If you do not know the `entityId`, you can pass `unknown`, which is areserved string literal. |

### EntityType

- Kind: structure
- The entity type details.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `name` | string | no |  | The entity type name. |
| `description` | string | no | length 1..128 | The entity type description. |
| `lastUpdatedTime` | string | no | length 11..30 | Timestamp of when the entity type was last updated. |
| `createdTime` | string | no | length 11..30 | Timestamp of when the entity type was created. |
| `arn` | string | no | length 1..256; pattern `^arn\:aws[a-z-]{0,15}\:frauddetector\:[a-z0-9-]{3,20}\:[0-9]{12}\:[^\s]{2,128}$` | The entity type ARN. |

### EvaluatedExternalModel

- Kind: structure
- The details of the external (Amazon Sagemaker) model evaluated for generating predictions.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `modelEndpoint` | string | no |  | The endpoint of the external (Amazon Sagemaker) model. |
| `useEventVariables` | boolean | no |  | Indicates whether event variables were used to generate predictions. |
| `inputVariables` | map<string, string> | no | sensitive | Input variables use for generating predictions. |
| `outputVariables` | map<string, string> | no | sensitive | Output variables. |

### EvaluatedModelVersion

- Kind: structure
- The model version evaluated for generating prediction.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `modelId` | string | no |  | The model ID. |
| `modelVersion` | string | no |  | The model version. |
| `modelType` | string | no |  | The model type.<br>Valid values: `ONLINE_FRAUD_INSIGHTS` \| `TRANSACTION_FRAUD_INSIGHTS` |
| `evaluations` | list<[ModelVersionEvaluation](shapes-1.md#modelversionevaluation)> | no |  | Evaluations generated for the model version. |

### EvaluatedRule

- Kind: structure
- The details of the rule used for evaluating variable values.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `ruleId` | string | no | length 1..64; pattern `^[0-9a-z_-]+$` | The rule ID. |
| `ruleVersion` | string | no | length 1..5; pattern `^([1-9][0-9]*)$` | The rule version. |
| `expression` | string | no | sensitive | The rule expression. |
| `expressionWithValues` | string | no | sensitive | The rule expression value. |
| `outcomes` | list<string> | no |  | The rule outcome. |
| `evaluated` | boolean | no |  | Indicates whether the rule was evaluated. |
| `matched` | boolean | no |  | Indicates whether the rule matched. |

### Event

- Kind: structure
- The event details.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `eventId` | string | no |  | The event ID. |
| `eventTypeName` | string | no |  | The event type. |
| `eventTimestamp` | string | no |  | The timestamp that defines when the event under evaluation occurred. The timestamp must be specified using ISO 8601 standard in UTC. |
| `eventVariables` | map<string, string> | no |  | Names of the event type's variables you defined in Amazon Fraud Detector to represent data elements and their corresponding values for the event you are sending for evaluation. |
| `currentLabel` | string | no |  | The label associated with the event. |
| `labelTimestamp` | string | no |  | The timestamp associated with the label to update. The timestamp must be specified using ISO 8601 standard in UTC. |
| `entities` | list<[Entity](shapes-1.md#entity)> | no |  | The event entities. |

### EventIngestion

- Kind: enum

| Value | Description |
|---|---|
| `ENABLED` |  |
| `DISABLED` |  |

### EventOrchestration

- Kind: structure
- The event orchestration status.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `eventBridgeEnabled` | boolean | yes |  | Specifies if event orchestration is enabled through Amazon EventBridge. |

### EventPredictionSummary

- Kind: structure
- Information about the summary of an event prediction.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `eventId` | string | no | length 1..64; pattern `^[0-9a-z_-]+$` | The event ID. |
| `eventTypeName` | string | no | length 1..64; pattern `^[0-9a-z_-]+$` | The event type. |
| `eventTimestamp` | string | no | length 11..30 | The timestamp of the event. |
| `predictionTimestamp` | string | no | length 11..30 | The timestamp when the prediction was generated. |
| `detectorId` | string | no | length 1..64; pattern `^[0-9a-z_-]+$` | The detector ID. |
| `detectorVersionId` | string | no | length 1..5; pattern `^([1-9][0-9]*)$` | The detector version ID. |

### EventType

- Kind: structure
- The event type details.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `name` | string | no |  | The event type name. |
| `description` | string | no | length 1..128 | The event type description. |
| `eventVariables` | list<string> | no |  | The event type event variables. |
| `labels` | list<string> | no |  | The event type labels. |
| `entityTypes` | list<string> | no | length 1.. | The event type entity types. |
| `eventIngestion` | [EventIngestion](shapes-1.md#eventingestion) | no |  | If `Enabled`, Amazon Fraud Detector stores event data when you generate a prediction and uses that data to update calculated variables in near real-time. Amazon Fraud Detector uses this data, known as `INGESTED_EVENTS`, to train your model and improve fraud predictions. |
| `ingestedEventStatistics` | [IngestedEventStatistics](shapes-1.md#ingestedeventstatistics) | no |  | Data about the stored events. |
| `lastUpdatedTime` | string | no | length 11..30 | Timestamp of when the event type was last updated. |
| `createdTime` | string | no | length 11..30 | Timestamp of when the event type was created. |
| `arn` | string | no | length 1..256; pattern `^arn\:aws[a-z-]{0,15}\:frauddetector\:[a-z0-9-]{3,20}\:[0-9]{12}\:[^\s]{2,128}$` | The entity type ARN. |
| `eventOrchestration` | [EventOrchestration](shapes-1.md#eventorchestration) | no |  | The event orchestration status. |

### EventVariableSummary

- Kind: structure
- Information about the summary of an event variable that was evaluated for generating prediction.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `name` | string | no | sensitive | The event variable name. |
| `value` | string | no | sensitive | The value of the event variable. |
| `source` | string | no | sensitive | The event variable source. |

### ExternalEventsDetail

- Kind: structure
- Details for the external events data used for model version training.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `dataLocation` | string | yes | length 1..512; pattern `^s3:\/\/(.+)$` | The Amazon S3 bucket location for the data. |
| `dataAccessRoleArn` | string | yes | length 1..256; pattern `^arn\:aws[a-z-]{0,15}\:iam\:\:[0-9]{12}\:role\/[^\s]{2,64}$` | The ARN of the role that provides Amazon Fraud Detector access to the data location. |

### ExternalModel

- Kind: structure
- The Amazon SageMaker model.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `modelEndpoint` | string | no |  | The Amazon SageMaker model endpoints. |
| `modelSource` | [ModelSource](shapes-1.md#modelsource) | no |  | The source of the model. |
| `invokeModelEndpointRoleArn` | string | no |  | The role used to invoke the model. |
| `inputConfiguration` | [ModelInputConfiguration](shapes-1.md#modelinputconfiguration) | no |  | The input configuration. |
| `outputConfiguration` | [ModelOutputConfiguration](shapes-1.md#modeloutputconfiguration) | no |  | The output configuration. |
| `modelEndpointStatus` | [ModelEndpointStatus](shapes-1.md#modelendpointstatus) | no |  | The Amazon Fraud Detector status for the external model endpoint |
| `lastUpdatedTime` | string | no | length 11..30 | Timestamp of when the model was last updated. |
| `createdTime` | string | no | length 11..30 | Timestamp of when the model was last created. |
| `arn` | string | no | length 1..256; pattern `^arn\:aws[a-z-]{0,15}\:frauddetector\:[a-z0-9-]{3,20}\:[0-9]{12}\:[^\s]{2,128}$` | The model ARN. |

### ExternalModelOutputs

- Kind: structure
- The fraud prediction scores from Amazon SageMaker model.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `externalModel` | [ExternalModelSummary](shapes-1.md#externalmodelsummary) | no |  | The Amazon SageMaker model. |
| `outputs` | map<string, string> | no |  | The fraud prediction scores from Amazon SageMaker model. |

### ExternalModelSummary

- Kind: structure
- The Amazon SageMaker model.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `modelEndpoint` | string | no |  | The endpoint of the Amazon SageMaker model. |
| `modelSource` | [ModelSource](shapes-1.md#modelsource) | no |  | The source of the model. |

### FieldValidationMessage

- Kind: structure
- The message details.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `fieldName` | string | no |  | The field name. |
| `identifier` | string | no |  | The message ID. |
| `title` | string | no |  | The message title. |
| `content` | string | no |  | The message content. |
| `type` | string | no |  | The message type. |

### FileValidationMessage

- Kind: structure
- The message details.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `title` | string | no |  | The message title. |
| `content` | string | no |  | The message content. |
| `type` | string | no |  | The message type. |

### FilterCondition

- Kind: structure
- A conditional statement for filtering a list of past predictions.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `value` | string | no | length 1..256; pattern `^[0-9A-Za-z_-]+$` | A statement containing a resource property and a value to specify filter condition. |

### IngestedEventStatistics

- Kind: structure
- Data about the stored events.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `numberOfEvents` | long | no |  | The number of stored events. |
| `eventDataSizeInBytes` | long | no |  | The total size of the stored events. |
| `leastRecentEvent` | string | no | length 11..30 | The oldest stored event. |
| `mostRecentEvent` | string | no | length 11..30 | The newest stored event. |
| `lastUpdatedTime` | string | no | length 11..30 | Timestamp of when the stored event was last updated. |

### IngestedEventsDetail

- Kind: structure
- The details of the ingested event.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `ingestedEventsTimeWindow` | [IngestedEventsTimeWindow](shapes-1.md#ingestedeventstimewindow) | yes |  | The start and stop time of the ingested events. |

### IngestedEventsTimeWindow

- Kind: structure
- The start and stop time of the ingested events.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `startTime` | string | yes | length 11..30 | Timestamp of the first ingensted event. |
| `endTime` | string | yes | length 11..30 | Timestamp of the final ingested event. |

### InternalServerException

- Kind: structure (error, server, HTTP 500)
- An exception indicating an internal server error.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `message` | string | yes |  |  |

### KMSKey

- Kind: structure
- The KMS key details.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `kmsEncryptionKeyArn` | string | no | length 7..90; pattern `^DEFAULT\|arn:[a-zA-Z0-9-]+:kms:[a-zA-Z0-9-]+:\d{12}:key\/\w{8}-\w{4}-\w{4}-\w{4}-\w{12}$` | The encryption key ARN. |

### Label

- Kind: structure
- The label details.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `name` | string | no |  | The label name. |
| `description` | string | no | length 1..128 | The label description. |
| `lastUpdatedTime` | string | no | length 11..30 | Timestamp of when the label was last updated. |
| `createdTime` | string | no | length 11..30 | Timestamp of when the event type was created. |
| `arn` | string | no | length 1..256; pattern `^arn\:aws[a-z-]{0,15}\:frauddetector\:[a-z0-9-]{3,20}\:[0-9]{12}\:[^\s]{2,128}$` | The label ARN. |

### LabelSchema

- Kind: structure
- The label schema.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `labelMapper` | map<string, list<string>> | no |  | The label mapper maps the Amazon Fraud Detector supported model classification labels (`FRAUD`, `LEGIT`) to the appropriate event type labels. For example, if "`FRAUD`" and "`LEGIT`" are Amazon Fraud Detector supported labels, this mapper could be: `{"FRAUD" => ["0"]`, `"LEGIT" => ["1"]}` or `{"FRAUD" => ["false"]`, `"LEGIT" => ["true"]}` or `{"FRAUD" => ["fraud", "abuse"]`, `"LEGIT" => ["legit", "safe"]}`. The value part of the mapper is a list, because you may have multiple label variants from your event type for a single Amazon Fraud Detector label. |
| `unlabeledEventsTreatment` | [UnlabeledEventsTreatment](shapes-1.md#unlabeledeventstreatment) | no |  | The action to take for unlabeled events.<br>- Use `IGNORE` if you want the unlabeled events to be ignored. This is recommended when the majority of the events in the dataset are labeled.<br>- Use `FRAUD` if you want to categorize all unlabeled events as “Fraud”. This is recommended when most of the events in your dataset are fraudulent.<br>- Use `LEGIT` if you want to categorize all unlabeled events as “Legit”. This is recommended when most of the events in your dataset are legitimate.<br>- Use `AUTO` if you want Amazon Fraud Detector to decide how to use the unlabeled data. This is recommended when there is significant unlabeled events in the dataset.<br>By default, Amazon Fraud Detector ignores the unlabeled data. |

### Language

- Kind: enum

| Value | Description |
|---|---|
| `DETECTORPL` |  |

### ListUpdateMode

- Kind: enum

| Value | Description |
|---|---|
| `REPLACE` |  |
| `APPEND` |  |
| `REMOVE` |  |

### LogOddsMetric

- Kind: structure
- The log odds metric details.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `variableName` | string | yes |  | The name of the variable. |
| `variableType` | string | yes |  | The type of variable. |
| `variableImportance` | float | yes |  | The relative importance of the variable. For more information, see [Model variable importance](https://docs.aws.amazon.com/frauddetector/latest/ug/model-variable-importance.html). |

### MetricDataPoint

- Kind: structure
- Model performance metrics data points.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `fpr` | float | no |  | The false positive rate. This is the percentage of total legitimate events that are incorrectly predicted as fraud. |
| `precision` | float | no |  | The percentage of fraud events correctly predicted as fraudulent as compared to all events predicted as fraudulent. |
| `tpr` | float | no |  | The true positive rate. This is the percentage of total fraud the model detects. Also known as capture rate. |
| `threshold` | float | no |  | The model threshold that specifies an acceptable fraud capture rate. For example, a threshold of 500 means any model score 500 or above is labeled as fraud. |

### Model

- Kind: structure
- The model.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `modelId` | string | no | length 1..64; pattern `^[0-9a-z_]+$` | The model ID. |
| `modelType` | [ModelTypeEnum](shapes-1.md#modeltypeenum) | no |  | The model type. |
| `description` | string | no | length 1..128 | The model description. |
| `eventTypeName` | string | no |  | The name of the event type. |
| `createdTime` | string | no | length 11..30 | Timestamp of when the model was created. |
| `lastUpdatedTime` | string | no | length 11..30 | Timestamp of last time the model was updated. |
| `arn` | string | no | length 1..256; pattern `^arn\:aws[a-z-]{0,15}\:frauddetector\:[a-z0-9-]{3,20}\:[0-9]{12}\:[^\s]{2,128}$` | The ARN of the model. |

### ModelEndpointDataBlob

- Kind: structure
- A pre-formed Amazon SageMaker model input you can include if your detector version includes an imported Amazon SageMaker model endpoint with pass-through input configuration.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `byteBuffer` | blob | no |  | The byte buffer of the Amazon SageMaker model endpoint input data blob. |
| `contentType` | string | no | length 1..1024 | The content type of the Amazon SageMaker model endpoint input data blob. |

### ModelEndpointStatus

- Kind: enum

| Value | Description |
|---|---|
| `ASSOCIATED` |  |
| `DISSOCIATED` |  |

### ModelInputConfiguration

- Kind: structure
- The Amazon SageMaker model input configuration.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `eventTypeName` | string | no | length 1..64; pattern `^[0-9a-z_-]+$` | The event type name. |
| `format` | [ModelInputDataFormat](shapes-1.md#modelinputdataformat) | no |  | The format of the model input configuration. The format differs depending on if it is passed through to SageMaker or constructed by Amazon Fraud Detector. |
| `useEventVariables` | boolean | yes |  | The event variables. |
| `jsonInputTemplate` | string | no | length 1..2000 | Template for constructing the JSON input-data sent to SageMaker. At event-evaluation, the placeholders for variable names in the template will be replaced with the variable values before being sent to SageMaker. |
| `csvInputTemplate` | string | no | length 1..2000 | Template for constructing the CSV input-data sent to SageMaker. At event-evaluation, the placeholders for variable-names in the template will be replaced with the variable values before being sent to SageMaker. |

### ModelInputDataFormat

- Kind: enum

| Value | Description |
|---|---|
| `TEXT_CSV` |  |
| `APPLICATION_JSON` |  |

### ModelOutputConfiguration

- Kind: structure
- Provides the Amazon Sagemaker model output configuration.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `format` | [ModelOutputDataFormat](shapes-1.md#modeloutputdataformat) | yes |  | The format of the model output configuration. |
| `jsonKeyToVariableMap` | map<string, string> | no |  | A map of JSON keys in response from SageMaker to the Amazon Fraud Detector variables. |
| `csvIndexToVariableMap` | map<string, string> | no |  | A map of CSV index values in the SageMaker response to the Amazon Fraud Detector variables. |

### ModelOutputDataFormat

- Kind: enum

| Value | Description |
|---|---|
| `TEXT_CSV` |  |
| `APPLICATION_JSONLINES` |  |

### ModelScores

- Kind: structure
- The fraud prediction scores.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `modelVersion` | [ModelVersion](shapes-1.md#modelversion) | no |  | The model version. |
| `scores` | map<string, float> | no |  | The model's fraud prediction scores. |

### ModelSource

- Kind: enum

| Value | Description |
|---|---|
| `SAGEMAKER` |  |

### ModelTypeEnum

- Kind: enum

| Value | Description |
|---|---|
| `ONLINE_FRAUD_INSIGHTS` |  |
| `TRANSACTION_FRAUD_INSIGHTS` |  |
| `ACCOUNT_TAKEOVER_INSIGHTS` |  |

### ModelVersion

- Kind: structure
- The model version.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `modelId` | string | yes | length 1..64; pattern `^[0-9a-z_]+$` | The model ID. |
| `modelType` | [ModelTypeEnum](shapes-1.md#modeltypeenum) | yes |  | The model type. |
| `modelVersionNumber` | string | yes | length 3..7; pattern `^[1-9][0-9]{0,3}\.[0-9]{1,2}$` | The model version number. |
| `arn` | string | no | length 1..256; pattern `^arn\:aws[a-z-]{0,15}\:frauddetector\:[a-z0-9-]{3,20}\:[0-9]{12}\:[^\s]{2,128}$` | The model version ARN. |

### ModelVersionDetail

- Kind: structure
- The details of the model version.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `modelId` | string | no | length 1..64; pattern `^[0-9a-z_]+$` | The model ID. |
| `modelType` | [ModelTypeEnum](shapes-1.md#modeltypeenum) | no |  | The model type. |
| `modelVersionNumber` | string | no | length 3..7; pattern `^[1-9][0-9]{0,3}\.[0-9]{1,2}$` | The model version number. |
| `status` | string | no |  | The status of the model version. |
| `trainingDataSource` | [TrainingDataSourceEnum](shapes-1.md#trainingdatasourceenum) | no |  | The model version training data source. |
| `trainingDataSchema` | [TrainingDataSchema](shapes-1.md#trainingdataschema) | no |  | The training data schema. |
| `externalEventsDetail` | [ExternalEventsDetail](shapes-1.md#externaleventsdetail) | no |  | The external events data details. This will be populated if the `trainingDataSource` for the model version is specified as `EXTERNAL_EVENTS`. |
| `ingestedEventsDetail` | [IngestedEventsDetail](shapes-1.md#ingestedeventsdetail) | no |  | The ingested events data details. This will be populated if the `trainingDataSource` for the model version is specified as `INGESTED_EVENTS`. |
| `trainingResult` | [TrainingResult](shapes-1.md#trainingresult) | no |  | The training results. |
| `lastUpdatedTime` | string | no | length 11..30 | The timestamp when the model was last updated. |
| `createdTime` | string | no | length 11..30 | The timestamp when the model was created. |
| `arn` | string | no | length 1..256; pattern `^arn\:aws[a-z-]{0,15}\:frauddetector\:[a-z0-9-]{3,20}\:[0-9]{12}\:[^\s]{2,128}$` | The model version ARN. |
| `trainingResultV2` | [TrainingResultV2](shapes-1.md#trainingresultv2) | no |  | The training result details. The details include the relative importance of the variables. |

### ModelVersionEvaluation

- Kind: structure
- The model version evalutions.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `outputVariableName` | string | no |  | The output variable name. |
| `evaluationScore` | string | no |  | The evaluation score generated for the model version. |
| `predictionExplanations` | [PredictionExplanations](shapes-1.md#predictionexplanations) | no |  | The prediction explanations generated for the model version. |

### ModelVersionStatus

- Kind: enum

| Value | Description |
|---|---|
| `ACTIVE` |  |
| `INACTIVE` |  |
| `TRAINING_CANCELLED` |  |

### OFIMetricDataPoint

- Kind: structure
- The Online Fraud Insights (OFI) model performance metrics data points.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `fpr` | float | no |  | The false positive rate. This is the percentage of total legitimate events that are incorrectly predicted as fraud. |
| `precision` | float | no |  | The percentage of fraud events correctly predicted as fraudulent as compared to all events predicted as fraudulent. |
| `tpr` | float | no |  | The true positive rate. This is the percentage of total fraud the model detects. Also known as capture rate. |
| `threshold` | float | no |  | The model threshold that specifies an acceptable fraud capture rate. For example, a threshold of 500 means any model score 500 or above is labeled as fraud. |

### OFIModelPerformance

- Kind: structure
- The Online Fraud Insights (OFI) model performance score.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `auc` | float | no |  | The area under the curve (auc). This summarizes the total positive rate (tpr) and false positive rate (FPR) across all possible model score thresholds. |
| `uncertaintyRange` | [UncertaintyRange](shapes-1.md#uncertaintyrange) | no |  | Indicates the range of area under curve (auc) expected from the OFI model. A range greater than 0.1 indicates higher model uncertainity. |

### OFITrainingMetricsValue

- Kind: structure
- The Online Fraud Insights (OFI) model training metric details.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `metricDataPoints` | list<[OFIMetricDataPoint](shapes-1.md#ofimetricdatapoint)> | no |  | The model's performance metrics data points. |
| `modelPerformance` | [OFIModelPerformance](shapes-1.md#ofimodelperformance) | no |  | The model's overall performance score. |

### Outcome

- Kind: structure
- The outcome.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `name` | string | no | length 1..64; pattern `^[0-9a-z_-]+$` | The outcome name. |
| `description` | string | no | length 1..128 | The outcome description. |
| `lastUpdatedTime` | string | no | length 11..30 | The timestamp when the outcome was last updated. |
| `createdTime` | string | no | length 11..30 | The timestamp when the outcome was created. |
| `arn` | string | no | length 1..256; pattern `^arn\:aws[a-z-]{0,15}\:frauddetector\:[a-z0-9-]{3,20}\:[0-9]{12}\:[^\s]{2,128}$` | The outcome ARN. |

### PredictionExplanations

- Kind: structure
- The prediction explanations that provide insight into how each event variable impacted the model version's fraud prediction score.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `variableImpactExplanations` | list<[VariableImpactExplanation](shapes-1.md#variableimpactexplanation)> | no |  | The details of the event variable's impact on the prediction score. |
| `aggregatedVariablesImpactExplanations` | list<[AggregatedVariablesImpactExplanation](shapes-1.md#aggregatedvariablesimpactexplanation)> | no |  | The details of the aggregated variables impact on the prediction score.<br>Account Takeover Insights (ATI) model uses event variables from the login data you provide to continuously calculate a set of variables (aggregated variables) based on historical events. For example, your ATI model might calculate the number of times an user has logged in using the same IP address. In this case, event variables used to derive the aggregated variables are `IP address` and `user`. |

### PredictionTimeRange

- Kind: structure
- The time period for when the predictions were generated.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `startTime` | string | yes | length 11..30 | The start time of the time period for when the predictions were generated. |
| `endTime` | string | yes | length 11..30 | The end time of the time period for when the predictions were generated. |

### ResourceNotFoundException

- Kind: structure (error, client, HTTP 404)
- An exception indicating the specified resource was not found.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `message` | string | yes |  |  |

### ResourceUnavailableException

- Kind: structure (error, client, HTTP 409)
- An exception indicating that the attached customer-owned (external) model threw an exception when Amazon Fraud Detector invoked the model.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `message` | string | no |  |  |

### Rule

- Kind: structure
- A rule.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `detectorId` | string | yes | length 1..64; pattern `^[0-9a-z_-]+$` | The detector for which the rule is associated. |
| `ruleId` | string | yes | length 1..64; pattern `^[0-9a-z_-]+$` | The rule ID. |
| `ruleVersion` | string | yes | length 1..5; pattern `^([1-9][0-9]*)$` | The rule version. |

### RuleDetail

- Kind: structure
- The details of the rule.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `ruleId` | string | no | length 1..64; pattern `^[0-9a-z_-]+$` | The rule ID. |
| `description` | string | no | length 1..128 | The rule description. |
| `detectorId` | string | no | length 1..64; pattern `^[0-9a-z_-]+$` | The detector for which the rule is associated. |
| `ruleVersion` | string | no | length 1..5; pattern `^([1-9][0-9]*)$` | The rule version. |
| `expression` | string | no | length 1..4096; sensitive | The rule expression. |
| `language` | [Language](shapes-1.md#language) | no |  | The rule language. |
| `outcomes` | list<string> | no | length 1.. | The rule outcomes. |
| `lastUpdatedTime` | string | no | length 11..30 | Timestamp of the last time the rule was updated. |
| `createdTime` | string | no | length 11..30 | The timestamp of when the rule was created. |
| `arn` | string | no | length 1..256; pattern `^arn\:aws[a-z-]{0,15}\:frauddetector\:[a-z0-9-]{3,20}\:[0-9]{12}\:[^\s]{2,128}$` | The rule ARN. |

### RuleExecutionMode

- Kind: enum

| Value | Description |
|---|---|
| `ALL_MATCHED` |  |
| `FIRST_MATCHED` |  |

### RuleResult

- Kind: structure
- The rule results.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `ruleId` | string | no |  | The rule ID that was matched, based on the rule execution mode. |
| `outcomes` | list<string> | no |  | The outcomes of the matched rule, based on the rule execution mode. |

### TFIMetricDataPoint

- Kind: structure
- The performance metrics data points for Transaction Fraud Insights (TFI) model.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `fpr` | float | no |  | The false positive rate. This is the percentage of total legitimate events that are incorrectly predicted as fraud. |
| `precision` | float | no |  | The percentage of fraud events correctly predicted as fraudulent as compared to all events predicted as fraudulent. |
| `tpr` | float | no |  | The true positive rate. This is the percentage of total fraud the model detects. Also known as capture rate. |
| `threshold` | float | no |  | The model threshold that specifies an acceptable fraud capture rate. For example, a threshold of 500 means any model score 500 or above is labeled as fraud. |

### TFIModelPerformance

- Kind: structure
- The Transaction Fraud Insights (TFI) model performance score.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `auc` | float | no |  | The area under the curve (auc). This summarizes the total positive rate (tpr) and false positive rate (FPR) across all possible model score thresholds. |
| `uncertaintyRange` | [UncertaintyRange](shapes-1.md#uncertaintyrange) | no |  | Indicates the range of area under curve (auc) expected from the TFI model. A range greater than 0.1 indicates higher model uncertainity. |

### TFITrainingMetricsValue

- Kind: structure
- The Transaction Fraud Insights (TFI) model training metric details.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `metricDataPoints` | list<[TFIMetricDataPoint](shapes-1.md#tfimetricdatapoint)> | no |  | The model's performance metrics data points. |
| `modelPerformance` | [TFIModelPerformance](shapes-1.md#tfimodelperformance) | no |  | The model performance score. |

### Tag

- Kind: structure
- A key and value pair.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `key` | string | yes | length 1..128; pattern `^([\p{L}\p{Z}\p{N}_.:/=+\-@]*)$` | A tag key. |
| `value` | string | yes | length 0..256 | A value assigned to a tag key. |

### ThrottlingException

- Kind: structure (error, client, HTTP 429)
- An exception indicating a throttling error.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `message` | string | yes |  |  |

### TrainingDataSchema

- Kind: structure
- The training data schema.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `modelVariables` | list<string> | yes |  | The training data schema variables. |
| `labelSchema` | [LabelSchema](shapes-1.md#labelschema) | no |  |  |

### TrainingDataSourceEnum

- Kind: enum

| Value | Description |
|---|---|
| `EXTERNAL_EVENTS` |  |
| `INGESTED_EVENTS` |  |

### TrainingMetrics

- Kind: structure
- The training metric details.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `auc` | float | no |  | The area under the curve. This summarizes true positive rate (TPR) and false positive rate (FPR) across all possible model score thresholds. A model with no predictive power has an AUC of 0.5, whereas a perfect model has a score of 1.0. |
| `metricDataPoints` | list<[MetricDataPoint](shapes-1.md#metricdatapoint)> | no |  | The data points details. |

### TrainingMetricsV2

- Kind: structure
- The training metrics details.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `ofi` | [OFITrainingMetricsValue](shapes-1.md#ofitrainingmetricsvalue) | no |  | The Online Fraud Insights (OFI) model training metric details. |
| `tfi` | [TFITrainingMetricsValue](shapes-1.md#tfitrainingmetricsvalue) | no |  | The Transaction Fraud Insights (TFI) model training metric details. |
| `ati` | [ATITrainingMetricsValue](shapes-1.md#atitrainingmetricsvalue) | no |  | The Account Takeover Insights (ATI) model training metric details. |

### TrainingResult

- Kind: structure
- The training result details.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `dataValidationMetrics` | [DataValidationMetrics](shapes-1.md#datavalidationmetrics) | no |  | The validation metrics. |
| `trainingMetrics` | [TrainingMetrics](shapes-1.md#trainingmetrics) | no |  | The training metric details. |
| `variableImportanceMetrics` | [VariableImportanceMetrics](shapes-1.md#variableimportancemetrics) | no |  | The variable importance metrics. |

### TrainingResultV2

- Kind: structure
- The training result details.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `dataValidationMetrics` | [DataValidationMetrics](shapes-1.md#datavalidationmetrics) | no |  |  |
| `trainingMetricsV2` | [TrainingMetricsV2](shapes-1.md#trainingmetricsv2) | no |  | The training metric details. |
| `variableImportanceMetrics` | [VariableImportanceMetrics](shapes-1.md#variableimportancemetrics) | no |  |  |
| `aggregatedVariablesImportanceMetrics` | [AggregatedVariablesImportanceMetrics](shapes-1.md#aggregatedvariablesimportancemetrics) | no |  | The variable importance metrics of the aggregated variables.<br>Account Takeover Insights (ATI) model uses event variables from the login data you provide to continuously calculate a set of variables (aggregated variables) based on historical events. For example, your ATI model might calculate the number of times an user has logged in using the same IP address. In this case, event variables used to derive the aggregated variables are `IP address` and `user`. |

### UncertaintyRange

- Kind: structure
- Range of area under curve (auc) expected from the model. A range greater than 0.1 indicates higher model uncertainity. A range is the difference between upper and lower bound of auc.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `lowerBoundValue` | float | yes |  | The lower bound value of the area under curve (auc). |
| `upperBoundValue` | float | yes |  | The upper bound value of the area under curve (auc). |

### UnlabeledEventsTreatment

- Kind: enum

| Value | Description |
|---|---|
| `IGNORE` |  |
| `FRAUD` |  |
| `LEGIT` |  |
| `AUTO` |  |

### ValidationException

- Kind: structure (error, client, HTTP 400)
- An exception indicating a specified value is not allowed.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `message` | string | yes |  |  |

### Variable

- Kind: structure
- The variable.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `name` | string | no |  | The name of the variable. |
| `dataType` | [DataType](shapes-1.md#datatype) | no |  | The data type of the variable. For more information see [Variable types](https://docs.aws.amazon.com/frauddetector/latest/ug/create-a-variable.html#variable-types). |
| `dataSource` | [DataSource](shapes-1.md#datasource) | no |  | The data source of the variable. |
| `defaultValue` | string | no |  | The default value of the variable. |
| `description` | string | no |  | The description of the variable. |
| `variableType` | string | no |  | The variable type of the variable.<br>Valid Values: `AUTH_CODE \| AVS \| BILLING_ADDRESS_L1 \| BILLING_ADDRESS_L2 \| BILLING_CITY \| BILLING_COUNTRY \| BILLING_NAME \| BILLING_PHONE \| BILLING_STATE \| BILLING_ZIP \| CARD_BIN \| CATEGORICAL \| CURRENCY_CODE \| EMAIL_ADDRESS \| FINGERPRINT \| FRAUD_LABEL \| FREE_FORM_TEXT \| IP_ADDRESS \| NUMERIC \| ORDER_ID \| PAYMENT_TYPE \| PHONE_NUMBER \| PRICE \| PRODUCT_CATEGORY \| SHIPPING_ADDRESS_L1 \| SHIPPING_ADDRESS_L2 \| SHIPPING_CITY \| SHIPPING_COUNTRY \| SHIPPING_NAME \| SHIPPING_PHONE \| SHIPPING_STATE \| SHIPPING_ZIP \| USERAGENT` |
| `lastUpdatedTime` | string | no | length 11..30 | The time when variable was last updated. |
| `createdTime` | string | no | length 11..30 | The time when the variable was created. |
| `arn` | string | no | length 1..256; pattern `^arn\:aws[a-z-]{0,15}\:frauddetector\:[a-z0-9-]{3,20}\:[0-9]{12}\:[^\s]{2,128}$` | The ARN of the variable. |

### VariableEntry

- Kind: structure
- A variable in the list of variables for the batch create variable request.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `name` | string | no |  | The name of the variable. |
| `dataType` | string | no |  | The data type of the variable. |
| `dataSource` | string | no |  | The data source of the variable. |
| `defaultValue` | string | no |  | The default value of the variable. |
| `description` | string | no |  | The description of the variable. |
| `variableType` | string | no |  | The type of the variable. For more information see [Variable types](https://docs.aws.amazon.com/frauddetector/latest/ug/create-a-variable.html#variable-types).<br>Valid Values: `AUTH_CODE \| AVS \| BILLING_ADDRESS_L1 \| BILLING_ADDRESS_L2 \| BILLING_CITY \| BILLING_COUNTRY \| BILLING_NAME \| BILLING_PHONE \| BILLING_STATE \| BILLING_ZIP \| CARD_BIN \| CATEGORICAL \| CURRENCY_CODE \| EMAIL_ADDRESS \| FINGERPRINT \| FRAUD_LABEL \| FREE_FORM_TEXT \| IP_ADDRESS \| NUMERIC \| ORDER_ID \| PAYMENT_TYPE \| PHONE_NUMBER \| PRICE \| PRODUCT_CATEGORY \| SHIPPING_ADDRESS_L1 \| SHIPPING_ADDRESS_L2 \| SHIPPING_CITY \| SHIPPING_COUNTRY \| SHIPPING_NAME \| SHIPPING_PHONE \| SHIPPING_STATE \| SHIPPING_ZIP \| USERAGENT` |

### VariableImpactExplanation

- Kind: structure
- The details of the event variable's impact on the prediction score.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `eventVariableName` | string | no |  | The event variable name. |
| `relativeImpact` | string | no |  | The event variable's relative impact in terms of magnitude on the prediction scores. The relative impact values consist of a numerical rating (0-5, 5 being the highest) and direction (increased/decreased) impact of the fraud risk. |
| `logOddsImpact` | float | no |  | The raw, uninterpreted value represented as log-odds of the fraud. These values are usually between -10 to +10, but range from - infinity to + infinity.<br>- A positive value indicates that the variable drove the risk score up.<br>- A negative value indicates that the variable drove the risk score down. |

### VariableImportanceMetrics

- Kind: structure
- The variable importance metrics details.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `logOddsMetrics` | list<[LogOddsMetric](shapes-1.md#logoddsmetric)> | no |  | List of variable metrics. |

## Notes

- Source: https://github.com/aws/api-models-aws/blob/5f67801665323ce243c208079783ed895324e99a/models/frauddetector/service/2019-11-15/frauddetector-2019-11-15.json (api-models-aws commit `5f67801665323ce243c208079783ed895324e99a`, 2026-11-30).

## Related

- [README](README.md)
