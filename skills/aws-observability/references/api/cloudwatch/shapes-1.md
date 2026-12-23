---
source: https://github.com/aws/api-models-aws/blob/b62fee37db08daa9e8155b8217b59c755bf40ea0/models/cloudwatch/service/2010-08-01/cloudwatch-2010-08-01.json
---

# Amazon CloudWatch data types (cloudwatch)

## Signature / Usage

Structures, unions, enums and errors referenced by the operations of `cloudwatch`.

Snippet taken from https://github.com/aws/api-models-aws/blob/b62fee37db08daa9e8155b8217b59c755bf40ea0/models/cloudwatch/service/2010-08-01/cloudwatch-2010-08-01.json#L9140-L9146 (shape `SlidingWindow`, lines 9140-9146 of the model file, verbatim):

```json
    "com.amazonaws.cloudwatch#SlidingWindow": {
      "type": "structure",
      "members": {},
      "traits": {
        "smithy.api#documentation": "<p>An evaluation window that advances each time the alarm is evaluated, forming a rolling\n            time window. This is the default evaluation window. A sliding window has no additional\n            configuration options.</p>\n         <p>Choose a sliding window when you need the fastest detection and the calendar\n            boundaries of the data don't matter, such as for continuous performance, latency, or\n            resource-exhaustion monitoring.</p>"
      }
    },
```

## Options / Props

### ActionConfiguration

- Kind: structure
- Settings that change the content of the notifications and events that an alarm sends when its state changes. These settings apply to the alarm's actions, whichever state triggers them.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `AlarmTagsPropagation` | [AlarmTagsPropagation](shapes-1.md#alarmtagspropagation) | no |  | Settings for including the alarm's tags in its action notifications and state-change events. |

### ActionsSuppressedBy

- Kind: enum

| Value | Description |
|---|---|
| `WaitPeriod` |  |
| `ExtensionPeriod` |  |
| `Alarm` |  |

### AlarmContributor

- Kind: structure
- Represents an individual contributor to a multi-timeseries alarm, containing information about a specific time series and its contribution to the alarm's state.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `ContributorId` | string | yes | length 1..16 | The unique identifier for this alarm contributor. |
| `ContributorAttributes` | map<string, string> | yes | length 0..150 | A map of attributes that describe the contributor, such as metric dimensions and other identifying characteristics. |
| `StateReason` | string | yes | length 0..1023 | An explanation for the contributor's current state, providing context about why it is in its current condition. |
| `StateTransitionedTimestamp` | timestamp | no |  | The timestamp when the contributor last transitioned to its current state. |

### AlarmHistoryItem

