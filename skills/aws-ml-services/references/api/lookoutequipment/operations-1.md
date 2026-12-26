---
source: https://github.com/aws/api-models-aws/blob/5f67801665323ce243c208079783ed895324e99a/models/lookoutequipment/service/2020-12-15/lookoutequipment-2020-12-15.json
---

# Amazon Lookout for Equipment operations (lookoutequipment) (part 1/2)

## Signature / Usage

Operations of `lookoutequipment` (sdkId `LookoutEquipment`, protocol `awsJson1_0`), from the Smithy model. Nested types link to `shapes-N.md`.

## Options / Props

### `CreateDataset`

- Deprecated: End of support notice: On October 7, 2026, AWS ended support for Amazon Lookout for Equipment. For more information, see https://aws.amazon.com/products/lifecycle/
- Creates a container for a collection of data being ingested for analysis. The dataset contains the metadata describing where the data is and what the data actually looks like. For example, it contains the location of the data source, the data schema, and other information. A dataset also contains any tags associated with the ingested data.
- HTTP: `POST /` with `X-Amz-Target: AWSLookoutEquipmentFrontendService.CreateDataset`
- CLI: not listed in the AWS CLI v2 command reference (2.42.7)
- boto3: `create_dataset` (client `lookoutequipment`)
- IAM actions: `lookoutequipment:CreateDataset`, `lookoutequipment:TagResource`

