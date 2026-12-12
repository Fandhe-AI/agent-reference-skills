---
source: https://github.com/aws/api-models-aws/blob/5f67801665323ce243c208079783ed895324e99a/models/application-auto-scaling/service/2016-02-06/application-auto-scaling-2016-02-06.json
---

# Application Auto Scaling data types (application-auto-scaling)

## Signature / Usage

Structures, unions, enums and errors referenced by the operations of `application-auto-scaling`.

Snippet taken from https://github.com/aws/api-models-aws/blob/5f67801665323ce243c208079783ed895324e99a/models/application-auto-scaling/service/2016-02-06/application-auto-scaling-2016-02-06.json#L2861-L2875 (shape `PredictiveScalingCustomizedMetricSpecification`, lines 2861-2875 of the model file, verbatim):

```json
    "com.amazonaws.applicationautoscaling#PredictiveScalingCustomizedMetricSpecification": {
      "type": "structure",
      "members": {
        "MetricDataQueries": {
          "target": "com.amazonaws.applicationautoscaling#PredictiveScalingMetricDataQueries",
          "traits": {
            "smithy.api#documentation": "<p>\n         One or more metric data queries to provide data points for a metric specification.\n      </p>",
            "smithy.api#required": {}
          }
        }
      },
      "traits": {
        "smithy.api#documentation": "<p>\n         Represents a CloudWatch metric of your choosing for a predictive scaling policy.\n      </p>"
      }
    },
```

## Options / Props

### AdjustmentType

- Kind: enum

| Value | Description |
|---|---|
| `ChangeInCapacity` |  |
| `PercentChangeInCapacity` |  |
| `ExactCapacity` |  |

### Alarm

- Kind: structure
- Represents a CloudWatch alarm associated with a scaling policy.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `AlarmName` | string | yes | pattern `^[\u0020-\uD7FF\uE000-\uFFFD\uD800\uDC00-\uDBFF\uDFFF\r\n\t]*$` | The name of the alarm. |
| `AlarmARN` | string | yes | pattern `^[\u0020-\uD7FF\uE000-\uFFFD\uD800\uDC00-\uDBFF\uDFFF\r\n\t]*$` | The Amazon Resource Name (ARN) of the alarm. |

### CapacityForecast

- Kind: structure
- A `GetPredictiveScalingForecast` call returns the capacity forecast for a predictive scaling policy. This structure includes the data points for that capacity forecast, along with the timestamps of those data points.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Timestamps` | list<timestamp> | yes |  | The timestamps for the data points, in UTC format. |
| `Values` | list<double> | yes |  | The values of the data points. |

### ConcurrentUpdateException

- Kind: structure (error, server, HTTP 500)
- Concurrent updates caused an exception, for example, if you request an update to an Application Auto Scaling resource that already has a pending update.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Message` | string | no |  |  |

### CustomizedMetricSpecification

