---
source: https://github.com/aws/api-models-aws/blob/b62fee37db08daa9e8155b8217b59c755bf40ea0/models/cloudwatch-logs/service/2014-03-28/cloudwatch-logs-2014-03-28.json
---

# Amazon CloudWatch Logs data types (cloudwatch-logs) (part 1/2)

## Signature / Usage

Structures, unions, enums and errors referenced by the operations of `cloudwatch-logs`.

Snippet taken from https://github.com/aws/api-models-aws/blob/b62fee37db08daa9e8155b8217b59c755bf40ea0/models/cloudwatch-logs/service/2014-03-28/cloudwatch-logs-2014-03-28.json#L3572-L3582 (shape `DeliverySourceStatusReason`, lines 3572-3582 of the model file, verbatim):

```json
    "com.amazonaws.cloudwatchlogs#DeliverySourceStatusReason": {
      "type": "enum",
      "members": {
        "RESOURCE_DELETED": {
          "target": "smithy.api#Unit",
          "traits": {
            "smithy.api#enumValue": "RESOURCE_DELETED"
          }
        }
      }
    },
```

## Options / Props

### AccessDeniedException

- Kind: structure (error, client)
- You don't have sufficient permissions to perform this action.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `message` | string | no |  |  |

### ActionStatus

- Kind: enum

| Value | Description |
|---|---|
| `IN_PROGRESS` |  |
| `CLIENT_ERROR` |  |
| `FAILED` |  |
| `COMPLETE` |  |

### AddKeyEntry