- Kind: structure
- Represents the history of a specific alarm.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `AlarmName` | string | no | length 1..255 | The descriptive name for the alarm. |
| `AlarmContributorId` | string | no | length 1..16 | The unique identifier of the alarm contributor associated with this history item, if applicable. |
| `AlarmType` | [AlarmType](shapes-1.md#alarmtype) | no |  | The type of alarm, either metric alarm or composite alarm. |
| `Timestamp` | timestamp | no |  | The time stamp for the alarm history item. |
| `HistoryItemType` | [HistoryItemType](shapes-1.md#historyitemtype) | no |  | The type of alarm history item. |
| `HistorySummary` | string | no | length 1..255 | A summary of the alarm history, in text format. |
| `HistoryData` | string | no | length 1..4095 | Data about the alarm, in JSON format. |
| `AlarmContributorAttributes` | map<string, string> | no | length 0..150 | A map of attributes that describe the alarm contributor associated with this history item, providing context about the contributor's characteristics at the time of the event. |

### AlarmMuteRuleStatus

- Kind: enum

| Value | Description |
|---|---|
| `SCHEDULED` |  |
| `ACTIVE` |  |
| `EXPIRED` |  |

### AlarmMuteRuleSummary

- Kind: structure
- Summary information about an alarm mute rule, including its name, status, and configuration details.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `AlarmMuteRuleArn` | string | no | length 1..1600 | The Amazon Resource Name (ARN) of the alarm mute rule. |
| `ExpireDate` | timestamp | no |  | The date and time when the mute rule expires and is no longer evaluated. This field is only present if an expiration date was configured. |
| `Status` | [AlarmMuteRuleStatus](shapes-1.md#alarmmuterulestatus) | no |  | The current status of the alarm mute rule. Valid values are `SCHEDULED`, `ACTIVE`, or `EXPIRED`. |
| `MuteType` | string | no |  | Indicates whether the mute rule is one-time or recurring. Valid values are `ONE_TIME` or `RECURRING`. |
| `LastUpdatedTimestamp` | timestamp | no |  | The date and time when the mute rule was last updated. |

### AlarmPromQLCriteria

- Kind: structure
- Contains the configuration that determines how a PromQL alarm evaluates its contributors, including the query to run and the durations that define when contributors transition between states.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Query` | string | yes | length 1..10000 | The PromQL query that the alarm evaluates. The query must return a result of vector type. Each entry in the vector result represents an alarm contributor. |
| `PendingPeriod` | integer | no | range 0..86400 | The duration, in seconds, that a contributor must be continuously breaching before it transitions to the `ALARM` state. |
| `RecoveryPeriod` | integer | no | range 0..86400 | The duration, in seconds, that a contributor must continuously not be breaching before it transitions back to the `OK` state. |

### AlarmTagsPropagation

- Kind: structure
- Includes the alarm's tags in the notifications that the alarm sends to Amazon SNS topics and Lambda functions. The tags are also included in the alarm's state-change events in Amazon EventBridge. Other types of alarm actions don't receive the tags.<br>By default, the alarm's tags aren't included.<br>Use this to route or filter notifications and events by tag, such as by team or environment. You can also use it to read the alarm's tags without looking them up separately.<br>To limit which tags are included, specify either `IncludedTagKeys` or `ExcludedTagKeys`. You can't specify both. If you specify neither, all of the alarm's tags are included. This includes tags that you add to the alarm later.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Enabled` | boolean | yes |  | Set to `true` to include the alarm's tags. Set to `false` to stop including them.<br>When this is `true`, you must have the `cloudwatch:ListTagsForResource` permission on the alarm to create or update it. |
| `IncludedTagKeys` | list<string> | no | length 1..50 | The tag keys to include. Only the alarm's tags with these keys are included.<br>You can specify 1 to 50 tag keys. Each tag key must be 1 to 128 characters long.<br>You can't specify both `IncludedTagKeys` and `ExcludedTagKeys`. |
| `ExcludedTagKeys` | list<string> | no | length 1..50 | The tag keys to exclude. All of the alarm's tags except those with these keys are included.<br>You can specify 1 to 50 tag keys. Each tag key must be 1 to 128 characters long.<br>You can't specify both `IncludedTagKeys` and `ExcludedTagKeys`. |

### AlarmType

- Kind: enum

| Value | Description |
|---|---|
| `CompositeAlarm` |  |
| `MetricAlarm` |  |
| `LogAlarm` |  |

### AnomalyDetector

- Kind: structure
- An anomaly detection model associated with a particular CloudWatch metric, statistic, or metric math expression. You can use the model to display a band of expected, normal values when the metric is graphed.<br>If you have enabled unified cross-account observability, and this account is a monitoring account, the metric can be in the same account or a source account.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `AnomalyDetectorId` | string | no | length 1..128; pattern `^[A-Za-z0-9_./:%()+-]+$` | The unique identifier of the anomaly detector.<br>Note:<br>The identifier does not restrict access to a specific anomaly detector in an IAM policy. Permissions for anomaly detector operations apply to all anomaly detectors in the account. |
| `Namespace` | string | no | length 1..255; pattern `^[^:]`; deprecated: Use SingleMetricAnomalyDetector.Namespace property. | The namespace of the metric associated with the anomaly detection model. |
| `MetricName` | string | no | length 1..255; deprecated: Use SingleMetricAnomalyDetector.MetricName property. | The name of the metric associated with the anomaly detection model. |
| `Dimensions` | list<[Dimension](shapes-1.md#dimension)> | no | length 0..30; deprecated: Use SingleMetricAnomalyDetector.Dimensions property. | The metric dimensions associated with the anomaly detection model. |
| `Stat` | string | no | length 0..50; pattern `^(SampleCount\|Average\|Sum\|Minimum\|Maximum\|IQM\|(p\|tc\|tm\|ts\|wm)(\d{1,2}(\.\d{0,10})?\|100)\|[ou]\d+(\.\d*)?)(_E\|_L\|_H)?\|(TM\|TC\|TS\|WM)\(((((\d{1,2})(\.\d{0,10})?\|100(\.0{0,10})?)%)?:((\d{1,2})(\.\d{0,10})?\|100(\.0{0,10})?)%\|((\d{1,2})(\.\d{0,10})?\|100(\.0{0,10})?)%:(((\d{1,2})(\.\d{0,10})?\|100(\.0{0,10})?)%)?)\)\|(TM\|TC\|TS\|WM\|PR)\(((\d+(\.\d{0,10})?\|(\d+(\.\d{0,10})?[Ee][+-]?\d+)):((\d+(\.\d{0,10})?\|(\d+(\.\d{0,10})?[Ee][+-]?\d+)))?\|((\d+(\.\d{0,10})?\|(\d+(\.\d{0,10})?[Ee][+-]?\d+)))?:(\d+(\.\d{0,10})?\|(\d+(\.\d{0,10})?[Ee][+-]?\d+)))\)$`; deprecated: Use SingleMetricAnomalyDetector.Stat property. | The statistic associated with the anomaly detection model. |
| `Configuration` | [AnomalyDetectorConfiguration](shapes-1.md#anomalydetectorconfiguration) | no |  | The configuration specifies details about how the anomaly detection model is to be trained, including time ranges to exclude from use for training the model, and the time zone to use for the metric. |
| `StateValue` | [AnomalyDetectorStateValue](shapes-1.md#anomalydetectorstatevalue) | no |  | The current status of the anomaly detector's training. |
| `MetricCharacteristics` | [MetricCharacteristics](shapes-1.md#metriccharacteristics) | no |  | This object includes parameters that you can use to provide information about your metric to CloudWatch to help it build more accurate anomaly detection models. Currently, it includes the `PeriodicSpikes` parameter. |
| `SingleMetricAnomalyDetector` | [SingleMetricAnomalyDetector](shapes-1.md#singlemetricanomalydetector) | no |  | The CloudWatch metric and statistic for this anomaly detector. |
| `MetricMathAnomalyDetector` | [MetricMathAnomalyDetector](shapes-1.md#metricmathanomalydetector) | no |  | The CloudWatch metric math expression for this anomaly detector. |

### AnomalyDetectorAdaptationSpeed

- Kind: enum

| Value | Description |
|---|---|
| `FAST` |  |
| `NORMAL` |  |
| `SLOW` |  |

### AnomalyDetectorConfiguration

- Kind: structure
- The configuration specifies details about how the anomaly detection model is to be trained, including time ranges to exclude from use for training the model and the time zone to use for the metric.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `ExcludedTimeRanges` | list<[Range](shapes-1.md#range)> | no |  | An array of time ranges to exclude from use when the anomaly detection model is trained. Use this to make sure that events that could cause unusual values for the metric, such as deployments, aren't used when CloudWatch creates the model. |
| `MetricTimezone` | string | no | length 0..50; pattern `.*` | The time zone to use for the metric. This is useful to enable the model to automatically account for daylight savings time changes if the metric is sensitive to such time changes.<br>To specify a time zone, use the name of the time zone as specified in the standard tz database. For more information, see [tz database](https://en.wikipedia.org/wiki/Tz_database). |
| `AdaptationSpeed` | [AnomalyDetectorAdaptationSpeed](shapes-1.md#anomalydetectoradaptationspeed) | no |  | The speed at which the anomaly detection model adapts to sustained changes in the metric's baseline. Faster adaptation lets the model track shifting workloads sooner, but increases the chance that the model treats a real, lasting change as normal.<br>Valid values:<br>- `FAST` - The model adapts quickly to sustained changes in the baseline.<br>- `NORMAL` - The model adapts at a moderate pace. This is the default value.<br>- `SLOW` - The model adapts slowly, reducing the risk of treating a real change as normal. |
| `OutlierFilteringStrength` | [AnomalyDetectorOutlierFilteringStrength](shapes-1.md#anomalydetectoroutlierfilteringstrength) | no |  | The aggressiveness with which CloudWatch filters outliers from the metric data that the anomaly detection model uses. Stronger filtering excludes more extreme values, which can produce a tighter band of expected values but may also suppress legitimate spikes.<br>Valid values:<br>- `MINIMAL` - Excludes only the most extreme outliers.<br>- `MODERATE` - Excludes a moderate range of outliers. This is the default value.<br>- `STRICT` - Excludes a wider range of outliers, which can suppress legitimate spikes. |

### AnomalyDetectorOutlierFilteringStrength

- Kind: enum

| Value | Description |
|---|---|
| `MINIMAL` |  |
| `MODERATE` |  |
| `STRICT` |  |

### AnomalyDetectorStateValue

- Kind: enum

| Value | Description |
|---|---|
| `PENDING_TRAINING` |  |
| `TRAINED_INSUFFICIENT_DATA` |  |
| `TRAINED` |  |

### AnomalyDetectorType

- Kind: enum

| Value | Description |
|---|---|
| `SINGLE_METRIC` |  |
| `METRIC_MATH` |  |

### ComparisonOperator

- Kind: enum

| Value | Description |
|---|---|
| `GreaterThanOrEqualToThreshold` |  |
| `GreaterThanThreshold` |  |
| `LessThanThreshold` |  |
| `LessThanOrEqualToThreshold` |  |
| `LessThanLowerOrGreaterThanUpperThreshold` |  |
| `LessThanLowerThreshold` |  |
| `GreaterThanUpperThreshold` |  |

### CompositeAlarm

- Kind: structure
- The details about a composite alarm.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `ActionsEnabled` | boolean | no |  | Indicates whether actions should be executed during any changes to the alarm state. |
| `AlarmActions` | list<string> | no | length 0..5 | The actions to execute when this alarm transitions to the ALARM state from any other state. Each action is specified as an Amazon Resource Name (ARN). |
| `AlarmArn` | string | no | length 1..1600 | The Amazon Resource Name (ARN) of the alarm. |
| `AlarmConfigurationUpdatedTimestamp` | timestamp | no |  | The time stamp of the last update to the alarm configuration. |
| `AlarmDescription` | string | no | length 0..1024 | The description of the alarm. |
| `AlarmName` | string | no | length 1..255 | The name of the alarm. |
| `AlarmRule` | string | no | length 1..10240 | The rule that this alarm uses to evaluate its alarm state. |
| `InsufficientDataActions` | list<string> | no | length 0..5 | The actions to execute when this alarm transitions to the INSUFFICIENT_DATA state from any other state. Each action is specified as an Amazon Resource Name (ARN). |
| `OKActions` | list<string> | no | length 0..5 | The actions to execute when this alarm transitions to the OK state from any other state. Each action is specified as an Amazon Resource Name (ARN). |
| `StateReason` | string | no | length 0..1023 | An explanation for the alarm state, in text format. |
| `StateReasonData` | string | no | length 0..4000 | An explanation for the alarm state, in JSON format. |
| `StateUpdatedTimestamp` | timestamp | no |  | Tracks the timestamp of any state update, even if `StateValue` doesn't change. |
| `StateValue` | [StateValue](shapes-1.md#statevalue) | no |  | The state value for the alarm. |
| `StateTransitionedTimestamp` | timestamp | no |  | The timestamp of the last change to the alarm's `StateValue`. |
| `ActionsSuppressedBy` | [ActionsSuppressedBy](shapes-1.md#actionssuppressedby) | no |  | When the value is `ALARM`, it means that the actions are suppressed because the suppressor alarm is in `ALARM` When the value is `WaitPeriod`, it means that the actions are suppressed because the composite alarm is waiting for the suppressor alarm to go into into the `ALARM` state. The maximum waiting time is as specified in `ActionsSuppressorWaitPeriod`. After this time, the composite alarm performs its actions. When the value is `ExtensionPeriod`, it means that the actions are suppressed because the composite alarm is waiting after the suppressor alarm went out of the `ALARM` state. The maximum waiting time is as specified in `ActionsSuppressorExtensionPeriod`. After this time, the composite alarm performs its actions. |
| `ActionsSuppressedReason` | string | no | length 0..1024 | Captures the reason for action suppression. |
| `ActionsSuppressor` | string | no | length 1..1600 | Actions will be suppressed if the suppressor alarm is in the `ALARM` state. `ActionsSuppressor` can be an AlarmName or an Amazon Resource Name (ARN) from an existing alarm. |
| `ActionsSuppressorWaitPeriod` | integer | no |  | The maximum time in seconds that the composite alarm waits for the suppressor alarm to go into the `ALARM` state. After this time, the composite alarm performs its actions.<br>Important:<br>`WaitPeriod` is required only when `ActionsSuppressor` is specified. |
| `ActionsSuppressorExtensionPeriod` | integer | no |  | The maximum time in seconds that the composite alarm waits after suppressor alarm goes out of the `ALARM` state. After this time, the composite alarm performs its actions.<br>Important:<br>`ExtensionPeriod` is required only when `ActionsSuppressor` is specified. |
| `ActionConfiguration` | [ActionConfiguration](shapes-1.md#actionconfiguration) | no |  | Settings that change the content of the notifications and events that the alarm sends when its state changes. These settings apply to the alarm's actions, whichever state triggers them. |

### ConcurrentModificationException

- Kind: structure (error, client, HTTP 429)
- More than one process tried to modify a resource at the same time.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Message` | string | no |  |  |

### ConflictException

- Kind: structure (error, client, HTTP 409)
- This operation attempted to create a resource that already exists.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Message` | string | no | length 1..255 |  |

### DashboardEntry

- Kind: structure
- Represents a specific dashboard.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `DashboardName` | string | no |  | The name of the dashboard. |
| `DashboardArn` | string | no |  | The Amazon Resource Name (ARN) of the dashboard. |
| `LastModified` | timestamp | no |  | The time stamp of when the dashboard was last modified, either by an API call or through the console. This number is expressed as the number of milliseconds since Jan 1, 1970 00:00:00 UTC. |
| `Size` | long | no |  | The size of the dashboard, in bytes. |

### DashboardInvalidInputError

- Kind: structure (error, client, HTTP 400)
- Some part of the dashboard data is invalid.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `message` | string | no |  |  |
| `dashboardValidationMessages` | list<[DashboardValidationMessage](shapes-1.md#dashboardvalidationmessage)> | no |  |  |

### DashboardNotFoundError

- Kind: structure (error, client, HTTP 404)
- The specified dashboard does not exist.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `message` | string | no |  |  |

### DashboardValidationMessage

- Kind: structure
- An error or warning for the operation.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `DataPath` | string | no |  | The data path related to the message. |
| `Message` | string | no |  | A message describing the error or warning. |

### Datapoint

- Kind: structure
- Encapsulates the statistical data that CloudWatch computes from metric data.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Timestamp` | timestamp | no |  | The time stamp used for the data point. |
| `SampleCount` | double | no |  | The number of metric values that contributed to the aggregate value of this data point. |
| `Average` | double | no |  | The average of the metric values that correspond to the data point. |
| `Sum` | double | no |  | The sum of the metric values for the data point. |
| `Minimum` | double | no |  | The minimum metric value for the data point. |
| `Maximum` | double | no |  | The maximum metric value for the data point. |
| `Unit` | [StandardUnit](shapes-1.md#standardunit) | no |  | The standard unit for the data point. |
| `ExtendedStatistics` | map<string, double> | no |  | The percentile statistic for the data point. |

### Dimension

- Kind: structure
- A dimension is a name/value pair that is part of the identity of a metric. Because dimensions are part of the unique identifier for a metric, whenever you add a unique name/value pair to one of your metrics, you are creating a new variation of that metric. For example, many Amazon EC2 metrics publish `InstanceId` as a dimension name, and the actual instance ID as the value for that dimension.<br>You can assign up to 30 dimensions to a metric.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Name` | string | yes | length 1..255 | The name of the dimension. Dimension names must contain only ASCII characters, must include at least one non-whitespace character, and cannot start with a colon (`:`). ASCII control characters are not supported as part of dimension names. |
| `Value` | string | yes | length 1..1024 | The value of the dimension. Dimension values must contain only ASCII characters and must include at least one non-whitespace character. ASCII control characters are not supported as part of dimension values. |

### DimensionFilter

- Kind: structure
- Represents filters for a dimension.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Name` | string | yes | length 1..255 | The dimension name to be matched. |
| `Value` | string | no | length 1..1024 | The value of the dimension to be matched. |

### Entity

- Kind: structure
- An entity associated with metrics, to allow for finding related telemetry. An entity is typically a resource or service within your system. For example, metrics from an Amazon EC2 instance could be associated with that instance as the entity. Similarly, metrics from a service that you own could be associated with that service as the entity.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `KeyAttributes` | map<string, string> | no | length 2..4 | The attributes of the entity which identify the specific entity, as a list of key-value pairs. Entities with the same `KeyAttributes` are considered to be the same entity. For an entity to be valid, the `KeyAttributes` must exist and be formatted correctly.<br>There are five allowed attributes (key names): `Type`, `ResourceType`, `Identifier`, `Name`, and `Environment`.<br>For details about how to use the key attributes to specify an entity, see [How to add related information to telemetry](https://docs.aws.amazon.com/AmazonCloudWatch/latest/monitoring/adding-your-own-related-telemetry.html) in the CloudWatch User Guide. |
| `Attributes` | map<string, string> | no | length 0..10 | Additional attributes of the entity that are not used to specify the identity of the entity. A list of key-value pairs.<br>For details about how to use the attributes, see [How to add related information to telemetry](https://docs.aws.amazon.com/AmazonCloudWatch/latest/monitoring/adding-your-own-related-telemetry.html) in the CloudWatch User Guide. |

### EntityMetricData

- Kind: structure
- A set of metrics that are associated with an entity, such as a specific service or resource. Contains the entity and the list of metric data associated with it.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Entity` | [Entity](shapes-1.md#entity) | no |  | The entity associated with the metrics. |
| `MetricData` | list<[MetricDatum](shapes-1.md#metricdatum)> | no |  | The metric data. |

### EvaluationCriteria

- Kind: union
- The evaluation criteria for an alarm. This is a union type that currently supports `PromQLCriteria`.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `PromQLCriteria` | [AlarmPromQLCriteria](shapes-1.md#alarmpromqlcriteria) | no |  | The PromQL criteria for the alarm evaluation. |

### EvaluationState

- Kind: enum

| Value | Description |
|---|---|
| `PARTIAL_DATA` |  |
| `EVALUATION_FAILURE` |  |
| `EVALUATION_ERROR` |  |

### EvaluationWindow

- Kind: union
- The evaluation window that an alarm uses to select the range of metric data that it evaluates each time it runs. This is a union type. Set exactly one of its members, `SlidingWindow` or `WallClockWindow`. If you don't set `EvaluationWindow`, the alarm uses a `SlidingWindow` by default.<br>For more information, see [Alarm evaluation windows](https://docs.aws.amazon.com/AmazonCloudWatch/latest/monitoring/alarm-evaluation-window.html) in the CloudWatch User Guide.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `WallClockWindow` | [WallClockWindow](shapes-1.md#wallclockwindow) | no |  | A wall clock window, which aligns the evaluated range to fixed clock boundaries that match the alarm's period, such as the top of the hour, midnight, or the start of the calendar week. |
| `SlidingWindow` | [SlidingWindow](shapes-1.md#slidingwindow) | no |  | A sliding window, which advances each time the alarm is evaluated, forming a rolling time window. This is the default evaluation window. |

### HistoryItemType

- Kind: enum

| Value | Description |
|---|---|
| `ConfigurationUpdate` |  |
| `StateUpdate` |  |
| `Action` |  |
| `AlarmContributorStateUpdate` |  |
| `AlarmContributorAction` |  |

### InsightRule

- Kind: structure
- This structure contains the definition for a Contributor Insights rule. For more information about this rule, see[Using Constributor Insights to analyze high-cardinality data](https://docs.aws.amazon.com/AmazonCloudWatch/latest/monitoring/ContributorInsights.html) in the Amazon CloudWatch User Guide.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Name` | string | yes | length 1..128; pattern `^[\x20-\x7E]+$` | The name of the rule. |
| `State` | string | yes | length 1..32; pattern `^[\x20-\x7E]+$` | Indicates whether the rule is enabled or disabled. |
| `Schema` | string | yes |  | For rules that you create, this is always `{"Name": "CloudWatchLogRule", "Version": 1}`. For managed rules, this is `{"Name": "ServiceLogRule", "Version": 1}` |
| `Definition` | string | yes | length 1..8192; pattern `^[\x00-\x7F]+$` | The definition of the rule, as a JSON object. The definition contains the keywords used to define contributors, the value to aggregate on if this rule returns a sum instead of a count, and the filters. For details on the valid syntax, see [Contributor Insights Rule Syntax](https://docs.aws.amazon.com/AmazonCloudWatch/latest/monitoring/ContributorInsights-RuleSyntax.html). |
| `ManagedRule` | boolean | no |  | An optional built-in rule that Amazon Web Services manages. |
| `ApplyOnTransformedLogs` | boolean | no |  | Displays whether the rule is evaluated on the transformed versions of logs, for log groups that have [Log transformation](https://docs.aws.amazon.com/AmazonCloudWatch/latest/logs/CloudWatch-Logs-Transformation.html) enabled. If this is `false`, log events are evaluated before they are transformed. |

### InsightRuleContributor

- Kind: structure
- One of the unique contributors found by a Contributor Insights rule. If the rule contains multiple keys, then a unique contributor is a unique combination of values from all the keys in the rule.<br>If the rule contains a single key, then each unique contributor is each unique value for this key.<br>For more information, see [GetInsightRuleReport](https://docs.aws.amazon.com/AmazonCloudWatch/latest/APIReference/API_GetInsightRuleReport.html).

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Keys` | list<string> | yes |  | One of the log entry field keywords that is used to define contributors for this rule. |
| `ApproximateAggregateValue` | double | yes |  | An approximation of the aggregate value that comes from this contributor. |
| `Datapoints` | list<[InsightRuleContributorDatapoint](shapes-1.md#insightrulecontributordatapoint)> | yes |  | An array of the data points where this contributor is present. Only the data points when this contributor appeared are included in the array. |

### InsightRuleContributorDatapoint

- Kind: structure
- One data point related to one contributor.<br>For more information, see [GetInsightRuleReport](https://docs.aws.amazon.com/AmazonCloudWatch/latest/APIReference/API_GetInsightRuleReport.html) and [InsightRuleContributor](https://docs.aws.amazon.com/AmazonCloudWatch/latest/APIReference/API_InsightRuleContributor.html).

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Timestamp` | timestamp | yes |  | The timestamp of the data point. |
| `ApproximateValue` | double | yes |  | The approximate value that this contributor added during this timestamp. |

### InsightRuleMetricDatapoint

- Kind: structure
- One data point from the metric time series returned in a Contributor Insights rule report.<br>For more information, see [GetInsightRuleReport](https://docs.aws.amazon.com/AmazonCloudWatch/latest/APIReference/API_GetInsightRuleReport.html).

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Timestamp` | timestamp | yes |  | The timestamp of the data point. |
| `UniqueContributors` | double | no |  | The number of unique contributors who published data during this timestamp.<br>This statistic is returned only if you included it in the `Metrics` array in your request. |
| `MaxContributorValue` | double | no |  | The maximum value provided by one contributor during this timestamp. Each timestamp is evaluated separately, so the identity of the max contributor could be different for each timestamp.<br>This statistic is returned only if you included it in the `Metrics` array in your request. |
| `SampleCount` | double | no |  | The number of occurrences that matched the rule during this data point.<br>This statistic is returned only if you included it in the `Metrics` array in your request. |
| `Average` | double | no |  | The average value from all contributors during the time period represented by that data point.<br>This statistic is returned only if you included it in the `Metrics` array in your request. |
| `Sum` | double | no |  | The sum of the values from all contributors during the time period represented by that data point.<br>This statistic is returned only if you included it in the `Metrics` array in your request. |
| `Minimum` | double | no |  | The minimum value from a single contributor during the time period represented by that data point.<br>This statistic is returned only if you included it in the `Metrics` array in your request. |
| `Maximum` | double | no |  | The maximum value from a single occurence from a single contributor during the time period represented by that data point.<br>This statistic is returned only if you included it in the `Metrics` array in your request. |

### InternalServiceFault

- Kind: structure (error, server, HTTP 500)
- Request processing has failed due to some unknown error, exception, or failure.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Message` | string | no |  |  |

### InvalidFormatFault

- Kind: structure (error, client, HTTP 400)
- Data was not syntactically valid JSON.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `message` | string | no | length 1..255 |  |

### InvalidNextToken

- Kind: structure (error, client, HTTP 400)
- The next token specified is invalid.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `message` | string | no | length 1..255 |  |

### InvalidParameterCombinationException

- Kind: structure (error, client, HTTP 400)
- Parameters were used together that cannot be used together.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `message` | string | no |  |  |

### InvalidParameterValueException

- Kind: structure (error, client, HTTP 400)
- The value of an input parameter is bad or out-of-range.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `message` | string | no |  |  |

### KmsAccessDeniedException

- Kind: structure (error, client)
- The operation was denied because either the calling principal lacks the required Amazon Web Services Key Management Service (Amazon Web Services KMS) permission on the key, or the key policy does not grant Amazon CloudWatch the permissions it needs to use the key. Verify that the caller has `kms:Decrypt` permission on the key, and that the key policy grants the CloudWatch service principal the `kms:DescribeKey`, `kms:GenerateDataKey`, `kms:Encrypt`, `kms:Decrypt`, and `kms:ReEncrypt*` permissions described in [AssociateDatasetKmsKey](https://docs.aws.amazon.com/AmazonCloudWatch/latest/APIReference/API_AssociateDatasetKmsKey.html).

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Message` | string | yes |  |  |

### KmsKeyDisabledException

- Kind: structure (error, client)
- The specified Amazon Web Services Key Management Service (Amazon Web Services KMS) key is disabled or pending deletion. Re-enable the key (or restore it, if it is pending deletion) and retry the operation.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Message` | string | yes |  |  |

### KmsKeyNotFoundException

- Kind: structure (error, client)
- The specified Amazon Web Services Key Management Service (Amazon Web Services KMS) key could not be found. Verify that the key Amazon Resource Name (ARN) is correct, that the key exists, and that it is in the same Amazon Web Services Region as the resource.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Message` | string | yes |  |  |

### LabelOptions

- Kind: structure
- This structure includes the `Timezone` parameter, which you can use to specify your time zone so that the labels that are associated with returned metrics display the correct time for your time zone.<br>The `Timezone` value affects a label only if you have a time-based dynamic expression in the label. For more information about dynamic expressions in labels, see [Using Dynamic Labels](https://docs.aws.amazon.com/AmazonCloudWatch/latest/monitoring/graph-dynamic-labels.html).

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Timezone` | string | no |  | The time zone to use for metric data return in this operation. The format is `+` or `-` followed by four digits. The first two digits indicate the number of hours ahead or behind of UTC, and the final two digits are the number of minutes. For example, +0130 indicates a time zone that is 1 hour and 30 minutes ahead of UTC. The default is +0000. |

### LimitExceededException

- Kind: structure (error, client, HTTP 400)
- The operation exceeded one or more limits.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Message` | string | no |  |  |

### LimitExceededFault

- Kind: structure (error, client, HTTP 400)
- The quota for alarms for this customer has already been reached.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `message` | string | no | length 1..255 |  |

### LogAlarm

- Kind: structure
- The details about a log alarm.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `AlarmName` | string | no | length 1..255 | The name of the alarm. |
| `AlarmArn` | string | no | length 1..1600 | The Amazon Resource Name (ARN) of the alarm. |
| `AlarmDescription` | string | no | length 0..1024 | The description of the alarm. |
| `AlarmConfigurationUpdatedTimestamp` | timestamp | no |  | The time stamp of the last update to the alarm configuration. |
| `ActionsEnabled` | boolean | no |  | Indicates whether actions should be executed during any changes to the alarm state. |
| `OKActions` | list<string> | no | length 0..5 | The actions to execute when this alarm transitions to the `OK` state from any other state. Each action is specified as an Amazon Resource Name (ARN). |
| `AlarmActions` | list<string> | no | length 0..5 | The actions to execute when this alarm transitions to the `ALARM` state from any other state. Each action is specified as an Amazon Resource Name (ARN). |
| `InsufficientDataActions` | list<string> | no | length 0..5 | The actions to execute when this alarm transitions to the `INSUFFICIENT_DATA` state from any other state. Each action is specified as an Amazon Resource Name (ARN). |
| `StateValue` | [StateValue](shapes-1.md#statevalue) | no |  | The state value for the alarm. |
| `StateReason` | string | no | length 0..1023 | An explanation for the alarm state, in text format. |
| `StateReasonData` | string | no | length 0..4000 | An explanation for the alarm state, in JSON format. |
| `StateUpdatedTimestamp` | timestamp | no |  | The time stamp of the last update to the value of either the `StateValue` or `EvaluationState` parameters. |
| `ScheduledQueryConfiguration` | [ScheduledQueryConfiguration](shapes-1.md#scheduledqueryconfiguration) | no |  | The configuration of the underlying CloudWatch Logs scheduled query, including the query string, log groups, schedule, aggregation expression, and the ARN of the managed scheduled query. |
| `QueryResultsToEvaluate` | integer | no | range 1.. | The number of most recent scheduled query results that the alarm evaluates against the threshold (the N in M-of-N evaluation). |
| `QueryResultsToAlarm` | integer | no | range 1.. | The number of query results, out of the most recent `QueryResultsToEvaluate` results, that must breach the threshold to trigger the alarm to transition to `ALARM` (the M in M-of-N evaluation). |
| `Threshold` | double | no |  | The value to compare with the aggregated query result. |
| `ComparisonOperator` | [ComparisonOperator](shapes-1.md#comparisonoperator) | no |  | The arithmetic operation to use when comparing the aggregated query result and the threshold. The aggregated query result is used as the first operand. |
| `TreatMissingData` | string | no | length 1..255 | How this alarm handles missing data points. Valid values are `breaching`, `notBreaching`, `ignore`, and `missing`. |
| `StateTransitionedTimestamp` | timestamp | no |  | The date and time that the alarm's `StateValue` most recently changed. |
| `EvaluationState` | [EvaluationState](shapes-1.md#evaluationstate) | no |  | If the value of this field is `EVALUATION_ERROR`, it indicates configuration errors in the alarm setup that require review and correction. Refer to the `StateReason` field of the alarm for more details.<br>If the value of this field is `EVALUATION_FAILURE`, it indicates temporary CloudWatch issues. We recommend manual monitoring until the issue is resolved.<br>If the value of this field is `PARTIAL_DATA`, it indicates that the query returned the maximum 500 contributor groups but more matched. The alarm evaluates the available contributors, but results might be incomplete. |
| `ActionLogLineCount` | integer | no |  | The number of log lines from the most recent scheduled query execution that are included in alarm action notifications. Valid range is 0 through 50. A value of 0 means no log lines are included. |
| `ActionLogLineRoleArn` | string | no |  | The Amazon Resource Name (ARN) of the IAM role that CloudWatch assumes to retrieve log events for inclusion in alarm action notifications. Set when `ActionLogLineCount` is greater than 0. |
| `WarmUpConfiguration` | [WarmUpConfiguration](shapes-1.md#warmupconfiguration) | no |  | The warm-up configuration for the alarm. A warm-up period delays alarm evaluation after you create or update the alarm. During the warm-up period, the alarm stays in `INSUFFICIENT_DATA` and does not perform alarm actions.<br>For more information, see [Alarm warm-up periods](https://docs.aws.amazon.com/AmazonCloudWatch/latest/monitoring/alarm-warm-up.html) in the Amazon CloudWatch User Guide. |
| `ActionConfiguration` | [ActionConfiguration](shapes-1.md#actionconfiguration) | no |  | Settings that change the content of the notifications and events that the alarm sends when its state changes. These settings apply to the alarm's actions, whichever state triggers them. |

### ManagedRule

- Kind: structure
- Contains the information that's required to enable a managed Contributor Insights rule for an Amazon Web Services resource.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `TemplateName` | string | yes | length 1..128; pattern `^[0-9A-Za-z][\-\.\_0-9A-Za-z]{0,126}[0-9A-Za-z]$` | The template name for the managed Contributor Insights rule, as returned by `ListManagedInsightRules`. |
| `ResourceARN` | string | yes | length 1..1024 | The ARN of an Amazon Web Services resource that has managed Contributor Insights rules. |
| `Tags` | list<[Tag](shapes-1.md#tag)> | no |  | A list of key-value pairs that you can associate with a managed Contributor Insights rule. You can associate as many as 50 tags with a rule. Tags can help you organize and categorize your resources. You also can use them to scope user permissions by granting a user permission to access or change only the resources that have certain tag values. To associate tags with a rule, you must have the `cloudwatch:TagResource` permission in addition to the `cloudwatch:PutInsightRule` permission. If you are using this operation to update an existing Contributor Insights rule, any tags that you specify in this parameter are ignored. To change the tags of an existing rule, use `TagResource`. |

### ManagedRuleDescription

- Kind: structure
- Contains information about managed Contributor Insights rules, as returned by `ListManagedInsightRules`.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `TemplateName` | string | no | length 1..128; pattern `^[0-9A-Za-z][\-\.\_0-9A-Za-z]{0,126}[0-9A-Za-z]$` | The template name for the managed rule. Used to enable managed rules using `PutManagedInsightRules`. |
| `ResourceARN` | string | no | length 1..1024 | If a managed rule is enabled, this is the ARN for the related Amazon Web Services resource. |
| `RuleState` | [ManagedRuleState](shapes-1.md#managedrulestate) | no |  | Describes the state of a managed rule. If present, it contains information about the Contributor Insights rule that contains information about the related Amazon Web Services resource. |

### ManagedRuleState

- Kind: structure
- The status of a managed Contributor Insights rule.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `RuleName` | string | yes | length 1..128; pattern `^[\x20-\x7E]+$` | The name of the Contributor Insights rule that contains data for the specified Amazon Web Services resource. |
| `State` | string | yes | length 1..32; pattern `^[\x20-\x7E]+$` | Indicates whether the rule is enabled or disabled. |

### MessageData

- Kind: structure
- A message returned by the `GetMetricData`API, including a code and a description.<br>If a cross-Region `GetMetricData` operation fails with a code of `Forbidden` and a value of `Authentication too complex to retrieve cross region data`, you can correct the problem by running the `GetMetricData` operation in the same Region where the metric data is.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Code` | string | no |  | The error code or status code associated with the message. |
| `Value` | string | no |  | The message text. |

### Metric

- Kind: structure
- Represents a specific metric.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Namespace` | string | no | length 1..255; pattern `^[^:]` | The namespace of the metric. |
| `MetricName` | string | no | length 1..255 | The name of the metric. This is a required field. |
| `Dimensions` | list<[Dimension](shapes-1.md#dimension)> | no | length 0..30 | The dimensions for the metric. |

### MetricAlarm

- Kind: structure
- The details about a metric alarm.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `AlarmName` | string | no | length 1..255 | The name of the alarm. |
| `AlarmArn` | string | no | length 1..1600 | The Amazon Resource Name (ARN) of the alarm. |
| `AlarmDescription` | string | no | length 0..1024 | The description of the alarm. |
| `AlarmConfigurationUpdatedTimestamp` | timestamp | no |  | The time stamp of the last update to the alarm configuration. |
| `ActionsEnabled` | boolean | no |  | Indicates whether actions should be executed during any changes to the alarm state. |
| `OKActions` | list<string> | no | length 0..5 | The actions to execute when this alarm transitions to the `OK` state from any other state. Each action is specified as an Amazon Resource Name (ARN). |
| `AlarmActions` | list<string> | no | length 0..5 | The actions to execute when this alarm transitions to the `ALARM` state from any other state. Each action is specified as an Amazon Resource Name (ARN). |
| `InsufficientDataActions` | list<string> | no | length 0..5 | The actions to execute when this alarm transitions to the `INSUFFICIENT_DATA` state from any other state. Each action is specified as an Amazon Resource Name (ARN). |
| `StateValue` | [StateValue](shapes-1.md#statevalue) | no |  | The state value for the alarm. |
| `StateReason` | string | no | length 0..1023 | An explanation for the alarm state, in text format. |
| `StateReasonData` | string | no | length 0..4000 | An explanation for the alarm state, in JSON format. |
| `StateUpdatedTimestamp` | timestamp | no |  | The time stamp of the last update to the value of either the `StateValue` or `EvaluationState` parameters. |
| `MetricName` | string | no | length 1..255 | The name of the metric associated with the alarm, if this is an alarm based on a single metric. |
| `Namespace` | string | no | length 1..255; pattern `^[^:]` | The namespace of the metric associated with the alarm. |
| `Statistic` | [Statistic](shapes-1.md#statistic) | no |  | The statistic for the metric associated with the alarm, other than percentile. For percentile statistics, use `ExtendedStatistic`. |
| `ExtendedStatistic` | string | no |  | The percentile statistic for the metric associated with the alarm. Specify a value between p0.0 and p100. |
| `Dimensions` | list<[Dimension](shapes-1.md#dimension)> | no | length 0..30 | The dimensions for the metric associated with the alarm. |
| `Period` | integer | no | range 1.. | The period, in seconds, over which the statistic is applied. |
| `Unit` | [StandardUnit](shapes-1.md#standardunit) | no |  | The unit of the metric associated with the alarm. |
| `EvaluationPeriods` | integer | no | range 1.. | The number of periods over which data is compared to the specified threshold. |
| `DatapointsToAlarm` | integer | no | range 1.. | The number of data points that must be breaching to trigger the alarm. |
| `Threshold` | double | no |  | The value to compare with the specified statistic. |
| `ComparisonOperator` | [ComparisonOperator](shapes-1.md#comparisonoperator) | no |  | The arithmetic operation to use when comparing the specified statistic and threshold. The specified statistic value is used as the first operand. |
| `TreatMissingData` | string | no | length 1..255 | Sets how this alarm is to handle missing data points. The valid values are `breaching`, `notBreaching`, `ignore`, and `missing`. For more information, see [Configuring how CloudWatch alarms treat missing data](https://docs.aws.amazon.com/AmazonCloudWatch/latest/monitoring/AlarmThatSendsEmail.html#alarms-and-missing-data).<br>If this parameter is omitted, the default behavior of `missing` is used.<br>Note:<br>This parameter is not applicable to PromQL alarms. |
| `EvaluateLowSampleCountPercentile` | string | no | length 1..255 | Used only for alarms based on percentiles. If `ignore`, the alarm state does not change during periods with too few data points to be statistically significant. If `evaluate` or this parameter is not used, the alarm is always evaluated and possibly changes state no matter how many data points are available. |
| `Metrics` | list<[MetricDataQuery](shapes-1.md#metricdataquery)> | no |  | An array of MetricDataQuery structures, used in an alarm based on a metric math expression. Each structure either retrieves a metric or performs a math expression. One item in the Metrics array is the math expression that the alarm watches. This expression by designated by having `ReturnData` set to true. |
| `ThresholdMetricId` | string | no | length 1..255 | In an alarm based on an anomaly detection model, this is the ID of the `ANOMALY_DETECTION_BAND` function used as the threshold for the alarm. |
| `EvaluationState` | [EvaluationState](shapes-1.md#evaluationstate) | no |  | If the value of this field is `PARTIAL_DATA`, it indicates that not all the available data was able to be retrieved due to quota limitations. For more information, see [Create alarms on Metrics Insights queries](https://docs.aws.amazon.com/AmazonCloudWatch/latest/monitoring/Create_Metrics_Insights_Alarm.html).<br>If the value of this field is `EVALUATION_ERROR`, it indicates configuration errors in alarm setup that require review and correction. Refer to StateReason field of the alarm for more details.<br>If the value of this field is `EVALUATION_FAILURE`, it indicates temporary CloudWatch issues. We recommend manual monitoring until the issue is resolved |
| `StateTransitionedTimestamp` | timestamp | no |  | The date and time that the alarm's `StateValue` most recently changed. |
| `EvaluationWindow` | [EvaluationWindow](shapes-1.md#evaluationwindow) | no |  | The evaluation window that the alarm uses to select the range of metric data that it evaluates. This is either a sliding window or a wall clock window. For more information, see [Alarm evaluation windows](https://docs.aws.amazon.com/AmazonCloudWatch/latest/monitoring/alarm-evaluation-window.html) in the CloudWatch User Guide. |
| `WarmUpConfiguration` | [WarmUpConfiguration](shapes-1.md#warmupconfiguration) | no |  | The warm-up configuration for the alarm. A warm-up period delays alarm evaluation after you create or update the alarm. During the warm-up period, the alarm stays in `INSUFFICIENT_DATA` and does not perform alarm actions.<br>For more information, see [Alarm warm-up periods](https://docs.aws.amazon.com/AmazonCloudWatch/latest/monitoring/alarm-warm-up.html) in the Amazon CloudWatch User Guide. |
| `EvaluationCriteria` | [EvaluationCriteria](shapes-1.md#evaluationcriteria) | no |  | The evaluation criteria for the alarm. |
| `EvaluationInterval` | integer | no | range 10..3600 | The frequency, in seconds, at which the alarm is evaluated. |
| `ActionConfiguration` | [ActionConfiguration](shapes-1.md#actionconfiguration) | no |  | Settings that change the content of the notifications and events that the alarm sends when its state changes. These settings apply to the alarm's actions, whichever state triggers them. |

### MetricCharacteristics

- Kind: structure
- This object includes parameters that you can use to provide information to CloudWatch to help it build more accurate anomaly detection models.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `PeriodicSpikes` | boolean | no |  | Set this parameter to `true` if values for this metric consistently include spikes that should not be considered to be anomalies. With this set to `true`, CloudWatch will expect to see spikes that occurred consistently during the model training period, and won't flag future similar spikes as anomalies. |

### MetricDataQuery

- Kind: structure
- This structure is used in both `GetMetricData` and `PutMetricAlarm`. The supported use of this structure is different for those two operations.<br>When used in `GetMetricData`, it indicates the metric data to return, and whether this call is just retrieving a batch set of data for one metric, or is performing a Metrics Insights query or a math expression. A single `GetMetricData` call can include up to 500 `MetricDataQuery` structures.<br>When used in `PutMetricAlarm`, it enables you to create an alarm based on a metric math expression. Each `MetricDataQuery` in the array specifies either a metric to retrieve, or a math expression to be performed on retrieved metrics. A single `PutMetricAlarm` call can include up to 20 `MetricDataQuery` structures in the array. The 20 structures can include as many as 10 structures that contain a `MetricStat` parameter to retrieve a metric, and as many as 10 structures that contain the `Expression` parameter to perform a math expression. Of those `Expression` structures, one must have `true` as the value for `ReturnData`. The result of this expression is the value the alarm watches.<br>Any expression used in a `PutMetricAlarm` operation must return a single time series. For more information, see [Metric Math Syntax and Functions](https://docs.aws.amazon.com/AmazonCloudWatch/latest/monitoring/using-metric-math.html#metric-math-syntax) in the Amazon CloudWatch User Guide.<br>Some of the parameters of this structure also have different uses whether you are using this structure in a `GetMetricData` operation or a `PutMetricAlarm` operation. These differences are explained in the following parameter list.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Id` | string | yes | length 1..255 | A short name used to tie this object to the results in the response. This name must be unique within a single call to `GetMetricData`. If you are performing math expressions on this set of data, this name represents that data and can serve as a variable in the mathematical expression. The valid characters are letters, numbers, and underscore. The first character must be a lowercase letter. |
| `MetricStat` | [MetricStat](shapes-1.md#metricstat) | no |  | The metric to be returned, along with statistics, period, and units. Use this parameter only if this object is retrieving a metric and not performing a math expression on returned data.<br>Within one MetricDataQuery object, you must specify either `Expression` or `MetricStat` but not both. |
| `Expression` | string | no | length 1..2048 | This field can contain either a Metrics Insights query, or a metric math expression to be performed on the returned data. For more information about Metrics Insights queries, see [Metrics Insights query components and syntax](https://docs.aws.amazon.com/AmazonCloudWatch/latest/monitoring/cloudwatch-metrics-insights-querylanguage) in the Amazon CloudWatch User Guide.<br>A math expression can use the `Id` of the other metrics or queries to refer to those metrics, and can also use the `Id` of other expressions to use the result of those expressions. For more information about metric math expressions, see [Metric Math Syntax and Functions](https://docs.aws.amazon.com/AmazonCloudWatch/latest/monitoring/using-metric-math.html#metric-math-syntax) in the Amazon CloudWatch User Guide.<br>Within each MetricDataQuery object, you must specify either `Expression` or `MetricStat` but not both. |
| `Label` | string | no |  | A human-readable label for this metric or expression. This is especially useful if this is an expression, so that you know what the value represents. If the metric or expression is shown in a CloudWatch dashboard widget, the label is shown. If Label is omitted, CloudWatch generates a default.<br>You can put dynamic expressions into a label, so that it is more descriptive. For more information, see [Using Dynamic Labels](https://docs.aws.amazon.com/AmazonCloudWatch/latest/monitoring/graph-dynamic-labels.html). |
| `ReturnData` | boolean | no |  | When used in `GetMetricData`, this option indicates whether to return the timestamps and raw data values of this metric. If you are performing this call just to do math expressions and do not also need the raw data returned, you can specify `false`. If you omit this, the default of `true` is used.<br>When used in `PutMetricAlarm`, specify `true` for the one expression result to use as the alarm. For all other metrics and expressions in the same `PutMetricAlarm` operation, specify `ReturnData` as False. |
| `Period` | integer | no | range 1.. | The granularity, in seconds, of the returned data points. For metrics with regular resolution, a period can be as short as one minute (60 seconds) and must be a multiple of 60. For high-resolution metrics that are collected at intervals of less than one minute, the period can be 1, 5, 10, 20, 30, 60, or any multiple of 60. High-resolution metrics are those metrics stored by a `PutMetricData` operation that includes a `StorageResolution of 1 second`. |
| `AccountId` | string | no | length 1..255 | The ID of the account where the metrics are located.<br>If you are performing a `GetMetricData` operation in a monitoring account, use this to specify which account to retrieve this metric from.<br>If you are performing a `PutMetricAlarm` operation, use this to specify which account contains the metric that the alarm is watching. |

### MetricDataQueryDefinitionSummary

- Kind: structure
- Summary information about a metric data query definition. To get the expression, call `GetMetricDataQueryDefinition`.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Id` | string | yes | length 1..64; pattern `^[a-zA-Z0-9-]{1,64}$` | The ID of the metric data query definition. |
| `Path` | string | yes | length 1..1024; pattern `^[\p{L}\p{M}\p{N}\p{P}\p{S}\p{Zs}]+$` | The path of the metric data query definition. |
| `Type` | [QueryType](shapes-1.md#querytype) | yes |  | The language of the expression. Valid values are the following:<br>- `PROMQL` – A PromQL query.<br>- `SQL` – A CloudWatch Metrics Insights query.<br>- `METRIC_MATH` – A metric math expression. |
| `UpdatedAt` | timestamp | no |  | The date and time when you last updated the metric data query definition. |

### MetricDataResult

- Kind: structure
- A `GetMetricData` call returns an array of `MetricDataResult` structures. Each of these structures includes the data points for that metric, along with the timestamps of those data points and other identifying information.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Id` | string | no | length 1..255 | The short name you specified to represent this metric. |
| `Label` | string | no |  | The human-readable label associated with the data. |
| `Timestamps` | list<timestamp> | no |  | The timestamps for the data points, formatted in Unix timestamp format. The number of timestamps always matches the number of values and the value for Timestamps[x] is Values[x]. |
| `Values` | list<double> | no |  | The data points for the metric corresponding to `Timestamps`. The number of values always matches the number of timestamps and the timestamp for Values[x] is Timestamps[x]. |
| `StatusCode` | [StatusCode](shapes-1.md#statuscode) | no |  | The status of the returned data. `Complete` indicates that all data points in the requested time range were returned. `PartialData` means that an incomplete set of data points were returned. You can use the `NextToken` value that was returned and repeat your request to get more data points. `NextToken` is not returned if you are performing a math expression. `InternalError` indicates that an error occurred. Retry your request using `NextToken`, if present. |
| `Messages` | list<[MessageData](shapes-1.md#messagedata)> | no |  | A list of messages with additional information about the data returned. |

### MetricDatum

- Kind: structure
- Encapsulates the information sent to either create a metric or add new values to be aggregated into an existing metric.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `MetricName` | string | yes | length 1..255 | The name of the metric. |
| `Dimensions` | list<[Dimension](shapes-1.md#dimension)> | no | length 0..30 | The dimensions associated with the metric. |
| `Timestamp` | timestamp | no |  | The time the metric data was received, expressed as the number of milliseconds since Jan 1, 1970 00:00:00 UTC. |
| `Value` | double | no |  | The value for the metric.<br>Although the parameter accepts numbers of type Double, CloudWatch rejects values that are either too small or too large. Values must be in the range of -2^360 to 2^360. In addition, special values (for example, NaN, +Infinity, -Infinity) are not supported. |
| `StatisticValues` | [StatisticSet](shapes-1.md#statisticset) | no |  | The statistical values for the metric. |
| `Values` | list<double> | no |  | Array of numbers representing the values for the metric during the period. Each unique value is listed just once in this array, and the corresponding number in the `Counts` array specifies the number of times that value occurred during the period. You can include up to 150 unique values in each `PutMetricData` action that specifies a `Values` array.<br>Although the `Values` array accepts numbers of type `Double`, CloudWatch rejects values that are either too small or too large. Values must be in the range of -2^360 to 2^360. In addition, special values (for example, NaN, +Infinity, -Infinity) are not supported. |
| `Counts` | list<double> | no |  | Array of numbers that is used along with the `Values` array. Each number in the `Count` array is the number of times the corresponding value in the `Values` array occurred during the period.<br>If you omit the `Counts` array, the default of 1 is used as the value for each count. If you include a `Counts` array, it must include the same amount of values as the `Values` array. |
| `Unit` | [StandardUnit](shapes-1.md#standardunit) | no |  | When you are using a `Put` operation, this defines what unit you want to use when storing the metric.<br>In a `Get` operation, this displays the unit that is used for the metric. |
| `StorageResolution` | integer | no | range 1.. | Valid values are 1 and 60. Setting this to 1 specifies this metric as a high-resolution metric, so that CloudWatch stores the metric with sub-minute resolution down to one second. Setting this to 60 specifies this metric as a regular-resolution metric, which CloudWatch stores at 1-minute resolution. Currently, high resolution is available only for custom metrics. For more information about high-resolution metrics, see [High-Resolution Metrics](https://docs.aws.amazon.com/AmazonCloudWatch/latest/monitoring/publishingMetrics.html#high-resolution-metrics) in the Amazon CloudWatch User Guide.<br>This field is optional, if you do not specify it the default of 60 is used. |

### MetricMathAnomalyDetector

- Kind: structure
- Indicates the CloudWatch math expression that provides the time series the anomaly detector uses as input. The designated math expression must return a single time series.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `MetricDataQueries` | list<[MetricDataQuery](shapes-1.md#metricdataquery)> | no |  | An array of metric data query structures that enables you to create an anomaly detector based on the result of a metric math expression. Each item in `MetricDataQueries` gets a metric or performs a math expression. One item in `MetricDataQueries` is the expression that provides the time series that the anomaly detector uses as input. Designate the expression by setting `ReturnData` to `true` for this object in the array. For all other expressions and metrics, set `ReturnData` to `false`. The designated expression must return a single time series. |

### MetricStat

- Kind: structure
- This structure defines the metric to be returned, along with the statistics, period, and units.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Metric` | [Metric](shapes-1.md#metric) | yes |  | The metric to return, including the metric name, namespace, and dimensions. |
| `Period` | integer | yes | range 1.. | The granularity, in seconds, of the returned data points. For metrics with regular resolution, a period can be as short as one minute (60 seconds) and must be a multiple of 60. For high-resolution metrics that are collected at intervals of less than one minute, the period can be 1, 5, 10, 20, 30, 60, or any multiple of 60. High-resolution metrics are those metrics stored by a `PutMetricData` call that includes a `StorageResolution` of 1 second.<br>If the `StartTime` parameter specifies a time stamp that is greater than 3 hours ago, you must specify the period as follows or no data points in that time range is returned:<br>- Start time between 3 hours and 15 days ago - Use a multiple of 60 seconds (1 minute).<br>- Start time between 15 and 63 days ago - Use a multiple of 300 seconds (5 minutes).<br>- Start time greater than 63 days ago - Use a multiple of 3600 seconds (1 hour). |
| `Stat` | string | yes |  | The statistic to return. It can include any CloudWatch statistic or extended statistic. |
| `Unit` | [StandardUnit](shapes-1.md#standardunit) | no |  | When you are using a `Put` operation, this defines what unit you want to use when storing the metric.<br>In a `Get` operation, if you omit `Unit` then all data that was collected with any unit is returned, along with the corresponding units that were specified when the data was reported to CloudWatch. If you specify a unit, the operation returns only data that was collected with that unit specified. If you specify a unit that does not match the data collected, the results of the operation are null. CloudWatch does not perform unit conversions. |

### MetricStreamEntry

- Kind: structure
- This structure contains the configuration information about one metric stream.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Arn` | string | no | length 1..1024 | The ARN of the metric stream. |
| `CreationDate` | timestamp | no |  | The date that the metric stream was originally created. |
| `LastUpdateDate` | timestamp | no |  | The date that the configuration of this metric stream was most recently updated. |
| `Name` | string | no | length 1..255 | The name of the metric stream. |
| `FirehoseArn` | string | no | length 1..1024 | The ARN of the Kinesis Firehose devlivery stream that is used for this metric stream. |
| `State` | string | no |  | The current state of this stream. Valid values are `running` and `stopped`. |
| `OutputFormat` | [MetricStreamOutputFormat](shapes-1.md#metricstreamoutputformat) | no | length 1..255 | The output format of this metric stream. Valid values are `json`, `opentelemetry1.0`, and `opentelemetry0.7`. |

### MetricStreamFilter

- Kind: structure
- This structure contains a metric namespace and optionally, a list of metric names, to either include in a metric stream or exclude from a metric stream.<br>A metric stream's filters can include up to 1000 total names. This limit applies to the sum of namespace names and metric names in the filters. For example, this could include 10 metric namespace filters with 99 metrics each, or 20 namespace filters with 49 metrics specified in each filter.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Namespace` | string | no | length 1..255; pattern `^[^:]` | The name of the metric namespace for this filter.<br>The namespace can contain only ASCII printable characters (ASCII range 32 through 126). It must contain at least one non-whitespace character. |
| `MetricNames` | list<string> | no |  | The names of the metrics to either include or exclude from the metric stream.<br>If you omit this parameter, all metrics in the namespace are included or excluded, depending on whether this filter is specified as an exclude filter or an include filter.<br>Each metric name can contain only ASCII printable characters (ASCII range 32 through 126). Each metric name must contain at least one non-whitespace character. |

### MetricStreamOutputFormat

- Kind: enum

| Value | Description |
|---|---|
| `json` |  |
| `opentelemetry0.7` |  |
| `opentelemetry1.0` |  |

### MetricStreamStatisticsConfiguration

- Kind: structure
- By default, a metric stream always sends the `MAX`, `MIN`, `SUM`, and `SAMPLECOUNT` statistics for each metric that is streamed. This structure contains information for one metric that includes additional statistics in the stream. For more information about statistics, see CloudWatch, listed in [CloudWatch statistics definitions](https://docs.aws.amazon.com/AmazonCloudWatch/latest/monitoring/Statistics-definitions.html).

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `IncludeMetrics` | list<[MetricStreamStatisticsMetric](shapes-1.md#metricstreamstatisticsmetric)> | yes |  | An array of metric name and namespace pairs that stream the additional statistics listed in the value of the `AdditionalStatistics` parameter. There can be as many as 100 pairs in the array.<br>All metrics that match the combination of metric name and namespace will be streamed with the additional statistics, no matter their dimensions. |
| `AdditionalStatistics` | list<string> | yes |  | The list of additional statistics that are to be streamed for the metrics listed in the `IncludeMetrics` array in this structure. This list can include as many as 20 statistics.<br>If the `OutputFormat` for the stream is `opentelemetry1.0` or `opentelemetry0.7`, the only valid values are `p??` percentile statistics such as `p90`, `p99` and so on.<br>If the `OutputFormat` for the stream is `json`, the valid values include the abbreviations for all of the statistics listed in [CloudWatch statistics definitions](https://docs.aws.amazon.com/AmazonCloudWatch/latest/monitoring/Statistics-definitions.html). For example, this includes `tm98,` `wm90`, `PR(:300)`, and so on. |

### MetricStreamStatisticsMetric

- Kind: structure
- This object contains the information for one metric that is to be streamed with additional statistics.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Namespace` | string | yes | length 1..255; pattern `^[^:]` | The namespace of the metric. |
| `MetricName` | string | yes | length 1..255 | The name of the metric. |

### MissingRequiredParameterException

- Kind: structure (error, client, HTTP 400)
- An input parameter that is required is missing.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `message` | string | no |  |  |

### MuteTargets

- Kind: structure
- Specifies which alarms an alarm mute rule applies to.<br>You can target up to 100 specific alarms by name. When a mute rule is active, the targeted alarms continue to evaluate metrics and transition between states, but their configured actions are muted.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `AlarmNames` | list<string> | yes | length 0..100 | The list of alarm names that this mute rule targets. You can specify up to 100 alarm names.<br>Each alarm name must be between 1 and 255 characters in length. The alarm names must match existing alarms in your Amazon Web Services account and region. |

### OTelEnrichmentMetricSelector

- Kind: structure
- Selects the metrics in one namespace, for use in the `IncludeFilters` or `ExcludeFilters` parameter of [StartOTelEnrichment](https://docs.aws.amazon.com/AmazonCloudWatch/latest/APIReference/API_StartOTelEnrichment.html) or [UpdateOTelEnrichment](https://docs.aws.amazon.com/AmazonCloudWatch/latest/APIReference/API_UpdateOTelEnrichment.html).<br>A maximum of 100 selectors is allowed across `IncludeFilters` and `ExcludeFilters` combined.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Namespace` | string | yes | length 1..255; pattern `^[^:]` | The namespace of the metrics to select. Namespaces are matched exactly and are case-sensitive. |
| `MetricNames` | list<string> | no | length 0..100 | The names of the metrics to select within the namespace. Metric names are matched exactly and are case-sensitive. If this parameter is omitted, every metric in the namespace is selected.<br>A maximum of 100 metric names is allowed for each selector. |

### OTelEnrichmentStatus

- Kind: enum
- The status of OTel enrichment for the account.

| Value | Description |
|---|---|
| `Running` |  |
| `Stopped` |  |

### PartialFailure

- Kind: structure
- This array is empty if the API operation was successful for all the rules specified in the request. If the operation could not process one of the rules, the following data is returned for each of those rules.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `FailureResource` | string | no |  | The specified rule that could not be deleted. |
| `ExceptionType` | string | no |  | The type of error. |
| `FailureCode` | string | no |  | The code of the error. |
| `FailureDescription` | string | no |  | A description of the error. |

### QueryType

- Kind: enum

| Value | Description |
|---|---|
| `PROMQL` |  |
| `SQL` |  |
| `METRIC_MATH` |  |

### Range

- Kind: structure
- Specifies one range of days or times to exclude from use for training an anomaly detection model.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `StartTime` | timestamp | yes |  | The start time of the range to exclude. The format is `yyyy-MM-dd'T'HH:mm:ss`. For example, `2019-07-01T23:59:59`. |
| `EndTime` | timestamp | yes |  | The end time of the range to exclude. The format is `yyyy-MM-dd'T'HH:mm:ss`. For example, `2019-07-01T23:59:59`. |

### RecentlyActive

- Kind: enum

| Value | Description |
|---|---|
| `PT3H` |  |

### ResourceConflict

- Kind: structure (error, client, HTTP 409)
- The operation could not be completed because the request conflicts with the current state of the alarm or its underlying scheduled query resource.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `message` | string | no | length 1..255 |  |

### ResourceMetricSelection

- Kind: structure
- Specifies which metrics Amazon CloudWatch collects for a resource metrics configuration. Include this in a [CreateResourceMetricsConfiguration](https://docs.aws.amazon.com/AmazonCloudWatch/latest/APIReference/API_CreateResourceMetricsConfiguration.html) or [UpdateResourceMetricsConfiguration](https://docs.aws.amazon.com/AmazonCloudWatch/latest/APIReference/API_UpdateResourceMetricsConfiguration.html) request to limit collection to a specific set of metrics. If you omit metric selections, Amazon CloudWatch collects all available detailed metrics for the resource.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `IncludeMetrics` | list<string> | yes | length 1..500 | The names of the metrics to collect for the resource. Amazon CloudWatch collects only the metrics that you list here. |

### ResourceMetricsConfiguration

- Kind: structure
- Represents a resource metrics configuration for an Amazon Web Services resource. A resource metrics configuration enables detailed metric collection for the resource that is identified by its Amazon Resource Name (ARN). Each Amazon Web Services resource can have only one resource metrics configuration.<br>This structure is returned by the [CreateResourceMetricsConfiguration](https://docs.aws.amazon.com/AmazonCloudWatch/latest/APIReference/API_CreateResourceMetricsConfiguration.html), [UpdateResourceMetricsConfiguration](https://docs.aws.amazon.com/AmazonCloudWatch/latest/APIReference/API_UpdateResourceMetricsConfiguration.html), and [GetResourceMetricsConfiguration](https://docs.aws.amazon.com/AmazonCloudWatch/latest/APIReference/API_GetResourceMetricsConfiguration.html) operations.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `ResourceArn` | string | yes | length 20..2048; pattern `^arn:[a-zA-Z0-9-]+:[a-zA-Z0-9-]+:[a-zA-Z0-9-]*:\d{12}:.+$` | The Amazon Resource Name (ARN) of the Amazon Web Services resource that this configuration applies to. |
| `CreatedAt` | timestamp | yes |  | The date and time that the resource metrics configuration was created. |
| `UpdatedAt` | timestamp | yes |  | The date and time that the resource metrics configuration was last updated. When the configuration is first created, this value is the same as `CreatedAt`. |
| `MetricSelections` | list<[ResourceMetricSelection](shapes-1.md#resourcemetricselection)> | no | length 1..1 | The metrics that Amazon CloudWatch collects for the resource. If this field is not present, Amazon CloudWatch collects all available detailed metrics for the resource. |

### ResourceNotFound

- Kind: structure (error, client, HTTP 404)
- The named resource does not exist.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `message` | string | no | length 1..255 |  |

### ResourceNotFoundException

- Kind: structure (error, client, HTTP 404)
- The named resource does not exist.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `ResourceType` | string | no |  |  |
| `ResourceId` | string | no |  |  |
| `Message` | string | no |  |  |

### Rule

- Kind: structure
- Defines the schedule configuration for an alarm mute rule.<br>The rule contains a schedule that specifies when and how long alarms should be muted. The schedule can be a recurring pattern using cron expressions or a one-time mute window using at expressions.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Schedule` | [Schedule](shapes-1.md#schedule) | yes |  | The schedule configuration that defines when the mute rule activates and how long it remains active. |

### ScanBy

- Kind: enum

| Value | Description |
|---|---|
| `TimestampDescending` |  |
| `TimestampAscending` |  |

### Schedule

- Kind: structure
- Specifies when and how long an alarm mute rule is active.<br>The schedule uses either a cron expression for recurring mute windows or an at expression for one-time mute windows. When the schedule activates, the mute rule mutes alarm actions for the specified duration.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Expression` | string | yes | length 1..256 | The schedule expression that defines when the mute rule activates. The expression must be between 1 and 256 characters in length.<br>You can use one of two expression formats:<br>- Cron expressions - For recurring mute windows. Format: `cron(Minutes Hours Day-of-month Month Day-of-week)`<br>Examples:<br>- `cron(0 2 * * *)` - Activates daily at 2:00 AM<br>- `cron(0 2 * * SUN)` - Activates every Sunday at 2:00 AM for weekly system maintenance<br>- `cron(0 1 1 * *)` - Activates on the first day of each month at 1:00 AM for monthly database maintenance<br>- `cron(0 18 * * FRI)` - Activates every Friday at 6:00 PM<br>- `cron(0 23 * * *)` - Activates every day at 11:00 PM during nightly backup operations<br>The characters `*`, `-`, and `,` are supported in all fields. English names can be used for the month (JAN-DEC) and day of week (SUN-SAT) fields.<br>- At expressions - For one-time mute windows. Format: `at(yyyy-MM-ddThh:mm)`<br>Examples:<br>- `at(2024-05-10T14:00)` - Activates once on May 10, 2024 at 2:00 PM during an active incident response session<br>- `at(2024-12-23T00:00)` - Activates once on December 23, 2024 at midnight during annual company shutdown |
| `Duration` | string | yes | length 1..50 | The length of time that alarms remain muted when the schedule activates. The duration must be between 1 and 50 characters in length.<br>Specify the duration using ISO 8601 duration format with a minimum of 1 minute (`PT1M`) and maximum of 15 days (`P15D`).<br>Examples:<br>- `PT4H` - 4 hours for weekly system maintenance<br>- `P2DT12H` - 2 days and 12 hours for weekend muting from Friday 6:00 PM to Monday 6:00 AM<br>- `PT6H` - 6 hours for monthly database maintenance<br>- `PT2H` - 2 hours for nightly backup operations<br>- `P7D` - 7 days for annual company shutdown<br>The duration begins when the schedule expression time is reached. For recurring schedules, the duration applies to each occurrence. |
| `Timezone` | string | no | length 1..50 | The time zone to use when evaluating the schedule expression. The time zone must be between 1 and 50 characters in length.<br>Specify the time zone using standard timezone identifiers (for example, `America/New_York`, `Europe/London`, or `Asia/Tokyo`).<br>If you don't specify a time zone, UTC is used by default. The time zone affects how cron and at expressions are interpreted, as well as start and expire dates you specify<br>Examples:<br>- `America/New_York` - Eastern Time (US)<br>- `America/Los_Angeles` - Pacific Time (US)<br>- `Europe/London` - British Time<br>- `Asia/Tokyo` - Japan Standard Time<br>- `UTC` - Coordinated Universal Time |

### ScheduleConfiguration

- Kind: structure
- Contains the schedule expression and time-range offsets that define when a scheduled query runs and what time range each execution covers.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `ScheduleExpression` | string | yes | length 1..256 | The schedule expression that defines how often the underlying CloudWatch Logs scheduled query runs. Specify a `rate()` expression, for example `rate(5 minutes)`. |
| `StartTimeOffset` | long | yes | range 1..2592000 | The offset, in seconds, before the scheduled execution time at which the query time range begins. For example, an offset of 360 (6 minutes) on a query running at 12:05:00 starts the query time range at 11:59:00. |
| `EndTimeOffset` | long | no | range 0..2592000 | The offset, in seconds, before the scheduled execution time at which the query time range ends. Must be non-negative and less than `StartTimeOffset`. The default is 0. |

### ScheduledQueryConfiguration

- Kind: structure
- The configuration of the CloudWatch Logs scheduled query that backs a log alarm.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `QueryString` | string | yes | length 0..10000 | The CloudWatch Logs query to execute on each scheduled run. Length constraints: maximum of 10,000 characters. |
| `LogGroupIdentifiers` | list<string> | no | length 1..50 | The log groups to query. Each entry can be a log group name or ARN. Use the ARN form when querying log groups in a different account (for example, when running cross-account queries from a monitoring account). The list must contain between 1 and 50 entries. |
| `QueryARN` | string | no | length 1..1024 | The Amazon Resource Name (ARN) of the CloudWatch Logs scheduled query that the alarm uses. This field is populated in `DescribeAlarms` responses. |
| `ScheduledQueryRoleARN` | string | yes | length 1..1024 | The Amazon Resource Name (ARN) of the IAM role that CloudWatch assumes when executing the scheduled query against the configured log groups. |
| `ScheduleConfiguration` | [ScheduleConfiguration](shapes-1.md#scheduleconfiguration) | yes |  | The schedule and time-range offset configuration for the underlying scheduled query. |
| `AggregationExpression` | string | yes | length 1..2048 | The expression that defines how to aggregate query results into one or more scalar values for alarm evaluation. For example, `count(*)` or `avg(latency) by host \| sort desc`. Length constraints: minimum 1 character, maximum 2048 characters. |
| `Tags` | list<[Tag](shapes-1.md#tag)> | no |  | A list of key-value pairs to associate with the underlying scheduled query resource. |

### SingleMetricAnomalyDetector

- Kind: structure
- Designates the CloudWatch metric and statistic that provides the time series the anomaly detector uses as input. If you have enabled unified cross-account observability, and this account is a monitoring account, the metric can be in the same account or a source account.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `AccountId` | string | no | length 1..255 | If the CloudWatch metric that provides the time series that the anomaly detector uses as input is in another account, specify that account ID here. If you omit this parameter, the current account is used. |
| `Namespace` | string | no | length 1..255; pattern `^[^:]` | The namespace of the metric to create the anomaly detection model for. |
| `MetricName` | string | no | length 1..255 | The name of the metric to create the anomaly detection model for. |
| `Dimensions` | list<[Dimension](shapes-1.md#dimension)> | no | length 0..30 | The metric dimensions to create the anomaly detection model for. |
| `Stat` | string | no | length 0..50; pattern `^(SampleCount\|Average\|Sum\|Minimum\|Maximum\|IQM\|(p\|tc\|tm\|ts\|wm)(\d{1,2}(\.\d{0,10})?\|100)\|[ou]\d+(\.\d*)?)(_E\|_L\|_H)?\|(TM\|TC\|TS\|WM)\(((((\d{1,2})(\.\d{0,10})?\|100(\.0{0,10})?)%)?:((\d{1,2})(\.\d{0,10})?\|100(\.0{0,10})?)%\|((\d{1,2})(\.\d{0,10})?\|100(\.0{0,10})?)%:(((\d{1,2})(\.\d{0,10})?\|100(\.0{0,10})?)%)?)\)\|(TM\|TC\|TS\|WM\|PR)\(((\d+(\.\d{0,10})?\|(\d+(\.\d{0,10})?[Ee][+-]?\d+)):((\d+(\.\d{0,10})?\|(\d+(\.\d{0,10})?[Ee][+-]?\d+)))?\|((\d+(\.\d{0,10})?\|(\d+(\.\d{0,10})?[Ee][+-]?\d+)))?:(\d+(\.\d{0,10})?\|(\d+(\.\d{0,10})?[Ee][+-]?\d+)))\)$` | The statistic to use for the metric and anomaly detection model. |

### SlidingWindow

- Kind: structure
- An evaluation window that advances each time the alarm is evaluated, forming a rolling time window. This is the default evaluation window. A sliding window has no additional configuration options.<br>Choose a sliding window when you need the fastest detection and the calendar boundaries of the data don't matter, such as for continuous performance, latency, or resource-exhaustion monitoring.

(no members)

### StandardUnit

- Kind: enum

| Value | Description |
|---|---|
| `Seconds` |  |
| `Microseconds` |  |
| `Milliseconds` |  |
| `Bytes` |  |
| `Kilobytes` |  |
| `Megabytes` |  |
| `Gigabytes` |  |
| `Terabytes` |  |
| `Bits` |  |
| `Kilobits` |  |
| `Megabits` |  |
| `Gigabits` |  |
| `Terabits` |  |
| `Percent` |  |
| `Count` |  |
| `Bytes/Second` |  |
| `Kilobytes/Second` |  |
| `Megabytes/Second` |  |
| `Gigabytes/Second` |  |
| `Terabytes/Second` |  |
| `Bits/Second` |  |
| `Kilobits/Second` |  |
| `Megabits/Second` |  |
| `Gigabits/Second` |  |
| `Terabits/Second` |  |
| `Count/Second` |  |
| `None` |  |

### StateValue

- Kind: enum

| Value | Description |
|---|---|
| `OK` |  |
| `ALARM` |  |
| `INSUFFICIENT_DATA` |  |

### Statistic

- Kind: enum

| Value | Description |
|---|---|
| `SampleCount` |  |
| `Average` |  |
| `Sum` |  |
| `Minimum` |  |
| `Maximum` |  |

### StatisticSet

- Kind: structure
- Represents a set of statistics that describes a specific metric.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `SampleCount` | double | yes |  | The number of samples used for the statistic set. |
| `Sum` | double | yes |  | The sum of values for the sample set. |
| `Minimum` | double | yes |  | The minimum value of the sample set. |
| `Maximum` | double | yes |  | The maximum value of the sample set. |

### StatusCode

- Kind: enum

| Value | Description |
|---|---|
| `Complete` |  |
| `InternalError` |  |
| `PartialData` |  |
| `Forbidden` |  |

### Tag

- Kind: structure
- A key-value pair associated with a CloudWatch resource.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Key` | string | yes | length 1..128 | A string that you can use to assign a value. The combination of tag keys and values can help you organize and categorize your resources. |
| `Value` | string | yes | length 0..256 | The value for the specified tag key. |

### ValidationException

- Kind: structure (error, client, HTTP 400)
- The request failed validation. One or more input parameters do not satisfy the constraints that the operation requires.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `message` | string | no |  |  |

### WallClockWindow

- Kind: structure
- An evaluation window that aligns the evaluated range to fixed clock boundaries that match the alarm's period, such as the top of the hour, midnight, or the start of the calendar week, optionally in a specific time zone.<br>When you use a wall clock window, the alarm's period must be 1 minute (60 seconds), 5 minutes (300 seconds), 1 hour (3,600 seconds), 1 day (86,400 seconds), or 1 week (604,800 seconds). Other period values aren't supported with a wall clock window.<br>Choose a wall clock window when your monitoring is tied to a business or calendar period, such as daily reports, batch jobs, or backups, or when you want alarm evaluations to match the periods shown on a metric dashboard.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Timezone` | string | no | length 1..50 | The time zone to use when the alarm aligns the evaluation window to clock boundaries. You can specify an IANA time zone name (for example, `America/New_York`), a fixed UTC offset (for example, `+05:30`), or an offset-prefixed identifier (for example, `UTC+05:30`). The offset must be aligned to a multiple of 5 minutes. If you don't specify a time zone, CloudWatch uses `UTC`.<br>The time zone affects window alignment for all periods, including periods of one hour or shorter. |

### WarmUpConfiguration

- Kind: structure
- The configuration settings that define the warm-up behavior for an alarm. Use these settings to delay alarm evaluation after you create or update the alarm, which reduces alarm noise while a new resource or service starts publishing data.<br>During the warm-up period, the alarm stays in `INSUFFICIENT_DATA` and does not perform alarm actions.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `WarmUpPeriodDurationInMinutes` | integer | yes | range 1..2880 | The length of the warm-up period, in minutes. After you create or update the alarm, the alarm stays in `INSUFFICIENT_DATA` for this duration. During this time, the alarm does not perform alarm actions.<br>You can change this value at any time, including after the warm-up period ends. If you change it after the warm-up period ends, the new value does not restart the warm-up period. |
| `OnlyStartEvaluatingAfterWarmUpPeriodEnds` | boolean | no |  | Specifies whether the alarm waits for the full warm-up period before it starts to evaluate. The default is `false`. If `true`, the alarm waits the entire `WarmUpPeriodDurationInMinutes` before it starts to evaluate, even if metric data arrives earlier. If `false`, the alarm ends the warm-up period early. Evaluation begins as soon as the alarm has enough metric data to fill its evaluation window. |

## Notes

- Source: https://github.com/aws/api-models-aws/blob/b62fee37db08daa9e8155b8217b59c755bf40ea0/models/cloudwatch/service/2010-08-01/cloudwatch-2010-08-01.json (api-models-aws commit `b62fee37db08daa9e8155b8217b59c755bf40ea0`, 2026-12-22).
- Deprecated: members of the data type `AnomalyDetector`: `Namespace` is marked deprecated in the Smithy model (`smithy.api#deprecated`, message "Use SingleMetricAnomalyDetector.Namespace property."); `MetricName` is marked deprecated in the Smithy model (`smithy.api#deprecated`, message "Use SingleMetricAnomalyDetector.MetricName property."); `Dimensions` is marked deprecated in the Smithy model (`smithy.api#deprecated`, message "Use SingleMetricAnomalyDetector.Dimensions property."); `Stat` is marked deprecated in the Smithy model (`smithy.api#deprecated`, message "Use SingleMetricAnomalyDetector.Stat property.").

## Related

- [README](README.md)
