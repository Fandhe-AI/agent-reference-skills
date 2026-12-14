---
source: https://github.com/aws/api-models-aws/blob/5f67801665323ce243c208079783ed895324e99a/models/devops-guru/service/2020-12-01/devops-guru-2020-12-01.json
---

# Amazon DevOps Guru data types (devops-guru) (part 1/2)

## Signature / Usage

Structures, unions, enums and errors referenced by the operations of `devops-guru`.

Snippet taken from https://github.com/aws/api-models-aws/blob/5f67801665323ce243c208079783ed895324e99a/models/devops-guru/service/2020-12-01/devops-guru-2020-12-01.json#L3629-L3639 (shape `ListAnomaliesForInsightFilters`, lines 3629-3639 of the model file, verbatim):

```json
    "com.amazonaws.devopsguru#ListAnomaliesForInsightFilters": {
      "type": "structure",
      "members": {
        "ServiceCollection": {
          "target": "com.amazonaws.devopsguru#ServiceCollection"
        }
      },
      "traits": {
        "smithy.api#documentation": "<p>\n\t\t\tSpecifies one or more service names that are used to list anomalies. \n\t\t</p>"
      }
    },
```

## Options / Props

### AccessDeniedException

- Kind: structure (error, client, HTTP 403)
- You don't have permissions to perform the requested operation. The user or role that is making the request must have at least one IAM permissions policy attached that grants the required permissions. For more information, see [Access Management](https://docs.aws.amazon.com/IAM/latest/UserGuide/access.html) in the IAM User Guide.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Message` | string | yes |  |  |

### AccountHealth