- Kind: structure
- This object defines one key that will be added with the [addKeys](https://docs.aws.amazon.com/AmazonCloudWatch/latest/logs/CloudWatch-Logs-Transformation-JSONMutate.html#CloudWatch-Logs-Transformation-addKeys) processor.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `key` | string | yes | length 1..128 | The key of the new entry to be added to the log event |
| `value` | string | yes | length 1..256 | The value of the new entry to be added to the log event |
| `overwriteIfExists` | boolean | no | model default `false` | Specifies whether to overwrite the value if the key already exists in the log event. If you omit this, the default is `false`. |

### AddKeys

- Kind: structure
- This processor adds new key-value pairs to the log event.<br>For more information about this processor including examples, see [addKeys](https://docs.aws.amazon.com/AmazonCloudWatch/latest/logs/CloudWatch-Logs-Transformation-JSONMutate.html#CloudWatch-Logs-Transformation-addKeys) in the CloudWatch Logs User Guide.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `entries` | list<[AddKeyEntry](shapes-1.md#addkeyentry)> | yes | length 1..5 | An array of objects, where each object contains the information about one key to add to the log event. |

### AggregateLogGroupSummary

- Kind: structure
- Contains an aggregate summary of log groups grouped by data source characteristics, including the count of log groups and their grouping identifiers.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `logGroupCount` | integer | no |  | The number of log groups in this aggregate summary group. |
| `groupingIdentifiers` | list<[GroupingIdentifier](shapes-1.md#groupingidentifier)> | no |  | An array of key-value pairs that identify the data source characteristics used to group the log groups.<br>The size and content of this array depends on the `groupBy` parameter specified in the request. |

### AnomalyDetector

- Kind: structure
- Contains information about one anomaly detector in the account.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `anomalyDetectorArn` | string | no | length 1..; pattern `^[\w#+=/:,.@-]*$` | The ARN of the anomaly detector. |
| `detectorName` | string | no | length 1.. | The name of the anomaly detector. |
| `logGroupArnList` | list<string> | no |  | A list of the ARNs of the log groups that this anomaly detector watches. |
| `evaluationFrequency` | [EvaluationFrequency](shapes-1.md#evaluationfrequency) | no |  | Specifies how often the anomaly detector runs and look for anomalies. |
| `filterPattern` | string | no | length 0..1024 |  |
| `anomalyDetectorStatus` | [AnomalyDetectorStatus](shapes-1.md#anomalydetectorstatus) | no |  | Specifies the current status of the anomaly detector. To pause an anomaly detector, use the `enabled` parameter in the [UpdateLogAnomalyDetector](https://docs.aws.amazon.com/AmazonCloudWatchLogs/latest/APIReference/API_UpdateLogAnomalyDetector.html) operation. |
| `kmsKeyId` | string | no | length 0..256 | The ARN of the KMS key assigned to this anomaly detector, if any. |
| `creationTimeStamp` | long | no | range 0..; model default `0` | The date and time when this anomaly detector was created. |
| `lastModifiedTimeStamp` | long | no | range 0..; model default `0` | The date and time when this anomaly detector was most recently modified. |
| `anomalyVisibilityTime` | long | no | range 7..90 | The number of days used as the life cycle of anomalies. After this time, anomalies are automatically baselined and the anomaly detector model will treat new occurrences of similar event as normal. |

### AnomalyDetectorStatus

- Kind: enum

| Value | Description |
|---|---|
| `INITIALIZING` |  |
| `TRAINING` |  |
| `ANALYZING` |  |
| `FAILED` |  |
| `DELETED` |  |
| `PAUSED` |  |

### CSV

- Kind: structure
- The `CSV` processor parses comma-separated values (CSV) from the log events into columns.<br>For more information about this processor including examples, see [csv](https://docs.aws.amazon.com/AmazonCloudWatch/latest/logs/CloudWatch-Logs-Transformation-Configurable.html#CloudWatch-Logs-Transformation-csv) in the CloudWatch Logs User Guide.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `quoteCharacter` | string | no | length 1..1 | The character used used as a text qualifier for a single column of data. If you omit this, the double quotation mark `"` character is used. |
| `delimiter` | string | no | length 1..2 | The character used to separate each column in the original comma-separated value log event. If you omit this, the processor looks for the comma `,` character as the delimiter. |
| `columns` | list<string> | no | length 0..100 | An array of names to use for the columns in the transformed log event.<br>If you omit this, default column names (`[column_1, column_2 ...]`) are used. |
| `source` | string | no | length 1..128 | The path to the field in the log event that has the comma separated values to be parsed. If you omit this value, the whole log message is processed. |
| `destination` | string | no | length 1..128 | The path to the parent field to put transformed key value pairs under. If you omit this value, the key value pairs will be placed under the root node. |

### ConflictException

- Kind: structure (error, client)
- This operation attempted to create a resource that already exists.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `message` | string | no |  |  |

### CopyValue

- Kind: structure
- This processor copies values within a log event. You can also use this processor to add metadata to log events by copying the values of the following metadata keys into the log events: `@logGroupName`, `@logGroupStream`, `@accountId`, `@regionName`.<br>For more information about this processor including examples, see [copyValue](https://docs.aws.amazon.com/AmazonCloudWatch/latest/logs/CloudWatch-Logs-Transformation-JSONMutate.html#CloudWatch-Logs-Transformation-copyValue) in the CloudWatch Logs User Guide.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `entries` | list<[CopyValueEntry](shapes-1.md#copyvalueentry)> | yes | length 1..5 | An array of `CopyValueEntry` objects, where each object contains the information about one field value to copy. |

### CopyValueEntry

- Kind: structure
- This object defines one value to be copied with the [copyValue](https://docs.aws.amazon.com/AmazonCloudWatch/latest/logs/CloudWatch-Logs-Transformation-JSONMutate.html#CloudWatch-Logs-Transformation-copyValue) processor.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `source` | string | yes | length 1..128 | The key to copy. |
| `target` | string | yes | length 1..128 | The key of the field to copy the value to. |
| `overwriteIfExists` | boolean | no | model default `false` | Specifies whether to overwrite the value if the destination key already exists. If you omit this, the default is `false`. |

### DataAlreadyAcceptedException

- Kind: structure (error, client)
- The event was already logged.<br>Important:<br>`PutLogEvents` actions are now always accepted and never return `DataAlreadyAcceptedException` regardless of whether a given batch of log events has already been accepted.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `expectedSequenceToken` | string | no | length 1.. |  |
| `message` | string | no |  |  |

### DataProtectionStatus

- Kind: enum

| Value | Description |
|---|---|
| `ACTIVATED` |  |
| `DELETED` |  |
| `ARCHIVED` |  |
| `DISABLED` |  |

### DataSource

- Kind: structure
- Represents a data source that categorizes logs by originating service and log type, providing service-based organization complementing traditional log groups.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `name` | string | yes |  | The name of the data source. |
| `type` | string | no |  | The type of the data source. |

### DataSourceFilter

- Kind: structure
- Filter criteria for data sources, used to specify which data sources to include in operations based on name and type.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `name` | string | yes |  | The name pattern to filter data sources by. |
| `type` | string | no |  | The type pattern to filter data sources by. |

### DateTimeConverter

- Kind: structure
- This processor converts a datetime string into a format that you specify.<br>For more information about this processor including examples, see [datetimeConverter](https://docs.aws.amazon.com/AmazonCloudWatch/latest/logs/CloudWatch-Logs-Transformation-Datatype.html#CloudWatch-Logs-Transformation-datetimeConverter) in the CloudWatch Logs User Guide.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `source` | string | yes | length 1..128 | The key to apply the date conversion to. |
| `target` | string | yes | length 1..128 | The JSON field to store the result in. |
| `targetFormat` | string | no | length 1..64 | The datetime format to use for the converted data in the target field.<br>If you omit this, the default of `yyyy-MM-dd'T'HH:mm:ss.SSS'Z` is used. |
| `matchPatterns` | list<string> | yes | length 1..5 | A list of patterns to match against the `source` field. |
| `sourceTimezone` | string | no | length 1.. | The time zone of the source field. If you omit this, the default used is the UTC zone. |
| `targetTimezone` | string | no | length 1.. | The time zone of the target field. If you omit this, the default used is the UTC zone. |
| `locale` | string | no | length 1.. | The locale of the source field. If you omit this, the default of `locale.ROOT` is used. |

### DeleteKeys

- Kind: structure
- This processor deletes entries from a log event. These entries are key-value pairs.<br>For more information about this processor including examples, see [deleteKeys](https://docs.aws.amazon.com/AmazonCloudWatch/latest/logs/CloudWatch-Logs-Transformation-JSONMutate.html#CloudWatch-Logs-Transformation-deleteKeys) in the CloudWatch Logs User Guide.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `withKeys` | list<string> | yes | length 1..5 | The list of keys to delete. |

### DeliveryDestination

- Kind: structure
- This structure contains information about one delivery destination in your account. A delivery destination is an Amazon Web Services resource that represents an Amazon Web Services service that logs can be sent to. CloudWatch Logs, Amazon S3, Firehose, and X-Ray are supported as delivery destinations.<br>To configure logs delivery between a supported Amazon Web Services service and a destination, you must do the following:<br>- Create a delivery source, which is a logical object that represents the resource that is actually sending the logs. For more information, see [PutDeliverySource](https://docs.aws.amazon.com/AmazonCloudWatchLogs/latest/APIReference/API_PutDeliverySource.html).<br>- Create a delivery destination, which is a logical object that represents the actual delivery destination.<br>- If you are delivering logs cross-account, you must use [PutDeliveryDestinationPolicy](https://docs.aws.amazon.com/AmazonCloudWatchLogs/latest/APIReference/API_PutDeliveryDestinationPolicy.html) in the destination account to assign an IAM policy to the destination. This policy allows delivery to that destination.<br>- Create a delivery by pairing exactly one delivery source and one delivery destination. For more information, see [CreateDelivery](https://docs.aws.amazon.com/AmazonCloudWatchLogs/latest/APIReference/API_CreateDelivery.html).<br>You can configure a single delivery source to send logs to multiple destinations by creating multiple deliveries. You can also create multiple deliveries to configure multiple delivery sources to send logs to the same delivery destination.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `name` | string | no | length 1..60; pattern `^[\w-]*$` | The name of this delivery destination. |
| `arn` | string | no |  | The Amazon Resource Name (ARN) that uniquely identifies this delivery destination. |
| `deliveryDestinationType` | [DeliveryDestinationType](shapes-1.md#deliverydestinationtype) | no |  | Displays whether this delivery destination is CloudWatch Logs, Amazon S3, Firehose, or X-Ray. |
| `outputFormat` | [OutputFormat](shapes-1.md#outputformat) | no |  | The format of the logs that are sent to this delivery destination. |
| `deliveryDestinationConfiguration` | [DeliveryDestinationConfiguration](shapes-1.md#deliverydestinationconfiguration) | no |  | A structure that contains the ARN of the Amazon Web Services resource that will receive the logs. |
| `roleArn` | string | no |  | The ARN of the IAM role that CloudWatch Logs assumes to deliver to this delivery destination. This field is present only for X-Ray trace delivery destinations that were created with a role. |
| `tags` | map<string, string> | no | length 1..50 | The tags that have been assigned to this delivery destination. |

### DeliveryDestinationConfiguration

- Kind: structure
- A structure that contains information about one logs delivery destination.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `destinationResourceArn` | string | yes |  | The ARN of the Amazon Web Services destination that this delivery destination represents. That Amazon Web Services destination can be a log group in CloudWatch Logs, an Amazon S3 bucket, or a delivery stream in Firehose. |

### DeliveryDestinationType

- Kind: enum

| Value | Description |
|---|---|
| `S3` |  |
| `CWL` |  |
| `FH` |  |
| `XRAY` |  |

### DeliverySource

- Kind: structure
- This structure contains information about one delivery source in your account. A delivery source is an Amazon Web Services resource that sends logs to an Amazon Web Services destination. The destination can be CloudWatch Logs, Amazon S3, or Firehose.<br>Only some Amazon Web Services services support being configured as a delivery source. These services are listed as Supported [V2 Permissions] in the table at [Enabling logging from Amazon Web Services services.](https://docs.aws.amazon.com/AmazonCloudWatch/latest/logs/AWS-logs-and-resource-policy.html)<br>To configure logs delivery between a supported Amazon Web Services service and a destination, you must do the following:<br>- Create a delivery source, which is a logical object that represents the resource that is actually sending the logs. For more information, see [PutDeliverySource](https://docs.aws.amazon.com/AmazonCloudWatchLogs/latest/APIReference/API_PutDeliverySource.html).<br>- Create a delivery destination, which is a logical object that represents the actual delivery destination. For more information, see [PutDeliveryDestination](https://docs.aws.amazon.com/AmazonCloudWatchLogs/latest/APIReference/API_PutDeliveryDestination.html).<br>- If you are delivering logs cross-account, you must use [PutDeliveryDestinationPolicy](https://docs.aws.amazon.com/AmazonCloudWatchLogs/latest/APIReference/API_PutDeliveryDestinationPolicy.html) in the destination account to assign an IAM policy to the destination. This policy allows delivery to that destination.<br>- Create a delivery by pairing exactly one delivery source and one delivery destination. For more information, see [CreateDelivery](https://docs.aws.amazon.com/AmazonCloudWatchLogs/latest/APIReference/API_CreateDelivery.html).<br>You can configure a single delivery source to send logs to multiple destinations by creating multiple deliveries. You can also create multiple deliveries to configure multiple delivery sources to send logs to the same delivery destination.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `name` | string | no | length 1..60; pattern `^[\w-]*$` | The unique name of the delivery source. |
| `arn` | string | no |  | The Amazon Resource Name (ARN) that uniquely identifies this delivery source. |
| `resourceArns` | list<string> | no |  | This array contains the ARN of the Amazon Web Services resource that sends logs and is represented by this delivery source. Currently, only one ARN can be in the array. |
| `service` | string | no | length 1..255; pattern `^[\w_-]*$` | The Amazon Web Services service that is sending logs. |
| `logType` | string | no | length 1..255; pattern `^[\w]*$` | The type of log that the source is sending. For valid values for this parameter, see the documentation for the source service. |
| `tags` | map<string, string> | no | length 1..50 | The tags that have been assigned to this delivery source. |
| `deliverySourceConfiguration` | map<string, string> | no |  | The map of key-value pairs that configure the delivery source. |
| `status` | [DeliverySourceStatus](shapes-1.md#deliverysourcestatus) | no |  | The status of the delivery source. A delivery source can have the status `ACTIVE` or `INACTIVE`. Note: This value is defined for selective log types. |
| `statusReason` | [DeliverySourceStatusReason](shapes-1.md#deliverysourcestatusreason) | no |  | The reason for the status of the delivery source. A status reason of `RESOURCE_DELETED` indicates that the resource associated with the delivery source has been deleted. Note: This value is defined for selective log types. |

### DeliverySourceConfigurationSchema

- Kind: structure
- A structure that describes a single configuration for a log type, including its name, value type, default value, and the range of supported values.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `keyName` | string | yes | length 1..256 | The name of the configuration. |
| `valueType` | [DeliverySourceConfigurationSchemaValueType](shapes-1.md#deliverysourceconfigurationschemavaluetype) | yes |  | The data type of the configuration value. Valid values are `string`, `boolean`, `int`, `double`, and `long`. |
| `defaultValue` | string | yes | length 1..256 | The default value of the configuration that is used when a value is not specified in a [PutDeliverySource](https://docs.aws.amazon.com/AmazonCloudWatchLogs/latest/APIReference/API_PutDeliverySource.html) request. |
| `supportedValues` | list<string> | no |  | The list of allowed values for the configuration. Empty for free-form configuration. |
| `minValue` | double | no |  | The minimum numeric value allowed for the configuration. This applies only when the `valueType` is a numeric type. |
| `maxValue` | double | no |  | The maximum numeric value allowed for the configuration. This applies only when the `valueType` is a numeric type. |

### DeliverySourceConfigurationSchemaValueType

- Kind: enum

| Value | Description |
|---|---|
| `string` |  |
| `boolean` |  |
| `int` |  |
| `double` |  |
| `long` |  |

### DeliverySourceStatus

- Kind: enum

| Value | Description |
|---|---|
| `ACTIVE` |  |
| `INACTIVE` |  |

### DeliverySourceStatusReason

- Kind: enum

| Value | Description |
|---|---|
| `RESOURCE_DELETED` |  |

### Destination

- Kind: structure
- Represents a cross-account destination that receives subscription log events.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `destinationName` | string | no | length 1..512; pattern `^[^:*]*$` | The name of the destination. |
| `targetArn` | string | no | length 1.. | The Amazon Resource Name (ARN) of the physical target where the log events are delivered (for example, a Kinesis stream). |
| `roleArn` | string | no | length 1.. | A role for impersonation, used when delivering log events to the target. |
| `accessPolicy` | string | no | length 1.. | An IAM policy document that governs which Amazon Web Services accounts can create subscription filters against this destination. |
| `arn` | string | no |  | The ARN of this destination. |
| `creationTime` | long | no | range 0.. | The creation time of the destination, expressed as the number of milliseconds after Jan 1, 1970 00:00:00 UTC. |

### Distribution

- Kind: enum
- The method used to distribute log data to the destination, which can be either random or grouped by log stream.

| Value | Description |
|---|---|
| `Random` |  |
| `ByLogStream` |  |

### DryRunResult

- Kind: structure
- Contains the estimated impact of creating, updating, or deleting an account-level retention policy. The analysis compares the effective retention period of each log group, which accounts for all account-level retention policies that apply to it, before and after the change. Log groups in the Delivery class are not included.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `totalMatchedLogGroups` | integer | no | range 0..; model default `0` | The number of log groups in the scope of the policy that were analyzed. This value is the sum of `increasedRetentionLogGroupCount`, `decreasedRetentionLogGroupCount`, and `unchangedRetentionLogGroupCount`, and does not include log groups that could not be analyzed. |
| `increasedRetentionLogGroupCount` | integer | no | range 0..; model default `0` | The number of log groups whose effective retention period would become longer. |
| `decreasedRetentionLogGroupCount` | integer | no | range 0..; model default `0` | The number of log groups whose effective retention period would become shorter. |
| `unchangedRetentionLogGroupCount` | integer | no | range 0..; model default `0` | The number of log groups whose effective retention period would not change. |
| `failedAnalysisCount` | integer | no | range 0..; model default `0` | The number of log groups in the scope of the policy that could not be analyzed. These log groups are not included in `totalMatchedLogGroups`. |
| `topLogGroupsImpacted` | list<[LogGroupImpact](shapes-1.md#loggroupimpact)> | no |  | Up to 20 log groups in the scope of the policy, sorted by stored bytes in descending order. This list can include log groups whose effective retention period would not change. |

### Entity

- Kind: structure
- The entity associated with the log events in a `PutLogEvents` call.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `keyAttributes` | map<string, string> | no | length 2..4 | The attributes of the entity which identify the specific entity, as a list of key-value pairs. Entities with the same `keyAttributes` are considered to be the same entity.<br>There are five allowed attributes (key names): `Type`, `ResourceType`, `Identifier` `Name`, and `Environment`.<br>For details about how to use the key attributes, see [How to add related information to telemetry](https://docs.aws.amazon.com/AmazonCloudWatch/latest/monitoring/adding-your-own-related-telemetry.html) in the CloudWatch User Guide. |
| `attributes` | map<string, string> | no | length 0..10 | Additional attributes of the entity that are not used to specify the identity of the entity. A list of key-value pairs.<br>For details about how to use the attributes, see [How to add related information to telemetry](https://docs.aws.amazon.com/AmazonCloudWatch/latest/monitoring/adding-your-own-related-telemetry.html) in the CloudWatch User Guide. |

### EntityRejectionErrorType

- Kind: enum

| Value | Description |
|---|---|
| `InvalidEntity` |  |
| `InvalidTypeValue` |  |
| `InvalidKeyAttributes` |  |
| `InvalidAttributes` |  |
| `EntitySizeTooLarge` |  |
| `UnsupportedLogGroupType` |  |
| `MissingRequiredFields` |  |

### EvaluationFrequency

- Kind: enum

| Value | Description |
|---|---|
| `ONE_MIN` |  |
| `FIVE_MIN` |  |
| `TEN_MIN` |  |
| `FIFTEEN_MIN` |  |
| `THIRTY_MIN` |  |
| `ONE_HOUR` |  |

### EventSource

- Kind: enum

| Value | Description |
|---|---|
| `CloudTrail` |  |
| `Route53Resolver` |  |
| `VPCFlow` |  |
| `EKSAudit` |  |
| `AWSWAF` |  |

### ExecutionStatus

- Kind: enum

| Value | Description |
|---|---|
| `Running` |  |
| `InvalidQuery` |  |
| `Complete` |  |
| `Failed` |  |
| `Timeout` |  |

### ExportTask

- Kind: structure
- Represents an export task.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `taskId` | string | no | length 1..512 | The ID of the export task. |
| `taskName` | string | no | length 1..512 | The name of the export task. |
| `logGroupName` | string | no | length 1..512; pattern `^[\.\-_/#A-Za-z0-9]+$` | The name of the log group from which logs data was exported. |
| `from` | long | no | range 0.. | The start time, expressed as the number of milliseconds after `Jan 1, 1970 00:00:00 UTC`. Events with a timestamp before this time are not exported. |
| `to` | long | no | range 0.. | The end time, expressed as the number of milliseconds after `Jan 1, 1970 00:00:00 UTC`. Events with a timestamp later than this time are not exported. |
| `destination` | string | no | length 1..512 | The name of the S3 bucket to which the log data was exported. |
| `destinationPrefix` | string | no |  | The prefix that was used as the start of Amazon S3 key for every object exported. |
| `status` | [ExportTaskStatus](shapes-1.md#exporttaskstatus) | no |  | The status of the export task. |
| `executionInfo` | [ExportTaskExecutionInfo](shapes-1.md#exporttaskexecutioninfo) | no |  | Execution information about the export task. |

### ExportTaskExecutionInfo

- Kind: structure
- Represents the status of an export task.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `creationTime` | long | no | range 0.. | The creation time of the export task, expressed as the number of milliseconds after `Jan 1, 1970 00:00:00 UTC`. |
| `completionTime` | long | no | range 0.. | The completion time of the export task, expressed as the number of milliseconds after `Jan 1, 1970 00:00:00 UTC`. |

### ExportTaskStatus

- Kind: structure
- Represents the status of an export task.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `code` | [ExportTaskStatusCode](shapes-1.md#exporttaskstatuscode) | no |  | The status code of the export task. |
| `message` | string | no |  | The status message related to the status code. |

### ExportTaskStatusCode

- Kind: enum

| Value | Description |
|---|---|
| `CANCELLED` |  |
| `COMPLETED` |  |
| `FAILED` |  |
| `PENDING` |  |
| `PENDING_CANCEL` |  |
| `RUNNING` |  |

### FieldIndex

- Kind: structure
- This structure describes one log event field that is used as an index in at least one index policy in this account.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `logGroupIdentifier` | string | no | length 1..2048; pattern `^[\w#+=/:,.@-]*$` | If this field index appears in an index policy that applies only to a single log group, the ARN of that log group is displayed here. |
| `fieldIndexName` | string | no | length 1..512; pattern `^[\.\-_/#A-Za-z0-9]+$` | The string that this field index matches. |
| `lastScanTime` | long | no | range 0.. | The most recent time that CloudWatch Logs scanned ingested log events to search for this field index to improve the speed of future CloudWatch Logs Insights queries that search for this field index. |
| `firstEventTime` | long | no | range 0.. | The time and date of the earliest log event that matches this field index, after the index policy that contains it was created. |
| `lastEventTime` | long | no | range 0.. | The time and date of the most recent log event that matches this field index. |
| `type` | [IndexType](shapes-1.md#indextype) | no |  | The type of index. Specify `FACET` for facet-based indexing or `FIELD_INDEX` for field-based indexing. This determines how the field is indexed and can be queried. |
| `indexCategory` | [IndexCategory](shapes-1.md#indexcategory) | no |  | The category of the field index:<br>- `DEFAULT`: Fields that CloudWatch Logs indexes by default. Examples include `@logStream` and `@data_format`.<br>- `CUSTOM`: Fields that you added manually to the field index policy. CloudWatch Logs always indexes these fields. These fields count toward the quota of 20 fields for each log group.<br>- `AUTO`: Fields that CloudWatch Logs indexes automatically based on your query patterns and usage. These fields do not count toward the field index quota. CloudWatch Logs might update these fields based on changes in your query patterns. To keep a field indexed permanently, add it to an account-level or log-group level field index policy.<br>- `INACTIVE`: Fields that CloudWatch Logs indexed before but does not index now. This happens if you remove a field from the field index policy or if CloudWatch Logs automatically selects a different field based on your queries.<br>For more information about automatically indexed fields, see [Automatically indexed fields](https://docs.aws.amazon.com/AmazonCloudWatch/latest/logs/CloudWatchLogs-Field-Indexing-Automatic.html). |

### FieldsData

- Kind: structure
- A structure containing the extracted fields from a log event. These fields are extracted based on the log format and can be used for structured querying and analysis.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `data` | blob | no |  | The actual log data content returned in the streaming response. This contains the fields and values of the log event in a structured format that can be parsed and processed by the client. |

### FilteredLogEvent

- Kind: structure
- Represents a matched event.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `logStreamName` | string | no | length 1..512; pattern `^[^:*]*$` | The name of the log stream to which this event belongs. |
| `timestamp` | long | no | range 0.. | The time the event occurred, expressed as the number of milliseconds after `Jan 1, 1970 00:00:00 UTC`. |
| `message` | string | no | length 1.. | The data contained in the log event. |
| `ingestionTime` | long | no | range 0.. | The time the event was ingested, expressed as the number of milliseconds after `Jan 1, 1970 00:00:00 UTC`. |
| `eventId` | string | no |  | The ID of the event. |

### FlattenedElement

- Kind: enum

| Value | Description |
|---|---|
| `first` |  |
| `last` |  |

### GetLogObjectResponseStream

- Kind: union
- A stream of structured log data returned by the GetLogObject operation. This stream contains log events with their associated metadata and extracted fields.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `fields` | [FieldsData](shapes-1.md#fieldsdata) | no |  |  |
| `InternalStreamingException` | [InternalStreamingException](shapes-1.md#internalstreamingexception) | no |  | An internal error occurred during the streaming of log data. This exception is thrown when there's an issue with the internal streaming mechanism used by the GetLogObject operation. |

### Grok

- Kind: structure
- This processor uses pattern matching to parse and structure unstructured data. This processor can also extract fields from log messages.<br>For more information about this processor including examples, see [grok](https://docs.aws.amazon.com/AmazonCloudWatch/latest/logs/CloudWatch-Logs-Transformation-Configurable.html#CloudWatch-Logs-Transformation-Grok) in the CloudWatch Logs User Guide.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `source` | string | no | length 1..128 | The path to the field in the log event that you want to parse. If you omit this value, the whole log message is parsed. |
| `match` | string | yes | length 1..512 | The grok pattern to match against the log event. For a list of supported grok patterns, see [Supported grok patterns](https://docs.aws.amazon.com/AmazonCloudWatch/latest/logs/CloudWatch-Logs-Transformation-Configurable.html#Grok-Patterns). |

### GroupingIdentifier

- Kind: structure
- A key-value pair that identifies how log groups are grouped in aggregate summaries.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `key` | string | no |  | The key that identifies the grouping characteristic. The format of the key uses dot notation. Examples are, `dataSource.Name`, `dataSource.Type`, and `dataSource.Format`. |
| `value` | string | no |  | The value associated with the grouping characteristic. Examples are `amazon_vpc`, `flow`, and `OCSF`. |

### Import

- Kind: structure
- An import job to move data from CloudTrail Event Data Store to CloudWatch.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `importId` | string | no | length 1..256; pattern `^[\-a-zA-Z0-9]+$` | The unique identifier of the import task. |
| `importSourceArn` | string | no |  | The ARN of the CloudTrail Lake Event Data Store being imported from. |
| `importStatus` | [ImportStatus](shapes-1.md#importstatus) | no |  | The current status of the import task. Valid values are IN_PROGRESS, CANCELLED, COMPLETED and FAILED. |
| `importDestinationArn` | string | no |  | The ARN of the managed CloudWatch Logs log group where the events are being imported to. |
| `importStatistics` | [ImportStatistics](shapes-1.md#importstatistics) | no |  | Statistics about the import progress |
| `importFilter` | [ImportFilter](shapes-1.md#importfilter) | no |  | The filter criteria used for this import task. |
| `creationTime` | long | no | range 0.. | The timestamp when the import task was created, expressed as the number of milliseconds after Jan 1, 1970 00:00:00 UTC. |
| `lastUpdatedTime` | long | no | range 0.. | The timestamp when the import task was last updated, expressed as the number of milliseconds after Jan 1, 1970 00:00:00 UTC. |
| `errorMessage` | string | no |  | Error message related to any failed imports |

### ImportBatch

- Kind: structure
- A collection of events being imported to CloudWatch

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `batchId` | string | yes | length 1..256 | The unique identifier of the import batch. |
| `status` | [ImportStatus](shapes-1.md#importstatus) | yes |  | The current status of the import batch. Valid values are IN_PROGRESS, CANCELLED, COMPLETED and FAILED. |
| `errorMessage` | string | no |  | The error message if the batch failed to import. Only present when status is FAILED. |

### ImportFilter

- Kind: structure
- The filter criteria used for import tasks

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `startEventTime` | long | no | range 0.. | The start of the time range for events to import, expressed as the number of milliseconds after Jan 1, 1970 00:00:00 UTC. |
| `endEventTime` | long | no | range 0.. | The end of the time range for events to import, expressed as the number of milliseconds after Jan 1, 1970 00:00:00 UTC. |

### ImportStatistics

- Kind: structure
- Statistics about the import progress

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `bytesImported` | long | no | range 0.. | The total number of bytes that have been imported to the managed log group. |

### ImportStatus

- Kind: enum

| Value | Description |
|---|---|
| `IN_PROGRESS` |  |
| `CANCELLED` |  |
| `COMPLETED` |  |
| `FAILED` |  |

### IndexCategory

- Kind: enum

| Value | Description |
|---|---|
| `DEFAULT` |  |
| `CUSTOM` |  |
| `AUTO` |  |
| `INACTIVE` |  |

### IndexPolicy

- Kind: structure
- This structure contains information about one field index policy in this account.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `logGroupIdentifier` | string | no | length 1..2048; pattern `^[\w#+=/:,.@-]*$` | The ARN of the log group that this index policy applies to. |
| `lastUpdateTime` | long | no | range 0.. | The date and time that this index policy was most recently updated. |
| `policyDocument` | string | no | length 1..51200 | The policy document for this index policy, in JSON format. |
| `policyName` | string | no |  | The name of this policy. Responses about log group-level field index policies don't have this field, because those policies don't have names. |
| `source` | [IndexSource](shapes-1.md#indexsource) | no |  | This field indicates whether this is an account-level index policy or an index policy that applies only to a single log group. |

### IndexSource

- Kind: enum

| Value | Description |
|---|---|
| `ACCOUNT` |  |
| `LOG_GROUP` |  |

### IndexType

- Kind: enum

| Value | Description |
|---|---|
| `FACET` |  |
| `FIELD_INDEX` |  |

### InheritedProperty

- Kind: enum

| Value | Description |
|---|---|
| `ACCOUNT_DATA_PROTECTION` |  |

### InputLogEvent

- Kind: structure
- Represents a log event, which is a record of activity that was recorded by the application or resource being monitored.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `timestamp` | long | yes | range 0.. | The time the event occurred, expressed as the number of milliseconds after `Jan 1, 1970 00:00:00 UTC`. |
| `message` | string | yes | length 1.. | The raw event message. Each log event can be no larger than 1 MB. |

### IntegrationDetails

- Kind: union
- This structure contains information about the integration configuration. For an integration with OpenSearch Service, this includes information about OpenSearch Service resources such as the collection, the workspace, and policies.<br>This structure is returned by a [GetIntegration](https://docs.aws.amazon.com/AmazonCloudWatchLogs/latest/APIReference/API_GetIntegration.html) operation.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `openSearchIntegrationDetails` | [OpenSearchIntegrationDetails](shapes-1.md#opensearchintegrationdetails) | no |  | This structure contains complete information about one integration between CloudWatch Logs and OpenSearch Service. |

### IntegrationStatus

- Kind: enum

| Value | Description |
|---|---|
| `PROVISIONING` |  |
| `ACTIVE` |  |
| `FAILED` |  |

### IntegrationSummary

- Kind: structure
- This structure contains information about one CloudWatch Logs integration. This structure is returned by a [ListIntegrations](https://docs.aws.amazon.com/AmazonCloudWatchLogs/latest/APIReference/API_ListIntegrations.html) operation.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `integrationName` | string | no | length 1..50; pattern `^[\.\-_/#A-Za-z0-9]+$` | The name of this integration. |
| `integrationType` | [IntegrationType](shapes-1.md#integrationtype) | no |  | The type of integration. Integrations with OpenSearch Service have the type `OPENSEARCH`. |
| `integrationStatus` | [IntegrationStatus](shapes-1.md#integrationstatus) | no |  | The current status of this integration. |

### IntegrationType

- Kind: enum

| Value | Description |
|---|---|
| `OPENSEARCH` |  |

### InternalServerException

- Kind: structure (error, server, HTTP 500)
- An internal server error occurred while processing the request. This exception is returned when the service encounters an unexpected condition that prevents it from fulfilling the request.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `message` | string | no |  |  |

### InternalStreamingException

- Kind: structure (error, client)
- An internal error occurred during the streaming of log data. This exception is thrown when there's an issue with the internal streaming mechanism used by the GetLogObject operation.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `message` | string | no |  |  |

### InvalidOperationException

- Kind: structure (error, client)
- The operation is not valid on the specified resource.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `message` | string | no |  |  |

### InvalidParameterException

- Kind: structure (error, client)
- A parameter is specified incorrectly.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `message` | string | no |  |  |

### InvalidSequenceTokenException

- Kind: structure (error, client)
- The sequence token is not valid. You can get the correct sequence token in the `expectedSequenceToken` field in the `InvalidSequenceTokenException` message.<br>Important:<br>`PutLogEvents` actions are now always accepted and never return `InvalidSequenceTokenException` regardless of receiving an invalid sequence token.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `expectedSequenceToken` | string | no | length 1.. |  |
| `message` | string | no |  |  |

### LimitExceededException

- Kind: structure (error, client)
- You have reached the maximum number of resources that can be created.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `message` | string | no |  |  |

### ListAggregateLogGroupSummariesGroupBy

- Kind: enum

| Value | Description |
|---|---|
| `DATA_SOURCE_NAME_TYPE_AND_FORMAT` |  |
| `DATA_SOURCE_NAME_AND_TYPE` |  |

### ListToMap

- Kind: structure
- This processor takes a list of objects that contain key fields, and converts them into a map of target keys.<br>For more information about this processor including examples, see [listToMap](https://docs.aws.amazon.com/AmazonCloudWatch/latest/logs/CloudWatch-Logs-Transformation-JSONMutate.html#CloudWatch-Logs-Transformation-listToMap) in the CloudWatch Logs User Guide.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `source` | string | yes | length 1..128 | The key in the log event that has a list of objects that will be converted to a map. |
| `key` | string | yes | length 1..128 | The key of the field to be extracted as keys in the generated map |
| `valueKey` | string | no | length 1..128 | If this is specified, the values that you specify in this parameter will be extracted from the `source` objects and put into the values of the generated map. Otherwise, original objects in the source list will be put into the values of the generated map. |
| `target` | string | no | length 1..128 | The key of the field that will hold the generated map |
| `flatten` | boolean | no | model default `false` | A Boolean value to indicate whether the list will be flattened into single items. Specify `true` to flatten the list. The default is `false` |
| `flattenedElement` | [FlattenedElement](shapes-1.md#flattenedelement) | no |  | If you set `flatten` to `true`, use `flattenedElement` to specify which element, `first` or `last`, to keep.<br>You must specify this parameter if `flatten` is `true` |

### LiveTailSessionLogEvent

- Kind: structure
- This object contains the information for one log event returned in a Live Tail stream.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `logStreamName` | string | no | length 1..512; pattern `^[^:*]*$` | The name of the log stream that ingested this log event. |
| `logGroupIdentifier` | string | no | length 1..2048; pattern `^[\w#+=/:,.@-]*$` | The name or ARN of the log group that ingested this log event. |
| `message` | string | no | length 1.. | The log event message text. |
| `timestamp` | long | no | range 0.. | The timestamp specifying when this log event was created. |
| `ingestionTime` | long | no | range 0.. | The timestamp specifying when this log event was ingested into the log group. |

### LiveTailSessionMetadata

- Kind: structure
- This object contains the metadata for one `LiveTailSessionUpdate` structure. It indicates whether that update includes only a sample of 500 log events out of a larger number of ingested log events, or if it contains all of the matching log events ingested during that second of time.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `sampled` | boolean | no | model default `false` | If this is `true`, then more than 500 log events matched the request for this update, and the `sessionResults` includes a sample of 500 of those events.<br>If this is `false`, then 500 or fewer log events matched the request for this update, so no sampling was necessary. In this case, the `sessionResults` array includes all log events that matched your request during this time. |

### LiveTailSessionStart

- Kind: structure
- This object contains information about this Live Tail session, including the log groups included and the log stream filters, if any.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `requestId` | string | no | length 0..256 | The unique ID generated by CloudWatch Logs to identify this Live Tail session request. |
| `sessionId` | string | no | length 0..256 | The unique ID generated by CloudWatch Logs to identify this Live Tail session. |
| `logGroupIdentifiers` | list<string> | no | length 1..10 | An array of the names and ARNs of the log groups included in this Live Tail session. |
| `logStreamNames` | list<string> | no | length 1..100 | If your StartLiveTail operation request included a `logStreamNames` parameter that filtered the session to only include certain log streams, these streams are listed here. |
| `logStreamNamePrefixes` | list<string> | no | length 1..100 | If your StartLiveTail operation request included a `logStreamNamePrefixes` parameter that filtered the session to only include log streams that have names that start with certain prefixes, these prefixes are listed here. |
| `logEventFilterPattern` | string | no | length 0..1024 | An optional pattern to filter the results to include only log events that match the pattern. For example, a filter pattern of `error 404` displays only log events that include both `error` and `404`.<br>For more information about filter pattern syntax, see [Filter and Pattern Syntax](https://docs.aws.amazon.com/AmazonCloudWatch/latest/logs/FilterAndPatternSyntax.html). |

### LiveTailSessionUpdate

- Kind: structure
- This object contains the log events and metadata for a Live Tail session.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `sessionMetadata` | [LiveTailSessionMetadata](shapes-1.md#livetailsessionmetadata) | no |  | This object contains the session metadata for a Live Tail session. |
| `sessionResults` | list<[LiveTailSessionLogEvent](shapes-1.md#livetailsessionlogevent)> | no |  | An array, where each member of the array includes the information for one log event in the Live Tail session.<br>A `sessionResults` array can include as many as 500 log events. If the number of log events matching the request exceeds 500 per second, the log events are sampled down to 500 log events to be included in each `sessionUpdate` structure. |

### LogEvent

- Kind: structure
- This structure contains the information for one sample log event that is associated with an anomaly found by a log anomaly detector.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `timestamp` | long | no | range 0.. | The time stamp of the log event. |
| `message` | string | no | length 1.. | The message content of the log event. |

### LogFieldType

- Kind: structure
- Defines the data type structure for a log field, including the type, element information, and nested fields for complex types.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `type` | string | no |  | The data type of the log field. |
| `element` | [LogFieldType](shapes-1.md#logfieldtype) | no |  | For array or collection types, specifies the element type information. |
| `fields` | list<[LogFieldsListItem](shapes-1.md#logfieldslistitem)> | no |  | For complex types, contains the nested field definitions. |

### LogFieldsListItem

- Kind: structure
- Represents a log field with its name and data type information for a specific data source.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `logFieldName` | string | no | length 1..256 | The name of the log field. |
| `logFieldType` | [LogFieldType](shapes-1.md#logfieldtype) | no |  | The data type information for the log field. |

### LogGroup

- Kind: structure
- Represents a log group.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `logGroupName` | string | no | length 1..512; pattern `^[\.\-_/#A-Za-z0-9]+$` | The name of the log group. |
| `creationTime` | long | no | range 0.. | The creation time of the log group, expressed as the number of milliseconds after Jan 1, 1970 00:00:00 UTC. |
| `retentionInDays` | integer | no |  |  |
| `metricFilterCount` | integer | no |  | The number of metric filters. |
| `arn` | string | no |  | The Amazon Resource Name (ARN) of the log group. This version of the ARN includes a trailing `:*` after the log group name.<br>Use this version to refer to the ARN in IAM policies when specifying permissions for most API actions. The exception is when specifying permissions for [TagResource](https://docs.aws.amazon.com/AmazonCloudWatchLogs/latest/APIReference/API_TagResource.html), [UntagResource](https://docs.aws.amazon.com/AmazonCloudWatchLogs/latest/APIReference/API_UntagResource.html), and [ListTagsForResource](https://docs.aws.amazon.com/AmazonCloudWatchLogs/latest/APIReference/API_ListTagsForResource.html). The permissions for those three actions require the ARN version that doesn't include a trailing `:*`. |
| `storedBytes` | long | no | range 0.. | The number of bytes stored. |
| `kmsKeyId` | string | no | length 0..256 | The Amazon Resource Name (ARN) of the KMS key to use when encrypting log data. |
| `dataProtectionStatus` | [DataProtectionStatus](shapes-1.md#dataprotectionstatus) | no |  | Displays whether this log group has a protection policy, or whether it had one in the past. For more information, see [PutDataProtectionPolicy](https://docs.aws.amazon.com/AmazonCloudWatchLogs/latest/APIReference/API_PutDataProtectionPolicy.html). |
| `inheritedProperties` | list<[InheritedProperty](shapes-1.md#inheritedproperty)> | no |  | Displays all the properties that this log group has inherited from account-level settings. |
| `logGroupClass` | [LogGroupClass](shapes-1.md#loggroupclass) | no |  | This specifies the log group class for this log group. There are four classes:<br>- The `Standard` log class supports all CloudWatch Logs features.<br>- The `Infrequent Access` log class supports a subset of CloudWatch Logs features and incurs lower costs.<br>- The `Essentials` log class supports a subset of CloudWatch Logs features and incurs lower costs.<br>- Use the `Delivery` log class only for delivering Lambda logs to store in Amazon S3 or Amazon Data Firehose. Log events in log groups in the Delivery class are kept in CloudWatch Logs for only one day. This log class doesn't offer rich CloudWatch Logs capabilities such as CloudWatch Logs Insights queries.<br>For details about the features supported by the Standard, Infrequent Access, and Essentials classes, see [Log classes](https://docs.aws.amazon.com/AmazonCloudWatch/latest/logs/CloudWatch_Logs_Log_Classes.html) |
| `logGroupArn` | string | no |  | The Amazon Resource Name (ARN) of the log group. This version of the ARN doesn't include a trailing `:*` after the log group name.<br>Use this version to refer to the ARN in the following situations:<br>- In the `logGroupIdentifier` input field in many CloudWatch Logs APIs.<br>- In the `resourceArn` field in tagging APIs<br>- In IAM policies, when specifying permissions for [TagResource](https://docs.aws.amazon.com/AmazonCloudWatchLogs/latest/APIReference/API_TagResource.html), [UntagResource](https://docs.aws.amazon.com/AmazonCloudWatchLogs/latest/APIReference/API_UntagResource.html), and [ListTagsForResource](https://docs.aws.amazon.com/AmazonCloudWatchLogs/latest/APIReference/API_ListTagsForResource.html). |
| `deletionProtectionEnabled` | boolean | no |  | Indicates whether deletion protection is enabled for this log group. When enabled, deletion protection blocks all deletion operations until it is explicitly disabled. |
| `bearerTokenAuthenticationEnabled` | boolean | no |  | Indicates whether bearer token authentication is enabled for this log group. When enabled, bearer token authentication is allowed on operations until it is explicitly disabled. |
| `retentionPolicyName` | string | no |  | The name of the account-level retention policy that determines the retention period of this log group. This field is returned only when an account-level retention policy applies to the log group. When it is returned, `retentionInDays` shows the retention period from that policy instead of the retention period set on the log group. If the policy specifies that log events never expire, `retentionInDays` is not returned. |

### LogGroupClass

- Kind: enum

| Value | Description |
|---|---|
| `STANDARD` |  |
| `INFREQUENT_ACCESS` |  |
| `DELIVERY` |  |
| `ESSENTIALS` |  |

### LogGroupField

- Kind: structure
- The fields contained in log events found by a `GetLogGroupFields` operation, along with the percentage of queried log events in which each field appears.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `name` | string | no |  | The name of a log field. |
| `percent` | integer | no | range 0..100; model default `0` | The percentage of log events queried that contained the field. |

### LogGroupImpact

- Kind: structure
- Describes the estimated effect of an account-level retention policy change on one log group.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `logGroupName` | string | no | length 1..512; pattern `^[\.\-_/#A-Za-z0-9]+$` | The name of the log group. |
| `currentRetention` | string | no | length 1..12 | The current effective retention period of the log group, in days. A value of `NEVER_EXPIRE` indicates that log events in the log group never expire. |
| `proposedRetention` | string | no | length 1..12 | The effective retention period of the log group, in days, after the change. A value of `NEVER_EXPIRE` indicates that log events in the log group would never expire. |
| `storedBytes` | long | no | range 0.. | The number of bytes stored in the log group. |

### LogGroupSummary

- Kind: structure
- This structure contains information about one log group in your account.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `logGroupName` | string | no | length 1..512; pattern `^[\.\-_/#A-Za-z0-9]+$` | The name of the log group. |
| `logGroupArn` | string | no |  | The Amazon Resource Name (ARN) of the log group. |
| `logGroupClass` | [LogGroupClass](shapes-1.md#loggroupclass) | no |  | The log group class for this log group. For details about the features supported by each log group class, see [Log classes](https://docs.aws.amazon.com/AmazonCloudWatch/latest/logs/CloudWatch_Logs_Log_Classes.html) |

### LogStream

- Kind: structure
- Represents a log stream, which is a sequence of log events from a single emitter of logs.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `logStreamName` | string | no | length 1..512; pattern `^[^:*]*$` | The name of the log stream. |
| `creationTime` | long | no | range 0.. | The creation time of the stream, expressed as the number of milliseconds after `Jan 1, 1970 00:00:00 UTC`. |
| `firstEventTimestamp` | long | no | range 0.. | The time of the first event, expressed as the number of milliseconds after `Jan 1, 1970 00:00:00 UTC`. |
| `lastEventTimestamp` | long | no | range 0.. | The time of the most recent log event in the log stream in CloudWatch Logs. This number is expressed as the number of milliseconds after `Jan 1, 1970 00:00:00 UTC`. The `lastEventTime` value updates on an eventual consistency basis. It typically updates in less than an hour from ingestion, but in rare situations might take longer. |
| `lastIngestionTime` | long | no | range 0.. | The ingestion time, expressed as the number of milliseconds after `Jan 1, 1970 00:00:00 UTC` The `lastIngestionTime` value updates on an eventual consistency basis. It typically updates in less than an hour after ingestion, but in rare situations might take longer. |
| `uploadSequenceToken` | string | no | length 1.. | The sequence token.<br>Important:<br>The sequence token is now ignored in `PutLogEvents` actions. `PutLogEvents` actions are always accepted regardless of receiving an invalid sequence token. You don't need to obtain `uploadSequenceToken` to use a `PutLogEvents` action. |
| `arn` | string | no |  | The Amazon Resource Name (ARN) of the log stream. |
| `storedBytes` | long | no | range 0..; deprecated: Starting on June 17, 2019, this parameter will be deprecated for log streams, and will be reported as zero. This change applies only to log streams. The storedBytes parameter for log groups is not affected. | The number of bytes stored.<br>Important: As of June 17, 2019, this parameter is no longer supported for log streams, and is always reported as zero. This change applies only to log streams. The `storedBytes` parameter for log groups is not affected. |

### LookupTable

- Kind: structure
- Contains metadata about a lookup table returned by `DescribeLookupTables`.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `lookupTableArn` | string | no |  | The ARN of the lookup table. |
| `lookupTableName` | string | no | length 1..256; pattern `^[a-zA-Z0-9_]+$` | The name of the lookup table. |
| `description` | string | no | length 0..1024 | The description of the lookup table. |
| `tableFields` | list<string> | no |  | The column headers from the first row of the CSV file. |
| `recordsCount` | long | no | range 0.. | The number of data rows in the lookup table, excluding the header row. |
| `sizeBytes` | long | no | range 0.. | The size of the lookup table in bytes. |
| `lastUpdatedTime` | long | no | range 0.. | The time when the lookup table was last updated, expressed as the number of milliseconds after `Jan 1, 1970 00:00:00 UTC`. |
| `kmsKeyId` | string | no | length 0..256 | The ARN of the KMS key used to encrypt the lookup table data, if applicable. |

### LookupTableConfiguration

- Kind: structure
- Configuration for a lookup table destination. Use it to automatically refresh a lookup table with query results on a schedule.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `tableName` | string | yes | length 1..256; pattern `^[a-zA-Z0-9_]+$` | The name of the lookup table to create or update with query results. The name can contain only alphanumeric characters and underscores. |
| `roleArn` | string | yes | length 1.. | The ARN of the IAM role that grants permissions to create or update the lookup table with query results. |
| `description` | string | no | length 0..1024 | A description of the lookup table. |
| `kmsKeyId` | string | no | length 0..256 | The ARN of the KMS key to use to encrypt the lookup table data. If you don't specify a key, the data is encrypted with an Amazon Web Services-owned key. |
| `tags` | map<string, string> | no | length 1..50 | Key-value pairs to associate with the lookup table for resource management and cost allocation. The service applies tags only during initial table creation. |

### LowerCaseString

- Kind: structure
- This processor converts a string to lowercase.<br>For more information about this processor including examples, see [lowerCaseString](https://docs.aws.amazon.com/AmazonCloudWatch/latest/logs/CloudWatch-Logs-Transformation-StringMutate.html#CloudWatch-Logs-Transformation-lowerCaseString) in the CloudWatch Logs User Guide.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `withKeys` | list<string> | yes | length 1..10 | The array caontaining the keys of the fields to convert to lowercase. |

### MalformedQueryException

- Kind: structure (error, client)
- The query string is not valid. Details about this error are displayed in a `QueryCompileError` object. For more information, see [QueryCompileError](https://docs.aws.amazon.com/AmazonCloudWatchLogs/latest/APIReference/API_QueryCompileError.html).<br>For more information about valid query syntax, see [CloudWatch Logs Insights Query Syntax](https://docs.aws.amazon.com/AmazonCloudWatch/latest/logs/CWL_QuerySyntax.html).

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `queryCompileError` | [QueryCompileError](shapes-1.md#querycompileerror) | no |  |  |
| `message` | string | no |  |  |

### MetricFilterMatchRecord

- Kind: structure
- Represents a matched event.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `eventNumber` | long | no | model default `0` | The event number. |
| `eventMessage` | string | no | length 1.. | The raw event data. |
| `extractedValues` | map<string, string> | no |  | The values extracted from the event data by the filter. |

### MoveKeyEntry

- Kind: structure
- This object defines one key that will be moved with the [moveKey](https://docs.aws.amazon.com/AmazonCloudWatch/latest/logs/CloudWatch-Logs-Transformation-JSONMutate.html#CloudWatch-Logs-Transformation-moveKeys) processor.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `source` | string | yes | length 1..128 | The key to move. |
| `target` | string | yes | length 1..128 | The key to move to. |
| `overwriteIfExists` | boolean | no | model default `false` | Specifies whether to overwrite the value if the destination key already exists. If you omit this, the default is `false`. |

### MoveKeys

- Kind: structure
- This processor moves a key from one field to another. The original key is deleted.<br>For more information about this processor including examples, see [moveKeys](https://docs.aws.amazon.com/AmazonCloudWatch/latest/logs/CloudWatch-Logs-Transformation-JSONMutate.html#CloudWatch-Logs-Transformation-moveKeys) in the CloudWatch Logs User Guide.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `entries` | list<[MoveKeyEntry](shapes-1.md#movekeyentry)> | yes | length 1..5 | An array of objects, where each object contains the information about one key to move. |

### OCSFVersion

- Kind: enum

| Value | Description |
|---|---|
| `V1.1` |  |
| `V1.5` |  |

### OpenSearchApplication

- Kind: structure
- This structure contains information about the OpenSearch Service application used for this integration. An OpenSearch Service application is the web application created by the integration with CloudWatch Logs. It hosts the vended logs dashboards.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `applicationEndpoint` | string | no | length 1..1024; pattern `^https://[\.\-_/#:A-Za-z0-9]+\.com$` | The endpoint of the application. |
| `applicationArn` | string | no |  | The Amazon Resource Name (ARN) of the application. |
| `applicationId` | string | no | length 1..256; pattern `^[\.\-_/#A-Za-z0-9]+$` | The ID of the application. |
| `status` | [OpenSearchResourceStatus](shapes-1.md#opensearchresourcestatus) | no |  | This structure contains information about the status of this OpenSearch Service resource. |

### OpenSearchCollection

- Kind: structure
- This structure contains information about the OpenSearch Service collection used for this integration. An OpenSearch Service collection is a logical grouping of one or more indexes that represent an analytics workload. For more information, see [Creating and managing OpenSearch Service Serverless collections](https://docs.aws.amazon.com/opensearch-service/latest/developerguide/serverless-collections.html).

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `collectionEndpoint` | string | no | length 1..1024; pattern `^https://[\.\-_/#:A-Za-z0-9]+\.com$` | The endpoint of the collection. |
| `collectionArn` | string | no |  | The ARN of the collection. |
| `status` | [OpenSearchResourceStatus](shapes-1.md#opensearchresourcestatus) | no |  | This structure contains information about the status of this OpenSearch Service resource. |

### OpenSearchDataAccessPolicy

- Kind: structure
- This structure contains information about the OpenSearch Service data access policy used for this integration. The access policy defines the access controls for the collection. This data access policy was automatically created as part of the integration setup. For more information about OpenSearch Service data access policies, see [Data access control for Amazon OpenSearch Serverless](https://docs.aws.amazon.com/opensearch-service/latest/developerguide/serverless-data-access.html) in the OpenSearch Service Developer Guide.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `policyName` | string | no | length 1..256; pattern `^[\.\-_/#A-Za-z0-9]+$` | The name of the data access policy. |
| `status` | [OpenSearchResourceStatus](shapes-1.md#opensearchresourcestatus) | no |  | This structure contains information about the status of this OpenSearch Service resource. |

### OpenSearchDataSource

- Kind: structure
- This structure contains information about the OpenSearch Service data source used for this integration. This data source was created as part of the integration setup. An OpenSearch Service data source defines the source and destination for OpenSearch Service queries. It includes the role required to execute queries and write to collections.<br>For more information about OpenSearch Service data sources , see [Creating OpenSearch Service data source integrations with Amazon S3.](https://docs.aws.amazon.com/opensearch-service/latest/developerguide/direct-query-s3-creating.html)

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `dataSourceName` | string | no | length 1..256; pattern `^[\.\-_/#A-Za-z0-9]+$` | The name of the OpenSearch Service data source. |
| `status` | [OpenSearchResourceStatus](shapes-1.md#opensearchresourcestatus) | no |  | This structure contains information about the status of this OpenSearch Service resource. |

### OpenSearchEncryptionPolicy

- Kind: structure
- This structure contains information about the OpenSearch Service encryption policy used for this integration. The encryption policy was created automatically when you created the integration. For more information, see [Encryption policies](https://docs.aws.amazon.com/opensearch-service/latest/developerguide/serverless-encryption.html#serverless-encryption-policies) in the OpenSearch Service Developer Guide.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `policyName` | string | no | length 1..256; pattern `^[\.\-_/#A-Za-z0-9]+$` | The name of the encryption policy. |
| `status` | [OpenSearchResourceStatus](shapes-1.md#opensearchresourcestatus) | no |  | This structure contains information about the status of this OpenSearch Service resource. |

### OpenSearchIntegrationDetails

- Kind: structure
- This structure contains complete information about one CloudWatch Logs integration. This structure is returned by a [GetIntegration](https://docs.aws.amazon.com/AmazonCloudWatchLogs/latest/APIReference/API_GetIntegration.html) operation.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `dataSource` | [OpenSearchDataSource](shapes-1.md#opensearchdatasource) | no |  | This structure contains information about the OpenSearch Service data source used for this integration. This data source was created as part of the integration setup. An OpenSearch Service data source defines the source and destination for OpenSearch Service queries. It includes the role required to execute queries and write to collections.<br>For more information about OpenSearch Service data sources , see [Creating OpenSearch Service data source integrations with Amazon S3.](https://docs.aws.amazon.com/opensearch-service/latest/developerguide/direct-query-s3-creating.html) |
| `application` | [OpenSearchApplication](shapes-1.md#opensearchapplication) | no |  | This structure contains information about the OpenSearch Service application used for this integration. An OpenSearch Service application is the web application that was created by the integration with CloudWatch Logs. It hosts the vended logs dashboards. |
| `collection` | [OpenSearchCollection](shapes-1.md#opensearchcollection) | no |  | This structure contains information about the OpenSearch Service collection used for this integration. This collection was created as part of the integration setup. An OpenSearch Service collection is a logical grouping of one or more indexes that represent an analytics workload. For more information, see [Creating and managing OpenSearch Service Serverless collections](https://docs.aws.amazon.com/opensearch-service/latest/developerguide/serverless-collections.html). |
| `workspace` | [OpenSearchWorkspace](shapes-1.md#opensearchworkspace) | no |  | This structure contains information about the OpenSearch Service workspace used for this integration. An OpenSearch Service workspace is the collection of dashboards along with other OpenSearch Service tools. This workspace was created automatically as part of the integration setup. For more information, see [Centralized OpenSearch user interface (Dashboards) with OpenSearch Service](https://docs.aws.amazon.com/opensearch-service/latest/developerguide/application.html). |
| `encryptionPolicy` | [OpenSearchEncryptionPolicy](shapes-1.md#opensearchencryptionpolicy) | no |  | This structure contains information about the OpenSearch Service encryption policy used for this integration. The encryption policy was created automatically when you created the integration. For more information, see [Encryption policies](https://docs.aws.amazon.com/opensearch-service/latest/developerguide/serverless-encryption.html#serverless-encryption-policies) in the OpenSearch Service Developer Guide. |
| `networkPolicy` | [OpenSearchNetworkPolicy](shapes-1.md#opensearchnetworkpolicy) | no |  | This structure contains information about the OpenSearch Service network policy used for this integration. The network policy assigns network access settings to collections. For more information, see [Network policies](https://docs.aws.amazon.com/opensearch-service/latest/developerguide/serverless-network.html#serverless-network-policies) in the OpenSearch Service Developer Guide. |
| `accessPolicy` | [OpenSearchDataAccessPolicy](shapes-1.md#opensearchdataaccesspolicy) | no |  | This structure contains information about the OpenSearch Service data access policy used for this integration. The access policy defines the access controls for the collection. This data access policy was automatically created as part of the integration setup. For more information about OpenSearch Service data access policies, see [Data access control for Amazon OpenSearch Serverless](https://docs.aws.amazon.com/opensearch-service/latest/developerguide/serverless-data-access.html) in the OpenSearch Service Developer Guide. |
| `lifecyclePolicy` | [OpenSearchLifecyclePolicy](shapes-1.md#opensearchlifecyclepolicy) | no |  | This structure contains information about the OpenSearch Service data lifecycle policy used for this integration. The lifecycle policy determines the lifespan of the data in the collection. It was automatically created as part of the integration setup.<br>For more information, see [Using data lifecycle policies with OpenSearch Service Serverless](https://docs.aws.amazon.com/opensearch-service/latest/developerguide/serverless-lifecycle.html) in the OpenSearch Service Developer Guide. |

### OpenSearchLifecyclePolicy

- Kind: structure
- This structure contains information about the OpenSearch Service data lifecycle policy used for this integration. The lifecycle policy determines the lifespan of the data in the collection. It was automatically created as part of the integration setup.<br>For more information, see [Using data lifecycle policies with OpenSearch Service Serverless](https://docs.aws.amazon.com/opensearch-service/latest/developerguide/serverless-lifecycle.html) in the OpenSearch Service Developer Guide.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `policyName` | string | no | length 1..256; pattern `^[\.\-_/#A-Za-z0-9]+$` | The name of the lifecycle policy. |
| `status` | [OpenSearchResourceStatus](shapes-1.md#opensearchresourcestatus) | no |  | This structure contains information about the status of this OpenSearch Service resource. |

### OpenSearchNetworkPolicy

- Kind: structure
- This structure contains information about the OpenSearch Service network policy used for this integration. The network policy assigns network access settings to collections. For more information, see [Network policies](https://docs.aws.amazon.com/opensearch-service/latest/developerguide/serverless-network.html#serverless-network-policies) in the OpenSearch Service Developer Guide.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `policyName` | string | no | length 1..256; pattern `^[\.\-_/#A-Za-z0-9]+$` | The name of the network policy. |
| `status` | [OpenSearchResourceStatus](shapes-1.md#opensearchresourcestatus) | no |  | This structure contains information about the status of this OpenSearch Service resource. |

### OpenSearchResourceConfig

- Kind: structure
- This structure contains configuration details about an integration between CloudWatch Logs and OpenSearch Service.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `kmsKeyArn` | string | no |  | To have the vended dashboard data encrypted with KMS instead of the CloudWatch Logs default encryption method, specify the ARN of the KMS key that you want to use. |
| `dataSourceRoleArn` | string | yes |  | Specify the ARN of an IAM role that CloudWatch Logs will use to create the integration. This role must have the permissions necessary to access the OpenSearch Service collection to be able to create the dashboards. For more information about the permissions needed, see [Permissions that the integration needs](https://docs.aws.amazon.com/AmazonCloudWatch/latest/logs/OpenSearch-Dashboards-CreateRole.html) in the CloudWatch Logs User Guide. |
| `dashboardViewerPrincipals` | list<string> | yes |  | Specify the ARNs of IAM roles and IAM users who you want to grant permission to for viewing the dashboards.<br>Important:<br>In addition to specifying these users here, you must also grant them the CloudWatchOpenSearchDashboardAccess IAM policy. For more information, see [IAM policies for users](https://docs.aws.amazon.com/AmazonCloudWatch/latest/logs/OpenSearch-Dashboards-UserRoles.html). |
| `applicationArn` | string | no |  | If you want to use an existing OpenSearch Service application for your integration with OpenSearch Service, specify it here. If you omit this, a new application will be created. |
| `retentionDays` | integer | yes | range 1..30 | Specify how many days that you want the data derived by OpenSearch Service to be retained in the index that the dashboard refers to. This also sets the maximum time period that you can choose when viewing data in the dashboard. Choosing a longer time frame will incur additional costs. |

### OpenSearchResourceStatus

- Kind: structure
- This structure contains information about the status of an OpenSearch Service resource.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `status` | [OpenSearchResourceStatusType](shapes-1.md#opensearchresourcestatustype) | no |  | The current status of this resource. |
| `statusMessage` | string | no | length 1.. | A message with additional information about the status of this resource. |

### OpenSearchResourceStatusType

- Kind: enum

| Value | Description |
|---|---|
| `ACTIVE` |  |
| `NOT_FOUND` |  |
| `ERROR` |  |

### OpenSearchWorkspace

- Kind: structure
- This structure contains information about the OpenSearch Service workspace used for this integration. An OpenSearch Service workspace is the collection of dashboards along with other OpenSearch Service tools. This workspace was created automatically as part of the integration setup. For more information, see [Centralized OpenSearch user interface (Dashboards) with OpenSearch Service](https://docs.aws.amazon.com/opensearch-service/latest/developerguide/application.html).

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `workspaceId` | string | no | length 1..256; pattern `^[\.\-_/#A-Za-z0-9]+$` | The ID of this workspace. |
| `status` | [OpenSearchResourceStatus](shapes-1.md#opensearchresourcestatus) | no |  | This structure contains information about the status of an OpenSearch Service resource. |

### OperationAbortedException

- Kind: structure (error, client)
- Multiple concurrent requests to update the same resource were in conflict.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `message` | string | no |  |  |

### OrderBy

- Kind: enum

| Value | Description |
|---|---|
| `LogStreamName` |  |
| `LastEventTime` |  |

### OutputFormat

- Kind: enum

| Value | Description |
|---|---|
| `json` |  |
| `plain` |  |
| `w3c` |  |
| `raw` |  |
| `parquet` |  |

### OutputLogEvent

- Kind: structure
- Represents a log event.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `timestamp` | long | no | range 0.. | The time the event occurred, expressed as the number of milliseconds after `Jan 1, 1970 00:00:00 UTC`. |
| `message` | string | no | length 1.. | The data contained in the log event. |
| `ingestionTime` | long | no | range 0.. | The time the event was ingested, expressed as the number of milliseconds after `Jan 1, 1970 00:00:00 UTC`. |

### ParseCloudfront

- Kind: structure
- This processor parses CloudFront vended logs, extract fields, and convert them into JSON format. Encoded field values are decoded. Values that are integers and doubles are treated as such. For more information about this processor including examples, see [parseCloudfront](https://docs.aws.amazon.com/AmazonCloudWatch/latest/logs/CloudWatch-Logs-Transformation-BuiltIn.html#CloudWatch-Logs-Transformation-parseCloudFront)<br>For more information about CloudFront log format, see [Configure and use standard logs (access logs)](https://docs.aws.amazon.com/AmazonCloudFront/latest/DeveloperGuide/AccessLogs.html).<br>If you use this processor, it must be the first processor in your transformer.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `source` | string | no | length 1..128 | Omit this parameter and the whole log message will be processed by this processor. No other value than `@message` is allowed for `source`. |

### ParseJSON

- Kind: structure
- This processor parses log events that are in JSON format. It can extract JSON key-value pairs and place them under a destination that you specify.<br>Additionally, because you must have at least one parse-type processor in a transformer, you can use `ParseJSON` as that processor for JSON-format logs, so that you can also apply other processors, such as mutate processors, to these logs.<br>For more information about this processor including examples, see [parseJSON](https://docs.aws.amazon.com/AmazonCloudWatch/latest/logs/CloudWatch-Logs-Transformation-Configurable.html#CloudWatch-Logs-Transformation-parseJSON) in the CloudWatch Logs User Guide.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `source` | string | no | length 1..128 | Path to the field in the log event that will be parsed. Use dot notation to access child fields. For example, `store.book` |
| `destination` | string | no | length 1..128 | The location to put the parsed key value pair into. If you omit this parameter, it is placed under the root node. |

### ParseKeyValue

- Kind: structure
- This processor parses a specified field in the original log event into key-value pairs.<br>For more information about this processor including examples, see [parseKeyValue](https://docs.aws.amazon.com/AmazonCloudWatch/latest/logs/CloudWatch-Logs-Transformation-Configurable.html#CloudWatch-Logs-Transformation-parseKeyValue) in the CloudWatch Logs User Guide.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `source` | string | no | length 1..128 | Path to the field in the log event that will be parsed. Use dot notation to access child fields. For example, `store.book` |
| `destination` | string | no | length 1..128 | The destination field to put the extracted key-value pairs into |
| `fieldDelimiter` | string | no | length 1..128 | The field delimiter string that is used between key-value pairs in the original log events. If you omit this, the ampersand `&` character is used. |
| `keyValueDelimiter` | string | no | length 1..128 | The delimiter string to use between the key and value in each pair in the transformed log event.<br>If you omit this, the equal `=` character is used. |
| `keyPrefix` | string | no | length 1..128 | If you want to add a prefix to all transformed keys, specify it here. |
| `nonMatchValue` | string | no | length 1..128 | A value to insert into the value field in the result, when a key-value pair is not successfully split. |
| `overwriteIfExists` | boolean | no | model default `false` | Specifies whether to overwrite the value if the destination key already exists. If you omit this, the default is `false`. |

### ParsePostgres

- Kind: structure
- Use this processor to parse RDS for PostgreSQL vended logs, extract fields, and and convert them into a JSON format. This processor always processes the entire log event message. For more information about this processor including examples, see [parsePostGres](https://docs.aws.amazon.com/AmazonCloudWatch/latest/logs/CloudWatch-Logs-Transformation-BuiltIn.html#CloudWatch-Logs-Transformation-parsePostGres).<br>For more information about RDS for PostgreSQL log format, see [RDS for PostgreSQL database log filesTCP flag sequence](https://docs.aws.amazon.com/AmazonRDS/latest/UserGuide/USER_LogAccess.Concepts.PostgreSQL.html#USER_LogAccess.Concepts.PostgreSQL.Log_Format.log-line-prefix).<br>Important:<br>If you use this processor, it must be the first processor in your transformer.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `source` | string | no | length 1..128 | Omit this parameter and the whole log message will be processed by this processor. No other value than `@message` is allowed for `source`. |

### ParseRoute53

- Kind: structure
- Use this processor to parse Route 53 vended logs, extract fields, and and convert them into a JSON format. This processor always processes the entire log event message. For more information about this processor including examples, see [parseRoute53](https://docs.aws.amazon.com/AmazonCloudWatch/latest/logs/CloudWatch-Logs-Transformation-BuiltIn.html#CloudWatch-Logs-Transformation-parseRoute53).<br>Important:<br>If you use this processor, it must be the first processor in your transformer.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `source` | string | no | length 1..128 | Omit this parameter and the whole log message will be processed by this processor. No other value than `@message` is allowed for `source`. |

### ParseToOCSF

- Kind: structure
- This processor converts logs into [Open Cybersecurity Schema Framework (OCSF)](https://ocsf.io) events.<br>For more information about this processor including examples, see [parseToOCSF](https://docs.aws.amazon.com/AmazonCloudWatch/latest/logs/CloudWatch-Logs-Transformation-parseToOCSF.html) in the CloudWatch Logs User Guide.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `source` | string | no | length 1..128 | The path to the field in the log event that you want to parse. If you omit this value, the whole log message is parsed. |
| `eventSource` | [EventSource](shapes-1.md#eventsource) | yes |  | Specify the service or process that produces the log events that will be converted with this processor. |
| `ocsfVersion` | [OCSFVersion](shapes-1.md#ocsfversion) | yes |  | Specify which version of the OCSF schema to use for the transformed log events. |
| `mappingVersion` | string | no | length 1..10; pattern `^\d+\.\d+(\.\d+)?$` | The version of the OCSF mapping to use for parsing log data. |

### ParseVPC

- Kind: structure
- Use this processor to parse Amazon VPC vended logs, extract fields, and and convert them into a JSON format. This processor always processes the entire log event message.<br>This processor doesn't support custom log formats, such as NAT gateway logs. For more information about custom log formats in Amazon VPC, see [parseVPC](https://docs.aws.amazon.com/vpc/latest/userguide/flow-logs-records-examples.html#flow-log-example-tcp-flag) For more information about this processor including examples, see [parseVPC](https://docs.aws.amazon.com/AmazonCloudWatch/latest/logs/CloudWatch-Logs-Transformation-BuiltIn.html#CloudWatch-Logs-Transformation-parseVPC).<br>Important:<br>If you use this processor, it must be the first processor in your transformer.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `source` | string | no | length 1..128 | Omit this parameter and the whole log message will be processed by this processor. No other value than `@message` is allowed for `source`. |

### ParseWAF

- Kind: structure
- Use this processor to parse WAF vended logs, extract fields, and and convert them into a JSON format. This processor always processes the entire log event message. For more information about this processor including examples, see [parseWAF](https://docs.aws.amazon.com/AmazonCloudWatch/latest/logs/CloudWatch-Logs-Transformation-BuiltIn.html#CloudWatch-Logs-Transformation-parseWAF).<br>For more information about WAF log format, see [Log examples for web ACL traffic](https://docs.aws.amazon.com/waf/latest/developerguide/logging-examples.html).<br>Important:<br>If you use this processor, it must be the first processor in your transformer.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `source` | string | no | length 1..128 | Omit this parameter and the whole log message will be processed by this processor. No other value than `@message` is allowed for `source`. |

### PatternToken

- Kind: structure
- A structure that contains information about one pattern token related to an anomaly.<br>For more information about patterns and tokens, see [CreateLogAnomalyDetector](https://docs.aws.amazon.com/AmazonCloudWatchLogs/latest/APIReference/API_CreateLogAnomalyDetector.html).

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `dynamicTokenPosition` | integer | no | model default `0` | For a dynamic token, this indicates where in the pattern that this token appears, related to other dynamic tokens. The dynamic token that appears first has a value of `1`, the one that appears second is `2`, and so on. |
| `isDynamic` | boolean | no |  | Specifies whether this is a dynamic token. |
| `tokenString` | string | no | length 1.. | The string represented by this token. If this is a dynamic token, the value will be `<*>` |
| `enumerations` | map<string, long> | no |  | Contains the values found for a dynamic token, and the number of times each value was found. |
| `inferredTokenName` | string | no | length 1.. | A name that CloudWatch Logs assigned to this dynamic token to make the pattern more readable. The string part of the `inferredTokenName` gives you a clearer idea of the content of this token. The number part of the `inferredTokenName` shows where in the pattern this token appears, compared to other dynamic tokens. CloudWatch Logs assigns the string part of the name based on analyzing the content of the log events that contain it.<br>For example, an inferred token name of `IPAddress-3` means that the token represents an IP address, and this token is the third dynamic token in the pattern. |

### Policy

- Kind: structure
- A structure that contains information about one delivery destination policy.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `deliveryDestinationPolicy` | string | no | length 1..51200 | The contents of the delivery destination policy. |

### PolicyScope

- Kind: enum

| Value | Description |
|---|---|
| `ACCOUNT` |  |
| `RESOURCE` |  |

### PolicyType

- Kind: enum

| Value | Description |
|---|---|
| `DATA_PROTECTION_POLICY` |  |
| `SUBSCRIPTION_FILTER_POLICY` |  |
| `FIELD_INDEX_POLICY` |  |
| `TRANSFORMER_POLICY` |  |
| `METRIC_EXTRACTION_POLICY` |  |
| `RETENTION_POLICY` |  |

### QueryCompileError

- Kind: structure
- Reserved.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `location` | [QueryCompileErrorLocation](shapes-1.md#querycompileerrorlocation) | no |  | Reserved. |
| `message` | string | no |  | Reserved. |

### QueryCompileErrorLocation

- Kind: structure
- Reserved.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `startCharOffset` | integer | no |  | Reserved. |
| `endCharOffset` | integer | no |  | Reserved. |

### QueryDefinition

- Kind: structure
- This structure contains details about a saved CloudWatch Logs Insights query definition.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `queryLanguage` | [QueryLanguage](shapes-1.md#querylanguage) | no |  | The query language used for this query. For more information about the query languages that CloudWatch Logs supports, see [Supported query languages](https://docs.aws.amazon.com/AmazonCloudWatch/latest/logs/CWL_AnalyzeLogData_Languages.html). |
| `queryDefinitionId` | string | no | length 1..256 | The unique ID of the query definition. |
| `name` | string | no | length 1..255 | The name of the query definition. |
| `queryString` | string | no | length 1..10000 | The query string to use for this definition. For more information, see [CloudWatch Logs Insights Query Syntax](https://docs.aws.amazon.com/AmazonCloudWatch/latest/logs/CWL_QuerySyntax.html). |
| `lastModified` | long | no | range 0.. | The date that the query definition was most recently modified. |
| `logGroupNames` | list<string> | no |  | If this query definition contains a list of log groups that it is limited to, that list appears here. |
| `parameters` | list<[QueryParameter](shapes-1.md#queryparameter)> | no | length 0..20 | If this query definition contains a list of query parameters that define placeholder variables for the query string, that list appears here. |

### QueryInfo

- Kind: structure
- Information about one CloudWatch Logs Insights query that matches the request in a `DescribeQueries` operation.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `queryLanguage` | [QueryLanguage](shapes-1.md#querylanguage) | no |  | The query language used for this query. For more information about the query languages that CloudWatch Logs supports, see [Supported query languages](https://docs.aws.amazon.com/AmazonCloudWatch/latest/logs/CWL_AnalyzeLogData_Languages.html). |
| `queryId` | string | no | length 1..256 | The unique ID number of this query. |
| `queryString` | string | no | length 0..10000 | The query string used in this query. |
| `status` | [QueryStatus](shapes-1.md#querystatus) | no |  | The status of this query. Possible values are `Cancelled`, `Complete`, `Failed`, `Running`, `Scheduled`, and `Unknown`. |
| `createTime` | long | no | range 0.. | The date and time that this query was created. |
| `logGroupName` | string | no | length 1..512; pattern `^[\.\-_/#A-Za-z0-9]+$` | The name of the log group scanned by this query. |
| `queryDuration` | long | no |  | The duration in milliseconds that the query took to execute. |
| `bytesScanned` | double | no |  | The total number of bytes scanned by the query. This indicates the cost associated with the query. |
| `userIdentity` | string | no | length 1..2048 | The ARN of the user who ran the query. |

### QueryLanguage

- Kind: enum

| Value | Description |
|---|---|
| `CWLI` |  |
| `SQL` |  |
| `PPL` |  |

### QueryParameter

- Kind: structure
- This structure defines a query parameter for a saved CloudWatch Logs Insights query definition. Query parameters are supported only for Logs Insights QL queries. They are placeholder variables that you can reference in a query string using the `{{parameterName}}` syntax. Each parameter can include a default value and a description.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `name` | string | yes | length 1..128; pattern `^[a-zA-Z_][a-zA-Z0-9_]*$` | The name of the query parameter. A query parameter name must start with a letter or underscore, and contain only letters, digits, and underscores. |
| `defaultValue` | string | no | length 0..1024 | The default value to use for this query parameter if no value is supplied at execution time. |
| `description` | string | no | length 0..512 | A description of the query parameter that explains its purpose or expected values. |

### QueryStatistics

- Kind: structure
- Contains the number of log events scanned by the query, the number of log events that matched the query criteria, and the total number of bytes in the log events that were scanned.<br>If the query involved log groups that have field index policies, the estimated number of skipped log events and the total bytes of those skipped log events are included. Using field indexes to skip log events in queries reduces scan volume and improves performance. For more information, see [Create field indexes to improve query performance and reduce scan volume](https://docs.aws.amazon.com/AmazonCloudWatch/latest/logs/CloudWatchLogs-Field-Indexing.html).

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `recordsMatched` | double | no | model default `0` | The number of log events that matched the query string. |
| `recordsScanned` | double | no | model default `0` | The total number of log events scanned during the query. |
| `estimatedRecordsSkipped` | double | no | model default `0` | An estimate of the number of log events that were skipped when processing this query, because the query contained an indexed field. Skipping these entries lowers query costs and improves the query performance time. For more information about field indexes, see [PutIndexPolicy](https://docs.aws.amazon.com/AmazonCloudWatchLogs/latest/APIReference/API_PutIndexPolicy.html). |
| `bytesScanned` | double | no | model default `0` | The total number of bytes in the log events scanned during the query. |
| `estimatedBytesSkipped` | double | no | model default `0` | An estimate of the number of bytes in the log events that were skipped when processing this query, because the query contained an indexed field. Skipping these entries lowers query costs and improves the query performance time. For more information about field indexes, see [PutIndexPolicy](https://docs.aws.amazon.com/AmazonCloudWatchLogs/latest/APIReference/API_PutIndexPolicy.html). |
| `logGroupsScanned` | double | no | model default `0` | The number of log groups that were scanned by this query. |
| `resultCount` | double | no | model default `0` | The number of rows in the final query result set. This value represents the total number of output rows across all pages. For queries that include post-aggregation filters (such as `stats count(*) by field \| filter count > threshold`), this value might be less than `recordsMatched`. It reflects only the rows that survived all operations in the query. |

### QueryStatus

- Kind: enum

| Value | Description |
|---|---|
| `Scheduled` |  |
| `Running` |  |
| `Complete` |  |
| `Failed` |  |
| `Cancelled` |  |
| `Timeout` |  |
| `Unknown` |  |

### RecordField

- Kind: structure
- A structure that represents a valid record field header and whether it is mandatory.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `name` | string | no | length 1..64 | The name to use when specifying this record field in a [CreateDelivery](https://docs.aws.amazon.com/AmazonCloudWatchLogs/latest/APIReference/API_CreateDelivery.html) or [UpdateDeliveryConfiguration](https://docs.aws.amazon.com/AmazonCloudWatchLogs/latest/APIReference/API_UpdateDeliveryConfiguration.html) operation. |
| `mandatory` | boolean | no |  | If this is `true`, the record field must be present in the `recordFields` parameter provided to a [CreateDelivery](https://docs.aws.amazon.com/AmazonCloudWatchLogs/latest/APIReference/API_CreateDelivery.html) or [UpdateDeliveryConfiguration](https://docs.aws.amazon.com/AmazonCloudWatchLogs/latest/APIReference/API_UpdateDeliveryConfiguration.html) operation. |

### RejectedEntityInfo

- Kind: structure
- If an entity is rejected when a `PutLogEvents` request was made, this includes details about the reason for the rejection.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `errorType` | [EntityRejectionErrorType](shapes-1.md#entityrejectionerrortype) | yes |  | The type of error that caused the rejection of the entity when calling `PutLogEvents`. |

### RejectedLogEventsInfo

- Kind: structure
- Represents the rejected events.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `tooNewLogEventStartIndex` | integer | no |  | The index of the first log event that is too new. This field is inclusive. |
| `tooOldLogEventEndIndex` | integer | no |  | The index of the last log event that is too old. This field is exclusive. |
| `expiredLogEventEndIndex` | integer | no |  | The expired log events. |

### RenameKeyEntry

- Kind: structure
- This object defines one key that will be renamed with the [renameKey](https://docs.aws.amazon.com/AmazonCloudWatch/latest/logs/CloudWatch-Logs-Transformation-JSONMutate.html#CloudWatch-Logs-Transformation-renameKeys) processor.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `key` | string | yes | length 1..128 | The key to rename |
| `renameTo` | string | yes | length 1..128 | The string to use for the new key name |
| `overwriteIfExists` | boolean | no | model default `false` | Specifies whether to overwrite the existing value if the destination key already exists. The default is `false` |

### RenameKeys

- Kind: structure
- Use this processor to rename keys in a log event.<br>For more information about this processor including examples, see [renameKeys](https://docs.aws.amazon.com/AmazonCloudWatch/latest/logs/CloudWatch-Logs-Transformation-JSONMutate.html#CloudWatch-Logs-Transformation-renameKeys) in the CloudWatch Logs User Guide.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `entries` | list<[RenameKeyEntry](shapes-1.md#renamekeyentry)> | yes | length 1..5 | An array of `RenameKeyEntry` objects, where each object contains the information about a single key to rename. |

## Notes

- Source: https://github.com/aws/api-models-aws/blob/b62fee37db08daa9e8155b8217b59c755bf40ea0/models/cloudwatch-logs/service/2014-03-28/cloudwatch-logs-2014-03-28.json (api-models-aws commit `b62fee37db08daa9e8155b8217b59c755bf40ea0`, 2026-12-22).
- Deprecated: members of the data type `LogStream`: `storedBytes` is marked deprecated in the Smithy model (`smithy.api#deprecated`, message "Starting on June 17, 2019, this parameter will be deprecated for log streams, and will be reported as zero. This change applies only to log streams. The storedBytes parameter for log groups is not affected.").

## Related

- [README](README.md)
