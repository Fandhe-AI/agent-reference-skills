---
source: https://github.com/aws/api-models-aws/blob/5f67801665323ce243c208079783ed895324e99a/models/cleanroomsml/service/2023-09-06/cleanroomsml-2023-09-06.json
---

# AWS Clean Rooms ML data types (cleanroomsml) (part 1/2)

## Signature / Usage

Structures, unions, enums and errors referenced by the operations of `cleanroomsml`.

Snippet taken from https://github.com/aws/api-models-aws/blob/5f67801665323ce243c208079783ed895324e99a/models/cleanroomsml/service/2023-09-06/cleanroomsml-2023-09-06.json#L2578-L2588 (shape `ConfiguredAudienceModelStatus`, lines 2578-2588 of the model file, verbatim):

```json
    "com.amazonaws.cleanroomsml#ConfiguredAudienceModelStatus": {
      "type": "enum",
      "members": {
        "ACTIVE": {
          "target": "smithy.api#Unit",
          "traits": {
            "smithy.api#enumValue": "ACTIVE"
          }
        }
      }
    },
```

## Options / Props

### AccessBudget

- Kind: structure
- An access budget that defines consumption limits for a specific resource within defined time periods.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `resourceArn` | string | yes | length ..200; pattern `^arn:aws:[\w]+:[\w]{2}-[\w]{4,9}-[\d]:[\d]{12}:membership/[\d\w-]+/configuredtableassociation/[\d\w-]+$` | The Amazon Resource Name (ARN) of the resource that this access budget applies to. |
| `details` | list<[AccessBudgetDetails](shapes-1.md#accessbudgetdetails)> | yes | length 1..2 | A list of budget details for this resource. Contains active budget periods that apply to the resource. |
| `aggregateRemainingBudget` | integer | yes | range 0.. | The total remaining budget across all active budget periods for this resource. |

### AccessBudgetDetails

- Kind: structure
- The detailed information for a specific budget period, including time boundaries and budget amounts.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `startTime` | timestamp | yes |  | The start time of this budget period. |
| `endTime` | timestamp | no |  | The end time of this budget period. If not specified, the budget period continues indefinitely. |
| `remainingBudget` | integer | yes | range 0.. | The amount of budget remaining in this period. |
| `budget` | integer | yes | range 0.. | The total budget amount allocated for this period. |
| `budgetType` | [AccessBudgetType](shapes-1.md#accessbudgettype) | yes |  | The type of budget period. Calendar-based types reset automatically at regular intervals, while LIFETIME budgets never reset. |
| `autoRefresh` | [AutoRefreshMode](shapes-1.md#autorefreshmode) | no |  | Specifies whether this budget automatically refreshes when the current period ends. |

### AccessBudgetType

- Kind: enum

| Value | Description |
|---|---|
| `CALENDAR_DAY` |  |
| `CALENDAR_MONTH` |  |
| `CALENDAR_WEEK` |  |
| `LIFETIME` |  |

### AccessDeniedException

- Kind: structure (error, client, HTTP 403)
- You do not have sufficient access to perform this action.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `message` | string | yes |  |  |

### AudienceDestination

- Kind: structure
- Defines the Amazon S3 bucket where the configured audience is stored.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `s3Destination` | [S3ConfigMap](shapes-1.md#s3configmap) | yes |  | The Amazon S3 bucket and path for the configured audience. |

### AudienceExportJobStatus

- Kind: enum

| Value | Description |
|---|---|
| `CREATE_PENDING` |  |
| `CREATE_IN_PROGRESS` |  |
| `CREATE_FAILED` |  |
| `ACTIVE` |  |

### AudienceExportJobSummary

- Kind: structure
- Provides information about the audience export job.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `createTime` | timestamp | yes |  | The time at which the audience export job was created. |
| `updateTime` | timestamp | yes |  | The most recent time at which the audience export job was updated. |
| `name` | string | yes | length 1..63; pattern `^(?!\s*$)[\u0020-\uD7FF\uE000-\uFFFD\uD800\uDBFF-\uDC00\uDFFF\t]*$` | The name of the audience export job. |
| `audienceGenerationJobArn` | string | yes | length 20..2048; pattern `^arn:aws[-a-z]*:cleanrooms-ml:[-a-z0-9]+:[0-9]{12}:audience-generation-job/[-a-zA-Z0-9_/.]+$` | The Amazon Resource Name (ARN) of the audience generation job that was exported. |
| `audienceSize` | [AudienceSize](shapes-1.md#audiencesize) | yes |  |  |
| `description` | string | no | length ..255; pattern `^[\u0020-\uD7FF\uE000-\uFFFD\uD800\uDBFF-\uDC00\uDFFF\t\r\n]*$` | The description of the audience export job. |
| `status` | [AudienceExportJobStatus](shapes-1.md#audienceexportjobstatus) | yes |  | The status of the audience export job. |
| `statusDetails` | [StatusDetails](shapes-1.md#statusdetails) | no |  |  |
| `outputLocation` | string | no | length 1..1285; pattern `^s3://.+$` | The Amazon S3 bucket where the audience export is stored. |

### AudienceGenerationJobStatus

- Kind: enum

| Value | Description |
|---|---|
| `CREATE_PENDING` |  |
| `CREATE_IN_PROGRESS` |  |
| `CREATE_FAILED` |  |
| `ACTIVE` |  |
| `DELETE_PENDING` |  |
| `DELETE_IN_PROGRESS` |  |
| `DELETE_FAILED` |  |

### AudienceGenerationJobSummary

- Kind: structure
- Provides information about the configured audience generation job.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `createTime` | timestamp | yes |  | The time at which the audience generation job was created. |
| `updateTime` | timestamp | yes |  | The most recent time at which the audience generation job was updated. |
| `audienceGenerationJobArn` | string | yes | length 20..2048; pattern `^arn:aws[-a-z]*:cleanrooms-ml:[-a-z0-9]+:[0-9]{12}:audience-generation-job/[-a-zA-Z0-9_/.]+$` | The Amazon Resource Name (ARN) of the audience generation job. |
| `name` | string | yes | length 1..63; pattern `^(?!\s*$)[\u0020-\uD7FF\uE000-\uFFFD\uD800\uDBFF-\uDC00\uDFFF\t]*$` | The name of the audience generation job. |
| `description` | string | no | length ..255; pattern `^[\u0020-\uD7FF\uE000-\uFFFD\uD800\uDBFF-\uDC00\uDFFF\t\r\n]*$` | The description of the audience generation job. |
| `status` | [AudienceGenerationJobStatus](shapes-1.md#audiencegenerationjobstatus) | yes |  | The status of the audience generation job. |
| `configuredAudienceModelArn` | string | yes | length 20..2048; pattern `^arn:aws[-a-z]*:cleanrooms-ml:[-a-z0-9]+:[0-9]{12}:configured-audience-model/[-a-zA-Z0-9_/.]+$` | The Amazon Resource Name (ARN) of the configured audience model that was used for this audience generation job. |
| `collaborationId` | string | no | length 36..36; pattern `^[0-9a-f]{8}-[0-9a-f]{4}-[0-9a-f]{4}-[0-9a-f]{4}-[0-9a-f]{12}$` | The identifier of the collaboration that contains this audience generation job. |
| `startedBy` | string | no | length 12..12; pattern `^[0-9]{12}$` | The AWS Account that submitted the job. |

### AudienceModelStatus

- Kind: enum

| Value | Description |
|---|---|
| `CREATE_PENDING` |  |
| `CREATE_IN_PROGRESS` |  |
| `CREATE_FAILED` |  |
| `ACTIVE` |  |
| `DELETE_PENDING` |  |
| `DELETE_IN_PROGRESS` |  |
| `DELETE_FAILED` |  |

### AudienceModelSummary

- Kind: structure
- Information about the audience model.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `createTime` | timestamp | yes |  | The time at which the audience model was created. |
| `updateTime` | timestamp | yes |  | The most recent time at which the audience model was updated. |
| `audienceModelArn` | string | yes | length 20..2048; pattern `^arn:aws[-a-z]*:cleanrooms-ml:[-a-z0-9]+:[0-9]{12}:audience-model/[-a-zA-Z0-9_/.]+$` | The Amazon Resource Name (ARN) of the audience model. |
| `name` | string | yes | length 1..63; pattern `^(?!\s*$)[\u0020-\uD7FF\uE000-\uFFFD\uD800\uDBFF-\uDC00\uDFFF\t]*$` | The name of the audience model. |
| `trainingDatasetArn` | string | yes | length 20..2048; pattern `^arn:aws[-a-z]*:cleanrooms-ml:[-a-z0-9]+:[0-9]{12}:training-dataset/[-a-zA-Z0-9_/.]+$` | The Amazon Resource Name (ARN) of the training dataset that was used for the audience model. |
| `status` | [AudienceModelStatus](shapes-1.md#audiencemodelstatus) | yes |  | The status of the audience model. |
| `description` | string | no | length ..255; pattern `^[\u0020-\uD7FF\uE000-\uFFFD\uD800\uDBFF-\uDC00\uDFFF\t\r\n]*$` | The description of the audience model. |

### AudienceQualityMetrics

- Kind: structure
- Metrics that describe the quality of the generated audience.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `relevanceMetrics` | list<[RelevanceMetric](shapes-1.md#relevancemetric)> | yes |  | The relevance scores of the generated audience. |
| `recallMetric` | double | no | range 0.0..1.0 | The recall score of the generated audience. Recall is the percentage of the most similar users (by default, the most similar 20%) from a sample of the training data that are included in the seed audience by the audience generation job. Values range from 0-1, larger values indicate a better audience. A recall value approximately equal to the maximum bin size indicates that the audience model is equivalent to random selection. |

### AudienceSize

- Kind: structure
- The size of the generated audience. Must match one of the sizes in the configured audience model.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `type` | [AudienceSizeType](shapes-1.md#audiencesizetype) | yes |  | Whether the audience size is defined in absolute terms or as a percentage. You can use the `ABSOLUTE` AudienceSize to configure out audience sizes using the count of identifiers in the output. You can use the `Percentage` AudienceSize to configure sizes in the range 1-100 percent. |
| `value` | integer | yes | range 1..20000000 | Specify an audience size value. |

### AudienceSizeConfig

- Kind: structure
- Returns the relevance scores at these audience sizes when used in the GetAudienceGenerationJob for a specified audience generation job and configured audience model.<br>Specifies the list of allowed `audienceSize` values when used in the StartAudienceExportJob for an audience generation job. You can use the `ABSOLUTE` AudienceSize to configure out audience sizes using the count of identifiers in the output. You can use the `Percentage` AudienceSize to configure sizes in the range 1-100 percent.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `audienceSizeType` | [AudienceSizeType](shapes-1.md#audiencesizetype) | yes |  | Whether the audience output sizes are defined as an absolute number or a percentage. |
| `audienceSizeBins` | list<integer> | yes | length 1..25 | An array of the different audience output sizes. |

### AudienceSizeType

- Kind: enum

| Value | Description |
|---|---|
| `ABSOLUTE` |  |
| `PERCENTAGE` |  |

### AutoRefreshMode

- Kind: enum

| Value | Description |
|---|---|
| `ENABLED` |  |
| `DISABLED` |  |

### CollaborationConfiguredModelAlgorithmAssociationSummary

- Kind: structure
- Provides summary information about a configured model algorithm in a collaboration.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `createTime` | timestamp | yes |  | The time at which the configured model algorithm association was created. |
| `updateTime` | timestamp | yes |  | The most recent time at which the configured model algorithm association was updated. |
| `configuredModelAlgorithmAssociationArn` | string | yes | length 20..2048; pattern `^arn:aws[-a-z]*:cleanrooms-ml:[-a-z0-9]+:[0-9]{12}:membership/[0-9a-f]{8}-[0-9a-f]{4}-[0-9a-f]{4}-[0-9a-f]{4}-[0-9a-f]{12}/configured-model-algorithm-association/[-a-zA-Z0-9_/.]+$` | The Amazon Resource Name (ARN) of the configured model algorithm association. |
| `name` | string | yes | length 1..63; pattern `^(?!\s*$)[\u0020-\uD7FF\uE000-\uFFFD\uD800\uDBFF-\uDC00\uDFFF\t]*$` | The name of the configured model algorithm association. |
| `description` | string | no | length ..255; pattern `^[\u0020-\uD7FF\uE000-\uFFFD\uD800\uDBFF-\uDC00\uDFFF\t\r\n]*$` | The description of the configured model algorithm association. |
| `membershipIdentifier` | string | yes | length 36..36; pattern `^[0-9a-f]{8}-[0-9a-f]{4}-[0-9a-f]{4}-[0-9a-f]{4}-[0-9a-f]{12}$` | The membership ID of the member that created the configured model algorithm association. |
| `collaborationIdentifier` | string | yes | length 36..36; pattern `^[0-9a-f]{8}-[0-9a-f]{4}-[0-9a-f]{4}-[0-9a-f]{4}-[0-9a-f]{12}$` | The collaboration ID of the collaboration that contains the configured model algorithm association. |
| `configuredModelAlgorithmArn` | string | yes | length 20..2048; pattern `^arn:aws[-a-z]*:cleanrooms-ml:[-a-z0-9]+:[0-9]{12}:configured-model-algorithm/[-a-zA-Z0-9_/.]+$` | The Amazon Resource Name (ARN) of the configured model algorithm that is associated to the collaboration. |
| `creatorAccountId` | string | yes | length 12..12; pattern `^[0-9]{12}$` | The account ID of the member that created the configured model algorithm association. |

### CollaborationMLInputChannelSummary

- Kind: structure
- Provides summary information about an ML input channel in a collaboration.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `createTime` | timestamp | yes |  | The time at which the ML input channel was created. |
| `updateTime` | timestamp | yes |  | The most recent time at which the ML input channel was updated. |
| `membershipIdentifier` | string | yes | length 36..36; pattern `^[0-9a-f]{8}-[0-9a-f]{4}-[0-9a-f]{4}-[0-9a-f]{4}-[0-9a-f]{12}$` | The membership ID of the membership that contains the ML input channel. |
| `collaborationIdentifier` | string | yes | length 36..36; pattern `^[0-9a-f]{8}-[0-9a-f]{4}-[0-9a-f]{4}-[0-9a-f]{4}-[0-9a-f]{12}$` | The collaboration ID of the collaboration that contains the ML input channel. |
| `name` | string | yes | length 1..63; pattern `^(?!\s*$)[\u0020-\uD7FF\uE000-\uFFFD\uD800\uDBFF-\uDC00\uDFFF\t]*$` | The name of the ML input channel. |
| `configuredModelAlgorithmAssociations` | list<string> | yes | length 1..1 | The associated configured model algorithms used to create the ML input channel. |
| `mlInputChannelArn` | string | yes | length 20..2048; pattern `^arn:aws[-a-z]*:cleanrooms-ml:[-a-z0-9]+:[0-9]{12}:membership/[0-9a-f]{8}-[0-9a-f]{4}-[0-9a-f]{4}-[0-9a-f]{4}-[0-9a-f]{12}/ml-input-channel/[-a-zA-Z0-9_/.]+$` | The Amazon Resource Name (ARN) of the ML input channel. |
| `status` | [MLInputChannelStatus](shapes-1.md#mlinputchannelstatus) | yes |  | The status of the ML input channel. |
| `creatorAccountId` | string | yes | length 12..12; pattern `^[0-9]{12}$` | The account ID of the member who created the ML input channel. |
| `description` | string | no | length ..255; pattern `^[\u0020-\uD7FF\uE000-\uFFFD\uD800\uDBFF-\uDC00\uDFFF\t\r\n]*$` | The description of the ML input channel. |
| `payerConfiguration` | [PayerConfiguration](shapes-1.md#payerconfiguration) | no |  | The payer configuration for the ML input channel. |

### CollaborationTrainedModelExportJobSummary

- Kind: structure
- Provides summary information about a trained model export job in a collaboration.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `createTime` | timestamp | yes |  | The time at which the trained model export job was created. |
| `updateTime` | timestamp | yes |  | The most recent time at which the trained model export job was updated. |
| `name` | string | yes | length 1..63; pattern `^(?!\s*$)[\u0020-\uD7FF\uE000-\uFFFD\uD800\uDBFF-\uDC00\uDFFF\t]*$` | The name of the trained model export job. |
| `outputConfiguration` | [TrainedModelExportOutputConfiguration](shapes-1.md#trainedmodelexportoutputconfiguration) | yes |  |  |
| `status` | [TrainedModelExportJobStatus](shapes-1.md#trainedmodelexportjobstatus) | yes |  | The status of the trained model. |
| `statusDetails` | [StatusDetails](shapes-1.md#statusdetails) | no |  |  |
| `description` | string | no | length ..255; pattern `^[\u0020-\uD7FF\uE000-\uFFFD\uD800\uDBFF-\uDC00\uDFFF\t\r\n]*$` | The description of the trained model. |
| `creatorAccountId` | string | yes | length 12..12; pattern `^[0-9]{12}$` | The account ID of the member that created the trained model. |
| `trainedModelArn` | string | yes | length 20..2048; pattern `^arn:aws[-a-z]*:cleanrooms-ml:[-a-z0-9]+:[0-9]{12}:membership/[0-9a-f]{8}-[0-9a-f]{4}-[0-9a-f]{4}-[0-9a-f]{4}-[0-9a-f]{12}/trained-model/[-a-zA-Z0-9_/.]+$` | The Amazon Resource Name (ARN) of the trained model that is being exported. |
| `trainedModelVersionIdentifier` | string | no | length 36..36; pattern `^[0-9a-f]{8}-[0-9a-f]{4}-[0-9a-f]{4}-[0-9a-f]{4}-[0-9a-f]{12}$` | The version identifier of the trained model that was exported in this job. |
| `membershipIdentifier` | string | yes | length 36..36; pattern `^[0-9a-f]{8}-[0-9a-f]{4}-[0-9a-f]{4}-[0-9a-f]{4}-[0-9a-f]{12}$` | The membership ID of the member that created the trained model export job. |
| `collaborationIdentifier` | string | yes | length 36..36; pattern `^[0-9a-f]{8}-[0-9a-f]{4}-[0-9a-f]{4}-[0-9a-f]{4}-[0-9a-f]{12}$` | The collaboration ID of the collaboration that contains the trained model export job. |

### CollaborationTrainedModelInferenceJobSummary

- Kind: structure
- Provides summary information about a trained model inference job in a collaboration.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `trainedModelInferenceJobArn` | string | yes | length 20..2048; pattern `^arn:aws[-a-z]*:cleanrooms-ml:[-a-z0-9]+:[0-9]{12}:membership/[0-9a-f]{8}-[0-9a-f]{4}-[0-9a-f]{4}-[0-9a-f]{4}-[0-9a-f]{12}/trained-model-inference-job/[-a-zA-Z0-9_/.]+$` | The Amazon Resource Name (ARN) of the trained model inference job. |
| `configuredModelAlgorithmAssociationArn` | string | no | length 20..2048; pattern `^arn:aws[-a-z]*:cleanrooms-ml:[-a-z0-9]+:[0-9]{12}:membership/[0-9a-f]{8}-[0-9a-f]{4}-[0-9a-f]{4}-[0-9a-f]{4}-[0-9a-f]{12}/configured-model-algorithm-association/[-a-zA-Z0-9_/.]+$` | The Amazon Resource Name (ARN) of the configured model algorithm association that is used for the trained model inference job. |
| `membershipIdentifier` | string | yes | length 36..36; pattern `^[0-9a-f]{8}-[0-9a-f]{4}-[0-9a-f]{4}-[0-9a-f]{4}-[0-9a-f]{12}$` | The membership ID of the membership that contains the trained model inference job. |
| `trainedModelArn` | string | yes | length 20..2048; pattern `^arn:aws[-a-z]*:cleanrooms-ml:[-a-z0-9]+:[0-9]{12}:membership/[0-9a-f]{8}-[0-9a-f]{4}-[0-9a-f]{4}-[0-9a-f]{4}-[0-9a-f]{12}/trained-model/[-a-zA-Z0-9_/.]+$` | The Amazon Resource Name (ARN) of the trained model that is used for the trained model inference job. |
| `trainedModelVersionIdentifier` | string | no | length 36..36; pattern `^[0-9a-f]{8}-[0-9a-f]{4}-[0-9a-f]{4}-[0-9a-f]{4}-[0-9a-f]{12}$` | The version identifier of the trained model that was used for inference in this job. |
| `collaborationIdentifier` | string | yes | length 36..36; pattern `^[0-9a-f]{8}-[0-9a-f]{4}-[0-9a-f]{4}-[0-9a-f]{4}-[0-9a-f]{12}$` | The collaboration ID of the collaboration that contains the trained model inference job. |
| `status` | [TrainedModelInferenceJobStatus](shapes-1.md#trainedmodelinferencejobstatus) | yes |  | The status of the trained model inference job. |
| `outputConfiguration` | [InferenceOutputConfiguration](shapes-1.md#inferenceoutputconfiguration) | yes |  | Returns output configuration information for the trained model inference job. |
| `name` | string | yes | length 1..63; pattern `^(?!\s*$)[\u0020-\uD7FF\uE000-\uFFFD\uD800\uDBFF-\uDC00\uDFFF\t]*$` | The name of the trained model inference job. |
| `description` | string | no | length ..255; pattern `^[\u0020-\uD7FF\uE000-\uFFFD\uD800\uDBFF-\uDC00\uDFFF\t\r\n]*$` | The description of the trained model inference job. |
| `metricsStatus` | [MetricsStatus](shapes-1.md#metricsstatus) | no |  | the trained model inference job metrics status. |
| `metricsStatusDetails` | string | no |  | Details about the metrics status for trained model inference job. |
| `logsStatus` | [LogsStatus](shapes-1.md#logsstatus) | no |  | The trained model inference job logs status. |
| `logsStatusDetails` | string | no |  | Details about the logs status for the trained model inference job. |
| `mlModelInferencePayerAccountId` | string | no | length 12..12; pattern `^[0-9]{12}$` | The account ID of the member that is responsible for paying for model inference costs. |
| `createTime` | timestamp | yes |  | The time at which the trained model inference job was created. |
| `updateTime` | timestamp | yes |  | The most recent time at which the trained model inference job was updated. |
| `creatorAccountId` | string | yes | length 12..12; pattern `^[0-9]{12}$` | The account ID that created the trained model inference job. |

### CollaborationTrainedModelSummary

- Kind: structure
- Provides summary information about a trained model in a collaboration.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `createTime` | timestamp | yes |  | The time at which the trained model was created. |
| `updateTime` | timestamp | yes |  | The most recent time at which the trained model was updated. |
| `trainedModelArn` | string | yes | length 20..2048; pattern `^arn:aws[-a-z]*:cleanrooms-ml:[-a-z0-9]+:[0-9]{12}:membership/[0-9a-f]{8}-[0-9a-f]{4}-[0-9a-f]{4}-[0-9a-f]{4}-[0-9a-f]{12}/trained-model/[-a-zA-Z0-9_/.]+$` | The Amazon Resource Name (ARN) of the trained model. |
| `name` | string | yes | length 1..63; pattern `^(?!\s*$)[\u0020-\uD7FF\uE000-\uFFFD\uD800\uDBFF-\uDC00\uDFFF\t]*$` | The name of the trained model. |
| `versionIdentifier` | string | no | length 36..36; pattern `^[0-9a-f]{8}-[0-9a-f]{4}-[0-9a-f]{4}-[0-9a-f]{4}-[0-9a-f]{12}$` | The version identifier of this trained model version. |
| `incrementalTrainingDataChannels` | list<[IncrementalTrainingDataChannelOutput](shapes-1.md#incrementaltrainingdatachanneloutput)> | no | length 1..1 | Information about the incremental training data channels used to create this version of the trained model. |
| `description` | string | no | length ..255; pattern `^[\u0020-\uD7FF\uE000-\uFFFD\uD800\uDBFF-\uDC00\uDFFF\t\r\n]*$` | The description of the trained model. |
| `membershipIdentifier` | string | yes | length 36..36; pattern `^[0-9a-f]{8}-[0-9a-f]{4}-[0-9a-f]{4}-[0-9a-f]{4}-[0-9a-f]{12}$` | The membership ID of the member that created the trained model. |
| `collaborationIdentifier` | string | yes | length 36..36; pattern `^[0-9a-f]{8}-[0-9a-f]{4}-[0-9a-f]{4}-[0-9a-f]{4}-[0-9a-f]{12}$` | The collaboration ID of the collaboration that contains the trained model. |
| `status` | [TrainedModelStatus](shapes-1.md#trainedmodelstatus) | yes |  | The status of the trained model. |
| `configuredModelAlgorithmAssociationArn` | string | yes | length 20..2048; pattern `^arn:aws[-a-z]*:cleanrooms-ml:[-a-z0-9]+:[0-9]{12}:membership/[0-9a-f]{8}-[0-9a-f]{4}-[0-9a-f]{4}-[0-9a-f]{4}-[0-9a-f]{12}/configured-model-algorithm-association/[-a-zA-Z0-9_/.]+$` | The Amazon Resource Name (ARN) of the configured model algorithm association that is used for this trained model. |
| `creatorAccountId` | string | yes | length 12..12; pattern `^[0-9]{12}$` | The account ID of the member that created the trained model. |
| `mlModelTrainingPayerAccountId` | string | no | length 12..12; pattern `^[0-9]{12}$` | The account ID of the member that is responsible for paying for model training costs. |

### ColumnClassificationDetails

- Kind: structure
- Contains classification information for data columns, including mappings that specify how columns should be handled during synthetic data generation and privacy analysis.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `columnMapping` | list<[SyntheticDataColumnProperties](shapes-1.md#syntheticdatacolumnproperties)> | yes | length 5.. | A mapping that defines the classification of data columns for synthetic data generation and specifies how each column should be handled during the privacy-preserving data synthesis process. |

### ColumnSchema

- Kind: structure
- Metadata for a column.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `columnName` | string | yes | length 1..128; pattern `^[a-zA-Z0-9_](([a-zA-Z0-9_ ]+-)*([a-zA-Z0-9_ ]+))?$` | The name of a column. |
| `columnTypes` | list<[ColumnType](shapes-1.md#columntype)> | yes | length 1..1 | The data type of column. |

### ColumnType

- Kind: enum

| Value | Description |
|---|---|
| `USER_ID` |  |
| `ITEM_ID` |  |
| `TIMESTAMP` |  |
| `CATEGORICAL_FEATURE` |  |
| `NUMERICAL_FEATURE` |  |

### ConfiguredAudienceModelOutputConfig

- Kind: structure
- Configuration information necessary for the configure audience model output.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `destination` | [AudienceDestination](shapes-1.md#audiencedestination) | yes |  |  |
| `roleArn` | string | yes | length 20..2048; pattern `^arn:aws[-a-z]*:iam::[0-9]{12}:role/.+$` | The ARN of the IAM role that can write the Amazon S3 bucket. |

### ConfiguredAudienceModelStatus

- Kind: enum

| Value | Description |
|---|---|
| `ACTIVE` |  |

### ConfiguredAudienceModelSummary

- Kind: structure
- Information about the configured audience model.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `createTime` | timestamp | yes |  | The time at which the configured audience model was created. |
| `updateTime` | timestamp | yes |  | The most recent time at which the configured audience model was updated. |
| `name` | string | yes | length 1..63; pattern `^(?!\s*$)[\u0020-\uD7FF\uE000-\uFFFD\uD800\uDBFF-\uDC00\uDFFF\t]*$` | The name of the configured audience model. |
| `audienceModelArn` | string | yes | length 20..2048; pattern `^arn:aws[-a-z]*:cleanrooms-ml:[-a-z0-9]+:[0-9]{12}:audience-model/[-a-zA-Z0-9_/.]+$` | The Amazon Resource Name (ARN) of the audience model that was used to create the configured audience model. |
| `outputConfig` | [ConfiguredAudienceModelOutputConfig](shapes-1.md#configuredaudiencemodeloutputconfig) | yes |  | The output configuration of the configured audience model. |
| `description` | string | no | length ..255; pattern `^[\u0020-\uD7FF\uE000-\uFFFD\uD800\uDBFF-\uDC00\uDFFF\t\r\n]*$` | The description of the configured audience model. |
| `configuredAudienceModelArn` | string | yes | length 20..2048; pattern `^arn:aws[-a-z]*:cleanrooms-ml:[-a-z0-9]+:[0-9]{12}:configured-audience-model/[-a-zA-Z0-9_/.]+$` | The Amazon Resource Name (ARN) of the configured audience model that you are interested in. |
| `status` | [ConfiguredAudienceModelStatus](shapes-1.md#configuredaudiencemodelstatus) | yes |  | The status of the configured audience model. |

### ConfiguredModelAlgorithmAssociationSummary

- Kind: structure
- Provides summary information about the configured model algorithm association.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `createTime` | timestamp | yes |  | The time at which the configured model algorithm association was created. |
| `updateTime` | timestamp | yes |  | The most recent time at which the configured model algorithm association was updated. |
| `configuredModelAlgorithmAssociationArn` | string | yes | length 20..2048; pattern `^arn:aws[-a-z]*:cleanrooms-ml:[-a-z0-9]+:[0-9]{12}:membership/[0-9a-f]{8}-[0-9a-f]{4}-[0-9a-f]{4}-[0-9a-f]{4}-[0-9a-f]{12}/configured-model-algorithm-association/[-a-zA-Z0-9_/.]+$` | The Amazon Resource Name (ARN) of the configured model algorithm association. |
| `configuredModelAlgorithmArn` | string | yes | length 20..2048; pattern `^arn:aws[-a-z]*:cleanrooms-ml:[-a-z0-9]+:[0-9]{12}:configured-model-algorithm/[-a-zA-Z0-9_/.]+$` | The Amazon Resource Name (ARN) of the configured model algorithm that is being associated. |
| `name` | string | yes | length 1..63; pattern `^(?!\s*$)[\u0020-\uD7FF\uE000-\uFFFD\uD800\uDBFF-\uDC00\uDFFF\t]*$` | The name of the configured model algorithm association. |
| `description` | string | no | length ..255; pattern `^[\u0020-\uD7FF\uE000-\uFFFD\uD800\uDBFF-\uDC00\uDFFF\t\r\n]*$` | The description of the configured model algorithm association. |
| `membershipIdentifier` | string | yes | length 36..36; pattern `^[0-9a-f]{8}-[0-9a-f]{4}-[0-9a-f]{4}-[0-9a-f]{4}-[0-9a-f]{12}$` | The membership ID of the member that created the configured model algorithm association. |
| `collaborationIdentifier` | string | yes | length 36..36; pattern `^[0-9a-f]{8}-[0-9a-f]{4}-[0-9a-f]{4}-[0-9a-f]{4}-[0-9a-f]{12}$` | The collaboration ID of the collaboration that contains the configured model algorithm association. |

### ConfiguredModelAlgorithmSummary

- Kind: structure
- Provides summary information about a configured model algorithm.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `createTime` | timestamp | yes |  | The time at which the configured model algorithm was created. |
| `updateTime` | timestamp | yes |  | The most recent time at which the configured model algorithm was updated. |
| `configuredModelAlgorithmArn` | string | yes | length 20..2048; pattern `^arn:aws[-a-z]*:cleanrooms-ml:[-a-z0-9]+:[0-9]{12}:configured-model-algorithm/[-a-zA-Z0-9_/.]+$` | The Amazon Resource Name (ARN) of the configured model algorithm. |
| `name` | string | yes | length 1..63; pattern `^(?!\s*$)[\u0020-\uD7FF\uE000-\uFFFD\uD800\uDBFF-\uDC00\uDFFF\t]*$` | The name of the configured model algorithm. |
| `description` | string | no | length ..255; pattern `^[\u0020-\uD7FF\uE000-\uFFFD\uD800\uDBFF-\uDC00\uDFFF\t\r\n]*$` | The description of the configured model algorithm. |

### ConflictException

- Kind: structure (error, client, HTTP 409)
- You can't complete this action because another resource depends on this resource.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `message` | string | yes |  |  |

### ContainerConfig

- Kind: structure
- Provides configuration information for the dockerized container where the model algorithm is stored.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `imageUri` | string | yes | length 1..255; pattern `^.*$` | The registry path of the docker image that contains the algorithm. Clean Rooms ML currently only supports the `registry/repository[:tag]` image path format. For more information about using images in Clean Rooms ML, see the [Sagemaker API reference](https://docs.aws.amazon.com/sagemaker/latest/APIReference/API_AlgorithmSpecification.html#sagemaker-Type-AlgorithmSpecification-TrainingImage). |
| `entrypoint` | list<string> | no | length 1..100 | The entrypoint script for a Docker container used to run a training job. This script takes precedence over the default train processing instructions. See How Amazon SageMaker Runs Your Training Image for additional information. For more information, see [How Sagemaker runs your training image](https://docs.aws.amazon.com/sagemaker/latest/dg/your-algorithms-training-algo-dockerfile.html). |
| `arguments` | list<string> | no | length 1..100 | The arguments for a container used to run a training job. See How Amazon SageMaker Runs Your Training Image for additional information. For more information, see [How Sagemaker runs your training image](https://docs.aws.amazon.com/sagemaker/latest/dg/your-algorithms-training-algo-dockerfile.html). |
| `metricDefinitions` | list<[MetricDefinition](shapes-1.md#metricdefinition)> | no | length 0..40 | A list of metric definition objects. Each object specifies the metric name and regular expressions used to parse algorithm logs. Amazon Web Services Clean Rooms ML publishes each metric to all members' Amazon CloudWatch using IAM role configured in PutMLConfiguration. |

### CustomEntityConfig

- Kind: structure
- The configuration for defining custom patterns to be redacted from logs and error messages. This is for the CUSTOM config under entitiesToRedact. Both CustomEntityConfig and entitiesToRedact need to be present or not present.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `customDataIdentifiers` | list<string> | yes | length 1..10 | Defines data identifiers for the custom entity configuration. Provide this only if CUSTOM redaction is configured. |

### DataPrivacyScores

- Kind: structure
- Privacy evaluation scores that measure the privacy characteristics of the generated synthetic data, including assessments of potential privacy risks such as membership inference attacks.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `membershipInferenceAttackScores` | list<[MembershipInferenceAttackScore](shapes-1.md#membershipinferenceattackscore)> | yes | length 1..1 | Scores that evaluate the vulnerability of the synthetic data to membership inference attacks, which attempt to determine whether a specific individual was a member of the original dataset. |

### DataSource

- Kind: structure
- Defines information about the Glue data source that contains the training data.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `glueDataSource` | [GlueDataSource](shapes-1.md#gluedatasource) | yes |  | A GlueDataSource object that defines the catalog ID, database name, and table name for the training data. |

### Dataset

- Kind: structure
- Defines where the training dataset is located, what type of data it contains, and how to access the data.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `type` | [DatasetType](shapes-1.md#datasettype) | yes |  | What type of information is found in the dataset. |
| `inputConfig` | [DatasetInputConfig](shapes-1.md#datasetinputconfig) | yes |  | A DatasetInputConfig object that defines the data source and schema mapping. |

### DatasetInputConfig

- Kind: structure
- Defines the Glue data source and schema mapping information.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `schema` | list<[ColumnSchema](shapes-1.md#columnschema)> | yes | length 1..100 | The schema information for the training data. |
| `dataSource` | [DataSource](shapes-1.md#datasource) | yes |  | A DataSource object that specifies the Glue data source for the training data. |

### DatasetType

- Kind: enum

| Value | Description |
|---|---|
| `INTERACTIONS` |  |

### Destination

- Kind: structure
- The Amazon S3 location where the exported model artifacts are stored.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `s3Destination` | [S3ConfigMap](shapes-1.md#s3configmap) | yes |  |  |

### EntityType

- Kind: enum

| Value | Description |
|---|---|
| `ALL_PERSONALLY_IDENTIFIABLE_INFORMATION` |  |
| `NUMBERS` |  |
| `CUSTOM` |  |

### GlueDataSource

- Kind: structure
- Defines the Glue data source that contains the training data.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `tableName` | string | yes | length 1..128; pattern `^[a-zA-Z0-9_](([a-zA-Z0-9_ ]+-)*([a-zA-Z0-9_ ]+))?$` | The Glue table that contains the training data. |
| `databaseName` | string | yes | length 1..128; pattern `^[a-zA-Z0-9_](([a-zA-Z0-9_]+-)*([a-zA-Z0-9_]+))?$` | The Glue database that contains the training data. |
| `catalogId` | string | no | length 12..12; pattern `^[0-9]{12}$` | The Glue catalog that contains the training data. |

### IncrementalTrainingDataChannel

- Kind: structure
- Defines an incremental training data channel that references a previously trained model. Incremental training allows you to update an existing trained model with new data, building upon the knowledge from a base model rather than training from scratch. This can significantly reduce training time and computational costs while improving model performance with additional data.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `trainedModelArn` | string | yes | length 20..2048; pattern `^arn:aws[-a-z]*:cleanrooms-ml:[-a-z0-9]+:[0-9]{12}:membership/[0-9a-f]{8}-[0-9a-f]{4}-[0-9a-f]{4}-[0-9a-f]{4}-[0-9a-f]{12}/trained-model/[-a-zA-Z0-9_/.]+$` | The Amazon Resource Name (ARN) of the base trained model to use for incremental training. This model serves as the starting point for the incremental training process. |
| `versionIdentifier` | string | no | length 36..36; pattern `^[0-9a-f]{8}-[0-9a-f]{4}-[0-9a-f]{4}-[0-9a-f]{4}-[0-9a-f]{12}$` | The version identifier of the base trained model to use for incremental training. If not specified, the latest version of the trained model is used. |
| `channelName` | string | yes | length 1..64; pattern `^[A-Za-z0-9\.\-_]+$` | The name of the incremental training data channel. This name is used to identify the channel during the training process and must be unique within the training job. |

### IncrementalTrainingDataChannelOutput

- Kind: structure
- Contains information about an incremental training data channel that was used to create a trained model. This structure provides details about the base model and channel configuration used during incremental training.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `channelName` | string | yes | length 1..64; pattern `^[A-Za-z0-9\.\-_]+$` | The name of the incremental training data channel that was used. |
| `versionIdentifier` | string | no | length 36..36; pattern `^[0-9a-f]{8}-[0-9a-f]{4}-[0-9a-f]{4}-[0-9a-f]{4}-[0-9a-f]{12}$` | The version identifier of the trained model that was used for incremental training. |
| `modelName` | string | yes | length 1..63; pattern `^(?!\s*$)[\u0020-\uD7FF\uE000-\uFFFD\uD800\uDBFF-\uDC00\uDFFF\t]*$` | The name of the base trained model that was used for incremental training. |

### InferenceContainerConfig

- Kind: structure
- Provides configuration information for the inference container.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `imageUri` | string | yes | length 1..255; pattern `^.*$` | The registry path of the docker image that contains the inference algorithm. Clean Rooms ML currently only supports the `registry/repository[:tag]` image path format. For more information about using images in Clean Rooms ML, see the [Sagemaker API reference](https://docs.aws.amazon.com/sagemaker/latest/APIReference/API_AlgorithmSpecification.html#sagemaker-Type-AlgorithmSpecification-TrainingImage). |

### InferenceContainerExecutionParameters

- Kind: structure
- Provides execution parameters for the inference container.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `maxPayloadInMB` | integer | no | range 1..100 | The maximum size of the inference container payload, specified in MB. |

### InferenceInstanceType

- Kind: enum

| Value | Description |
|---|---|
| `ml.r7i.48xlarge` |  |
| `ml.r6i.16xlarge` |  |
| `ml.m6i.xlarge` |  |
| `ml.m5.4xlarge` |  |
| `ml.p2.xlarge` |  |
| `ml.m4.16xlarge` |  |
| `ml.r7i.16xlarge` |  |
| `ml.m7i.xlarge` |  |
| `ml.m6i.12xlarge` |  |
| `ml.r7i.8xlarge` |  |
| `ml.r7i.large` |  |
| `ml.m7i.12xlarge` |  |
| `ml.m6i.24xlarge` |  |
| `ml.m7i.24xlarge` |  |
| `ml.r6i.8xlarge` |  |
| `ml.r6i.large` |  |
| `ml.g5.2xlarge` |  |
| `ml.m5.large` |  |
| `ml.m7i.48xlarge` |  |
| `ml.m6i.16xlarge` |  |
| `ml.p2.16xlarge` |  |
| `ml.g5.4xlarge` |  |
| `ml.m7i.16xlarge` |  |
| `ml.c4.2xlarge` |  |
| `ml.c5.2xlarge` |  |
| `ml.c6i.32xlarge` |  |
| `ml.c4.4xlarge` |  |
| `ml.g5.8xlarge` |  |
| `ml.c6i.xlarge` |  |
| `ml.c5.4xlarge` |  |
| `ml.g4dn.xlarge` |  |
| `ml.c7i.xlarge` |  |
| `ml.c6i.12xlarge` |  |
| `ml.g4dn.12xlarge` |  |
| `ml.c7i.12xlarge` |  |
| `ml.c6i.24xlarge` |  |
| `ml.g4dn.2xlarge` |  |
| `ml.c7i.24xlarge` |  |
| `ml.c7i.2xlarge` |  |
| `ml.c4.8xlarge` |  |
| `ml.c6i.2xlarge` |  |
| `ml.g4dn.4xlarge` |  |
| `ml.c7i.48xlarge` |  |
| `ml.c7i.4xlarge` |  |
| `ml.c6i.16xlarge` |  |
| `ml.c5.9xlarge` |  |
| `ml.g4dn.16xlarge` |  |
| `ml.c7i.16xlarge` |  |
| `ml.c6i.4xlarge` |  |
| `ml.c5.xlarge` |  |
| `ml.c4.xlarge` |  |
| `ml.g4dn.8xlarge` |  |
| `ml.c7i.8xlarge` |  |
| `ml.c7i.large` |  |
| `ml.g5.xlarge` |  |
| `ml.c6i.8xlarge` |  |
| `ml.c6i.large` |  |
| `ml.g5.12xlarge` |  |
| `ml.g5.24xlarge` |  |
| `ml.m7i.2xlarge` |  |
| `ml.c5.18xlarge` |  |
| `ml.g5.48xlarge` |  |
| `ml.m6i.2xlarge` |  |
| `ml.g5.16xlarge` |  |
| `ml.m7i.4xlarge` |  |
| `ml.r6i.32xlarge` |  |
| `ml.m6i.4xlarge` |  |
| `ml.m5.xlarge` |  |
| `ml.m4.10xlarge` |  |
| `ml.r6i.xlarge` |  |
| `ml.m5.12xlarge` |  |
| `ml.m4.xlarge` |  |
| `ml.r7i.2xlarge` |  |
| `ml.r7i.xlarge` |  |
| `ml.r6i.12xlarge` |  |
| `ml.m5.24xlarge` |  |
| `ml.r7i.12xlarge` |  |
| `ml.m7i.8xlarge` |  |
| `ml.m7i.large` |  |
| `ml.r6i.24xlarge` |  |
| `ml.r6i.2xlarge` |  |
| `ml.m4.2xlarge` |  |
| `ml.r7i.24xlarge` |  |
| `ml.r7i.4xlarge` |  |
| `ml.m6i.8xlarge` |  |
| `ml.m6i.large` |  |
| `ml.m5.2xlarge` |  |
| `ml.p2.8xlarge` |  |
| `ml.r6i.4xlarge` |  |
| `ml.m6i.32xlarge` |  |
| `ml.m4.4xlarge` |  |
| `ml.p3.16xlarge` |  |
| `ml.p3.2xlarge` |  |
| `ml.p3.8xlarge` |  |

### InferenceOutputConfiguration

- Kind: structure
- Configuration information about how the inference output is stored.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `accept` | string | no | length ..256; pattern `^.*$`; model default `"application/json"` | The MIME type used to specify the output data. |
| `members` | list<[InferenceReceiverMember](shapes-1.md#inferencereceivermember)> | yes | length 1..1 | Defines the members that can receive inference output. |

### InferenceReceiverMember

- Kind: structure
- Defines who will receive inference results.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `accountId` | string | yes | length 12..12; pattern `^[0-9]{12}$` | The account ID of the member that can receive inference results. |

### InferenceResourceConfig

- Kind: structure
- Defines the resources used to perform model inference.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `instanceType` | [InferenceInstanceType](shapes-1.md#inferenceinstancetype) | yes |  | The type of instance that is used to perform model inference. |
| `instanceCount` | integer | no | range 1..10; model default `1` | The number of instances to use. |

### InstanceType

- Kind: enum

| Value | Description |
|---|---|
| `ml.m4.xlarge` |  |
| `ml.m4.2xlarge` |  |
| `ml.m4.4xlarge` |  |
| `ml.m4.10xlarge` |  |
| `ml.m4.16xlarge` |  |
| `ml.g4dn.xlarge` |  |
| `ml.g4dn.2xlarge` |  |
| `ml.g4dn.4xlarge` |  |
| `ml.g4dn.8xlarge` |  |
| `ml.g4dn.12xlarge` |  |
| `ml.g4dn.16xlarge` |  |
| `ml.m5.large` |  |
| `ml.m5.xlarge` |  |
| `ml.m5.2xlarge` |  |
| `ml.m5.4xlarge` |  |
| `ml.m5.12xlarge` |  |
| `ml.m5.24xlarge` |  |
| `ml.c4.xlarge` |  |
| `ml.c4.2xlarge` |  |
| `ml.c4.4xlarge` |  |
| `ml.c4.8xlarge` |  |
| `ml.p2.xlarge` |  |
| `ml.p2.8xlarge` |  |
| `ml.p2.16xlarge` |  |
| `ml.p4d.24xlarge` |  |
| `ml.p4de.24xlarge` |  |
| `ml.p5.48xlarge` |  |
| `ml.c5.xlarge` |  |
| `ml.c5.2xlarge` |  |
| `ml.c5.4xlarge` |  |
| `ml.c5.9xlarge` |  |
| `ml.c5.18xlarge` |  |
| `ml.c5n.xlarge` |  |
| `ml.c5n.2xlarge` |  |
| `ml.c5n.4xlarge` |  |
| `ml.c5n.9xlarge` |  |
| `ml.c5n.18xlarge` |  |
| `ml.g5.xlarge` |  |
| `ml.g5.2xlarge` |  |
| `ml.g5.4xlarge` |  |
| `ml.g5.8xlarge` |  |
| `ml.g5.16xlarge` |  |
| `ml.g5.12xlarge` |  |
| `ml.g5.24xlarge` |  |
| `ml.g5.48xlarge` |  |
| `ml.trn1.2xlarge` |  |
| `ml.trn1.32xlarge` |  |
| `ml.trn1n.32xlarge` |  |
| `ml.m6i.large` |  |
| `ml.m6i.xlarge` |  |
| `ml.m6i.2xlarge` |  |
| `ml.m6i.4xlarge` |  |
| `ml.m6i.8xlarge` |  |
| `ml.m6i.12xlarge` |  |
| `ml.m6i.16xlarge` |  |
| `ml.m6i.24xlarge` |  |
| `ml.m6i.32xlarge` |  |
| `ml.c6i.xlarge` |  |
| `ml.c6i.2xlarge` |  |
| `ml.c6i.8xlarge` |  |
| `ml.c6i.4xlarge` |  |
| `ml.c6i.12xlarge` |  |
| `ml.c6i.16xlarge` |  |
| `ml.c6i.24xlarge` |  |
| `ml.c6i.32xlarge` |  |
| `ml.r5d.large` |  |
| `ml.r5d.xlarge` |  |
| `ml.r5d.2xlarge` |  |
| `ml.r5d.4xlarge` |  |
| `ml.r5d.8xlarge` |  |
| `ml.r5d.12xlarge` |  |
| `ml.r5d.16xlarge` |  |
| `ml.r5d.24xlarge` |  |
| `ml.t3.medium` |  |
| `ml.t3.large` |  |
| `ml.t3.xlarge` |  |
| `ml.t3.2xlarge` |  |
| `ml.r5.large` |  |
| `ml.r5.xlarge` |  |
| `ml.r5.2xlarge` |  |
| `ml.r5.4xlarge` |  |
| `ml.r5.8xlarge` |  |
| `ml.r5.12xlarge` |  |
| `ml.r5.16xlarge` |  |
| `ml.r5.24xlarge` |  |
| `ml.c7i.large` |  |
| `ml.c7i.xlarge` |  |
| `ml.c7i.2xlarge` |  |
| `ml.c7i.4xlarge` |  |
| `ml.c7i.8xlarge` |  |
| `ml.c7i.12xlarge` |  |
| `ml.c7i.16xlarge` |  |
| `ml.c7i.24xlarge` |  |
| `ml.c7i.48xlarge` |  |
| `ml.m7i.large` |  |
| `ml.m7i.xlarge` |  |
| `ml.m7i.2xlarge` |  |
| `ml.m7i.4xlarge` |  |
| `ml.m7i.8xlarge` |  |
| `ml.m7i.12xlarge` |  |
| `ml.m7i.16xlarge` |  |
| `ml.m7i.24xlarge` |  |
| `ml.m7i.48xlarge` |  |
| `ml.r7i.large` |  |
| `ml.r7i.xlarge` |  |
| `ml.r7i.2xlarge` |  |
| `ml.r7i.4xlarge` |  |
| `ml.r7i.8xlarge` |  |
| `ml.r7i.12xlarge` |  |
| `ml.r7i.16xlarge` |  |
| `ml.r7i.24xlarge` |  |
| `ml.r7i.48xlarge` |  |
| `ml.g6.xlarge` |  |
| `ml.g6.2xlarge` |  |
| `ml.g6.4xlarge` |  |
| `ml.g6.8xlarge` |  |
| `ml.g6.12xlarge` |  |
| `ml.g6.16xlarge` |  |
| `ml.g6.24xlarge` |  |
| `ml.g6.48xlarge` |  |
| `ml.g6e.xlarge` |  |
| `ml.g6e.2xlarge` |  |
| `ml.g6e.4xlarge` |  |
| `ml.g6e.8xlarge` |  |
| `ml.g6e.12xlarge` |  |
| `ml.g6e.16xlarge` |  |
| `ml.g6e.24xlarge` |  |
| `ml.g6e.48xlarge` |  |
| `ml.p5en.48xlarge` |  |
| `ml.p3.2xlarge` |  |
| `ml.p3.8xlarge` |  |
| `ml.p3.16xlarge` |  |
| `ml.p3dn.24xlarge` |  |

### InternalServiceException

- Kind: structure (error, server, HTTP 500)
- An internal service error occurred. Retry your request. If the problem persists, contact AWS Support.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `message` | string | yes |  |  |

### LogRedactionConfiguration

- Kind: structure
- The configuration for log redaction.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `entitiesToRedact` | list<[EntityType](shapes-1.md#entitytype)> | yes | length 1.. | Specifies the entities to be redacted from logs. Entities to redact are "ALL_PERSONALLY_IDENTIFIABLE_INFORMATION", "NUMBERS","CUSTOM". If CUSTOM is supplied or configured, custom patterns (customDataIdentifiers) should be provided, and the patterns will be redacted in logs or error messages. |
| `customEntityConfig` | [CustomEntityConfig](shapes-1.md#customentityconfig) | no |  | Specifies the configuration for custom entities in the context of log redaction. |

### LogType

- Kind: enum

| Value | Description |
|---|---|
| `ALL` |  |
| `ERROR_SUMMARY` |  |

### LogsConfigurationPolicy

- Kind: structure
- Provides the information necessary for a user to access the logs.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `allowedAccountIds` | list<string> | yes | length 1..5 | A list of account IDs that are allowed to access the logs. |
| `filterPattern` | string | no | length 0..1024 | A regular expression pattern that is used to parse the logs and return information that matches the pattern. |
| `logType` | [LogType](shapes-1.md#logtype) | no | model default `"ALL"` | Specifies the type of log this policy applies to. The currently supported policies are ALL or ERROR_SUMMARY. |
| `logRedactionConfiguration` | [LogRedactionConfiguration](shapes-1.md#logredactionconfiguration) | no |  | Specifies the log redaction configuration for this policy. |

### LogsStatus

- Kind: enum

| Value | Description |
|---|---|
| `PUBLISH_SUCCEEDED` |  |
| `PUBLISH_FAILED` |  |

### MLInputChannelStatus

- Kind: enum

| Value | Description |
|---|---|
| `CREATE_PENDING` |  |
| `CREATE_IN_PROGRESS` |  |
| `CREATE_FAILED` |  |
| `ACTIVE` |  |
| `DELETE_PENDING` |  |
| `DELETE_IN_PROGRESS` |  |
| `DELETE_FAILED` |  |
| `INACTIVE` |  |

### MLInputChannelSummary

- Kind: structure
- Provides summary information about the ML input channel.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `createTime` | timestamp | yes |  | The time at which the ML input channel was created. |
| `updateTime` | timestamp | yes |  | The most recent time at which the ML input channel was updated. |
| `membershipIdentifier` | string | yes | length 36..36; pattern `^[0-9a-f]{8}-[0-9a-f]{4}-[0-9a-f]{4}-[0-9a-f]{4}-[0-9a-f]{12}$` | The membership ID of the membership that contains the ML input channel. |
| `collaborationIdentifier` | string | yes | length 36..36; pattern `^[0-9a-f]{8}-[0-9a-f]{4}-[0-9a-f]{4}-[0-9a-f]{4}-[0-9a-f]{12}$` | The collaboration ID of the collaboration that contains the ML input channel. |
| `name` | string | yes | length 1..63; pattern `^(?!\s*$)[\u0020-\uD7FF\uE000-\uFFFD\uD800\uDBFF-\uDC00\uDFFF\t]*$` | The name of the ML input channel. |
| `configuredModelAlgorithmAssociations` | list<string> | yes | length 1..1 | The associated configured model algorithms used to create the ML input channel. |
| `protectedQueryIdentifier` | string | no | length 36..36; pattern `^[0-9a-f]{8}-[0-9a-f]{4}-[0-9a-f]{4}-[0-9a-f]{4}-[0-9a-f]{12}$` | The ID of the protected query that was used to create the ML input channel. |
| `mlInputChannelArn` | string | yes | length 20..2048; pattern `^arn:aws[-a-z]*:cleanrooms-ml:[-a-z0-9]+:[0-9]{12}:membership/[0-9a-f]{8}-[0-9a-f]{4}-[0-9a-f]{4}-[0-9a-f]{4}-[0-9a-f]{12}/ml-input-channel/[-a-zA-Z0-9_/.]+$` | The Amazon Resource Name (ARN) of the ML input channel. |
| `status` | [MLInputChannelStatus](shapes-1.md#mlinputchannelstatus) | yes |  | The status of the ML input channel. |
| `description` | string | no | length ..255; pattern `^[\u0020-\uD7FF\uE000-\uFFFD\uD800\uDBFF-\uDC00\uDFFF\t\r\n]*$` | The description of the ML input channel. |
| `payerConfiguration` | [PayerConfiguration](shapes-1.md#payerconfiguration) | no |  | The payer configuration for the ML input channel. |

### MLOutputConfiguration

- Kind: structure
- Configuration information about how the exported model artifacts are stored.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `destination` | [Destination](shapes-1.md#destination) | no |  | The Amazon S3 location where exported model artifacts are stored. |
| `roleArn` | string | yes | length 20..2048; pattern `^arn:aws[-a-z]*:iam::[0-9]{12}:role/.+$` | The Amazon Resource Name (ARN) of the service access role that is used to store the model artifacts. |

### MLSyntheticDataParameters

- Kind: structure
- Parameters that control the generation of synthetic data for custom model training, including privacy settings and column classification details.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `epsilon` | double | yes | range 0.0001..10 | The epsilon value for differential privacy, which controls the privacy-utility tradeoff in synthetic data generation. Lower values provide stronger privacy guarantees but may reduce data utility. |
| `maxMembershipInferenceAttackScore` | double | yes | range 0.5..1 | The maximum acceptable score for membership inference attack vulnerability. Synthetic data generation fails if the score for the resulting data exceeds this threshold. |
| `columnClassification` | [ColumnClassificationDetails](shapes-1.md#columnclassificationdetails) | no |  | Classification details for data columns that specify how each column should be treated during synthetic data generation. |

### MembershipInferenceAttackScore

- Kind: structure
- A score that measures the vulnerability of synthetic data to membership inference attacks and provides both the numerical score and the version of the attack methodology used for evaluation.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `attackVersion` | [MembershipInferenceAttackVersion](shapes-1.md#membershipinferenceattackversion) | yes |  | The version of the membership inference attack, which consists of the attack type and its version number, used to generate this privacy score. |
| `score` | double | yes | range 0.0..1.0 | The numerical score representing the vulnerability to membership inference attacks. |

### MembershipInferenceAttackVersion

- Kind: enum

| Value | Description |
|---|---|
| `DISTANCE_TO_CLOSEST_RECORD_V1` |  |

### MetricDefinition

- Kind: structure
- Information about the model metric that is reported for a trained model.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `name` | string | yes | length 1..255; pattern `^.+$` | The name of the model metric. |
| `regex` | string | yes | length 1..500; pattern `^.+$` | The regular expression statement that defines how the model metric is reported. |

### MetricsConfigurationPolicy

- Kind: structure
- Provides the configuration policy for metrics generation.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `noiseLevel` | [NoiseLevelType](shapes-1.md#noiseleveltype) | yes |  | The noise level for the generated metrics. |

### MetricsStatus

- Kind: enum

| Value | Description |
|---|---|
| `PUBLISH_SUCCEEDED` |  |
| `PUBLISH_FAILED` |  |

### ModelInferenceDataSource

- Kind: structure
- Defines information about the data source used for model inference.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `mlInputChannelArn` | string | yes | length 20..2048; pattern `^arn:aws[-a-z]*:cleanrooms-ml:[-a-z0-9]+:[0-9]{12}:membership/[0-9a-f]{8}-[0-9a-f]{4}-[0-9a-f]{4}-[0-9a-f]{4}-[0-9a-f]{12}/ml-input-channel/[-a-zA-Z0-9_/.]+$` | The Amazon Resource Name (ARN) of the ML input channel for this model inference data source. |

### ModelTrainingDataChannel

- Kind: structure
- Information about the model training data channel. A training data channel is a named data source that the training algorithms can consume.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `mlInputChannelArn` | string | yes | length 20..2048; pattern `^arn:aws[-a-z]*:cleanrooms-ml:[-a-z0-9]+:[0-9]{12}:membership/[0-9a-f]{8}-[0-9a-f]{4}-[0-9a-f]{4}-[0-9a-f]{4}-[0-9a-f]{12}/ml-input-channel/[-a-zA-Z0-9_/.]+$` | The Amazon Resource Name (ARN) of the ML input channel for this model training data channel. |
| `channelName` | string | yes | length 1..64; pattern `^[A-Za-z0-9\.\-_]+$` | The name of the training data channel. |
| `s3DataDistributionType` | [S3DataDistributionType](shapes-1.md#s3datadistributiontype) | no | model default `"FullyReplicated"` | Specifies how the training data stored in Amazon S3 should be distributed to training instances. This parameter controls the data distribution strategy for the training job:<br>- `FullyReplicated` - The entire dataset is replicated on each training instance. This is suitable for smaller datasets and algorithms that require access to the complete dataset.<br>- `ShardedByS3Key` - The dataset is distributed across training instances based on Amazon S3 key names. This is suitable for larger datasets and distributed training scenarios where each instance processes a subset of the data. |

### NoiseLevelType

- Kind: enum

| Value | Description |
|---|---|
| `HIGH` |  |
| `MEDIUM` |  |
| `LOW` |  |
| `NONE` |  |

### PayerConfiguration

- Kind: structure
- Specifies which member accounts are responsible for paying for compute and synthetic data generation costs in a Clean Rooms ML collaboration.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `computePayerAccountId` | string | no | length 12..12; pattern `^[0-9]{12}$` | The account ID of the member that is responsible for paying compute costs. |
| `syntheticDataPayerAccountId` | string | no | length 12..12; pattern `^[0-9]{12}$` | The account ID of the member that is responsible for paying synthetic data generation costs. |

### PolicyExistenceCondition

- Kind: enum

| Value | Description |
|---|---|
| `POLICY_MUST_EXIST` |  |
| `POLICY_MUST_NOT_EXIST` |  |

### PrivacyBudgets

- Kind: union
- The privacy budget information that controls access to Clean Rooms ML input channels.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `accessBudgets` | list<[AccessBudget](shapes-1.md#accessbudget)> | no | length 1..100 | A list of access budgets that apply to resources associated with this Clean Rooms ML input channel. |

### PrivacyConfiguration

- Kind: structure
- Information about the privacy configuration for a configured model algorithm association.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `policies` | [PrivacyConfigurationPolicies](shapes-1.md#privacyconfigurationpolicies) | yes |  | The privacy configuration policies for a configured model algorithm association. |

### PrivacyConfigurationPolicies

- Kind: structure
- Information about the privacy configuration policies for a configured model algorithm association.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `trainedModels` | [TrainedModelsConfigurationPolicy](shapes-1.md#trainedmodelsconfigurationpolicy) | no |  | Specifies who will receive the trained models. |
| `trainedModelExports` | [TrainedModelExportsConfigurationPolicy](shapes-1.md#trainedmodelexportsconfigurationpolicy) | no |  | Specifies who will receive the trained model export. |
| `trainedModelInferenceJobs` | [TrainedModelInferenceJobsConfigurationPolicy](shapes-1.md#trainedmodelinferencejobsconfigurationpolicy) | no |  | Specifies who will receive the trained model inference jobs. |

### ProtectedQuerySQLParameters

- Kind: structure
- The parameters for the SQL type Protected Query.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `queryString` | string | no | length ..500000 | The query string to be submitted. |
| `analysisTemplateArn` | string | no | length 0..200; pattern `^arn:aws[-a-z]*:cleanrooms:[\w]{2}-[\w]{4,9}-[\d]:[\d]{12}:membership/[\d\w-]+/analysistemplate/[\d\w-]+$` | The Amazon Resource Name (ARN) associated with the analysis template within a collaboration. |
| `parameters` | map<string, string> | no | sensitive | The protected query SQL parameters. |

### RelevanceMetric

- Kind: structure
- The relevance score of a generated audience.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `audienceSize` | [AudienceSize](shapes-1.md#audiencesize) | yes |  |  |
| `score` | double | no | range 0.0..10.0 | The relevance score of the generated audience. |

### ResourceConfig

- Kind: structure
- Information about the EC2 resources that are used to train the model.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `instanceCount` | integer | no | range 1..5; model default `1` | The number of resources that are used to train the model. |
| `instanceType` | [InstanceType](shapes-1.md#instancetype) | yes |  | The instance type that is used to train the model. |
| `volumeSizeInGB` | integer | yes | range 1..8192 | The volume size of the instance that is used to train the model. Please see [EC2 volume limit](https://docs.aws.amazon.com/AWSEC2/latest/UserGuide/instance-store-volumes.html) for volume size limitations on different instance types. |

### ResourceNotFoundException

- Kind: structure (error, client, HTTP 404)
- The resource you are requesting does not exist.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `message` | string | yes |  |  |

### ResultFormat

- Kind: enum
- File format of the returned data.

| Value | Description |
|---|---|
| `CSV` |  |
| `PARQUET` |  |

### S3ConfigMap

- Kind: structure
- Provides information about an Amazon S3 bucket and path.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `s3Uri` | string | yes | length 1..1285; pattern `^s3://.+$` | The Amazon S3 location URI. |

### S3DataDistributionType

- Kind: enum

| Value | Description |
|---|---|
| `FullyReplicated` |  |
| `ShardedByS3Key` |  |

### ServiceQuotaExceededException

- Kind: structure (error, client, HTTP 402)
- You have exceeded your service quota.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `message` | string | yes |  |  |
| `quotaName` | string | no |  | The name of the service quota limit that was exceeded |
| `quotaValue` | double | no | range 0..100000 | The current limit on the service quota that was exceeded |

### SharedAudienceMetrics

- Kind: enum

| Value | Description |
|---|---|
| `ALL` |  |
| `NONE` |  |

### StatusDetails

- Kind: structure
- Details about the status of a resource.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `statusCode` | string | no |  | The status code that was returned. The status code is intended for programmatic error handling. Clean Rooms ML will not change the status code for existing error conditions. |
| `message` | string | no |  | The error message that was returned. The message is intended for human consumption and can change at any time. Use the `statusCode` for programmatic error handling. |

### StoppingCondition

- Kind: structure
- The criteria used to stop model training.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `maxRuntimeInSeconds` | integer | no | range 1..2419200; model default `86400` | The maximum amount of time, in seconds, that model training can run before it is terminated. |

### SyntheticDataColumnProperties

- Kind: structure
- Properties that define how a specific data column should be handled during synthetic data generation, including its name, type, and role in predictive modeling.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `columnName` | string | yes | length ..128; pattern `^[a-z0-9_](([a-z0-9_]+-)*([a-z0-9_]+))?$` | The name of the data column as it appears in the dataset. |
| `columnType` | [SyntheticDataColumnType](shapes-1.md#syntheticdatacolumntype) | yes |  | The data type of the column, which determines how the synthetic data generation algorithm processes and synthesizes values for this column. |
| `isPredictiveValue` | boolean | yes |  | Indicates if this column contains predictive values that should be treated as target variables in machine learning models. This affects how the synthetic data generation preserves statistical relationships. |

### SyntheticDataColumnType

- Kind: enum

| Value | Description |
|---|---|
| `CATEGORICAL` |  |
| `NUMERICAL` |  |

### SyntheticDataConfiguration

- Kind: structure
- Configuration settings for synthetic data generation, including the parameters that control data synthesis and the evaluation scores that measure the quality and privacy characteristics of the generated synthetic data.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `syntheticDataParameters` | [MLSyntheticDataParameters](shapes-1.md#mlsyntheticdataparameters) | yes |  | The parameters that control how synthetic data is generated, including privacy settings, column classifications, and other configuration options that affect the data synthesis process. |
| `syntheticDataEvaluationScores` | [SyntheticDataEvaluationScores](shapes-1.md#syntheticdataevaluationscores) | no |  | Evaluation scores that assess the quality and privacy characteristics of the generated synthetic data, providing metrics on data utility and privacy preservation. |

### SyntheticDataEvaluationScores

- Kind: structure
- Comprehensive evaluation metrics for synthetic data that assess both the utility of the generated data for machine learning tasks and its privacy preservation characteristics.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `dataPrivacyScores` | [DataPrivacyScores](shapes-1.md#dataprivacyscores) | yes |  | Privacy-specific evaluation scores that measure how well the synthetic data protects individual privacy, including assessments of potential privacy risks such as membership inference attacks. |

### TagOnCreatePolicy

- Kind: enum

| Value | Description |
|---|---|
| `FROM_PARENT_RESOURCE` |  |
| `NONE` |  |

### ThrottlingException

- Kind: structure (error, client, HTTP 429)
- The request was denied due to request throttling.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `message` | string | yes |  |  |

### TrainedModelArtifactMaxSize

- Kind: structure
- Specifies the maximum size limit for trained model artifacts. This configuration helps control storage costs and ensures that trained models don't exceed specified size constraints. The size limit applies to the total size of all artifacts produced by the training job.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `unit` | [TrainedModelArtifactMaxSizeUnitType](shapes-1.md#trainedmodelartifactmaxsizeunittype) | yes |  | The unit of measurement for the maximum artifact size. Valid values include common storage units such as bytes, kilobytes, megabytes, gigabytes, and terabytes. |
| `value` | double | yes | range 0.01..100.0 | The numerical value for the maximum artifact size limit. This value is interpreted according to the specified unit. |

### TrainedModelArtifactMaxSizeUnitType

- Kind: enum

| Value | Description |
|---|---|
| `GB` |  |

### TrainedModelExportFileType

- Kind: enum

| Value | Description |
|---|---|
| `MODEL` |  |
| `OUTPUT` |  |

### TrainedModelExportJobStatus

- Kind: enum

| Value | Description |
|---|---|
| `CREATE_PENDING` |  |
| `CREATE_IN_PROGRESS` |  |
| `CREATE_FAILED` |  |
| `ACTIVE` |  |

### TrainedModelExportOutputConfiguration

- Kind: structure
- Information about the output of the trained model export job.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `members` | list<[TrainedModelExportReceiverMember](shapes-1.md#trainedmodelexportreceivermember)> | yes | length 1..1 | The members that will received the exported trained model output. |

### TrainedModelExportReceiverMember

- Kind: structure
- Provides information about the member who will receive trained model exports.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `accountId` | string | yes | length 12..12; pattern `^[0-9]{12}$` | The account ID of the member who will receive trained model exports. |

### TrainedModelExportsConfigurationPolicy

- Kind: structure
- Information about how the trained model exports are configured.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `maxSize` | [TrainedModelExportsMaxSize](shapes-1.md#trainedmodelexportsmaxsize) | yes |  | The maximum size of the data that can be exported. |
| `filesToExport` | list<[TrainedModelExportFileType](shapes-1.md#trainedmodelexportfiletype)> | yes | length 1..2 | The files that are exported during the trained model export job. |

### TrainedModelExportsMaxSize

- Kind: structure
- The maximum size of the trained model metrics that can be exported. If the trained model metrics dataset is larger than this value, it will not be exported.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `unit` | [TrainedModelExportsMaxSizeUnitType](shapes-1.md#trainedmodelexportsmaxsizeunittype) | yes |  | The unit of measurement for the data size. |
| `value` | double | yes | range 0.01..50.0 | The maximum size of the dataset to export. |

### TrainedModelExportsMaxSizeUnitType

- Kind: enum

| Value | Description |
|---|---|
| `GB` |  |

### TrainedModelInferenceJobStatus

- Kind: enum

| Value | Description |
|---|---|
| `CREATE_PENDING` |  |
| `CREATE_IN_PROGRESS` |  |
| `CREATE_FAILED` |  |
| `ACTIVE` |  |
| `CANCEL_PENDING` |  |
| `CANCEL_IN_PROGRESS` |  |
| `CANCEL_FAILED` |  |
| `INACTIVE` |  |

### TrainedModelInferenceJobSummary

- Kind: structure
- Provides information about the trained model inference job.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `trainedModelInferenceJobArn` | string | yes | length 20..2048; pattern `^arn:aws[-a-z]*:cleanrooms-ml:[-a-z0-9]+:[0-9]{12}:membership/[0-9a-f]{8}-[0-9a-f]{4}-[0-9a-f]{4}-[0-9a-f]{4}-[0-9a-f]{12}/trained-model-inference-job/[-a-zA-Z0-9_/.]+$` | The Amazon Resource Name (ARN) of the trained model inference job. |
| `configuredModelAlgorithmAssociationArn` | string | no | length 20..2048; pattern `^arn:aws[-a-z]*:cleanrooms-ml:[-a-z0-9]+:[0-9]{12}:membership/[0-9a-f]{8}-[0-9a-f]{4}-[0-9a-f]{4}-[0-9a-f]{4}-[0-9a-f]{12}/configured-model-algorithm-association/[-a-zA-Z0-9_/.]+$` | The Amazon Resource Name (ARN) of the configured model algorithm association that is used for the trained model inference job. |
| `membershipIdentifier` | string | yes | length 36..36; pattern `^[0-9a-f]{8}-[0-9a-f]{4}-[0-9a-f]{4}-[0-9a-f]{4}-[0-9a-f]{12}$` | The membership ID of the membership that contains the trained model inference job. |
| `trainedModelArn` | string | yes | length 20..2048; pattern `^arn:aws[-a-z]*:cleanrooms-ml:[-a-z0-9]+:[0-9]{12}:membership/[0-9a-f]{8}-[0-9a-f]{4}-[0-9a-f]{4}-[0-9a-f]{4}-[0-9a-f]{12}/trained-model/[-a-zA-Z0-9_/.]+$` | The Amazon Resource Name (ARN) of the trained model that is used for the trained model inference job. |
| `trainedModelVersionIdentifier` | string | no | length 36..36; pattern `^[0-9a-f]{8}-[0-9a-f]{4}-[0-9a-f]{4}-[0-9a-f]{4}-[0-9a-f]{12}$` | The version identifier of the trained model that was used for inference in this job. |
| `collaborationIdentifier` | string | yes | length 36..36; pattern `^[0-9a-f]{8}-[0-9a-f]{4}-[0-9a-f]{4}-[0-9a-f]{4}-[0-9a-f]{12}$` | The collaboration ID of the collaboration that contains the trained model inference job. |
| `status` | [TrainedModelInferenceJobStatus](shapes-1.md#trainedmodelinferencejobstatus) | yes |  | The status of the trained model inference job. |
| `outputConfiguration` | [InferenceOutputConfiguration](shapes-1.md#inferenceoutputconfiguration) | yes |  | The output configuration information of the trained model job. |
| `name` | string | yes | length 1..63; pattern `^(?!\s*$)[\u0020-\uD7FF\uE000-\uFFFD\uD800\uDBFF-\uDC00\uDFFF\t]*$` | The name of the trained model inference job. |
| `description` | string | no | length ..255; pattern `^[\u0020-\uD7FF\uE000-\uFFFD\uD800\uDBFF-\uDC00\uDFFF\t\r\n]*$` | The description of the trained model inference job. |
| `metricsStatus` | [MetricsStatus](shapes-1.md#metricsstatus) | no |  | The metric status of the trained model inference job. |
| `metricsStatusDetails` | string | no |  | Details about the metrics status for the trained model inference job. |
| `logsStatus` | [LogsStatus](shapes-1.md#logsstatus) | no |  | The log status of the trained model inference job. |
| `logsStatusDetails` | string | no |  | Details about the log status for the trained model inference job. |
| `mlModelInferencePayerAccountId` | string | no | length 12..12; pattern `^[0-9]{12}$` | The account ID of the member that is responsible for paying for model inference costs. |
| `createTime` | timestamp | yes |  | The time at which the trained model inference job was created. |
| `updateTime` | timestamp | yes |  | The most recent time at which the trained model inference job was updated. |

### TrainedModelInferenceJobsConfigurationPolicy

- Kind: structure
- Provides configuration information for the trained model inference job.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `containerLogs` | list<[LogsConfigurationPolicy](shapes-1.md#logsconfigurationpolicy)> | no | length 1..5 | The logs container for the trained model inference job. |
| `maxOutputSize` | [TrainedModelInferenceMaxOutputSize](shapes-1.md#trainedmodelinferencemaxoutputsize) | no |  | The maximum allowed size of the output of the trained model inference job. |

### TrainedModelInferenceMaxOutputSize

- Kind: structure
- Information about the maximum output size for a trained model inference job.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `unit` | [TrainedModelInferenceMaxOutputSizeUnitType](shapes-1.md#trainedmodelinferencemaxoutputsizeunittype) | yes |  | The measurement unit to use. |
| `value` | double | yes | range 0.01..100.0 | The maximum output size value. |

### TrainedModelInferenceMaxOutputSizeUnitType

- Kind: enum

| Value | Description |
|---|---|
| `GB` |  |

### TrainedModelStatus

- Kind: enum

| Value | Description |
|---|---|
| `CREATE_PENDING` |  |
| `CREATE_IN_PROGRESS` |  |
| `CREATE_FAILED` |  |
| `ACTIVE` |  |
| `DELETE_PENDING` |  |
| `DELETE_IN_PROGRESS` |  |
| `DELETE_FAILED` |  |
| `INACTIVE` |  |
| `CANCEL_PENDING` |  |
| `CANCEL_IN_PROGRESS` |  |
| `CANCEL_FAILED` |  |

### TrainedModelSummary

- Kind: structure
- Summary information about the trained model.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `createTime` | timestamp | yes |  | The time at which the trained model was created. |
| `updateTime` | timestamp | yes |  | The most recent time at which the trained model was updated. |
| `trainedModelArn` | string | yes | length 20..2048; pattern `^arn:aws[-a-z]*:cleanrooms-ml:[-a-z0-9]+:[0-9]{12}:membership/[0-9a-f]{8}-[0-9a-f]{4}-[0-9a-f]{4}-[0-9a-f]{4}-[0-9a-f]{12}/trained-model/[-a-zA-Z0-9_/.]+$` | The Amazon Resource Name (ARN) of the trained model. |
| `versionIdentifier` | string | no | length 36..36; pattern `^[0-9a-f]{8}-[0-9a-f]{4}-[0-9a-f]{4}-[0-9a-f]{4}-[0-9a-f]{12}$` | The version identifier of this trained model version. |
| `incrementalTrainingDataChannels` | list<[IncrementalTrainingDataChannelOutput](shapes-1.md#incrementaltrainingdatachanneloutput)> | no | length 1..1 | Information about the incremental training data channels used to create this version of the trained model. |
| `name` | string | yes | length 1..63; pattern `^(?!\s*$)[\u0020-\uD7FF\uE000-\uFFFD\uD800\uDBFF-\uDC00\uDFFF\t]*$` | The name of the trained model. |
| `description` | string | no | length ..255; pattern `^[\u0020-\uD7FF\uE000-\uFFFD\uD800\uDBFF-\uDC00\uDFFF\t\r\n]*$` | The description of the trained model. |
| `membershipIdentifier` | string | yes | length 36..36; pattern `^[0-9a-f]{8}-[0-9a-f]{4}-[0-9a-f]{4}-[0-9a-f]{4}-[0-9a-f]{12}$` | The membership ID of the member that created the trained model. |
| `collaborationIdentifier` | string | yes | length 36..36; pattern `^[0-9a-f]{8}-[0-9a-f]{4}-[0-9a-f]{4}-[0-9a-f]{4}-[0-9a-f]{12}$` | The collaboration ID of the collaboration that contains the trained model. |
| `status` | [TrainedModelStatus](shapes-1.md#trainedmodelstatus) | yes |  | The status of the trained model. |
| `configuredModelAlgorithmAssociationArn` | string | yes | length 20..2048; pattern `^arn:aws[-a-z]*:cleanrooms-ml:[-a-z0-9]+:[0-9]{12}:membership/[0-9a-f]{8}-[0-9a-f]{4}-[0-9a-f]{4}-[0-9a-f]{4}-[0-9a-f]{12}/configured-model-algorithm-association/[-a-zA-Z0-9_/.]+$` | The Amazon Resource Name (ARN) of the configured model algorithm association that was used to create this trained model. |
| `mlModelTrainingPayerAccountId` | string | no | length 12..12; pattern `^[0-9]{12}$` | The account ID of the member that is responsible for paying for model training costs. |

### TrainedModelsConfigurationPolicy

- Kind: structure
- The configuration policy for the trained models.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `containerLogs` | list<[LogsConfigurationPolicy](shapes-1.md#logsconfigurationpolicy)> | no | length 1..5 | The container for the logs of the trained model. |
| `containerMetrics` | [MetricsConfigurationPolicy](shapes-1.md#metricsconfigurationpolicy) | no |  | The container for the metrics of the trained model. |
| `maxArtifactSize` | [TrainedModelArtifactMaxSize](shapes-1.md#trainedmodelartifactmaxsize) | no |  | The maximum size limit for trained model artifacts as defined in the configuration policy. This setting helps enforce consistent size limits across trained models in the collaboration. |

### TrainingDatasetStatus

- Kind: enum

| Value | Description |
|---|---|
| `ACTIVE` |  |

### TrainingDatasetSummary

- Kind: structure
- Provides information about the training dataset.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `createTime` | timestamp | yes |  | The time at which the training dataset was created. |
| `updateTime` | timestamp | yes |  | The most recent time at which the training dataset was updated. |
| `trainingDatasetArn` | string | yes | length 20..2048; pattern `^arn:aws[-a-z]*:cleanrooms-ml:[-a-z0-9]+:[0-9]{12}:training-dataset/[-a-zA-Z0-9_/.]+$` | The Amazon Resource Name (ARN) of the training dataset. |
| `name` | string | yes | length 1..63; pattern `^(?!\s*$)[\u0020-\uD7FF\uE000-\uFFFD\uD800\uDBFF-\uDC00\uDFFF\t]*$` | The name of the training dataset. |
| `status` | [TrainingDatasetStatus](shapes-1.md#trainingdatasetstatus) | yes |  | The status of the training dataset. |
| `description` | string | no | length ..255; pattern `^[\u0020-\uD7FF\uE000-\uFFFD\uD800\uDBFF-\uDC00\uDFFF\t\r\n]*$` | The description of the training dataset. |

### TrainingInputMode

- Kind: enum

| Value | Description |
|---|---|
| `File` |  |
| `FastFile` |  |
| `Pipe` |  |

### ValidationException

- Kind: structure (error, client, HTTP 400)
- The request parameters for this request are incorrect.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `message` | string | yes |  |  |

## Notes

- Source: https://github.com/aws/api-models-aws/blob/5f67801665323ce243c208079783ed895324e99a/models/cleanroomsml/service/2023-09-06/cleanroomsml-2023-09-06.json (api-models-aws commit `5f67801665323ce243c208079783ed895324e99a`, 2026-11-30).
- Deprecated: members of the data type `InferenceInstanceType`: `ML_P3_16XLARGE` is marked deprecated in the Smithy model (`smithy.api#deprecated`, message "P3 instance types are deprecated. Use P4 or newer instance types for better performance and cost efficiency.", since "2025-09-02"); `ML_P3_2XLARGE` is marked deprecated in the Smithy model (`smithy.api#deprecated`, message "P3 instance types are deprecated. Use P4 or newer instance types for better performance and cost efficiency.", since "2025-09-02"); `ML_P3_8XLARGE` is marked deprecated in the Smithy model (`smithy.api#deprecated`, message "P3 instance types are deprecated. Use P4 or newer instance types for better performance and cost efficiency.", since "2025-09-02").
- Deprecated: members of the data type `InstanceType`: `ML_P3_2XLARGE` is marked deprecated in the Smithy model (`smithy.api#deprecated`, message "P3 instance types are deprecated. Use P4 or newer instance types for better performance and cost efficiency.", since "2025-09-02"); `ML_P3_8XLARGE` is marked deprecated in the Smithy model (`smithy.api#deprecated`, message "P3 instance types are deprecated. Use P4 or newer instance types for better performance and cost efficiency.", since "2025-09-02"); `ML_P3_16XLARGE` is marked deprecated in the Smithy model (`smithy.api#deprecated`, message "P3 instance types are deprecated. Use P4 or newer instance types for better performance and cost efficiency.", since "2025-09-02"); `ML_P3DN_24XLARGE` is marked deprecated in the Smithy model (`smithy.api#deprecated`, message "P3 instance types are deprecated. Use P4 or newer instance types for better performance and cost efficiency.", since "2025-09-02").

## Related

- [README](README.md)
