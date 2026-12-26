---
source: https://github.com/aws/api-models-aws/blob/5f67801665323ce243c208079783ed895324e99a/models/lookoutequipment/service/2020-12-15/lookoutequipment-2020-12-15.json
---

# Amazon Lookout for Equipment data types (lookoutequipment)

## Signature / Usage

Structures, unions, enums and errors referenced by the operations of `lookoutequipment`.

Snippet taken from https://github.com/aws/api-models-aws/blob/5f67801665323ce243c208079783ed895324e99a/models/lookoutequipment/service/2020-12-15/lookoutequipment-2020-12-15.json#L1988-L2001 (shape `DataPreProcessingConfiguration`, lines 1988-2001 of the model file, verbatim):

```json
    "com.amazonaws.lookoutequipment#DataPreProcessingConfiguration": {
      "type": "structure",
      "members": {
        "TargetSamplingRate": {
          "target": "com.amazonaws.lookoutequipment#TargetSamplingRate",
          "traits": {
            "smithy.api#documentation": "<p>The sampling rate of the data after post processing by Amazon Lookout for Equipment. For example, if you\n         provide data that has been collected at a 1 second level and you want the system to\n         resample the data at a 1 minute rate before training, the <code>TargetSamplingRate</code>\n         is 1 minute.</p>\n         <p>When providing a value for the <code>TargetSamplingRate</code>, you must attach the\n         prefix \"PT\" to the rate you want. The value for a 1 second rate is therefore\n            <i>PT1S</i>, the value for a 15 minute rate is <i>PT15M</i>,\n         and the value for a 1 hour rate is <i>PT1H</i>\n         </p>"
          }
        }
      },
      "traits": {
        "smithy.api#documentation": "<p>The configuration is the <code>TargetSamplingRate</code>, which is the sampling rate of\n         the data after post processing by Amazon Lookout for Equipment. For example, if you provide data that has been\n         collected at a 1 second level and you want the system to resample the data at a 1 minute\n         rate before training, the <code>TargetSamplingRate</code> is 1 minute.</p>\n         <p>When providing a value for the <code>TargetSamplingRate</code>, you must attach the\n         prefix \"PT\" to the rate you want. The value for a 1 second rate is therefore\n            <i>PT1S</i>, the value for a 15 minute rate is <i>PT15M</i>,\n         and the value for a 1 hour rate is <i>PT1H</i>\n         </p>"
      }
    },
```

## Options / Props

### AccessDeniedException