Request (`CreateDatasetRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `DatasetName` | string | yes | length 1..200; pattern `^[0-9a-zA-Z_-]{1,200}$` | The name of the dataset being created. |
| `DatasetSchema` | [DatasetSchema](shapes-1.md#datasetschema) | no |  | A JSON description of the data that is in each time series dataset, including names, column names, and data types. |
| `ServerSideKmsKeyId` | string | no | length 1..2048; pattern `^[A-Za-z0-9][A-Za-z0-9:_/+=,@.-]{0,2048}$` | Provides the identifier of the KMS key used to encrypt dataset data by Amazon Lookout for Equipment. |
| `ClientToken` | string | yes | length 1..256; pattern `^\p{ASCII}{1,256}$` | A unique identifier for the request. If you do not set the client request token, Amazon Lookout for Equipment generates one. |
| `Tags` | list<[Tag](shapes-1.md#tag)> | no | length 0..200 | Any tags associated with the ingested data described in the dataset. |

Response (`CreateDatasetResponse`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `DatasetName` | string | length 1..200; pattern `^[0-9a-zA-Z_-]{1,200}$` | The name of the dataset being created. |
| `DatasetArn` | string | length 20..2048; pattern `^arn:aws(-[^:]+)?:lookoutequipment:[a-zA-Z0-9\-]*:[0-9]{12}:dataset\/[0-9a-zA-Z_-]{1,200}\/.+$` | The Amazon Resource Name (ARN) of the dataset being created. |
| `Status` | [DatasetStatus](shapes-1.md#datasetstatus) |  | Indicates the status of the `CreateDataset` operation. |

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`ConflictException`](shapes-1.md#conflictexception), [`InternalServerException`](shapes-1.md#internalserverexception), [`ServiceQuotaExceededException`](shapes-1.md#servicequotaexceededexception), [`ThrottlingException`](shapes-1.md#throttlingexception), [`ValidationException`](shapes-1.md#validationexception)

### `CreateInferenceScheduler`

- Deprecated: End of support notice: On October 7, 2026, AWS ended support for Amazon Lookout for Equipment. For more information, see https://aws.amazon.com/products/lifecycle/
- Creates a scheduled inference. Scheduling an inference is setting up a continuous real-time inference plan to analyze new measurement data. When setting up the schedule, you provide an S3 bucket location for the input data, assign it a delimiter between separate entries in the data, set an offset delay if desired, and set the frequency of inferencing. You must also provide an S3 bucket location for the output data.
- HTTP: `POST /` with `X-Amz-Target: AWSLookoutEquipmentFrontendService.CreateInferenceScheduler`
- CLI: not listed in the AWS CLI v2 command reference (2.42.7)
- boto3: `create_inference_scheduler` (client `lookoutequipment`)
- IAM actions: `lookoutequipment:CreateInferenceScheduler`, `lookoutequipment:TagResource`, `iam:PassRole`

Request (`CreateInferenceSchedulerRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `ModelName` | string | yes | length 1..200; pattern `^[0-9a-zA-Z_-]{1,200}$` | The name of the previously trained machine learning model being used to create the inference scheduler. |
| `InferenceSchedulerName` | string | yes | length 1..200; pattern `^[0-9a-zA-Z_-]{1,200}$` | The name of the inference scheduler being created. |
| `DataDelayOffsetInMinutes` | long | no | range 0..60 | The interval (in minutes) of planned delay at the start of each inference segment. For example, if inference is set to run every ten minutes, the delay is set to five minutes and the time is 09:08. The inference scheduler will wake up at the configured interval (which, without a delay configured, would be 09:10) plus the additional five minute delay time (so 09:15) to check your Amazon S3 bucket. The delay provides a buffer for you to upload data at the same frequency, so that you don't have to stop and restart the scheduler when uploading new data.<br>For more information, see [Understanding the inference process](https://docs.aws.amazon.com/lookout-for-equipment/latest/ug/understanding-inference-process.html). |
| `DataUploadFrequency` | [DataUploadFrequency](shapes-1.md#datauploadfrequency) | yes |  | How often data is uploaded to the source Amazon S3 bucket for the input data. The value chosen is the length of time between data uploads. For instance, if you select 5 minutes, Amazon Lookout for Equipment will upload the real-time data to the source bucket once every 5 minutes. This frequency also determines how often Amazon Lookout for Equipment runs inference on your data.<br>For more information, see [Understanding the inference process](https://docs.aws.amazon.com/lookout-for-equipment/latest/ug/understanding-inference-process.html). |
| `DataInputConfiguration` | [InferenceInputConfiguration](shapes-1.md#inferenceinputconfiguration) | yes |  | Specifies configuration information for the input data for the inference scheduler, including delimiter, format, and dataset location. |
| `DataOutputConfiguration` | [InferenceOutputConfiguration](shapes-1.md#inferenceoutputconfiguration) | yes |  | Specifies configuration information for the output results for the inference scheduler, including the S3 location for the output. |
| `RoleArn` | string | yes | length 20..2048; pattern `^arn:aws(-[^:]+)?:iam::[0-9]{12}:role/.+$` | The Amazon Resource Name (ARN) of a role with permission to access the data source being used for the inference. |
| `ServerSideKmsKeyId` | string | no | length 1..2048; pattern `^[A-Za-z0-9][A-Za-z0-9:_/+=,@.-]{0,2048}$` | Provides the identifier of the KMS key used to encrypt inference scheduler data by Amazon Lookout for Equipment. |
| `ClientToken` | string | yes | length 1..256; pattern `^\p{ASCII}{1,256}$` | A unique identifier for the request. If you do not set the client request token, Amazon Lookout for Equipment generates one. |
| `Tags` | list<[Tag](shapes-1.md#tag)> | no | length 0..200 | Any tags associated with the inference scheduler. |

Response (`CreateInferenceSchedulerResponse`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `InferenceSchedulerArn` | string | length 20..2048; pattern `^arn:aws(-[^:]+)?:lookoutequipment:[a-zA-Z0-9\-]*:[0-9]{12}:inference-scheduler\/.+$` | The Amazon Resource Name (ARN) of the inference scheduler being created. |
| `InferenceSchedulerName` | string | length 1..200; pattern `^[0-9a-zA-Z_-]{1,200}$` | The name of inference scheduler being created. |
| `Status` | [InferenceSchedulerStatus](shapes-1.md#inferenceschedulerstatus) |  | Indicates the status of the `CreateInferenceScheduler` operation. |
| `ModelQuality` | [ModelQuality](shapes-1.md#modelquality) |  | Provides a quality assessment for a model that uses labels. If Lookout for Equipment determines that the model quality is poor based on training metrics, the value is `POOR_QUALITY_DETECTED`. Otherwise, the value is `QUALITY_THRESHOLD_MET`.<br>If the model is unlabeled, the model quality can't be assessed and the value of `ModelQuality` is `CANNOT_DETERMINE_QUALITY`. In this situation, you can get a model quality assessment by adding labels to the input dataset and retraining the model.<br>For information about using labels with your models, see [Understanding labeling](https://docs.aws.amazon.com/lookout-for-equipment/latest/ug/understanding-labeling.html).<br>For information about improving the quality of a model, see [Best practices with Amazon Lookout for Equipment](https://docs.aws.amazon.com/lookout-for-equipment/latest/ug/best-practices.html). |

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`ConflictException`](shapes-1.md#conflictexception), [`InternalServerException`](shapes-1.md#internalserverexception), [`ResourceNotFoundException`](shapes-1.md#resourcenotfoundexception), [`ServiceQuotaExceededException`](shapes-1.md#servicequotaexceededexception), [`ThrottlingException`](shapes-1.md#throttlingexception), [`ValidationException`](shapes-1.md#validationexception)

### `CreateLabel`

- Deprecated: End of support notice: On October 7, 2026, AWS ended support for Amazon Lookout for Equipment. For more information, see https://aws.amazon.com/products/lifecycle/
- Creates a label for an event.
- HTTP: `POST /` with `X-Amz-Target: AWSLookoutEquipmentFrontendService.CreateLabel`
- CLI: not listed in the AWS CLI v2 command reference (2.42.7)
- boto3: `create_label` (client `lookoutequipment`)
- IAM actions: `lookoutequipment:CreateLabel`

Request (`CreateLabelRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `LabelGroupName` | string | yes | length 1..200; pattern `^[0-9a-zA-Z_-]{1,200}$` | The name of a group of labels.<br>Data in this field will be retained for service usage. Follow best practices for the security of your data. |
| `StartTime` | timestamp | yes |  | The start time of the labeled event. |
| `EndTime` | timestamp | yes |  | The end time of the labeled event. |
| `Rating` | [LabelRating](shapes-1.md#labelrating) | yes |  | Indicates whether a labeled event represents an anomaly. |
| `FaultCode` | string | no | length 1..100; pattern `^[\P{M}\p{M}]{1,100}$` | Provides additional information about the label. The fault code must be defined in the FaultCodes attribute of the label group.<br>Data in this field will be retained for service usage. Follow best practices for the security of your data. |
| `Notes` | string | no | length 1..2560; pattern `^[\P{M}\p{M}]{1,2560}$` | Metadata providing additional information about the label.<br>Data in this field will be retained for service usage. Follow best practices for the security of your data. |
| `Equipment` | string | no | length 1..200; pattern `^[\P{M}\p{M}]{1,200}$` | Indicates that a label pertains to a particular piece of equipment.<br>Data in this field will be retained for service usage. Follow best practices for the security of your data. |
| `ClientToken` | string | yes | length 1..256; pattern `^\p{ASCII}{1,256}$` | A unique identifier for the request to create a label. If you do not set the client request token, Lookout for Equipment generates one. |

Response (`CreateLabelResponse`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `LabelId` | string | length 0..32; pattern `^[A-Fa-f0-9]{0,32}$` | The ID of the label that you have created. |

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`ConflictException`](shapes-1.md#conflictexception), [`InternalServerException`](shapes-1.md#internalserverexception), [`ResourceNotFoundException`](shapes-1.md#resourcenotfoundexception), [`ServiceQuotaExceededException`](shapes-1.md#servicequotaexceededexception), [`ThrottlingException`](shapes-1.md#throttlingexception), [`ValidationException`](shapes-1.md#validationexception)

### `CreateLabelGroup`

- Deprecated: End of support notice: On October 7, 2026, AWS ended support for Amazon Lookout for Equipment. For more information, see https://aws.amazon.com/products/lifecycle/
- Creates a group of labels.
- HTTP: `POST /` with `X-Amz-Target: AWSLookoutEquipmentFrontendService.CreateLabelGroup`
- CLI: not listed in the AWS CLI v2 command reference (2.42.7)
- boto3: `create_label_group` (client `lookoutequipment`)
- IAM actions: `lookoutequipment:CreateLabelGroup`, `lookoutequipment:TagResource`

Request (`CreateLabelGroupRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `LabelGroupName` | string | yes | length 1..200; pattern `^[0-9a-zA-Z_-]{1,200}$` | Names a group of labels.<br>Data in this field will be retained for service usage. Follow best practices for the security of your data. |
| `FaultCodes` | list<string> | no | length 0..50 | The acceptable fault codes (indicating the type of anomaly associated with the label) that can be used with this label group.<br>Data in this field will be retained for service usage. Follow best practices for the security of your data. |
| `ClientToken` | string | yes | length 1..256; pattern `^\p{ASCII}{1,256}$` | A unique identifier for the request to create a label group. If you do not set the client request token, Lookout for Equipment generates one. |
| `Tags` | list<[Tag](shapes-1.md#tag)> | no | length 0..200 | Tags that provide metadata about the label group you are creating.<br>Data in this field will be retained for service usage. Follow best practices for the security of your data. |

Response (`CreateLabelGroupResponse`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `LabelGroupName` | string | length 1..200; pattern `^[0-9a-zA-Z_-]{1,200}$` | The name of the label group that you have created. Data in this field will be retained for service usage. Follow best practices for the security of your data. |
| `LabelGroupArn` | string | length 20..2048; pattern `^arn:aws(-[^:]+)?:lookoutequipment:[a-zA-Z0-9\-]*:[0-9]{12}:label-group\/.+$` | The Amazon Resource Name (ARN) of the label group that you have created. |

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`ConflictException`](shapes-1.md#conflictexception), [`InternalServerException`](shapes-1.md#internalserverexception), [`ServiceQuotaExceededException`](shapes-1.md#servicequotaexceededexception), [`ThrottlingException`](shapes-1.md#throttlingexception), [`ValidationException`](shapes-1.md#validationexception)

### `CreateModel`

- Deprecated: End of support notice: On October 7, 2026, AWS ended support for Amazon Lookout for Equipment. For more information, see https://aws.amazon.com/products/lifecycle/
- Creates a machine learning model for data inference.<br>A machine-learning (ML) model is a mathematical model that finds patterns in your data. In Amazon Lookout for Equipment, the model learns the patterns of normal behavior and detects abnormal behavior that could be potential equipment failure (or maintenance events). The models are made by analyzing normal data and abnormalities in machine behavior that have already occurred.<br>Your model is trained using a portion of the data from your dataset and uses that data to learn patterns of normal behavior and abnormal patterns that lead to equipment failure. Another portion of the data is used to evaluate the model's accuracy.
- HTTP: `POST /` with `X-Amz-Target: AWSLookoutEquipmentFrontendService.CreateModel`
- CLI: not listed in the AWS CLI v2 command reference (2.42.7)
- boto3: `create_model` (client `lookoutequipment`)
- IAM actions: `lookoutequipment:CreateModel`, `lookoutequipment:TagResource`, `iam:PassRole`

Request (`CreateModelRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `ModelName` | string | yes | length 1..200; pattern `^[0-9a-zA-Z_-]{1,200}$` | The name for the machine learning model to be created. |
| `DatasetName` | string | yes | length 1..200; pattern `^[0-9a-zA-Z_-]{1,200}$` | The name of the dataset for the machine learning model being created. |
| `DatasetSchema` | [DatasetSchema](shapes-1.md#datasetschema) | no |  | The data schema for the machine learning model being created. |
| `LabelsInputConfiguration` | [LabelsInputConfiguration](shapes-1.md#labelsinputconfiguration) | no |  | The input configuration for the labels being used for the machine learning model that's being created. |
| `ClientToken` | string | yes | length 1..256; pattern `^\p{ASCII}{1,256}$` | A unique identifier for the request. If you do not set the client request token, Amazon Lookout for Equipment generates one. |
| `TrainingDataStartTime` | timestamp | no |  | Indicates the time reference in the dataset that should be used to begin the subset of training data for the machine learning model. |
| `TrainingDataEndTime` | timestamp | no |  | Indicates the time reference in the dataset that should be used to end the subset of training data for the machine learning model. |
| `EvaluationDataStartTime` | timestamp | no |  | Indicates the time reference in the dataset that should be used to begin the subset of evaluation data for the machine learning model. |
| `EvaluationDataEndTime` | timestamp | no |  | Indicates the time reference in the dataset that should be used to end the subset of evaluation data for the machine learning model. |
| `RoleArn` | string | no | length 20..2048; pattern `^arn:aws(-[^:]+)?:iam::[0-9]{12}:role/.+$` | The Amazon Resource Name (ARN) of a role with permission to access the data source being used to create the machine learning model. |
| `DataPreProcessingConfiguration` | [DataPreProcessingConfiguration](shapes-1.md#datapreprocessingconfiguration) | no |  | The configuration is the `TargetSamplingRate`, which is the sampling rate of the data after post processing by Amazon Lookout for Equipment. For example, if you provide data that has been collected at a 1 second level and you want the system to resample the data at a 1 minute rate before training, the `TargetSamplingRate` is 1 minute.<br>When providing a value for the `TargetSamplingRate`, you must attach the prefix "PT" to the rate you want. The value for a 1 second rate is therefore PT1S, the value for a 15 minute rate is PT15M, and the value for a 1 hour rate is PT1H |
| `ServerSideKmsKeyId` | string | no | length 1..2048; pattern `^[A-Za-z0-9][A-Za-z0-9:_/+=,@.-]{0,2048}$` | Provides the identifier of the KMS key used to encrypt model data by Amazon Lookout for Equipment. |
| `Tags` | list<[Tag](shapes-1.md#tag)> | no | length 0..200 | Any tags associated with the machine learning model being created. |
| `OffCondition` | string | no | length 1..2048 | Indicates that the asset associated with this sensor has been shut off. As long as this condition is met, Lookout for Equipment will not use data from this asset for training, evaluation, or inference. |
| `ModelDiagnosticsOutputConfiguration` | [ModelDiagnosticsOutputConfiguration](shapes-1.md#modeldiagnosticsoutputconfiguration) | no |  | The Amazon S3 location where you want Amazon Lookout for Equipment to save the pointwise model diagnostics. You must also specify the `RoleArn` request parameter. |

Response (`CreateModelResponse`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `ModelArn` | string | length 20..2048; pattern `^arn:aws(-[^:]+)?:lookoutequipment:[a-zA-Z0-9\-]*:[0-9]{12}:model\/.+$` | The Amazon Resource Name (ARN) of the model being created. |
| `Status` | [ModelStatus](shapes-1.md#modelstatus) |  | Indicates the status of the `CreateModel` operation. |

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`ConflictException`](shapes-1.md#conflictexception), [`InternalServerException`](shapes-1.md#internalserverexception), [`ResourceNotFoundException`](shapes-1.md#resourcenotfoundexception), [`ServiceQuotaExceededException`](shapes-1.md#servicequotaexceededexception), [`ThrottlingException`](shapes-1.md#throttlingexception), [`ValidationException`](shapes-1.md#validationexception)

### `CreateRetrainingScheduler`

- Deprecated: End of support notice: On October 7, 2026, AWS ended support for Amazon Lookout for Equipment. For more information, see https://aws.amazon.com/products/lifecycle/
- Creates a retraining scheduler on the specified model.
- HTTP: `POST /` with `X-Amz-Target: AWSLookoutEquipmentFrontendService.CreateRetrainingScheduler`
- CLI: not listed in the AWS CLI v2 command reference (2.42.7)
- boto3: `create_retraining_scheduler` (client `lookoutequipment`)
- IAM actions: `lookoutequipment:CreateRetrainingScheduler`

Request (`CreateRetrainingSchedulerRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `ModelName` | string | yes | length 1..200; pattern `^[0-9a-zA-Z_-]{1,200}$` | The name of the model to add the retraining scheduler to. |
| `RetrainingStartDate` | timestamp | no |  | The start date for the retraining scheduler. Lookout for Equipment truncates the time you provide to the nearest UTC day. |
| `RetrainingFrequency` | string | yes | length 1..10; pattern `^P(\dY)?(\d{1,2}M)?(\d{1,3}D)?$` | This parameter uses the [ISO 8601](https://en.wikipedia.org/wiki/ISO_8601#Durations) standard to set the frequency at which you want retraining to occur in terms of Years, Months, and/or Days (note: other parameters like Time are not currently supported). The minimum value is 30 days (P30D) and the maximum value is 1 year (P1Y). For example, the following values are valid:<br>- P3M15D – Every 3 months and 15 days<br>- P2M – Every 2 months<br>- P150D – Every 150 days |
| `LookbackWindow` | string | yes | pattern `^P180D$\|^P360D$\|^P540D$\|^P720D$` | The number of past days of data that will be used for retraining. |
| `PromoteMode` | [ModelPromoteMode](shapes-1.md#modelpromotemode) | no |  | Indicates how the service will use new models. In `MANAGED` mode, new models will automatically be used for inference if they have better performance than the current model. In `MANUAL` mode, the new models will not be used [until they are manually activated](https://docs.aws.amazon.com/lookout-for-equipment/latest/ug/versioning-model.html#model-activation). |
| `ClientToken` | string | yes | length 1..256; pattern `^\p{ASCII}{1,256}$` | A unique identifier for the request. If you do not set the client request token, Amazon Lookout for Equipment generates one. |

Response (`CreateRetrainingSchedulerResponse`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `ModelName` | string | length 1..200; pattern `^[0-9a-zA-Z_-]{1,200}$` | The name of the model that you added the retraining scheduler to. |
| `ModelArn` | string | length 20..2048; pattern `^arn:aws(-[^:]+)?:lookoutequipment:[a-zA-Z0-9\-]*:[0-9]{12}:model\/.+$` | The ARN of the model that you added the retraining scheduler to. |
| `Status` | [RetrainingSchedulerStatus](shapes-1.md#retrainingschedulerstatus) |  | The status of the retraining scheduler. |

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`ConflictException`](shapes-1.md#conflictexception), [`InternalServerException`](shapes-1.md#internalserverexception), [`ResourceNotFoundException`](shapes-1.md#resourcenotfoundexception), [`ThrottlingException`](shapes-1.md#throttlingexception), [`ValidationException`](shapes-1.md#validationexception)

### `DeleteDataset`

- Deprecated: End of support notice: On October 7, 2026, AWS ended support for Amazon Lookout for Equipment. For more information, see https://aws.amazon.com/products/lifecycle/
- Deletes a dataset and associated artifacts. The operation will check to see if any inference scheduler or data ingestion job is currently using the dataset, and if there isn't, the dataset, its metadata, and any associated data stored in S3 will be deleted. This does not affect any models that used this dataset for training and evaluation, but does prevent it from being used in the future.
- HTTP: `POST /` with `X-Amz-Target: AWSLookoutEquipmentFrontendService.DeleteDataset`
- CLI: not listed in the AWS CLI v2 command reference (2.42.7)
- boto3: `delete_dataset` (client `lookoutequipment`)
- IAM actions: `lookoutequipment:DeleteDataset`

Request (`DeleteDatasetRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `DatasetName` | string | yes | length 1..200; pattern `^[0-9a-zA-Z_-]{1,200}$` | The name of the dataset to be deleted. |

Response: none

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`ConflictException`](shapes-1.md#conflictexception), [`InternalServerException`](shapes-1.md#internalserverexception), [`ResourceNotFoundException`](shapes-1.md#resourcenotfoundexception), [`ThrottlingException`](shapes-1.md#throttlingexception), [`ValidationException`](shapes-1.md#validationexception)

### `DeleteInferenceScheduler`

- Deprecated: End of support notice: On October 7, 2026, AWS ended support for Amazon Lookout for Equipment. For more information, see https://aws.amazon.com/products/lifecycle/
- Deletes an inference scheduler that has been set up. Prior inference results will not be deleted.
- HTTP: `POST /` with `X-Amz-Target: AWSLookoutEquipmentFrontendService.DeleteInferenceScheduler`
- CLI: not listed in the AWS CLI v2 command reference (2.42.7)
- boto3: `delete_inference_scheduler` (client `lookoutequipment`)
- IAM actions: `lookoutequipment:DeleteInferenceScheduler`

Request (`DeleteInferenceSchedulerRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `InferenceSchedulerName` | string | yes | length 1..200; pattern `^[0-9a-zA-Z_-]{1,200}$` | The name of the inference scheduler to be deleted. |

Response: none

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`ConflictException`](shapes-1.md#conflictexception), [`InternalServerException`](shapes-1.md#internalserverexception), [`ResourceNotFoundException`](shapes-1.md#resourcenotfoundexception), [`ThrottlingException`](shapes-1.md#throttlingexception), [`ValidationException`](shapes-1.md#validationexception)

### `DeleteLabel`

- Deprecated: End of support notice: On October 7, 2026, AWS ended support for Amazon Lookout for Equipment. For more information, see https://aws.amazon.com/products/lifecycle/
- Deletes a label.
- HTTP: `POST /` with `X-Amz-Target: AWSLookoutEquipmentFrontendService.DeleteLabel`
- CLI: not listed in the AWS CLI v2 command reference (2.42.7)
- boto3: `delete_label` (client `lookoutequipment`)
- IAM actions: `lookoutequipment:DeleteLabel`

Request (`DeleteLabelRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `LabelGroupName` | string | yes | length 1..200; pattern `^[0-9a-zA-Z_-]{1,200}$` | The name of the label group that contains the label that you want to delete. Data in this field will be retained for service usage. Follow best practices for the security of your data. |
| `LabelId` | string | yes | length 0..32; pattern `^[A-Fa-f0-9]{0,32}$` | The ID of the label that you want to delete. |

Response: none

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`ConflictException`](shapes-1.md#conflictexception), [`InternalServerException`](shapes-1.md#internalserverexception), [`ResourceNotFoundException`](shapes-1.md#resourcenotfoundexception), [`ThrottlingException`](shapes-1.md#throttlingexception), [`ValidationException`](shapes-1.md#validationexception)

### `DeleteLabelGroup`

- Deprecated: End of support notice: On October 7, 2026, AWS ended support for Amazon Lookout for Equipment. For more information, see https://aws.amazon.com/products/lifecycle/
- Deletes a group of labels.
- HTTP: `POST /` with `X-Amz-Target: AWSLookoutEquipmentFrontendService.DeleteLabelGroup`
- CLI: not listed in the AWS CLI v2 command reference (2.42.7)
- boto3: `delete_label_group` (client `lookoutequipment`)
- IAM actions: `lookoutequipment:DeleteLabelGroup`

Request (`DeleteLabelGroupRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `LabelGroupName` | string | yes | length 1..200; pattern `^[0-9a-zA-Z_-]{1,200}$` | The name of the label group that you want to delete. Data in this field will be retained for service usage. Follow best practices for the security of your data. |

Response: none

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`ConflictException`](shapes-1.md#conflictexception), [`InternalServerException`](shapes-1.md#internalserverexception), [`ResourceNotFoundException`](shapes-1.md#resourcenotfoundexception), [`ThrottlingException`](shapes-1.md#throttlingexception), [`ValidationException`](shapes-1.md#validationexception)

### `DeleteModel`

- Deprecated: End of support notice: On October 7, 2026, AWS ended support for Amazon Lookout for Equipment. For more information, see https://aws.amazon.com/products/lifecycle/
- Deletes a machine learning model currently available for Amazon Lookout for Equipment. This will prevent it from being used with an inference scheduler, even one that is already set up.
- HTTP: `POST /` with `X-Amz-Target: AWSLookoutEquipmentFrontendService.DeleteModel`
- CLI: not listed in the AWS CLI v2 command reference (2.42.7)
- boto3: `delete_model` (client `lookoutequipment`)
- IAM actions: `lookoutequipment:DeleteModel`

Request (`DeleteModelRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `ModelName` | string | yes | length 1..200; pattern `^[0-9a-zA-Z_-]{1,200}$` | The name of the machine learning model to be deleted. |

Response: none

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`ConflictException`](shapes-1.md#conflictexception), [`InternalServerException`](shapes-1.md#internalserverexception), [`ResourceNotFoundException`](shapes-1.md#resourcenotfoundexception), [`ThrottlingException`](shapes-1.md#throttlingexception), [`ValidationException`](shapes-1.md#validationexception)

### `DeleteResourcePolicy`

- Deprecated: End of support notice: On October 7, 2026, AWS ended support for Amazon Lookout for Equipment. For more information, see https://aws.amazon.com/products/lifecycle/
- Deletes the resource policy attached to the resource.
- HTTP: `POST /` with `X-Amz-Target: AWSLookoutEquipmentFrontendService.DeleteResourcePolicy`
- CLI: not listed in the AWS CLI v2 command reference (2.42.7)
- boto3: `delete_resource_policy` (client `lookoutequipment`)
- IAM actions: `lookoutequipment:DeleteResourcePolicy`

Request (`DeleteResourcePolicyRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `ResourceArn` | string | yes | length 20..2048; pattern `^arn:aws(-[^:]+)?:lookoutequipment:[a-zA-Z0-9\-]*:[0-9]{12}:.+$` | The Amazon Resource Name (ARN) of the resource for which the resource policy should be deleted. |

Response: none

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`ConflictException`](shapes-1.md#conflictexception), [`InternalServerException`](shapes-1.md#internalserverexception), [`ResourceNotFoundException`](shapes-1.md#resourcenotfoundexception), [`ThrottlingException`](shapes-1.md#throttlingexception), [`ValidationException`](shapes-1.md#validationexception)

### `DeleteRetrainingScheduler`

- Deprecated: End of support notice: On October 7, 2026, AWS ended support for Amazon Lookout for Equipment. For more information, see https://aws.amazon.com/products/lifecycle/
- Deletes a retraining scheduler from a model. The retraining scheduler must be in the `STOPPED` status.
- HTTP: `POST /` with `X-Amz-Target: AWSLookoutEquipmentFrontendService.DeleteRetrainingScheduler`
- CLI: not listed in the AWS CLI v2 command reference (2.42.7)
- boto3: `delete_retraining_scheduler` (client `lookoutequipment`)
- IAM actions: `lookoutequipment:DeleteRetrainingScheduler`

Request (`DeleteRetrainingSchedulerRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `ModelName` | string | yes | length 1..200; pattern `^[0-9a-zA-Z_-]{1,200}$` | The name of the model whose retraining scheduler you want to delete. |

Response: none

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`ConflictException`](shapes-1.md#conflictexception), [`InternalServerException`](shapes-1.md#internalserverexception), [`ResourceNotFoundException`](shapes-1.md#resourcenotfoundexception), [`ThrottlingException`](shapes-1.md#throttlingexception), [`ValidationException`](shapes-1.md#validationexception)

Example from the model (`smithy.api#examples` of `DeleteRetrainingScheduler`, lines 2547-2553 of the model file, verbatim): Deletes a retraining scheduler

```json
          {
            "title": "Deletes a retraining scheduler",
            "documentation": "",
            "input": {
              "ModelName": "sample-model"
            }
          }
```

### `DescribeDataIngestionJob`

- Deprecated: End of support notice: On October 7, 2026, AWS ended support for Amazon Lookout for Equipment. For more information, see https://aws.amazon.com/products/lifecycle/
- Provides information on a specific data ingestion job such as creation time, dataset ARN, and status.
- HTTP: `POST /` with `X-Amz-Target: AWSLookoutEquipmentFrontendService.DescribeDataIngestionJob`
- CLI: not listed in the AWS CLI v2 command reference (2.42.7)
- boto3: `describe_data_ingestion_job` (client `lookoutequipment`)
- IAM actions: `lookoutequipment:DescribeDataIngestionJob`

Request (`DescribeDataIngestionJobRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `JobId` | string | yes | length 0..32; pattern `^[A-Fa-f0-9]{0,32}$` | The job ID of the data ingestion job. |

Response (`DescribeDataIngestionJobResponse`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `JobId` | string | length 0..32; pattern `^[A-Fa-f0-9]{0,32}$` | Indicates the job ID of the data ingestion job. |
| `DatasetArn` | string | length 20..2048; pattern `^arn:aws(-[^:]+)?:lookoutequipment:[a-zA-Z0-9\-]*:[0-9]{12}:dataset\/[0-9a-zA-Z_-]{1,200}\/.+$` | The Amazon Resource Name (ARN) of the dataset being used in the data ingestion job. |
| `IngestionInputConfiguration` | [IngestionInputConfiguration](shapes-1.md#ingestioninputconfiguration) |  | Specifies the S3 location configuration for the data input for the data ingestion job. |
| `RoleArn` | string | length 20..2048; pattern `^arn:aws(-[^:]+)?:iam::[0-9]{12}:role/.+$` | The Amazon Resource Name (ARN) of an IAM role with permission to access the data source being ingested. |
| `CreatedAt` | timestamp |  | The time at which the data ingestion job was created. |
| `Status` | [IngestionJobStatus](shapes-1.md#ingestionjobstatus) |  | Indicates the status of the `DataIngestionJob` operation. |
| `FailedReason` | string | length 1..5000; pattern `^[\P{M}\p{M}]{1,5000}$` | Specifies the reason for failure when a data ingestion job has failed. |
| `DataQualitySummary` | [DataQualitySummary](shapes-1.md#dataqualitysummary) |  | Gives statistics about a completed ingestion job. These statistics primarily relate to quantifying incorrect data such as MissingCompleteSensorData, MissingSensorData, UnsupportedDateFormats, InsufficientSensorData, and DuplicateTimeStamps. |
| `IngestedFilesSummary` | [IngestedFilesSummary](shapes-1.md#ingestedfilessummary) |  |  |
| `StatusDetail` | string | length 1..5000; pattern `^[\P{M}\p{M}]{1,5000}$` | Provides details about status of the ingestion job that is currently in progress. |
| `IngestedDataSize` | long | range 0.. | Indicates the size of the ingested dataset. |
| `DataStartTime` | timestamp |  | Indicates the earliest timestamp corresponding to data that was successfully ingested during this specific ingestion job. |
| `DataEndTime` | timestamp |  | Indicates the latest timestamp corresponding to data that was successfully ingested during this specific ingestion job. |
| `SourceDatasetArn` | string | length 20..2048; pattern `^arn:aws(-[^:]+)?:lookoutequipment:[a-zA-Z0-9\-]*:[0-9]{12}:dataset\/[0-9a-zA-Z_-]{1,200}\/.+$` | The Amazon Resource Name (ARN) of the source dataset from which the data used for the data ingestion job was imported from. |

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`InternalServerException`](shapes-1.md#internalserverexception), [`ResourceNotFoundException`](shapes-1.md#resourcenotfoundexception), [`ThrottlingException`](shapes-1.md#throttlingexception), [`ValidationException`](shapes-1.md#validationexception)

### `DescribeDataset`

- Deprecated: End of support notice: On October 7, 2026, AWS ended support for Amazon Lookout for Equipment. For more information, see https://aws.amazon.com/products/lifecycle/
- Provides a JSON description of the data in each time series dataset, including names, column names, and data types.
- HTTP: `POST /` with `X-Amz-Target: AWSLookoutEquipmentFrontendService.DescribeDataset`
- CLI: not listed in the AWS CLI v2 command reference (2.42.7)
- boto3: `describe_dataset` (client `lookoutequipment`)
- IAM actions: `lookoutequipment:DescribeDataset`

Request (`DescribeDatasetRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `DatasetName` | string | yes | length 1..200; pattern `^[0-9a-zA-Z_-]{1,200}$` | The name of the dataset to be described. |

Response (`DescribeDatasetResponse`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `DatasetName` | string | length 1..200; pattern `^[0-9a-zA-Z_-]{1,200}$` | The name of the dataset being described. |
| `DatasetArn` | string | length 20..2048; pattern `^arn:aws(-[^:]+)?:lookoutequipment:[a-zA-Z0-9\-]*:[0-9]{12}:dataset\/[0-9a-zA-Z_-]{1,200}\/.+$` | The Amazon Resource Name (ARN) of the dataset being described. |
| `CreatedAt` | timestamp |  | Specifies the time the dataset was created in Lookout for Equipment. |
| `LastUpdatedAt` | timestamp |  | Specifies the time the dataset was last updated, if it was. |
| `Status` | [DatasetStatus](shapes-1.md#datasetstatus) |  | Indicates the status of the dataset. |
| `Schema` | string | length 1..1000000 | A JSON description of the data that is in each time series dataset, including names, column names, and data types. |
| `ServerSideKmsKeyId` | string | length 1..1024; pattern `^arn:aws[a-z\-]*:kms:[a-z0-9\-]*:\d{12}:[\w\-\/]+$` | Provides the identifier of the KMS key used to encrypt dataset data by Amazon Lookout for Equipment. |
| `IngestionInputConfiguration` | [IngestionInputConfiguration](shapes-1.md#ingestioninputconfiguration) |  | Specifies the S3 location configuration for the data input for the data ingestion job. |
| `DataQualitySummary` | [DataQualitySummary](shapes-1.md#dataqualitysummary) |  | Gives statistics associated with the given dataset for the latest successful associated ingestion job id. These statistics primarily relate to quantifying incorrect data such as MissingCompleteSensorData, MissingSensorData, UnsupportedDateFormats, InsufficientSensorData, and DuplicateTimeStamps. |
| `IngestedFilesSummary` | [IngestedFilesSummary](shapes-1.md#ingestedfilessummary) |  | IngestedFilesSummary associated with the given dataset for the latest successful associated ingestion job id. |
| `RoleArn` | string | length 20..2048; pattern `^arn:aws(-[^:]+)?:iam::[0-9]{12}:role/.+$` | The Amazon Resource Name (ARN) of the IAM role that you are using for this the data ingestion job. |
| `DataStartTime` | timestamp |  | Indicates the earliest timestamp corresponding to data that was successfully ingested during the most recent ingestion of this particular dataset. |
| `DataEndTime` | timestamp |  | Indicates the latest timestamp corresponding to data that was successfully ingested during the most recent ingestion of this particular dataset. |
| `SourceDatasetArn` | string | length 20..2048; pattern `^arn:aws(-[^:]+)?:lookoutequipment:[a-zA-Z0-9\-]*:[0-9]{12}:dataset\/[0-9a-zA-Z_-]{1,200}\/.+$` | The Amazon Resource Name (ARN) of the source dataset from which the current data being described was imported from. |

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`InternalServerException`](shapes-1.md#internalserverexception), [`ResourceNotFoundException`](shapes-1.md#resourcenotfoundexception), [`ThrottlingException`](shapes-1.md#throttlingexception), [`ValidationException`](shapes-1.md#validationexception)

### `DescribeInferenceScheduler`

- Deprecated: End of support notice: On October 7, 2026, AWS ended support for Amazon Lookout for Equipment. For more information, see https://aws.amazon.com/products/lifecycle/
- Specifies information about the inference scheduler being used, including name, model, status, and associated metadata
- HTTP: `POST /` with `X-Amz-Target: AWSLookoutEquipmentFrontendService.DescribeInferenceScheduler`
- CLI: not listed in the AWS CLI v2 command reference (2.42.7)
- boto3: `describe_inference_scheduler` (client `lookoutequipment`)
- IAM actions: `lookoutequipment:DescribeInferenceScheduler`

Request (`DescribeInferenceSchedulerRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `InferenceSchedulerName` | string | yes | length 1..200; pattern `^[0-9a-zA-Z_-]{1,200}$` | The name of the inference scheduler being described. |

Response (`DescribeInferenceSchedulerResponse`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `ModelArn` | string | length 20..2048; pattern `^arn:aws(-[^:]+)?:lookoutequipment:[a-zA-Z0-9\-]*:[0-9]{12}:model\/.+$` | The Amazon Resource Name (ARN) of the machine learning model of the inference scheduler being described. |
| `ModelName` | string | length 1..200; pattern `^[0-9a-zA-Z_-]{1,200}$` | The name of the machine learning model of the inference scheduler being described. |
| `InferenceSchedulerName` | string | length 1..200; pattern `^[0-9a-zA-Z_-]{1,200}$` | The name of the inference scheduler being described. |
| `InferenceSchedulerArn` | string | length 20..2048; pattern `^arn:aws(-[^:]+)?:lookoutequipment:[a-zA-Z0-9\-]*:[0-9]{12}:inference-scheduler\/.+$` | The Amazon Resource Name (ARN) of the inference scheduler being described. |
| `Status` | [InferenceSchedulerStatus](shapes-1.md#inferenceschedulerstatus) |  | Indicates the status of the inference scheduler. |
| `DataDelayOffsetInMinutes` | long | range 0..60 | A period of time (in minutes) by which inference on the data is delayed after the data starts. For instance, if you select an offset delay time of five minutes, inference will not begin on the data until the first data measurement after the five minute mark. For example, if five minutes is selected, the inference scheduler will wake up at the configured frequency with the additional five minute delay time to check the customer S3 bucket. The customer can upload data at the same frequency and they don't need to stop and restart the scheduler when uploading new data. |
| `DataUploadFrequency` | [DataUploadFrequency](shapes-1.md#datauploadfrequency) |  | Specifies how often data is uploaded to the source S3 bucket for the input data. This value is the length of time between data uploads. For instance, if you select 5 minutes, Amazon Lookout for Equipment will upload the real-time data to the source bucket once every 5 minutes. This frequency also determines how often Amazon Lookout for Equipment starts a scheduled inference on your data. In this example, it starts once every 5 minutes. |
| `CreatedAt` | timestamp |  | Specifies the time at which the inference scheduler was created. |
| `UpdatedAt` | timestamp |  | Specifies the time at which the inference scheduler was last updated, if it was. |
| `DataInputConfiguration` | [InferenceInputConfiguration](shapes-1.md#inferenceinputconfiguration) |  | Specifies configuration information for the input data for the inference scheduler, including delimiter, format, and dataset location. |
| `DataOutputConfiguration` | [InferenceOutputConfiguration](shapes-1.md#inferenceoutputconfiguration) |  | Specifies information for the output results for the inference scheduler, including the output S3 location. |
| `RoleArn` | string | length 20..2048; pattern `^arn:aws(-[^:]+)?:iam::[0-9]{12}:role/.+$` | The Amazon Resource Name (ARN) of a role with permission to access the data source for the inference scheduler being described. |
| `ServerSideKmsKeyId` | string | length 1..1024; pattern `^arn:aws[a-z\-]*:kms:[a-z0-9\-]*:\d{12}:[\w\-\/]+$` | Provides the identifier of the KMS key used to encrypt inference scheduler data by Amazon Lookout for Equipment. |
| `LatestInferenceResult` | [LatestInferenceResult](shapes-1.md#latestinferenceresult) |  | Indicates whether the latest execution for the inference scheduler was Anomalous (anomalous events found) or Normal (no anomalous events found). |

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`InternalServerException`](shapes-1.md#internalserverexception), [`ResourceNotFoundException`](shapes-1.md#resourcenotfoundexception), [`ThrottlingException`](shapes-1.md#throttlingexception), [`ValidationException`](shapes-1.md#validationexception)

### `DescribeLabel`

- Deprecated: End of support notice: On October 7, 2026, AWS ended support for Amazon Lookout for Equipment. For more information, see https://aws.amazon.com/products/lifecycle/
- Returns the name of the label.
- HTTP: `POST /` with `X-Amz-Target: AWSLookoutEquipmentFrontendService.DescribeLabel`
- CLI: not listed in the AWS CLI v2 command reference (2.42.7)
- boto3: `describe_label` (client `lookoutequipment`)
- IAM actions: `lookoutequipment:Describelabel`

Request (`DescribeLabelRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `LabelGroupName` | string | yes | length 1..200; pattern `^[0-9a-zA-Z_-]{1,200}$` | Returns the name of the group containing the label. |
| `LabelId` | string | yes | length 0..32; pattern `^[A-Fa-f0-9]{0,32}$` | Returns the ID of the label. |

Response (`DescribeLabelResponse`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `LabelGroupName` | string | length 1..200; pattern `^[0-9a-zA-Z_-]{1,200}$` | The name of the requested label group. |
| `LabelGroupArn` | string | length 20..2048; pattern `^arn:aws(-[^:]+)?:lookoutequipment:[a-zA-Z0-9\-]*:[0-9]{12}:label-group\/.+$` | The Amazon Resource Name (ARN) of the requested label group. |
| `LabelId` | string | length 0..32; pattern `^[A-Fa-f0-9]{0,32}$` | The ID of the requested label. |
| `StartTime` | timestamp |  | The start time of the requested label. |
| `EndTime` | timestamp |  | The end time of the requested label. |
| `Rating` | [LabelRating](shapes-1.md#labelrating) |  | Indicates whether a labeled event represents an anomaly. |
| `FaultCode` | string | length 1..100; pattern `^[\P{M}\p{M}]{1,100}$` | Indicates the type of anomaly associated with the label.<br>Data in this field will be retained for service usage. Follow best practices for the security of your data. |
| `Notes` | string | length 1..2560; pattern `^[\P{M}\p{M}]{1,2560}$` | Metadata providing additional information about the label.<br>Data in this field will be retained for service usage. Follow best practices for the security of your data. |
| `Equipment` | string | length 1..200; pattern `^[\P{M}\p{M}]{1,200}$` | Indicates that a label pertains to a particular piece of equipment. |
| `CreatedAt` | timestamp |  | The time at which the label was created. |

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`InternalServerException`](shapes-1.md#internalserverexception), [`ResourceNotFoundException`](shapes-1.md#resourcenotfoundexception), [`ThrottlingException`](shapes-1.md#throttlingexception), [`ValidationException`](shapes-1.md#validationexception)

### `DescribeLabelGroup`

- Deprecated: End of support notice: On October 7, 2026, AWS ended support for Amazon Lookout for Equipment. For more information, see https://aws.amazon.com/products/lifecycle/
- Returns information about the label group.
- HTTP: `POST /` with `X-Amz-Target: AWSLookoutEquipmentFrontendService.DescribeLabelGroup`
- CLI: not listed in the AWS CLI v2 command reference (2.42.7)
- boto3: `describe_label_group` (client `lookoutequipment`)
- IAM actions: `lookoutequipment:DescribeLabelGroup`

Request (`DescribeLabelGroupRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `LabelGroupName` | string | yes | length 1..200; pattern `^[0-9a-zA-Z_-]{1,200}$` | Returns the name of the label group. |

Response (`DescribeLabelGroupResponse`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `LabelGroupName` | string | length 1..200; pattern `^[0-9a-zA-Z_-]{1,200}$` | The name of the label group. |
| `LabelGroupArn` | string | length 20..2048; pattern `^arn:aws(-[^:]+)?:lookoutequipment:[a-zA-Z0-9\-]*:[0-9]{12}:label-group\/.+$` | The Amazon Resource Name (ARN) of the label group. |
| `FaultCodes` | list<string> | length 0..50 | Codes indicating the type of anomaly associated with the labels in the lagbel group. |
| `CreatedAt` | timestamp |  | The time at which the label group was created. |
| `UpdatedAt` | timestamp |  | The time at which the label group was updated. |

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`InternalServerException`](shapes-1.md#internalserverexception), [`ResourceNotFoundException`](shapes-1.md#resourcenotfoundexception), [`ThrottlingException`](shapes-1.md#throttlingexception), [`ValidationException`](shapes-1.md#validationexception)

### `DescribeModel`

- Deprecated: End of support notice: On October 7, 2026, AWS ended support for Amazon Lookout for Equipment. For more information, see https://aws.amazon.com/products/lifecycle/
- Provides a JSON containing the overall information about a specific machine learning model, including model name and ARN, dataset, training and evaluation information, status, and so on.
- HTTP: `POST /` with `X-Amz-Target: AWSLookoutEquipmentFrontendService.DescribeModel`
- CLI: not listed in the AWS CLI v2 command reference (2.42.7)
- boto3: `describe_model` (client `lookoutequipment`)
- IAM actions: `lookoutequipment:DescribeModel`

Request (`DescribeModelRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `ModelName` | string | yes | length 1..200; pattern `^[0-9a-zA-Z_-]{1,200}$` | The name of the machine learning model to be described. |

Response (`DescribeModelResponse`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `ModelName` | string | length 1..200; pattern `^[0-9a-zA-Z_-]{1,200}$` | The name of the machine learning model being described. |
| `ModelArn` | string | length 20..2048; pattern `^arn:aws(-[^:]+)?:lookoutequipment:[a-zA-Z0-9\-]*:[0-9]{12}:model\/.+$` | The Amazon Resource Name (ARN) of the machine learning model being described. |
| `DatasetName` | string | length 1..200; pattern `^[0-9a-zA-Z_-]{1,200}$` | The name of the dataset being used by the machine learning being described. |
| `DatasetArn` | string | length 20..2048; pattern `^arn:aws(-[^:]+)?:lookoutequipment:[a-zA-Z0-9\-]*:[0-9]{12}:dataset\/[0-9a-zA-Z_-]{1,200}\/.+$` | The Amazon Resouce Name (ARN) of the dataset used to create the machine learning model being described. |
| `Schema` | string | length 1..1000000 | A JSON description of the data that is in each time series dataset, including names, column names, and data types. |
| `LabelsInputConfiguration` | [LabelsInputConfiguration](shapes-1.md#labelsinputconfiguration) |  | Specifies configuration information about the labels input, including its S3 location. |
| `TrainingDataStartTime` | timestamp |  | Indicates the time reference in the dataset that was used to begin the subset of training data for the machine learning model. |
| `TrainingDataEndTime` | timestamp |  | Indicates the time reference in the dataset that was used to end the subset of training data for the machine learning model. |
| `EvaluationDataStartTime` | timestamp |  | Indicates the time reference in the dataset that was used to begin the subset of evaluation data for the machine learning model. |
| `EvaluationDataEndTime` | timestamp |  | Indicates the time reference in the dataset that was used to end the subset of evaluation data for the machine learning model. |
| `RoleArn` | string | length 20..2048; pattern `^arn:aws(-[^:]+)?:iam::[0-9]{12}:role/.+$` | The Amazon Resource Name (ARN) of a role with permission to access the data source for the machine learning model being described. |
| `DataPreProcessingConfiguration` | [DataPreProcessingConfiguration](shapes-1.md#datapreprocessingconfiguration) |  | The configuration is the `TargetSamplingRate`, which is the sampling rate of the data after post processing by Amazon Lookout for Equipment. For example, if you provide data that has been collected at a 1 second level and you want the system to resample the data at a 1 minute rate before training, the `TargetSamplingRate` is 1 minute.<br>When providing a value for the `TargetSamplingRate`, you must attach the prefix "PT" to the rate you want. The value for a 1 second rate is therefore PT1S, the value for a 15 minute rate is PT15M, and the value for a 1 hour rate is PT1H |
| `Status` | [ModelStatus](shapes-1.md#modelstatus) |  | Specifies the current status of the model being described. Status describes the status of the most recent action of the model. |
| `TrainingExecutionStartTime` | timestamp |  | Indicates the time at which the training of the machine learning model began. |
| `TrainingExecutionEndTime` | timestamp |  | Indicates the time at which the training of the machine learning model was completed. |
| `FailedReason` | string | length 1..5000; pattern `^[\P{M}\p{M}]{1,5000}$` | If the training of the machine learning model failed, this indicates the reason for that failure. |
| `ModelMetrics` | string | length 1..50000 | The Model Metrics show an aggregated summary of the model's performance within the evaluation time range. This is the JSON content of the metrics created when evaluating the model. |
| `LastUpdatedTime` | timestamp |  | Indicates the last time the machine learning model was updated. The type of update is not specified. |
| `CreatedAt` | timestamp |  | Indicates the time and date at which the machine learning model was created. |
| `ServerSideKmsKeyId` | string | length 1..1024; pattern `^arn:aws[a-z\-]*:kms:[a-z0-9\-]*:\d{12}:[\w\-\/]+$` | Provides the identifier of the KMS key used to encrypt model data by Amazon Lookout for Equipment. |
| `OffCondition` | string | length 1..2048 | Indicates that the asset associated with this sensor has been shut off. As long as this condition is met, Lookout for Equipment will not use data from this asset for training, evaluation, or inference. |
| `SourceModelVersionArn` | string | length 20..2048; pattern `^arn:aws(-[^:]+)?:lookoutequipment:[a-zA-Z0-9\-]*:[0-9]{12}:model\/[0-9a-zA-Z_-]{1,200}\/.+\/model-version\/[0-9]{1,}$` | The Amazon Resource Name (ARN) of the source model version. This field appears if the active model version was imported. |
| `ImportJobStartTime` | timestamp |  | The date and time when the import job was started. This field appears if the active model version was imported. |
| `ImportJobEndTime` | timestamp |  | The date and time when the import job was completed. This field appears if the active model version was imported. |
| `ActiveModelVersion` | long | range 1.. | The name of the model version used by the inference schedular when running a scheduled inference execution. |
| `ActiveModelVersionArn` | string | length 20..2048; pattern `^arn:aws(-[^:]+)?:lookoutequipment:[a-zA-Z0-9\-]*:[0-9]{12}:model\/[0-9a-zA-Z_-]{1,200}\/.+\/model-version\/[0-9]{1,}$` | The Amazon Resource Name (ARN) of the model version used by the inference scheduler when running a scheduled inference execution. |
| `ModelVersionActivatedAt` | timestamp |  | The date the active model version was activated. |
| `PreviousActiveModelVersion` | long | range 1.. | The model version that was set as the active model version prior to the current active model version. |
| `PreviousActiveModelVersionArn` | string | length 20..2048; pattern `^arn:aws(-[^:]+)?:lookoutequipment:[a-zA-Z0-9\-]*:[0-9]{12}:model\/[0-9a-zA-Z_-]{1,200}\/.+\/model-version\/[0-9]{1,}$` | The ARN of the model version that was set as the active model version prior to the current active model version. |
| `PreviousModelVersionActivatedAt` | timestamp |  | The date and time when the previous active model version was activated. |
| `PriorModelMetrics` | string | length 1..50000 | If the model version was retrained, this field shows a summary of the performance of the prior model on the new training range. You can use the information in this JSON-formatted object to compare the new model version and the prior model version. |
| `LatestScheduledRetrainingFailedReason` | string | length 1..5000; pattern `^[\P{M}\p{M}]{1,5000}$` | If the model version was generated by retraining and the training failed, this indicates the reason for that failure. |
| `LatestScheduledRetrainingStatus` | [ModelVersionStatus](shapes-1.md#modelversionstatus) |  | Indicates the status of the most recent scheduled retraining run. |
| `LatestScheduledRetrainingModelVersion` | long | range 1.. | Indicates the most recent model version that was generated by retraining. |
| `LatestScheduledRetrainingStartTime` | timestamp |  | Indicates the start time of the most recent scheduled retraining run. |
| `LatestScheduledRetrainingAvailableDataInDays` | integer |  | Indicates the number of days of data used in the most recent scheduled retraining run. |
| `NextScheduledRetrainingStartDate` | timestamp |  | Indicates the date and time that the next scheduled retraining run will start on. Lookout for Equipment truncates the time you provide to the nearest UTC day. |
| `AccumulatedInferenceDataStartTime` | timestamp |  | Indicates the start time of the inference data that has been accumulated. |
| `AccumulatedInferenceDataEndTime` | timestamp |  | Indicates the end time of the inference data that has been accumulated. |
| `RetrainingSchedulerStatus` | [RetrainingSchedulerStatus](shapes-1.md#retrainingschedulerstatus) |  | Indicates the status of the retraining scheduler. |
| `ModelDiagnosticsOutputConfiguration` | [ModelDiagnosticsOutputConfiguration](shapes-1.md#modeldiagnosticsoutputconfiguration) |  | Configuration information for the model's pointwise model diagnostics. |
| `ModelQuality` | [ModelQuality](shapes-1.md#modelquality) |  | Provides a quality assessment for a model that uses labels. If Lookout for Equipment determines that the model quality is poor based on training metrics, the value is `POOR_QUALITY_DETECTED`. Otherwise, the value is `QUALITY_THRESHOLD_MET`.<br>If the model is unlabeled, the model quality can't be assessed and the value of `ModelQuality` is `CANNOT_DETERMINE_QUALITY`. In this situation, you can get a model quality assessment by adding labels to the input dataset and retraining the model.<br>For information about using labels with your models, see [Understanding labeling](https://docs.aws.amazon.com/lookout-for-equipment/latest/ug/understanding-labeling.html).<br>For information about improving the quality of a model, see [Best practices with Amazon Lookout for Equipment](https://docs.aws.amazon.com/lookout-for-equipment/latest/ug/best-practices.html). |

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`InternalServerException`](shapes-1.md#internalserverexception), [`ResourceNotFoundException`](shapes-1.md#resourcenotfoundexception), [`ThrottlingException`](shapes-1.md#throttlingexception), [`ValidationException`](shapes-1.md#validationexception)

### `DescribeModelVersion`

- Deprecated: End of support notice: On October 7, 2026, AWS ended support for Amazon Lookout for Equipment. For more information, see https://aws.amazon.com/products/lifecycle/
- Retrieves information about a specific machine learning model version.
- HTTP: `POST /` with `X-Amz-Target: AWSLookoutEquipmentFrontendService.DescribeModelVersion`
- CLI: not listed in the AWS CLI v2 command reference (2.42.7)
- boto3: `describe_model_version` (client `lookoutequipment`)
- IAM actions: `lookoutequipment:DescribeModelVersion`

Request (`DescribeModelVersionRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `ModelName` | string | yes | length 1..200; pattern `^[0-9a-zA-Z_-]{1,200}$` | The name of the machine learning model that this version belongs to. |
| `ModelVersion` | long | yes | range 1.. | The version of the machine learning model. |

Response (`DescribeModelVersionResponse`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `ModelName` | string | length 1..200; pattern `^[0-9a-zA-Z_-]{1,200}$` | The name of the machine learning model that this version belongs to. |
| `ModelArn` | string | length 20..2048; pattern `^arn:aws(-[^:]+)?:lookoutequipment:[a-zA-Z0-9\-]*:[0-9]{12}:model\/.+$` | The Amazon Resource Name (ARN) of the parent machine learning model that this version belong to. |
| `ModelVersion` | long | range 1.. | The version of the machine learning model. |
| `ModelVersionArn` | string | length 20..2048; pattern `^arn:aws(-[^:]+)?:lookoutequipment:[a-zA-Z0-9\-]*:[0-9]{12}:model\/[0-9a-zA-Z_-]{1,200}\/.+\/model-version\/[0-9]{1,}$` | The Amazon Resource Name (ARN) of the model version. |
| `Status` | [ModelVersionStatus](shapes-1.md#modelversionstatus) |  | The current status of the model version. |
| `SourceType` | [ModelVersionSourceType](shapes-1.md#modelversionsourcetype) |  | Indicates whether this model version was created by training or by importing. |
| `DatasetName` | string | length 1..200; pattern `^[0-9a-zA-Z_-]{1,200}$` | The name of the dataset used to train the model version. |
| `DatasetArn` | string | length 20..2048; pattern `^arn:aws(-[^:]+)?:lookoutequipment:[a-zA-Z0-9\-]*:[0-9]{12}:dataset\/[0-9a-zA-Z_-]{1,200}\/.+$` | The Amazon Resource Name (ARN) of the dataset used to train the model version. |
| `Schema` | string | length 1..1000000 | The schema of the data used to train the model version. |
| `LabelsInputConfiguration` | [LabelsInputConfiguration](shapes-1.md#labelsinputconfiguration) |  |  |
| `TrainingDataStartTime` | timestamp |  | The date on which the training data began being gathered. If you imported the version, this is the date that the training data in the source version began being gathered. |
| `TrainingDataEndTime` | timestamp |  | The date on which the training data finished being gathered. If you imported the version, this is the date that the training data in the source version finished being gathered. |
| `EvaluationDataStartTime` | timestamp |  | The date on which the data in the evaluation set began being gathered. If you imported the version, this is the date that the evaluation set data in the source version began being gathered. |
| `EvaluationDataEndTime` | timestamp |  | The date on which the data in the evaluation set began being gathered. If you imported the version, this is the date that the evaluation set data in the source version finished being gathered. |
| `RoleArn` | string | length 20..2048; pattern `^arn:aws(-[^:]+)?:iam::[0-9]{12}:role/.+$` | The Amazon Resource Name (ARN) of the role that was used to train the model version. |
| `DataPreProcessingConfiguration` | [DataPreProcessingConfiguration](shapes-1.md#datapreprocessingconfiguration) |  |  |
| `TrainingExecutionStartTime` | timestamp |  | The time when the training of the version began. |
| `TrainingExecutionEndTime` | timestamp |  | The time when the training of the version completed. |
| `FailedReason` | string | length 1..5000; pattern `^[\P{M}\p{M}]{1,5000}$` | The failure message if the training of the model version failed. |
| `ModelMetrics` | string | length 1..50000 | Shows an aggregated summary, in JSON format, of the model's performance within the evaluation time range. These metrics are created when evaluating the model. |
| `LastUpdatedTime` | timestamp |  | Indicates the last time the machine learning model version was updated. |
| `CreatedAt` | timestamp |  | Indicates the time and date at which the machine learning model version was created. |
| `ServerSideKmsKeyId` | string | length 1..1024; pattern `^arn:aws[a-z\-]*:kms:[a-z0-9\-]*:\d{12}:[\w\-\/]+$` | The identifier of the KMS key key used to encrypt model version data by Amazon Lookout for Equipment. |
| `OffCondition` | string | length 1..2048 | Indicates that the asset associated with this sensor has been shut off. As long as this condition is met, Lookout for Equipment will not use data from this asset for training, evaluation, or inference. |
| `SourceModelVersionArn` | string | length 20..2048; pattern `^arn:aws(-[^:]+)?:lookoutequipment:[a-zA-Z0-9\-]*:[0-9]{12}:model\/[0-9a-zA-Z_-]{1,200}\/.+\/model-version\/[0-9]{1,}$` | If model version was imported, then this field is the arn of the source model version. |
| `ImportJobStartTime` | timestamp |  | The date and time when the import job began. This field appears if the model version was imported. |
| `ImportJobEndTime` | timestamp |  | The date and time when the import job completed. This field appears if the model version was imported. |
| `ImportedDataSizeInBytes` | long | range 0.. | The size in bytes of the imported data. This field appears if the model version was imported. |
| `PriorModelMetrics` | string | length 1..50000 | If the model version was retrained, this field shows a summary of the performance of the prior model on the new training range. You can use the information in this JSON-formatted object to compare the new model version and the prior model version. |
| `RetrainingAvailableDataInDays` | integer |  | Indicates the number of days of data used in the most recent scheduled retraining run. |
| `AutoPromotionResult` | [AutoPromotionResult](shapes-1.md#autopromotionresult) |  | Indicates whether the model version was promoted to be the active version after retraining or if there was an error with or cancellation of the retraining. |
| `AutoPromotionResultReason` | string | length 1..256 | Indicates the reason for the `AutoPromotionResult`. For example, a model might not be promoted if its performance was worse than the active version, if there was an error during training, or if the retraining scheduler was using `MANUAL` promote mode. The model will be promoted in `MANAGED` promote mode if the performance is better than the previous model. |
| `ModelDiagnosticsOutputConfiguration` | [ModelDiagnosticsOutputConfiguration](shapes-1.md#modeldiagnosticsoutputconfiguration) |  | The Amazon S3 location where Amazon Lookout for Equipment saves the pointwise model diagnostics for the model version. |
| `ModelDiagnosticsResultsObject` | [S3Object](shapes-1.md#s3object) |  | The Amazon S3 output prefix for where Lookout for Equipment saves the pointwise model diagnostics for the model version. |
| `ModelQuality` | [ModelQuality](shapes-1.md#modelquality) |  | Provides a quality assessment for a model that uses labels. If Lookout for Equipment determines that the model quality is poor based on training metrics, the value is `POOR_QUALITY_DETECTED`. Otherwise, the value is `QUALITY_THRESHOLD_MET`.<br>If the model is unlabeled, the model quality can't be assessed and the value of `ModelQuality` is `CANNOT_DETERMINE_QUALITY`. In this situation, you can get a model quality assessment by adding labels to the input dataset and retraining the model.<br>For information about using labels with your models, see [Understanding labeling](https://docs.aws.amazon.com/lookout-for-equipment/latest/ug/understanding-labeling.html).<br>For information about improving the quality of a model, see [Best practices with Amazon Lookout for Equipment](https://docs.aws.amazon.com/lookout-for-equipment/latest/ug/best-practices.html). |

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`InternalServerException`](shapes-1.md#internalserverexception), [`ResourceNotFoundException`](shapes-1.md#resourcenotfoundexception), [`ThrottlingException`](shapes-1.md#throttlingexception), [`ValidationException`](shapes-1.md#validationexception)

### `DescribeResourcePolicy`

- Deprecated: End of support notice: On October 7, 2026, AWS ended support for Amazon Lookout for Equipment. For more information, see https://aws.amazon.com/products/lifecycle/
- Provides the details of a resource policy attached to a resource.
- HTTP: `POST /` with `X-Amz-Target: AWSLookoutEquipmentFrontendService.DescribeResourcePolicy`
- CLI: not listed in the AWS CLI v2 command reference (2.42.7)
- boto3: `describe_resource_policy` (client `lookoutequipment`)
- IAM actions: `lookoutequipment:DescribeResourcePolicy`

Request (`DescribeResourcePolicyRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `ResourceArn` | string | yes | length 20..2048; pattern `^arn:aws(-[^:]+)?:lookoutequipment:[a-zA-Z0-9\-]*:[0-9]{12}:.+$` | The Amazon Resource Name (ARN) of the resource that is associated with the resource policy. |

Response (`DescribeResourcePolicyResponse`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `PolicyRevisionId` | string | length 0..50; pattern `^[0-9A-Fa-f]+$` | A unique identifier for a revision of the resource policy. |
| `ResourcePolicy` | string | length 1..20000; pattern `^[\u0009\u000A\u000D\u0020-\u00FF]+$` | The resource policy in a JSON-formatted string. |
| `CreationTime` | timestamp |  | The time when the resource policy was created. |
| `LastModifiedTime` | timestamp |  | The time when the resource policy was last modified. |

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`InternalServerException`](shapes-1.md#internalserverexception), [`ResourceNotFoundException`](shapes-1.md#resourcenotfoundexception), [`ThrottlingException`](shapes-1.md#throttlingexception), [`ValidationException`](shapes-1.md#validationexception)

### `DescribeRetrainingScheduler`

- Deprecated: End of support notice: On October 7, 2026, AWS ended support for Amazon Lookout for Equipment. For more information, see https://aws.amazon.com/products/lifecycle/
- Provides a description of the retraining scheduler, including information such as the model name and retraining parameters.
- HTTP: `POST /` with `X-Amz-Target: AWSLookoutEquipmentFrontendService.DescribeRetrainingScheduler`
- CLI: not listed in the AWS CLI v2 command reference (2.42.7)
- boto3: `describe_retraining_scheduler` (client `lookoutequipment`)
- IAM actions: `lookoutequipment:DescribeRetrainingScheduler`

Request (`DescribeRetrainingSchedulerRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `ModelName` | string | yes | length 1..200; pattern `^[0-9a-zA-Z_-]{1,200}$` | The name of the model that the retraining scheduler is attached to. |

Response (`DescribeRetrainingSchedulerResponse`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `ModelName` | string | length 1..200; pattern `^[0-9a-zA-Z_-]{1,200}$` | The name of the model that the retraining scheduler is attached to. |
| `ModelArn` | string | length 20..2048; pattern `^arn:aws(-[^:]+)?:lookoutequipment:[a-zA-Z0-9\-]*:[0-9]{12}:model\/.+$` | The ARN of the model that the retraining scheduler is attached to. |
| `RetrainingStartDate` | timestamp |  | The start date for the retraining scheduler. Lookout for Equipment truncates the time you provide to the nearest UTC day. |
| `RetrainingFrequency` | string | length 1..10; pattern `^P(\dY)?(\d{1,2}M)?(\d{1,3}D)?$` | The frequency at which the model retraining is set. This follows the [ISO 8601](https://en.wikipedia.org/wiki/ISO_8601#Durations) guidelines. |
| `LookbackWindow` | string | pattern `^P180D$\|^P360D$\|^P540D$\|^P720D$` | The number of past days of data used for retraining. |
| `Status` | [RetrainingSchedulerStatus](shapes-1.md#retrainingschedulerstatus) |  | The status of the retraining scheduler. |
| `PromoteMode` | [ModelPromoteMode](shapes-1.md#modelpromotemode) |  | Indicates how the service uses new models. In `MANAGED` mode, new models are used for inference if they have better performance than the current model. In `MANUAL` mode, the new models are not used until they are [manually activated](https://docs.aws.amazon.com/lookout-for-equipment/latest/ug/versioning-model.html#model-activation). |
| `CreatedAt` | timestamp |  | Indicates the time and date at which the retraining scheduler was created. |
| `UpdatedAt` | timestamp |  | Indicates the time and date at which the retraining scheduler was updated. |

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`InternalServerException`](shapes-1.md#internalserverexception), [`ResourceNotFoundException`](shapes-1.md#resourcenotfoundexception), [`ThrottlingException`](shapes-1.md#throttlingexception), [`ValidationException`](shapes-1.md#validationexception)

Example from the model (`smithy.api#examples` of `DescribeRetrainingScheduler`, lines 3885-3902 of the model file, verbatim): Describes a retraining scheduler

```json
          {
            "title": "Describes a retraining scheduler",
            "documentation": "",
            "input": {
              "ModelName": "sample-model"
            },
            "output": {
              "ModelName": "sample-model",
              "ModelArn": "arn:aws:lookoutequipment:us-east-1:123456789012:model/sample-model/a1b2c3d4-5678-90ab-cdef-EXAMPLE11111",
              "RetrainingStartDate": "2023-11-01T00:00:00Z",
              "RetrainingFrequency": "P1M",
              "LookbackWindow": "P360D",
              "Status": "RUNNING",
              "PromoteMode": "MANAGED",
              "CreatedAt": "2023-10-01T15:00:00Z",
              "UpdatedAt": "2023-10-01T15:00:00Z"
            }
          }
```

### `ImportDataset`

- Deprecated: End of support notice: On October 7, 2026, AWS ended support for Amazon Lookout for Equipment. For more information, see https://aws.amazon.com/products/lifecycle/
- Imports a dataset.
- HTTP: `POST /` with `X-Amz-Target: AWSLookoutEquipmentFrontendService.ImportDataset`
- CLI: not listed in the AWS CLI v2 command reference (2.42.7)
- boto3: `import_dataset` (client `lookoutequipment`)
- IAM actions: `lookoutequipment:ImportDataset`, `lookoutequipment:TagResource`

Request (`ImportDatasetRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `SourceDatasetArn` | string | yes | length 20..2048; pattern `^arn:aws(-[^:]+)?:lookoutequipment:[a-zA-Z0-9\-]*:[0-9]{12}:dataset\/[0-9a-zA-Z_-]{1,200}\/.+$` | The Amazon Resource Name (ARN) of the dataset to import. |
| `DatasetName` | string | no | length 1..200; pattern `^[0-9a-zA-Z_-]{1,200}$` | The name of the machine learning dataset to be created. If the dataset already exists, Amazon Lookout for Equipment overwrites the existing dataset. If you don't specify this field, it is filled with the name of the source dataset. |
| `ClientToken` | string | yes | length 1..256; pattern `^\p{ASCII}{1,256}$` | A unique identifier for the request. If you do not set the client request token, Amazon Lookout for Equipment generates one. |
| `ServerSideKmsKeyId` | string | no | length 1..2048; pattern `^[A-Za-z0-9][A-Za-z0-9:_/+=,@.-]{0,2048}$` | Provides the identifier of the KMS key key used to encrypt model data by Amazon Lookout for Equipment. |
| `Tags` | list<[Tag](shapes-1.md#tag)> | no | length 0..200 | Any tags associated with the dataset to be created. |

Response (`ImportDatasetResponse`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `DatasetName` | string | length 1..200; pattern `^[0-9a-zA-Z_-]{1,200}$` | The name of the created machine learning dataset. |
| `DatasetArn` | string | length 20..2048; pattern `^arn:aws(-[^:]+)?:lookoutequipment:[a-zA-Z0-9\-]*:[0-9]{12}:dataset\/[0-9a-zA-Z_-]{1,200}\/.+$` | The Amazon Resource Name (ARN) of the dataset that was imported. |
| `Status` | [DatasetStatus](shapes-1.md#datasetstatus) |  | The status of the `ImportDataset` operation. |
| `JobId` | string | length 0..32; pattern `^[A-Fa-f0-9]{0,32}$` | A unique identifier for the job of importing the dataset. |

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`ConflictException`](shapes-1.md#conflictexception), [`InternalServerException`](shapes-1.md#internalserverexception), [`ResourceNotFoundException`](shapes-1.md#resourcenotfoundexception), [`ServiceQuotaExceededException`](shapes-1.md#servicequotaexceededexception), [`ThrottlingException`](shapes-1.md#throttlingexception), [`ValidationException`](shapes-1.md#validationexception)

### `ImportModelVersion`

- Deprecated: End of support notice: On October 7, 2026, AWS ended support for Amazon Lookout for Equipment. For more information, see https://aws.amazon.com/products/lifecycle/
- Imports a model that has been trained successfully.
- HTTP: `POST /` with `X-Amz-Target: AWSLookoutEquipmentFrontendService.ImportModelVersion`
- CLI: not listed in the AWS CLI v2 command reference (2.42.7)
- boto3: `import_model_version` (client `lookoutequipment`)
- IAM actions: `lookoutequipment:ImportModelVersion`, `lookoutequipment:TagResource`

Request (`ImportModelVersionRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `SourceModelVersionArn` | string | yes | length 20..2048; pattern `^arn:aws(-[^:]+)?:lookoutequipment:[a-zA-Z0-9\-]*:[0-9]{12}:model\/[0-9a-zA-Z_-]{1,200}\/.+\/model-version\/[0-9]{1,}$` | The Amazon Resource Name (ARN) of the model version to import. |
| `ModelName` | string | no | length 1..200; pattern `^[0-9a-zA-Z_-]{1,200}$` | The name for the machine learning model to be created. If the model already exists, Amazon Lookout for Equipment creates a new version. If you do not specify this field, it is filled with the name of the source model. |
| `DatasetName` | string | yes | length 1..200; pattern `^[0-9a-zA-Z_-]{1,200}$` | The name of the dataset for the machine learning model being imported. |
| `LabelsInputConfiguration` | [LabelsInputConfiguration](shapes-1.md#labelsinputconfiguration) | no |  |  |
| `ClientToken` | string | yes | length 1..256; pattern `^\p{ASCII}{1,256}$` | A unique identifier for the request. If you do not set the client request token, Amazon Lookout for Equipment generates one. |
| `RoleArn` | string | no | length 20..2048; pattern `^arn:aws(-[^:]+)?:iam::[0-9]{12}:role/.+$` | The Amazon Resource Name (ARN) of a role with permission to access the data source being used to create the machine learning model. |
| `ServerSideKmsKeyId` | string | no | length 1..2048; pattern `^[A-Za-z0-9][A-Za-z0-9:_/+=,@.-]{0,2048}$` | Provides the identifier of the KMS key key used to encrypt model data by Amazon Lookout for Equipment. |
| `Tags` | list<[Tag](shapes-1.md#tag)> | no | length 0..200 | The tags associated with the machine learning model to be created. |
| `InferenceDataImportStrategy` | [InferenceDataImportStrategy](shapes-1.md#inferencedataimportstrategy) | no |  | Indicates how to import the accumulated inference data when a model version is imported. The possible values are as follows:<br>- NO_IMPORT – Don't import the data.<br>- ADD_WHEN_EMPTY – Only import the data from the source model if there is no existing data in the target model.<br>- OVERWRITE – Import the data from the source model and overwrite the existing data in the target model. |

Response (`ImportModelVersionResponse`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `ModelName` | string | length 1..200; pattern `^[0-9a-zA-Z_-]{1,200}$` | The name for the machine learning model. |
| `ModelArn` | string | length 20..2048; pattern `^arn:aws(-[^:]+)?:lookoutequipment:[a-zA-Z0-9\-]*:[0-9]{12}:model\/.+$` | The Amazon Resource Name (ARN) of the model being created. |
| `ModelVersionArn` | string | length 20..2048; pattern `^arn:aws(-[^:]+)?:lookoutequipment:[a-zA-Z0-9\-]*:[0-9]{12}:model\/[0-9a-zA-Z_-]{1,200}\/.+\/model-version\/[0-9]{1,}$` | The Amazon Resource Name (ARN) of the model version being created. |
| `ModelVersion` | long | range 1.. | The version of the model being created. |
| `Status` | [ModelVersionStatus](shapes-1.md#modelversionstatus) |  | The status of the `ImportModelVersion` operation. |

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`ConflictException`](shapes-1.md#conflictexception), [`InternalServerException`](shapes-1.md#internalserverexception), [`ResourceNotFoundException`](shapes-1.md#resourcenotfoundexception), [`ServiceQuotaExceededException`](shapes-1.md#servicequotaexceededexception), [`ThrottlingException`](shapes-1.md#throttlingexception), [`ValidationException`](shapes-1.md#validationexception)

### `ListDataIngestionJobs`

- Deprecated: End of support notice: On October 7, 2026, AWS ended support for Amazon Lookout for Equipment. For more information, see https://aws.amazon.com/products/lifecycle/
- Provides a list of all data ingestion jobs, including dataset name and ARN, S3 location of the input data, status, and so on.
- HTTP: `POST /` with `X-Amz-Target: AWSLookoutEquipmentFrontendService.ListDataIngestionJobs`
- CLI: not listed in the AWS CLI v2 command reference (2.42.7)
- boto3: `list_data_ingestion_jobs` (client `lookoutequipment`)
- IAM actions: `lookoutequipment:ListDataIngestionJobs`
- Paginated: inputToken `NextToken`, outputToken `NextToken`, pageSize `MaxResults`

Request (`ListDataIngestionJobsRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `DatasetName` | string | no | length 1..200; pattern `^[0-9a-zA-Z_-]{1,200}$` | The name of the dataset being used for the data ingestion job. |
| `NextToken` | string | no | length 0..8192; pattern `^\p{ASCII}{0,8192}$` | An opaque pagination token indicating where to continue the listing of data ingestion jobs. |
| `MaxResults` | integer | no | range 1..500 | Specifies the maximum number of data ingestion jobs to list. |
| `Status` | [IngestionJobStatus](shapes-1.md#ingestionjobstatus) | no |  | Indicates the status of the data ingestion job. |

Response (`ListDataIngestionJobsResponse`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `NextToken` | string | length 0..8192; pattern `^\p{ASCII}{0,8192}$` | An opaque pagination token indicating where to continue the listing of data ingestion jobs. |
| `DataIngestionJobSummaries` | list<[DataIngestionJobSummary](shapes-1.md#dataingestionjobsummary)> |  | Specifies information about the specific data ingestion job, including dataset name and status. |

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`InternalServerException`](shapes-1.md#internalserverexception), [`ThrottlingException`](shapes-1.md#throttlingexception), [`ValidationException`](shapes-1.md#validationexception)

### `ListDatasets`

- Deprecated: End of support notice: On October 7, 2026, AWS ended support for Amazon Lookout for Equipment. For more information, see https://aws.amazon.com/products/lifecycle/
- Lists all datasets currently available in your account, filtering on the dataset name.
- HTTP: `POST /` with `X-Amz-Target: AWSLookoutEquipmentFrontendService.ListDatasets`
- CLI: not listed in the AWS CLI v2 command reference (2.42.7)
- boto3: `list_datasets` (client `lookoutequipment`)
- IAM actions: `lookoutequipment:ListDatasets`
- Paginated: inputToken `NextToken`, outputToken `NextToken`, pageSize `MaxResults`

Request (`ListDatasetsRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `NextToken` | string | no | length 0..8192; pattern `^\p{ASCII}{0,8192}$` | An opaque pagination token indicating where to continue the listing of datasets. |
| `MaxResults` | integer | no | range 1..500 | Specifies the maximum number of datasets to list. |
| `DatasetNameBeginsWith` | string | no | length 1..200; pattern `^[0-9a-zA-Z_-]{1,200}$` | The beginning of the name of the datasets to be listed. |

Response (`ListDatasetsResponse`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `NextToken` | string | length 0..8192; pattern `^\p{ASCII}{0,8192}$` | An opaque pagination token indicating where to continue the listing of datasets. |
| `DatasetSummaries` | list<[DatasetSummary](shapes-1.md#datasetsummary)> |  | Provides information about the specified dataset, including creation time, dataset ARN, and status. |

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`InternalServerException`](shapes-1.md#internalserverexception), [`ThrottlingException`](shapes-1.md#throttlingexception), [`ValidationException`](shapes-1.md#validationexception)

### `ListInferenceEvents`

- Deprecated: End of support notice: On October 7, 2026, AWS ended support for Amazon Lookout for Equipment. For more information, see https://aws.amazon.com/products/lifecycle/
- Lists all inference events that have been found for the specified inference scheduler.
- HTTP: `POST /` with `X-Amz-Target: AWSLookoutEquipmentFrontendService.ListInferenceEvents`
- CLI: not listed in the AWS CLI v2 command reference (2.42.7)
- boto3: `list_inference_events` (client `lookoutequipment`)
- IAM actions: `lookoutequipment:ListInferenceEvents`
- Paginated: inputToken `NextToken`, outputToken `NextToken`, pageSize `MaxResults`

Request (`ListInferenceEventsRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `NextToken` | string | no | length 0..8192; pattern `^\p{ASCII}{0,8192}$` | An opaque pagination token indicating where to continue the listing of inference events. |
| `MaxResults` | integer | no | range 1..500 | Specifies the maximum number of inference events to list. |
| `InferenceSchedulerName` | string | yes | length 1..200; pattern `^[0-9a-zA-Z_-]{1,200}$` | The name of the inference scheduler for the inference events listed. |
| `IntervalStartTime` | timestamp | yes |  | Lookout for Equipment will return all the inference events with an end time equal to or greater than the start time given. |
| `IntervalEndTime` | timestamp | yes |  | Returns all the inference events with an end start time equal to or greater than less than the end time given. |

Response (`ListInferenceEventsResponse`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `NextToken` | string | length 0..8192; pattern `^\p{ASCII}{0,8192}$` | An opaque pagination token indicating where to continue the listing of inference executions. |
| `InferenceEventSummaries` | list<[InferenceEventSummary](shapes-1.md#inferenceeventsummary)> |  | Provides an array of information about the individual inference events returned from the `ListInferenceEvents` operation, including scheduler used, event start time, event end time, diagnostics, and so on. |

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`InternalServerException`](shapes-1.md#internalserverexception), [`ResourceNotFoundException`](shapes-1.md#resourcenotfoundexception), [`ThrottlingException`](shapes-1.md#throttlingexception), [`ValidationException`](shapes-1.md#validationexception)

### `ListInferenceExecutions`

- Deprecated: End of support notice: On October 7, 2026, AWS ended support for Amazon Lookout for Equipment. For more information, see https://aws.amazon.com/products/lifecycle/
- Lists all inference executions that have been performed by the specified inference scheduler.
- HTTP: `POST /` with `X-Amz-Target: AWSLookoutEquipmentFrontendService.ListInferenceExecutions`
- CLI: not listed in the AWS CLI v2 command reference (2.42.7)
- boto3: `list_inference_executions` (client `lookoutequipment`)
- IAM actions: `lookoutequipment:ListInferenceExecutions`
- Paginated: inputToken `NextToken`, outputToken `NextToken`, pageSize `MaxResults`

Request (`ListInferenceExecutionsRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `NextToken` | string | no | length 0..8192; pattern `^\p{ASCII}{0,8192}$` | An opaque pagination token indicating where to continue the listing of inference executions. |
| `MaxResults` | integer | no | range 1..500 | Specifies the maximum number of inference executions to list. |
| `InferenceSchedulerName` | string | yes | length 1..200; pattern `^[0-9a-zA-Z_-]{1,200}$` | The name of the inference scheduler for the inference execution listed. |
| `DataStartTimeAfter` | timestamp | no |  | The time reference in the inferenced dataset after which Amazon Lookout for Equipment started the inference execution. |
| `DataEndTimeBefore` | timestamp | no |  | The time reference in the inferenced dataset before which Amazon Lookout for Equipment stopped the inference execution. |
| `Status` | [InferenceExecutionStatus](shapes-1.md#inferenceexecutionstatus) | no |  | The status of the inference execution. |

Response (`ListInferenceExecutionsResponse`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `NextToken` | string | length 0..8192; pattern `^\p{ASCII}{0,8192}$` | An opaque pagination token indicating where to continue the listing of inference executions. |
| `InferenceExecutionSummaries` | list<[InferenceExecutionSummary](shapes-1.md#inferenceexecutionsummary)> |  | Provides an array of information about the individual inference executions returned from the `ListInferenceExecutions` operation, including model used, inference scheduler, data configuration, and so on.<br>Note:<br>If you don't supply the `InferenceSchedulerName` request parameter, or if you supply the name of an inference scheduler that doesn't exist, `ListInferenceExecutions` returns an empty array in `InferenceExecutionSummaries`. |

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`InternalServerException`](shapes-1.md#internalserverexception), [`ResourceNotFoundException`](shapes-1.md#resourcenotfoundexception), [`ThrottlingException`](shapes-1.md#throttlingexception), [`ValidationException`](shapes-1.md#validationexception)

### `ListInferenceSchedulers`

- Deprecated: End of support notice: On October 7, 2026, AWS ended support for Amazon Lookout for Equipment. For more information, see https://aws.amazon.com/products/lifecycle/
- Retrieves a list of all inference schedulers currently available for your account.
- HTTP: `POST /` with `X-Amz-Target: AWSLookoutEquipmentFrontendService.ListInferenceSchedulers`
- CLI: not listed in the AWS CLI v2 command reference (2.42.7)
- boto3: `list_inference_schedulers` (client `lookoutequipment`)
- IAM actions: `lookoutequipment:ListInferenceSchedulers`
- Paginated: inputToken `NextToken`, outputToken `NextToken`, pageSize `MaxResults`

Request (`ListInferenceSchedulersRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `NextToken` | string | no | length 0..8192; pattern `^\p{ASCII}{0,8192}$` | An opaque pagination token indicating where to continue the listing of inference schedulers. |
| `MaxResults` | integer | no | range 1..500 | Specifies the maximum number of inference schedulers to list. |
| `InferenceSchedulerNameBeginsWith` | string | no | length 1..200; pattern `^[0-9a-zA-Z_-]{1,200}$` | The beginning of the name of the inference schedulers to be listed. |
| `ModelName` | string | no | length 1..200; pattern `^[0-9a-zA-Z_-]{1,200}$` | The name of the machine learning model used by the inference scheduler to be listed. |
| `Status` | [InferenceSchedulerStatus](shapes-1.md#inferenceschedulerstatus) | no |  | Specifies the current status of the inference schedulers. |

Response (`ListInferenceSchedulersResponse`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `NextToken` | string | length 0..8192; pattern `^\p{ASCII}{0,8192}$` | An opaque pagination token indicating where to continue the listing of inference schedulers. |
| `InferenceSchedulerSummaries` | list<[InferenceSchedulerSummary](shapes-1.md#inferenceschedulersummary)> |  | Provides information about the specified inference scheduler, including data upload frequency, model name and ARN, and status. |

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`InternalServerException`](shapes-1.md#internalserverexception), [`ThrottlingException`](shapes-1.md#throttlingexception), [`ValidationException`](shapes-1.md#validationexception)

### `ListLabelGroups`

- Deprecated: End of support notice: On October 7, 2026, AWS ended support for Amazon Lookout for Equipment. For more information, see https://aws.amazon.com/products/lifecycle/
- Returns a list of the label groups.
- HTTP: `POST /` with `X-Amz-Target: AWSLookoutEquipmentFrontendService.ListLabelGroups`
- CLI: not listed in the AWS CLI v2 command reference (2.42.7)
- boto3: `list_label_groups` (client `lookoutequipment`)
- IAM actions: `lookoutequipment:ListLabelGroups`
- Paginated: inputToken `NextToken`, outputToken `NextToken`, pageSize `MaxResults`

Request (`ListLabelGroupsRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `LabelGroupNameBeginsWith` | string | no | length 1..200; pattern `^[0-9a-zA-Z_-]{1,200}$` | The beginning of the name of the label groups to be listed. |
| `NextToken` | string | no | length 0..8192; pattern `^\p{ASCII}{0,8192}$` | An opaque pagination token indicating where to continue the listing of label groups. |
| `MaxResults` | integer | no | range 1..500 | Specifies the maximum number of label groups to list. |

Response (`ListLabelGroupsResponse`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `NextToken` | string | length 0..8192; pattern `^\p{ASCII}{0,8192}$` | An opaque pagination token indicating where to continue the listing of label groups. |
| `LabelGroupSummaries` | list<[LabelGroupSummary](shapes-1.md#labelgroupsummary)> |  | A summary of the label groups. |

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`InternalServerException`](shapes-1.md#internalserverexception), [`ThrottlingException`](shapes-1.md#throttlingexception), [`ValidationException`](shapes-1.md#validationexception)

### `ListLabels`

- Deprecated: End of support notice: On October 7, 2026, AWS ended support for Amazon Lookout for Equipment. For more information, see https://aws.amazon.com/products/lifecycle/
- Provides a list of labels.
- HTTP: `POST /` with `X-Amz-Target: AWSLookoutEquipmentFrontendService.ListLabels`
- CLI: not listed in the AWS CLI v2 command reference (2.42.7)
- boto3: `list_labels` (client `lookoutequipment`)
- IAM actions: `lookoutequipment:ListLabels`
- Paginated: inputToken `NextToken`, outputToken `NextToken`, pageSize `MaxResults`

Request (`ListLabelsRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `LabelGroupName` | string | yes | length 1..200; pattern `^[0-9a-zA-Z_-]{1,200}$` | Returns the name of the label group. |
| `IntervalStartTime` | timestamp | no |  | Returns all the labels with a end time equal to or later than the start time given. |
| `IntervalEndTime` | timestamp | no |  | Returns all labels with a start time earlier than the end time given. |
| `FaultCode` | string | no | length 1..100; pattern `^[\P{M}\p{M}]{1,100}$` | Returns labels with a particular fault code. |
| `Equipment` | string | no | length 1..200; pattern `^[\P{M}\p{M}]{1,200}$` | Lists the labels that pertain to a particular piece of equipment. |
| `NextToken` | string | no | length 0..8192; pattern `^\p{ASCII}{0,8192}$` | An opaque pagination token indicating where to continue the listing of label groups. |
| `MaxResults` | integer | no | range 1..500 | Specifies the maximum number of labels to list. |

Response (`ListLabelsResponse`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `NextToken` | string | length 0..8192; pattern `^\p{ASCII}{0,8192}$` | An opaque pagination token indicating where to continue the listing of datasets. |
| `LabelSummaries` | list<[LabelSummary](shapes-1.md#labelsummary)> |  | A summary of the items in the label group.<br>Note:<br>If you don't supply the `LabelGroupName` request parameter, or if you supply the name of a label group that doesn't exist, `ListLabels` returns an empty array in `LabelSummaries`. |

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`InternalServerException`](shapes-1.md#internalserverexception), [`ThrottlingException`](shapes-1.md#throttlingexception), [`ValidationException`](shapes-1.md#validationexception)

### `ListModelVersions`

- Deprecated: End of support notice: On October 7, 2026, AWS ended support for Amazon Lookout for Equipment. For more information, see https://aws.amazon.com/products/lifecycle/
- Generates a list of all model versions for a given model, including the model version, model version ARN, and status. To list a subset of versions, use the `MaxModelVersion` and `MinModelVersion` fields.
- HTTP: `POST /` with `X-Amz-Target: AWSLookoutEquipmentFrontendService.ListModelVersions`
- CLI: not listed in the AWS CLI v2 command reference (2.42.7)
- boto3: `list_model_versions` (client `lookoutequipment`)
- IAM actions: `lookoutequipment:ListModelVersions`
- Paginated: inputToken `NextToken`, outputToken `NextToken`, pageSize `MaxResults`

Request (`ListModelVersionsRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `ModelName` | string | yes | length 1..200; pattern `^[0-9a-zA-Z_-]{1,200}$` | Then name of the machine learning model for which the model versions are to be listed. |
| `NextToken` | string | no | length 0..8192; pattern `^\p{ASCII}{0,8192}$` | If the total number of results exceeds the limit that the response can display, the response returns an opaque pagination token indicating where to continue the listing of machine learning model versions. Use this token in the `NextToken` field in the request to list the next page of results. |
| `MaxResults` | integer | no | range 1..500 | Specifies the maximum number of machine learning model versions to list. |
| `Status` | [ModelVersionStatus](shapes-1.md#modelversionstatus) | no |  | Filter the results based on the current status of the model version. |
| `SourceType` | [ModelVersionSourceType](shapes-1.md#modelversionsourcetype) | no |  | Filter the results based on the way the model version was generated. |
| `CreatedAtEndTime` | timestamp | no |  | Filter results to return all the model versions created before this time. |
| `CreatedAtStartTime` | timestamp | no |  | Filter results to return all the model versions created after this time. |
| `MaxModelVersion` | long | no | range 1.. | Specifies the highest version of the model to return in the list. |
| `MinModelVersion` | long | no | range 1.. | Specifies the lowest version of the model to return in the list. |

Response (`ListModelVersionsResponse`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `NextToken` | string | length 0..8192; pattern `^\p{ASCII}{0,8192}$` | If the total number of results exceeds the limit that the response can display, the response returns an opaque pagination token indicating where to continue the listing of machine learning model versions. Use this token in the `NextToken` field in the request to list the next page of results. |
| `ModelVersionSummaries` | list<[ModelVersionSummary](shapes-1.md#modelversionsummary)> |  | Provides information on the specified model version, including the created time, model and dataset ARNs, and status.<br>Note:<br>If you don't supply the `ModelName` request parameter, or if you supply the name of a model that doesn't exist, `ListModelVersions` returns an empty array in `ModelVersionSummaries`. |

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`InternalServerException`](shapes-1.md#internalserverexception), [`ResourceNotFoundException`](shapes-1.md#resourcenotfoundexception), [`ThrottlingException`](shapes-1.md#throttlingexception), [`ValidationException`](shapes-1.md#validationexception)

### `ListModels`

- Deprecated: End of support notice: On October 7, 2026, AWS ended support for Amazon Lookout for Equipment. For more information, see https://aws.amazon.com/products/lifecycle/
- Generates a list of all models in the account, including model name and ARN, dataset, and status.
- HTTP: `POST /` with `X-Amz-Target: AWSLookoutEquipmentFrontendService.ListModels`
- CLI: not listed in the AWS CLI v2 command reference (2.42.7)
- boto3: `list_models` (client `lookoutequipment`)
- IAM actions: `lookoutequipment:ListModels`
- Paginated: inputToken `NextToken`, outputToken `NextToken`, pageSize `MaxResults`

Request (`ListModelsRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `NextToken` | string | no | length 0..8192; pattern `^\p{ASCII}{0,8192}$` | An opaque pagination token indicating where to continue the listing of machine learning models. |
| `MaxResults` | integer | no | range 1..500 | Specifies the maximum number of machine learning models to list. |
| `Status` | [ModelStatus](shapes-1.md#modelstatus) | no |  | The status of the machine learning model. |
| `ModelNameBeginsWith` | string | no | length 1..200; pattern `^[0-9a-zA-Z_-]{1,200}$` | The beginning of the name of the machine learning models being listed. |
| `DatasetNameBeginsWith` | string | no | length 1..200; pattern `^[0-9a-zA-Z_-]{1,200}$` | The beginning of the name of the dataset of the machine learning models to be listed. |

Response (`ListModelsResponse`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `NextToken` | string | length 0..8192; pattern `^\p{ASCII}{0,8192}$` | An opaque pagination token indicating where to continue the listing of machine learning models. |
| `ModelSummaries` | list<[ModelSummary](shapes-1.md#modelsummary)> |  | Provides information on the specified model, including created time, model and dataset ARNs, and status. |

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`InternalServerException`](shapes-1.md#internalserverexception), [`ThrottlingException`](shapes-1.md#throttlingexception), [`ValidationException`](shapes-1.md#validationexception)

### `ListRetrainingSchedulers`

- Deprecated: End of support notice: On October 7, 2026, AWS ended support for Amazon Lookout for Equipment. For more information, see https://aws.amazon.com/products/lifecycle/
- Lists all retraining schedulers in your account, filtering by model name prefix and status.
- HTTP: `POST /` with `X-Amz-Target: AWSLookoutEquipmentFrontendService.ListRetrainingSchedulers`
- CLI: not listed in the AWS CLI v2 command reference (2.42.7)
- boto3: `list_retraining_schedulers` (client `lookoutequipment`)
- IAM actions: `lookoutequipment:ListRetrainingSchedulers`
- Paginated: inputToken `NextToken`, outputToken `NextToken`, pageSize `MaxResults`

Request (`ListRetrainingSchedulersRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `ModelNameBeginsWith` | string | no | length 1..200; pattern `^[0-9a-zA-Z_-]{1,200}$` | Specify this field to only list retraining schedulers whose machine learning models begin with the value you specify. |
| `Status` | [RetrainingSchedulerStatus](shapes-1.md#retrainingschedulerstatus) | no |  | Specify this field to only list retraining schedulers whose status matches the value you specify. |
| `NextToken` | string | no | length 0..8192; pattern `^\p{ASCII}{0,8192}$` | If the number of results exceeds the maximum, a pagination token is returned. Use the token in the request to show the next page of retraining schedulers. |
| `MaxResults` | integer | no | range 1..500 | Specifies the maximum number of retraining schedulers to list. |

Response (`ListRetrainingSchedulersResponse`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `RetrainingSchedulerSummaries` | list<[RetrainingSchedulerSummary](shapes-1.md#retrainingschedulersummary)> |  | Provides information on the specified retraining scheduler, including the model name, model ARN, status, and start date. |
| `NextToken` | string | length 0..8192; pattern `^\p{ASCII}{0,8192}$` | If the number of results exceeds the maximum, this pagination token is returned. Use this token in the request to show the next page of retraining schedulers. |

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`InternalServerException`](shapes-1.md#internalserverexception), [`ThrottlingException`](shapes-1.md#throttlingexception), [`ValidationException`](shapes-1.md#validationexception)

Example from the model (`smithy.api#examples` of `ListRetrainingSchedulers`, lines 6094-6128 of the model file, verbatim): Listing retraining schedulers

```json
          {
            "title": "Listing retraining schedulers",
            "documentation": "",
            "input": {
              "MaxResults": 50
            },
            "output": {
              "RetrainingSchedulerSummaries": [
                {
                  "ModelName": "sample-model-1",
                  "ModelArn": "arn:aws:lookoutequipment:us-east-1:123456789012:model/sample-model-1/a1b2c3d4-5678-90ab-cdef-EXAMPLE11111",
                  "Status": "RUNNING",
                  "RetrainingStartDate": "2023-06-01T00:00:00Z",
                  "RetrainingFrequency": "P1M",
                  "LookbackWindow": "P180D"
                },
                {
                  "ModelName": "sample-model-2",
                  "ModelArn": "arn:aws:lookoutequipment:us-east-1:123456789012:model/sample-model-2/a1b2c3d4-5678-90ab-cdef-EXAMPLE22222",
                  "Status": "RUNNING",
                  "RetrainingStartDate": "2023-08-15T00:00:00Z",
                  "RetrainingFrequency": "P30D",
                  "LookbackWindow": "P180D"
                },
                {
                  "ModelName": "sample-model-3",
                  "ModelArn": "arn:aws:lookoutequipment:us-east-1:123456789012:model/sample-model-3/a1b2c3d4-5678-90ab-cdef-EXAMPLE33333",
                  "Status": "STOPPED",
                  "RetrainingStartDate": "2023-09-01T00:00:00Z",
                  "RetrainingFrequency": "P1M",
                  "LookbackWindow": "P360D"
                }
              ]
            }
          }
```

### `ListSensorStatistics`

- Deprecated: End of support notice: On October 7, 2026, AWS ended support for Amazon Lookout for Equipment. For more information, see https://aws.amazon.com/products/lifecycle/
- Lists statistics about the data collected for each of the sensors that have been successfully ingested in the particular dataset. Can also be used to retreive Sensor Statistics for a previous ingestion job.
- HTTP: `POST /` with `X-Amz-Target: AWSLookoutEquipmentFrontendService.ListSensorStatistics`
- CLI: not listed in the AWS CLI v2 command reference (2.42.7)
- boto3: `list_sensor_statistics` (client `lookoutequipment`)
- IAM actions: `lookoutequipment:ListSensorStatistics`
- Paginated: inputToken `NextToken`, outputToken `NextToken`, pageSize `MaxResults`

Request (`ListSensorStatisticsRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `DatasetName` | string | yes | length 1..200; pattern `^[0-9a-zA-Z_-]{1,200}$` | The name of the dataset associated with the list of Sensor Statistics. |
| `IngestionJobId` | string | no | length 0..32; pattern `^[A-Fa-f0-9]{0,32}$` | The ingestion job id associated with the list of Sensor Statistics. To get sensor statistics for a particular ingestion job id, both dataset name and ingestion job id must be submitted as inputs. |
| `MaxResults` | integer | no | range 1..500 | Specifies the maximum number of sensors for which to retrieve statistics. |
| `NextToken` | string | no | length 0..8192; pattern `^\p{ASCII}{0,8192}$` | An opaque pagination token indicating where to continue the listing of sensor statistics. |

Response (`ListSensorStatisticsResponse`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `SensorStatisticsSummaries` | list<[SensorStatisticsSummary](shapes-1.md#sensorstatisticssummary)> |  | Provides ingestion-based statistics regarding the specified sensor with respect to various validation types, such as whether data exists, the number and percentage of missing values, and the number and percentage of duplicate timestamps. |
| `NextToken` | string | length 0..8192; pattern `^\p{ASCII}{0,8192}$` | An opaque pagination token indicating where to continue the listing of sensor statistics. |

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`InternalServerException`](shapes-1.md#internalserverexception), [`ResourceNotFoundException`](shapes-1.md#resourcenotfoundexception), [`ThrottlingException`](shapes-1.md#throttlingexception), [`ValidationException`](shapes-1.md#validationexception)

### `ListTagsForResource`

- Deprecated: End of support notice: On October 7, 2026, AWS ended support for Amazon Lookout for Equipment. For more information, see https://aws.amazon.com/products/lifecycle/
- Lists all the tags for a specified resource, including key and value.
- HTTP: `POST /` with `X-Amz-Target: AWSLookoutEquipmentFrontendService.ListTagsForResource`
- CLI: not listed in the AWS CLI v2 command reference (2.42.7)
- boto3: `list_tags_for_resource` (client `lookoutequipment`)
- IAM actions: `lookoutequipment:ListTagsForResource`

Request (`ListTagsForResourceRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `ResourceArn` | string | yes | length 1..1011 | The Amazon Resource Name (ARN) of the resource (such as the dataset or model) that is the focus of the `ListTagsForResource` operation. |

Response (`ListTagsForResourceResponse`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `Tags` | list<[Tag](shapes-1.md#tag)> | length 0..200 | Any tags associated with the resource. |

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`InternalServerException`](shapes-1.md#internalserverexception), [`ResourceNotFoundException`](shapes-1.md#resourcenotfoundexception), [`ThrottlingException`](shapes-1.md#throttlingexception), [`ValidationException`](shapes-1.md#validationexception)

### `PutResourcePolicy`

- Deprecated: End of support notice: On October 7, 2026, AWS ended support for Amazon Lookout for Equipment. For more information, see https://aws.amazon.com/products/lifecycle/
- Creates a resource control policy for a given resource.
- HTTP: `POST /` with `X-Amz-Target: AWSLookoutEquipmentFrontendService.PutResourcePolicy`
- CLI: not listed in the AWS CLI v2 command reference (2.42.7)
- boto3: `put_resource_policy` (client `lookoutequipment`)
- IAM actions: `lookoutequipment:PutResourcePolicy`

Request (`PutResourcePolicyRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `ResourceArn` | string | yes | length 20..2048; pattern `^arn:aws(-[^:]+)?:lookoutequipment:[a-zA-Z0-9\-]*:[0-9]{12}:.+$` | The Amazon Resource Name (ARN) of the resource for which the policy is being created. |
| `ResourcePolicy` | string | yes | length 1..20000; pattern `^[\u0009\u000A\u000D\u0020-\u00FF]+$` | The JSON-formatted resource policy to create. |
| `PolicyRevisionId` | string | no | length 0..50; pattern `^[0-9A-Fa-f]+$` | A unique identifier for a revision of the resource policy. |
| `ClientToken` | string | yes | length 1..256; pattern `^\p{ASCII}{1,256}$` | A unique identifier for the request. If you do not set the client request token, Amazon Lookout for Equipment generates one. |

Response (`PutResourcePolicyResponse`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `ResourceArn` | string | length 20..2048; pattern `^arn:aws(-[^:]+)?:lookoutequipment:[a-zA-Z0-9\-]*:[0-9]{12}:.+$` | The Amazon Resource Name (ARN) of the resource for which the policy was created. |
| `PolicyRevisionId` | string | length 0..50; pattern `^[0-9A-Fa-f]+$` | A unique identifier for a revision of the resource policy. |

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`ConflictException`](shapes-1.md#conflictexception), [`InternalServerException`](shapes-1.md#internalserverexception), [`ResourceNotFoundException`](shapes-1.md#resourcenotfoundexception), [`ServiceQuotaExceededException`](shapes-1.md#servicequotaexceededexception), [`ThrottlingException`](shapes-1.md#throttlingexception), [`ValidationException`](shapes-1.md#validationexception)

### `StartDataIngestionJob`

- Deprecated: End of support notice: On October 7, 2026, AWS ended support for Amazon Lookout for Equipment. For more information, see https://aws.amazon.com/products/lifecycle/
- Starts a data ingestion job. Amazon Lookout for Equipment returns the job status.
- HTTP: `POST /` with `X-Amz-Target: AWSLookoutEquipmentFrontendService.StartDataIngestionJob`
- CLI: not listed in the AWS CLI v2 command reference (2.42.7)
- boto3: `start_data_ingestion_job` (client `lookoutequipment`)
- IAM actions: `lookoutequipment:StartDataIngestionJob`, `iam:PassRole`

Request (`StartDataIngestionJobRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `DatasetName` | string | yes | length 1..200; pattern `^[0-9a-zA-Z_-]{1,200}$` | The name of the dataset being used by the data ingestion job. |
| `IngestionInputConfiguration` | [IngestionInputConfiguration](shapes-1.md#ingestioninputconfiguration) | yes |  | Specifies information for the input data for the data ingestion job, including dataset S3 location. |
| `RoleArn` | string | yes | length 20..2048; pattern `^arn:aws(-[^:]+)?:iam::[0-9]{12}:role/.+$` | The Amazon Resource Name (ARN) of a role with permission to access the data source for the data ingestion job. |
| `ClientToken` | string | yes | length 1..256; pattern `^\p{ASCII}{1,256}$` | A unique identifier for the request. If you do not set the client request token, Amazon Lookout for Equipment generates one. |

Response (`StartDataIngestionJobResponse`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `JobId` | string | length 0..32; pattern `^[A-Fa-f0-9]{0,32}$` | Indicates the job ID of the data ingestion job. |
| `Status` | [IngestionJobStatus](shapes-1.md#ingestionjobstatus) |  | Indicates the status of the `StartDataIngestionJob` operation. |

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`ConflictException`](shapes-1.md#conflictexception), [`InternalServerException`](shapes-1.md#internalserverexception), [`ResourceNotFoundException`](shapes-1.md#resourcenotfoundexception), [`ServiceQuotaExceededException`](shapes-1.md#servicequotaexceededexception), [`ThrottlingException`](shapes-1.md#throttlingexception), [`ValidationException`](shapes-1.md#validationexception)

### `StartInferenceScheduler`

- Deprecated: End of support notice: On October 7, 2026, AWS ended support for Amazon Lookout for Equipment. For more information, see https://aws.amazon.com/products/lifecycle/
- Starts an inference scheduler.
- HTTP: `POST /` with `X-Amz-Target: AWSLookoutEquipmentFrontendService.StartInferenceScheduler`
- CLI: not listed in the AWS CLI v2 command reference (2.42.7)
- boto3: `start_inference_scheduler` (client `lookoutequipment`)
- IAM actions: `lookoutequipment:StartInferenceScheduler`

Request (`StartInferenceSchedulerRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `InferenceSchedulerName` | string | yes | length 1..200; pattern `^[0-9a-zA-Z_-]{1,200}$` | The name of the inference scheduler to be started. |

Response (`StartInferenceSchedulerResponse`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `ModelArn` | string | length 20..2048; pattern `^arn:aws(-[^:]+)?:lookoutequipment:[a-zA-Z0-9\-]*:[0-9]{12}:model\/.+$` | The Amazon Resource Name (ARN) of the machine learning model being used by the inference scheduler. |
| `ModelName` | string | length 1..200; pattern `^[0-9a-zA-Z_-]{1,200}$` | The name of the machine learning model being used by the inference scheduler. |
| `InferenceSchedulerName` | string | length 1..200; pattern `^[0-9a-zA-Z_-]{1,200}$` | The name of the inference scheduler being started. |
| `InferenceSchedulerArn` | string | length 20..2048; pattern `^arn:aws(-[^:]+)?:lookoutequipment:[a-zA-Z0-9\-]*:[0-9]{12}:inference-scheduler\/.+$` | The Amazon Resource Name (ARN) of the inference scheduler being started. |
| `Status` | [InferenceSchedulerStatus](shapes-1.md#inferenceschedulerstatus) |  | Indicates the status of the inference scheduler. |

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`ConflictException`](shapes-1.md#conflictexception), [`InternalServerException`](shapes-1.md#internalserverexception), [`ResourceNotFoundException`](shapes-1.md#resourcenotfoundexception), [`ThrottlingException`](shapes-1.md#throttlingexception), [`ValidationException`](shapes-1.md#validationexception)

### `StartRetrainingScheduler`

- Deprecated: End of support notice: On October 7, 2026, AWS ended support for Amazon Lookout for Equipment. For more information, see https://aws.amazon.com/products/lifecycle/
- Starts a retraining scheduler.
- HTTP: `POST /` with `X-Amz-Target: AWSLookoutEquipmentFrontendService.StartRetrainingScheduler`
- CLI: not listed in the AWS CLI v2 command reference (2.42.7)
- boto3: `start_retraining_scheduler` (client `lookoutequipment`)
- IAM actions: `lookoutequipment:StartRetrainingScheduler`

Request (`StartRetrainingSchedulerRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `ModelName` | string | yes | length 1..200; pattern `^[0-9a-zA-Z_-]{1,200}$` | The name of the model whose retraining scheduler you want to start. |

Response (`StartRetrainingSchedulerResponse`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `ModelName` | string | length 1..200; pattern `^[0-9a-zA-Z_-]{1,200}$` | The name of the model whose retraining scheduler is being started. |
| `ModelArn` | string | length 20..2048; pattern `^arn:aws(-[^:]+)?:lookoutequipment:[a-zA-Z0-9\-]*:[0-9]{12}:model\/.+$` | The ARN of the model whose retraining scheduler is being started. |
| `Status` | [RetrainingSchedulerStatus](shapes-1.md#retrainingschedulerstatus) |  | The status of the retraining scheduler. |

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`ConflictException`](shapes-1.md#conflictexception), [`InternalServerException`](shapes-1.md#internalserverexception), [`ResourceNotFoundException`](shapes-1.md#resourcenotfoundexception), [`ThrottlingException`](shapes-1.md#throttlingexception), [`ValidationException`](shapes-1.md#validationexception)

Example from the model (`smithy.api#examples` of `StartRetrainingScheduler`, lines 7497-7508 of the model file, verbatim): Starts a retraining scheduler

```json
          {
            "title": "Starts a retraining scheduler",
            "documentation": "",
            "input": {
              "ModelName": "sample-model"
            },
            "output": {
              "ModelName": "sample-model",
              "ModelArn": "arn:aws:lookoutequipment:us-east-1:123456789012:model/sample-model/a1b2c3d4-5678-90ab-cdef-EXAMPLE11111",
              "Status": "PENDING"
            }
          }
```

### `StopInferenceScheduler`

- Deprecated: End of support notice: On October 7, 2026, AWS ended support for Amazon Lookout for Equipment. For more information, see https://aws.amazon.com/products/lifecycle/
- Stops an inference scheduler.
- HTTP: `POST /` with `X-Amz-Target: AWSLookoutEquipmentFrontendService.StopInferenceScheduler`
- CLI: not listed in the AWS CLI v2 command reference (2.42.7)
- boto3: `stop_inference_scheduler` (client `lookoutequipment`)
- IAM actions: `lookoutequipment:StopInferenceScheduler`

Request (`StopInferenceSchedulerRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `InferenceSchedulerName` | string | yes | length 1..200; pattern `^[0-9a-zA-Z_-]{1,200}$` | The name of the inference scheduler to be stopped. |

Response (`StopInferenceSchedulerResponse`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `ModelArn` | string | length 20..2048; pattern `^arn:aws(-[^:]+)?:lookoutequipment:[a-zA-Z0-9\-]*:[0-9]{12}:model\/.+$` | The Amazon Resource Name (ARN) of the machine learning model used by the inference scheduler being stopped. |
| `ModelName` | string | length 1..200; pattern `^[0-9a-zA-Z_-]{1,200}$` | The name of the machine learning model used by the inference scheduler being stopped. |
| `InferenceSchedulerName` | string | length 1..200; pattern `^[0-9a-zA-Z_-]{1,200}$` | The name of the inference scheduler being stopped. |
| `InferenceSchedulerArn` | string | length 20..2048; pattern `^arn:aws(-[^:]+)?:lookoutequipment:[a-zA-Z0-9\-]*:[0-9]{12}:inference-scheduler\/.+$` | The Amazon Resource Name (ARN) of the inference schedule being stopped. |
| `Status` | [InferenceSchedulerStatus](shapes-1.md#inferenceschedulerstatus) |  | Indicates the status of the inference scheduler. |

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`ConflictException`](shapes-1.md#conflictexception), [`InternalServerException`](shapes-1.md#internalserverexception), [`ResourceNotFoundException`](shapes-1.md#resourcenotfoundexception), [`ThrottlingException`](shapes-1.md#throttlingexception), [`ValidationException`](shapes-1.md#validationexception)

### `StopRetrainingScheduler`

- Deprecated: End of support notice: On October 7, 2026, AWS ended support for Amazon Lookout for Equipment. For more information, see https://aws.amazon.com/products/lifecycle/
- Stops a retraining scheduler.
- HTTP: `POST /` with `X-Amz-Target: AWSLookoutEquipmentFrontendService.StopRetrainingScheduler`
- CLI: not listed in the AWS CLI v2 command reference (2.42.7)
- boto3: `stop_retraining_scheduler` (client `lookoutequipment`)
- IAM actions: `lookoutequipment:StopRetrainingScheduler`

Request (`StopRetrainingSchedulerRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `ModelName` | string | yes | length 1..200; pattern `^[0-9a-zA-Z_-]{1,200}$` | The name of the model whose retraining scheduler you want to stop. |

Response (`StopRetrainingSchedulerResponse`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `ModelName` | string | length 1..200; pattern `^[0-9a-zA-Z_-]{1,200}$` | The name of the model whose retraining scheduler is being stopped. |
| `ModelArn` | string | length 20..2048; pattern `^arn:aws(-[^:]+)?:lookoutequipment:[a-zA-Z0-9\-]*:[0-9]{12}:model\/.+$` | The ARN of the model whose retraining scheduler is being stopped. |
| `Status` | [RetrainingSchedulerStatus](shapes-1.md#retrainingschedulerstatus) |  | The status of the retraining scheduler. |

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`ConflictException`](shapes-1.md#conflictexception), [`InternalServerException`](shapes-1.md#internalserverexception), [`ResourceNotFoundException`](shapes-1.md#resourcenotfoundexception), [`ThrottlingException`](shapes-1.md#throttlingexception), [`ValidationException`](shapes-1.md#validationexception)

Example from the model (`smithy.api#examples` of `StopRetrainingScheduler`, lines 7694-7705 of the model file, verbatim): Stops a retraining scheduler

```json
          {
            "title": "Stops a retraining scheduler",
            "documentation": "",
            "input": {
              "ModelName": "sample-model"
            },
            "output": {
              "ModelName": "sample-model",
              "ModelArn": "arn:aws:lookoutequipment:us-east-1:123456789012:model/sample-model/a1b2c3d4-5678-90ab-cdef-EXAMPLE11111",
              "Status": "STOPPING"
            }
          }
```

### `TagResource`

- Deprecated: End of support notice: On October 7, 2026, AWS ended support for Amazon Lookout for Equipment. For more information, see https://aws.amazon.com/products/lifecycle/
- Associates a given tag to a resource in your account. A tag is a key-value pair which can be added to an Amazon Lookout for Equipment resource as metadata. Tags can be used for organizing your resources as well as helping you to search and filter by tag. Multiple tags can be added to a resource, either when you create it, or later. Up to 50 tags can be associated with each resource.
- HTTP: `POST /` with `X-Amz-Target: AWSLookoutEquipmentFrontendService.TagResource`
- CLI: not listed in the AWS CLI v2 command reference (2.42.7)
- boto3: `tag_resource` (client `lookoutequipment`)
- IAM actions: `lookoutequipment:TagResource`

Request (`TagResourceRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `ResourceArn` | string | yes | length 1..1011 | The Amazon Resource Name (ARN) of the specific resource to which the tag should be associated. |
| `Tags` | list<[Tag](shapes-1.md#tag)> | yes | length 0..200 | The tag or tags to be associated with a specific resource. Both the tag key and value are specified. |

Response (`TagResourceResponse`):

(no members)

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`InternalServerException`](shapes-1.md#internalserverexception), [`ResourceNotFoundException`](shapes-1.md#resourcenotfoundexception), [`ServiceQuotaExceededException`](shapes-1.md#servicequotaexceededexception), [`ThrottlingException`](shapes-1.md#throttlingexception), [`ValidationException`](shapes-1.md#validationexception)

### `UntagResource`

- Deprecated: End of support notice: On October 7, 2026, AWS ended support for Amazon Lookout for Equipment. For more information, see https://aws.amazon.com/products/lifecycle/
- Removes a specific tag from a given resource. The tag is specified by its key.
- HTTP: `POST /` with `X-Amz-Target: AWSLookoutEquipmentFrontendService.UntagResource`
- CLI: not listed in the AWS CLI v2 command reference (2.42.7)
- boto3: `untag_resource` (client `lookoutequipment`)
- IAM actions: `lookoutequipment:UntagResource`

Request (`UntagResourceRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `ResourceArn` | string | yes | length 1..1011 | The Amazon Resource Name (ARN) of the resource to which the tag is currently associated. |
| `TagKeys` | list<string> | yes | length 0..200 | Specifies the key of the tag to be removed from a specified resource. |

Response (`UntagResourceResponse`):

(no members)

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`InternalServerException`](shapes-1.md#internalserverexception), [`ResourceNotFoundException`](shapes-1.md#resourcenotfoundexception), [`ThrottlingException`](shapes-1.md#throttlingexception), [`ValidationException`](shapes-1.md#validationexception)

### `UpdateActiveModelVersion`

- Deprecated: End of support notice: On October 7, 2026, AWS ended support for Amazon Lookout for Equipment. For more information, see https://aws.amazon.com/products/lifecycle/
- Sets the active model version for a given machine learning model.
- HTTP: `POST /` with `X-Amz-Target: AWSLookoutEquipmentFrontendService.UpdateActiveModelVersion`
- CLI: not listed in the AWS CLI v2 command reference (2.42.7)
- boto3: `update_active_model_version` (client `lookoutequipment`)
- IAM actions: `lookoutequipment:UpdateActiveModelVersion`

Request (`UpdateActiveModelVersionRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `ModelName` | string | yes | length 1..200; pattern `^[0-9a-zA-Z_-]{1,200}$` | The name of the machine learning model for which the active model version is being set. |
| `ModelVersion` | long | yes | range 1.. | The version of the machine learning model for which the active model version is being set. |

Response (`UpdateActiveModelVersionResponse`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `ModelName` | string | length 1..200; pattern `^[0-9a-zA-Z_-]{1,200}$` | The name of the machine learning model for which the active model version was set. |
| `ModelArn` | string | length 20..2048; pattern `^arn:aws(-[^:]+)?:lookoutequipment:[a-zA-Z0-9\-]*:[0-9]{12}:model\/.+$` | The Amazon Resource Name (ARN) of the machine learning model for which the active model version was set. |
| `CurrentActiveVersion` | long | range 1.. | The version that is currently active of the machine learning model for which the active model version was set. |
| `PreviousActiveVersion` | long | range 1.. | The previous version that was active of the machine learning model for which the active model version was set. |
| `CurrentActiveVersionArn` | string | length 20..2048; pattern `^arn:aws(-[^:]+)?:lookoutequipment:[a-zA-Z0-9\-]*:[0-9]{12}:model\/[0-9a-zA-Z_-]{1,200}\/.+\/model-version\/[0-9]{1,}$` | The Amazon Resource Name (ARN) of the machine learning model version that is the current active model version. |
| `PreviousActiveVersionArn` | string | length 20..2048; pattern `^arn:aws(-[^:]+)?:lookoutequipment:[a-zA-Z0-9\-]*:[0-9]{12}:model\/[0-9a-zA-Z_-]{1,200}\/.+\/model-version\/[0-9]{1,}$` | The Amazon Resource Name (ARN) of the machine learning model version that was the previous active model version. |

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`ConflictException`](shapes-1.md#conflictexception), [`InternalServerException`](shapes-1.md#internalserverexception), [`ResourceNotFoundException`](shapes-1.md#resourcenotfoundexception), [`ThrottlingException`](shapes-1.md#throttlingexception), [`ValidationException`](shapes-1.md#validationexception)

### `UpdateInferenceScheduler`

- Deprecated: End of support notice: On October 7, 2026, AWS ended support for Amazon Lookout for Equipment. For more information, see https://aws.amazon.com/products/lifecycle/
- Updates an inference scheduler.
- HTTP: `POST /` with `X-Amz-Target: AWSLookoutEquipmentFrontendService.UpdateInferenceScheduler`
- CLI: not listed in the AWS CLI v2 command reference (2.42.7)
- boto3: `update_inference_scheduler` (client `lookoutequipment`)
- IAM actions: `lookoutequipment:UpdateInferenceScheduler`, `iam:PassRole`

Request (`UpdateInferenceSchedulerRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `InferenceSchedulerName` | string | yes | length 1..200; pattern `^[0-9a-zA-Z_-]{1,200}$` | The name of the inference scheduler to be updated. |
| `DataDelayOffsetInMinutes` | long | no | range 0..60 | A period of time (in minutes) by which inference on the data is delayed after the data starts. For instance, if you select an offset delay time of five minutes, inference will not begin on the data until the first data measurement after the five minute mark. For example, if five minutes is selected, the inference scheduler will wake up at the configured frequency with the additional five minute delay time to check the customer S3 bucket. The customer can upload data at the same frequency and they don't need to stop and restart the scheduler when uploading new data. |
| `DataUploadFrequency` | [DataUploadFrequency](shapes-1.md#datauploadfrequency) | no |  | How often data is uploaded to the source S3 bucket for the input data. The value chosen is the length of time between data uploads. For instance, if you select 5 minutes, Amazon Lookout for Equipment will upload the real-time data to the source bucket once every 5 minutes. This frequency also determines how often Amazon Lookout for Equipment starts a scheduled inference on your data. In this example, it starts once every 5 minutes. |
| `DataInputConfiguration` | [InferenceInputConfiguration](shapes-1.md#inferenceinputconfiguration) | no |  | Specifies information for the input data for the inference scheduler, including delimiter, format, and dataset location. |
| `DataOutputConfiguration` | [InferenceOutputConfiguration](shapes-1.md#inferenceoutputconfiguration) | no |  | Specifies information for the output results from the inference scheduler, including the output S3 location. |
| `RoleArn` | string | no | length 20..2048; pattern `^arn:aws(-[^:]+)?:iam::[0-9]{12}:role/.+$` | The Amazon Resource Name (ARN) of a role with permission to access the data source for the inference scheduler. |

Response: none

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`ConflictException`](shapes-1.md#conflictexception), [`InternalServerException`](shapes-1.md#internalserverexception), [`ResourceNotFoundException`](shapes-1.md#resourcenotfoundexception), [`ThrottlingException`](shapes-1.md#throttlingexception), [`ValidationException`](shapes-1.md#validationexception)

## Notes

- Removed upstream: `aws/api-models-aws` deleted the model of this service on 2026-12-23 (commit `5a881b5bf0022038e67ffbe69fe93e12b4338f82`, https://github.com/aws/api-models-aws/commit/5a881b5bf0022038e67ffbe69fe93e12b4338f82). This page is kept as generated from commit `5f67801665323ce243c208079783ed895324e99a` and is not regenerated from later commits.
- Source: https://github.com/aws/api-models-aws/blob/5f67801665323ce243c208079783ed895324e99a/models/lookoutequipment/service/2020-12-15/lookoutequipment-2020-12-15.json (api-models-aws commit `5f67801665323ce243c208079783ed895324e99a`, 2026-11-30). Generated from the Smithy JSON AST; descriptions are the model's `smithy.api#documentation` converted from HTML (paragraphs and list items joined with `<br>`).
- Deprecated: the operation `CreateDataset` is marked deprecated in the Smithy model (`smithy.api#deprecated`, message "End of support notice: On October 7, 2026, AWS ended support for Amazon Lookout for Equipment. For more information, see https://aws.amazon.com/products/lifecycle/", since "2026-10-07").
- Deprecated: the operation `CreateInferenceScheduler` is marked deprecated in the Smithy model (`smithy.api#deprecated`, message "End of support notice: On October 7, 2026, AWS ended support for Amazon Lookout for Equipment. For more information, see https://aws.amazon.com/products/lifecycle/", since "2026-10-07").
- Deprecated: the operation `CreateLabel` is marked deprecated in the Smithy model (`smithy.api#deprecated`, message "End of support notice: On October 7, 2026, AWS ended support for Amazon Lookout for Equipment. For more information, see https://aws.amazon.com/products/lifecycle/", since "2026-10-07").
- Deprecated: the operation `CreateLabelGroup` is marked deprecated in the Smithy model (`smithy.api#deprecated`, message "End of support notice: On October 7, 2026, AWS ended support for Amazon Lookout for Equipment. For more information, see https://aws.amazon.com/products/lifecycle/", since "2026-10-07").
- Deprecated: the operation `CreateModel` is marked deprecated in the Smithy model (`smithy.api#deprecated`, message "End of support notice: On October 7, 2026, AWS ended support for Amazon Lookout for Equipment. For more information, see https://aws.amazon.com/products/lifecycle/", since "2026-10-07").
- Deprecated: the operation `CreateRetrainingScheduler` is marked deprecated in the Smithy model (`smithy.api#deprecated`, message "End of support notice: On October 7, 2026, AWS ended support for Amazon Lookout for Equipment. For more information, see https://aws.amazon.com/products/lifecycle/", since "2026-10-07").
- Deprecated: the operation `DeleteDataset` is marked deprecated in the Smithy model (`smithy.api#deprecated`, message "End of support notice: On October 7, 2026, AWS ended support for Amazon Lookout for Equipment. For more information, see https://aws.amazon.com/products/lifecycle/", since "2026-10-07").
- Deprecated: the operation `DeleteInferenceScheduler` is marked deprecated in the Smithy model (`smithy.api#deprecated`, message "End of support notice: On October 7, 2026, AWS ended support for Amazon Lookout for Equipment. For more information, see https://aws.amazon.com/products/lifecycle/", since "2026-10-07").
- Deprecated: the operation `DeleteLabel` is marked deprecated in the Smithy model (`smithy.api#deprecated`, message "End of support notice: On October 7, 2026, AWS ended support for Amazon Lookout for Equipment. For more information, see https://aws.amazon.com/products/lifecycle/", since "2026-10-07").
- Deprecated: the operation `DeleteLabelGroup` is marked deprecated in the Smithy model (`smithy.api#deprecated`, message "End of support notice: On October 7, 2026, AWS ended support for Amazon Lookout for Equipment. For more information, see https://aws.amazon.com/products/lifecycle/", since "2026-10-07").
- Deprecated: the operation `DeleteModel` is marked deprecated in the Smithy model (`smithy.api#deprecated`, message "End of support notice: On October 7, 2026, AWS ended support for Amazon Lookout for Equipment. For more information, see https://aws.amazon.com/products/lifecycle/", since "2026-10-07").
- Deprecated: the operation `DeleteResourcePolicy` is marked deprecated in the Smithy model (`smithy.api#deprecated`, message "End of support notice: On October 7, 2026, AWS ended support for Amazon Lookout for Equipment. For more information, see https://aws.amazon.com/products/lifecycle/", since "2026-10-07").
- Deprecated: the operation `DeleteRetrainingScheduler` is marked deprecated in the Smithy model (`smithy.api#deprecated`, message "End of support notice: On October 7, 2026, AWS ended support for Amazon Lookout for Equipment. For more information, see https://aws.amazon.com/products/lifecycle/", since "2026-10-07").
- Deprecated: the operation `DescribeDataIngestionJob` is marked deprecated in the Smithy model (`smithy.api#deprecated`, message "End of support notice: On October 7, 2026, AWS ended support for Amazon Lookout for Equipment. For more information, see https://aws.amazon.com/products/lifecycle/", since "2026-10-07").
- Deprecated: the operation `DescribeDataset` is marked deprecated in the Smithy model (`smithy.api#deprecated`, message "End of support notice: On October 7, 2026, AWS ended support for Amazon Lookout for Equipment. For more information, see https://aws.amazon.com/products/lifecycle/", since "2026-10-07").
- Deprecated: the operation `DescribeInferenceScheduler` is marked deprecated in the Smithy model (`smithy.api#deprecated`, message "End of support notice: On October 7, 2026, AWS ended support for Amazon Lookout for Equipment. For more information, see https://aws.amazon.com/products/lifecycle/", since "2026-10-07").
- Deprecated: the operation `DescribeLabel` is marked deprecated in the Smithy model (`smithy.api#deprecated`, message "End of support notice: On October 7, 2026, AWS ended support for Amazon Lookout for Equipment. For more information, see https://aws.amazon.com/products/lifecycle/", since "2026-10-07").
- Deprecated: the operation `DescribeLabelGroup` is marked deprecated in the Smithy model (`smithy.api#deprecated`, message "End of support notice: On October 7, 2026, AWS ended support for Amazon Lookout for Equipment. For more information, see https://aws.amazon.com/products/lifecycle/", since "2026-10-07").
- Deprecated: the operation `DescribeModel` is marked deprecated in the Smithy model (`smithy.api#deprecated`, message "End of support notice: On October 7, 2026, AWS ended support for Amazon Lookout for Equipment. For more information, see https://aws.amazon.com/products/lifecycle/", since "2026-10-07").
- Deprecated: the operation `DescribeModelVersion` is marked deprecated in the Smithy model (`smithy.api#deprecated`, message "End of support notice: On October 7, 2026, AWS ended support for Amazon Lookout for Equipment. For more information, see https://aws.amazon.com/products/lifecycle/", since "2026-10-07").
- Deprecated: the operation `DescribeResourcePolicy` is marked deprecated in the Smithy model (`smithy.api#deprecated`, message "End of support notice: On October 7, 2026, AWS ended support for Amazon Lookout for Equipment. For more information, see https://aws.amazon.com/products/lifecycle/", since "2026-10-07").
- Deprecated: the operation `DescribeRetrainingScheduler` is marked deprecated in the Smithy model (`smithy.api#deprecated`, message "End of support notice: On October 7, 2026, AWS ended support for Amazon Lookout for Equipment. For more information, see https://aws.amazon.com/products/lifecycle/", since "2026-10-07").
- Deprecated: the operation `ImportDataset` is marked deprecated in the Smithy model (`smithy.api#deprecated`, message "End of support notice: On October 7, 2026, AWS ended support for Amazon Lookout for Equipment. For more information, see https://aws.amazon.com/products/lifecycle/", since "2026-10-07").
- Deprecated: the operation `ImportModelVersion` is marked deprecated in the Smithy model (`smithy.api#deprecated`, message "End of support notice: On October 7, 2026, AWS ended support for Amazon Lookout for Equipment. For more information, see https://aws.amazon.com/products/lifecycle/", since "2026-10-07").
- Deprecated: the operation `ListDataIngestionJobs` is marked deprecated in the Smithy model (`smithy.api#deprecated`, message "End of support notice: On October 7, 2026, AWS ended support for Amazon Lookout for Equipment. For more information, see https://aws.amazon.com/products/lifecycle/", since "2026-10-07").
- Deprecated: the operation `ListDatasets` is marked deprecated in the Smithy model (`smithy.api#deprecated`, message "End of support notice: On October 7, 2026, AWS ended support for Amazon Lookout for Equipment. For more information, see https://aws.amazon.com/products/lifecycle/", since "2026-10-07").
- Deprecated: the operation `ListInferenceEvents` is marked deprecated in the Smithy model (`smithy.api#deprecated`, message "End of support notice: On October 7, 2026, AWS ended support for Amazon Lookout for Equipment. For more information, see https://aws.amazon.com/products/lifecycle/", since "2026-10-07").
- Deprecated: the operation `ListInferenceExecutions` is marked deprecated in the Smithy model (`smithy.api#deprecated`, message "End of support notice: On October 7, 2026, AWS ended support for Amazon Lookout for Equipment. For more information, see https://aws.amazon.com/products/lifecycle/", since "2026-10-07").
- Deprecated: the operation `ListInferenceSchedulers` is marked deprecated in the Smithy model (`smithy.api#deprecated`, message "End of support notice: On October 7, 2026, AWS ended support for Amazon Lookout for Equipment. For more information, see https://aws.amazon.com/products/lifecycle/", since "2026-10-07").
- Deprecated: the operation `ListLabelGroups` is marked deprecated in the Smithy model (`smithy.api#deprecated`, message "End of support notice: On October 7, 2026, AWS ended support for Amazon Lookout for Equipment. For more information, see https://aws.amazon.com/products/lifecycle/", since "2026-10-07").
- Deprecated: the operation `ListLabels` is marked deprecated in the Smithy model (`smithy.api#deprecated`, message "End of support notice: On October 7, 2026, AWS ended support for Amazon Lookout for Equipment. For more information, see https://aws.amazon.com/products/lifecycle/", since "2026-10-07").
- Deprecated: the operation `ListModelVersions` is marked deprecated in the Smithy model (`smithy.api#deprecated`, message "End of support notice: On October 7, 2026, AWS ended support for Amazon Lookout for Equipment. For more information, see https://aws.amazon.com/products/lifecycle/", since "2026-10-07").
- Deprecated: the operation `ListModels` is marked deprecated in the Smithy model (`smithy.api#deprecated`, message "End of support notice: On October 7, 2026, AWS ended support for Amazon Lookout for Equipment. For more information, see https://aws.amazon.com/products/lifecycle/", since "2026-10-07").
- Deprecated: the operation `ListRetrainingSchedulers` is marked deprecated in the Smithy model (`smithy.api#deprecated`, message "End of support notice: On October 7, 2026, AWS ended support for Amazon Lookout for Equipment. For more information, see https://aws.amazon.com/products/lifecycle/", since "2026-10-07").
- Deprecated: the operation `ListSensorStatistics` is marked deprecated in the Smithy model (`smithy.api#deprecated`, message "End of support notice: On October 7, 2026, AWS ended support for Amazon Lookout for Equipment. For more information, see https://aws.amazon.com/products/lifecycle/", since "2026-10-07").
- Deprecated: the operation `ListTagsForResource` is marked deprecated in the Smithy model (`smithy.api#deprecated`, message "End of support notice: On October 7, 2026, AWS ended support for Amazon Lookout for Equipment. For more information, see https://aws.amazon.com/products/lifecycle/", since "2026-10-07").
- Deprecated: the operation `PutResourcePolicy` is marked deprecated in the Smithy model (`smithy.api#deprecated`, message "End of support notice: On October 7, 2026, AWS ended support for Amazon Lookout for Equipment. For more information, see https://aws.amazon.com/products/lifecycle/", since "2026-10-07").
- Deprecated: the operation `StartDataIngestionJob` is marked deprecated in the Smithy model (`smithy.api#deprecated`, message "End of support notice: On October 7, 2026, AWS ended support for Amazon Lookout for Equipment. For more information, see https://aws.amazon.com/products/lifecycle/", since "2026-10-07").
- Deprecated: the operation `StartInferenceScheduler` is marked deprecated in the Smithy model (`smithy.api#deprecated`, message "End of support notice: On October 7, 2026, AWS ended support for Amazon Lookout for Equipment. For more information, see https://aws.amazon.com/products/lifecycle/", since "2026-10-07").
- Deprecated: the operation `StartRetrainingScheduler` is marked deprecated in the Smithy model (`smithy.api#deprecated`, message "End of support notice: On October 7, 2026, AWS ended support for Amazon Lookout for Equipment. For more information, see https://aws.amazon.com/products/lifecycle/", since "2026-10-07").
- Deprecated: the operation `StopInferenceScheduler` is marked deprecated in the Smithy model (`smithy.api#deprecated`, message "End of support notice: On October 7, 2026, AWS ended support for Amazon Lookout for Equipment. For more information, see https://aws.amazon.com/products/lifecycle/", since "2026-10-07").
- Deprecated: the operation `StopRetrainingScheduler` is marked deprecated in the Smithy model (`smithy.api#deprecated`, message "End of support notice: On October 7, 2026, AWS ended support for Amazon Lookout for Equipment. For more information, see https://aws.amazon.com/products/lifecycle/", since "2026-10-07").
- Deprecated: the operation `TagResource` is marked deprecated in the Smithy model (`smithy.api#deprecated`, message "End of support notice: On October 7, 2026, AWS ended support for Amazon Lookout for Equipment. For more information, see https://aws.amazon.com/products/lifecycle/", since "2026-10-07").
- Deprecated: the operation `UntagResource` is marked deprecated in the Smithy model (`smithy.api#deprecated`, message "End of support notice: On October 7, 2026, AWS ended support for Amazon Lookout for Equipment. For more information, see https://aws.amazon.com/products/lifecycle/", since "2026-10-07").
- Deprecated: the operation `UpdateActiveModelVersion` is marked deprecated in the Smithy model (`smithy.api#deprecated`, message "End of support notice: On October 7, 2026, AWS ended support for Amazon Lookout for Equipment. For more information, see https://aws.amazon.com/products/lifecycle/", since "2026-10-07").
- Deprecated: the operation `UpdateInferenceScheduler` is marked deprecated in the Smithy model (`smithy.api#deprecated`, message "End of support notice: On October 7, 2026, AWS ended support for Amazon Lookout for Equipment. For more information, see https://aws.amazon.com/products/lifecycle/", since "2026-10-07").
- Source: https://docs.aws.amazon.com/service-authorization/latest/reference/list_lookoutequipment.html (Service Authorization Reference, retrieved 2026-12-01 as the Markdown twin https://docs.aws.amazon.com/service-authorization/latest/reference/full.md; CC BY-SA 4.0). IAM actions are the "IAM action" entries of the operation in the section "API operations defined by ..."; "not listed" means the documentation does not map the operation.
- Source: https://github.com/boto/botocore/blob/ba3471b9469e977642d72aea8df476b4dd26b2d1/botocore/data/lookoutequipment/2020-12-15/service-2.json (botocore 1.44.15: tag object `5fcd9d76a0711fdd02f93b0a402971921fdc2d9d`, commit `ba3471b9469e977642d72aea8df476b4dd26b2d1`; Apache-2.0). boto3 method names are botocore's `xform_name(operation, "_")` for operations present in that file.
- Not published: none for this service. The Service Authorization Reference JSON is used only for a local cross-check (it states no license); it maps no operation that the documentation leaves unmapped.
- 2 official example(s) of the operations on this page are not shown: the secret-pattern gate matched a value that is neither one of the documented AWS example credentials on its allowlist nor a value containing the uppercase placeholder marker `EXAMPLE`.
- Source: https://docs.aws.amazon.com/cli/latest/reference/lookoutequipment/index.html (AWS CLI v2 command reference 2.42.7, retrieved 2026-12-01). CLI commands are shown only when the reference lists them.

## Related

- [README](README.md)
