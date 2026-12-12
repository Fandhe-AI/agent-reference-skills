---
source: https://github.com/aws/api-models-aws/blob/5f67801665323ce243c208079783ed895324e99a/models/auto-scaling-plans/service/2018-01-06/auto-scaling-plans-2018-01-06.json
---

# AWS Auto Scaling Plans data types (auto-scaling-plans)

## Signature / Usage

Structures, unions, enums and errors referenced by the operations of `auto-scaling-plans`.

Snippet taken from https://github.com/aws/api-models-aws/blob/5f67801665323ce243c208079783ed895324e99a/models/auto-scaling-plans/service/2018-01-06/auto-scaling-plans-2018-01-06.json#L2004-L2014 (shape `PolicyType`, lines 2004-2014 of the model file, verbatim):

```json
    "com.amazonaws.autoscalingplans#PolicyType": {
      "type": "enum",
      "members": {
        "TargetTrackingScaling": {
          "target": "smithy.api#Unit",
          "traits": {
            "smithy.api#enumValue": "TargetTrackingScaling"
          }
        }
      }
    },
```

## Options / Props

### ApplicationSource

- Kind: structure
- Represents an application source.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `CloudFormationStackARN` | string | no | pattern `^[\u0020-\uD7FF\uE000-\uFFFD\uD800\uDC00-\uDBFF\uDFFF\r\n\t]*$` | The Amazon Resource Name (ARN) of a AWS CloudFormation stack. |
| `TagFilters` | list<[TagFilter](shapes-1.md#tagfilter)> | no |  | A set of tags (up to 50). |

### ConcurrentUpdateException

- Kind: structure (error, server, HTTP 500)
- Concurrent updates caused an exception, for example, if you request an update to a scaling plan that already has a pending update.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Message` | string | no |  |  |

### CustomizedLoadMetricSpecification

- Kind: structure
- Represents a CloudWatch metric of your choosing that can be used for predictive scaling.<br>For predictive scaling to work with a customized load metric specification, AWS Auto Scaling needs access to the `Sum` and `Average` statistics that CloudWatch computes from metric data.<br>When you choose a load metric, make sure that the required `Sum` and `Average` statistics for your metric are available in CloudWatch and that they provide relevant data for predictive scaling. The `Sum` statistic must represent the total load on the resource, and the `Average` statistic must represent the average load per capacity unit of the resource. For example, there is a metric that counts the number of requests processed by your Auto Scaling group. If the `Sum` statistic represents the total request count processed by the group, then the `Average` statistic for the specified metric must represent the average request count processed by each instance of the group.<br>If you publish your own metrics, you can aggregate the data points at a given interval and then publish the aggregated data points to CloudWatch. Before AWS Auto Scaling generates the forecast, it sums up all the metric data points that occurred within each hour to match the granularity period that is used in the forecast (60 minutes).<br>For information about terminology, available metrics, or how to publish new metrics, see [Amazon CloudWatch Concepts](https://docs.aws.amazon.com/AmazonCloudWatch/latest/monitoring/cloudwatch_concepts.html) in the Amazon CloudWatch User Guide.<br>After creating your scaling plan, you can use the AWS Auto Scaling console to visualize forecasts for the specified metric. For more information, see [View Scaling Information for a Resource](https://docs.aws.amazon.com/autoscaling/plans/userguide/gs-create-scaling-plan.html#gs-view-resource) in the AWS Auto Scaling User Guide.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `MetricName` | string | yes |  | The name of the metric. |
| `Namespace` | string | yes |  | The namespace of the metric. |
| `Dimensions` | list<[MetricDimension](shapes-1.md#metricdimension)> | no |  | The dimensions of the metric.<br>Conditional: If you published your metric with dimensions, you must specify the same dimensions in your customized load metric specification. |
| `Statistic` | [MetricStatistic](shapes-1.md#metricstatistic) | yes |  | The statistic of the metric. The only valid value is `Sum`. |
| `Unit` | string | no |  | The unit of the metric. |

### CustomizedScalingMetricSpecification

- Kind: structure
- Represents a CloudWatch metric of your choosing that can be used for dynamic scaling as part of a target tracking scaling policy.<br>To create your customized scaling metric specification:<br>- Add values for each required parameter from CloudWatch. You can use an existing metric, or a new metric that you create. To use your own metric, you must first publish the metric to CloudWatch. For more information, see [Publish Custom Metrics](https://docs.aws.amazon.com/AmazonCloudWatch/latest/monitoring/publishingMetrics.html) in the Amazon CloudWatch User Guide.<br>- Choose a metric that changes proportionally with capacity. The value of the metric should increase or decrease in inverse proportion to the number of capacity units. That is, the value of the metric should decrease when capacity increases.<br>For information about terminology, available metrics, or how to publish new metrics, see [Amazon CloudWatch Concepts](https://docs.aws.amazon.com/AmazonCloudWatch/latest/monitoring/cloudwatch_concepts.html) in the Amazon CloudWatch User Guide.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `MetricName` | string | yes |  | The name of the metric. |
| `Namespace` | string | yes |  | The namespace of the metric. |
| `Dimensions` | list<[MetricDimension](shapes-1.md#metricdimension)> | no |  | The dimensions of the metric.<br>Conditional: If you published your metric with dimensions, you must specify the same dimensions in your customized scaling metric specification. |
| `Statistic` | [MetricStatistic](shapes-1.md#metricstatistic) | yes |  | The statistic of the metric. |
| `Unit` | string | no |  | The unit of the metric. |

### Datapoint

- Kind: structure
- Represents a single value in the forecast data used for predictive scaling.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Timestamp` | timestamp | no |  | The time stamp for the data point in UTC format. |
| `Value` | double | no |  | The value of the data point. |

### ForecastDataType

- Kind: enum

| Value | Description |
|---|---|
| `CapacityForecast` |  |
| `LoadForecast` |  |
| `ScheduledActionMinCapacity` |  |
| `ScheduledActionMaxCapacity` |  |

### InternalServiceException

- Kind: structure (error, server, HTTP 500)
- The service encountered an internal error.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Message` | string | no |  |  |

### InvalidNextTokenException

- Kind: structure (error, client, HTTP 400)
- The token provided is not valid.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Message` | string | no |  |  |

### LimitExceededException

- Kind: structure (error, client, HTTP 400)
- Your account exceeded a limit. This exception is thrown when a per-account resource limit is exceeded.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Message` | string | no |  |  |

### LoadMetricType

- Kind: enum

| Value | Description |
|---|---|
| `ASGTotalCPUUtilization` |  |
| `ASGTotalNetworkIn` |  |
| `ASGTotalNetworkOut` |  |
| `ALBTargetGroupRequestCount` |  |

### MetricDimension

- Kind: structure
- Represents a dimension for a customized metric.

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

### ObjectNotFoundException

- Kind: structure (error, client, HTTP 400)
- The specified object could not be found.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Message` | string | no |  |  |

### PolicyType

- Kind: enum

| Value | Description |
|---|---|
| `TargetTrackingScaling` |  |

### PredefinedLoadMetricSpecification

- Kind: structure
- Represents a predefined metric that can be used for predictive scaling.<br>After creating your scaling plan, you can use the AWS Auto Scaling console to visualize forecasts for the specified metric. For more information, see [View Scaling Information for a Resource](https://docs.aws.amazon.com/autoscaling/plans/userguide/gs-create-scaling-plan.html#gs-view-resource) in the AWS Auto Scaling User Guide.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `PredefinedLoadMetricType` | [LoadMetricType](shapes-1.md#loadmetrictype) | yes |  | The metric type. |
| `ResourceLabel` | string | no | length 1..1023 | Identifies the resource associated with the metric type. You can't specify a resource label unless the metric type is `ALBTargetGroupRequestCount` and there is a target group for an Application Load Balancer attached to the Auto Scaling group.<br>You create the resource label by appending the final portion of the load balancer ARN and the final portion of the target group ARN into a single value, separated by a forward slash (/). The format is app/\<load-balancer-name>/\<load-balancer-id>/targetgroup/\<target-group-name>/\<target-group-id>, where:<br>- app/\<load-balancer-name>/\<load-balancer-id> is the final portion of the load balancer ARN<br>- targetgroup/\<target-group-name>/\<target-group-id> is the final portion of the target group ARN.<br>This is an example: app/EC2Co-EcsEl-1TKLTMITMM0EO/f37c06a68c1748aa/targetgroup/EC2Co-Defau-LDNM7Q3ZH1ZN/6d4ea56ca2d6a18d.<br>To find the ARN for an Application Load Balancer, use the [DescribeLoadBalancers](https://docs.aws.amazon.com/elasticloadbalancing/latest/APIReference/API_DescribeLoadBalancers.html) API operation. To find the ARN for the target group, use the [DescribeTargetGroups](https://docs.aws.amazon.com/elasticloadbalancing/latest/APIReference/API_DescribeTargetGroups.html) API operation. |

### PredefinedScalingMetricSpecification

- Kind: structure
- Represents a predefined metric that can be used for dynamic scaling as part of a target tracking scaling policy.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `PredefinedScalingMetricType` | [ScalingMetricType](shapes-1.md#scalingmetrictype) | yes |  | The metric type. The `ALBRequestCountPerTarget` metric type applies only to Auto Scaling groups, Spot Fleet requests, and ECS services. |
| `ResourceLabel` | string | no | length 1..1023 | Identifies the resource associated with the metric type. You can't specify a resource label unless the metric type is `ALBRequestCountPerTarget` and there is a target group for an Application Load Balancer attached to the Auto Scaling group, Spot Fleet request, or ECS service.<br>You create the resource label by appending the final portion of the load balancer ARN and the final portion of the target group ARN into a single value, separated by a forward slash (/). The format is app/\<load-balancer-name>/\<load-balancer-id>/targetgroup/\<target-group-name>/\<target-group-id>, where:<br>- app/\<load-balancer-name>/\<load-balancer-id> is the final portion of the load balancer ARN<br>- targetgroup/\<target-group-name>/\<target-group-id> is the final portion of the target group ARN.<br>This is an example: app/EC2Co-EcsEl-1TKLTMITMM0EO/f37c06a68c1748aa/targetgroup/EC2Co-Defau-LDNM7Q3ZH1ZN/6d4ea56ca2d6a18d.<br>To find the ARN for an Application Load Balancer, use the [DescribeLoadBalancers](https://docs.aws.amazon.com/elasticloadbalancing/latest/APIReference/API_DescribeLoadBalancers.html) API operation. To find the ARN for the target group, use the [DescribeTargetGroups](https://docs.aws.amazon.com/elasticloadbalancing/latest/APIReference/API_DescribeTargetGroups.html) API operation. |

### PredictiveScalingMaxCapacityBehavior

- Kind: enum

| Value | Description |
|---|---|
| `SetForecastCapacityToMaxCapacity` |  |
| `SetMaxCapacityToForecastCapacity` |  |
| `SetMaxCapacityAboveForecastCapacity` |  |

### PredictiveScalingMode

- Kind: enum

| Value | Description |
|---|---|
| `ForecastAndScale` |  |
| `ForecastOnly` |  |

### ScalableDimension

- Kind: enum

| Value | Description |
|---|---|
| `autoscaling:autoScalingGroup:DesiredCapacity` |  |
| `ecs:service:DesiredCount` |  |
| `ec2:spot-fleet-request:TargetCapacity` |  |
| `rds:cluster:ReadReplicaCount` |  |
| `dynamodb:table:ReadCapacityUnits` |  |
| `dynamodb:table:WriteCapacityUnits` |  |
| `dynamodb:index:ReadCapacityUnits` |  |
| `dynamodb:index:WriteCapacityUnits` |  |

### ScalingInstruction

- Kind: structure
- Describes a scaling instruction for a scalable resource in a scaling plan. Each scaling instruction applies to one resource.<br>AWS Auto Scaling creates target tracking scaling policies based on the scaling instructions. Target tracking scaling policies adjust the capacity of your scalable resource as required to maintain resource utilization at the target value that you specified.<br>AWS Auto Scaling also configures predictive scaling for your Amazon EC2 Auto Scaling groups using a subset of parameters, including the load metric, the scaling metric, the target value for the scaling metric, the predictive scaling mode (forecast and scale or forecast only), and the desired behavior when the forecast capacity exceeds the maximum capacity of the resource. With predictive scaling, AWS Auto Scaling generates forecasts with traffic predictions for the two days ahead and schedules scaling actions that proactively add and remove resource capacity to match the forecast.<br>Important:<br>We recommend waiting a minimum of 24 hours after creating an Auto Scaling group to configure predictive scaling. At minimum, there must be 24 hours of historical data to generate a forecast. For more information, see [Best Practices for AWS Auto Scaling](https://docs.aws.amazon.com/autoscaling/plans/userguide/gs-best-practices.html) in the AWS Auto Scaling User Guide.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `ServiceNamespace` | [ServiceNamespace](shapes-1.md#servicenamespace) | yes |  | The namespace of the AWS service. |
| `ResourceId` | string | yes | length 1..1600; pattern `^[\u0020-\uD7FF\uE000-\uFFFD\uD800\uDC00-\uDBFF\uDFFF\r\n\t]*$` | The ID of the resource. This string consists of the resource type and unique identifier.<br>- Auto Scaling group - The resource type is `autoScalingGroup` and the unique identifier is the name of the Auto Scaling group. Example: `autoScalingGroup/my-asg`.<br>- ECS service - The resource type is `service` and the unique identifier is the cluster name and service name. Example: `service/default/sample-webapp`.<br>- Spot Fleet request - The resource type is `spot-fleet-request` and the unique identifier is the Spot Fleet request ID. Example: `spot-fleet-request/sfr-73fbd2ce-aa30-494c-8788-1cee4EXAMPLE`.<br>- DynamoDB table - The resource type is `table` and the unique identifier is the resource ID. Example: `table/my-table`.<br>- DynamoDB global secondary index - The resource type is `index` and the unique identifier is the resource ID. Example: `table/my-table/index/my-table-index`.<br>- Aurora DB cluster - The resource type is `cluster` and the unique identifier is the cluster name. Example: `cluster:my-db-cluster`. |
| `ScalableDimension` | [ScalableDimension](shapes-1.md#scalabledimension) | yes |  | The scalable dimension associated with the resource.<br>- `autoscaling:autoScalingGroup:DesiredCapacity` - The desired capacity of an Auto Scaling group.<br>- `ecs:service:DesiredCount` - The desired task count of an ECS service.<br>- `ec2:spot-fleet-request:TargetCapacity` - The target capacity of a Spot Fleet request.<br>- `dynamodb:table:ReadCapacityUnits` - The provisioned read capacity for a DynamoDB table.<br>- `dynamodb:table:WriteCapacityUnits` - The provisioned write capacity for a DynamoDB table.<br>- `dynamodb:index:ReadCapacityUnits` - The provisioned read capacity for a DynamoDB global secondary index.<br>- `dynamodb:index:WriteCapacityUnits` - The provisioned write capacity for a DynamoDB global secondary index.<br>- `rds:cluster:ReadReplicaCount` - The count of Aurora Replicas in an Aurora DB cluster. Available for Aurora MySQL-compatible edition and Aurora PostgreSQL-compatible edition. |
| `MinCapacity` | integer | yes |  | The minimum capacity of the resource. |
| `MaxCapacity` | integer | yes |  | The maximum capacity of the resource. The exception to this upper limit is if you specify a non-default setting for PredictiveScalingMaxCapacityBehavior. |
| `TargetTrackingConfigurations` | list<[TargetTrackingConfiguration](shapes-1.md#targettrackingconfiguration)> | yes |  | The target tracking configurations (up to 10). Each of these structures must specify a unique scaling metric and a target value for the metric. |
| `PredefinedLoadMetricSpecification` | [PredefinedLoadMetricSpecification](shapes-1.md#predefinedloadmetricspecification) | no |  | The predefined load metric to use for predictive scaling. This parameter or a CustomizedLoadMetricSpecification is required when configuring predictive scaling, and cannot be used otherwise. |
| `CustomizedLoadMetricSpecification` | [CustomizedLoadMetricSpecification](shapes-1.md#customizedloadmetricspecification) | no |  | The customized load metric to use for predictive scaling. This parameter or a PredefinedLoadMetricSpecification is required when configuring predictive scaling, and cannot be used otherwise. |
| `ScheduledActionBufferTime` | integer | no | range 0.. | The amount of time, in seconds, to buffer the run time of scheduled scaling actions when scaling out. For example, if the forecast says to add capacity at 10:00 AM, and the buffer time is 5 minutes, then the run time of the corresponding scheduled scaling action will be 9:55 AM. The intention is to give resources time to be provisioned. For example, it can take a few minutes to launch an EC2 instance. The actual amount of time required depends on several factors, such as the size of the instance and whether there are startup scripts to complete.<br>The value must be less than the forecast interval duration of 3600 seconds (60 minutes). The default is 300 seconds.<br>Only valid when configuring predictive scaling. |
| `PredictiveScalingMaxCapacityBehavior` | [PredictiveScalingMaxCapacityBehavior](shapes-1.md#predictivescalingmaxcapacitybehavior) | no |  | Defines the behavior that should be applied if the forecast capacity approaches or exceeds the maximum capacity specified for the resource. The default value is `SetForecastCapacityToMaxCapacity`.<br>The following are possible values:<br>- `SetForecastCapacityToMaxCapacity` - AWS Auto Scaling cannot scale resource capacity higher than the maximum capacity. The maximum capacity is enforced as a hard limit.<br>- `SetMaxCapacityToForecastCapacity` - AWS Auto Scaling may scale resource capacity higher than the maximum capacity to equal but not exceed forecast capacity.<br>- `SetMaxCapacityAboveForecastCapacity` - AWS Auto Scaling may scale resource capacity higher than the maximum capacity by a specified buffer value. The intention is to give the target tracking scaling policy extra capacity if unexpected traffic occurs.<br>Only valid when configuring predictive scaling. |
| `PredictiveScalingMaxCapacityBuffer` | integer | no |  | The size of the capacity buffer to use when the forecast capacity is close to or exceeds the maximum capacity. The value is specified as a percentage relative to the forecast capacity. For example, if the buffer is 10, this means a 10 percent buffer, such that if the forecast capacity is 50, and the maximum capacity is 40, then the effective maximum capacity is 55.<br>Only valid when configuring predictive scaling. Required if the PredictiveScalingMaxCapacityBehavior is set to `SetMaxCapacityAboveForecastCapacity`, and cannot be used otherwise.<br>The range is 1-100. |
| `PredictiveScalingMode` | [PredictiveScalingMode](shapes-1.md#predictivescalingmode) | no |  | The predictive scaling mode. The default value is `ForecastAndScale`. Otherwise, AWS Auto Scaling forecasts capacity but does not create any scheduled scaling actions based on the capacity forecast. |
| `ScalingPolicyUpdateBehavior` | [ScalingPolicyUpdateBehavior](shapes-1.md#scalingpolicyupdatebehavior) | no |  | Controls whether a resource's externally created scaling policies are kept or replaced.<br>The default value is `KeepExternalPolicies`. If the parameter is set to `ReplaceExternalPolicies`, any scaling policies that are external to AWS Auto Scaling are deleted and new target tracking scaling policies created.<br>Only valid when configuring dynamic scaling.<br>Condition: The number of existing policies to be replaced must be less than or equal to 50. If there are more than 50 policies to be replaced, AWS Auto Scaling keeps all existing policies and does not create new ones. |
| `DisableDynamicScaling` | boolean | no |  | Controls whether dynamic scaling by AWS Auto Scaling is disabled. When dynamic scaling is enabled, AWS Auto Scaling creates target tracking scaling policies based on the specified target tracking configurations.<br>The default is enabled (`false`). |

### ScalingMetricType

- Kind: enum

| Value | Description |
|---|---|
| `ASGAverageCPUUtilization` |  |
| `ASGAverageNetworkIn` |  |
| `ASGAverageNetworkOut` |  |
| `DynamoDBReadCapacityUtilization` |  |
| `DynamoDBWriteCapacityUtilization` |  |
| `ECSServiceAverageCPUUtilization` |  |
| `ECSServiceAverageMemoryUtilization` |  |
| `ALBRequestCountPerTarget` |  |
| `RDSReaderAverageCPUUtilization` |  |
| `RDSReaderAverageDatabaseConnections` |  |
| `EC2SpotFleetRequestAverageCPUUtilization` |  |
| `EC2SpotFleetRequestAverageNetworkIn` |  |
| `EC2SpotFleetRequestAverageNetworkOut` |  |

### ScalingPlan

- Kind: structure
- Represents a scaling plan.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `ScalingPlanName` | string | yes | length 1..128; pattern `^[\p{Print}&&[^\|:/]]+$` | The name of the scaling plan. |
| `ScalingPlanVersion` | long | yes |  | The version number of the scaling plan. |
| `ApplicationSource` | [ApplicationSource](shapes-1.md#applicationsource) | yes |  | A CloudFormation stack or a set of tags. You can create one scaling plan per application source. |
| `ScalingInstructions` | list<[ScalingInstruction](shapes-1.md#scalinginstruction)> | yes |  | The scaling instructions. |
| `StatusCode` | [ScalingPlanStatusCode](shapes-1.md#scalingplanstatuscode) | yes |  | The status of the scaling plan.<br>- `Active` - The scaling plan is active.<br>- `ActiveWithProblems` - The scaling plan is active, but the scaling configuration for one or more resources could not be applied.<br>- `CreationInProgress` - The scaling plan is being created.<br>- `CreationFailed` - The scaling plan could not be created.<br>- `DeletionInProgress` - The scaling plan is being deleted.<br>- `DeletionFailed` - The scaling plan could not be deleted.<br>- `UpdateInProgress` - The scaling plan is being updated.<br>- `UpdateFailed` - The scaling plan could not be updated. |
| `StatusMessage` | string | no | pattern `^[\u0020-\uD7FF\uE000-\uFFFD\uD800\uDC00-\uDBFF\uDFFF\r\n\t]*$` | A simple message about the current status of the scaling plan. |
| `StatusStartTime` | timestamp | no |  | The Unix time stamp when the scaling plan entered the current status. |
| `CreationTime` | timestamp | no |  | The Unix time stamp when the scaling plan was created. |

### ScalingPlanResource

- Kind: structure
- Represents a scalable resource.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `ScalingPlanName` | string | yes | length 1..128; pattern `^[\p{Print}&&[^\|:/]]+$` | The name of the scaling plan. |
| `ScalingPlanVersion` | long | yes |  | The version number of the scaling plan. |
| `ServiceNamespace` | [ServiceNamespace](shapes-1.md#servicenamespace) | yes |  | The namespace of the AWS service. |
| `ResourceId` | string | yes | length 1..1600; pattern `^[\u0020-\uD7FF\uE000-\uFFFD\uD800\uDC00-\uDBFF\uDFFF\r\n\t]*$` | The ID of the resource. This string consists of the resource type and unique identifier.<br>- Auto Scaling group - The resource type is `autoScalingGroup` and the unique identifier is the name of the Auto Scaling group. Example: `autoScalingGroup/my-asg`.<br>- ECS service - The resource type is `service` and the unique identifier is the cluster name and service name. Example: `service/default/sample-webapp`.<br>- Spot Fleet request - The resource type is `spot-fleet-request` and the unique identifier is the Spot Fleet request ID. Example: `spot-fleet-request/sfr-73fbd2ce-aa30-494c-8788-1cee4EXAMPLE`.<br>- DynamoDB table - The resource type is `table` and the unique identifier is the resource ID. Example: `table/my-table`.<br>- DynamoDB global secondary index - The resource type is `index` and the unique identifier is the resource ID. Example: `table/my-table/index/my-table-index`.<br>- Aurora DB cluster - The resource type is `cluster` and the unique identifier is the cluster name. Example: `cluster:my-db-cluster`. |
| `ScalableDimension` | [ScalableDimension](shapes-1.md#scalabledimension) | yes |  | The scalable dimension for the resource.<br>- `autoscaling:autoScalingGroup:DesiredCapacity` - The desired capacity of an Auto Scaling group.<br>- `ecs:service:DesiredCount` - The desired task count of an ECS service.<br>- `ec2:spot-fleet-request:TargetCapacity` - The target capacity of a Spot Fleet request.<br>- `dynamodb:table:ReadCapacityUnits` - The provisioned read capacity for a DynamoDB table.<br>- `dynamodb:table:WriteCapacityUnits` - The provisioned write capacity for a DynamoDB table.<br>- `dynamodb:index:ReadCapacityUnits` - The provisioned read capacity for a DynamoDB global secondary index.<br>- `dynamodb:index:WriteCapacityUnits` - The provisioned write capacity for a DynamoDB global secondary index.<br>- `rds:cluster:ReadReplicaCount` - The count of Aurora Replicas in an Aurora DB cluster. Available for Aurora MySQL-compatible edition and Aurora PostgreSQL-compatible edition. |
| `ScalingPolicies` | list<[ScalingPolicy](shapes-1.md#scalingpolicy)> | no |  | The scaling policies. |
| `ScalingStatusCode` | [ScalingStatusCode](shapes-1.md#scalingstatuscode) | yes |  | The scaling status of the resource.<br>- `Active` - The scaling configuration is active.<br>- `Inactive` - The scaling configuration is not active because the scaling plan is being created or the scaling configuration could not be applied. Check the status message for more information.<br>- `PartiallyActive` - The scaling configuration is partially active because the scaling plan is being created or deleted or the scaling configuration could not be fully applied. Check the status message for more information. |
| `ScalingStatusMessage` | string | no | pattern `^[\u0020-\uD7FF\uE000-\uFFFD\uD800\uDC00-\uDBFF\uDFFF\r\n\t]*$` | A simple message about the current scaling status of the resource. |

### ScalingPlanStatusCode

- Kind: enum

| Value | Description |
|---|---|
| `Active` |  |
| `ActiveWithProblems` |  |
| `CreationInProgress` |  |
| `CreationFailed` |  |
| `DeletionInProgress` |  |
| `DeletionFailed` |  |
| `UpdateInProgress` |  |
| `UpdateFailed` |  |

### ScalingPolicy

- Kind: structure
- Represents a scaling policy.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `PolicyName` | string | yes | length 1..256; pattern `^\p{Print}+$` | The name of the scaling policy. |
| `PolicyType` | [PolicyType](shapes-1.md#policytype) | yes |  | The type of scaling policy. |
| `TargetTrackingConfiguration` | [TargetTrackingConfiguration](shapes-1.md#targettrackingconfiguration) | no |  | The target tracking scaling policy. Includes support for predefined or customized metrics. |

### ScalingPolicyUpdateBehavior

- Kind: enum

| Value | Description |
|---|---|
| `KeepExternalPolicies` |  |
| `ReplaceExternalPolicies` |  |

### ScalingStatusCode

- Kind: enum

| Value | Description |
|---|---|
| `Inactive` |  |
| `PartiallyActive` |  |
| `Active` |  |

### ServiceNamespace

- Kind: enum

| Value | Description |
|---|---|
| `autoscaling` |  |
| `ecs` |  |
| `ec2` |  |
| `rds` |  |
| `dynamodb` |  |

### TagFilter

- Kind: structure
- Represents a tag.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Key` | string | no | length 1..128; pattern `^[\u0020-\uD7FF\uE000-\uFFFD\uD800\uDC00-\uDBFF\uDFFF\r\n\t]*$` | The tag key. |
| `Values` | list<string> | no |  | The tag values (0 to 20). |

### TargetTrackingConfiguration

- Kind: structure
- Describes a target tracking configuration to use with AWS Auto Scaling. Used with ScalingInstruction and ScalingPolicy.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `PredefinedScalingMetricSpecification` | [PredefinedScalingMetricSpecification](shapes-1.md#predefinedscalingmetricspecification) | no |  | A predefined metric. You can specify either a predefined metric or a customized metric. |
| `CustomizedScalingMetricSpecification` | [CustomizedScalingMetricSpecification](shapes-1.md#customizedscalingmetricspecification) | no |  | A customized metric. You can specify either a predefined metric or a customized metric. |
| `TargetValue` | double | yes |  | The target value for the metric. Although this property accepts numbers of type Double, it won't accept values that are either too small or too large. Values must be in the range of -2^360 to 2^360. |
| `DisableScaleIn` | boolean | no |  | Indicates whether scale in by the target tracking scaling policy is disabled. If the value is `true`, scale in is disabled and the target tracking scaling policy doesn't remove capacity from the scalable resource. Otherwise, scale in is enabled and the target tracking scaling policy can remove capacity from the scalable resource.<br>The default value is `false`. |
| `ScaleOutCooldown` | integer | no |  | The amount of time, in seconds, to wait for a previous scale-out activity to take effect. This property is not used if the scalable resource is an Auto Scaling group.<br>With the scale-out cooldown period, the intention is to continuously (but not excessively) scale out. After Auto Scaling successfully scales out using a target tracking scaling policy, it starts to calculate the cooldown time. The scaling policy won't increase the desired capacity again unless either a larger scale out is triggered or the cooldown period ends. |
| `ScaleInCooldown` | integer | no |  | The amount of time, in seconds, after a scale-in activity completes before another scale-in activity can start. This property is not used if the scalable resource is an Auto Scaling group.<br>With the scale-in cooldown period, the intention is to scale in conservatively to protect your application’s availability, so scale-in activities are blocked until the cooldown period has expired. However, if another alarm triggers a scale-out activity during the scale-in cooldown period, Auto Scaling scales out the target immediately. In this case, the scale-in cooldown period stops and doesn't complete. |
| `EstimatedInstanceWarmup` | integer | no |  | The estimated time, in seconds, until a newly launched instance can contribute to the CloudWatch metrics. This value is used only if the resource is an Auto Scaling group. |

### ValidationException

- Kind: structure (error, client, HTTP 400)
- An exception was thrown for a validation issue. Review the parameters provided.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Message` | string | no |  |  |

## Notes

- Source: https://github.com/aws/api-models-aws/blob/5f67801665323ce243c208079783ed895324e99a/models/auto-scaling-plans/service/2018-01-06/auto-scaling-plans-2018-01-06.json (api-models-aws commit `5f67801665323ce243c208079783ed895324e99a`, 2026-11-30).

## Related

- [README](README.md)