- Kind: structure
- Returns the number of open reactive insights, the number of open proactive insights, and the number of metrics analyzed in your Amazon Web Services account. Use these numbers to gauge the health of operations in your Amazon Web Services account.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `AccountId` | string | no | length 12..12; pattern `^\d{12}$` | The ID of the Amazon Web Services account. |
| `Insight` | [AccountInsightHealth](shapes-1.md#accountinsighthealth) | no |  | Information about the health of the Amazon Web Services resources in your account, including the number of open proactive, open reactive insights, and the Mean Time to Recover (MTTR) of closed insights. |

### AccountInsightHealth

- Kind: structure
- Information about the number of open reactive and proactive insights that can be used to gauge the health of your system.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `OpenProactiveInsights` | integer | no | model default `0` | An integer that specifies the number of open proactive insights in your Amazon Web Services account. |
| `OpenReactiveInsights` | integer | no | model default `0` | An integer that specifies the number of open reactive insights in your Amazon Web Services account. |

### AmazonCodeGuruProfilerIntegration

- Kind: structure
- Information about your account's integration with Amazon CodeGuru Profiler. This returns whether DevOps Guru is configured to consume recommendations generated from Amazon CodeGuru Profiler.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Status` | [EventSourceOptInStatus](shapes-1.md#eventsourceoptinstatus) | no |  | The status of the CodeGuru Profiler integration. Specifies if DevOps Guru is enabled to consume recommendations that are generated from Amazon CodeGuru Profiler. |

### AnomalousLogGroup

- Kind: structure
- An Amazon CloudWatch log group that contains log anomalies and is used to generate an insight.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `LogGroupName` | string | no | length 1..512 | The name of the CloudWatch log group. |
| `ImpactStartTime` | timestamp | no |  | The time the anomalous log events began. The impact start time indicates the time of the first log anomaly event that occurs. |
| `ImpactEndTime` | timestamp | no |  | The time the anomalous log events stopped. |
| `NumberOfLogLinesScanned` | integer | no | model default `0` | The number of log lines that were scanned for anomalous log events. |
| `LogAnomalyShowcases` | list<[LogAnomalyShowcase](shapes-1.md#loganomalyshowcase)> | no | length 0..20 | The log anomalies in the log group. Each log anomaly displayed represents a cluster of similar anomalous log events. |

### AnomalyReportedTimeRange

- Kind: structure
- A time range that specifies when DevOps Guru opens and then closes an anomaly. This is different from `AnomalyTimeRange`, which specifies the time range when DevOps Guru actually observes the anomalous behavior.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `OpenTime` | timestamp | yes |  | The time when an anomaly is opened. |
| `CloseTime` | timestamp | no |  | The time when an anomaly is closed. |

### AnomalyResource

- Kind: structure
- The Amazon Web Services resources in which DevOps Guru detected unusual behavior that resulted in the generation of an anomaly. When DevOps Guru detects multiple related anomalies, it creates and insight with details about the anomalous behavior and suggestions about how to correct the problem.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Name` | string | no |  | The name of the Amazon Web Services resource. |
| `Type` | string | no | length 1..256; pattern `^[a-zA-Z]+[a-zA-Z0-9-_:]*$` | The type of the Amazon Web Services resource. |

### AnomalySeverity

- Kind: enum

| Value | Description |
|---|---|
| `LOW` |  |
| `MEDIUM` |  |
| `HIGH` |  |

### AnomalySourceDetails

- Kind: structure
- Details about the source of the anomalous operational data that triggered the anomaly.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `CloudWatchMetrics` | list<[CloudWatchMetricsDetail](shapes-1.md#cloudwatchmetricsdetail)> | no |  | An array of `CloudWatchMetricsDetail` objects that contain information about analyzed CloudWatch metrics that show anomalous behavior. |
| `PerformanceInsightsMetrics` | list<[PerformanceInsightsMetricsDetail](shapes-1.md#performanceinsightsmetricsdetail)> | no |  | An array of `PerformanceInsightsMetricsDetail` objects that contain information about analyzed Performance Insights metrics that show anomalous behavior. |

### AnomalySourceMetadata

- Kind: structure
- Metadata about the detection source that generates proactive anomalies. The anomaly is detected using analysis of the metric data over a period of time

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Source` | string | no |  | The source of the anomaly. |
| `SourceResourceName` | string | no |  | The name of the anomaly's resource. |
| `SourceResourceType` | string | no | length 1..256; pattern `^[a-zA-Z]+[a-zA-Z0-9-_:]*$` | The anomaly's resource type. |

### AnomalyStatus

- Kind: enum

| Value | Description |
|---|---|
| `ONGOING` |  |
| `CLOSED` |  |

### AnomalyTimeRange

- Kind: structure
- A time range that specifies when the observed unusual behavior in an anomaly started and ended. This is different from `AnomalyReportedTimeRange`, which specifies the time range when DevOps Guru opens and then closes an anomaly.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `StartTime` | timestamp | yes |  | The time when the anomalous behavior started. |
| `EndTime` | timestamp | no |  | The time when the anomalous behavior ended. |

### AnomalyType

- Kind: enum

| Value | Description |
|---|---|
| `CAUSAL` |  |
| `CONTEXTUAL` |  |

### CloudFormationCollection

- Kind: structure
- Information about Amazon Web Services CloudFormation stacks. You can use up to 500 stacks to specify which Amazon Web Services resources in your account to analyze. For more information, see [Stacks](https://docs.aws.amazon.com/AWSCloudFormation/latest/UserGuide/stacks.html) in the Amazon Web Services CloudFormation User Guide.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `StackNames` | list<string> | no |  | An array of CloudFormation stack names. |

### CloudFormationCollectionFilter

- Kind: structure
- Information about Amazon Web Services CloudFormation stacks. You can use up to 500 stacks to specify which Amazon Web Services resources in your account to analyze. For more information, see [Stacks](https://docs.aws.amazon.com/AWSCloudFormation/latest/UserGuide/stacks.html) in the Amazon Web Services CloudFormation User Guide.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `StackNames` | list<string> | no |  | An array of CloudFormation stack names. |

### CloudFormationCostEstimationResourceCollectionFilter

- Kind: structure
- Information about an Amazon Web Services CloudFormation stack used to create a monthly cost estimate for DevOps Guru to analyze Amazon Web Services resources. The maximum number of stacks you can specify for a cost estimate is one. The estimate created is for the cost to analyze the Amazon Web Services resources defined by the stack. For more information, see [Stacks](https://docs.aws.amazon.com/AWSCloudFormation/latest/UserGuide/stacks.html) in the Amazon Web Services CloudFormation User Guide.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `StackNames` | list<string> | no | length 1..1 | An array of CloudFormation stack names. Its size is fixed at 1 item. |

### CloudFormationHealth

- Kind: structure
- Information about the health of Amazon Web Services resources in your account that are specified by an Amazon Web Services CloudFormation stack.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `StackName` | string | no | length 1..128; pattern `^[a-zA-Z*]+[a-zA-Z0-9-]*$` | The name of the CloudFormation stack. |
| `Insight` | [InsightHealth](shapes-1.md#insighthealth) | no |  | Information about the health of the Amazon Web Services resources in your account that are specified by an Amazon Web Services CloudFormation stack, including the number of open proactive, open reactive insights, and the Mean Time to Recover (MTTR) of closed insights. |
| `AnalyzedResourceCount` | long | no |  | Number of resources that DevOps Guru is monitoring in your account that are specified by an Amazon Web Services CloudFormation stack. |

### CloudWatchMetricDataStatusCode

- Kind: enum

| Value | Description |
|---|---|
| `Complete` |  |
| `InternalError` |  |
| `PartialData` |  |

### CloudWatchMetricsDataSummary

- Kind: structure
- Contains information about the analyzed metrics that displayed anomalous behavior.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `TimestampMetricValuePairList` | list<[TimestampMetricValuePair](shapes-1.md#timestampmetricvaluepair)> | no |  | This is a list of Amazon CloudWatch metric values at given timestamp. |
| `StatusCode` | [CloudWatchMetricDataStatusCode](shapes-1.md#cloudwatchmetricdatastatuscode) | no |  | This is an enum of the status showing whether the metric value pair list has partial or complete data, or if there was an error. |

### CloudWatchMetricsDetail

- Kind: structure
- Information about an Amazon CloudWatch metric.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `MetricName` | string | no |  | The name of the CloudWatch metric. |
| `Namespace` | string | no |  | The namespace of the CloudWatch metric. A namespace is a container for CloudWatch metrics. |
| `Dimensions` | list<[CloudWatchMetricsDimension](shapes-1.md#cloudwatchmetricsdimension)> | no |  | An array of CloudWatch dimensions associated with |
| `Stat` | [CloudWatchMetricsStat](shapes-1.md#cloudwatchmetricsstat) | no |  | The type of statistic associated with the CloudWatch metric. For more information, see [Statistics](https://docs.aws.amazon.com/AmazonCloudWatch/latest/monitoring/cloudwatch_concepts.html#Statistic) in the Amazon CloudWatch User Guide. |
| `Unit` | string | no |  | The unit of measure used for the CloudWatch metric. For example, `Bytes`, `Seconds`, `Count`, and `Percent`. |
| `Period` | integer | no | model default `0` | The length of time associated with the CloudWatch metric in number of seconds. |
| `MetricDataSummary` | [CloudWatchMetricsDataSummary](shapes-1.md#cloudwatchmetricsdatasummary) | no |  | This object returns anomaly metric data. |

### CloudWatchMetricsDimension

- Kind: structure
- The dimension of an Amazon CloudWatch metric that is used when DevOps Guru analyzes the resources in your account for operational problems and anomalous behavior. A dimension is a name/value pair that is part of the identity of a metric. A metric can have up to 10 dimensions. For more information, see [Dimensions](https://docs.aws.amazon.com/AmazonCloudWatch/latest/monitoring/cloudwatch_concepts.html#Dimension) in the Amazon CloudWatch User Guide.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Name` | string | no |  | The name of the CloudWatch dimension. |
| `Value` | string | no |  | The value of the CloudWatch dimension. |

### CloudWatchMetricsStat

- Kind: enum

| Value | Description |
|---|---|
| `Sum` |  |
| `Average` |  |
| `SampleCount` |  |
| `Minimum` |  |
| `Maximum` |  |
| `p99` |  |
| `p90` |  |
| `p50` |  |

### ConflictException

- Kind: structure (error, client, HTTP 409)
- An exception that is thrown when a conflict occurs.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Message` | string | yes |  |  |
| `ResourceId` | string | yes |  | The ID of the Amazon Web Services resource in which a conflict occurred. |
| `ResourceType` | string | yes |  | The type of the Amazon Web Services resource in which a conflict occurred. |

### CostEstimationResourceCollectionFilter

- Kind: structure
- Information about a filter used to specify which Amazon Web Services resources are analyzed to create a monthly DevOps Guru cost estimate. For more information, see [Estimate your Amazon DevOps Guru costs](https://docs.aws.amazon.com/devops-guru/latest/userguide/cost-estimate.html) and [Amazon DevOps Guru pricing](http://aws.amazon.com/devops-guru/pricing/).

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `CloudFormation` | [CloudFormationCostEstimationResourceCollectionFilter](shapes-1.md#cloudformationcostestimationresourcecollectionfilter) | no |  | An object that specifies the CloudFormation stack that defines the Amazon Web Services resources used to create a monthly estimate for DevOps Guru. |
| `Tags` | list<[TagCostEstimationResourceCollectionFilter](shapes-1.md#tagcostestimationresourcecollectionfilter)> | no |  | The Amazon Web Services tags used to filter the resource collection that is used for a cost estimate.<br>Tags help you identify and organize your Amazon Web Services resources. Many Amazon Web Services services support tagging, so you can assign the same tag to resources from different services to indicate that the resources are related. For example, you can assign the same tag to an Amazon DynamoDB table resource that you assign to an Lambda function. For more information about using tags, see the [Tagging best practices](https://docs.aws.amazon.com/whitepapers/latest/tagging-best-practices/tagging-best-practices.html) whitepaper.<br>Each Amazon Web Services tag has two parts.<br>- A tag key (for example, `CostCenter`, `Environment`, `Project`, or `Secret`). Tag keys are case-sensitive.<br>- An optional field known as a tag value (for example, `111122223333`, `Production`, or a team name). Omitting the tag value is the same as using an empty string. Like tag keys, tag values are case-sensitive.<br>Together these are known as key-value pairs.<br>Important:<br>The string used for a key in a tag that you use to define your resource coverage must begin with the prefix `Devops-guru-`. The tag key might be `DevOps-Guru-deployment-application` or `devops-guru-rds-application`. When you create a key, the case of characters in the key can be whatever you choose. After you create a key, it is case-sensitive. For example, DevOps Guru works with a key named `devops-guru-rds` and a key named `DevOps-Guru-RDS`, and these act as two different keys. Possible key/value pairs in your application might be `Devops-Guru-production-application/RDS` or `Devops-Guru-production-application/containers`. |

### CostEstimationServiceResourceState

- Kind: enum

| Value | Description |
|---|---|
| `ACTIVE` |  |
| `INACTIVE` |  |

### CostEstimationStatus

- Kind: enum

| Value | Description |
|---|---|
| `ONGOING` |  |
| `COMPLETED` |  |

### CostEstimationTimeRange

- Kind: structure
- The time range of a cost estimation.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `StartTime` | timestamp | no |  | The start time of the cost estimation. |
| `EndTime` | timestamp | no |  | The end time of the cost estimation. |

### EndTimeRange

- Kind: structure
- A range of time that specifies when anomalous behavior in an anomaly or insight ended.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `FromTime` | timestamp | no |  | The earliest end time in the time range. |
| `ToTime` | timestamp | no |  | The latest end time in the time range. |

### Event

- Kind: structure
- An Amazon Web Services resource event. Amazon Web Services resource events and metrics are analyzed by DevOps Guru to find anomalous behavior and provide recommendations to improve your operational solutions.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `ResourceCollection` | [ResourceCollection](shapes-1.md#resourcecollection) | no |  |  |
| `Id` | string | no |  | The ID of the event. |
| `Time` | timestamp | no |  | A `Timestamp` that specifies the time the event occurred. |
| `EventSource` | string | no | length 10..50; pattern `^[a-z]+[a-z0-9]*\.amazonaws\.com\|aws\.events$` | The Amazon Web Services source that emitted the event. |
| `Name` | string | no | length 0..50 | The name of the event. |
| `DataSource` | [EventDataSource](shapes-1.md#eventdatasource) | no |  | The source, `AWS_CLOUD_TRAIL` or `AWS_CODE_DEPLOY`, where DevOps Guru analysis found the event. |
| `EventClass` | [EventClass](shapes-1.md#eventclass) | no |  | The class of the event. The class specifies what the event is related to, such as an infrastructure change, a deployment, or a schema change. |
| `Resources` | list<[EventResource](shapes-1.md#eventresource)> | no |  | An `EventResource` object that contains information about the resource that emitted the event. |

### EventClass

- Kind: enum

| Value | Description |
|---|---|
| `INFRASTRUCTURE` |  |
| `DEPLOYMENT` |  |
| `SECURITY_CHANGE` |  |
| `CONFIG_CHANGE` |  |
| `SCHEMA_CHANGE` |  |

### EventDataSource

- Kind: enum

| Value | Description |
|---|---|
| `AWS_CLOUD_TRAIL` |  |
| `AWS_CODE_DEPLOY` |  |

### EventResource

- Kind: structure
- The Amazon Web Services resource that emitted an event. Amazon Web Services resource events and metrics are analyzed by DevOps Guru to find anomalous behavior and provide recommendations to improve your operational solutions.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Type` | string | no | length 0..2048; pattern `^.*$` | The type of resource that emitted an event. |
| `Name` | string | no | length 0..2048; pattern `^.*$` | The name of the resource that emitted an event. |
| `Arn` | string | no | length 36..2048; pattern `^arn:aws[-a-z]*:[a-z0-9-]*:[a-z0-9-]*:\d{12}:.*$` | The Amazon Resource Name (ARN) of the resource that emitted an event. |

### EventSourceOptInStatus

- Kind: enum

| Value | Description |
|---|---|
| `ENABLED` |  |
| `DISABLED` |  |

### EventSourcesConfig

- Kind: structure
- Information about the integration of DevOps Guru as consumer with another AWS service, such as AWS CodeGuru Profiler via EventBridge.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `AmazonCodeGuruProfiler` | [AmazonCodeGuruProfilerIntegration](shapes-1.md#amazoncodeguruprofilerintegration) | no |  | Information about whether DevOps Guru is configured to consume recommendations which are generated from AWS CodeGuru Profiler. |

### EventTimeRange

- Kind: structure
- The time range during which an Amazon Web Services event occurred. Amazon Web Services resource events and metrics are analyzed by DevOps Guru to find anomalous behavior and provide recommendations to improve your operational solutions.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `FromTime` | timestamp | yes |  | The time when the event started. |
| `ToTime` | timestamp | yes |  | The time when the event ended. |

### InsightFeedback

- Kind: structure
- Information about insight feedback received from a customer.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Id` | string | no | length 1..100; pattern `^[\w-]*$` | The insight feedback ID. |
| `Feedback` | [InsightFeedbackOption](shapes-1.md#insightfeedbackoption) | no |  | The feedback provided by the customer. |

### InsightFeedbackOption

- Kind: enum

| Value | Description |
|---|---|
| `VALID_COLLECTION` |  |
| `RECOMMENDATION_USEFUL` |  |
| `ALERT_TOO_SENSITIVE` |  |
| `DATA_NOISY_ANOMALY` |  |
| `DATA_INCORRECT` |  |

### InsightHealth

- Kind: structure
- Information about the number of open reactive and proactive insights that can be used to gauge the health of your system.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `OpenProactiveInsights` | integer | no | model default `0` | The number of open proactive insights. |
| `OpenReactiveInsights` | integer | no | model default `0` | The number of open reactive insights. |
| `MeanTimeToRecoverInMilliseconds` | long | no |  | The Meant Time to Recover (MTTR) for the insight. |

### InsightSeverity

- Kind: enum

| Value | Description |
|---|---|
| `LOW` |  |
| `MEDIUM` |  |
| `HIGH` |  |

### InsightStatus

- Kind: enum

| Value | Description |
|---|---|
| `ONGOING` |  |
| `CLOSED` |  |

### InsightTimeRange

- Kind: structure
- A time ranged that specifies when the observed behavior in an insight started and ended.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `StartTime` | timestamp | yes |  | The time when the behavior described in an insight started. |
| `EndTime` | timestamp | no |  | The time when the behavior described in an insight ended. |

### InsightType

- Kind: enum

| Value | Description |
|---|---|
| `REACTIVE` |  |
| `PROACTIVE` |  |

### InternalServerException

- Kind: structure (error, server, HTTP 500)
- An internal failure in an Amazon service occurred.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Message` | string | yes |  |  |
| `RetryAfterSeconds` | integer | no | model default `0` | The number of seconds after which the action that caused the internal server exception can be retried. |

### KMSServerSideEncryptionIntegration

- Kind: structure
- Information about the KMS encryption used with DevOps Guru.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `KMSKeyId` | string | no | length 1..2048; pattern `^.*$` | Describes the specified KMS key.<br>To specify a KMS key, use its key ID, key ARN, alias name, or alias ARN. When using an alias name, prefix it with "alias/". If you specify a predefined Amazon Web Services alias (an Amazon Web Services alias with no key ID), Amazon Web Services KMS associates the alias with an Amazon Web Services managed key and returns its KeyId and Arn in the response. To specify a KMS key in a different Amazon Web Services account, you must use the key ARN or alias ARN.<br>For example:<br>Key ID: 1234abcd-12ab-34cd-56ef-1234567890ab<br>Key ARN: arn:aws:kms:us-east-2:111122223333:key/1234abcd-12ab-34cd-56ef-1234567890ab<br>Alias name: alias/ExampleAlias<br>Alias ARN: arn:aws:kms:us-east-2:111122223333:alias/ExampleAlias |
| `OptInStatus` | [OptInStatus](shapes-1.md#optinstatus) | no |  | Specifies if DevOps Guru is enabled for customer managed keys. |
| `Type` | [ServerSideEncryptionType](shapes-1.md#serversideencryptiontype) | no |  | The type of KMS key used. Customer managed keys are the KMS keys that you create. Amazon Web Services owned keys are keys that are owned and managed by DevOps Guru. |

### KMSServerSideEncryptionIntegrationConfig

- Kind: structure
- Information about whether DevOps Guru is configured to encrypt server-side data using KMS.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `KMSKeyId` | string | no | length 1..2048; pattern `^.*$` | Describes the specified KMS key.<br>To specify a KMS key, use its key ID, key ARN, alias name, or alias ARN. When using an alias name, prefix it with "alias/". If you specify a predefined Amazon Web Services alias (an Amazon Web Services alias with no key ID), Amazon Web Services KMS associates the alias with an Amazon Web Services managed key and returns its KeyId and Arn in the response. To specify a KMS key in a different Amazon Web Services account, you must use the key ARN or alias ARN.<br>For example:<br>Key ID: 1234abcd-12ab-34cd-56ef-1234567890ab<br>Key ARN: arn:aws:kms:us-east-2:111122223333:key/1234abcd-12ab-34cd-56ef-1234567890ab<br>Alias name: alias/ExampleAlias<br>Alias ARN: arn:aws:kms:us-east-2:111122223333:alias/ExampleAlias |
| `OptInStatus` | [OptInStatus](shapes-1.md#optinstatus) | no |  | Specifies if DevOps Guru is enabled for KMS integration. |
| `Type` | [ServerSideEncryptionType](shapes-1.md#serversideencryptiontype) | no |  | The type of KMS key used. Customer managed keys are the KMS keys that you create. Amazon Web Services owned keys are keys that are owned and managed by DevOps Guru. |

### ListAnomaliesForInsightFilters

- Kind: structure
- Specifies one or more service names that are used to list anomalies.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `ServiceCollection` | [ServiceCollection](shapes-1.md#servicecollection) | no |  |  |

### ListEventsFilters

- Kind: structure
- Filters you can use to specify which events are returned when `ListEvents` is called.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `InsightId` | string | no | length 1..100; pattern `^[\w-]*$` | An ID of an insight that is related to the events you want to filter for. |
| `EventTimeRange` | [EventTimeRange](shapes-1.md#eventtimerange) | no |  | A time range during which you want the filtered events to have occurred. |
| `EventClass` | [EventClass](shapes-1.md#eventclass) | no |  | The class of the events you want to filter for, such as an infrastructure change, a deployment, or a schema change. |
| `EventSource` | string | no | length 10..50; pattern `^[a-z]+[a-z0-9]*\.amazonaws\.com\|aws\.events$` | The Amazon Web Services source that emitted the events you want to filter for. |
| `DataSource` | [EventDataSource](shapes-1.md#eventdatasource) | no |  | The source, `AWS_CLOUD_TRAIL` or `AWS_CODE_DEPLOY`, of the events you want returned. |
| `ResourceCollection` | [ResourceCollection](shapes-1.md#resourcecollection) | no |  |  |

### ListInsightsAnyStatusFilter

- Kind: structure
- Used to filter for insights that have any status.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Type` | [InsightType](shapes-1.md#insighttype) | yes |  | Use to filter for either `REACTIVE` or `PROACTIVE` insights. |
| `StartTimeRange` | [StartTimeRange](shapes-1.md#starttimerange) | yes |  | A time range used to specify when the behavior of the filtered insights started. |

### ListInsightsClosedStatusFilter

- Kind: structure
- Used to filter for insights that have the status `CLOSED`.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Type` | [InsightType](shapes-1.md#insighttype) | yes |  | Use to filter for either `REACTIVE` or `PROACTIVE` insights. |
| `EndTimeRange` | [EndTimeRange](shapes-1.md#endtimerange) | yes |  | A time range used to specify when the behavior of the filtered insights ended. |

### ListInsightsOngoingStatusFilter

- Kind: structure
- Used to filter for insights that have the status `ONGOING`.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Type` | [InsightType](shapes-1.md#insighttype) | yes |  | Use to filter for either `REACTIVE` or `PROACTIVE` insights. |

### ListInsightsStatusFilter

- Kind: structure
- A filter used by `ListInsights` to specify which insights to return.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Ongoing` | [ListInsightsOngoingStatusFilter](shapes-1.md#listinsightsongoingstatusfilter) | no |  | A `ListInsightsAnyStatusFilter` that specifies ongoing insights that are either `REACTIVE` or `PROACTIVE`. |
| `Closed` | [ListInsightsClosedStatusFilter](shapes-1.md#listinsightsclosedstatusfilter) | no |  | A `ListInsightsClosedStatusFilter` that specifies closed insights that are either `REACTIVE` or `PROACTIVE`. |
| `Any` | [ListInsightsAnyStatusFilter](shapes-1.md#listinsightsanystatusfilter) | no |  | A `ListInsightsAnyStatusFilter` that specifies insights of any status that are either `REACTIVE` or `PROACTIVE`. |

### ListMonitoredResourcesFilters

- Kind: structure
- Filters to determine which monitored resources you want to retrieve. You can filter by resource type or resource permission status.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `ResourcePermission` | [ResourcePermission](shapes-1.md#resourcepermission) | yes |  | The permission status of a resource. |
| `ResourceTypeFilters` | list<[ResourceTypeFilter](shapes-1.md#resourcetypefilter)> | yes |  | The type of resource that you wish to retrieve, such as log groups. |

### Locale

- Kind: enum

| Value | Description |
|---|---|
| `DE_DE` |  |
| `EN_US` |  |
| `EN_GB` |  |
| `ES_ES` |  |
| `FR_FR` |  |
| `IT_IT` |  |
| `JA_JP` |  |
| `KO_KR` |  |
| `PT_BR` |  |
| `ZH_CN` |  |
| `ZH_TW` |  |

### LogAnomalyClass

- Kind: structure
- Information about an anomalous log event found within a log group.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `LogStreamName` | string | no | length 1..512 | The name of the Amazon CloudWatch log stream that the anomalous log event belongs to. A log stream is a sequence of log events that share the same source. |
| `LogAnomalyType` | [LogAnomalyType](shapes-1.md#loganomalytype) | no |  | The type of log anomaly that has been detected. |
| `LogAnomalyToken` | string | no | length 1..2048 | The token where the anomaly was detected. This may refer to an exception or another location, or it may be blank for log anomalies such as format anomalies. |
| `LogEventId` | string | no | length 1..512 | The ID of the log event. |
| `Explanation` | string | no | length 1..2048 | The explanation for why the log event is considered an anomaly. |
| `NumberOfLogLinesOccurrences` | integer | no | model default `0` | The number of log lines where this anomalous log event occurs. |
| `LogEventTimestamp` | timestamp | no |  | The time of the first occurrence of the anomalous log event. |

### LogAnomalyShowcase

- Kind: structure
- A cluster of similar anomalous log events found within a log group.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `LogAnomalyClasses` | list<[LogAnomalyClass](shapes-1.md#loganomalyclass)> | no | length 0..10 | A list of anomalous log events that may be related. |

### LogAnomalyType

- Kind: enum

| Value | Description |
|---|---|
| `KEYWORD` |  |
| `KEYWORD_TOKEN` |  |
| `FORMAT` |  |
| `HTTP_CODE` |  |
| `BLOCK_FORMAT` |  |
| `NUMERICAL_POINT` |  |
| `NUMERICAL_NAN` |  |
| `NEW_FIELD_NAME` |  |

### LogsAnomalyDetectionIntegration

- Kind: structure
- Information about the integration of DevOps Guru with CloudWatch log groups for log anomaly detection.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `OptInStatus` | [OptInStatus](shapes-1.md#optinstatus) | no |  | Specifies if DevOps Guru is configured to perform log anomaly detection on CloudWatch log groups. |

### LogsAnomalyDetectionIntegrationConfig

- Kind: structure
- Information about the integration of DevOps Guru with CloudWatch log groups for log anomaly detection. You can use this to update the configuration.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `OptInStatus` | [OptInStatus](shapes-1.md#optinstatus) | no |  | Specifies if DevOps Guru is configured to perform log anomaly detection on CloudWatch log groups. |

### MonitoredResourceIdentifier

- Kind: structure
- Information about the resource that is being monitored, including the name of the resource, the type of resource, and whether or not permission is given to DevOps Guru to access that resource.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `MonitoredResourceName` | string | no | length 1..512; pattern `^[\.\-_\/#A-Za-z0-9]+$` | The name of the resource being monitored. |
| `Type` | string | no | length 1..256; pattern `^[a-zA-Z]+[a-zA-Z0-9-_:]*$` | The type of resource being monitored. |
| `ResourcePermission` | [ResourcePermission](shapes-1.md#resourcepermission) | no |  | The permission status of a resource. |
| `LastUpdated` | timestamp | no |  | The time at which DevOps Guru last updated this resource. |
| `ResourceCollection` | [ResourceCollection](shapes-1.md#resourcecollection) | no |  |  |

### NotificationChannel

- Kind: structure
- Information about a notification channel. A notification channel is used to notify you when DevOps Guru creates an insight. The one supported notification channel is Amazon Simple Notification Service (Amazon SNS).<br>If you use an Amazon SNS topic in another account, you must attach a policy to it that grants DevOps Guru permission to send it notifications. DevOps Guru adds the required policy on your behalf to send notifications using Amazon SNS in your account. DevOps Guru only supports standard SNS topics. For more information, see [Permissions for Amazon SNS topics](https://docs.aws.amazon.com/devops-guru/latest/userguide/sns-required-permissions.html).<br>If you use an Amazon SNS topic that is encrypted by an Amazon Web Services Key Management Service customer-managed key (CMK), then you must add permissions to the CMK. For more information, see [Permissions for Amazon Web Services KMS–encrypted Amazon SNS topics](https://docs.aws.amazon.com/devops-guru/latest/userguide/sns-kms-permissions.html).

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Id` | string | no | length 36..36; pattern `^[a-f0-9]{8}-[a-f0-9]{4}-[a-f0-9]{4}-[a-f0-9]{4}-[a-f0-9]{12}$` | The ID of a notification channel. |
| `Config` | [NotificationChannelConfig](shapes-1.md#notificationchannelconfig) | no |  | A `NotificationChannelConfig` object that contains information about configured notification channels. |

### NotificationChannelConfig

- Kind: structure
- Information about notification channels you have configured with DevOps Guru. The one supported notification channel is Amazon Simple Notification Service (Amazon SNS).

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Sns` | [SnsChannelConfig](shapes-1.md#snschannelconfig) | yes |  | Information about a notification channel configured in DevOps Guru to send notifications when insights are created.<br>If you use an Amazon SNS topic in another account, you must attach a policy to it that grants DevOps Guru permission to send it notifications. DevOps Guru adds the required policy on your behalf to send notifications using Amazon SNS in your account. DevOps Guru only supports standard SNS topics. For more information, see [Permissions for Amazon SNS topics](https://docs.aws.amazon.com/devops-guru/latest/userguide/sns-required-permissions.html).<br>If you use an Amazon SNS topic that is encrypted by an Amazon Web Services Key Management Service customer-managed key (CMK), then you must add permissions to the CMK. For more information, see [Permissions for Amazon Web Services KMS–encrypted Amazon SNS topics](https://docs.aws.amazon.com/devops-guru/latest/userguide/sns-kms-permissions.html). |
| `Filters` | [NotificationFilterConfig](shapes-1.md#notificationfilterconfig) | no |  | The filter configurations for the Amazon SNS notification topic you use with DevOps Guru. If you do not provide filter configurations, the default configurations are to receive notifications for all message types of `High` or `Medium` severity. |

### NotificationFilterConfig

- Kind: structure
- The filter configurations for the Amazon SNS notification topic you use with DevOps Guru. You can choose to specify which events or message types to receive notifications for. You can also choose to specify which severity levels to receive notifications for.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Severities` | list<[InsightSeverity](shapes-1.md#insightseverity)> | no | length 0..3 | The severity levels that you want to receive notifications for. For example, you can choose to receive notifications only for insights with `HIGH` and `MEDIUM` severity levels. For more information, see [Understanding insight severities](https://docs.aws.amazon.com/devops-guru/latest/userguide/working-with-insights.html#understanding-insights-severities). |
| `MessageTypes` | list<[NotificationMessageType](shapes-1.md#notificationmessagetype)> | no | length 0..5 | The events that you want to receive notifications for. For example, you can choose to receive notifications only when the severity level is upgraded or a new insight is created. |

### NotificationMessageType

- Kind: enum

| Value | Description |
|---|---|
| `NEW_INSIGHT` |  |
| `CLOSED_INSIGHT` |  |
| `NEW_ASSOCIATION` |  |
| `SEVERITY_UPGRADED` |  |
| `NEW_RECOMMENDATION` |  |

### OpsCenterIntegration

- Kind: structure
- Information about whether DevOps Guru is configured to create an OpsItem in Amazon Web Services Systems Manager OpsCenter for each created insight.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `OptInStatus` | [OptInStatus](shapes-1.md#optinstatus) | no |  | Specifies if DevOps Guru is enabled to create an Amazon Web Services Systems Manager OpsItem for each created insight. |

### OpsCenterIntegrationConfig

- Kind: structure
- Information about whether DevOps Guru is configured to create an OpsItem in Amazon Web Services Systems Manager OpsCenter for each created insight. You can use this to update the configuration.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `OptInStatus` | [OptInStatus](shapes-1.md#optinstatus) | no |  | Specifies if DevOps Guru is enabled to create an Amazon Web Services Systems Manager OpsItem for each created insight. |

### OptInStatus

- Kind: enum
- Specifies if DevOps Guru is enabled to create an Amazon Web Services Systems Manager OpsItem for each created insight.

| Value | Description |
|---|---|
| `ENABLED` |  |
| `DISABLED` |  |

### OrganizationResourceCollectionType

- Kind: enum

| Value | Description |
|---|---|
| `AWS_CLOUD_FORMATION` |  |
| `AWS_SERVICE` |  |
| `AWS_ACCOUNT` |  |
| `AWS_TAGS` |  |

### PerformanceInsightsMetricDimensionGroup

- Kind: structure
- A logical grouping of Performance Insights metrics for a related subject area. For example, the `db.sql` dimension group consists of the following dimensions: `db.sql.id`, `db.sql.db_id`, `db.sql.statement`, and `db.sql.tokenized_id`.<br>Note:<br>Each response element returns a maximum of 500 bytes. For larger elements, such as SQL statements, only the first 500 bytes are returned.<br>Amazon RDS Performance Insights enables you to monitor and explore different dimensions of database load based on data captured from a running DB instance. DB load is measured as average active sessions. Performance Insights provides the data to API consumers as a two-dimensional time-series dataset. The time dimension provides DB load data for each time point in the queried time range. Each time point decomposes overall load in relation to the requested dimensions, measured at that time point. Examples include SQL, Wait event, User, and Host.<br>- To learn more about Performance Insights and Amazon Aurora DB instances, go to the [Amazon Aurora User Guide](https://docs.aws.amazon.com/AmazonRDS/latest/AuroraUserGuide/USER_PerfInsights.html).<br>- To learn more about Performance Insights and Amazon RDS DB instances, go to the [Amazon RDS User Guide](https://docs.aws.amazon.com/AmazonRDS/latest/UserGuide/USER_PerfInsights.html).

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Group` | string | no |  | The name of the dimension group. Its valid values are:<br>- `db` - The name of the database to which the client is connected (only Aurora PostgreSQL, Amazon RDS PostgreSQL, Aurora MySQL, Amazon RDS MySQL, and MariaDB)<br>- `db.application` - The name of the application that is connected to the database (only Aurora PostgreSQL and RDS PostgreSQL)<br>- `db.host` - The host name of the connected client (all engines)<br>- `db.session_type` - The type of the current session (only Aurora PostgreSQL and RDS PostgreSQL)<br>- `db.sql` - The SQL that is currently executing (all engines)<br>- `db.sql_tokenized` - The SQL digest (all engines)<br>- `db.wait_event` - The event for which the database backend is waiting (all engines)<br>- `db.wait_event_type` - The type of event for which the database backend is waiting (all engines)<br>- `db.user` - The user logged in to the database (all engines) |
| `Dimensions` | list<string> | no |  | A list of specific dimensions from a dimension group. If this parameter is not present, then it signifies that all of the dimensions in the group were requested or are present in the response.<br>Valid values for elements in the `Dimensions` array are:<br>- `db.application.name` - The name of the application that is connected to the database (only Aurora PostgreSQL and RDS PostgreSQL)<br>- `db.host.id` - The host ID of the connected client (all engines)<br>- `db.host.name` - The host name of the connected client (all engines)<br>- `db.name` - The name of the database to which the client is connected (only Aurora PostgreSQL, Amazon RDS PostgreSQL, Aurora MySQL, Amazon RDS MySQL, and MariaDB)<br>- `db.session_type.name` - The type of the current session (only Aurora PostgreSQL and RDS PostgreSQL)<br>- `db.sql.id` - The SQL ID generated by Performance Insights (all engines)<br>- `db.sql.db_id` - The SQL ID generated by the database (all engines)<br>- `db.sql.statement` - The SQL text that is being executed (all engines)<br>- `db.sql.tokenized_id`<br>- `db.sql_tokenized.id` - The SQL digest ID generated by Performance Insights (all engines)<br>- `db.sql_tokenized.db_id` - SQL digest ID generated by the database (all engines)<br>- `db.sql_tokenized.statement` - The SQL digest text (all engines)<br>- `db.user.id` - The ID of the user logged in to the database (all engines)<br>- `db.user.name` - The name of the user logged in to the database (all engines)<br>- `db.wait_event.name` - The event for which the backend is waiting (all engines)<br>- `db.wait_event.type` - The type of event for which the backend is waiting (all engines)<br>- `db.wait_event_type.name` - The name of the event type for which the backend is waiting (all engines) |
| `Limit` | integer | no | range 1..10 | The maximum number of items to fetch for this dimension group. |

### PerformanceInsightsMetricQuery

- Kind: structure
- A single query to be processed. Use these parameters to query the Performance Insights `GetResourceMetrics` API to retrieve the metrics for an anomaly. For more information, see `[GetResourceMetrics](https://docs.aws.amazon.com/performance-insights/latest/APIReference/API_GetResourceMetrics.html)` in the Amazon RDS Performance Insights API Reference.<br>Amazon RDS Performance Insights enables you to monitor and explore different dimensions of database load based on data captured from a running DB instance. DB load is measured as average active sessions. Performance Insights provides the data to API consumers as a two-dimensional time-series dataset. The time dimension provides DB load data for each time point in the queried time range. Each time point decomposes overall load in relation to the requested dimensions, measured at that time point. Examples include SQL, Wait event, User, and Host.<br>- To learn more about Performance Insights and Amazon Aurora DB instances, go to the [Amazon Aurora User Guide](https://docs.aws.amazon.com/AmazonRDS/latest/AuroraUserGuide/USER_PerfInsights.html).<br>- To learn more about Performance Insights and Amazon RDS DB instances, go to the [Amazon RDS User Guide](https://docs.aws.amazon.com/AmazonRDS/latest/UserGuide/USER_PerfInsights.html).

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Metric` | string | no |  | The name of the meteric used used when querying an Performance Insights `GetResourceMetrics` API for anomaly metrics.<br>Valid values for `Metric` are:<br>- `db.load.avg` - a scaled representation of the number of active sessions for the database engine.<br>- `db.sampledload.avg` - the raw number of active sessions for the database engine.<br>If the number of active sessions is less than an internal Performance Insights threshold, `db.load.avg` and `db.sampledload.avg` are the same value. If the number of active sessions is greater than the internal threshold, Performance Insights samples the active sessions, with `db.load.avg` showing the scaled values, `db.sampledload.avg` showing the raw values, and `db.sampledload.avg` less than `db.load.avg`. For most use cases, you can query `db.load.avg` only. |
| `GroupBy` | [PerformanceInsightsMetricDimensionGroup](shapes-1.md#performanceinsightsmetricdimensiongroup) | no |  | The specification for how to aggregate the data points from a Performance Insights `GetResourceMetrics` API query. The Performance Insights query returns all of the dimensions within that group, unless you provide the names of specific dimensions within that group. You can also request that Performance Insights return a limited number of values for a dimension. |
| `Filter` | map<string, string> | no |  | One or more filters to apply to a Performance Insights `GetResourceMetrics` API query. Restrictions:<br>- Any number of filters by the same dimension, as specified in the `GroupBy` parameter.<br>- A single filter for any other dimension in this dimension group. |

### PerformanceInsightsMetricsDetail

- Kind: structure
- Details about Performance Insights metrics.<br>Amazon RDS Performance Insights enables you to monitor and explore different dimensions of database load based on data captured from a running DB instance. DB load is measured as average active sessions. Performance Insights provides the data to API consumers as a two-dimensional time-series dataset. The time dimension provides DB load data for each time point in the queried time range. Each time point decomposes overall load in relation to the requested dimensions, measured at that time point. Examples include SQL, Wait event, User, and Host.<br>- To learn more about Performance Insights and Amazon Aurora DB instances, go to the [Amazon Aurora User Guide](https://docs.aws.amazon.com/AmazonRDS/latest/AuroraUserGuide/USER_PerfInsights.html).<br>- To learn more about Performance Insights and Amazon RDS DB instances, go to the [Amazon RDS User Guide](https://docs.aws.amazon.com/AmazonRDS/latest/UserGuide/USER_PerfInsights.html).

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `MetricDisplayName` | string | no |  | The name used for a specific Performance Insights metric. |
| `Unit` | string | no |  | The unit of measure for a metric. For example, a session or a process. |
| `MetricQuery` | [PerformanceInsightsMetricQuery](shapes-1.md#performanceinsightsmetricquery) | no |  | A single query to be processed for the metric. For more information, see `[PerformanceInsightsMetricQuery](https://docs.aws.amazon.com/devops-guru/latest/APIReference/API_PerformanceInsightsMetricQuery.html)`. |
| `ReferenceData` | list<[PerformanceInsightsReferenceData](shapes-1.md#performanceinsightsreferencedata)> | no |  | For more information, see `[PerformanceInsightsReferenceData](https://docs.aws.amazon.com/devops-guru/latest/APIReference/API_PerformanceInsightsReferenceData.html)`. |
| `StatsAtAnomaly` | list<[PerformanceInsightsStat](shapes-1.md#performanceinsightsstat)> | no |  | The metric statistics during the anomalous period detected by DevOps Guru; |
| `StatsAtBaseline` | list<[PerformanceInsightsStat](shapes-1.md#performanceinsightsstat)> | no |  | Typical metric statistics that are not considered anomalous. When DevOps Guru analyzes metrics, it compares them to `StatsAtBaseline` to help determine if they are anomalous. |

### PerformanceInsightsReferenceComparisonValues

- Kind: structure
- Reference scalar values and other metrics that DevOps Guru displays on a graph in its console along with the actual metrics it analyzed. Compare these reference values to your actual metrics to help you understand anomalous behavior that DevOps Guru detected.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `ReferenceScalar` | [PerformanceInsightsReferenceScalar](shapes-1.md#performanceinsightsreferencescalar) | no |  | A scalar value DevOps Guru for a metric that DevOps Guru compares to actual metric values. This reference value is used to determine if an actual metric value should be considered anomalous. |
| `ReferenceMetric` | [PerformanceInsightsReferenceMetric](shapes-1.md#performanceinsightsreferencemetric) | no |  | A metric that DevOps Guru compares to actual metric values. This reference metric is used to determine if an actual metric should be considered anomalous. |

### PerformanceInsightsReferenceData

- Kind: structure
- Reference data used to evaluate Performance Insights to determine if its performance is anomalous or not.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Name` | string | no |  | The name of the reference data. |
| `ComparisonValues` | [PerformanceInsightsReferenceComparisonValues](shapes-1.md#performanceinsightsreferencecomparisonvalues) | no |  | The specific reference values used to evaluate the Performance Insights. For more information, see `[PerformanceInsightsReferenceComparisonValues](https://docs.aws.amazon.com/devops-guru/latest/APIReference/API_PerformanceInsightsReferenceComparisonValues.html)`. |

### PerformanceInsightsReferenceMetric

- Kind: structure
- Information about a reference metric used to evaluate Performance Insights.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `MetricQuery` | [PerformanceInsightsMetricQuery](shapes-1.md#performanceinsightsmetricquery) | no |  | A query to be processed on the metric. |

### PerformanceInsightsReferenceScalar

- Kind: structure
- A reference value to compare Performance Insights metrics against to determine if the metrics demonstrate anomalous behavior.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Value` | double | no |  | The reference value. |

### PerformanceInsightsStat

- Kind: structure
- A statistic in a Performance Insights collection.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Type` | string | no |  | The statistic type. |
| `Value` | double | no |  | The value of the statistic. |

### PredictionTimeRange

- Kind: structure
- The time range during which anomalous behavior in a proactive anomaly or an insight is expected to occur.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `StartTime` | timestamp | yes |  | The time range during which a metric limit is expected to be exceeded. This applies to proactive insights only. |
| `EndTime` | timestamp | no |  | The time when the behavior in a proactive insight is expected to end. |

### ProactiveAnomaly

- Kind: structure
- Information about an anomaly. This object is returned by `ListAnomalies`.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Id` | string | no | length 1..100; pattern `^[\w~.-]*$` | The ID of a proactive anomaly. |
| `Severity` | [AnomalySeverity](shapes-1.md#anomalyseverity) | no |  | The severity of the anomaly. The severity of anomalies that generate an insight determine that insight's severity. For more information, see [Understanding insight severities](https://docs.aws.amazon.com/devops-guru/latest/userguide/working-with-insights.html#understanding-insights-severities) in the Amazon DevOps Guru User Guide. |
| `Status` | [AnomalyStatus](shapes-1.md#anomalystatus) | no |  | The status of a proactive anomaly. |
| `UpdateTime` | timestamp | no |  | The time of the anomaly's most recent update. |
| `AnomalyTimeRange` | [AnomalyTimeRange](shapes-1.md#anomalytimerange) | no |  |  |
| `AnomalyReportedTimeRange` | [AnomalyReportedTimeRange](shapes-1.md#anomalyreportedtimerange) | no |  | An `AnomalyReportedTimeRange` object that specifies the time range between when the anomaly is opened and the time when it is closed. |
| `PredictionTimeRange` | [PredictionTimeRange](shapes-1.md#predictiontimerange) | no |  |  |
| `SourceDetails` | [AnomalySourceDetails](shapes-1.md#anomalysourcedetails) | no |  | Details about the source of the analyzed operational data that triggered the anomaly. The one supported source is Amazon CloudWatch metrics. |
| `AssociatedInsightId` | string | no | length 1..100; pattern `^[\w-]*$` | The ID of the insight that contains this anomaly. An insight is composed of related anomalies. |
| `ResourceCollection` | [ResourceCollection](shapes-1.md#resourcecollection) | no |  |  |
| `Limit` | double | no |  | A threshold that was exceeded by behavior in analyzed resources. Exceeding this threshold is related to the anomalous behavior that generated this anomaly. |
| `SourceMetadata` | [AnomalySourceMetadata](shapes-1.md#anomalysourcemetadata) | no |  | The metadata for the anomaly. |
| `AnomalyResources` | list<[AnomalyResource](shapes-1.md#anomalyresource)> | no |  | Information about a resource in which DevOps Guru detected anomalous behavior. |
| `Description` | string | no |  | A description of the proactive anomaly. |

### ProactiveAnomalySummary

- Kind: structure
- Details about a proactive anomaly. This object is returned by `DescribeAnomaly.`

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Id` | string | no | length 1..100; pattern `^[\w~.-]*$` | The ID of the anomaly. |
| `Severity` | [AnomalySeverity](shapes-1.md#anomalyseverity) | no |  | The severity of the anomaly. The severity of anomalies that generate an insight determine that insight's severity. For more information, see [Understanding insight severities](https://docs.aws.amazon.com/devops-guru/latest/userguide/working-with-insights.html#understanding-insights-severities) in the Amazon DevOps Guru User Guide. |
| `Status` | [AnomalyStatus](shapes-1.md#anomalystatus) | no |  | The status of the anomaly. |
| `UpdateTime` | timestamp | no |  | The time of the anomaly's most recent update. |
| `AnomalyTimeRange` | [AnomalyTimeRange](shapes-1.md#anomalytimerange) | no |  |  |
| `AnomalyReportedTimeRange` | [AnomalyReportedTimeRange](shapes-1.md#anomalyreportedtimerange) | no |  | An `AnomalyReportedTimeRange` object that specifies the time range between when the anomaly is opened and the time when it is closed. |
| `PredictionTimeRange` | [PredictionTimeRange](shapes-1.md#predictiontimerange) | no |  |  |
| `SourceDetails` | [AnomalySourceDetails](shapes-1.md#anomalysourcedetails) | no |  | Details about the source of the analyzed operational data that triggered the anomaly. The one supported source is Amazon CloudWatch metrics. |
| `AssociatedInsightId` | string | no | length 1..100; pattern `^[\w-]*$` | The ID of the insight that contains this anomaly. An insight is composed of related anomalies. |
| `ResourceCollection` | [ResourceCollection](shapes-1.md#resourcecollection) | no |  |  |
| `Limit` | double | no |  | A threshold that was exceeded by behavior in analyzed resources. Exceeding this threshold is related to the anomalous behavior that generated this anomaly. |
| `SourceMetadata` | [AnomalySourceMetadata](shapes-1.md#anomalysourcemetadata) | no |  | The metadata of the source which detects proactive anomalies. |
| `AnomalyResources` | list<[AnomalyResource](shapes-1.md#anomalyresource)> | no |  | Information about a resource in which DevOps Guru detected anomalous behavior. |
| `Description` | string | no |  | A description of the proactive anomaly. |

### ProactiveInsight

- Kind: structure
- Details about a proactive insight. This object is returned by `ListInsights`.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Id` | string | no | length 1..100; pattern `^[\w-]*$` | The ID of the proactive insight. |
| `Name` | string | no | length 1..530; pattern `^[\s\S]*$` | The name of the proactive insight. |
| `Severity` | [InsightSeverity](shapes-1.md#insightseverity) | no |  | The severity of the insight. For more information, see [Understanding insight severities](https://docs.aws.amazon.com/devops-guru/latest/userguide/working-with-insights.html#understanding-insights-severities) in the Amazon DevOps Guru User Guide. |
| `Status` | [InsightStatus](shapes-1.md#insightstatus) | no |  | The status of the proactive insight. |
| `InsightTimeRange` | [InsightTimeRange](shapes-1.md#insighttimerange) | no |  |  |
| `PredictionTimeRange` | [PredictionTimeRange](shapes-1.md#predictiontimerange) | no |  |  |
| `ResourceCollection` | [ResourceCollection](shapes-1.md#resourcecollection) | no |  |  |
| `SsmOpsItemId` | string | no | length 1..100; pattern `^.*$` | The ID of the Amazon Web Services System Manager OpsItem created for this insight. You must enable the creation of OpstItems insights before they are created for each insight. |
| `Description` | string | no |  | Describes the proactive insight. |

### ProactiveInsightSummary

- Kind: structure
- Details about a proactive insight. This object is returned by `DescribeInsight.`

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Id` | string | no | length 1..100; pattern `^[\w-]*$` | The ID of the proactive insight. |
| `Name` | string | no | length 1..530; pattern `^[\s\S]*$` | The name of the proactive insight. |
| `Severity` | [InsightSeverity](shapes-1.md#insightseverity) | no |  | The severity of the insight. For more information, see [Understanding insight severities](https://docs.aws.amazon.com/devops-guru/latest/userguide/working-with-insights.html#understanding-insights-severities) in the Amazon DevOps Guru User Guide. |
| `Status` | [InsightStatus](shapes-1.md#insightstatus) | no |  | The status of the proactive insight. |
| `InsightTimeRange` | [InsightTimeRange](shapes-1.md#insighttimerange) | no |  |  |
| `PredictionTimeRange` | [PredictionTimeRange](shapes-1.md#predictiontimerange) | no |  |  |
| `ResourceCollection` | [ResourceCollection](shapes-1.md#resourcecollection) | no |  |  |
| `ServiceCollection` | [ServiceCollection](shapes-1.md#servicecollection) | no |  | A collection of the names of Amazon Web Services services. |
| `AssociatedResourceArns` | list<string> | no |  | The Amazon Resource Names (ARNs) of the Amazon Web Services resources that generated this insight. |

### ProactiveOrganizationInsightSummary

- Kind: structure
- Details about a proactive insight. This object is returned by `DescribeInsight`.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Id` | string | no | length 1..100; pattern `^[\w-]*$` | The ID of the insight summary. |
| `AccountId` | string | no | length 12..12; pattern `^\d{12}$` | The ID of the Amazon Web Services account. |
| `OrganizationalUnitId` | string | no | length 0..68; pattern `^ou-[0-9a-z]{4,32}-[a-z0-9]{8,32}$` | The ID of the organizational unit. |
| `Name` | string | no | length 1..530; pattern `^[\s\S]*$` | The name of the insight summary. |
| `Severity` | [InsightSeverity](shapes-1.md#insightseverity) | no |  | An array of severity values used to search for insights. For more information, see [Understanding insight severities](https://docs.aws.amazon.com/devops-guru/latest/userguide/working-with-insights.html#understanding-insights-severities) in the Amazon DevOps Guru User Guide. |
| `Status` | [InsightStatus](shapes-1.md#insightstatus) | no |  | An array of status values used to search for insights. |
| `InsightTimeRange` | [InsightTimeRange](shapes-1.md#insighttimerange) | no |  |  |
| `PredictionTimeRange` | [PredictionTimeRange](shapes-1.md#predictiontimerange) | no |  |  |
| `ResourceCollection` | [ResourceCollection](shapes-1.md#resourcecollection) | no |  |  |
| `ServiceCollection` | [ServiceCollection](shapes-1.md#servicecollection) | no |  |  |

### ReactiveAnomaly

- Kind: structure
- Details about a reactive anomaly. This object is returned by `ListAnomalies`.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Id` | string | no | length 1..100; pattern `^[\w~.-]*$` | The ID of the reactive anomaly. |
| `Severity` | [AnomalySeverity](shapes-1.md#anomalyseverity) | no |  | The severity of the anomaly. The severity of anomalies that generate an insight determine that insight's severity. For more information, see [Understanding insight severities](https://docs.aws.amazon.com/devops-guru/latest/userguide/working-with-insights.html#understanding-insights-severities) in the Amazon DevOps Guru User Guide. |
| `Status` | [AnomalyStatus](shapes-1.md#anomalystatus) | no |  | The status of the anomaly. |
| `AnomalyTimeRange` | [AnomalyTimeRange](shapes-1.md#anomalytimerange) | no |  |  |
| `AnomalyReportedTimeRange` | [AnomalyReportedTimeRange](shapes-1.md#anomalyreportedtimerange) | no |  | An `AnomalyReportedTimeRange` object that specifies the time range between when the anomaly is opened and the time when it is closed. |
| `SourceDetails` | [AnomalySourceDetails](shapes-1.md#anomalysourcedetails) | no |  | Details about the source of the analyzed operational data that triggered the anomaly. The one supported source is Amazon CloudWatch metrics. |
| `AssociatedInsightId` | string | no | length 1..100; pattern `^[\w-]*$` | The ID of the insight that contains this anomaly. An insight is composed of related anomalies. |
| `ResourceCollection` | [ResourceCollection](shapes-1.md#resourcecollection) | no |  |  |
| `Type` | [AnomalyType](shapes-1.md#anomalytype) | no |  | The type of the reactive anomaly. It can be one of the following types.<br>- `CAUSAL` - the anomaly can cause a new insight.<br>- `CONTEXTUAL` - the anomaly contains additional information about an insight or its causal anomaly. |
| `Name` | string | no |  | The name of the reactive anomaly. |
| `Description` | string | no |  | A description of the reactive anomaly. |
| `CausalAnomalyId` | string | no | length 1..100; pattern `^[\w~.-]*$` | The ID of the causal anomaly that is associated with this reactive anomaly. The ID of a `CAUSAL` anomaly is always `NULL`. |
| `AnomalyResources` | list<[AnomalyResource](shapes-1.md#anomalyresource)> | no |  | The Amazon Web Services resources in which anomalous behavior was detected by DevOps Guru. |

### ReactiveAnomalySummary

- Kind: structure
- Details about a reactive anomaly. This object is returned by `DescribeAnomaly.`

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Id` | string | no | length 1..100; pattern `^[\w~.-]*$` | The ID of the reactive anomaly. |
| `Severity` | [AnomalySeverity](shapes-1.md#anomalyseverity) | no |  | The severity of the anomaly. The severity of anomalies that generate an insight determine that insight's severity. For more information, see [Understanding insight severities](https://docs.aws.amazon.com/devops-guru/latest/userguide/working-with-insights.html#understanding-insights-severities) in the Amazon DevOps Guru User Guide. |
| `Status` | [AnomalyStatus](shapes-1.md#anomalystatus) | no |  | The status of the reactive anomaly. |
| `AnomalyTimeRange` | [AnomalyTimeRange](shapes-1.md#anomalytimerange) | no |  |  |
| `AnomalyReportedTimeRange` | [AnomalyReportedTimeRange](shapes-1.md#anomalyreportedtimerange) | no |  | An `AnomalyReportedTimeRange` object that specifies the time range between when the anomaly is opened and the time when it is closed. |
| `SourceDetails` | [AnomalySourceDetails](shapes-1.md#anomalysourcedetails) | no |  | Details about the source of the analyzed operational data that triggered the anomaly. The one supported source is Amazon CloudWatch metrics. |
| `AssociatedInsightId` | string | no | length 1..100; pattern `^[\w-]*$` | The ID of the insight that contains this anomaly. An insight is composed of related anomalies. |
| `ResourceCollection` | [ResourceCollection](shapes-1.md#resourcecollection) | no |  |  |
| `Type` | [AnomalyType](shapes-1.md#anomalytype) | no |  | The type of the reactive anomaly. It can be one of the following types.<br>- `CAUSAL` - the anomaly can cause a new insight.<br>- `CONTEXTUAL` - the anomaly contains additional information about an insight or its causal anomaly. |
| `Name` | string | no |  | The name of the reactive anomaly. |
| `Description` | string | no |  | A description of the reactive anomaly. |
| `CausalAnomalyId` | string | no | length 1..100; pattern `^[\w~.-]*$` | The ID of the causal anomaly that is associated with this reactive anomaly. The ID of a `CAUSAL` anomaly is always `NULL`. |
| `AnomalyResources` | list<[AnomalyResource](shapes-1.md#anomalyresource)> | no |  | The Amazon Web Services resources in which anomalous behavior was detected by DevOps Guru. |

### ReactiveInsight

- Kind: structure
- Information about a reactive insight. This object is returned by `ListInsights`.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Id` | string | no | length 1..100; pattern `^[\w-]*$` | The ID of a reactive insight. |
| `Name` | string | no | length 1..530; pattern `^[\s\S]*$` | The name of a reactive insight. |
| `Severity` | [InsightSeverity](shapes-1.md#insightseverity) | no |  | The severity of the insight. For more information, see [Understanding insight severities](https://docs.aws.amazon.com/devops-guru/latest/userguide/working-with-insights.html#understanding-insights-severities) in the Amazon DevOps Guru User Guide. |
| `Status` | [InsightStatus](shapes-1.md#insightstatus) | no |  | The status of a reactive insight. |
| `InsightTimeRange` | [InsightTimeRange](shapes-1.md#insighttimerange) | no |  |  |
| `ResourceCollection` | [ResourceCollection](shapes-1.md#resourcecollection) | no |  |  |
| `SsmOpsItemId` | string | no | length 1..100; pattern `^.*$` | The ID of the Amazon Web Services System Manager OpsItem created for this insight. You must enable the creation of OpstItems insights before they are created for each insight. |
| `Description` | string | no |  | Describes the reactive insight. |

### ReactiveInsightSummary

- Kind: structure
- Information about a reactive insight. This object is returned by `DescribeInsight.`

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Id` | string | no | length 1..100; pattern `^[\w-]*$` | The ID of a reactive summary. |
| `Name` | string | no | length 1..530; pattern `^[\s\S]*$` | The name of a reactive insight. |
| `Severity` | [InsightSeverity](shapes-1.md#insightseverity) | no |  | The severity of the insight. For more information, see [Understanding insight severities](https://docs.aws.amazon.com/devops-guru/latest/userguide/working-with-insights.html#understanding-insights-severities) in the Amazon DevOps Guru User Guide. |
| `Status` | [InsightStatus](shapes-1.md#insightstatus) | no |  | The status of a reactive insight. |
| `InsightTimeRange` | [InsightTimeRange](shapes-1.md#insighttimerange) | no |  |  |
| `ResourceCollection` | [ResourceCollection](shapes-1.md#resourcecollection) | no |  |  |
| `ServiceCollection` | [ServiceCollection](shapes-1.md#servicecollection) | no |  | A collection of the names of Amazon Web Services services. |
| `AssociatedResourceArns` | list<string> | no |  | The Amazon Resource Names (ARNs) of the Amazon Web Services resources that generated this insight. |

### ReactiveOrganizationInsightSummary

- Kind: structure
- Information about a reactive insight. This object is returned by `DescribeInsight`.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Id` | string | no | length 1..100; pattern `^[\w-]*$` | The ID of the insight summary. |
| `AccountId` | string | no | length 12..12; pattern `^\d{12}$` | The ID of the Amazon Web Services account. |
| `OrganizationalUnitId` | string | no | length 0..68; pattern `^ou-[0-9a-z]{4,32}-[a-z0-9]{8,32}$` | The ID of the organizational unit. |
| `Name` | string | no | length 1..530; pattern `^[\s\S]*$` | The name of the insight summary. |
| `Severity` | [InsightSeverity](shapes-1.md#insightseverity) | no |  | An array of severity values used to search for insights. For more information, see [Understanding insight severities](https://docs.aws.amazon.com/devops-guru/latest/userguide/working-with-insights.html#understanding-insights-severities) in the Amazon DevOps Guru User Guide. |
| `Status` | [InsightStatus](shapes-1.md#insightstatus) | no |  | An array of status values used to search for insights. |
| `InsightTimeRange` | [InsightTimeRange](shapes-1.md#insighttimerange) | no |  |  |
| `ResourceCollection` | [ResourceCollection](shapes-1.md#resourcecollection) | no |  |  |
| `ServiceCollection` | [ServiceCollection](shapes-1.md#servicecollection) | no |  |  |

### Recommendation

- Kind: structure
- Recommendation information to help you remediate detected anomalous behavior that generated an insight.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Description` | string | no |  | A description of the problem. |
| `Link` | string | no |  | A hyperlink to information to help you address the problem. |
| `Name` | string | no |  | The name of the recommendation. |
| `Reason` | string | no |  | The reason DevOps Guru flagged the anomalous behavior as a problem. |
| `RelatedEvents` | list<[RecommendationRelatedEvent](shapes-1.md#recommendationrelatedevent)> | no |  | Events that are related to the problem. Use these events to learn more about what's happening and to help address the issue. |
| `RelatedAnomalies` | list<[RecommendationRelatedAnomaly](shapes-1.md#recommendationrelatedanomaly)> | no |  | Anomalies that are related to the problem. Use these Anomalies to learn more about what's happening and to help address the issue. |
| `Category` | string | no |  | The category type of the recommendation. |

### RecommendationRelatedAnomaly

- Kind: structure
- Information about an anomaly that is related to a recommendation.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Resources` | list<[RecommendationRelatedAnomalyResource](shapes-1.md#recommendationrelatedanomalyresource)> | no |  | An array of objects that represent resources in which DevOps Guru detected anomalous behavior. Each object contains the name and type of the resource. |
| `SourceDetails` | list<[RecommendationRelatedAnomalySourceDetail](shapes-1.md#recommendationrelatedanomalysourcedetail)> | no |  | Information about where the anomalous behavior related the recommendation was found. For example, details in Amazon CloudWatch metrics. |
| `AnomalyId` | string | no | length 1..100; pattern `^[\w~.-]*$` | The ID of an anomaly that generated the insight with this recommendation. |

### RecommendationRelatedAnomalyResource

- Kind: structure
- Information about a resource in which DevOps Guru detected anomalous behavior.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Name` | string | no |  | The name of the resource. |
| `Type` | string | no |  | The type of the resource. Resource types take the same form that is used by Amazon Web Services CloudFormation resource type identifiers, `service-provider::service-name::data-type-name`. For example, `AWS::RDS::DBCluster`. For more information, see [Amazon Web Services resource and property types reference](https://docs.aws.amazon.com/AWSCloudFormation/latest/UserGuide/aws-template-resource-type-ref.html) in the Amazon Web Services CloudFormation User Guide. |

### RecommendationRelatedAnomalySourceDetail

- Kind: structure
- Contains an array of `RecommendationRelatedCloudWatchMetricsSourceDetail` objects that contain the name and namespace of an Amazon CloudWatch metric.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `CloudWatchMetrics` | list<[RecommendationRelatedCloudWatchMetricsSourceDetail](shapes-1.md#recommendationrelatedcloudwatchmetricssourcedetail)> | no |  | An array of `CloudWatchMetricsDetail` objects that contains information about the analyzed metrics that displayed anomalous behavior. |

### RecommendationRelatedCloudWatchMetricsSourceDetail

- Kind: structure
- Information about an Amazon CloudWatch metric that is analyzed by DevOps Guru. It is one of many analyzed metrics that are used to generate insights.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `MetricName` | string | no |  | The name of the CloudWatch metric. |
| `Namespace` | string | no |  | The namespace of the CloudWatch metric. A namespace is a container for CloudWatch metrics. |

### RecommendationRelatedEvent

- Kind: structure
- Information about an event that is related to a recommendation.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Name` | string | no |  | The name of the event. This corresponds to the `Name` field in an `Event` object. |
| `Resources` | list<[RecommendationRelatedEventResource](shapes-1.md#recommendationrelatedeventresource)> | no |  | A `ResourceCollection` object that contains arrays of the names of Amazon Web Services CloudFormation stacks. You can specify up to 500 Amazon Web Services CloudFormation stacks. |

### RecommendationRelatedEventResource

- Kind: structure
- Information about an Amazon Web Services resource that emitted and event that is related to a recommendation in an insight.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Name` | string | no |  | The name of the resource that emitted the event. This corresponds to the `Name` field in an `EventResource` object. |
| `Type` | string | no |  | The type of the resource that emitted the event. This corresponds to the `Type` field in an `EventResource` object. |

### ResourceCollection

- Kind: structure
- A collection of Amazon Web Services resources supported by DevOps Guru. The two types of Amazon Web Services resource collections supported are Amazon Web Services CloudFormation stacks and Amazon Web Services resources that contain the same Amazon Web Services tag. DevOps Guru can be configured to analyze the Amazon Web Services resources that are defined in the stacks or that are tagged using the same tag key. You can specify up to 500 Amazon Web Services CloudFormation stacks.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `CloudFormation` | [CloudFormationCollection](shapes-1.md#cloudformationcollection) | no |  | An array of the names of Amazon Web Services CloudFormation stacks. The stacks define Amazon Web Services resources that DevOps Guru analyzes. You can specify up to 500 Amazon Web Services CloudFormation stacks. |
| `Tags` | list<[TagCollection](shapes-1.md#tagcollection)> | no |  | The Amazon Web Services tags that are used by resources in the resource collection.<br>Tags help you identify and organize your Amazon Web Services resources. Many Amazon Web Services services support tagging, so you can assign the same tag to resources from different services to indicate that the resources are related. For example, you can assign the same tag to an Amazon DynamoDB table resource that you assign to an Lambda function. For more information about using tags, see the [Tagging best practices](https://docs.aws.amazon.com/whitepapers/latest/tagging-best-practices/tagging-best-practices.html) whitepaper.<br>Each Amazon Web Services tag has two parts.<br>- A tag key (for example, `CostCenter`, `Environment`, `Project`, or `Secret`). Tag keys are case-sensitive.<br>- An optional field known as a tag value (for example, `111122223333`, `Production`, or a team name). Omitting the tag value is the same as using an empty string. Like tag keys, tag values are case-sensitive.<br>Together these are known as key-value pairs.<br>Important:<br>The string used for a key in a tag that you use to define your resource coverage must begin with the prefix `Devops-guru-`. The tag key might be `DevOps-Guru-deployment-application` or `devops-guru-rds-application`. When you create a key, the case of characters in the key can be whatever you choose. After you create a key, it is case-sensitive. For example, DevOps Guru works with a key named `devops-guru-rds` and a key named `DevOps-Guru-RDS`, and these act as two different keys. Possible key/value pairs in your application might be `Devops-Guru-production-application/RDS` or `Devops-Guru-production-application/containers`. |

### ResourceCollectionFilter

- Kind: structure
- Information about a filter used to specify which Amazon Web Services resources are analyzed for anomalous behavior by DevOps Guru.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `CloudFormation` | [CloudFormationCollectionFilter](shapes-1.md#cloudformationcollectionfilter) | no |  | Information about Amazon Web Services CloudFormation stacks. You can use up to 500 stacks to specify which Amazon Web Services resources in your account to analyze. For more information, see [Stacks](https://docs.aws.amazon.com/AWSCloudFormation/latest/UserGuide/stacks.html) in the Amazon Web Services CloudFormation User Guide. |
| `Tags` | list<[TagCollectionFilter](shapes-1.md#tagcollectionfilter)> | no |  | The Amazon Web Services tags used to filter the resources in the resource collection.<br>Tags help you identify and organize your Amazon Web Services resources. Many Amazon Web Services services support tagging, so you can assign the same tag to resources from different services to indicate that the resources are related. For example, you can assign the same tag to an Amazon DynamoDB table resource that you assign to an Lambda function. For more information about using tags, see the [Tagging best practices](https://docs.aws.amazon.com/whitepapers/latest/tagging-best-practices/tagging-best-practices.html) whitepaper.<br>Each Amazon Web Services tag has two parts.<br>- A tag key (for example, `CostCenter`, `Environment`, `Project`, or `Secret`). Tag keys are case-sensitive.<br>- An optional field known as a tag value (for example, `111122223333`, `Production`, or a team name). Omitting the tag value is the same as using an empty string. Like tag keys, tag values are case-sensitive.<br>Together these are known as key-value pairs.<br>Important:<br>The string used for a key in a tag that you use to define your resource coverage must begin with the prefix `Devops-guru-`. The tag key might be `DevOps-Guru-deployment-application` or `devops-guru-rds-application`. When you create a key, the case of characters in the key can be whatever you choose. After you create a key, it is case-sensitive. For example, DevOps Guru works with a key named `devops-guru-rds` and a key named `DevOps-Guru-RDS`, and these act as two different keys. Possible key/value pairs in your application might be `Devops-Guru-production-application/RDS` or `Devops-Guru-production-application/containers`. |

### ResourceCollectionType

- Kind: enum

| Value | Description |
|---|---|
| `AWS_CLOUD_FORMATION` |  |
| `AWS_SERVICE` |  |
| `AWS_TAGS` |  |

### ResourceNotFoundException

- Kind: structure (error, client, HTTP 404)
- A requested resource could not be found

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Message` | string | yes |  |  |
| `ResourceId` | string | yes |  | The ID of the Amazon Web Services resource that could not be found. |
| `ResourceType` | string | yes |  | The type of the Amazon Web Services resource that could not be found. |

### ResourcePermission

- Kind: enum

| Value | Description |
|---|---|
| `FULL_PERMISSION` |  |
| `MISSING_PERMISSION` |  |

### ResourceTypeFilter

- Kind: enum

| Value | Description |
|---|---|
| `LOG_GROUPS` |  |
| `CLOUDFRONT_DISTRIBUTION` |  |
| `DYNAMODB_TABLE` |  |
| `EC2_NAT_GATEWAY` |  |
| `ECS_CLUSTER` |  |
| `ECS_SERVICE` |  |
| `EKS_CLUSTER` |  |
| `ELASTIC_BEANSTALK_ENVIRONMENT` |  |
| `ELASTIC_LOAD_BALANCER_LOAD_BALANCER` |  |
| `ELASTIC_LOAD_BALANCING_V2_LOAD_BALANCER` |  |
| `ELASTIC_LOAD_BALANCING_V2_TARGET_GROUP` |  |
| `ELASTICACHE_CACHE_CLUSTER` |  |
| `ELASTICSEARCH_DOMAIN` |  |
| `KINESIS_STREAM` |  |
| `LAMBDA_FUNCTION` |  |
| `OPEN_SEARCH_SERVICE_DOMAIN` |  |
| `RDS_DB_INSTANCE` |  |
| `RDS_DB_CLUSTER` |  |
| `REDSHIFT_CLUSTER` |  |
| `ROUTE53_HOSTED_ZONE` |  |
| `ROUTE53_HEALTH_CHECK` |  |
| `S3_BUCKET` |  |
| `SAGEMAKER_ENDPOINT` |  |
| `SNS_TOPIC` |  |
| `SQS_QUEUE` |  |
| `STEP_FUNCTIONS_ACTIVITY` |  |
| `STEP_FUNCTIONS_STATE_MACHINE` |  |

### SearchInsightsFilters

- Kind: structure
- Specifies values used to filter responses when searching for insights. You can use a `ResourceCollection`, `ServiceCollection`, array of severities, and an array of status values. Each filter type contains one or more values to search for. If you specify multiple filter types, the filter types are joined with an `AND`, and the request returns only results that match all of the specified filters.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Severities` | list<[InsightSeverity](shapes-1.md#insightseverity)> | no | length 0..3 | An array of severity values used to search for insights. |
| `Statuses` | list<[InsightStatus](shapes-1.md#insightstatus)> | no | length 0..2 | An array of status values used to search for insights. |
| `ResourceCollection` | [ResourceCollection](shapes-1.md#resourcecollection) | no |  |  |
| `ServiceCollection` | [ServiceCollection](shapes-1.md#servicecollection) | no |  | A collection of the names of Amazon Web Services services. |

### SearchOrganizationInsightsFilters

- Kind: structure
- Filters you can use to specify which events are returned when `ListEvents` is called.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Severities` | list<[InsightSeverity](shapes-1.md#insightseverity)> | no | length 0..3 | An array of severity values used to search for insights. |
| `Statuses` | list<[InsightStatus](shapes-1.md#insightstatus)> | no | length 0..2 | An array of status values used to search for insights. |
| `ResourceCollection` | [ResourceCollection](shapes-1.md#resourcecollection) | no |  |  |
| `ServiceCollection` | [ServiceCollection](shapes-1.md#servicecollection) | no |  |  |

### ServerSideEncryptionType

- Kind: enum

| Value | Description |
|---|---|
| `CUSTOMER_MANAGED_KEY` |  |
| `AWS_OWNED_KMS_KEY` |  |

### ServiceCollection

- Kind: structure
- A collection of the names of Amazon Web Services services.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `ServiceNames` | list<[ServiceName](shapes-1.md#servicename)> | no |  | An array of strings that each specifies the name of an Amazon Web Services service. |

### ServiceHealth

- Kind: structure
- Represents the health of an Amazon Web Services service.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `ServiceName` | [ServiceName](shapes-1.md#servicename) | no |  | The name of the Amazon Web Services service. |
| `Insight` | [ServiceInsightHealth](shapes-1.md#serviceinsighthealth) | no |  | Represents the health of an Amazon Web Services service. This is a `ServiceInsightHealth` that contains the number of open proactive and reactive insights for this service. |
| `AnalyzedResourceCount` | long | no |  | Number of resources that DevOps Guru is monitoring in an analyzed Amazon Web Services service. |

### ServiceInsightHealth

- Kind: structure
- Contains the number of open proactive and reactive insights in an analyzed Amazon Web Services service.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `OpenProactiveInsights` | integer | no | model default `0` | The number of open proactive insights in the Amazon Web Services service |
| `OpenReactiveInsights` | integer | no | model default `0` | The number of open reactive insights in the Amazon Web Services service |

### ServiceIntegrationConfig

- Kind: structure
- Information about the integration of DevOps Guru with another Amazon Web Services service, such as Amazon Web Services Systems Manager.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `OpsCenter` | [OpsCenterIntegration](shapes-1.md#opscenterintegration) | no |  | Information about whether DevOps Guru is configured to create an OpsItem in Amazon Web Services Systems Manager OpsCenter for each created insight. |
| `LogsAnomalyDetection` | [LogsAnomalyDetectionIntegration](shapes-1.md#logsanomalydetectionintegration) | no |  | Information about whether DevOps Guru is configured to perform log anomaly detection on Amazon CloudWatch log groups. |
| `KMSServerSideEncryption` | [KMSServerSideEncryptionIntegration](shapes-1.md#kmsserversideencryptionintegration) | no |  | Information about whether DevOps Guru is configured to encrypt server-side data using KMS. |

### ServiceName

- Kind: enum

| Value | Description |
|---|---|
| `API_GATEWAY` |  |
| `APPLICATION_ELB` |  |
| `AUTO_SCALING_GROUP` |  |
| `CLOUD_FRONT` |  |
| `DYNAMO_DB` |  |
| `EC2` |  |
| `ECS` |  |
| `EKS` |  |
| `ELASTIC_BEANSTALK` |  |
| `ELASTI_CACHE` |  |
| `ELB` |  |
| `ES` |  |
| `KINESIS` |  |
| `LAMBDA` |  |
| `NAT_GATEWAY` |  |
| `NETWORK_ELB` |  |
| `RDS` |  |
| `REDSHIFT` |  |
| `ROUTE_53` |  |
| `S3` |  |
| `SAGE_MAKER` |  |
| `SNS` |  |
| `SQS` |  |
| `STEP_FUNCTIONS` |  |
| `SWF` |  |

### ServiceQuotaExceededException

- Kind: structure (error, client, HTTP 402)
- The request contains a value that exceeds a maximum quota.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Message` | string | no |  |  |

### ServiceResourceCost

- Kind: structure
- An object that contains information about the estimated monthly cost to analyze an Amazon Web Services resource. For more information, see [Estimate your Amazon DevOps Guru costs](https://docs.aws.amazon.com/devops-guru/latest/userguide/cost-estimate.html) and [Amazon DevOps Guru pricing](http://aws.amazon.com/devops-guru/pricing/).

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Type` | string | no | length 1..256; pattern `^[a-zA-Z]+[a-zA-Z0-9-_:]*$` | The type of the Amazon Web Services resource. |
| `State` | [CostEstimationServiceResourceState](shapes-1.md#costestimationserviceresourcestate) | no |  | The state of the resource. The resource is `ACTIVE` if it produces metrics, events, or logs within an hour, otherwise it is `INACTIVE`. You pay for the number of active Amazon Web Services resource hours analyzed for each resource. Inactive resources are not charged. |
| `Count` | integer | no | model default `0` | The number of active resources analyzed for this service to create a monthly cost estimate. |
| `UnitCost` | double | no | model default `0` | The price per hour to analyze the resources in the service. For more information, see [Estimate your Amazon DevOps Guru costs](https://docs.aws.amazon.com/devops-guru/latest/userguide/cost-estimate.html) and [Amazon DevOps Guru pricing](http://aws.amazon.com/devops-guru/pricing/). |
| `Cost` | double | no | model default `0` | The total estimated monthly cost to analyze the active resources for this resource. |

### SnsChannelConfig

- Kind: structure
- Contains the Amazon Resource Name (ARN) of an Amazon Simple Notification Service topic.<br>If you use an Amazon SNS topic in another account, you must attach a policy to it that grants DevOps Guru permission to send it notifications. DevOps Guru adds the required policy on your behalf to send notifications using Amazon SNS in your account. DevOps Guru only supports standard SNS topics. For more information, see [Permissions for Amazon SNS topics](https://docs.aws.amazon.com/devops-guru/latest/userguide/sns-required-permissions.html).<br>If you use an Amazon SNS topic that is encrypted by an Amazon Web Services Key Management Service customer-managed key (CMK), then you must add permissions to the CMK. For more information, see [Permissions for Amazon Web Services KMS–encrypted Amazon SNS topics](https://docs.aws.amazon.com/devops-guru/latest/userguide/sns-kms-permissions.html).

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `TopicArn` | string | no | length 36..1024; pattern `^arn:aws[a-z0-9-]*:sns:[a-z0-9-]+:\d{12}:[^:]+$` | The Amazon Resource Name (ARN) of an Amazon Simple Notification Service topic. |

### StartTimeRange

- Kind: structure
- A time range used to specify when the behavior of an insight or anomaly started.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `FromTime` | timestamp | no |  | The start time of the time range. |
| `ToTime` | timestamp | no |  | The end time of the time range. |

### TagCollection

- Kind: structure
- A collection of Amazon Web Services tags.<br>Tags help you identify and organize your Amazon Web Services resources. Many Amazon Web Services services support tagging, so you can assign the same tag to resources from different services to indicate that the resources are related. For example, you can assign the same tag to an Amazon DynamoDB table resource that you assign to an Lambda function. For more information about using tags, see the [Tagging best practices](https://docs.aws.amazon.com/whitepapers/latest/tagging-best-practices/tagging-best-practices.html) whitepaper.<br>Each Amazon Web Services tag has two parts.<br>- A tag key (for example, `CostCenter`, `Environment`, `Project`, or `Secret`). Tag keys are case-sensitive.<br>- An optional field known as a tag value (for example, `111122223333`, `Production`, or a team name). Omitting the tag value is the same as using an empty string. Like tag keys, tag values are case-sensitive.<br>Together these are known as key-value pairs.<br>Important:<br>The string used for a key in a tag that you use to define your resource coverage must begin with the prefix `Devops-guru-`. The tag key might be `DevOps-Guru-deployment-application` or `devops-guru-rds-application`. When you create a key, the case of characters in the key can be whatever you choose. After you create a key, it is case-sensitive. For example, DevOps Guru works with a key named `devops-guru-rds` and a key named `DevOps-Guru-RDS`, and these act as two different keys. Possible key/value pairs in your application might be `Devops-Guru-production-application/RDS` or `Devops-Guru-production-application/containers`.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `AppBoundaryKey` | string | yes | length 1..128; pattern `^([\p{L}\p{Z}\p{N}_.:/=+\-@]*)$` | An Amazon Web Services tag key that is used to identify the Amazon Web Services resources that DevOps Guru analyzes. All Amazon Web Services resources in your account and Region tagged with this key make up your DevOps Guru application and analysis boundary.<br>Important:<br>The string used for a key in a tag that you use to define your resource coverage must begin with the prefix `Devops-guru-`. The tag key might be `DevOps-Guru-deployment-application` or `devops-guru-rds-application`. When you create a key, the case of characters in the key can be whatever you choose. After you create a key, it is case-sensitive. For example, DevOps Guru works with a key named `devops-guru-rds` and a key named `DevOps-Guru-RDS`, and these act as two different keys. Possible key/value pairs in your application might be `Devops-Guru-production-application/RDS` or `Devops-Guru-production-application/containers`. |
| `TagValues` | list<string> | yes |  | The values in an Amazon Web Services tag collection.<br>The tag's value is an optional field used to associate a string with the tag key (for example, `111122223333`, `Production`, or a team name). The key and value are the tag's key pair. Omitting the tag value is the same as using an empty string. Like tag keys, tag values are case-sensitive. You can specify a maximum of 256 characters for a tag value. |

### TagCollectionFilter

- Kind: structure
- A collection of Amazon Web Services tags used to filter insights. This is used to return insights generated from only resources that contain the tags in the tag collection.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `AppBoundaryKey` | string | yes | length 1..128; pattern `^([\p{L}\p{Z}\p{N}_.:/=+\-@]*)$` | An Amazon Web Services tag key that is used to identify the Amazon Web Services resources that DevOps Guru analyzes. All Amazon Web Services resources in your account and Region tagged with this key make up your DevOps Guru application and analysis boundary.<br>Important:<br>The string used for a key in a tag that you use to define your resource coverage must begin with the prefix `Devops-guru-`. The tag key might be `DevOps-Guru-deployment-application` or `devops-guru-rds-application`. When you create a key, the case of characters in the key can be whatever you choose. After you create a key, it is case-sensitive. For example, DevOps Guru works with a key named `devops-guru-rds` and a key named `DevOps-Guru-RDS`, and these act as two different keys. Possible key/value pairs in your application might be `Devops-Guru-production-application/RDS` or `Devops-Guru-production-application/containers`. |
| `TagValues` | list<string> | yes |  | The values in an Amazon Web Services tag collection.<br>The tag's value is an optional field used to associate a string with the tag key (for example, `111122223333`, `Production`, or a team name). The key and value are the tag's key pair. Omitting the tag value is the same as using an empty string. Like tag keys, tag values are case-sensitive. You can specify a maximum of 256 characters for a tag value. |

### TagCostEstimationResourceCollectionFilter

- Kind: structure
- Information about a collection of Amazon Web Services resources that are identified by an Amazon Web Services tag. This collection of resources is used to create a monthly cost estimate for DevOps Guru to analyze Amazon Web Services resources. The maximum number of tags you can specify for a cost estimate is one. The estimate created is for the cost to analyze the Amazon Web Services resources defined by the tag. For more information, see [Stacks](https://docs.aws.amazon.com/AWSCloudFormation/latest/UserGuide/stacks.html) in the Amazon Web Services CloudFormation User Guide.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `AppBoundaryKey` | string | yes | length 1..128; pattern `^([\p{L}\p{Z}\p{N}_.:/=+\-@]*)$` | An Amazon Web Services tag key that is used to identify the Amazon Web Services resources that DevOps Guru analyzes. All Amazon Web Services resources in your account and Region tagged with this key make up your DevOps Guru application and analysis boundary.<br>Important:<br>The string used for a key in a tag that you use to define your resource coverage must begin with the prefix `Devops-guru-`. The tag key might be `DevOps-Guru-deployment-application` or `devops-guru-rds-application`. When you create a key, the case of characters in the key can be whatever you choose. After you create a key, it is case-sensitive. For example, DevOps Guru works with a key named `devops-guru-rds` and a key named `DevOps-Guru-RDS`, and these act as two different keys. Possible key/value pairs in your application might be `Devops-Guru-production-application/RDS` or `Devops-Guru-production-application/containers`. |
| `TagValues` | list<string> | yes | length 1..1 | The values in an Amazon Web Services tag collection.<br>The tag's value is an optional field used to associate a string with the tag key (for example, `111122223333`, `Production`, or a team name). The key and value are the tag's key pair. Omitting the tag value is the same as using an empty string. Like tag keys, tag values are case-sensitive. You can specify a maximum of 256 characters for a tag value. |

### TagHealth

- Kind: structure
- Information about the health of Amazon Web Services resources in your account that are specified by an Amazon Web Services tag key.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `AppBoundaryKey` | string | no | length 1..128; pattern `^([\p{L}\p{Z}\p{N}_.:/=+\-@]*)$` | An Amazon Web Services tag key that is used to identify the Amazon Web Services resources that DevOps Guru analyzes. All Amazon Web Services resources in your account and Region tagged with this key make up your DevOps Guru application and analysis boundary.<br>Important:<br>The string used for a key in a tag that you use to define your resource coverage must begin with the prefix `Devops-guru-`. The tag key might be `DevOps-Guru-deployment-application` or `devops-guru-rds-application`. When you create a key, the case of characters in the key can be whatever you choose. After you create a key, it is case-sensitive. For example, DevOps Guru works with a key named `devops-guru-rds` and a key named `DevOps-Guru-RDS`, and these act as two different keys. Possible key/value pairs in your application might be `Devops-Guru-production-application/RDS` or `Devops-Guru-production-application/containers`. |
| `TagValue` | string | no | length 0..256; pattern `^([\p{L}\p{Z}\p{N}_.:/=+\-@]*\|\*)$` | The value in an Amazon Web Services tag.<br>The tag's value is an optional field used to associate a string with the tag key (for example, `111122223333`, `Production`, or a team name). The key and value are the tag's key pair. Omitting the tag value is the same as using an empty string. Like tag keys, tag values are case-sensitive. You can specify a maximum of 256 characters for a tag value. |
| `Insight` | [InsightHealth](shapes-1.md#insighthealth) | no |  | Information about the health of the Amazon Web Services resources in your account that are specified by an Amazon Web Services tag, including the number of open proactive, open reactive insights, and the Mean Time to Recover (MTTR) of closed insights. |
| `AnalyzedResourceCount` | long | no |  | Number of resources that DevOps Guru is monitoring in your account that are specified by an Amazon Web Services tag. |

### ThrottlingException

- Kind: structure (error, client, HTTP 429)
- The request was denied due to a request throttling.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Message` | string | yes |  |  |
| `QuotaCode` | string | no |  | The code of the quota that was exceeded, causing the throttling exception. |
| `ServiceCode` | string | no |  | The code of the service that caused the throttling exception. |
| `RetryAfterSeconds` | integer | no | model default `0` | The number of seconds after which the action that caused the throttling exception can be retried. |

### TimestampMetricValuePair

- Kind: structure
- A pair that contains metric values at the respective timestamp.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Timestamp` | timestamp | no |  | A `Timestamp` that specifies the time the event occurred. |
| `MetricValue` | double | no |  | Value of the anomalous metric data point at respective Timestamp. |

### UpdateCloudFormationCollectionFilter

- Kind: structure
- Contains the names of Amazon Web Services CloudFormation stacks used to update a collection of stacks. You can specify up to 500 Amazon Web Services CloudFormation stacks.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `StackNames` | list<string> | no | length 0..100 | An array of the names of the Amazon Web Services CloudFormation stacks to update. You can specify up to 500 Amazon Web Services CloudFormation stacks. |

### UpdateResourceCollectionAction

- Kind: enum

| Value | Description |
|---|---|
| `ADD` |  |
| `REMOVE` |  |

### UpdateResourceCollectionFilter

- Kind: structure
- Contains information used to update a collection of Amazon Web Services resources.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `CloudFormation` | [UpdateCloudFormationCollectionFilter](shapes-1.md#updatecloudformationcollectionfilter) | no |  | A collection of Amazon Web Services CloudFormation stacks. You can specify up to 500 Amazon Web Services CloudFormation stacks. |
| `Tags` | list<[UpdateTagCollectionFilter](shapes-1.md#updatetagcollectionfilter)> | no |  | The updated Amazon Web Services tags used to filter the resources in the resource collection.<br>Tags help you identify and organize your Amazon Web Services resources. Many Amazon Web Services services support tagging, so you can assign the same tag to resources from different services to indicate that the resources are related. For example, you can assign the same tag to an Amazon DynamoDB table resource that you assign to an Lambda function. For more information about using tags, see the [Tagging best practices](https://docs.aws.amazon.com/whitepapers/latest/tagging-best-practices/tagging-best-practices.html) whitepaper.<br>Each Amazon Web Services tag has two parts.<br>- A tag key (for example, `CostCenter`, `Environment`, `Project`, or `Secret`). Tag keys are case-sensitive.<br>- An optional field known as a tag value (for example, `111122223333`, `Production`, or a team name). Omitting the tag value is the same as using an empty string. Like tag keys, tag values are case-sensitive.<br>Together these are known as key-value pairs.<br>Important:<br>The string used for a key in a tag that you use to define your resource coverage must begin with the prefix `Devops-guru-`. The tag key might be `DevOps-Guru-deployment-application` or `devops-guru-rds-application`. When you create a key, the case of characters in the key can be whatever you choose. After you create a key, it is case-sensitive. For example, DevOps Guru works with a key named `devops-guru-rds` and a key named `DevOps-Guru-RDS`, and these act as two different keys. Possible key/value pairs in your application might be `Devops-Guru-production-application/RDS` or `Devops-Guru-production-application/containers`. |

### UpdateServiceIntegrationConfig

- Kind: structure
- Information about updating the integration status of an Amazon Web Services service, such as Amazon Web Services Systems Manager, with DevOps Guru.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `OpsCenter` | [OpsCenterIntegrationConfig](shapes-1.md#opscenterintegrationconfig) | no |  |  |
| `LogsAnomalyDetection` | [LogsAnomalyDetectionIntegrationConfig](shapes-1.md#logsanomalydetectionintegrationconfig) | no |  | Information about whether DevOps Guru is configured to perform log anomaly detection on Amazon CloudWatch log groups. |
| `KMSServerSideEncryption` | [KMSServerSideEncryptionIntegrationConfig](shapes-1.md#kmsserversideencryptionintegrationconfig) | no |  | Information about whether DevOps Guru is configured to encrypt server-side data using KMS. |

### UpdateTagCollectionFilter

- Kind: structure
- A new collection of Amazon Web Services resources that are defined by an Amazon Web Services tag or tag key/value pair.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `AppBoundaryKey` | string | yes | length 1..128; pattern `^([\p{L}\p{Z}\p{N}_.:/=+\-@]*)$` | An Amazon Web Services tag key that is used to identify the Amazon Web Services resources that DevOps Guru analyzes. All Amazon Web Services resources in your account and Region tagged with this key make up your DevOps Guru application and analysis boundary.<br>Important:<br>The string used for a key in a tag that you use to define your resource coverage must begin with the prefix `Devops-guru-`. The tag key might be `DevOps-Guru-deployment-application` or `devops-guru-rds-application`. When you create a key, the case of characters in the key can be whatever you choose. After you create a key, it is case-sensitive. For example, DevOps Guru works with a key named `devops-guru-rds` and a key named `DevOps-Guru-RDS`, and these act as two different keys. Possible key/value pairs in your application might be `Devops-Guru-production-application/RDS` or `Devops-Guru-production-application/containers`. |
| `TagValues` | list<string> | yes | length 0..100 | The values in an Amazon Web Services tag collection.<br>The tag's value is an optional field used to associate a string with the tag key (for example, `111122223333`, `Production`, or a team name). The key and value are the tag's key pair. Omitting the tag value is the same as using an empty string. Like tag keys, tag values are case-sensitive. You can specify a maximum of 256 characters for a tag value. |

### ValidationExceptionField

- Kind: structure
- The field associated with the validation exception.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Name` | string | yes |  | The name of the field. |
| `Message` | string | yes |  | The message associated with the validation exception with information to help determine its cause. |

### ValidationExceptionReason

- Kind: enum

| Value | Description |
|---|---|
| `UNKNOWN_OPERATION` |  |
| `CANNOT_PARSE` |  |
| `FIELD_VALIDATION_FAILED` |  |
| `OTHER` |  |
| `INVALID_PARAMETER_COMBINATION` |  |
| `PARAMETER_INCONSISTENT_WITH_SERVICE_STATE` |  |

## Notes

- Source: https://github.com/aws/api-models-aws/blob/5f67801665323ce243c208079783ed895324e99a/models/devops-guru/service/2020-12-01/devops-guru-2020-12-01.json (api-models-aws commit `5f67801665323ce243c208079783ed895324e99a`, 2026-11-30).

## Related

- [README](README.md)