- Kind: structure
- Represents a CloudWatch metric of your choosing for a target tracking scaling policy to use with Application Auto Scaling.<br>For information about the available metrics for a service, see [Amazon Web Services services that publish CloudWatch metrics](https://docs.aws.amazon.com/AmazonCloudWatch/latest/monitoring/aws-services-cloudwatch-metrics.html) in the Amazon CloudWatch User Guide.<br>To create your customized metric specification:<br>- Add values for each required parameter from CloudWatch. You can use an existing metric, or a new metric that you create. To use your own metric, you must first publish the metric to CloudWatch. For more information, see [Publish custom metrics](https://docs.aws.amazon.com/AmazonCloudWatch/latest/monitoring/publishingMetrics.html) in the Amazon CloudWatch User Guide.<br>- Choose a metric that changes proportionally with capacity. The value of the metric should increase or decrease in inverse proportion to the number of capacity units. That is, the value of the metric should decrease when capacity increases, and increase when capacity decreases.<br>For more information about the CloudWatch terminology below, see [Amazon CloudWatch concepts](https://docs.aws.amazon.com/AmazonCloudWatch/latest/monitoring/cloudwatch_concepts.html) in the Amazon CloudWatch User Guide.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `MetricName` | string | no |  | The name of the metric. To get the exact metric name, namespace, and dimensions, inspect the [Metric](https://docs.aws.amazon.com/AmazonCloudWatch/latest/APIReference/API_Metric.html) object that's returned by a call to [ListMetrics](https://docs.aws.amazon.com/AmazonCloudWatch/latest/APIReference/API_ListMetrics.html). |
| `Namespace` | string | no |  | The namespace of the metric. |
| `Dimensions` | list<[MetricDimension](shapes-1.md#metricdimension)> | no |  | The dimensions of the metric.<br>Conditional: If you published your metric with dimensions, you must specify the same dimensions in your scaling policy. |
| `Statistic` | [MetricStatistic](shapes-1.md#metricstatistic) | no |  | The statistic of the metric. |
| `Unit` | string | no |  | The unit of the metric. For a complete list of the units that CloudWatch supports, see the [MetricDatum](https://docs.aws.amazon.com/AmazonCloudWatch/latest/APIReference/API_MetricDatum.html) data type in the Amazon CloudWatch API Reference. |
| `Metrics` | list<[TargetTrackingMetricDataQuery](shapes-1.md#targettrackingmetricdataquery)> | no |  | The metrics to include in the target tracking scaling policy, as a metric data query. This can include both raw metric and metric math expressions. |

### FailedResourceAccessException

- Kind: structure (error, client, HTTP 400)
- Failed access to resources caused an exception. This exception is thrown when Application Auto Scaling is unable to retrieve the alarms associated with a scaling policy due to a client error, for example, if the role ARN specified for a scalable target does not have permission to call the CloudWatch [DescribeAlarms](https://docs.aws.amazon.com/AmazonCloudWatch/latest/APIReference/API_DescribeAlarms.html) on your behalf.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Message` | string | no |  |  |

### InternalServiceException

- Kind: structure (error, server, HTTP 500)
- The service encountered an internal error.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Message` | string | no |  |  |

### InvalidNextTokenException

- Kind: structure (error, client, HTTP 400)
- The next token supplied was invalid.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Message` | string | no |  |  |

### LimitExceededException

- Kind: structure (error, client, HTTP 400)
- A per-account resource limit is exceeded. For more information, see [Application Auto Scaling service quotas](https://docs.aws.amazon.com/autoscaling/application/userguide/application-auto-scaling-limits.html).

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Message` | string | no |  |  |

### LoadForecast

- Kind: structure
- A `GetPredictiveScalingForecast` call returns the load forecast for a predictive scaling policy. This structure includes the data points for that load forecast, along with the timestamps of those data points and the metric specification.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Timestamps` | list<timestamp> | yes |  | The timestamps for the data points, in UTC format. |
| `Values` | list<double> | yes |  | The values of the data points. |
| `MetricSpecification` | [PredictiveScalingMetricSpecification](shapes-1.md#predictivescalingmetricspecification) | yes |  | The metric specification for the load forecast. |

### MetricAggregationType

- Kind: enum

| Value | Description |
|---|---|
| `Average` |  |
| `Minimum` |  |
| `Maximum` |  |

### MetricDimension

- Kind: structure
- Describes the dimension names and values associated with a metric.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Name` | string | yes |  | The name of the dimension. |
| `Value` | string | yes |  | The value of the dimension. |

### MetricStatistic

- Kind: enum

| Value | Description |
|---|---|
| `Average` |  |
| `Minimum` |  |
| `Maximum` |  |
| `SampleCount` |  |
| `Sum` |  |

### MetricType

- Kind: enum

| Value | Description |
|---|---|
| `DynamoDBReadCapacityUtilization` |  |
| `DynamoDBWriteCapacityUtilization` |  |
| `ALBRequestCountPerTarget` |  |
| `RDSReaderAverageCPUUtilization` |  |
| `RDSReaderAverageDatabaseConnections` |  |
| `EC2SpotFleetRequestAverageCPUUtilization` |  |
| `EC2SpotFleetRequestAverageNetworkIn` |  |
| `EC2SpotFleetRequestAverageNetworkOut` |  |
| `SageMakerVariantInvocationsPerInstance` |  |
| `ECSServiceAverageCPUUtilization` |  |
| `ECSServiceAverageMemoryUtilization` |  |
| `AppStreamAverageCapacityUtilization` |  |
| `ComprehendInferenceUtilization` |  |
| `LambdaProvisionedConcurrencyUtilization` |  |
| `CassandraReadCapacityUtilization` |  |
| `CassandraWriteCapacityUtilization` |  |
| `KafkaBrokerStorageUtilization` |  |
| `ElastiCacheEngineCPUUtilization` |  |
| `ElastiCacheDatabaseMemoryUsagePercentage` |  |
| `ElastiCachePrimaryEngineCPUUtilization` |  |
| `ElastiCacheReplicaEngineCPUUtilization` |  |
| `ElastiCacheDatabaseMemoryUsageCountedForEvictPercentage` |  |
| `NeptuneReaderAverageCPUUtilization` |  |
| `SageMakerVariantProvisionedConcurrencyUtilization` |  |
| `ElastiCacheDatabaseCapacityUsageCountedForEvictPercentage` |  |
| `SageMakerInferenceComponentInvocationsPerCopy` |  |
| `WorkSpacesAverageUserSessionsCapacityUtilization` |  |
| `SageMakerInferenceComponentConcurrentRequestsPerCopyHighResolution` |  |
| `SageMakerVariantConcurrentRequestsPerModelHighResolution` |  |
| `ECSServiceAverageCPUUtilizationHighResolution` |  |
| `ECSServiceAverageMemoryUtilizationHighResolution` |  |

### NotScaledReason

- Kind: structure
- Describes the reason for an activity that isn't scaled (not scaled activity), in machine-readable format. For help interpreting the not scaled reason details, see [Scaling activities for Application Auto Scaling](https://docs.aws.amazon.com/autoscaling/application/userguide/application-auto-scaling-scaling-activities.html) in the Application Auto Scaling User Guide.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Code` | string | yes | pattern `^[\u0020-\uD7FF\uE000-\uFFFD\uD800\uDC00-\uDBFF\uDFFF\r\n\t]*$` | A code that represents the reason for not scaling.<br>Valid values:<br>- AutoScalingAnticipatedFlapping<br>- TargetServicePutResourceAsUnscalable<br>- AlreadyAtMaxCapacity<br>- AlreadyAtMinCapacity<br>- AlreadyAtDesiredCapacity |
| `MaxCapacity` | integer | no |  | The maximum capacity. |
| `MinCapacity` | integer | no |  | The minimum capacity. |
| `CurrentCapacity` | integer | no |  | The current capacity. |

### ObjectNotFoundException

- Kind: structure (error, client, HTTP 400)
- The specified object could not be found. For any operation that depends on the existence of a scalable target, this exception is thrown if the scalable target with the specified service namespace, resource ID, and scalable dimension does not exist. For any operation that deletes or deregisters a resource, this exception is thrown if the resource cannot be found.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Message` | string | no |  |  |

### PolicyType

- Kind: enum

| Value | Description |
|---|---|
| `StepScaling` |  |
| `TargetTrackingScaling` |  |
| `PredictiveScaling` |  |

### PredefinedMetricSpecification

- Kind: structure
- Represents a predefined metric for a target tracking scaling policy to use with Application Auto Scaling.<br>For more information, [Predefined metrics for target tracking scaling policies](https://docs.aws.amazon.com/autoscaling/application/userguide/monitoring-cloudwatch.html#predefined-metrics) in the Application Auto Scaling User Guide.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `PredefinedMetricType` | [MetricType](shapes-1.md#metrictype) | yes |  | The metric type. The following are notes about specific metric types:<br>- `ALBRequestCountPerTarget` - This metric type applies only to Spot Fleets and ECS services.<br>- `ECSServiceAverageCPUUtilizationHighResolution` - The high-resolution version of `ECSServiceAverageCPUUtilization` that uses 20-second CloudWatch metrics. Use this metric for target tracking scaling policies that evaluate metrics every 20 seconds. You must enable high-resolution metrics in Amazon ECS before creating a scaling policy with this metric type.<br>- `ECSServiceAverageMemoryUtilizationHighResolution` - The high-resolution version of `ECSServiceAverageMemoryUtilization` that uses 20-second CloudWatch metrics. Use this metric for target tracking scaling policies that evaluate metrics every 20 seconds. You must enable high-resolution metrics in Amazon ECS before creating a scaling policy with this metric type. |
| `ResourceLabel` | string | no | length 1..1023 | Identifies the resource associated with the metric type. You can't specify a resource label unless the metric type is `ALBRequestCountPerTarget` and there is a target group attached to the Spot Fleet or ECS service.<br>You create the resource label by appending the final portion of the load balancer ARN and the final portion of the target group ARN into a single value, separated by a forward slash (/). The format of the resource label is:<br>`app/my-alb/778d41231b141a0f/targetgroup/my-alb-target-group/943f017f100becff`.<br>Where:<br>- app/\<load-balancer-name>/\<load-balancer-id> is the final portion of the load balancer ARN<br>- targetgroup/\<target-group-name>/\<target-group-id> is the final portion of the target group ARN.<br>To find the ARN for an Application Load Balancer, use the [DescribeLoadBalancers](https://docs.aws.amazon.com/elasticloadbalancing/latest/APIReference/API_DescribeLoadBalancers.html) API operation. To find the ARN for the target group, use the [DescribeTargetGroups](https://docs.aws.amazon.com/elasticloadbalancing/latest/APIReference/API_DescribeTargetGroups.html) API operation. |

### PredictiveScalingCustomizedMetricSpecification

- Kind: structure
- Represents a CloudWatch metric of your choosing for a predictive scaling policy.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `MetricDataQueries` | list<[PredictiveScalingMetricDataQuery](shapes-1.md#predictivescalingmetricdataquery)> | yes |  | One or more metric data queries to provide data points for a metric specification. |

### PredictiveScalingMaxCapacityBreachBehavior

- Kind: enum

| Value | Description |
|---|---|
| `HonorMaxCapacity` |  |
| `IncreaseMaxCapacity` |  |

### PredictiveScalingMetric

- Kind: structure
- Describes the scaling metric.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Dimensions` | list<[PredictiveScalingMetricDimension](shapes-1.md#predictivescalingmetricdimension)> | no |  | Describes the dimensions of the metric. |
| `MetricName` | string | no | length 1..255; pattern `^[\u0020-\uD7FF\uE000-\uFFFD\uD800\uDC00-\uDBFF\uDFFF\r\n\t]*$` | The name of the metric. |
| `Namespace` | string | no | length 1..255; pattern `^[\u0020-\uD7FF\uE000-\uFFFD\uD800\uDC00-\uDBFF\uDFFF\r\n\t]*$` | The namespace of the metric. |

### PredictiveScalingMetricDataQuery

- Kind: structure
- The metric data to return. Also defines whether this call is returning data for one metric only, or whether it is performing a math expression on the values of returned metric statistics to create a new time series. A time series is a series of data points, each of which is associated with a timestamp.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Id` | string | yes | length 1..255; pattern `^[\u0020-\uD7FF\uE000-\uFFFD\uD800\uDC00-\uDBFF\uDFFF\r\n\t]*$` | A short name that identifies the object's results in the response. This name must be unique among all `MetricDataQuery` objects specified for a single scaling policy. If you are performing math expressions on this set of data, this name represents that data and can serve as a variable in the mathematical expression. The valid characters are letters, numbers, and underscores. The first character must be a lowercase letter. |
| `Expression` | string | no | length 1..2048; pattern `^[\u0020-\uD7FF\uE000-\uFFFD\uD800\uDC00-\uDBFF\uDFFF\r\n\t]*$` | The math expression to perform on the returned data, if this object is performing a math expression. This expression can use the `Id` of the other metrics to refer to those metrics, and can also use the `Id` of other expressions to use the result of those expressions.<br>Conditional: Within each `MetricDataQuery` object, you must specify either `Expression` or `MetricStat`, but not both. |
| `MetricStat` | [PredictiveScalingMetricStat](shapes-1.md#predictivescalingmetricstat) | no |  | Information about the metric data to return.<br>Conditional: Within each `MetricDataQuery` object, you must specify either `Expression` or `MetricStat`, but not both. |
| `Label` | string | no | pattern `^[\u0020-\uD7FF\uE000-\uFFFD\uD800\uDC00-\uDBFF\uDFFF\r\n\t]*$` | A human-readable label for this metric or expression. This is especially useful if this is a math expression, so that you know what the value represents. |
| `ReturnData` | boolean | no |  | Indicates whether to return the timestamps and raw data values of this metric.<br>If you use any math expressions, specify `true` for this value for only the final math expression that the metric specification is based on. You must specify `false` for `ReturnData` for all the other metrics and expressions used in the metric specification.<br>If you are only retrieving metrics and not performing any math expressions, do not specify anything for `ReturnData`. This sets it to its default (`true`). |

### PredictiveScalingMetricDimension

- Kind: structure
- Describes the dimension of a metric.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Name` | string | yes | length 1..255; pattern `^[\u0020-\uD7FF\uE000-\uFFFD\uD800\uDC00-\uDBFF\uDFFF\r\n\t]*$` | The name of the dimension. |
| `Value` | string | yes | length 1..1024; pattern `^[\u0020-\uD7FF\uE000-\uFFFD\uD800\uDC00-\uDBFF\uDFFF\r\n\t]*$` | The value of the dimension. |

### PredictiveScalingMetricSpecification

- Kind: structure
- This structure specifies the metrics and target utilization settings for a predictive scaling policy.<br>You must specify either a metric pair, or a load metric and a scaling metric individually. Specifying a metric pair instead of individual metrics provides a simpler way to configure metrics for a scaling policy. You choose the metric pair, and the policy automatically knows the correct sum and average statistics to use for the load metric and the scaling metric.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `TargetValue` | double | yes |  | Specifies the target utilization. |
| `PredefinedMetricPairSpecification` | [PredictiveScalingPredefinedMetricPairSpecification](shapes-1.md#predictivescalingpredefinedmetricpairspecification) | no |  | The predefined metric pair specification that determines the appropriate scaling metric and load metric to use. |
| `PredefinedScalingMetricSpecification` | [PredictiveScalingPredefinedScalingMetricSpecification](shapes-1.md#predictivescalingpredefinedscalingmetricspecification) | no |  | The predefined scaling metric specification. |
| `PredefinedLoadMetricSpecification` | [PredictiveScalingPredefinedLoadMetricSpecification](shapes-1.md#predictivescalingpredefinedloadmetricspecification) | no |  | The predefined load metric specification. |
| `CustomizedScalingMetricSpecification` | [PredictiveScalingCustomizedMetricSpecification](shapes-1.md#predictivescalingcustomizedmetricspecification) | no |  | The customized scaling metric specification. |
| `CustomizedLoadMetricSpecification` | [PredictiveScalingCustomizedMetricSpecification](shapes-1.md#predictivescalingcustomizedmetricspecification) | no |  | The customized load metric specification. |
| `CustomizedCapacityMetricSpecification` | [PredictiveScalingCustomizedMetricSpecification](shapes-1.md#predictivescalingcustomizedmetricspecification) | no |  | The customized capacity metric specification. |

### PredictiveScalingMetricStat

- Kind: structure
- This structure defines the CloudWatch metric to return, along with the statistic and unit.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Metric` | [PredictiveScalingMetric](shapes-1.md#predictivescalingmetric) | yes |  | The CloudWatch metric to return, including the metric name, namespace, and dimensions. To get the exact metric name, namespace, and dimensions, inspect the [Metric](https://docs.aws.amazon.com/AmazonCloudWatch/latest/APIReference/API_Metric.html) object that is returned by a call to [ListMetrics](https://docs.aws.amazon.com/AmazonCloudWatch/latest/APIReference/API_ListMetrics.html). |
| `Stat` | string | yes | pattern `^[\u0020-\uD7FF\uE000-\uFFFD\uD800\uDC00-\uDBFF\uDFFF\r\n\t]*$` | The statistic to return. It can include any CloudWatch statistic or extended statistic. For a list of valid values, see the table in [Statistics](https://docs.aws.amazon.com/AmazonCloudWatch/latest/monitoring/cloudwatch_concepts.html#Statistic) in the Amazon CloudWatch User Guide.<br>The most commonly used metrics for predictive scaling are `Average` and `Sum`. |
| `Unit` | string | no | length 1..1023; pattern `^[\u0020-\uD7FF\uE000-\uFFFD\uD800\uDC00-\uDBFF\uDFFF\r\n\t]*$` | The unit to use for the returned data points. For a complete list of the units that CloudWatch supports, see the [MetricDatum](https://docs.aws.amazon.com/AmazonCloudWatch/latest/APIReference/API_MetricDatum.html) data type in the Amazon CloudWatch API Reference. |

### PredictiveScalingMode

- Kind: enum

| Value | Description |
|---|---|
| `ForecastOnly` |  |
| `ForecastAndScale` |  |

### PredictiveScalingPolicyConfiguration

- Kind: structure
- Represents a predictive scaling policy configuration. Predictive scaling is supported on Amazon ECS services.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `MetricSpecifications` | list<[PredictiveScalingMetricSpecification](shapes-1.md#predictivescalingmetricspecification)> | yes |  | This structure includes the metrics and target utilization to use for predictive scaling.<br>This is an array, but we currently only support a single metric specification. That is, you can specify a target value and a single metric pair, or a target value and one scaling metric and one load metric. |
| `Mode` | [PredictiveScalingMode](shapes-1.md#predictivescalingmode) | no |  | The predictive scaling mode. Defaults to `ForecastOnly` if not specified. |
| `SchedulingBufferTime` | integer | no | range 0..3600 | The amount of time, in seconds, that the start time can be advanced.<br>The value must be less than the forecast interval duration of 3600 seconds (60 minutes). Defaults to 300 seconds if not specified. |
| `MaxCapacityBreachBehavior` | [PredictiveScalingMaxCapacityBreachBehavior](shapes-1.md#predictivescalingmaxcapacitybreachbehavior) | no |  | Defines the behavior that should be applied if the forecast capacity approaches or exceeds the maximum capacity. Defaults to `HonorMaxCapacity` if not specified. |
| `MaxCapacityBuffer` | integer | no | range 0..100 | The size of the capacity buffer to use when the forecast capacity is close to or exceeds the maximum capacity. The value is specified as a percentage relative to the forecast capacity. For example, if the buffer is 10, this means a 10 percent buffer, such that if the forecast capacity is 50, and the maximum capacity is 40, then the effective maximum capacity is 55.<br>Required if the `MaxCapacityBreachBehavior` property is set to `IncreaseMaxCapacity`, and cannot be used otherwise. |

### PredictiveScalingPredefinedLoadMetricSpecification

- Kind: structure
- Describes a load metric for a predictive scaling policy.<br>When returned in the output of `DescribePolicies`, it indicates that a predictive scaling policy uses individually specified load and scaling metrics instead of a metric pair.<br>The following predefined metrics are available for predictive scaling:<br>- `ECSServiceAverageCPUUtilization`<br>- `ECSServiceAverageMemoryUtilization`<br>- `ECSServiceCPUUtilization`<br>- `ECSServiceMemoryUtilization`<br>- `ECSServiceTotalCPUUtilization`<br>- `ECSServiceTotalMemoryUtilization`<br>- `ALBRequestCount`<br>- `ALBRequestCountPerTarget`<br>- `TotalALBRequestCount`

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `PredefinedMetricType` | string | yes | length 1..128 | The metric type. |
| `ResourceLabel` | string | no | length 1..1023 | A label that uniquely identifies a target group. |

### PredictiveScalingPredefinedMetricPairSpecification

- Kind: structure
- Represents a metric pair for a predictive scaling policy.<br>The following predefined metrics are available for predictive scaling:<br>- `ECSServiceAverageCPUUtilization`<br>- `ECSServiceAverageMemoryUtilization`<br>- `ECSServiceCPUUtilization`<br>- `ECSServiceMemoryUtilization`<br>- `ECSServiceTotalCPUUtilization`<br>- `ECSServiceTotalMemoryUtilization`<br>- `ALBRequestCount`<br>- `ALBRequestCountPerTarget`<br>- `TotalALBRequestCount`

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `PredefinedMetricType` | string | yes | length 1..128 | Indicates which metrics to use. There are two different types of metrics for each metric type: one is a load metric and one is a scaling metric. |
| `ResourceLabel` | string | no | length 1..1023 | A label that uniquely identifies a specific target group from which to determine the total and average request count. |

### PredictiveScalingPredefinedScalingMetricSpecification

- Kind: structure
- Describes a scaling metric for a predictive scaling policy.<br>When returned in the output of `DescribePolicies`, it indicates that a predictive scaling policy uses individually specified load and scaling metrics instead of a metric pair.<br>The following predefined metrics are available for predictive scaling:<br>- `ECSServiceAverageCPUUtilization`<br>- `ECSServiceAverageMemoryUtilization`<br>- `ECSServiceCPUUtilization`<br>- `ECSServiceMemoryUtilization`<br>- `ECSServiceTotalCPUUtilization`<br>- `ECSServiceTotalMemoryUtilization`<br>- `ALBRequestCount`<br>- `ALBRequestCountPerTarget`<br>- `TotalALBRequestCount`

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `PredefinedMetricType` | string | yes | length 1..128 | The metric type. |
| `ResourceLabel` | string | no | length 1..1023 | A label that uniquely identifies a specific target group from which to determine the average request count. |

### ResourceNotFoundException

- Kind: structure (error, client, HTTP 404)
- The specified resource doesn't exist.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Message` | string | no |  |  |
| `ResourceName` | string | no | length 1..1011; pattern `^arn:.+:application-autoscaling:.+:[0-9]+:scalable-target\/[a-zA-Z0-9-]+$` | The name of the Application Auto Scaling resource. This value is an Amazon Resource Name (ARN). |

### ScalableDimension

- Kind: enum

| Value | Description |
|---|---|
| `ecs:service:DesiredCount` |  |
| `ec2:spot-fleet-request:TargetCapacity` |  |
| `elasticmapreduce:instancegroup:InstanceCount` |  |
| `appstream:fleet:DesiredCapacity` |  |
| `dynamodb:table:ReadCapacityUnits` |  |
| `dynamodb:table:WriteCapacityUnits` |  |
| `dynamodb:index:ReadCapacityUnits` |  |
| `dynamodb:index:WriteCapacityUnits` |  |
| `rds:cluster:ReadReplicaCount` |  |
| `sagemaker:variant:DesiredInstanceCount` |  |
| `custom-resource:ResourceType:Property` |  |
| `comprehend:document-classifier-endpoint:DesiredInferenceUnits` |  |
| `comprehend:entity-recognizer-endpoint:DesiredInferenceUnits` |  |
| `lambda:function:ProvisionedConcurrency` |  |
| `cassandra:table:ReadCapacityUnits` |  |
| `cassandra:table:WriteCapacityUnits` |  |
| `kafka:broker-storage:VolumeSize` |  |
| `elasticache:cache-cluster:Nodes` |  |
| `elasticache:replication-group:NodeGroups` |  |
| `elasticache:replication-group:Replicas` |  |
| `neptune:cluster:ReadReplicaCount` |  |
| `sagemaker:variant:DesiredProvisionedConcurrency` |  |
| `sagemaker:inference-component:DesiredCopyCount` |  |
| `workspaces:workspacespool:DesiredUserSessions` |  |

### ScalableTarget

- Kind: structure
- Represents a scalable target.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `ServiceNamespace` | [ServiceNamespace](shapes-1.md#servicenamespace) | yes |  | The namespace of the Amazon Web Services service that provides the resource, or a `custom-resource`. |
| `ResourceId` | string | yes | length 1..1600; pattern `^[\u0020-\uD7FF\uE000-\uFFFD\uD800\uDC00-\uDBFF\uDFFF\r\n\t]*$` | The identifier of the resource associated with the scalable target. This string consists of the resource type and unique identifier.<br>- ECS service - The resource type is `service` and the unique identifier is the cluster name and service name. Example: `service/my-cluster/my-service`.<br>- Spot Fleet - The resource type is `spot-fleet-request` and the unique identifier is the Spot Fleet request ID. Example: `spot-fleet-request/sfr-73fbd2ce-aa30-494c-8788-1cee4EXAMPLE`.<br>- EMR cluster - The resource type is `instancegroup` and the unique identifier is the cluster ID and instance group ID. Example: `instancegroup/j-2EEZNYKUA1NTV/ig-1791Y4E1L8YI0`.<br>- AppStream 2.0 fleet - The resource type is `fleet` and the unique identifier is the fleet name. Example: `fleet/sample-fleet`.<br>- DynamoDB table - The resource type is `table` and the unique identifier is the table name. Example: `table/my-table`.<br>- DynamoDB global secondary index - The resource type is `index` and the unique identifier is the index name. Example: `table/my-table/index/my-table-index`.<br>- Aurora DB cluster - The resource type is `cluster` and the unique identifier is the cluster name. Example: `cluster:my-db-cluster`.<br>- SageMaker endpoint variant - The resource type is `variant` and the unique identifier is the resource ID. Example: `endpoint/my-end-point/variant/KMeansClustering`.<br>- Custom resources are not supported with a resource type. This parameter must specify the `OutputValue` from the CloudFormation template stack used to access the resources. The unique identifier is defined by the service provider. More information is available in our [GitHub repository](https://github.com/aws/aws-auto-scaling-custom-resource).<br>- Amazon Comprehend document classification endpoint - The resource type and unique identifier are specified using the endpoint ARN. Example: `arn:aws:comprehend:us-west-2:123456789012:document-classifier-endpoint/EXAMPLE`.<br>- Amazon Comprehend entity recognizer endpoint - The resource type and unique identifier are specified using the endpoint ARN. Example: `arn:aws:comprehend:us-west-2:123456789012:entity-recognizer-endpoint/EXAMPLE`.<br>- Lambda provisioned concurrency - The resource type is `function` and the unique identifier is the function name with a function version or alias name suffix that is not `$LATEST`. Example: `function:my-function:prod` or `function:my-function:1`.<br>- Amazon Keyspaces table - The resource type is `table` and the unique identifier is the table name. Example: `keyspace/mykeyspace/table/mytable`.<br>- Amazon MSK cluster - The resource type and unique identifier are specified using the cluster ARN. Example: `arn:aws:kafka:us-east-1:123456789012:cluster/demo-cluster-1/6357e0b2-0e6a-4b86-a0b4-70df934c2e31-5`.<br>- Amazon ElastiCache replication group - The resource type is `replication-group` and the unique identifier is the replication group name. Example: `replication-group/mycluster`.<br>- Amazon ElastiCache cache cluster - The resource type is `cache-cluster` and the unique identifier is the cache cluster name. Example: `cache-cluster/mycluster`.<br>- Neptune cluster - The resource type is `cluster` and the unique identifier is the cluster name. Example: `cluster:mycluster`.<br>- SageMaker serverless endpoint - The resource type is `variant` and the unique identifier is the resource ID. Example: `endpoint/my-end-point/variant/KMeansClustering`.<br>- SageMaker inference component - The resource type is `inference-component` and the unique identifier is the resource ID. Example: `inference-component/my-inference-component`.<br>- Pool of WorkSpaces - The resource type is `workspacespool` and the unique identifier is the pool ID. Example: `workspacespool/wspool-123456`. |
| `ScalableDimension` | [ScalableDimension](shapes-1.md#scalabledimension) | yes |  | The scalable dimension associated with the scalable target. This string consists of the service namespace, resource type, and scaling property.<br>- `ecs:service:DesiredCount` - The task count of an ECS service.<br>- `elasticmapreduce:instancegroup:InstanceCount` - The instance count of an EMR Instance Group.<br>- `ec2:spot-fleet-request:TargetCapacity` - The target capacity of a Spot Fleet.<br>- `appstream:fleet:DesiredCapacity` - The capacity of an AppStream 2.0 fleet.<br>- `dynamodb:table:ReadCapacityUnits` - The provisioned read capacity for a DynamoDB table.<br>- `dynamodb:table:WriteCapacityUnits` - The provisioned write capacity for a DynamoDB table.<br>- `dynamodb:index:ReadCapacityUnits` - The provisioned read capacity for a DynamoDB global secondary index.<br>- `dynamodb:index:WriteCapacityUnits` - The provisioned write capacity for a DynamoDB global secondary index.<br>- `rds:cluster:ReadReplicaCount` - The count of Aurora Replicas in an Aurora DB cluster. Available for Aurora MySQL-compatible edition and Aurora PostgreSQL-compatible edition.<br>- `sagemaker:variant:DesiredInstanceCount` - The number of EC2 instances for a SageMaker model endpoint variant.<br>- `custom-resource:ResourceType:Property` - The scalable dimension for a custom resource provided by your own application or service.<br>- `comprehend:document-classifier-endpoint:DesiredInferenceUnits` - The number of inference units for an Amazon Comprehend document classification endpoint.<br>- `comprehend:entity-recognizer-endpoint:DesiredInferenceUnits` - The number of inference units for an Amazon Comprehend entity recognizer endpoint.<br>- `lambda:function:ProvisionedConcurrency` - The provisioned concurrency for a Lambda function.<br>- `cassandra:table:ReadCapacityUnits` - The provisioned read capacity for an Amazon Keyspaces table.<br>- `cassandra:table:WriteCapacityUnits` - The provisioned write capacity for an Amazon Keyspaces table.<br>- `kafka:broker-storage:VolumeSize` - The provisioned volume size (in GiB) for brokers in an Amazon MSK cluster.<br>- `elasticache:cache-cluster:Nodes` - The number of nodes for an Amazon ElastiCache cache cluster.<br>- `elasticache:replication-group:NodeGroups` - The number of node groups for an Amazon ElastiCache replication group.<br>- `elasticache:replication-group:Replicas` - The number of replicas per node group for an Amazon ElastiCache replication group.<br>- `neptune:cluster:ReadReplicaCount` - The count of read replicas in an Amazon Neptune DB cluster.<br>- `sagemaker:variant:DesiredProvisionedConcurrency` - The provisioned concurrency for a SageMaker serverless endpoint.<br>- `sagemaker:inference-component:DesiredCopyCount` - The number of copies across an endpoint for a SageMaker inference component.<br>- `workspaces:workspacespool:DesiredUserSessions` - The number of user sessions for the WorkSpaces in the pool. |
| `MinCapacity` | integer | yes |  | The minimum value to scale to in response to a scale-in activity. |
| `MaxCapacity` | integer | yes |  | The maximum value to scale to in response to a scale-out activity. |
| `PredictedCapacity` | integer | no |  | The predicted capacity of the scalable target. |
| `RoleARN` | string | yes | length 1..1600; pattern `^[\u0020-\uD7FF\uE000-\uFFFD\uD800\uDC00-\uDBFF\uDFFF\r\n\t]*$` | The ARN of an IAM role that allows Application Auto Scaling to modify the scalable target on your behalf. |
| `CreationTime` | timestamp | yes |  | The Unix timestamp for when the scalable target was created. |
| `SuspendedState` | [SuspendedState](shapes-1.md#suspendedstate) | no |  | Specifies whether the scaling activities for a scalable target are in a suspended state. |
| `ScalableTargetARN` | string | no | pattern `^[\u0020-\uD7FF\uE000-\uFFFD\uD800\uDC00-\uDBFF\uDFFF\r\n\t]*$` | The ARN of the scalable target. |

### ScalableTargetAction

- Kind: structure
- Represents the minimum and maximum capacity for a scheduled action.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `MinCapacity` | integer | no |  | The minimum capacity.<br>When the scheduled action runs, the resource will have at least this much capacity, but it might have more depending on other settings, such as the target utilization level of a target tracking scaling policy. |
| `MaxCapacity` | integer | no |  | The maximum capacity.<br>Although you can specify a large maximum capacity, note that service quotas may impose lower limits. Each service has its own default quotas for the maximum capacity of the resource. If you want to specify a higher limit, you can request an increase. For more information, consult the documentation for that service. For information about the default quotas for each service, see [Service endpoints and quotas](https://docs.aws.amazon.com/general/latest/gr/aws-service-information.html) in the Amazon Web Services General Reference. |

### ScalingActivity

- Kind: structure
- Represents a scaling activity.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `ActivityId` | string | yes | pattern `^[\u0020-\uD7FF\uE000-\uFFFD\uD800\uDC00-\uDBFF\uDFFF\r\n\t]*$` | The unique identifier of the scaling activity. |
| `ServiceNamespace` | [ServiceNamespace](shapes-1.md#servicenamespace) | yes |  | The namespace of the Amazon Web Services service that provides the resource, or a `custom-resource`. |
| `ResourceId` | string | yes | length 1..1600; pattern `^[\u0020-\uD7FF\uE000-\uFFFD\uD800\uDC00-\uDBFF\uDFFF\r\n\t]*$` | The identifier of the resource associated with the scaling activity. This string consists of the resource type and unique identifier.<br>- ECS service - The resource type is `service` and the unique identifier is the cluster name and service name. Example: `service/my-cluster/my-service`.<br>- Spot Fleet - The resource type is `spot-fleet-request` and the unique identifier is the Spot Fleet request ID. Example: `spot-fleet-request/sfr-73fbd2ce-aa30-494c-8788-1cee4EXAMPLE`.<br>- EMR cluster - The resource type is `instancegroup` and the unique identifier is the cluster ID and instance group ID. Example: `instancegroup/j-2EEZNYKUA1NTV/ig-1791Y4E1L8YI0`.<br>- AppStream 2.0 fleet - The resource type is `fleet` and the unique identifier is the fleet name. Example: `fleet/sample-fleet`.<br>- DynamoDB table - The resource type is `table` and the unique identifier is the table name. Example: `table/my-table`.<br>- DynamoDB global secondary index - The resource type is `index` and the unique identifier is the index name. Example: `table/my-table/index/my-table-index`.<br>- Aurora DB cluster - The resource type is `cluster` and the unique identifier is the cluster name. Example: `cluster:my-db-cluster`.<br>- SageMaker endpoint variant - The resource type is `variant` and the unique identifier is the resource ID. Example: `endpoint/my-end-point/variant/KMeansClustering`.<br>- Custom resources are not supported with a resource type. This parameter must specify the `OutputValue` from the CloudFormation template stack used to access the resources. The unique identifier is defined by the service provider. More information is available in our [GitHub repository](https://github.com/aws/aws-auto-scaling-custom-resource).<br>- Amazon Comprehend document classification endpoint - The resource type and unique identifier are specified using the endpoint ARN. Example: `arn:aws:comprehend:us-west-2:123456789012:document-classifier-endpoint/EXAMPLE`.<br>- Amazon Comprehend entity recognizer endpoint - The resource type and unique identifier are specified using the endpoint ARN. Example: `arn:aws:comprehend:us-west-2:123456789012:entity-recognizer-endpoint/EXAMPLE`.<br>- Lambda provisioned concurrency - The resource type is `function` and the unique identifier is the function name with a function version or alias name suffix that is not `$LATEST`. Example: `function:my-function:prod` or `function:my-function:1`.<br>- Amazon Keyspaces table - The resource type is `table` and the unique identifier is the table name. Example: `keyspace/mykeyspace/table/mytable`.<br>- Amazon MSK cluster - The resource type and unique identifier are specified using the cluster ARN. Example: `arn:aws:kafka:us-east-1:123456789012:cluster/demo-cluster-1/6357e0b2-0e6a-4b86-a0b4-70df934c2e31-5`.<br>- Amazon ElastiCache replication group - The resource type is `replication-group` and the unique identifier is the replication group name. Example: `replication-group/mycluster`.<br>- Amazon ElastiCache cache cluster - The resource type is `cache-cluster` and the unique identifier is the cache cluster name. Example: `cache-cluster/mycluster`.<br>- Neptune cluster - The resource type is `cluster` and the unique identifier is the cluster name. Example: `cluster:mycluster`.<br>- SageMaker serverless endpoint - The resource type is `variant` and the unique identifier is the resource ID. Example: `endpoint/my-end-point/variant/KMeansClustering`.<br>- SageMaker inference component - The resource type is `inference-component` and the unique identifier is the resource ID. Example: `inference-component/my-inference-component`.<br>- Pool of WorkSpaces - The resource type is `workspacespool` and the unique identifier is the pool ID. Example: `workspacespool/wspool-123456`. |
| `ScalableDimension` | [ScalableDimension](shapes-1.md#scalabledimension) | yes |  | The scalable dimension. This string consists of the service namespace, resource type, and scaling property.<br>- `ecs:service:DesiredCount` - The task count of an ECS service.<br>- `elasticmapreduce:instancegroup:InstanceCount` - The instance count of an EMR Instance Group.<br>- `ec2:spot-fleet-request:TargetCapacity` - The target capacity of a Spot Fleet.<br>- `appstream:fleet:DesiredCapacity` - The capacity of an AppStream 2.0 fleet.<br>- `dynamodb:table:ReadCapacityUnits` - The provisioned read capacity for a DynamoDB table.<br>- `dynamodb:table:WriteCapacityUnits` - The provisioned write capacity for a DynamoDB table.<br>- `dynamodb:index:ReadCapacityUnits` - The provisioned read capacity for a DynamoDB global secondary index.<br>- `dynamodb:index:WriteCapacityUnits` - The provisioned write capacity for a DynamoDB global secondary index.<br>- `rds:cluster:ReadReplicaCount` - The count of Aurora Replicas in an Aurora DB cluster. Available for Aurora MySQL-compatible edition and Aurora PostgreSQL-compatible edition.<br>- `sagemaker:variant:DesiredInstanceCount` - The number of EC2 instances for a SageMaker model endpoint variant.<br>- `custom-resource:ResourceType:Property` - The scalable dimension for a custom resource provided by your own application or service.<br>- `comprehend:document-classifier-endpoint:DesiredInferenceUnits` - The number of inference units for an Amazon Comprehend document classification endpoint.<br>- `comprehend:entity-recognizer-endpoint:DesiredInferenceUnits` - The number of inference units for an Amazon Comprehend entity recognizer endpoint.<br>- `lambda:function:ProvisionedConcurrency` - The provisioned concurrency for a Lambda function.<br>- `cassandra:table:ReadCapacityUnits` - The provisioned read capacity for an Amazon Keyspaces table.<br>- `cassandra:table:WriteCapacityUnits` - The provisioned write capacity for an Amazon Keyspaces table.<br>- `kafka:broker-storage:VolumeSize` - The provisioned volume size (in GiB) for brokers in an Amazon MSK cluster.<br>- `elasticache:cache-cluster:Nodes` - The number of nodes for an Amazon ElastiCache cache cluster.<br>- `elasticache:replication-group:NodeGroups` - The number of node groups for an Amazon ElastiCache replication group.<br>- `elasticache:replication-group:Replicas` - The number of replicas per node group for an Amazon ElastiCache replication group.<br>- `neptune:cluster:ReadReplicaCount` - The count of read replicas in an Amazon Neptune DB cluster.<br>- `sagemaker:variant:DesiredProvisionedConcurrency` - The provisioned concurrency for a SageMaker serverless endpoint.<br>- `sagemaker:inference-component:DesiredCopyCount` - The number of copies across an endpoint for a SageMaker inference component.<br>- `workspaces:workspacespool:DesiredUserSessions` - The number of user sessions for the WorkSpaces in the pool. |
| `Description` | string | yes | pattern `^[\u0020-\uD7FF\uE000-\uFFFD\uD800\uDC00-\uDBFF\uDFFF\r\n\t]*$` | A simple description of what action the scaling activity intends to accomplish. |
| `Cause` | string | yes | pattern `^[\u0020-\uD7FF\uE000-\uFFFD\uD800\uDC00-\uDBFF\uDFFF\r\n\t]*$` | A simple description of what caused the scaling activity to happen. |
| `StartTime` | timestamp | yes |  | The Unix timestamp for when the scaling activity began. |
| `EndTime` | timestamp | no |  | The Unix timestamp for when the scaling activity ended. |
| `StatusCode` | [ScalingActivityStatusCode](shapes-1.md#scalingactivitystatuscode) | yes |  | Indicates the status of the scaling activity. |
| `StatusMessage` | string | no | pattern `^[\u0020-\uD7FF\uE000-\uFFFD\uD800\uDC00-\uDBFF\uDFFF\r\n\t]*$` | A simple message about the current status of the scaling activity. |
| `Details` | string | no | pattern `^[\u0020-\uD7FF\uE000-\uFFFD\uD800\uDC00-\uDBFF\uDFFF\r\n\t]*$` | The details about the scaling activity. |
| `NotScaledReasons` | list<[NotScaledReason](shapes-1.md#notscaledreason)> | no |  | Machine-readable data that describes the reason for a not scaled activity. Only available when [DescribeScalingActivities](https://docs.aws.amazon.com/autoscaling/application/APIReference/API_DescribeScalingActivities.html) includes not scaled activities. |

### ScalingActivityStatusCode

- Kind: enum

| Value | Description |
|---|---|
| `Pending` |  |
| `InProgress` |  |
| `Successful` |  |
| `Overridden` |  |
| `Unfulfilled` |  |
| `Failed` |  |

### ScalingPolicy

- Kind: structure
- Represents a scaling policy to use with Application Auto Scaling.<br>For more information about configuring scaling policies for a specific service, see [Amazon Web Services services that you can use with Application Auto Scaling](https://docs.aws.amazon.com/autoscaling/application/userguide/integrated-services-list.html) in the Application Auto Scaling User Guide.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `PolicyARN` | string | yes | length 1..1600; pattern `^[\u0020-\uD7FF\uE000-\uFFFD\uD800\uDC00-\uDBFF\uDFFF\r\n\t]*$` | The Amazon Resource Name (ARN) of the scaling policy. |
| `PolicyName` | string | yes | length 1..256; pattern `^\p{Print}+$` | The name of the scaling policy. |
| `ServiceNamespace` | [ServiceNamespace](shapes-1.md#servicenamespace) | yes |  | The namespace of the Amazon Web Services service that provides the resource, or a `custom-resource`. |
| `ResourceId` | string | yes | length 1..1600; pattern `^[\u0020-\uD7FF\uE000-\uFFFD\uD800\uDC00-\uDBFF\uDFFF\r\n\t]*$` | The identifier of the resource associated with the scaling policy. This string consists of the resource type and unique identifier.<br>- ECS service - The resource type is `service` and the unique identifier is the cluster name and service name. Example: `service/my-cluster/my-service`.<br>- Spot Fleet - The resource type is `spot-fleet-request` and the unique identifier is the Spot Fleet request ID. Example: `spot-fleet-request/sfr-73fbd2ce-aa30-494c-8788-1cee4EXAMPLE`.<br>- EMR cluster - The resource type is `instancegroup` and the unique identifier is the cluster ID and instance group ID. Example: `instancegroup/j-2EEZNYKUA1NTV/ig-1791Y4E1L8YI0`.<br>- AppStream 2.0 fleet - The resource type is `fleet` and the unique identifier is the fleet name. Example: `fleet/sample-fleet`.<br>- DynamoDB table - The resource type is `table` and the unique identifier is the table name. Example: `table/my-table`.<br>- DynamoDB global secondary index - The resource type is `index` and the unique identifier is the index name. Example: `table/my-table/index/my-table-index`.<br>- Aurora DB cluster - The resource type is `cluster` and the unique identifier is the cluster name. Example: `cluster:my-db-cluster`.<br>- SageMaker endpoint variant - The resource type is `variant` and the unique identifier is the resource ID. Example: `endpoint/my-end-point/variant/KMeansClustering`.<br>- Custom resources are not supported with a resource type. This parameter must specify the `OutputValue` from the CloudFormation template stack used to access the resources. The unique identifier is defined by the service provider. More information is available in our [GitHub repository](https://github.com/aws/aws-auto-scaling-custom-resource).<br>- Amazon Comprehend document classification endpoint - The resource type and unique identifier are specified using the endpoint ARN. Example: `arn:aws:comprehend:us-west-2:123456789012:document-classifier-endpoint/EXAMPLE`.<br>- Amazon Comprehend entity recognizer endpoint - The resource type and unique identifier are specified using the endpoint ARN. Example: `arn:aws:comprehend:us-west-2:123456789012:entity-recognizer-endpoint/EXAMPLE`.<br>- Lambda provisioned concurrency - The resource type is `function` and the unique identifier is the function name with a function version or alias name suffix that is not `$LATEST`. Example: `function:my-function:prod` or `function:my-function:1`.<br>- Amazon Keyspaces table - The resource type is `table` and the unique identifier is the table name. Example: `keyspace/mykeyspace/table/mytable`.<br>- Amazon MSK cluster - The resource type and unique identifier are specified using the cluster ARN. Example: `arn:aws:kafka:us-east-1:123456789012:cluster/demo-cluster-1/6357e0b2-0e6a-4b86-a0b4-70df934c2e31-5`.<br>- Amazon ElastiCache replication group - The resource type is `replication-group` and the unique identifier is the replication group name. Example: `replication-group/mycluster`.<br>- Amazon ElastiCache cache cluster - The resource type is `cache-cluster` and the unique identifier is the cache cluster name. Example: `cache-cluster/mycluster`.<br>- Neptune cluster - The resource type is `cluster` and the unique identifier is the cluster name. Example: `cluster:mycluster`.<br>- SageMaker serverless endpoint - The resource type is `variant` and the unique identifier is the resource ID. Example: `endpoint/my-end-point/variant/KMeansClustering`.<br>- SageMaker inference component - The resource type is `inference-component` and the unique identifier is the resource ID. Example: `inference-component/my-inference-component`.<br>- Pool of WorkSpaces - The resource type is `workspacespool` and the unique identifier is the pool ID. Example: `workspacespool/wspool-123456`. |
| `ScalableDimension` | [ScalableDimension](shapes-1.md#scalabledimension) | yes |  | The scalable dimension. This string consists of the service namespace, resource type, and scaling property.<br>- `ecs:service:DesiredCount` - The task count of an ECS service.<br>- `elasticmapreduce:instancegroup:InstanceCount` - The instance count of an EMR Instance Group.<br>- `ec2:spot-fleet-request:TargetCapacity` - The target capacity of a Spot Fleet.<br>- `appstream:fleet:DesiredCapacity` - The capacity of an AppStream 2.0 fleet.<br>- `dynamodb:table:ReadCapacityUnits` - The provisioned read capacity for a DynamoDB table.<br>- `dynamodb:table:WriteCapacityUnits` - The provisioned write capacity for a DynamoDB table.<br>- `dynamodb:index:ReadCapacityUnits` - The provisioned read capacity for a DynamoDB global secondary index.<br>- `dynamodb:index:WriteCapacityUnits` - The provisioned write capacity for a DynamoDB global secondary index.<br>- `rds:cluster:ReadReplicaCount` - The count of Aurora Replicas in an Aurora DB cluster. Available for Aurora MySQL-compatible edition and Aurora PostgreSQL-compatible edition.<br>- `sagemaker:variant:DesiredInstanceCount` - The number of EC2 instances for a SageMaker model endpoint variant.<br>- `custom-resource:ResourceType:Property` - The scalable dimension for a custom resource provided by your own application or service.<br>- `comprehend:document-classifier-endpoint:DesiredInferenceUnits` - The number of inference units for an Amazon Comprehend document classification endpoint.<br>- `comprehend:entity-recognizer-endpoint:DesiredInferenceUnits` - The number of inference units for an Amazon Comprehend entity recognizer endpoint.<br>- `lambda:function:ProvisionedConcurrency` - The provisioned concurrency for a Lambda function.<br>- `cassandra:table:ReadCapacityUnits` - The provisioned read capacity for an Amazon Keyspaces table.<br>- `cassandra:table:WriteCapacityUnits` - The provisioned write capacity for an Amazon Keyspaces table.<br>- `kafka:broker-storage:VolumeSize` - The provisioned volume size (in GiB) for brokers in an Amazon MSK cluster.<br>- `elasticache:cache-cluster:Nodes` - The number of nodes for an Amazon ElastiCache cache cluster.<br>- `elasticache:replication-group:NodeGroups` - The number of node groups for an Amazon ElastiCache replication group.<br>- `elasticache:replication-group:Replicas` - The number of replicas per node group for an Amazon ElastiCache replication group.<br>- `neptune:cluster:ReadReplicaCount` - The count of read replicas in an Amazon Neptune DB cluster.<br>- `sagemaker:variant:DesiredProvisionedConcurrency` - The provisioned concurrency for a SageMaker serverless endpoint.<br>- `sagemaker:inference-component:DesiredCopyCount` - The number of copies across an endpoint for a SageMaker inference component.<br>- `workspaces:workspacespool:DesiredUserSessions` - The number of user sessions for the WorkSpaces in the pool. |
| `PolicyType` | [PolicyType](shapes-1.md#policytype) | yes |  | The scaling policy type.<br>The following policy types are supported:<br>`TargetTrackingScaling`—Not supported for Amazon EMR<br>`StepScaling`—Not supported for DynamoDB, Amazon Comprehend, Lambda, Amazon Keyspaces, Amazon MSK, Amazon ElastiCache, or Neptune.<br>`PredictiveScaling`—Only supported for Amazon ECS |
| `StepScalingPolicyConfiguration` | [StepScalingPolicyConfiguration](shapes-1.md#stepscalingpolicyconfiguration) | no |  | A step scaling policy. |
| `TargetTrackingScalingPolicyConfiguration` | [TargetTrackingScalingPolicyConfiguration](shapes-1.md#targettrackingscalingpolicyconfiguration) | no |  | A target tracking scaling policy. |
| `PredictiveScalingPolicyConfiguration` | [PredictiveScalingPolicyConfiguration](shapes-1.md#predictivescalingpolicyconfiguration) | no |  | The predictive scaling policy configuration. |
| `Alarms` | list<[Alarm](shapes-1.md#alarm)> | no |  | The CloudWatch alarms associated with the scaling policy. |
| `CreationTime` | timestamp | yes |  | The Unix timestamp for when the scaling policy was created. |

### ScheduledAction

- Kind: structure
- Represents a scheduled action.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `ScheduledActionName` | string | yes | length 1..256; pattern `^(?!((^[ ]+.*)\|(.*([\u0000-\u001f]\|[\u007f-\u009f]\|[:/\|])+.*)\|(.*[ ]+$))).+$` | The name of the scheduled action. |
| `ScheduledActionARN` | string | yes | length 1..1600; pattern `^[\u0020-\uD7FF\uE000-\uFFFD\uD800\uDC00-\uDBFF\uDFFF\r\n\t]*$` | The Amazon Resource Name (ARN) of the scheduled action. |
| `ServiceNamespace` | [ServiceNamespace](shapes-1.md#servicenamespace) | yes |  | The namespace of the Amazon Web Services service that provides the resource, or a `custom-resource`. |
| `Schedule` | string | yes | length 1..1600; pattern `^[\u0020-\uD7FF\uE000-\uFFFD\uD800\uDC00-\uDBFF\uDFFF\r\n\t]*$` | The schedule for this action. The following formats are supported:<br>- At expressions - "`at(yyyy-mm-ddThh:mm:ss)`"<br>- Rate expressions - "`rate(value unit)`"<br>- Cron expressions - "`cron(fields)`"<br>At expressions are useful for one-time schedules. Cron expressions are useful for scheduled actions that run periodically at a specified date and time, and rate expressions are useful for scheduled actions that run at a regular interval.<br>At and cron expressions use Universal Coordinated Time (UTC) by default.<br>The cron format consists of six fields separated by white spaces: [Minutes] [Hours] [Day_of_Month] [Month] [Day_of_Week] [Year].<br>For rate expressions, value is a positive integer and unit is `minute` \| `minutes` \| `hour` \| `hours` \| `day` \| `days`.<br>For more information, see [Schedule recurring scaling actions using cron expressions](https://docs.aws.amazon.com/autoscaling/application/userguide/scheduled-scaling-using-cron-expressions.html) in the Application Auto Scaling User Guide. |
| `Timezone` | string | no | length 1..1600; pattern `^[\u0020-\uD7FF\uE000-\uFFFD\uD800\uDC00-\uDBFF\uDFFF\r\n\t]*$` | The time zone used when referring to the date and time of a scheduled action, when the scheduled action uses an at or cron expression. |
| `ResourceId` | string | yes | length 1..1600; pattern `^[\u0020-\uD7FF\uE000-\uFFFD\uD800\uDC00-\uDBFF\uDFFF\r\n\t]*$` | The identifier of the resource associated with the scaling policy. This string consists of the resource type and unique identifier.<br>- ECS service - The resource type is `service` and the unique identifier is the cluster name and service name. Example: `service/my-cluster/my-service`.<br>- Spot Fleet - The resource type is `spot-fleet-request` and the unique identifier is the Spot Fleet request ID. Example: `spot-fleet-request/sfr-73fbd2ce-aa30-494c-8788-1cee4EXAMPLE`.<br>- EMR cluster - The resource type is `instancegroup` and the unique identifier is the cluster ID and instance group ID. Example: `instancegroup/j-2EEZNYKUA1NTV/ig-1791Y4E1L8YI0`.<br>- AppStream 2.0 fleet - The resource type is `fleet` and the unique identifier is the fleet name. Example: `fleet/sample-fleet`.<br>- DynamoDB table - The resource type is `table` and the unique identifier is the table name. Example: `table/my-table`.<br>- DynamoDB global secondary index - The resource type is `index` and the unique identifier is the index name. Example: `table/my-table/index/my-table-index`.<br>- Aurora DB cluster - The resource type is `cluster` and the unique identifier is the cluster name. Example: `cluster:my-db-cluster`.<br>- SageMaker endpoint variant - The resource type is `variant` and the unique identifier is the resource ID. Example: `endpoint/my-end-point/variant/KMeansClustering`.<br>- Custom resources are not supported with a resource type. This parameter must specify the `OutputValue` from the CloudFormation template stack used to access the resources. The unique identifier is defined by the service provider. More information is available in our [GitHub repository](https://github.com/aws/aws-auto-scaling-custom-resource).<br>- Amazon Comprehend document classification endpoint - The resource type and unique identifier are specified using the endpoint ARN. Example: `arn:aws:comprehend:us-west-2:123456789012:document-classifier-endpoint/EXAMPLE`.<br>- Amazon Comprehend entity recognizer endpoint - The resource type and unique identifier are specified using the endpoint ARN. Example: `arn:aws:comprehend:us-west-2:123456789012:entity-recognizer-endpoint/EXAMPLE`.<br>- Lambda provisioned concurrency - The resource type is `function` and the unique identifier is the function name with a function version or alias name suffix that is not `$LATEST`. Example: `function:my-function:prod` or `function:my-function:1`.<br>- Amazon Keyspaces table - The resource type is `table` and the unique identifier is the table name. Example: `keyspace/mykeyspace/table/mytable`.<br>- Amazon MSK cluster - The resource type and unique identifier are specified using the cluster ARN. Example: `arn:aws:kafka:us-east-1:123456789012:cluster/demo-cluster-1/6357e0b2-0e6a-4b86-a0b4-70df934c2e31-5`.<br>- Amazon ElastiCache replication group - The resource type is `replication-group` and the unique identifier is the replication group name. Example: `replication-group/mycluster`.<br>- Amazon ElastiCache cache cluster - The resource type is `cache-cluster` and the unique identifier is the cache cluster name. Example: `cache-cluster/mycluster`.<br>- Neptune cluster - The resource type is `cluster` and the unique identifier is the cluster name. Example: `cluster:mycluster`.<br>- SageMaker serverless endpoint - The resource type is `variant` and the unique identifier is the resource ID. Example: `endpoint/my-end-point/variant/KMeansClustering`.<br>- SageMaker inference component - The resource type is `inference-component` and the unique identifier is the resource ID. Example: `inference-component/my-inference-component`.<br>- Pool of WorkSpaces - The resource type is `workspacespool` and the unique identifier is the pool ID. Example: `workspacespool/wspool-123456`. |
| `ScalableDimension` | [ScalableDimension](shapes-1.md#scalabledimension) | no |  | The scalable dimension. This string consists of the service namespace, resource type, and scaling property.<br>- `ecs:service:DesiredCount` - The task count of an ECS service.<br>- `elasticmapreduce:instancegroup:InstanceCount` - The instance count of an EMR Instance Group.<br>- `ec2:spot-fleet-request:TargetCapacity` - The target capacity of a Spot Fleet.<br>- `appstream:fleet:DesiredCapacity` - The capacity of an AppStream 2.0 fleet.<br>- `dynamodb:table:ReadCapacityUnits` - The provisioned read capacity for a DynamoDB table.<br>- `dynamodb:table:WriteCapacityUnits` - The provisioned write capacity for a DynamoDB table.<br>- `dynamodb:index:ReadCapacityUnits` - The provisioned read capacity for a DynamoDB global secondary index.<br>- `dynamodb:index:WriteCapacityUnits` - The provisioned write capacity for a DynamoDB global secondary index.<br>- `rds:cluster:ReadReplicaCount` - The count of Aurora Replicas in an Aurora DB cluster. Available for Aurora MySQL-compatible edition and Aurora PostgreSQL-compatible edition.<br>- `sagemaker:variant:DesiredInstanceCount` - The number of EC2 instances for a SageMaker model endpoint variant.<br>- `custom-resource:ResourceType:Property` - The scalable dimension for a custom resource provided by your own application or service.<br>- `comprehend:document-classifier-endpoint:DesiredInferenceUnits` - The number of inference units for an Amazon Comprehend document classification endpoint.<br>- `comprehend:entity-recognizer-endpoint:DesiredInferenceUnits` - The number of inference units for an Amazon Comprehend entity recognizer endpoint.<br>- `lambda:function:ProvisionedConcurrency` - The provisioned concurrency for a Lambda function.<br>- `cassandra:table:ReadCapacityUnits` - The provisioned read capacity for an Amazon Keyspaces table.<br>- `cassandra:table:WriteCapacityUnits` - The provisioned write capacity for an Amazon Keyspaces table.<br>- `kafka:broker-storage:VolumeSize` - The provisioned volume size (in GiB) for brokers in an Amazon MSK cluster.<br>- `elasticache:cache-cluster:Nodes` - The number of nodes for an Amazon ElastiCache cache cluster.<br>- `elasticache:replication-group:NodeGroups` - The number of node groups for an Amazon ElastiCache replication group.<br>- `elasticache:replication-group:Replicas` - The number of replicas per node group for an Amazon ElastiCache replication group.<br>- `neptune:cluster:ReadReplicaCount` - The count of read replicas in an Amazon Neptune DB cluster.<br>- `sagemaker:variant:DesiredProvisionedConcurrency` - The provisioned concurrency for a SageMaker serverless endpoint.<br>- `sagemaker:inference-component:DesiredCopyCount` - The number of copies across an endpoint for a SageMaker inference component.<br>- `workspaces:workspacespool:DesiredUserSessions` - The number of user sessions for the WorkSpaces in the pool. |
| `StartTime` | timestamp | no |  | The date and time that the action is scheduled to begin, in UTC. |
| `EndTime` | timestamp | no |  | The date and time that the action is scheduled to end, in UTC. |
| `ScalableTargetAction` | [ScalableTargetAction](shapes-1.md#scalabletargetaction) | no |  | The new minimum and maximum capacity. You can set both values or just one. At the scheduled time, if the current capacity is below the minimum capacity, Application Auto Scaling scales out to the minimum capacity. If the current capacity is above the maximum capacity, Application Auto Scaling scales in to the maximum capacity. |
| `CreationTime` | timestamp | yes |  | The date and time that the scheduled action was created. |

### ServiceNamespace

- Kind: enum

| Value | Description |
|---|---|
| `ecs` |  |
| `elasticmapreduce` |  |
| `ec2` |  |
| `appstream` |  |
| `dynamodb` |  |
| `rds` |  |
| `sagemaker` |  |
| `custom-resource` |  |
| `comprehend` |  |
| `lambda` |  |
| `cassandra` |  |
| `kafka` |  |
| `elasticache` |  |
| `neptune` |  |
| `workspaces` |  |

### StepAdjustment

- Kind: structure
- Represents a step adjustment for a [StepScalingPolicyConfiguration](https://docs.aws.amazon.com/autoscaling/application/APIReference/API_StepScalingPolicyConfiguration.html). Describes an adjustment based on the difference between the value of the aggregated CloudWatch metric and the breach threshold that you've defined for the alarm.<br>For the following examples, suppose that you have an alarm with a breach threshold of 50:<br>- To initiate the adjustment when the metric is greater than or equal to 50 and less than 60, specify a lower bound of `0` and an upper bound of `10`.<br>- To initiate the adjustment when the metric is greater than 40 and less than or equal to 50, specify a lower bound of `-10` and an upper bound of `0`.<br>There are a few rules for the step adjustments for your step policy:<br>- The ranges of your step adjustments can't overlap or have a gap.<br>- At most one step adjustment can have a null lower bound. If one step adjustment has a negative lower bound, then there must be a step adjustment with a null lower bound.<br>- At most one step adjustment can have a null upper bound. If one step adjustment has a positive upper bound, then there must be a step adjustment with a null upper bound.<br>- The upper and lower bound can't be null in the same step adjustment.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `MetricIntervalLowerBound` | double | no |  | The lower bound for the difference between the alarm threshold and the CloudWatch metric. If the metric value is above the breach threshold, the lower bound is inclusive (the metric must be greater than or equal to the threshold plus the lower bound). Otherwise, it's exclusive (the metric must be greater than the threshold plus the lower bound). A null value indicates negative infinity. |
| `MetricIntervalUpperBound` | double | no |  | The upper bound for the difference between the alarm threshold and the CloudWatch metric. If the metric value is above the breach threshold, the upper bound is exclusive (the metric must be less than the threshold plus the upper bound). Otherwise, it's inclusive (the metric must be less than or equal to the threshold plus the upper bound). A null value indicates positive infinity.<br>The upper bound must be greater than the lower bound. |
| `ScalingAdjustment` | integer | yes |  | The amount by which to scale, based on the specified adjustment type. A positive value adds to the current capacity while a negative number removes from the current capacity. For exact capacity, you must specify a non-negative value. |

### StepScalingPolicyConfiguration

- Kind: structure
- Represents a step scaling policy configuration to use with Application Auto Scaling.<br>For more information, see [Step scaling policies](https://docs.aws.amazon.com/autoscaling/application/userguide/application-auto-scaling-step-scaling-policies.html) in the Application Auto Scaling User Guide.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `AdjustmentType` | [AdjustmentType](shapes-1.md#adjustmenttype) | no |  | Specifies how the `ScalingAdjustment` value in a [StepAdjustment](https://docs.aws.amazon.com/autoscaling/application/APIReference/API_StepAdjustment.html) is interpreted (for example, an absolute number or a percentage). The valid values are `ChangeInCapacity`, `ExactCapacity`, and `PercentChangeInCapacity`.<br>`AdjustmentType` is required if you are adding a new step scaling policy configuration. |
| `StepAdjustments` | list<[StepAdjustment](shapes-1.md#stepadjustment)> | no |  | A set of adjustments that enable you to scale based on the size of the alarm breach.<br>At least one step adjustment is required if you are adding a new step scaling policy configuration. |
| `MinAdjustmentMagnitude` | integer | no |  | The minimum value to scale by when the adjustment type is `PercentChangeInCapacity`. For example, suppose that you create a step scaling policy to scale out an Amazon ECS service by 25 percent and you specify a `MinAdjustmentMagnitude` of 2. If the service has 4 tasks and the scaling policy is performed, 25 percent of 4 is 1. However, because you specified a `MinAdjustmentMagnitude` of 2, Application Auto Scaling scales out the service by 2 tasks. |
| `Cooldown` | integer | no |  | The amount of time, in seconds, to wait for a previous scaling activity to take effect. If not specified, the default value is 300. For more information, see [Cooldown period](https://docs.aws.amazon.com/autoscaling/application/userguide/step-scaling-policy-overview.html#step-scaling-cooldown) in the Application Auto Scaling User Guide. |
| `MetricAggregationType` | [MetricAggregationType](shapes-1.md#metricaggregationtype) | no |  | The aggregation type for the CloudWatch metrics. Valid values are `Minimum`, `Maximum`, and `Average`. If the aggregation type is null, the value is treated as `Average`. |

### SuspendedState

- Kind: structure
- Specifies whether the scaling activities for a scalable target are in a suspended state.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `DynamicScalingInSuspended` | boolean | no |  | Whether scale in by a target tracking scaling policy or a step scaling policy is suspended. Set the value to `true` if you don't want Application Auto Scaling to remove capacity when a scaling policy is triggered. The default is `false`. |
| `DynamicScalingOutSuspended` | boolean | no |  | Whether scale out by a target tracking scaling policy or a step scaling policy is suspended. Set the value to `true` if you don't want Application Auto Scaling to add capacity when a scaling policy is triggered. The default is `false`. |
| `ScheduledScalingSuspended` | boolean | no |  | Whether scheduled scaling is suspended. Set the value to `true` if you don't want Application Auto Scaling to add or remove capacity by initiating scheduled actions. The default is `false`. |

### TargetTrackingMetric

- Kind: structure
- Represents a specific metric.<br>Metric is a property of the TargetTrackingMetricStat object.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Dimensions` | list<[TargetTrackingMetricDimension](shapes-1.md#targettrackingmetricdimension)> | no |  | The dimensions for the metric. For the list of available dimensions, see the Amazon Web Services documentation available from the table in [Amazon Web Services services that publish CloudWatch metrics](https://docs.aws.amazon.com/AmazonCloudWatch/latest/monitoring/aws-services-cloudwatch-metrics.html) in the Amazon CloudWatch User Guide.<br>Conditional: If you published your metric with dimensions, you must specify the same dimensions in your scaling policy. |
| `MetricName` | string | no | length 1..255; pattern `^[\u0020-\uD7FF\uE000-\uFFFD\uD800\uDC00-\uDBFF\uDFFF\r\n\t]*$` | The name of the metric. |
| `Namespace` | string | no | length 1..255; pattern `^[\u0020-\uD7FF\uE000-\uFFFD\uD800\uDC00-\uDBFF\uDFFF\r\n\t]*$` | The namespace of the metric. For more information, see the table in [Amazon Web Services services that publish CloudWatch metrics](https://docs.aws.amazon.com/AmazonCloudWatch/latest/monitoring/aws-services-cloudwatch-metrics.html) in the Amazon CloudWatch User Guide. |

### TargetTrackingMetricDataQuery

- Kind: structure
- The metric data to return. Also defines whether this call is returning data for one metric only, or whether it is performing a math expression on the values of returned metric statistics to create a new time series. A time series is a series of data points, each of which is associated with a timestamp.<br>For more information and examples, see [Create a target tracking scaling policy for Application Auto Scaling using metric math](https://docs.aws.amazon.com/autoscaling/application/userguide/application-auto-scaling-target-tracking-metric-math.html) in the Application Auto Scaling User Guide.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Expression` | string | no | length 1..2048; pattern `^[\u0020-\uD7FF\uE000-\uFFFD\uD800\uDC00-\uDBFF\uDFFF\r\n\t]*$` | The math expression to perform on the returned data, if this object is performing a math expression. This expression can use the `Id` of the other metrics to refer to those metrics, and can also use the `Id` of other expressions to use the result of those expressions.<br>Conditional: Within each `TargetTrackingMetricDataQuery` object, you must specify either `Expression` or `MetricStat`, but not both. |
| `Id` | string | yes | length 1..255; pattern `^[\u0020-\uD7FF\uE000-\uFFFD\uD800\uDC00-\uDBFF\uDFFF\r\n\t]*$` | A short name that identifies the object's results in the response. This name must be unique among all `MetricDataQuery` objects specified for a single scaling policy. If you are performing math expressions on this set of data, this name represents that data and can serve as a variable in the mathematical expression. The valid characters are letters, numbers, and underscores. The first character must be a lowercase letter. |
| `Label` | string | no | pattern `^[\u0020-\uD7FF\uE000-\uFFFD\uD800\uDC00-\uDBFF\uDFFF\r\n\t]*$` | A human-readable label for this metric or expression. This is especially useful if this is a math expression, so that you know what the value represents. |
| `MetricStat` | [TargetTrackingMetricStat](shapes-1.md#targettrackingmetricstat) | no |  | Information about the metric data to return.<br>Conditional: Within each `MetricDataQuery` object, you must specify either `Expression` or `MetricStat`, but not both. |
| `ReturnData` | boolean | no |  | Indicates whether to return the timestamps and raw data values of this metric.<br>If you use any math expressions, specify `true` for this value for only the final math expression that the metric specification is based on. You must specify `false` for `ReturnData` for all the other metrics and expressions used in the metric specification.<br>If you are only retrieving metrics and not performing any math expressions, do not specify anything for `ReturnData`. This sets it to its default (`true`). |

### TargetTrackingMetricDimension

- Kind: structure
- Describes the dimension of a metric.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Name` | string | yes | length 1..255; pattern `^[\u0020-\uD7FF\uE000-\uFFFD\uD800\uDC00-\uDBFF\uDFFF\r\n\t]*$` | The name of the dimension. |
| `Value` | string | yes | length 1..1024; pattern `^[\u0020-\uD7FF\uE000-\uFFFD\uD800\uDC00-\uDBFF\uDFFF\r\n\t]*$` | The value of the dimension. |

### TargetTrackingMetricStat

- Kind: structure
- This structure defines the CloudWatch metric to return, along with the statistic and unit.<br>For more information about the CloudWatch terminology below, see [Amazon CloudWatch concepts](https://docs.aws.amazon.com/AmazonCloudWatch/latest/monitoring/cloudwatch_concepts.html) in the Amazon CloudWatch User Guide.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Metric` | [TargetTrackingMetric](shapes-1.md#targettrackingmetric) | yes |  | The CloudWatch metric to return, including the metric name, namespace, and dimensions. To get the exact metric name, namespace, and dimensions, inspect the [Metric](https://docs.aws.amazon.com/AmazonCloudWatch/latest/APIReference/API_Metric.html) object that is returned by a call to [ListMetrics](https://docs.aws.amazon.com/AmazonCloudWatch/latest/APIReference/API_ListMetrics.html). |
| `Stat` | string | yes | pattern `^[\u0020-\uD7FF\uE000-\uFFFD\uD800\uDC00-\uDBFF\uDFFF\r\n\t]*$` | The statistic to return. It can include any CloudWatch statistic or extended statistic. For a list of valid values, see the table in [Statistics](https://docs.aws.amazon.com/AmazonCloudWatch/latest/monitoring/cloudwatch_concepts.html#Statistic) in the Amazon CloudWatch User Guide.<br>The most commonly used metric for scaling is `Average`. |
| `Unit` | string | no | length 1..1023; pattern `^[\u0020-\uD7FF\uE000-\uFFFD\uD800\uDC00-\uDBFF\uDFFF\r\n\t]*$` | The unit to use for the returned data points. For a complete list of the units that CloudWatch supports, see the [MetricDatum](https://docs.aws.amazon.com/AmazonCloudWatch/latest/APIReference/API_MetricDatum.html) data type in the Amazon CloudWatch API Reference. |

### TargetTrackingScalingPolicyConfiguration

- Kind: structure
- Represents a target tracking scaling policy configuration to use with Application Auto Scaling.<br>For more information, see [Target tracking scaling policies](https://docs.aws.amazon.com/autoscaling/application/userguide/application-auto-scaling-target-tracking.html) in the Application Auto Scaling User Guide.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `TargetValue` | double | yes |  | The target value for the metric. Although this property accepts numbers of type Double, it won't accept values that are either too small or too large. Values must be in the range of -2^360 to 2^360. The value must be a valid number based on the choice of metric. For example, if the metric is CPU utilization, then the target value is a percent value that represents how much of the CPU can be used before scaling out.<br>Note:<br>If the scaling policy specifies the `ALBRequestCountPerTarget` predefined metric, specify the target utilization as the optimal average request count per target during any one-minute interval. |
| `PredefinedMetricSpecification` | [PredefinedMetricSpecification](shapes-1.md#predefinedmetricspecification) | no |  | A predefined metric. You can specify either a predefined metric or a customized metric. |
| `CustomizedMetricSpecification` | [CustomizedMetricSpecification](shapes-1.md#customizedmetricspecification) | no |  | A customized metric. You can specify either a predefined metric or a customized metric. |
| `ScaleOutCooldown` | integer | no |  | The amount of time, in seconds, to wait for a previous scale-out activity to take effect. For more information and for default values, see [Define cooldown periods](https://docs.aws.amazon.com/autoscaling/application/userguide/target-tracking-scaling-policy-overview.html#target-tracking-cooldown) in the Application Auto Scaling User Guide. |
| `ScaleInCooldown` | integer | no |  | The amount of time, in seconds, after a scale-in activity completes before another scale-in activity can start. For more information and for default values, see [Define cooldown periods](https://docs.aws.amazon.com/autoscaling/application/userguide/target-tracking-scaling-policy-overview.html#target-tracking-cooldown) in the Application Auto Scaling User Guide. |
| `DisableScaleIn` | boolean | no |  | Indicates whether scale in by the target tracking scaling policy is disabled. If the value is `true`, scale in is disabled and the target tracking scaling policy won't remove capacity from the scalable target. Otherwise, scale in is enabled and the target tracking scaling policy can remove capacity from the scalable target. The default value is `false`. |

### TooManyTagsException

- Kind: structure (error, client, HTTP 400)
- The request contains too many tags. Try the request again with fewer tags.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Message` | string | no |  |  |
| `ResourceName` | string | no | length 1..1011; pattern `^arn:.+:application-autoscaling:.+:[0-9]+:scalable-target\/[a-zA-Z0-9-]+$` | The name of the Application Auto Scaling resource. This value is an Amazon Resource Name (ARN). |

### ValidationException

- Kind: structure (error, client, HTTP 400)
- An exception was thrown for a validation issue. Review the available parameters for the API request.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Message` | string | no |  |  |

## Notes

- Source: https://github.com/aws/api-models-aws/blob/5f67801665323ce243c208079783ed895324e99a/models/application-auto-scaling/service/2016-02-06/application-auto-scaling-2016-02-06.json (api-models-aws commit `5f67801665323ce243c208079783ed895324e99a`, 2026-11-30).

## Related

- [README](README.md)