- Kind: structure (error, client, HTTP 403)
- The request could not be completed because you do not have access to the resource.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Message` | string | yes | length 1..5000; pattern `^[\P{M}\p{M}]{1,5000}$` |  |

### AutoPromotionResult

- Kind: enum

| Value | Description |
|---|---|
| `MODEL_PROMOTED` |  |
| `MODEL_NOT_PROMOTED` |  |
| `RETRAINING_INTERNAL_ERROR` |  |
| `RETRAINING_CUSTOMER_ERROR` |  |
| `RETRAINING_CANCELLED` |  |

### CategoricalValues

- Kind: structure
- Entity that comprises information on categorical values in data.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Status` | [StatisticalIssueStatus](shapes-1.md#statisticalissuestatus) | yes |  | Indicates whether there is a potential data issue related to categorical values. |
| `NumberOfCategory` | integer | no |  | Indicates the number of categories in the data. |

### ConflictException

- Kind: structure (error, client, HTTP 409)
- The request could not be completed due to a conflict with the current state of the target resource.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Message` | string | yes | length 1..5000; pattern `^[\P{M}\p{M}]{1,5000}$` |  |

### CountPercent

- Kind: structure
- Entity that comprises information of count and percentage.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Count` | integer | yes |  | Indicates the count of occurences of the given statistic. |
| `Percentage` | float | yes | model default `0` | Indicates the percentage of occurances of the given statistic. |

### DataIngestionJobSummary

- Kind: structure
- Provides information about a specified data ingestion job, including dataset information, data ingestion configuration, and status.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `JobId` | string | no | length 0..32; pattern `^[A-Fa-f0-9]{0,32}$` | Indicates the job ID of the data ingestion job. |
| `DatasetName` | string | no | length 1..200; pattern `^[0-9a-zA-Z_-]{1,200}$` | The name of the dataset used for the data ingestion job. |
| `DatasetArn` | string | no | length 20..2048; pattern `^arn:aws(-[^:]+)?:lookoutequipment:[a-zA-Z0-9\-]*:[0-9]{12}:dataset\/[0-9a-zA-Z_-]{1,200}\/.+$` | The Amazon Resource Name (ARN) of the dataset used in the data ingestion job. |
| `IngestionInputConfiguration` | [IngestionInputConfiguration](shapes-1.md#ingestioninputconfiguration) | no |  | Specifies information for the input data for the data inference job, including data Amazon S3 location parameters. |
| `Status` | [IngestionJobStatus](shapes-1.md#ingestionjobstatus) | no |  | Indicates the status of the data ingestion job. |

### DataPreProcessingConfiguration

- Kind: structure
- The configuration is the `TargetSamplingRate`, which is the sampling rate of the data after post processing by Amazon Lookout for Equipment. For example, if you provide data that has been collected at a 1 second level and you want the system to resample the data at a 1 minute rate before training, the `TargetSamplingRate` is 1 minute.<br>When providing a value for the `TargetSamplingRate`, you must attach the prefix "PT" to the rate you want. The value for a 1 second rate is therefore PT1S, the value for a 15 minute rate is PT15M, and the value for a 1 hour rate is PT1H

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `TargetSamplingRate` | [TargetSamplingRate](shapes-1.md#targetsamplingrate) | no |  | The sampling rate of the data after post processing by Amazon Lookout for Equipment. For example, if you provide data that has been collected at a 1 second level and you want the system to resample the data at a 1 minute rate before training, the `TargetSamplingRate` is 1 minute.<br>When providing a value for the `TargetSamplingRate`, you must attach the prefix "PT" to the rate you want. The value for a 1 second rate is therefore PT1S, the value for a 15 minute rate is PT15M, and the value for a 1 hour rate is PT1H |

### DataQualitySummary

- Kind: structure
- DataQualitySummary gives aggregated statistics over all the sensors about a completed ingestion job. It primarily gives more information about statistics over different incorrect data like MissingCompleteSensorData, MissingSensorData, UnsupportedDateFormats, InsufficientSensorData, DuplicateTimeStamps.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `InsufficientSensorData` | [InsufficientSensorData](shapes-1.md#insufficientsensordata) | yes |  | Parameter that gives information about insufficient data for sensors in the dataset. This includes information about those sensors that have complete data missing and those with a short date range. |
| `MissingSensorData` | [MissingSensorData](shapes-1.md#missingsensordata) | yes |  | Parameter that gives information about data that is missing over all the sensors in the input data. |
| `InvalidSensorData` | [InvalidSensorData](shapes-1.md#invalidsensordata) | yes |  | Parameter that gives information about data that is invalid over all the sensors in the input data. |
| `UnsupportedTimestamps` | [UnsupportedTimestamps](shapes-1.md#unsupportedtimestamps) | yes |  | Parameter that gives information about unsupported timestamps in the input data. |
| `DuplicateTimestamps` | [DuplicateTimestamps](shapes-1.md#duplicatetimestamps) | yes |  | Parameter that gives information about duplicate timestamps in the input data. |

### DataUploadFrequency

- Kind: enum

| Value | Description |
|---|---|
| `PT5M` |  |
| `PT10M` |  |
| `PT15M` |  |
| `PT30M` |  |
| `PT1H` |  |

### DatasetSchema

- Kind: structure
- Provides information about the data schema used with the given dataset.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `InlineDataSchema` | string | no | length 1..1000000 | The data schema used within the given dataset. |

### DatasetStatus

- Kind: enum

| Value | Description |
|---|---|
| `CREATED` |  |
| `INGESTION_IN_PROGRESS` |  |
| `ACTIVE` |  |
| `IMPORT_IN_PROGRESS` |  |

### DatasetSummary

- Kind: structure
- Contains information about the specific data set, including name, ARN, and status.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `DatasetName` | string | no | length 1..200; pattern `^[0-9a-zA-Z_-]{1,200}$` | The name of the dataset. |
| `DatasetArn` | string | no | length 20..2048; pattern `^arn:aws(-[^:]+)?:lookoutequipment:[a-zA-Z0-9\-]*:[0-9]{12}:dataset\/[0-9a-zA-Z_-]{1,200}\/.+$` | The Amazon Resource Name (ARN) of the specified dataset. |
| `Status` | [DatasetStatus](shapes-1.md#datasetstatus) | no |  | Indicates the status of the dataset. |
| `CreatedAt` | timestamp | no |  | The time at which the dataset was created in Amazon Lookout for Equipment. |

### DuplicateTimestamps

- Kind: structure
- Entity that comprises information abount duplicate timestamps in the dataset.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `TotalNumberOfDuplicateTimestamps` | integer | yes |  | Indicates the total number of duplicate timestamps. |

### InferenceDataImportStrategy

- Kind: enum

| Value | Description |
|---|---|
| `NO_IMPORT` |  |
| `ADD_WHEN_EMPTY` |  |
| `OVERWRITE` |  |

### InferenceEventSummary

- Kind: structure
- Contains information about the specific inference event, including start and end time, diagnostics information, event duration and so on.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `InferenceSchedulerArn` | string | no | length 20..2048; pattern `^arn:aws(-[^:]+)?:lookoutequipment:[a-zA-Z0-9\-]*:[0-9]{12}:inference-scheduler\/.+$` | The Amazon Resource Name (ARN) of the inference scheduler being used for the inference event. |
| `InferenceSchedulerName` | string | no | length 1..200; pattern `^[0-9a-zA-Z_-]{1,200}$` | The name of the inference scheduler being used for the inference events. |
| `EventStartTime` | timestamp | no |  | Indicates the starting time of an inference event. |
| `EventEndTime` | timestamp | no |  | Indicates the ending time of an inference event. |
| `Diagnostics` | string | no | length 1..50000 | An array which specifies the names and values of all sensors contributing to an inference event. |
| `EventDurationInSeconds` | long | no | range 0.. | Indicates the size of an inference event in seconds. |

### InferenceExecutionStatus

- Kind: enum

| Value | Description |
|---|---|
| `IN_PROGRESS` |  |
| `SUCCESS` |  |
| `FAILED` |  |

### InferenceExecutionSummary

- Kind: structure
- Contains information about the specific inference execution, including input and output data configuration, inference scheduling information, status, and so on.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `ModelName` | string | no | length 1..200; pattern `^[0-9a-zA-Z_-]{1,200}$` | The name of the machine learning model being used for the inference execution. |
| `ModelArn` | string | no | length 20..2048; pattern `^arn:aws(-[^:]+)?:lookoutequipment:[a-zA-Z0-9\-]*:[0-9]{12}:model\/.+$` | The Amazon Resource Name (ARN) of the machine learning model used for the inference execution. |
| `InferenceSchedulerName` | string | no | length 1..200; pattern `^[0-9a-zA-Z_-]{1,200}$` | The name of the inference scheduler being used for the inference execution. |
| `InferenceSchedulerArn` | string | no | length 20..2048; pattern `^arn:aws(-[^:]+)?:lookoutequipment:[a-zA-Z0-9\-]*:[0-9]{12}:inference-scheduler\/.+$` | The Amazon Resource Name (ARN) of the inference scheduler being used for the inference execution. |
| `ScheduledStartTime` | timestamp | no |  | Indicates the start time at which the inference scheduler began the specific inference execution. |
| `DataStartTime` | timestamp | no |  | Indicates the time reference in the dataset at which the inference execution began. |
| `DataEndTime` | timestamp | no |  | Indicates the time reference in the dataset at which the inference execution stopped. |
| `DataInputConfiguration` | [InferenceInputConfiguration](shapes-1.md#inferenceinputconfiguration) | no |  | Specifies configuration information for the input data for the inference scheduler, including delimiter, format, and dataset location. |
| `DataOutputConfiguration` | [InferenceOutputConfiguration](shapes-1.md#inferenceoutputconfiguration) | no |  | Specifies configuration information for the output results from for the inference execution, including the output Amazon S3 location. |
| `CustomerResultObject` | [S3Object](shapes-1.md#s3object) | no |  | The S3 object that the inference execution results were uploaded to. |
| `Status` | [InferenceExecutionStatus](shapes-1.md#inferenceexecutionstatus) | no |  | Indicates the status of the inference execution. |
| `FailedReason` | string | no | length 1..5000; pattern `^[\P{M}\p{M}]{1,5000}$` | Specifies the reason for failure when an inference execution has failed. |
| `ModelVersion` | long | no | range 1.. | The model version used for the inference execution. |
| `ModelVersionArn` | string | no | length 20..2048; pattern `^arn:aws(-[^:]+)?:lookoutequipment:[a-zA-Z0-9\-]*:[0-9]{12}:model\/[0-9a-zA-Z_-]{1,200}\/.+\/model-version\/[0-9]{1,}$` | The Amazon Resource Number (ARN) of the model version used for the inference execution. |

### InferenceInputConfiguration

- Kind: structure
- Specifies configuration information for the input data for the inference, including Amazon S3 location of input data..

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `S3InputConfiguration` | [InferenceS3InputConfiguration](shapes-1.md#inferences3inputconfiguration) | no |  | Specifies configuration information for the input data for the inference, including Amazon S3 location of input data. |
| `InputTimeZoneOffset` | string | no | pattern `^(\+\|\-)[0-9]{2}\:[0-9]{2}$` | Indicates the difference between your time zone and Coordinated Universal Time (UTC). |
| `InferenceInputNameConfiguration` | [InferenceInputNameConfiguration](shapes-1.md#inferenceinputnameconfiguration) | no |  | Specifies configuration information for the input data for the inference, including timestamp format and delimiter. |

### InferenceInputNameConfiguration

- Kind: structure
- Specifies configuration information for the input data for the inference, including timestamp format and delimiter.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `TimestampFormat` | string | no | pattern `^EPOCH\|yyyy-MM-dd-HH-mm-ss\|yyyyMMddHHmmss$` | The format of the timestamp, whether Epoch time, or standard, with or without hyphens (-). |
| `ComponentTimestampDelimiter` | string | no | length 0..1; pattern `^(\-\|\_\|\s)?$` | Indicates the delimiter character used between items in the data. |

### InferenceOutputConfiguration

- Kind: structure
- Specifies configuration information for the output results from for the inference, including KMS key ID and output S3 location.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `S3OutputConfiguration` | [InferenceS3OutputConfiguration](shapes-1.md#inferences3outputconfiguration) | yes |  | Specifies configuration information for the output results from for the inference, output S3 location. |
| `KmsKeyId` | string | no | length 1..2048; pattern `^[A-Za-z0-9][A-Za-z0-9:_/+=,@.-]{0,2048}$` | The ID number for the KMS key key used to encrypt the inference output. |

### InferenceS3InputConfiguration

- Kind: structure
- Specifies configuration information for the input data for the inference, including input data S3 location.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Bucket` | string | yes | length 3..63; pattern `^[a-z0-9][\.\-a-z0-9]{1,61}[a-z0-9]$` | The bucket containing the input dataset for the inference. |
| `Prefix` | string | no | length 0..1024; pattern `^(^$)\|([\u0009\u000A\u000D\u0020-\u00FF]{1,1023}/$)$` | The prefix for the S3 bucket used for the input data for the inference. |

### InferenceS3OutputConfiguration

- Kind: structure
- Specifies configuration information for the output results from the inference, including output S3 location.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Bucket` | string | yes | length 3..63; pattern `^[a-z0-9][\.\-a-z0-9]{1,61}[a-z0-9]$` | The bucket containing the output results from the inference |
| `Prefix` | string | no | length 0..1024; pattern `^(^$)\|([\u0009\u000A\u000D\u0020-\u00FF]{1,1023}/$)$` | The prefix for the S3 bucket used for the output results from the inference. |

### InferenceSchedulerStatus

- Kind: enum

| Value | Description |
|---|---|
| `PENDING` |  |
| `RUNNING` |  |
| `STOPPING` |  |
| `STOPPED` |  |

### InferenceSchedulerSummary

- Kind: structure
- Contains information about the specific inference scheduler, including data delay offset, model name and ARN, status, and so on.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `ModelName` | string | no | length 1..200; pattern `^[0-9a-zA-Z_-]{1,200}$` | The name of the machine learning model used for the inference scheduler. |
| `ModelArn` | string | no | length 20..2048; pattern `^arn:aws(-[^:]+)?:lookoutequipment:[a-zA-Z0-9\-]*:[0-9]{12}:model\/.+$` | The Amazon Resource Name (ARN) of the machine learning model used by the inference scheduler. |
| `InferenceSchedulerName` | string | no | length 1..200; pattern `^[0-9a-zA-Z_-]{1,200}$` | The name of the inference scheduler. |
| `InferenceSchedulerArn` | string | no | length 20..2048; pattern `^arn:aws(-[^:]+)?:lookoutequipment:[a-zA-Z0-9\-]*:[0-9]{12}:inference-scheduler\/.+$` | The Amazon Resource Name (ARN) of the inference scheduler. |
| `Status` | [InferenceSchedulerStatus](shapes-1.md#inferenceschedulerstatus) | no |  | Indicates the status of the inference scheduler. |
| `DataDelayOffsetInMinutes` | long | no | range 0..60 | A period of time (in minutes) by which inference on the data is delayed after the data starts. For instance, if an offset delay time of five minutes was selected, inference will not begin on the data until the first data measurement after the five minute mark. For example, if five minutes is selected, the inference scheduler will wake up at the configured frequency with the additional five minute delay time to check the customer S3 bucket. The customer can upload data at the same frequency and they don't need to stop and restart the scheduler when uploading new data. |
| `DataUploadFrequency` | [DataUploadFrequency](shapes-1.md#datauploadfrequency) | no |  | How often data is uploaded to the source S3 bucket for the input data. This value is the length of time between data uploads. For instance, if you select 5 minutes, Amazon Lookout for Equipment will upload the real-time data to the source bucket once every 5 minutes. This frequency also determines how often Amazon Lookout for Equipment starts a scheduled inference on your data. In this example, it starts once every 5 minutes. |
| `LatestInferenceResult` | [LatestInferenceResult](shapes-1.md#latestinferenceresult) | no |  | Indicates whether the latest execution for the inference scheduler was Anomalous (anomalous events found) or Normal (no anomalous events found). |

### IngestedFilesSummary

- Kind: structure
- Gives statistics about how many files have been ingested, and which files have not been ingested, for a particular ingestion job.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `TotalNumberOfFiles` | integer | yes |  | Indicates the total number of files that were submitted for ingestion. |
| `IngestedNumberOfFiles` | integer | yes |  | Indicates the number of files that were successfully ingested. |
| `DiscardedFiles` | list<[S3Object](shapes-1.md#s3object)> | no | length 0.. | Indicates the number of files that were discarded. A file could be discarded because its format is invalid (for example, a jpg or pdf) or not readable. |

### IngestionInputConfiguration

- Kind: structure
- Specifies configuration information for the input data for the data ingestion job, including input data S3 location.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `S3InputConfiguration` | [IngestionS3InputConfiguration](shapes-1.md#ingestions3inputconfiguration) | yes |  | The location information for the S3 bucket used for input data for the data ingestion. |

### IngestionJobStatus

- Kind: enum

| Value | Description |
|---|---|
| `IN_PROGRESS` |  |
| `SUCCESS` |  |
| `FAILED` |  |
| `IMPORT_IN_PROGRESS` |  |

### IngestionS3InputConfiguration

- Kind: structure
- Specifies S3 configuration information for the input data for the data ingestion job.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Bucket` | string | yes | length 3..63; pattern `^[a-z0-9][\.\-a-z0-9]{1,61}[a-z0-9]$` | The name of the S3 bucket used for the input data for the data ingestion. |
| `Prefix` | string | no | length 0..1024; pattern `^(^$)\|([\u0009\u000A\u000D\u0020-\u00FF]{1,1023}/$)$` | The prefix for the S3 location being used for the input data for the data ingestion. |
| `KeyPattern` | string | no | length 1..2048 | The pattern for matching the Amazon S3 files that will be used for ingestion. If the schema was created previously without any KeyPattern, then the default KeyPattern {prefix}/{component_name}/\* is used to download files from Amazon S3 according to the schema. This field is required when ingestion is being done for the first time.<br>Valid Values: {prefix}/{component_name}\_\* \| {prefix}/{component_name}/\* \| {prefix}/{component_name}[DELIMITER]\* (Allowed delimiters : space, dot, underscore, hyphen) |

### InsufficientSensorData

- Kind: structure
- Entity that comprises aggregated information on sensors having insufficient data.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `MissingCompleteSensorData` | [MissingCompleteSensorData](shapes-1.md#missingcompletesensordata) | yes |  | Parameter that describes the total number of sensors that have data completely missing for it. |
| `SensorsWithShortDateRange` | [SensorsWithShortDateRange](shapes-1.md#sensorswithshortdaterange) | yes |  | Parameter that describes the total number of sensors that have a short date range of less than 14 days of data overall. |

### InternalServerException

- Kind: structure (error, server, HTTP 500)
- Processing of the request has failed because of an unknown error, exception or failure.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Message` | string | yes | length 1..5000; pattern `^[\P{M}\p{M}]{1,5000}$` |  |

### InvalidSensorData

- Kind: structure
- Entity that comprises aggregated information on sensors having insufficient data.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `AffectedSensorCount` | integer | yes |  | Indicates the number of sensors that have at least some invalid values. |
| `TotalNumberOfInvalidValues` | integer | yes |  | Indicates the total number of invalid values across all the sensors. |

### LabelGroupSummary

- Kind: structure
- Contains information about the label group.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `LabelGroupName` | string | no | length 1..200; pattern `^[0-9a-zA-Z_-]{1,200}$` | The name of the label group. |
| `LabelGroupArn` | string | no | length 20..2048; pattern `^arn:aws(-[^:]+)?:lookoutequipment:[a-zA-Z0-9\-]*:[0-9]{12}:label-group\/.+$` | The Amazon Resource Name (ARN) of the label group. |
| `CreatedAt` | timestamp | no |  | The time at which the label group was created. |
| `UpdatedAt` | timestamp | no |  | The time at which the label group was updated. |

### LabelRating

- Kind: enum

| Value | Description |
|---|---|
| `ANOMALY` |  |
| `NO_ANOMALY` |  |
| `NEUTRAL` |  |

### LabelSummary

- Kind: structure
- Information about the label.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `LabelGroupName` | string | no | length 1..200; pattern `^[0-9a-zA-Z_-]{1,200}$` | The name of the label group. |
| `LabelId` | string | no | length 0..32; pattern `^[A-Fa-f0-9]{0,32}$` | The ID of the label. |
| `LabelGroupArn` | string | no | length 20..2048; pattern `^arn:aws(-[^:]+)?:lookoutequipment:[a-zA-Z0-9\-]*:[0-9]{12}:label-group\/.+$` | The Amazon Resource Name (ARN) of the label group. |
| `StartTime` | timestamp | no |  | The timestamp indicating the start of the label. |
| `EndTime` | timestamp | no |  | The timestamp indicating the end of the label. |
| `Rating` | [LabelRating](shapes-1.md#labelrating) | no |  | Indicates whether a labeled event represents an anomaly. |
| `FaultCode` | string | no | length 1..100; pattern `^[\P{M}\p{M}]{1,100}$` | Indicates the type of anomaly associated with the label.<br>Data in this field will be retained for service usage. Follow best practices for the security of your data. |
| `Equipment` | string | no | length 1..200; pattern `^[\P{M}\p{M}]{1,200}$` | Indicates that a label pertains to a particular piece of equipment. |
| `CreatedAt` | timestamp | no |  | The time at which the label was created. |

### LabelsInputConfiguration

- Kind: structure
- Contains the configuration information for the S3 location being used to hold label data.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `S3InputConfiguration` | [LabelsS3InputConfiguration](shapes-1.md#labelss3inputconfiguration) | no |  | Contains location information for the S3 location being used for label data. |
| `LabelGroupName` | string | no | length 1..200; pattern `^[0-9a-zA-Z_-]{1,200}$` | The name of the label group to be used for label data. |

### LabelsS3InputConfiguration

- Kind: structure
- The location information (prefix and bucket name) for the s3 location being used for label data.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Bucket` | string | yes | length 3..63; pattern `^[a-z0-9][\.\-a-z0-9]{1,61}[a-z0-9]$` | The name of the S3 bucket holding the label data. |
| `Prefix` | string | no | length 0..1024; pattern `^(^$)\|([\u0009\u000A\u000D\u0020-\u00FF]{1,1023}/$)$` | The prefix for the S3 bucket used for the label data. |

### LargeTimestampGaps

- Kind: structure
- Entity that comprises information on large gaps between consecutive timestamps in data.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Status` | [StatisticalIssueStatus](shapes-1.md#statisticalissuestatus) | yes |  | Indicates whether there is a potential data issue related to large gaps in timestamps. |
| `NumberOfLargeTimestampGaps` | integer | no |  | Indicates the number of large timestamp gaps, if there are any. |
| `MaxTimestampGapInDays` | integer | no |  | Indicates the size of the largest timestamp gap, in days. |

### LatestInferenceResult

- Kind: enum

| Value | Description |
|---|---|
| `ANOMALOUS` |  |
| `NORMAL` |  |

### MissingCompleteSensorData

- Kind: structure
- Entity that comprises information on sensors that have sensor data completely missing.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `AffectedSensorCount` | integer | yes |  | Indicates the number of sensors that have data missing completely. |

### MissingSensorData

- Kind: structure
- Entity that comprises aggregated information on sensors having missing data.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `AffectedSensorCount` | integer | yes |  | Indicates the number of sensors that have atleast some data missing. |
| `TotalNumberOfMissingValues` | integer | yes |  | Indicates the total number of missing values across all the sensors. |

### ModelDiagnosticsOutputConfiguration

- Kind: structure
- Output configuration information for the pointwise model diagnostics for an Amazon Lookout for Equipment model.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `S3OutputConfiguration` | [ModelDiagnosticsS3OutputConfiguration](shapes-1.md#modeldiagnosticss3outputconfiguration) | yes |  | The Amazon S3 location for the pointwise model diagnostics. |
| `KmsKeyId` | string | no | length 1..2048; pattern `^[A-Za-z0-9][A-Za-z0-9:_/+=,@.-]{0,2048}$` | The Amazon Web Services Key Management Service (KMS) key identifier to encrypt the pointwise model diagnostics files. |

### ModelDiagnosticsS3OutputConfiguration

- Kind: structure
- The Amazon S3 location for the pointwise model diagnostics for an Amazon Lookout for Equipment model.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Bucket` | string | yes | length 3..63; pattern `^[a-z0-9][\.\-a-z0-9]{1,61}[a-z0-9]$` | The name of the Amazon S3 bucket where the pointwise model diagnostics are located. You must be the owner of the Amazon S3 bucket. |
| `Prefix` | string | no | length 0..1024; pattern `^(^$)\|([\u0009\u000A\u000D\u0020-\u00FF]{1,1023}/$)$` | The Amazon S3 prefix for the location of the pointwise model diagnostics. The prefix specifies the folder and evaluation result file name. (`bucket`).<br>When you call `CreateModel` or `UpdateModel`, specify the path within the bucket that you want Lookout for Equipment to save the model to. During training, Lookout for Equipment creates the model evaluation model as a compressed JSON file with the name `model_diagnostics_results.json.gz`.<br>When you call `DescribeModel` or `DescribeModelVersion`, `prefix` contains the file path and filename of the model evaluation file. |

### ModelPromoteMode

- Kind: enum

| Value | Description |
|---|---|
| `MANAGED` |  |
| `MANUAL` |  |

### ModelQuality

- Kind: enum

| Value | Description |
|---|---|
| `QUALITY_THRESHOLD_MET` |  |
| `CANNOT_DETERMINE_QUALITY` |  |
| `POOR_QUALITY_DETECTED` |  |

### ModelStatus

- Kind: enum

| Value | Description |
|---|---|
| `IN_PROGRESS` |  |
| `SUCCESS` |  |
| `FAILED` |  |
| `IMPORT_IN_PROGRESS` |  |

### ModelSummary

- Kind: structure
- Provides information about the specified machine learning model, including dataset and model names and ARNs, as well as status.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `ModelName` | string | no | length 1..200; pattern `^[0-9a-zA-Z_-]{1,200}$` | The name of the machine learning model. |
| `ModelArn` | string | no | length 20..2048; pattern `^arn:aws(-[^:]+)?:lookoutequipment:[a-zA-Z0-9\-]*:[0-9]{12}:model\/.+$` | The Amazon Resource Name (ARN) of the machine learning model. |
| `DatasetName` | string | no | length 1..200; pattern `^[0-9a-zA-Z_-]{1,200}$` | The name of the dataset being used for the machine learning model. |
| `DatasetArn` | string | no | length 20..2048; pattern `^arn:aws(-[^:]+)?:lookoutequipment:[a-zA-Z0-9\-]*:[0-9]{12}:dataset\/[0-9a-zA-Z_-]{1,200}\/.+$` | The Amazon Resource Name (ARN) of the dataset used to create the model. |
| `Status` | [ModelStatus](shapes-1.md#modelstatus) | no |  | Indicates the status of the machine learning model. |
| `CreatedAt` | timestamp | no |  | The time at which the specific model was created. |
| `ActiveModelVersion` | long | no | range 1.. | The model version that the inference scheduler uses to run an inference execution. |
| `ActiveModelVersionArn` | string | no | length 20..2048; pattern `^arn:aws(-[^:]+)?:lookoutequipment:[a-zA-Z0-9\-]*:[0-9]{12}:model\/[0-9a-zA-Z_-]{1,200}\/.+\/model-version\/[0-9]{1,}$` | The Amazon Resource Name (ARN) of the model version that is set as active. The active model version is the model version that the inference scheduler uses to run an inference execution. |
| `LatestScheduledRetrainingStatus` | [ModelVersionStatus](shapes-1.md#modelversionstatus) | no |  | Indicates the status of the most recent scheduled retraining run. |
| `LatestScheduledRetrainingModelVersion` | long | no | range 1.. | Indicates the most recent model version that was generated by retraining. |
| `LatestScheduledRetrainingStartTime` | timestamp | no |  | Indicates the start time of the most recent scheduled retraining run. |
| `NextScheduledRetrainingStartDate` | timestamp | no |  | Indicates the date that the next scheduled retraining run will start on. Lookout for Equipment truncates the time you provide to [the nearest UTC day](https://docs.aws.amazon.com/cli/latest/userguide/cli-usage-parameters-types.html#parameter-type-timestamp). |
| `RetrainingSchedulerStatus` | [RetrainingSchedulerStatus](shapes-1.md#retrainingschedulerstatus) | no |  | Indicates the status of the retraining scheduler. |
| `ModelDiagnosticsOutputConfiguration` | [ModelDiagnosticsOutputConfiguration](shapes-1.md#modeldiagnosticsoutputconfiguration) | no |  |  |
| `ModelQuality` | [ModelQuality](shapes-1.md#modelquality) | no |  | Provides a quality assessment for a model that uses labels. If Lookout for Equipment determines that the model quality is poor based on training metrics, the value is `POOR_QUALITY_DETECTED`. Otherwise, the value is `QUALITY_THRESHOLD_MET`.<br>If the model is unlabeled, the model quality can't be assessed and the value of `ModelQuality` is `CANNOT_DETERMINE_QUALITY`. In this situation, you can get a model quality assessment by adding labels to the input dataset and retraining the model.<br>For information about using labels with your models, see [Understanding labeling](https://docs.aws.amazon.com/lookout-for-equipment/latest/ug/understanding-labeling.html).<br>For information about improving the quality of a model, see [Best practices with Amazon Lookout for Equipment](https://docs.aws.amazon.com/lookout-for-equipment/latest/ug/best-practices.html). |

### ModelVersionSourceType

- Kind: enum

| Value | Description |
|---|---|
| `TRAINING` |  |
| `RETRAINING` |  |
| `IMPORT` |  |

### ModelVersionStatus

- Kind: enum

| Value | Description |
|---|---|
| `IN_PROGRESS` |  |
| `SUCCESS` |  |
| `FAILED` |  |
| `IMPORT_IN_PROGRESS` |  |
| `CANCELED` |  |

### ModelVersionSummary

- Kind: structure
- Contains information about the specific model version.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `ModelName` | string | no | length 1..200; pattern `^[0-9a-zA-Z_-]{1,200}$` | The name of the model that this model version is a version of. |
| `ModelArn` | string | no | length 20..2048; pattern `^arn:aws(-[^:]+)?:lookoutequipment:[a-zA-Z0-9\-]*:[0-9]{12}:model\/.+$` | The Amazon Resource Name (ARN) of the model that this model version is a version of. |
| `ModelVersion` | long | no | range 1.. | The version of the model. |
| `ModelVersionArn` | string | no | length 20..2048; pattern `^arn:aws(-[^:]+)?:lookoutequipment:[a-zA-Z0-9\-]*:[0-9]{12}:model\/[0-9a-zA-Z_-]{1,200}\/.+\/model-version\/[0-9]{1,}$` | The Amazon Resource Name (ARN) of the model version. |
| `CreatedAt` | timestamp | no |  | The time when this model version was created. |
| `Status` | [ModelVersionStatus](shapes-1.md#modelversionstatus) | no |  | The current status of the model version. |
| `SourceType` | [ModelVersionSourceType](shapes-1.md#modelversionsourcetype) | no |  | Indicates how this model version was generated. |
| `ModelQuality` | [ModelQuality](shapes-1.md#modelquality) | no |  | Provides a quality assessment for a model that uses labels. If Lookout for Equipment determines that the model quality is poor based on training metrics, the value is `POOR_QUALITY_DETECTED`. Otherwise, the value is `QUALITY_THRESHOLD_MET`.<br>If the model is unlabeled, the model quality can't be assessed and the value of `ModelQuality` is `CANNOT_DETERMINE_QUALITY`. In this situation, you can get a model quality assessment by adding labels to the input dataset and retraining the model.<br>For information about improving the quality of a model, see [Best practices with Amazon Lookout for Equipment](https://docs.aws.amazon.com/lookout-for-equipment/latest/ug/best-practices.html). |

### MonotonicValues

- Kind: structure
- Entity that comprises information on monotonic values in the data.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Status` | [StatisticalIssueStatus](shapes-1.md#statisticalissuestatus) | yes |  | Indicates whether there is a potential data issue related to having monotonic values. |
| `Monotonicity` | [Monotonicity](shapes-1.md#monotonicity) | no |  | Indicates the monotonicity of values. Can be INCREASING, DECREASING, or STATIC. |

### Monotonicity

- Kind: enum

| Value | Description |
|---|---|
| `DECREASING` |  |
| `INCREASING` |  |
| `STATIC` |  |

### MultipleOperatingModes

- Kind: structure
- Entity that comprises information on operating modes in data.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Status` | [StatisticalIssueStatus](shapes-1.md#statisticalissuestatus) | yes |  | Indicates whether there is a potential data issue related to having multiple operating modes. |

### ResourceNotFoundException

- Kind: structure (error, client, HTTP 404)
- The resource requested could not be found. Verify the resource ID and retry your request.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Message` | string | yes | length 1..5000; pattern `^[\P{M}\p{M}]{1,5000}$` |  |

### RetrainingSchedulerStatus

- Kind: enum

| Value | Description |
|---|---|
| `PENDING` |  |
| `RUNNING` |  |
| `STOPPING` |  |
| `STOPPED` |  |

### RetrainingSchedulerSummary

- Kind: structure
- Provides information about the specified retraining scheduler, including model name, status, start date, frequency, and lookback window.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `ModelName` | string | no | length 1..200; pattern `^[0-9a-zA-Z_-]{1,200}$` | The name of the model that the retraining scheduler is attached to. |
| `ModelArn` | string | no | length 20..2048; pattern `^arn:aws(-[^:]+)?:lookoutequipment:[a-zA-Z0-9\-]*:[0-9]{12}:model\/.+$` | The ARN of the model that the retraining scheduler is attached to. |
| `Status` | [RetrainingSchedulerStatus](shapes-1.md#retrainingschedulerstatus) | no |  | The status of the retraining scheduler. |
| `RetrainingStartDate` | timestamp | no |  | The start date for the retraining scheduler. Lookout for Equipment truncates the time you provide to the nearest UTC day. |
| `RetrainingFrequency` | string | no | length 1..10; pattern `^P(\dY)?(\d{1,2}M)?(\d{1,3}D)?$` | The frequency at which the model retraining is set. This follows the [ISO 8601](https://en.wikipedia.org/wiki/ISO_8601#Durations) guidelines. |
| `LookbackWindow` | string | no | pattern `^P180D$\|^P360D$\|^P540D$\|^P720D$` | The number of past days of data used for retraining. |

### S3Object

- Kind: structure
- Contains information about an S3 bucket.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Bucket` | string | yes | length 3..63; pattern `^[a-z0-9][\.\-a-z0-9]{1,61}[a-z0-9]$` | The name of the specific S3 bucket. |
| `Key` | string | yes | length 1..1024; pattern `^[\P{M}\p{M}]{1,1024}[^/]$` | The Amazon Web Services Key Management Service (KMS key) key being used to encrypt the S3 object. Without this key, data in the bucket is not accessible. |

### SensorStatisticsSummary

- Kind: structure
- Summary of ingestion statistics like whether data exists, number of missing values, number of invalid values and so on related to the particular sensor.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `ComponentName` | string | no | length 1..200; pattern `^[0-9a-zA-Z._\-]{1,200}$` | Name of the component to which the particular sensor belongs for which the statistics belong to. |
| `SensorName` | string | no | length 1..200; pattern `^[0-9a-zA-Z:#$.\-_]{1,200}$` | Name of the sensor that the statistics belong to. |
| `DataExists` | boolean | no | model default `false` | Parameter that indicates whether data exists for the sensor that the statistics belong to. |
| `MissingValues` | [CountPercent](shapes-1.md#countpercent) | no |  | Parameter that describes the total number of, and percentage of, values that are missing for the sensor that the statistics belong to. |
| `InvalidValues` | [CountPercent](shapes-1.md#countpercent) | no |  | Parameter that describes the total number of, and percentage of, values that are invalid for the sensor that the statistics belong to. |
| `InvalidDateEntries` | [CountPercent](shapes-1.md#countpercent) | no |  | Parameter that describes the total number of invalid date entries associated with the sensor that the statistics belong to. |
| `DuplicateTimestamps` | [CountPercent](shapes-1.md#countpercent) | no |  | Parameter that describes the total number of duplicate timestamp records associated with the sensor that the statistics belong to. |
| `CategoricalValues` | [CategoricalValues](shapes-1.md#categoricalvalues) | no |  | Parameter that describes potential risk about whether data associated with the sensor is categorical. |
| `MultipleOperatingModes` | [MultipleOperatingModes](shapes-1.md#multipleoperatingmodes) | no |  | Parameter that describes potential risk about whether data associated with the sensor has more than one operating mode. |
| `LargeTimestampGaps` | [LargeTimestampGaps](shapes-1.md#largetimestampgaps) | no |  | Parameter that describes potential risk about whether data associated with the sensor contains one or more large gaps between consecutive timestamps. |
| `MonotonicValues` | [MonotonicValues](shapes-1.md#monotonicvalues) | no |  | Parameter that describes potential risk about whether data associated with the sensor is mostly monotonic. |
| `DataStartTime` | timestamp | no |  | Indicates the time reference to indicate the beginning of valid data associated with the sensor that the statistics belong to. |
| `DataEndTime` | timestamp | no |  | Indicates the time reference to indicate the end of valid data associated with the sensor that the statistics belong to. |

### SensorsWithShortDateRange

- Kind: structure
- Entity that comprises information on sensors that have shorter date range.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `AffectedSensorCount` | integer | yes |  | Indicates the number of sensors that have less than 14 days of data. |

### ServiceQuotaExceededException

- Kind: structure (error, client, HTTP 402)
- Resource limitations have been exceeded.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Message` | string | yes | length 1..5000; pattern `^[\P{M}\p{M}]{1,5000}$` |  |

### StatisticalIssueStatus

- Kind: enum

| Value | Description |
|---|---|
| `POTENTIAL_ISSUE_DETECTED` |  |
| `NO_ISSUE_DETECTED` |  |

### Tag

- Kind: structure
- A tag is a key-value pair that can be added to a resource as metadata.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Key` | string | yes | length 1..128; pattern `^(?!aws:)[a-zA-Z+-=._:/]+$` | The key for the specified tag. |
| `Value` | string | yes | length 0..256; pattern `^[\s\w+-=\.:/@]*$` | The value for the specified tag. |

### TargetSamplingRate

- Kind: enum

| Value | Description |
|---|---|
| `PT1S` |  |
| `PT5S` |  |
| `PT10S` |  |
| `PT15S` |  |
| `PT30S` |  |
| `PT1M` |  |
| `PT5M` |  |
| `PT10M` |  |
| `PT15M` |  |
| `PT30M` |  |
| `PT1H` |  |

### ThrottlingException

- Kind: structure (error, client, HTTP 429)
- The request was denied due to request throttling.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Message` | string | yes | length 1..5000; pattern `^[\P{M}\p{M}]{1,5000}$` |  |

### UnsupportedTimestamps

- Kind: structure
- Entity that comprises information abount unsupported timestamps in the dataset.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `TotalNumberOfUnsupportedTimestamps` | integer | yes |  | Indicates the total number of unsupported timestamps across the ingested data. |

### ValidationException

- Kind: structure (error, client, HTTP 400)
- The input fails to satisfy constraints specified by Amazon Lookout for Equipment or a related Amazon Web Services service that's being utilized.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Message` | string | yes | length 1..5000; pattern `^[\P{M}\p{M}]{1,5000}$` |  |

## Notes

- Removed upstream: `aws/api-models-aws` deleted the model of this service on 2026-12-23 (commit `5a881b5bf0022038e67ffbe69fe93e12b4338f82`, https://github.com/aws/api-models-aws/commit/5a881b5bf0022038e67ffbe69fe93e12b4338f82). This page is kept as generated from commit `5f67801665323ce243c208079783ed895324e99a` and is not regenerated from later commits.
- Source: https://github.com/aws/api-models-aws/blob/5f67801665323ce243c208079783ed895324e99a/models/lookoutequipment/service/2020-12-15/lookoutequipment-2020-12-15.json (api-models-aws commit `5f67801665323ce243c208079783ed895324e99a`, 2026-11-30).
- Corrected from the official docs: the model documentation of `ModelSummary.NextScheduledRetrainingStartDate` says the text "the nearest UTC day" linked to `https://docs.aws.amazon.com/https:/docs.aws.amazon.com/cli/latest/userguide/cli-usage-parameters-types.html#parameter-type-timestamp`; that URL has a doubled prefix (`https://docs.aws.amazon.com/` followed by `https:/docs.aws.amazon.com/cli/...`) and does not resolve (HTTP 404, checked 2026-12-20); the intended target is the Timestamp section of the AWS CLI User Guide page, https://docs.aws.amazon.com/cli/latest/userguide/cli-usage-parameters-types.html#parameter-type-timestamp (HTTP 200, same date). The AWS CLI User Guide (Common parameter types in the AWS CLI, Timestamp) (https://docs.aws.amazon.com/cli/latest/userguide/cli-usage-parameters-types.html, retrieved 2026-12-20) states "Timestamps are formatted according to the [ISO 8601](https://www.iso.org/iso-8601-date-and-time-format.html) standard.". The table shows the corrected text "Indicates the date that the next scheduled retraining run will start on. Lookout for Equipment truncates the time you provide to [the nearest UTC day](https://docs.aws.amazon.com/cli/latest/userguide/cli-usage-parameters-types.html#parameter-type-timestamp)." instead of the model text.

## Related

- [README](README.md)
