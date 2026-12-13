---
source: https://github.com/aws/api-models-aws/blob/5f67801665323ce243c208079783ed895324e99a/models/auto-scaling/service/2011-01-01/auto-scaling-2011-01-01.json
---

# Auto Scaling operations (auto-scaling) (part 2/3)

## Signature / Usage

Operations of `auto-scaling` (sdkId `Auto Scaling`, protocol `awsQuery`), from the Smithy model. Nested types link to `shapes-N.md`.

## Options / Props

### `DescribeMetricCollectionTypes`

- Describes the available CloudWatch metrics for Amazon EC2 Auto Scaling.
- HTTP: `POST /` with `Action=DescribeMetricCollectionTypes`
- CLI: `aws autoscaling describe-metric-collection-types`
- boto3: `describe_metric_collection_types` (client `autoscaling`)
- IAM actions: `autoscaling:DescribeMetricCollectionTypes`

Request: none

Response (`DescribeMetricCollectionTypesAnswer`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `Metrics` | list<[MetricCollectionType](shapes-1.md#metriccollectiontype)> |  | The metrics. |
| `Granularities` | list<[MetricGranularityType](shapes-1.md#metricgranularitytype)> |  | The granularities for the metrics. |

Errors: [`ResourceContentionFault`](shapes-1.md#resourcecontentionfault)

Example from the model (`smithy.api#examples` of `DescribeMetricCollectionTypes`, lines 5318-5354 of the model file, verbatim): To describe the Auto Scaling metric collection types

```json
          {
            "title": "To describe the Auto Scaling metric collection types",
            "documentation": "This example describes the available metric collection types.",
            "output": {
              "Metrics": [
                {
                  "Metric": "GroupMinSize"
                },
                {
                  "Metric": "GroupMaxSize"
                },
                {
                  "Metric": "GroupDesiredCapacity"
                },
                {
                  "Metric": "GroupInServiceInstances"
                },
                {
                  "Metric": "GroupPendingInstances"
                },
                {
                  "Metric": "GroupTerminatingInstances"
                },
                {
                  "Metric": "GroupStandbyInstances"
                },
                {
                  "Metric": "GroupTotalInstances"
                }
              ],
              "Granularities": [
                {
                  "Granularity": "1Minute"
                }
              ]
            }
          }
```

### `DescribeNotificationConfigurations`

- Gets information about the Amazon SNS notifications that are configured for one or more Auto Scaling groups.
- HTTP: `POST /` with `Action=DescribeNotificationConfigurations`
- CLI: `aws autoscaling describe-notification-configurations`
- boto3: `describe_notification_configurations` (client `autoscaling`)
- IAM actions: `autoscaling:DescribeNotificationConfigurations`
- Paginated: inputToken `NextToken`, outputToken `NextToken`, items `NotificationConfigurations`, pageSize `MaxRecords`

Request (`DescribeNotificationConfigurationsType`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `AutoScalingGroupNames` | list<string> | no |  | The name of the Auto Scaling group. |
| `IncludeManagedResources` | boolean | no |  | Specifies whether to include notification configurations for managed Auto Scaling groups in the response. When set to `true` (default), the response includes notification configurations for managed Auto Scaling groups. |
| `NextToken` | string | no | pattern `^[\u0020-\uD7FF\uE000-\uFFFD\uD800\uDC00-\uDBFF\uDFFF\r\n\t]*$` | The token for the next set of items to return. (You received this token from a previous call.) |
| `MaxRecords` | integer | no |  | The maximum number of items to return with this call. The default value is `50` and the maximum value is `100`.<br>A response can contain fewer items than the value specified by `MaxRecords`, even when more items are available. To retrieve the additional items, use the `NextToken` value in a subsequent call rather than relying on the number of items in the response. |

Response (`DescribeNotificationConfigurationsAnswer`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `NotificationConfigurations` | list<[NotificationConfiguration](shapes-1.md#notificationconfiguration)> |  | The notification configurations. |
| `NextToken` | string | pattern `^[\u0020-\uD7FF\uE000-\uFFFD\uD800\uDC00-\uDBFF\uDFFF\r\n\t]*$` | A string that indicates that the response contains more items than can be returned in a single response. To receive additional items, specify this string for the `NextToken` value when requesting the next set of items. This value is null when there are no more items to return. |

Errors: [`InvalidNextToken`](shapes-1.md#invalidnexttoken), [`ResourceContentionFault`](shapes-1.md#resourcecontentionfault)

Example from the model (`smithy.api#examples` of `DescribeNotificationConfigurations`, lines 5394-5416 of the model file, verbatim): To describe Auto Scaling notification configurations

```json
          {
            "title": "To describe Auto Scaling notification configurations",
            "documentation": "This example describes the notification configurations for the specified Auto Scaling group.",
            "input": {
              "AutoScalingGroupNames": [
                "my-auto-scaling-group"
              ]
            },
            "output": {
              "NotificationConfigurations": [
                {
                  "AutoScalingGroupName": "my-auto-scaling-group",
                  "NotificationType": "autoscaling:TEST_NOTIFICATION",
                  "TopicARN": "arn:aws:sns:us-west-2:123456789012:my-sns-topic-2"
                },
                {
                  "AutoScalingGroupName": "my-auto-scaling-group",
                  "NotificationType": "autoscaling:TEST_NOTIFICATION",
                  "TopicARN": "arn:aws:sns:us-west-2:123456789012:my-sns-topic"
                }
              ]
            }
          }
```

### `DescribePolicies`

- Gets information about the scaling policies in the account and Region.
- HTTP: `POST /` with `Action=DescribePolicies`
- CLI: `aws autoscaling describe-policies`
- boto3: `describe_policies` (client `autoscaling`)
- IAM actions: `autoscaling:DescribePolicies`
- Paginated: inputToken `NextToken`, outputToken `NextToken`, items `ScalingPolicies`, pageSize `MaxRecords`

Request (`DescribePoliciesType`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `AutoScalingGroupName` | string | no | length 1..255; pattern `^[\u0020-\uD7FF\uE000-\uFFFD\uD800\uDC00-\uDBFF\uDFFF\r\n\t]*$` | The name of the Auto Scaling group. |
| `PolicyNames` | list<string> | no |  | The names of one or more policies. If you omit this property, all policies are described. If a group name is provided, the results are limited to that group. If you specify an unknown policy name, it is ignored with no error.<br>Array Members: Maximum number of 50 items. |
| `PolicyTypes` | list<string> | no |  | One or more policy types. The valid values are `SimpleScaling`, `StepScaling`, `TargetTrackingScaling`, and `PredictiveScaling`. |
| `IncludeManagedResources` | boolean | no |  | Specifies whether to include scaling policies for managed Auto Scaling groups in the response. When set to `true` (default), the response includes scaling policies for managed Auto Scaling groups. |
| `NextToken` | string | no | pattern `^[\u0020-\uD7FF\uE000-\uFFFD\uD800\uDC00-\uDBFF\uDFFF\r\n\t]*$` | The token for the next set of items to return. (You received this token from a previous call.) |
| `MaxRecords` | integer | no |  | The maximum number of items to be returned with each call. The default value is `50` and the maximum value is `100`.<br>A response can contain fewer items than the value specified by `MaxRecords`, even when more items are available. To retrieve the additional items, use the `NextToken` value in a subsequent call rather than relying on the number of items in the response. |

Response (`PoliciesType`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `ScalingPolicies` | list<[ScalingPolicy](shapes-1.md#scalingpolicy)> |  | The scaling policies. |
| `NextToken` | string | pattern `^[\u0020-\uD7FF\uE000-\uFFFD\uD800\uDC00-\uDBFF\uDFFF\r\n\t]*$` | A string that indicates that the response contains more items than can be returned in a single response. To receive additional items, specify this string for the `NextToken` value when requesting the next set of items. This value is null when there are no more items to return. |

Errors: [`InvalidNextToken`](shapes-1.md#invalidnexttoken), [`ResourceContentionFault`](shapes-1.md#resourcecontentionfault), [`ServiceLinkedRoleFailure`](shapes-1.md#servicelinkedrolefailure)

Example from the model (`smithy.api#examples` of `DescribePolicies`, lines 5496-5524 of the model file, verbatim): To describe scaling policies

```json
          {
            "title": "To describe scaling policies",
            "documentation": "This example describes the policies for the specified Auto Scaling group.",
            "input": {
              "AutoScalingGroupName": "my-auto-scaling-group"
            },
            "output": {
              "ScalingPolicies": [
                {
                  "PolicyName": "ScaleIn",
                  "AutoScalingGroupName": "my-auto-scaling-group",
                  "PolicyARN": "arn:aws:autoscaling:us-west-2:123456789012:scalingPolicy:2233f3d7-6290-403b-b632-93c553560106:autoScalingGroupName/my-auto-scaling-group:policyName/ScaleIn",
                  "AdjustmentType": "ChangeInCapacity",
                  "Alarms": [],
                  "ScalingAdjustment": -1
                },
                {
                  "PolicyName": "ScalePercentChange",
                  "MinAdjustmentStep": 2,
                  "AutoScalingGroupName": "my-auto-scaling-group",
                  "PolicyARN": "arn:aws:autoscaling:us-west-2:123456789012:scalingPolicy:2b435159-cf77-4e89-8c0e-d63b497baad7:autoScalingGroupName/my-auto-scaling-group:policyName/ScalePercentChange",
                  "Cooldown": 60,
                  "AdjustmentType": "PercentChangeInCapacity",
                  "Alarms": [],
                  "ScalingAdjustment": 25
                }
              ]
            }
          }
```

### `DescribeScalingActivities`

- Gets information about the scaling activities in the account and Region.<br>When scaling events occur, you see a record of the scaling activity in the scaling activities. For more information, see [Verify a scaling activity for an Auto Scaling group](https://docs.aws.amazon.com/autoscaling/ec2/userguide/as-verify-scaling-activity.html) in the Amazon EC2 Auto Scaling User Guide.<br>If the scaling event succeeds, the value of the `StatusCode` element in the response is `Successful`. If an attempt to launch instances failed, the `StatusCode` value is `Failed` or `Cancelled` and the `StatusMessage` element in the response indicates the cause of the failure. For help interpreting the `StatusMessage`, see [Troubleshooting Amazon EC2 Auto Scaling](https://docs.aws.amazon.com/autoscaling/ec2/userguide/CHAP_Troubleshooting.html) in the Amazon EC2 Auto Scaling User Guide.
- HTTP: `POST /` with `Action=DescribeScalingActivities`
- CLI: `aws autoscaling describe-scaling-activities`
- boto3: `describe_scaling_activities` (client `autoscaling`)
- IAM actions: `autoscaling:DescribeScalingActivities`
- Paginated: inputToken `NextToken`, outputToken `NextToken`, items `Activities`, pageSize `MaxRecords`

Request (`DescribeScalingActivitiesType`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `ActivityIds` | list<string> | no |  | The activity IDs of the desired scaling activities. If unknown activity IDs are requested, they are ignored with no error. Only activities started within the last six weeks can be returned regardless of the activity IDs specified. If other filters are specified with the request, only results matching all filter criteria can be returned.<br>Array Members: Maximum number of 50 IDs. |
| `AutoScalingGroupName` | string | no | length 1..255; pattern `^[\u0020-\uD7FF\uE000-\uFFFD\uD800\uDC00-\uDBFF\uDFFF\r\n\t]*$` | The name of the Auto Scaling group.<br>Important:<br>Omitting this property performs an account-wide operation, which can result in slower or timed-out requests. |
| `IncludeDeletedGroups` | boolean | no |  | Indicates whether to include scaling activity from deleted Auto Scaling groups. |
| `IncludeManagedResources` | boolean | no |  | Specifies whether to include scaling activities for managed Auto Scaling groups in the response. When set to `true` (default), the response includes scaling activities for managed Auto Scaling groups. |
| `MaxRecords` | integer | no |  | The maximum number of items to return with this call. The default value is `100` and the maximum value is `100`.<br>A response can contain fewer items than the value specified by `MaxRecords`, even when more items are available. To retrieve the additional items, use the `NextToken` value in a subsequent call rather than relying on the number of items in the response. |
| `NextToken` | string | no | pattern `^[\u0020-\uD7FF\uE000-\uFFFD\uD800\uDC00-\uDBFF\uDFFF\r\n\t]*$` | The token for the next set of items to return. (You received this token from a previous call.) |
| `Filters` | list<[Filter](shapes-1.md#filter)> | no |  | One or more filters to limit the results based on specific criteria. The following filters are supported:<br>- `StartTimeLowerBound` - The earliest scaling activities to return based on the activity start time. Scaling activities with a start time earlier than this value are not included in the results. Only activities started within the last six weeks can be returned regardless of the value specified.<br>- `StartTimeUpperBound` - The latest scaling activities to return based on the activity start time. Scaling activities with a start time later than this value are not included in the results. Only activities started within the last six weeks can be returned regardless of the value specified.<br>- `Status` - The `StatusCode` value of the scaling activity. This filter can only be used in combination with the `AutoScalingGroupName` parameter. For valid `StatusCode` values, see [Activity](https://docs.aws.amazon.com/autoscaling/ec2/APIReference/API_Activity.html) in the Amazon EC2 Auto Scaling API Reference.<br>`StartTimeLowerBound` and `StartTimeUpperBound` accept ISO 8601 formatted timestamps. Timestamps without a timezone offset are assumed to be UTC.<br>- `2000-01-18T08:15:00Z`<br>- `2000-01-18T16:15:00+08:00` |

Response (`ActivitiesType`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `Activities` | list<[Activity](shapes-1.md#activity)> |  | The scaling activities. Activities are sorted by start time. Activities still in progress are described first. |
| `NextToken` | string | pattern `^[\u0020-\uD7FF\uE000-\uFFFD\uD800\uDC00-\uDBFF\uDFFF\r\n\t]*$` | A string that indicates that the response contains more items than can be returned in a single response. To receive additional items, specify this string for the `NextToken` value when requesting the next set of items. This value is null when there are no more items to return. |

Errors: [`InvalidNextToken`](shapes-1.md#invalidnexttoken), [`ResourceContentionFault`](shapes-1.md#resourcecontentionfault)

Example from the model (`smithy.api#examples` of `DescribeScalingActivities`, lines 5594-5616 of the model file, verbatim): To describe the scaling activities for an Auto Scaling group

```json
          {
            "title": "To describe the scaling activities for an Auto Scaling group",
            "documentation": "This example describes the scaling activities for the specified Auto Scaling group.",
            "input": {
              "AutoScalingGroupName": "my-auto-scaling-group"
            },
            "output": {
              "Activities": [
                {
                  "Description": "Launching a new EC2 instance: i-4ba0837f",
                  "AutoScalingGroupName": "my-auto-scaling-group",
                  "ActivityId": "f9f2d65b-f1f2-43e7-b46d-d86756459699",
                  "Details": "details",
                  "StartTime": "2013-08-19T20:53:29.930Z",
                  "Progress": 100,
                  "EndTime": "2013-08-19T20:54:02Z",
                  "Cause": "At 2013-08-19T20:53:25Z a user request created an AutoScalingGroup changing the desired capacity from 0 to 1.  At 2013-08-19T20:53:29Z an instance was started in response to a difference between desired and actual capacity, increasing the capacity from 0 to 1.",
                  "StatusCode": "Successful",
                  "AutoScalingGroupARN": "arn:aws:autoscaling:us-east-1:123456789012:autoScalingGroup:12345678-1234-1234-1234-123456789012:autoScalingGroupName/my-auto-scaling-group"
                }
              ]
            }
          }
```

### `DescribeScalingProcessTypes`

- Describes the scaling process types for use with the [ResumeProcesses](https://docs.aws.amazon.com/autoscaling/ec2/APIReference/API_ResumeProcesses.html) and [SuspendProcesses](https://docs.aws.amazon.com/autoscaling/ec2/APIReference/API_SuspendProcesses.html) APIs.
- HTTP: `POST /` with `Action=DescribeScalingProcessTypes`
- CLI: `aws autoscaling describe-scaling-process-types`
- boto3: `describe_scaling_process_types` (client `autoscaling`)
- IAM actions: `autoscaling:DescribeScalingProcessTypes`

Request: none

Response (`ProcessesType`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `Processes` | list<[ProcessType](shapes-1.md#processtype)> |  | The names of the process types. |

Errors: [`ResourceContentionFault`](shapes-1.md#resourcecontentionfault)

Example from the model (`smithy.api#examples` of `DescribeScalingProcessTypes`, lines 5689-5720 of the model file, verbatim): To describe the Auto Scaling process types

```json
          {
            "title": "To describe the Auto Scaling process types",
            "documentation": "This example describes the Auto Scaling process types.",
            "output": {
              "Processes": [
                {
                  "ProcessName": "AZRebalance"
                },
                {
                  "ProcessName": "AddToLoadBalancer"
                },
                {
                  "ProcessName": "AlarmNotification"
                },
                {
                  "ProcessName": "HealthCheck"
                },
                {
                  "ProcessName": "Launch"
                },
                {
                  "ProcessName": "ReplaceUnhealthy"
                },
                {
                  "ProcessName": "ScheduledActions"
                },
                {
                  "ProcessName": "Terminate"
                }
              ]
            }
          }
```

### `DescribeScheduledActions`

- Gets information about the scheduled actions that haven't run or that have not reached their end time.<br>To describe the scaling activities for scheduled actions that have already run, call the [DescribeScalingActivities](https://docs.aws.amazon.com/autoscaling/ec2/APIReference/API_DescribeScalingActivities.html) API.
- HTTP: `POST /` with `Action=DescribeScheduledActions`
- CLI: `aws autoscaling describe-scheduled-actions`
- boto3: `describe_scheduled_actions` (client `autoscaling`)
- IAM actions: `autoscaling:DescribeScheduledActions`
- Paginated: inputToken `NextToken`, outputToken `NextToken`, items `ScheduledUpdateGroupActions`, pageSize `MaxRecords`

Request (`DescribeScheduledActionsType`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `AutoScalingGroupName` | string | no | length 1..255; pattern `^[\u0020-\uD7FF\uE000-\uFFFD\uD800\uDC00-\uDBFF\uDFFF\r\n\t]*$` | The name of the Auto Scaling group. |
| `ScheduledActionNames` | list<string> | no |  | The names of one or more scheduled actions. If you omit this property, all scheduled actions are described. If you specify an unknown scheduled action, it is ignored with no error.<br>Array Members: Maximum number of 50 actions. |
| `StartTime` | timestamp | no |  | The earliest scheduled start time to return. If scheduled action names are provided, this property is ignored. |
| `EndTime` | timestamp | no |  | The latest scheduled start time to return. If scheduled action names are provided, this property is ignored. |
| `IncludeManagedResources` | boolean | no |  | Specifies whether to include scheduled actions for managed Auto Scaling groups in the response. When set to `true` (default), the response includes scheduled actions for managed Auto Scaling groups. |
| `NextToken` | string | no | pattern `^[\u0020-\uD7FF\uE000-\uFFFD\uD800\uDC00-\uDBFF\uDFFF\r\n\t]*$` | The token for the next set of items to return. (You received this token from a previous call.) |
| `MaxRecords` | integer | no |  | The maximum number of items to return with this call. The default value is `50` and the maximum value is `100`.<br>A response can contain fewer items than the value specified by `MaxRecords`, even when more items are available. To retrieve the additional items, use the `NextToken` value in a subsequent call rather than relying on the number of items in the response. |

Response (`ScheduledActionsType`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `ScheduledUpdateGroupActions` | list<[ScheduledUpdateGroupAction](shapes-1.md#scheduledupdategroupaction)> |  | The scheduled actions. |
| `NextToken` | string | pattern `^[\u0020-\uD7FF\uE000-\uFFFD\uD800\uDC00-\uDBFF\uDFFF\r\n\t]*$` | A string that indicates that the response contains more items than can be returned in a single response. To receive additional items, specify this string for the `NextToken` value when requesting the next set of items. This value is null when there are no more items to return. |

Errors: [`InvalidNextToken`](shapes-1.md#invalidnexttoken), [`ResourceContentionFault`](shapes-1.md#resourcecontentionfault)

Example from the model (`smithy.api#examples` of `DescribeScheduledActions`, lines 5756-5777 of the model file, verbatim): To describe scheduled actions

```json
          {
            "title": "To describe scheduled actions",
            "documentation": "This example describes the scheduled actions for the specified Auto Scaling group.",
            "input": {
              "AutoScalingGroupName": "my-auto-scaling-group"
            },
            "output": {
              "ScheduledUpdateGroupActions": [
                {
                  "MinSize": 2,
                  "DesiredCapacity": 4,
                  "AutoScalingGroupName": "my-auto-scaling-group",
                  "MaxSize": 6,
                  "Recurrence": "30 0 1 12 0",
                  "ScheduledActionARN": "arn:aws:autoscaling:us-west-2:123456789012:scheduledUpdateGroupAction:8e86b655-b2e6-4410-8f29-b4f094d6871c:autoScalingGroupName/my-auto-scaling-group:scheduledActionName/my-scheduled-action",
                  "ScheduledActionName": "my-scheduled-action",
                  "StartTime": "2016-12-01T00:30:00Z",
                  "Time": "2016-12-01T00:30:00Z"
                }
              ]
            }
          }
```

### `DescribeTags`

- Describes the specified tags.<br>You can use filters to limit the results. For example, you can query for the tags for a specific Auto Scaling group. You can specify multiple values for a filter. A tag must match at least one of the specified values for it to be included in the results.<br>You can also specify multiple filters. The result includes information for a particular tag only if it matches all the filters. If there's no match, no special message is returned.<br>For more information, see [Tag Auto Scaling groups and instances](https://docs.aws.amazon.com/autoscaling/ec2/userguide/ec2-auto-scaling-tagging.html) in the Amazon EC2 Auto Scaling User Guide.
- HTTP: `POST /` with `Action=DescribeTags`
- CLI: `aws autoscaling describe-tags`
- boto3: `describe_tags` (client `autoscaling`)
- IAM actions: `autoscaling:DescribeTags`
- Paginated: inputToken `NextToken`, outputToken `NextToken`, items `Tags`, pageSize `MaxRecords`

Request (`DescribeTagsType`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Filters` | list<[Filter](shapes-1.md#filter)> | no |  | One or more filters to scope the tags to return. The maximum number of filters per filter type (for example, `auto-scaling-group`) is 1000. |
| `IncludeManagedResources` | boolean | no |  | Specifies whether to include tags for managed Auto Scaling groups in the response. When set to `true` (default), the response includes tags for managed Auto Scaling groups. |
| `NextToken` | string | no | pattern `^[\u0020-\uD7FF\uE000-\uFFFD\uD800\uDC00-\uDBFF\uDFFF\r\n\t]*$` | The token for the next set of items to return. (You received this token from a previous call.) |
| `MaxRecords` | integer | no |  | The maximum number of items to return with this call. The default value is `50` and the maximum value is `100`.<br>A response can contain fewer items than the value specified by `MaxRecords`, even when more items are available. To retrieve the additional items, use the `NextToken` value in a subsequent call rather than relying on the number of items in the response. |

Response (`TagsType`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `Tags` | list<[TagDescription](shapes-1.md#tagdescription)> |  | One or more tags. |
| `NextToken` | string | pattern `^[\u0020-\uD7FF\uE000-\uFFFD\uD800\uDC00-\uDBFF\uDFFF\r\n\t]*$` | A string that indicates that the response contains more items than can be returned in a single response. To receive additional items, specify this string for the `NextToken` value when requesting the next set of items. This value is null when there are no more items to return. |

Errors: [`InvalidNextToken`](shapes-1.md#invalidnexttoken), [`ResourceContentionFault`](shapes-1.md#resourcecontentionfault)

Example from the model (`smithy.api#examples` of `DescribeTags`, lines 5853-5884 of the model file, verbatim): To describe tags

```json
          {
            "title": "To describe tags",
            "documentation": "This example describes the tags for the specified Auto Scaling group.",
            "input": {
              "Filters": [
                {
                  "Values": [
                    "my-auto-scaling-group"
                  ],
                  "Name": "auto-scaling-group"
                }
              ]
            },
            "output": {
              "Tags": [
                {
                  "ResourceType": "auto-scaling-group",
                  "ResourceId": "my-auto-scaling-group",
                  "PropagateAtLaunch": true,
                  "Value": "Research",
                  "Key": "Dept"
                },
                {
                  "ResourceType": "auto-scaling-group",
                  "ResourceId": "my-auto-scaling-group",
                  "PropagateAtLaunch": true,
                  "Value": "WebServer",
                  "Key": "Role"
                }
              ]
            }
          }
```

### `DescribeTerminationPolicyTypes`

- Describes the termination policies supported by Amazon EC2 Auto Scaling.<br>For more information, see [Configure termination policies for Amazon EC2 Auto Scaling](https://docs.aws.amazon.com/autoscaling/ec2/userguide/ec2-auto-scaling-termination-policies.html) in the Amazon EC2 Auto Scaling User Guide.
- HTTP: `POST /` with `Action=DescribeTerminationPolicyTypes`
- CLI: `aws autoscaling describe-termination-policy-types`
- boto3: `describe_termination_policy_types` (client `autoscaling`)
- IAM actions: `autoscaling:DescribeTerminationPolicyTypes`

Request: none

Response (`DescribeTerminationPolicyTypesAnswer`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `TerminationPolicyTypes` | list<string> |  | The termination policies supported by Amazon EC2 Auto Scaling: `OldestInstance`, `OldestLaunchConfiguration`, `NewestInstance`, `ClosestToNextInstanceHour`, `Default`, `OldestLaunchTemplate`, and `AllocationStrategy`. |

Errors: [`ResourceContentionFault`](shapes-1.md#resourcecontentionfault)

Example from the model (`smithy.api#examples` of `DescribeTerminationPolicyTypes`, lines 5939-5951 of the model file, verbatim): To describe termination policy types

```json
          {
            "title": "To describe termination policy types",
            "documentation": "This example describes the available termination policy types.",
            "output": {
              "TerminationPolicyTypes": [
                "ClosestToNextInstanceHour",
                "Default",
                "NewestInstance",
                "OldestInstance",
                "OldestLaunchConfiguration"
              ]
            }
          }
```

### `DescribeTrafficSources`

- Gets information about the traffic sources for the specified Auto Scaling group.<br>You can optionally provide a traffic source type. If you provide a traffic source type, then the results only include that traffic source type.<br>If you do not provide a traffic source type, then the results include all the traffic sources for the specified Auto Scaling group.
- HTTP: `POST /` with `Action=DescribeTrafficSources`
- CLI: `aws autoscaling describe-traffic-sources`
- boto3: `describe_traffic_sources` (client `autoscaling`)
- IAM actions: `autoscaling:DescribeTrafficSources`
- Paginated: inputToken `NextToken`, outputToken `NextToken`, pageSize `MaxRecords`

Request (`DescribeTrafficSourcesRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `AutoScalingGroupName` | string | yes | length 1..255; pattern `^[\u0020-\uD7FF\uE000-\uFFFD\uD800\uDC00-\uDBFF\uDFFF\r\n\t]*$` | The name of the Auto Scaling group. |
| `TrafficSourceType` | string | no | length 1..255; pattern `^[\u0020-\uD7FF\uE000-\uFFFD\uD800\uDC00-\uDBFF\uDFFF\r\n\t]*$` | The traffic source type that you want to describe.<br>The following lists the valid values:<br>- `elb` if the traffic source is a Classic Load Balancer.<br>- `elbv2` if the traffic source is a Application Load Balancer, Gateway Load Balancer, or Network Load Balancer.<br>- `vpc-lattice` if the traffic source is VPC Lattice. |
| `NextToken` | string | no | pattern `^[\u0020-\uD7FF\uE000-\uFFFD\uD800\uDC00-\uDBFF\uDFFF\r\n\t]*$` | The token for the next set of items to return. (You received this token from a previous call.) |
| `MaxRecords` | integer | no |  | The maximum number of items to return with this call. The maximum value is `50`. |

Response (`DescribeTrafficSourcesResponse`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `TrafficSources` | list<[TrafficSourceState](shapes-1.md#trafficsourcestate)> |  | Information about the traffic sources. |
| `NextToken` | string | pattern `^[\u0020-\uD7FF\uE000-\uFFFD\uD800\uDC00-\uDBFF\uDFFF\r\n\t]*$` | This string indicates that the response contains more items than can be returned in a single response. To receive additional items, specify this string for the `NextToken` value when requesting the next set of items. This value is null when there are no more items to return. |

Errors: [`InvalidNextToken`](shapes-1.md#invalidnexttoken), [`ResourceContentionFault`](shapes-1.md#resourcecontentionfault)

Example from the model (`smithy.api#examples` of `DescribeTrafficSources`, lines 5985-6001 of the model file, verbatim): To describe the target groups for an Auto Scaling group

```json
          {
            "title": "To describe the target groups for an Auto Scaling group",
            "documentation": "This example describes the target groups attached to the specified Auto Scaling group.",
            "input": {
              "AutoScalingGroupName": "my-auto-scaling-group"
            },
            "output": {
              "TrafficSources": [
                {
                  "Identifier": "arn:aws:vpc-lattice:us-west-2:123456789012:targetgroup/tg-0e2f2665eEXAMPLE",
                  "State": "InService",
                  "Type": "vpc-lattice"
                }
              ],
              "NextToken": ""
            }
          }
```

### `DescribeWarmPool`

- Gets information about a warm pool and its instances.<br>For more information, see [Warm pools for Amazon EC2 Auto Scaling](https://docs.aws.amazon.com/autoscaling/ec2/userguide/ec2-auto-scaling-warm-pools.html) in the Amazon EC2 Auto Scaling User Guide.
- HTTP: `POST /` with `Action=DescribeWarmPool`
- CLI: `aws autoscaling describe-warm-pool`
- boto3: `describe_warm_pool` (client `autoscaling`)
- IAM actions: `autoscaling:DescribeWarmPool`
- Paginated: inputToken `NextToken`, outputToken `NextToken`, items `Instances`, pageSize `MaxRecords`

Request (`DescribeWarmPoolType`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `AutoScalingGroupName` | string | yes | length 1..255; pattern `^[\u0020-\uD7FF\uE000-\uFFFD\uD800\uDC00-\uDBFF\uDFFF\r\n\t]*$` | The name of the Auto Scaling group. |
| `MaxRecords` | integer | no |  | The maximum number of instances to return with this call. The maximum value is `50`. |
| `NextToken` | string | no | pattern `^[\u0020-\uD7FF\uE000-\uFFFD\uD800\uDC00-\uDBFF\uDFFF\r\n\t]*$` | The token for the next set of instances to return. (You received this token from a previous call.) |

Response (`DescribeWarmPoolAnswer`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `WarmPoolConfiguration` | [WarmPoolConfiguration](shapes-2.md#warmpoolconfiguration) |  | The warm pool configuration details. |
| `Instances` | list<[Instance](shapes-1.md#instance)> |  | The instances that are currently in the warm pool. |
| `NextToken` | string | pattern `^[\u0020-\uD7FF\uE000-\uFFFD\uD800\uDC00-\uDBFF\uDFFF\r\n\t]*$` | This string indicates that the response contains more items than can be returned in a single response. To receive additional items, specify this string for the `NextToken` value when requesting the next set of items. This value is null when there are no more items to return. |

Errors: [`InvalidNextToken`](shapes-1.md#invalidnexttoken), [`LimitExceededFault`](shapes-1.md#limitexceededfault), [`ResourceContentionFault`](shapes-1.md#resourcecontentionfault)

### `DetachInstances`

- Removes one or more instances from the specified Auto Scaling group.<br>After the instances are detached, you can manage them independent of the Auto Scaling group.<br>If you do not specify the option to decrement the desired capacity, Amazon EC2 Auto Scaling launches instances to replace the ones that are detached.<br>If there is a Classic Load Balancer attached to the Auto Scaling group, the instances are deregistered from the load balancer. If there are target groups attached to the Auto Scaling group, the instances are deregistered from the target groups.<br>For more information, see [Detach or attach instances](https://docs.aws.amazon.com/autoscaling/ec2/userguide/ec2-auto-scaling-detach-attach-instances.html) in the Amazon EC2 Auto Scaling User Guide.
- HTTP: `POST /` with `Action=DetachInstances`
- CLI: `aws autoscaling detach-instances`
- boto3: `detach_instances` (client `autoscaling`)
- IAM actions: `autoscaling:DetachInstances`

Request (`DetachInstancesQuery`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `InstanceIds` | list<string> | no |  | The IDs of the instances. You can specify up to 20 instances. |
| `AutoScalingGroupName` | string | yes | length 1..255; pattern `^[\u0020-\uD7FF\uE000-\uFFFD\uD800\uDC00-\uDBFF\uDFFF\r\n\t]*$` | The name of the Auto Scaling group. |
| `ShouldDecrementDesiredCapacity` | boolean | yes |  | Indicates whether the Auto Scaling group decrements the desired capacity value by the number of instances detached. |

Response (`DetachInstancesAnswer`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `Activities` | list<[Activity](shapes-1.md#activity)> |  | The activities related to detaching the instances from the Auto Scaling group. |

Errors: [`ResourceContentionFault`](shapes-1.md#resourcecontentionfault)

Example from the model (`smithy.api#examples` of `DetachInstances`, lines 6177-6201 of the model file, verbatim): To detach an instance from an Auto Scaling group

```json
          {
            "title": "To detach an instance from an Auto Scaling group",
            "documentation": "This example detaches the specified instance from the specified Auto Scaling group.",
            "input": {
              "InstanceIds": [
                "i-93633f9b"
              ],
              "AutoScalingGroupName": "my-auto-scaling-group",
              "ShouldDecrementDesiredCapacity": true
            },
            "output": {
              "Activities": [
                {
                  "Description": "Detaching EC2 instance: i-93633f9b",
                  "AutoScalingGroupName": "my-auto-scaling-group",
                  "ActivityId": "5091cb52-547a-47ce-a236-c9ccbc2cb2c9",
                  "Details": "details",
                  "StartTime": "2015-04-12T15:02:16.179Z",
                  "Progress": 50,
                  "Cause": "At 2015-04-12T15:02:16Z instance i-93633f9b was detached in response to a user request, shrinking the capacity from 2 to 1.",
                  "StatusCode": "InProgress"
                }
              ]
            }
          }
```

### `DetachLoadBalancerTargetGroups`

- Note:<br>This API operation is superseded by [DetachTrafficSources](https://docs.aws.amazon.com/autoscaling/ec2/APIReference/API_DetachTrafficSources.html), which can detach multiple traffic sources types. We recommend using `DetachTrafficSources` to simplify how you manage traffic sources. However, we continue to support `DetachLoadBalancerTargetGroups`. You can use both the original `DetachLoadBalancerTargetGroups` API operation and `DetachTrafficSources` on the same Auto Scaling group.<br>Detaches one or more target groups from the specified Auto Scaling group.<br>When you detach a target group, it enters the `Removing` state while deregistering the instances in the group. When all instances are deregistered, then you can no longer describe the target group using the [DescribeLoadBalancerTargetGroups](https://docs.aws.amazon.com/autoscaling/ec2/APIReference/API_DescribeLoadBalancerTargetGroups.html) API call. The instances remain running.<br>Note:<br>You can use this operation to detach target groups that were attached by using [AttachLoadBalancerTargetGroups](https://docs.aws.amazon.com/autoscaling/ec2/APIReference/API_AttachLoadBalancerTargetGroups.html), but not for target groups that were attached by using [AttachTrafficSources](https://docs.aws.amazon.com/autoscaling/ec2/APIReference/API_AttachTrafficSources.html).
- HTTP: `POST /` with `Action=DetachLoadBalancerTargetGroups`
- CLI: `aws autoscaling detach-load-balancer-target-groups`
- boto3: `detach_load_balancer_target_groups` (client `autoscaling`)
- IAM actions: `autoscaling:DetachLoadBalancerTargetGroups`

Request (`DetachLoadBalancerTargetGroupsType`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `AutoScalingGroupName` | string | yes | length 1..255; pattern `^[\u0020-\uD7FF\uE000-\uFFFD\uD800\uDC00-\uDBFF\uDFFF\r\n\t]*$` | The name of the Auto Scaling group. |
| `TargetGroupARNs` | list<string> | yes |  | The Amazon Resource Names (ARN) of the target groups. You can specify up to 10 target groups. |

Response (`DetachLoadBalancerTargetGroupsResultType`):

(no members)

Errors: [`ResourceContentionFault`](shapes-1.md#resourcecontentionfault)

Example from the model (`smithy.api#examples` of `DetachLoadBalancerTargetGroups`, lines 6259-6268 of the model file, verbatim): To detach a target group from an Auto Scaling group

```json
          {
            "title": "To detach a target group from an Auto Scaling group",
            "documentation": "This example detaches the specified target group from the specified Auto Scaling group",
            "input": {
              "AutoScalingGroupName": "my-auto-scaling-group",
              "TargetGroupARNs": [
                "arn:aws:elasticloadbalancing:us-west-2:123456789012:targetgroup/my-targets/73e2d6bc24d8a067"
              ]
            }
          }
```

### `DetachLoadBalancers`

- Note:<br>This API operation is superseded by [DetachTrafficSources](https://docs.aws.amazon.com/autoscaling/ec2/APIReference/API_DetachTrafficSources.html), which can detach multiple traffic sources types. We recommend using `DetachTrafficSources` to simplify how you manage traffic sources. However, we continue to support `DetachLoadBalancers`. You can use both the original `DetachLoadBalancers` API operation and `DetachTrafficSources` on the same Auto Scaling group.<br>Detaches one or more Classic Load Balancers from the specified Auto Scaling group.<br>This operation detaches only Classic Load Balancers. If you have Application Load Balancers, Network Load Balancers, or Gateway Load Balancers, use the [DetachLoadBalancerTargetGroups](https://docs.aws.amazon.com/autoscaling/ec2/APIReference/API_DetachLoadBalancerTargetGroups.html) API instead.<br>When you detach a load balancer, it enters the `Removing` state while deregistering the instances in the group. When all instances are deregistered, then you can no longer describe the load balancer using the [DescribeLoadBalancers](https://docs.aws.amazon.com/autoscaling/ec2/APIReference/API_DescribeLoadBalancers.html) API call. The instances remain running.
- HTTP: `POST /` with `Action=DetachLoadBalancers`
- CLI: `aws autoscaling detach-load-balancers`
- boto3: `detach_load_balancers` (client `autoscaling`)
- IAM actions: `autoscaling:DetachLoadBalancers`

Request (`DetachLoadBalancersType`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `AutoScalingGroupName` | string | yes | length 1..255; pattern `^[\u0020-\uD7FF\uE000-\uFFFD\uD800\uDC00-\uDBFF\uDFFF\r\n\t]*$` | The name of the Auto Scaling group. |
| `LoadBalancerNames` | list<string> | yes |  | The names of the load balancers. You can specify up to 10 load balancers. |

Response (`DetachLoadBalancersResultType`):

(no members)

Errors: [`ResourceContentionFault`](shapes-1.md#resourcecontentionfault)

Example from the model (`smithy.api#examples` of `DetachLoadBalancers`, lines 6313-6322 of the model file, verbatim): To detach a load balancer from an Auto Scaling group

```json
          {
            "title": "To detach a load balancer from an Auto Scaling group",
            "documentation": "This example detaches the specified load balancer from the specified Auto Scaling group.",
            "input": {
              "AutoScalingGroupName": "my-auto-scaling-group",
              "LoadBalancerNames": [
                "my-load-balancer"
              ]
            }
          }
```

### `DetachTrafficSources`

- Detaches one or more traffic sources from the specified Auto Scaling group.<br>When you detach a traffic source, it enters the `Removing` state while deregistering the instances in the group. When all instances are deregistered, then you can no longer describe the traffic source using the [DescribeTrafficSources](https://docs.aws.amazon.com/autoscaling/ec2/APIReference/API_DescribeTrafficSources.html) API call. The instances continue to run.
- HTTP: `POST /` with `Action=DetachTrafficSources`
- CLI: `aws autoscaling detach-traffic-sources`
- boto3: `detach_traffic_sources` (client `autoscaling`)
- IAM actions: `autoscaling:DetachTrafficSources`

Request (`DetachTrafficSourcesType`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `AutoScalingGroupName` | string | yes | length 1..255; pattern `^[\u0020-\uD7FF\uE000-\uFFFD\uD800\uDC00-\uDBFF\uDFFF\r\n\t]*$` | The name of the Auto Scaling group. |
| `TrafficSources` | list<[TrafficSourceIdentifier](shapes-1.md#trafficsourceidentifier)> | yes |  | The unique identifiers of one or more traffic sources. You can specify up to 10 traffic sources. |

Response (`DetachTrafficSourcesResultType`):

(no members)

Errors: [`ResourceContentionFault`](shapes-1.md#resourcecontentionfault)

Example from the model (`smithy.api#examples` of `DetachTrafficSources`, lines 6367-6379 of the model file, verbatim): To detach a target group from an Auto Scaling group

```json
          {
            "title": "To detach a target group from an Auto Scaling group",
            "documentation": "This example detaches the specified target group from the specified Auto Scaling group.",
            "input": {
              "AutoScalingGroupName": "my-auto-scaling-group",
              "TrafficSources": [
                {
                  "Identifier": "arn:aws:elasticloadbalancing:us-west-2:123456789012:targetgroup/my-targets/73e2d6bc24d8a067"
                }
              ]
            },
            "output": {}
          }
```

### `DisableMetricsCollection`

- Disables group metrics collection for the specified Auto Scaling group.
- HTTP: `POST /` with `Action=DisableMetricsCollection`
- CLI: `aws autoscaling disable-metrics-collection`
- boto3: `disable_metrics_collection` (client `autoscaling`)
- IAM actions: `autoscaling:DisableMetricsCollection`

Request (`DisableMetricsCollectionQuery`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `AutoScalingGroupName` | string | yes | length 1..255; pattern `^[\u0020-\uD7FF\uE000-\uFFFD\uD800\uDC00-\uDBFF\uDFFF\r\n\t]*$` | The name of the Auto Scaling group. |
| `Metrics` | list<string> | no |  | Identifies the metrics to disable.<br>You can specify one or more of the following metrics:<br>- `GroupMinSize`<br>- `GroupMaxSize`<br>- `GroupDesiredCapacity`<br>- `GroupInServiceInstances`<br>- `GroupPendingInstances`<br>- `GroupStandbyInstances`<br>- `GroupTerminatingInstances`<br>- `GroupTotalInstances`<br>- `GroupInServiceCapacity`<br>- `GroupPendingCapacity`<br>- `GroupStandbyCapacity`<br>- `GroupTerminatingCapacity`<br>- `GroupTotalCapacity`<br>- `WarmPoolDesiredCapacity`<br>- `WarmPoolWarmedCapacity`<br>- `WarmPoolPendingCapacity`<br>- `WarmPoolTerminatingCapacity`<br>- `WarmPoolTotalCapacity`<br>- `GroupAndWarmPoolDesiredCapacity`<br>- `GroupAndWarmPoolTotalCapacity`<br>If you omit this property, all metrics are disabled.<br>For more information, see [Amazon CloudWatch metrics for Amazon EC2 Auto Scaling](https://docs.aws.amazon.com/autoscaling/ec2/userguide/ec2-auto-scaling-metrics.html) in the Amazon EC2 Auto Scaling User Guide. |

Response: none

Errors: [`ResourceContentionFault`](shapes-1.md#resourcecontentionfault)

Example from the model (`smithy.api#examples` of `DisableMetricsCollection`, lines 6424-6433 of the model file, verbatim): To disable metrics collection for an Auto Scaling group

```json
          {
            "title": "To disable metrics collection for an Auto Scaling group",
            "documentation": "This example disables collecting data for the GroupDesiredCapacity metric for the specified Auto Scaling group.",
            "input": {
              "AutoScalingGroupName": "my-auto-scaling-group",
              "Metrics": [
                "GroupDesiredCapacity"
              ]
            }
          }
```

### `EnableMetricsCollection`

- Enables group metrics collection for the specified Auto Scaling group.<br>You can use these metrics to track changes in an Auto Scaling group and to set alarms on threshold values. You can view group metrics using the Amazon EC2 Auto Scaling console or the CloudWatch console. For more information, see [Monitor CloudWatch metrics for your Auto Scaling groups and instances](https://docs.aws.amazon.com/autoscaling/ec2/userguide/ec2-auto-scaling-cloudwatch-monitoring.html) in the Amazon EC2 Auto Scaling User Guide.
- HTTP: `POST /` with `Action=EnableMetricsCollection`
- CLI: `aws autoscaling enable-metrics-collection`
- boto3: `enable_metrics_collection` (client `autoscaling`)
- IAM actions: `autoscaling:EnableMetricsCollection`

Request (`EnableMetricsCollectionQuery`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `AutoScalingGroupName` | string | yes | length 1..255; pattern `^[\u0020-\uD7FF\uE000-\uFFFD\uD800\uDC00-\uDBFF\uDFFF\r\n\t]*$` | The name of the Auto Scaling group. |
| `Metrics` | list<string> | no |  | Identifies the metrics to enable.<br>You can specify one or more of the following metrics:<br>- `GroupMinSize`<br>- `GroupMaxSize`<br>- `GroupDesiredCapacity`<br>- `GroupInServiceInstances`<br>- `GroupPendingInstances`<br>- `GroupStandbyInstances`<br>- `GroupTerminatingInstances`<br>- `GroupTotalInstances`<br>- `GroupInServiceCapacity`<br>- `GroupPendingCapacity`<br>- `GroupStandbyCapacity`<br>- `GroupTerminatingCapacity`<br>- `GroupTotalCapacity`<br>- `WarmPoolDesiredCapacity`<br>- `WarmPoolWarmedCapacity`<br>- `WarmPoolPendingCapacity`<br>- `WarmPoolTerminatingCapacity`<br>- `WarmPoolTotalCapacity`<br>- `GroupAndWarmPoolDesiredCapacity`<br>- `GroupAndWarmPoolTotalCapacity`<br>If you specify `Granularity` and don't specify any metrics, all metrics are enabled.<br>For more information, see [Amazon CloudWatch metrics for Amazon EC2 Auto Scaling](https://docs.aws.amazon.com/autoscaling/ec2/userguide/ec2-auto-scaling-metrics.html) in the Amazon EC2 Auto Scaling User Guide. |
| `Granularity` | string | yes | length 1..255; pattern `^[\u0020-\uD7FF\uE000-\uFFFD\uD800\uDC00-\uDBFF\uDFFF\r\n\t]*$` | The frequency at which Amazon EC2 Auto Scaling sends aggregated data to CloudWatch. The only valid value is `1Minute`. |

Response: none

Errors: [`ResourceContentionFault`](shapes-1.md#resourcecontentionfault)

Example from the model (`smithy.api#examples` of `EnableMetricsCollection`, lines 6548-6555 of the model file, verbatim): To enable metrics collection for an Auto Scaling group

```json
          {
            "title": "To enable metrics collection for an Auto Scaling group",
            "documentation": "This example enables data collection for the specified Auto Scaling group.",
            "input": {
              "AutoScalingGroupName": "my-auto-scaling-group",
              "Granularity": "1Minute"
            }
          }
```

### `EnterStandby`

- Moves the specified instances into the standby state.<br>If you choose to decrement the desired capacity of the Auto Scaling group, the instances can enter standby as long as the desired capacity of the Auto Scaling group after the instances are placed into standby is equal to or greater than the minimum capacity of the group.<br>If you choose not to decrement the desired capacity of the Auto Scaling group, the Auto Scaling group launches new instances to replace the instances on standby.<br>For more information, see [Temporarily removing instances from your Auto Scaling group](https://docs.aws.amazon.com/autoscaling/ec2/userguide/as-enter-exit-standby.html) in the Amazon EC2 Auto Scaling User Guide.
- HTTP: `POST /` with `Action=EnterStandby`
- CLI: `aws autoscaling enter-standby`
- boto3: `enter_standby` (client `autoscaling`)
- IAM actions: `autoscaling:EnterStandby`

Request (`EnterStandbyQuery`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `InstanceIds` | list<string> | no |  | The IDs of the instances. You can specify up to 20 instances. |
| `AutoScalingGroupName` | string | yes | length 1..255; pattern `^[\u0020-\uD7FF\uE000-\uFFFD\uD800\uDC00-\uDBFF\uDFFF\r\n\t]*$` | The name of the Auto Scaling group. |
| `ShouldDecrementDesiredCapacity` | boolean | yes |  | Indicates whether to decrement the desired capacity of the Auto Scaling group by the number of instances moved to `Standby` mode. |

Response (`EnterStandbyAnswer`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `Activities` | list<[Activity](shapes-1.md#activity)> |  | The activities related to moving instances into `Standby` mode. |

Errors: [`ResourceContentionFault`](shapes-1.md#resourcecontentionfault)

Example from the model (`smithy.api#examples` of `EnterStandby`, lines 6628-6652 of the model file, verbatim): To move instances into standby mode

```json
          {
            "title": "To move instances into standby mode",
            "documentation": "This example puts the specified instance into standby mode.",
            "input": {
              "InstanceIds": [
                "i-93633f9b"
              ],
              "AutoScalingGroupName": "my-auto-scaling-group",
              "ShouldDecrementDesiredCapacity": true
            },
            "output": {
              "Activities": [
                {
                  "Description": "Moving EC2 instance to Standby: i-93633f9b",
                  "AutoScalingGroupName": "my-auto-scaling-group",
                  "ActivityId": "ffa056b4-6ed3-41ba-ae7c-249dfae6eba1",
                  "Details": "details",
                  "StartTime": "2015-04-12T15:10:23.640Z",
                  "Progress": 50,
                  "Cause": "At 2015-04-12T15:10:23Z instance i-93633f9b was moved to standby in response to a user request, shrinking the capacity from 2 to 1.",
                  "StatusCode": "InProgress"
                }
              ]
            }
          }
```

### `ExecutePolicy`

- Executes the specified policy. This can be useful for testing the design of your scaling policy.
- HTTP: `POST /` with `Action=ExecutePolicy`
- CLI: `aws autoscaling execute-policy`
- boto3: `execute_policy` (client `autoscaling`)
- IAM actions: `autoscaling:ExecutePolicy`

Request (`ExecutePolicyType`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `AutoScalingGroupName` | string | no | length 1..255; pattern `^[\u0020-\uD7FF\uE000-\uFFFD\uD800\uDC00-\uDBFF\uDFFF\r\n\t]*$` | The name of the Auto Scaling group. |
| `PolicyName` | string | yes | length 1..1600; pattern `^[\u0020-\uD7FF\uE000-\uFFFD\uD800\uDC00-\uDBFF\uDFFF\r\n\t]*$` | The name or ARN of the policy. |
| `HonorCooldown` | boolean | no |  | Indicates whether Amazon EC2 Auto Scaling waits for the cooldown period to complete before executing the policy.<br>Valid only if the policy type is `SimpleScaling`. For more information, see [Scaling cooldowns for Amazon EC2 Auto Scaling](https://docs.aws.amazon.com/autoscaling/ec2/userguide/ec2-auto-scaling-scaling-cooldowns.html) in the Amazon EC2 Auto Scaling User Guide. |
| `MetricValue` | double | no |  | The metric value to compare to `BreachThreshold`. This enables you to execute a policy of type `StepScaling` and determine which step adjustment to use. For example, if the breach threshold is 50 and you want to use a step adjustment with a lower bound of 0 and an upper bound of 10, you can set the metric value to 59.<br>If you specify a metric value that doesn't correspond to a step adjustment for the policy, the call returns an error.<br>Required if the policy type is `StepScaling` and not supported otherwise. |
| `BreachThreshold` | double | no |  | The breach threshold for the alarm.<br>Required if the policy type is `StepScaling` and not supported otherwise. |

Response: none

Errors: [`ResourceContentionFault`](shapes-1.md#resourcecontentionfault), [`ScalingActivityInProgressFault`](shapes-1.md#scalingactivityinprogressfault)

Example from the model (`smithy.api#examples` of `ExecutePolicy`, lines 6738-6747 of the model file, verbatim): To execute a scaling policy

```json
          {
            "title": "To execute a scaling policy",
            "documentation": "This example executes the specified policy.",
            "input": {
              "AutoScalingGroupName": "my-auto-scaling-group",
              "PolicyName": "my-step-scale-out-policy",
              "BreachThreshold": 50.0,
              "MetricValue": 59.0
            }
          }
```

### `ExitStandby`

- Moves the specified instances out of the standby state.<br>After you put the instances back in service, the desired capacity is incremented.<br>For more information, see [Temporarily removing instances from your Auto Scaling group](https://docs.aws.amazon.com/autoscaling/ec2/userguide/as-enter-exit-standby.html) in the Amazon EC2 Auto Scaling User Guide.
- HTTP: `POST /` with `Action=ExitStandby`
- CLI: `aws autoscaling exit-standby`
- boto3: `exit_standby` (client `autoscaling`)
- IAM actions: `autoscaling:ExitStandby`

Request (`ExitStandbyQuery`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `InstanceIds` | list<string> | no |  | The IDs of the instances. You can specify up to 20 instances. |
| `AutoScalingGroupName` | string | yes | length 1..255; pattern `^[\u0020-\uD7FF\uE000-\uFFFD\uD800\uDC00-\uDBFF\uDFFF\r\n\t]*$` | The name of the Auto Scaling group. |

Response (`ExitStandbyAnswer`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `Activities` | list<[Activity](shapes-1.md#activity)> |  | The activities related to moving instances out of `Standby` mode. |

Errors: [`ResourceContentionFault`](shapes-1.md#resourcecontentionfault)

Example from the model (`smithy.api#examples` of `ExitStandby`, lines 6804-6827 of the model file, verbatim): To move instances out of standby mode

```json
          {
            "title": "To move instances out of standby mode",
            "documentation": "This example moves the specified instance out of standby mode.",
            "input": {
              "InstanceIds": [
                "i-93633f9b"
              ],
              "AutoScalingGroupName": "my-auto-scaling-group"
            },
            "output": {
              "Activities": [
                {
                  "Description": "Moving EC2 instance out of Standby: i-93633f9b",
                  "AutoScalingGroupName": "my-auto-scaling-group",
                  "ActivityId": "142928e1-a2dc-453a-9b24-b85ad6735928",
                  "Details": "details",
                  "StartTime": "2015-04-12T15:14:29.886Z",
                  "Progress": 30,
                  "Cause": "At 2015-04-12T15:14:29Z instance i-93633f9b was moved out of standby in response to a user request, increasing the capacity from 1 to 2.",
                  "StatusCode": "PreInService"
                }
              ]
            }
          }
```

### `GetPredictiveScalingForecast`

- Retrieves the forecast data for a predictive scaling policy.<br>Load forecasts are predictions of the hourly load values using historical load data from CloudWatch and an analysis of historical trends. Capacity forecasts are represented as predicted values for the minimum capacity that is needed on an hourly basis, based on the hourly load forecast.<br>A minimum of 24 hours of data is required to create the initial forecasts. However, having a full 14 days of historical data results in more accurate forecasts.<br>For more information, see [Predictive scaling for Amazon EC2 Auto Scaling](https://docs.aws.amazon.com/autoscaling/ec2/userguide/ec2-auto-scaling-predictive-scaling.html) in the Amazon EC2 Auto Scaling User Guide.
- HTTP: `POST /` with `Action=GetPredictiveScalingForecast`
- CLI: `aws autoscaling get-predictive-scaling-forecast`
- boto3: `get_predictive_scaling_forecast` (client `autoscaling`)
- IAM actions: `autoscaling:GetPredictiveScalingForecast`

Request (`GetPredictiveScalingForecastType`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `AutoScalingGroupName` | string | yes | length 1..255; pattern `^[\u0020-\uD7FF\uE000-\uFFFD\uD800\uDC00-\uDBFF\uDFFF\r\n\t]*$` | The name of the Auto Scaling group. |
| `PolicyName` | string | yes | length 1..255; pattern `^[\u0020-\uD7FF\uE000-\uFFFD\uD800\uDC00-\uDBFF\uDFFF\r\n\t]*$` | The name of the policy. |
| `StartTime` | timestamp | yes |  | The inclusive start time of the time range for the forecast data to get. At most, the date and time can be one year before the current date and time. |
| `EndTime` | timestamp | yes |  | The exclusive end time of the time range for the forecast data to get. The maximum time duration between the start and end time is 30 days.<br>Although this parameter can accept a date and time that is more than two days in the future, the availability of forecast data has limits. Amazon EC2 Auto Scaling only issues forecasts for periods of two days in advance. |

Response (`GetPredictiveScalingForecastAnswer`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `LoadForecast` | list<[LoadForecast](shapes-1.md#loadforecast)> |  | The load forecast. |
| `CapacityForecast` | [CapacityForecast](shapes-1.md#capacityforecast) |  | The capacity forecast. |
| `UpdateTime` | timestamp |  | The time the forecast was made. |

Errors: [`ResourceContentionFault`](shapes-1.md#resourcecontentionfault)

### `LaunchInstances`

- Launches a specified number of instances in an Auto Scaling group. Returns instance IDs and other details if launch is successful or error details if launch is unsuccessful.
- HTTP: `POST /` with `Action=LaunchInstances`
- CLI: `aws autoscaling launch-instances`
- boto3: `launch_instances` (client `autoscaling`)
- IAM actions: `autoscaling:LaunchInstances`

Request (`LaunchInstancesRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `AutoScalingGroupName` | string | yes | length 1..255; pattern `^[\u0020-\uD7FF\uE000-\uFFFD\uD800\uDC00-\uDBFF\uDFFF\r\n\t]*$` | The name of the Auto Scaling group to launch instances into. |
| `RequestedCapacity` | integer | yes | range 1.. | The number of instances to launch. Although this value can exceed 100 for instance weights, the actual instance count is limited to 100 instances per launch. |
| `ClientToken` | string | yes | length 1..64; pattern `^[A-Za-z0-9\-_\/]+$` | A unique, case-sensitive identifier to ensure idempotency of the request. |
| `AvailabilityZones` | list<string> | no | length 0..1 | The Availability Zones for the instance launch. Must match or be included in the Auto Scaling group's Availability Zone configuration. Either `AvailabilityZones` or `SubnetIds` must be specified for groups with multiple Availability Zone configurations. |
| `AvailabilityZoneIds` | list<string> | no | length 0..1 | A list of Availability Zone IDs where instances should be launched. Must match or be included in the group's AZ configuration. You cannot specify both AvailabilityZones and AvailabilityZoneIds. Required for multi-AZ groups, optional for single-AZ groups. |
| `SubnetIds` | list<string> | no | length 0..1 | The subnet IDs for the instance launch. Either `AvailabilityZones` or `SubnetIds` must be specified. If both are specified, the subnets must reside in the specified Availability Zones. |
| `RetryStrategy` | [RetryStrategy](shapes-1.md#retrystrategy) | no |  | Specifies whether to retry asynchronously if the synchronous launch fails. Valid values are NONE (default, no async retry) and RETRY_WITH_GROUP_CONFIGURATION (increase desired capacity and retry with group configuration). |

Response (`LaunchInstancesResult`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `AutoScalingGroupName` | string | length 1..255; pattern `^[\u0020-\uD7FF\uE000-\uFFFD\uD800\uDC00-\uDBFF\uDFFF\r\n\t]*$` | The name of the Auto Scaling group where the instances were launched. |
| `ClientToken` | string | length 1..64; pattern `^[A-Za-z0-9\-_\/]+$` | The idempotency token used for the request, either customer-specified or auto-generated. |
| `Instances` | list<[InstanceCollection](shapes-1.md#instancecollection)> |  | A list of successfully launched instances including details such as instance type, Availability Zone, subnet, lifecycle state, and instance IDs. |
| `Errors` | list<[LaunchInstancesError](shapes-1.md#launchinstanceserror)> |  | A list of errors encountered during the launch attempt including details about failed instance launches with their corresponding error codes and messages. |

Errors: [`IdempotentCallInProgressFault`](shapes-1.md#idempotentcallinprogressfault), [`IdempotentParameterMismatchError`](shapes-1.md#idempotentparametermismatcherror), [`ResourceContentionFault`](shapes-1.md#resourcecontentionfault)

### `PutAccountSetting`

- Modifies an account setting for your account. You can use this operation to opt in or opt out of features provided through account settings when permitted. Account settings give you control over features that might have backwards-incompatible changes. When Amazon EC2 Auto Scaling introduces such changes, account settings allow you to test and adopt new features. Some account settings are enforced after a specified date. This means that after the enforcement date, you can no longer modify the setting.
- HTTP: `POST /` with `Action=PutAccountSetting`
- CLI: `aws autoscaling put-account-setting`
- boto3: `put_account_setting` (client `autoscaling`)
- IAM actions: `autoscaling:PutAccountSetting`

Request (`PutAccountSettingType`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Name` | string | yes | length 1..255; pattern `^[A-Za-z0-9\-_\/]+$` | The name of the account setting to modify. Each account setting has a unique name that identifies the specific feature it controls. |
| `Value` | string | yes | length 1..255; pattern `^[A-Za-z0-9\-_\/]+$` | The value for the account setting. |

Response (`PutAccountSettingAnswer`):

(no members)

### `PutLifecycleHook`

- Creates or updates a lifecycle hook for the specified Auto Scaling group.<br>Lifecycle hooks let you create solutions that are aware of events in the Auto Scaling instance lifecycle, and then perform a custom action on instances when the corresponding lifecycle event occurs.<br>This step is a part of the procedure for adding a lifecycle hook to an Auto Scaling group:<br>- (Optional) Create a launch template or launch configuration with a user data script that runs while an instance is in a wait state due to a lifecycle hook.<br>- (Optional) Create a Lambda function and a rule that allows Amazon EventBridge to invoke your Lambda function when an instance is put into a wait state due to a lifecycle hook.<br>- (Optional) Create a notification target and an IAM role. The target can be either an Amazon SQS queue or an Amazon SNS topic. The role allows Amazon EC2 Auto Scaling to publish lifecycle notifications to the target.<br>- Create the lifecycle hook. Specify whether the hook is used when the instances launch or terminate.<br>- If you need more time, record the lifecycle action heartbeat to keep the instance in a wait state using the [RecordLifecycleActionHeartbeat](https://docs.aws.amazon.com/autoscaling/ec2/APIReference/API_RecordLifecycleActionHeartbeat.html) API call.<br>- If you finish before the timeout period ends, send a callback by using the [CompleteLifecycleAction](https://docs.aws.amazon.com/autoscaling/ec2/APIReference/API_CompleteLifecycleAction.html) API call.<br>For more information, see [Amazon EC2 Auto Scaling lifecycle hooks](https://docs.aws.amazon.com/autoscaling/ec2/userguide/lifecycle-hooks.html) in the Amazon EC2 Auto Scaling User Guide.<br>If you exceed your maximum limit of lifecycle hooks, which by default is 50 per Auto Scaling group, the call fails.<br>You can view the lifecycle hooks for an Auto Scaling group using the [DescribeLifecycleHooks](https://docs.aws.amazon.com/autoscaling/ec2/APIReference/API_DescribeLifecycleHooks.html) API call. If you are no longer using a lifecycle hook, you can delete it by calling the [DeleteLifecycleHook](https://docs.aws.amazon.com/autoscaling/ec2/APIReference/API_DeleteLifecycleHook.html) API.
- HTTP: `POST /` with `Action=PutLifecycleHook`
- CLI: `aws autoscaling put-lifecycle-hook`
- boto3: `put_lifecycle_hook` (client `autoscaling`)
- IAM actions: `autoscaling:PutLifecycleHook`, `iam:PassRole`

Request (`PutLifecycleHookType`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `LifecycleHookName` | string | yes | length 1..255; pattern `^[A-Za-z0-9\-_\/]+$` | The name of the lifecycle hook. |
| `AutoScalingGroupName` | string | yes | length 1..255; pattern `^[\u0020-\uD7FF\uE000-\uFFFD\uD800\uDC00-\uDBFF\uDFFF\r\n\t]*$` | The name of the Auto Scaling group. |
| `LifecycleTransition` | string | no |  | The lifecycle transition. For Auto Scaling groups, there are two major lifecycle transitions.<br>- To create a lifecycle hook for scale-out events, specify `autoscaling:EC2_INSTANCE_LAUNCHING`.<br>- To create a lifecycle hook for scale-in events, specify `autoscaling:EC2_INSTANCE_TERMINATING`.<br>Required for new lifecycle hooks, but optional when updating existing hooks. |
| `RoleARN` | string | no | length 1..255; pattern `^[\u0020-\uD7FF\uE000-\uFFFD\uD800\uDC00-\uDBFF\uDFFF\r\n\t]*$` | The ARN of the IAM role that allows the Auto Scaling group to publish to the specified notification target.<br>Valid only if the notification target is an Amazon SNS topic or an Amazon SQS queue. Required for new lifecycle hooks, but optional when updating existing hooks. |
| `NotificationTargetARN` | string | no | length 0..255; pattern `^[\u0020-\uD7FF\uE000-\uFFFD\uD800\uDC00-\uDBFF\uDFFF\r\n\t]*$` | The Amazon Resource Name (ARN) of the notification target that Amazon EC2 Auto Scaling uses to notify you when an instance is in a wait state for the lifecycle hook. You can specify either an Amazon SNS topic or an Amazon SQS queue.<br>If you specify an empty string, this overrides the current ARN.<br>This operation uses the JSON format when sending notifications to an Amazon SQS queue, and an email key-value pair format when sending notifications to an Amazon SNS topic.<br>When you specify a notification target, Amazon EC2 Auto Scaling sends it a test message. Test messages contain the following additional key-value pair: `"Event": "autoscaling:TEST_NOTIFICATION"`. |
| `NotificationMetadata` | string | no | length 1..4000; pattern `^[\u0009\u000A\u000D\u0020-\u007e]+$` | Additional information that you want to include any time Amazon EC2 Auto Scaling sends a message to the notification target. |
| `HeartbeatTimeout` | integer | no |  | The maximum time, in seconds, that can elapse before the lifecycle hook times out. The range is from `30` to `7200` seconds. The default value is `3600` seconds (1 hour). |
| `DefaultResult` | string | no |  | The action the Auto Scaling group takes when the lifecycle hook timeout elapses or if an unexpected failure occurs. The default value is `ABANDON`.<br>Valid values: `CONTINUE` \| `ABANDON` |

Response (`PutLifecycleHookAnswer`):

(no members)

Errors: [`LimitExceededFault`](shapes-1.md#limitexceededfault), [`ResourceContentionFault`](shapes-1.md#resourcecontentionfault)

Example from the model (`smithy.api#examples` of `PutLifecycleHook`, lines 9992-10002 of the model file, verbatim): To create a launch lifecycle hook

```json
          {
            "title": "To create a launch lifecycle hook",
            "documentation": "This example creates a lifecycle hook for instance launch.",
            "input": {
              "LifecycleHookName": "my-launch-lifecycle-hook",
              "HeartbeatTimeout": 300,
              "AutoScalingGroupName": "my-auto-scaling-group",
              "LifecycleTransition": "autoscaling:EC2_INSTANCE_LAUNCHING",
              "DefaultResult": "CONTINUE"
            }
          }
```

### `PutNotificationConfiguration`

- Configures an Auto Scaling group to send notifications when specified events take place. Subscribers to the specified topic can have messages delivered to an endpoint such as a web server or an email address.<br>This configuration overwrites any existing configuration.<br>For more information, see [Amazon SNS notification options for Amazon EC2 Auto Scaling](https://docs.aws.amazon.com/autoscaling/ec2/userguide/ec2-auto-scaling-sns-notifications.html) in the Amazon EC2 Auto Scaling User Guide.<br>If you exceed your maximum limit of SNS topics, which is 10 per Auto Scaling group, the call fails.
- HTTP: `POST /` with `Action=PutNotificationConfiguration`
- CLI: `aws autoscaling put-notification-configuration`
- boto3: `put_notification_configuration` (client `autoscaling`)
- IAM actions: `autoscaling:PutNotificationConfiguration`

Request (`PutNotificationConfigurationType`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `AutoScalingGroupName` | string | yes | length 1..255; pattern `^[\u0020-\uD7FF\uE000-\uFFFD\uD800\uDC00-\uDBFF\uDFFF\r\n\t]*$` | The name of the Auto Scaling group. |
| `TopicARN` | string | yes | length 1..255; pattern `^[\u0020-\uD7FF\uE000-\uFFFD\uD800\uDC00-\uDBFF\uDFFF\r\n\t]*$` | The Amazon Resource Name (ARN) of the Amazon SNS topic. |
| `NotificationTypes` | list<string> | yes |  | The type of event that causes the notification to be sent. To query the notification types supported by Amazon EC2 Auto Scaling, call the [DescribeAutoScalingNotificationTypes](https://docs.aws.amazon.com/autoscaling/ec2/APIReference/API_DescribeAutoScalingNotificationTypes.html) API. |

Response: none

Errors: [`LimitExceededFault`](shapes-1.md#limitexceededfault), [`ResourceContentionFault`](shapes-1.md#resourcecontentionfault), [`ServiceLinkedRoleFailure`](shapes-1.md#servicelinkedrolefailure)

Example from the model (`smithy.api#examples` of `PutNotificationConfiguration`, lines 10089-10099 of the model file, verbatim): To add an Auto Scaling notification

```json
          {
            "title": "To add an Auto Scaling notification",
            "documentation": "This example adds the specified notification to the specified Auto Scaling group.",
            "input": {
              "AutoScalingGroupName": "my-auto-scaling-group",
              "TopicARN": "arn:aws:sns:us-west-2:123456789012:my-sns-topic",
              "NotificationTypes": [
                "autoscaling:TEST_NOTIFICATION"
              ]
            }
          }
```

### `PutScalingPolicy`

- Creates or updates a scaling policy for an Auto Scaling group. Scaling policies are used to scale an Auto Scaling group based on configurable metrics. If no policies are defined, the dynamic scaling and predictive scaling features are not used.<br>For more information about using dynamic scaling, see [Target tracking scaling policies](https://docs.aws.amazon.com/autoscaling/ec2/userguide/as-scaling-target-tracking.html) and [Step and simple scaling policies](https://docs.aws.amazon.com/autoscaling/ec2/userguide/as-scaling-simple-step.html) in the Amazon EC2 Auto Scaling User Guide.<br>For more information about using predictive scaling, see [Predictive scaling for Amazon EC2 Auto Scaling](https://docs.aws.amazon.com/autoscaling/ec2/userguide/ec2-auto-scaling-predictive-scaling.html) in the Amazon EC2 Auto Scaling User Guide.<br>You can view the scaling policies for an Auto Scaling group using the [DescribePolicies](https://docs.aws.amazon.com/autoscaling/ec2/APIReference/API_DescribePolicies.html) API call. If you are no longer using a scaling policy, you can delete it by calling the [DeletePolicy](https://docs.aws.amazon.com/autoscaling/ec2/APIReference/API_DeletePolicy.html) API.
- HTTP: `POST /` with `Action=PutScalingPolicy`
- CLI: `aws autoscaling put-scaling-policy`
- boto3: `put_scaling_policy` (client `autoscaling`)
- IAM actions: `autoscaling:PutScalingPolicy`

Request (`PutScalingPolicyType`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `AutoScalingGroupName` | string | yes | length 1..255; pattern `^[\u0020-\uD7FF\uE000-\uFFFD\uD800\uDC00-\uDBFF\uDFFF\r\n\t]*$` | The name of the Auto Scaling group. |
| `PolicyName` | string | yes | length 1..255; pattern `^[\u0020-\uD7FF\uE000-\uFFFD\uD800\uDC00-\uDBFF\uDFFF\r\n\t]*$` | The name of the policy. |
| `PolicyType` | string | no | length 1..64; pattern `^[\u0020-\uD7FF\uE000-\uFFFD\uD800\uDC00-\uDBFF\uDFFF\r\n\t]*$` | One of the following policy types:<br>- `TargetTrackingScaling`<br>- `StepScaling`<br>- `SimpleScaling` (default)<br>- `PredictiveScaling` |
| `AdjustmentType` | string | no | length 1..255; pattern `^[\u0020-\uD7FF\uE000-\uFFFD\uD800\uDC00-\uDBFF\uDFFF\r\n\t]*$` | Specifies how the scaling adjustment is interpreted (for example, an absolute number or a percentage). The valid values are `ChangeInCapacity`, `ExactCapacity`, and `PercentChangeInCapacity`.<br>Required if the policy type is `StepScaling` or `SimpleScaling`. For more information, see [Scaling adjustment types](https://docs.aws.amazon.com/autoscaling/ec2/userguide/as-scaling-simple-step.html#as-scaling-adjustment) in the Amazon EC2 Auto Scaling User Guide. |
| `MinAdjustmentStep` | integer | no |  | Available for backward compatibility. Use `MinAdjustmentMagnitude` instead. |
| `MinAdjustmentMagnitude` | integer | no |  | The minimum value to scale by when the adjustment type is `PercentChangeInCapacity`. For example, suppose that you create a step scaling policy to scale out an Auto Scaling group by 25 percent and you specify a `MinAdjustmentMagnitude` of 2. If the group has 4 instances and the scaling policy is performed, 25 percent of 4 is 1. However, because you specified a `MinAdjustmentMagnitude` of 2, Amazon EC2 Auto Scaling scales out the group by 2 instances.<br>Valid only if the policy type is `StepScaling` or `SimpleScaling`. For more information, see [Scaling adjustment types](https://docs.aws.amazon.com/autoscaling/ec2/userguide/as-scaling-simple-step.html#as-scaling-adjustment) in the Amazon EC2 Auto Scaling User Guide.<br>Note:<br>Some Auto Scaling groups use instance weights. In this case, set the `MinAdjustmentMagnitude` to a value that is at least as large as your largest instance weight. |
| `ScalingAdjustment` | integer | no |  | The amount by which to scale, based on the specified adjustment type. A positive value adds to the current capacity while a negative number removes from the current capacity. For exact capacity, you must specify a non-negative value.<br>Required if the policy type is `SimpleScaling`. (Not used with any other policy type.) |
| `Cooldown` | integer | no |  | A cooldown period, in seconds, that applies to a specific simple scaling policy. When a cooldown period is specified here, it overrides the default cooldown.<br>Valid only if the policy type is `SimpleScaling`. For more information, see [Scaling cooldowns for Amazon EC2 Auto Scaling](https://docs.aws.amazon.com/autoscaling/ec2/userguide/ec2-auto-scaling-scaling-cooldowns.html) in the Amazon EC2 Auto Scaling User Guide.<br>Default: None |
| `MetricAggregationType` | string | no | length 1..32; pattern `^[\u0020-\uD7FF\uE000-\uFFFD\uD800\uDC00-\uDBFF\uDFFF\r\n\t]*$` | The aggregation type for the CloudWatch metrics. The valid values are `Minimum`, `Maximum`, and `Average`. If the aggregation type is null, the value is treated as `Average`.<br>Valid only if the policy type is `StepScaling`. |
| `StepAdjustments` | list<[StepAdjustment](shapes-1.md#stepadjustment)> | no |  | A set of adjustments that enable you to scale based on the size of the alarm breach.<br>Required if the policy type is `StepScaling`. (Not used with any other policy type.) |
| `EstimatedInstanceWarmup` | integer | no |  | Not needed if the default instance warmup is defined for the group.<br>The estimated time, in seconds, until a newly launched instance can contribute to the CloudWatch metrics. This warm-up period applies to instances launched due to a specific target tracking or step scaling policy. When a warm-up period is specified here, it overrides the default instance warmup.<br>Valid only if the policy type is `TargetTrackingScaling` or `StepScaling`.<br>Note:<br>The default is to use the value for the default instance warmup defined for the group. If default instance warmup is null, then `EstimatedInstanceWarmup` falls back to the value of default cooldown. |
| `TargetTrackingConfiguration` | [TargetTrackingConfiguration](shapes-1.md#targettrackingconfiguration) | no |  | A target tracking scaling policy. Provides support for predefined or custom metrics.<br>The following predefined metrics are available:<br>- `ASGAverageCPUUtilization`<br>- `ASGAverageCPUUtilizationHighResolution`<br>- `ASGAverageNetworkIn`<br>- `ASGAverageNetworkOut`<br>- `ALBRequestCountPerTarget`<br>If you specify `ALBRequestCountPerTarget` for the metric, you must specify the `ResourceLabel` property with the `PredefinedMetricSpecification`.<br>For more information, see [TargetTrackingConfiguration](https://docs.aws.amazon.com/autoscaling/ec2/APIReference/API_TargetTrackingConfiguration.html) in the Amazon EC2 Auto Scaling API Reference.<br>Required if the policy type is `TargetTrackingScaling`. |
| `Enabled` | boolean | no |  | Indicates whether the scaling policy is enabled or disabled. The default is enabled. For more information, see [Disable a scaling policy for an Auto Scaling group](https://docs.aws.amazon.com/autoscaling/ec2/userguide/as-enable-disable-scaling-policy.html) in the Amazon EC2 Auto Scaling User Guide. |
| `PredictiveScalingConfiguration` | [PredictiveScalingConfiguration](shapes-1.md#predictivescalingconfiguration) | no |  | A predictive scaling policy. Provides support for predefined and custom metrics.<br>Predefined metrics include CPU utilization, network in/out, and the Application Load Balancer request count.<br>For more information, see [PredictiveScalingConfiguration](https://docs.aws.amazon.com/autoscaling/ec2/APIReference/API_PredictiveScalingConfiguration.html) in the Amazon EC2 Auto Scaling API Reference.<br>Required if the policy type is `PredictiveScaling`. |

Response (`PolicyARNType`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `PolicyARN` | string | length 1..1600; pattern `^[\u0020-\uD7FF\uE000-\uFFFD\uD800\uDC00-\uDBFF\uDFFF\r\n\t]*$` | The Amazon Resource Name (ARN) of the policy. |
| `Alarms` | list<[Alarm](shapes-1.md#alarm)> |  | The CloudWatch alarms created for the target tracking scaling policy. |

Errors: [`LimitExceededFault`](shapes-1.md#limitexceededfault), [`ResourceContentionFault`](shapes-1.md#resourcecontentionfault), [`ServiceLinkedRoleFailure`](shapes-1.md#servicelinkedrolefailure)

Example from the model (`smithy.api#examples` of `PutScalingPolicy`, lines 10154-10182 of the model file, verbatim): To add a scaling policy to an Auto Scaling group

```json
          {
            "title": "To add a scaling policy to an Auto Scaling group",
            "documentation": "This example adds the specified policy to the specified Auto Scaling group.",
            "input": {
              "AutoScalingGroupName": "my-auto-scaling-group",
              "PolicyName": "alb1000-target-tracking-scaling-policy",
              "PolicyType": "TargetTrackingScaling",
              "TargetTrackingConfiguration": {
                "TargetValue": 1000.0,
                "PredefinedMetricSpecification": {
                  "PredefinedMetricType": "ALBRequestCountPerTarget",
                  "ResourceLabel": "app/my-alb/778d41231b141a0f/targetgroup/my-alb-target-group/943f017f100becff"
                }
              }
            },
            "output": {
              "PolicyARN": "arn:aws:autoscaling:us-west-2:123456789012:scalingPolicy:228f02c2-c665-4bfd-aaac-8b04080bea3c:autoScalingGroupName/my-auto-scaling-group:policyName/alb1000-target-tracking-scaling-policy",
              "Alarms": [
                {
                  "AlarmARN": "arn:aws:cloudwatch:us-west-2:123456789012:alarm:TargetTracking-my-asg-AlarmHigh-fc0e4183-23ac-497e-9992-691c9980c38e",
                  "AlarmName": "TargetTracking-my-asg-AlarmHigh-fc0e4183-23ac-497e-9992-691c9980c38e"
                },
                {
                  "AlarmARN": "arn:aws:cloudwatch:us-west-2:123456789012:alarm:TargetTracking-my-asg-AlarmLow-61a39305-ed0c-47af-bd9e-471a352ee1a2",
                  "AlarmName": "TargetTracking-my-asg-AlarmLow-61a39305-ed0c-47af-bd9e-471a352ee1a2"
                }
              ]
            }
          }
```

### `PutScheduledUpdateGroupAction`

- Creates or updates a scheduled scaling action for an Auto Scaling group.<br>For more information, see [Scheduled scaling](https://docs.aws.amazon.com/autoscaling/ec2/userguide/ec2-auto-scaling-scheduled-scaling.html) in the Amazon EC2 Auto Scaling User Guide.<br>You can view the scheduled actions for an Auto Scaling group using the [DescribeScheduledActions](https://docs.aws.amazon.com/autoscaling/ec2/APIReference/API_DescribeScheduledActions.html) API call. If you are no longer using a scheduled action, you can delete it by calling the [DeleteScheduledAction](https://docs.aws.amazon.com/autoscaling/ec2/APIReference/API_DeleteScheduledAction.html) API.<br>If you try to schedule your action in the past, Amazon EC2 Auto Scaling returns an error message.
- HTTP: `POST /` with `Action=PutScheduledUpdateGroupAction`
- CLI: `aws autoscaling put-scheduled-update-group-action`
- boto3: `put_scheduled_update_group_action` (client `autoscaling`)
- IAM actions: `autoscaling:PutScheduledUpdateGroupAction`

Request (`PutScheduledUpdateGroupActionType`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `AutoScalingGroupName` | string | yes | length 1..255; pattern `^[\u0020-\uD7FF\uE000-\uFFFD\uD800\uDC00-\uDBFF\uDFFF\r\n\t]*$` | The name of the Auto Scaling group. |
| `ScheduledActionName` | string | yes | length 1..255; pattern `^[\u0020-\uD7FF\uE000-\uFFFD\uD800\uDC00-\uDBFF\uDFFF\r\n\t]*$` | The name of this scaling action. |
| `Time` | timestamp | no |  | This property is no longer used. |
| `StartTime` | timestamp | no |  | The date and time for this action to start, in YYYY-MM-DDThh:mm:ssZ format in UTC/GMT only and in quotes (for example, `"2021-06-01T00:00:00Z"`).<br>If you specify `Recurrence` and `StartTime`, Amazon EC2 Auto Scaling performs the action at this time, and then performs the action based on the specified recurrence. |
| `EndTime` | timestamp | no |  | The date and time for the recurring schedule to end, in UTC. For example, `"2021-06-01T00:00:00Z"`. |
| `Recurrence` | string | no | length 1..255; pattern `^[\u0020-\uD7FF\uE000-\uFFFD\uD800\uDC00-\uDBFF\uDFFF\r\n\t]*$` | The recurring schedule for this action. This format consists of five fields separated by white spaces: [Minute] [Hour] [Day_of_Month] [Month_of_Year] [Day_of_Week]. The value must be in quotes (for example, `"30 0 1 1,6,12 *"`). For more information about this format, see [Crontab](http://crontab.org).<br>When `StartTime` and `EndTime` are specified with `Recurrence`, they form the boundaries of when the recurring action starts and stops.<br>Cron expressions use Universal Coordinated Time (UTC) by default. |
| `MinSize` | integer | no |  | The minimum size of the Auto Scaling group. |
| `MaxSize` | integer | no |  | The maximum size of the Auto Scaling group. |
| `DesiredCapacity` | integer | no |  | The desired capacity is the initial capacity of the Auto Scaling group after the scheduled action runs and the capacity it attempts to maintain. It can scale beyond this capacity if you add more scaling conditions.<br>Note:<br>You must specify at least one of the following properties: `MaxSize`, `MinSize`, or `DesiredCapacity`. |
| `TimeZone` | string | no | length 1..255; pattern `^[\u0020-\uD7FF\uE000-\uFFFD\uD800\uDC00-\uDBFF\uDFFF\r\n\t]*$` | Specifies the time zone for a cron expression. If a time zone is not provided, UTC is used by default.<br>Valid values are the canonical names of the IANA time zones, derived from the IANA Time Zone Database (such as `Etc/GMT+9` or `Pacific/Tahiti`). For more information, see [https://en.wikipedia.org/wiki/List_of_tz_database_time_zones](https://en.wikipedia.org/wiki/List_of_tz_database_time_zones). |

Response: none

Errors: [`AlreadyExistsFault`](shapes-1.md#alreadyexistsfault), [`LimitExceededFault`](shapes-1.md#limitexceededfault), [`ResourceContentionFault`](shapes-1.md#resourcecontentionfault)

Example from the model (`smithy.api#examples` of `PutScheduledUpdateGroupAction`, lines 10301-10313 of the model file, verbatim): To add a scheduled action to an Auto Scaling group

```json
          {
            "title": "To add a scheduled action to an Auto Scaling group",
            "documentation": "This example adds the specified scheduled action to the specified Auto Scaling group.",
            "input": {
              "AutoScalingGroupName": "my-auto-scaling-group",
              "ScheduledActionName": "my-scheduled-action",
              "StartTime": "2014-05-12T08:00:00Z",
              "EndTime": "2014-05-12T08:00:00Z",
              "MinSize": 2,
              "MaxSize": 6,
              "DesiredCapacity": 4
            }
          }
```

### `PutWarmPool`

- Creates or updates a warm pool for the specified Auto Scaling group. A warm pool is a pool of pre-initialized EC2 instances that sits alongside the Auto Scaling group. Whenever your application needs to scale out, the Auto Scaling group can draw on the warm pool to meet its new desired capacity.<br>This operation must be called from the Region in which the Auto Scaling group was created.<br>You can view the instances in the warm pool using the [DescribeWarmPool](https://docs.aws.amazon.com/autoscaling/ec2/APIReference/API_DescribeWarmPool.html) API call. If you are no longer using a warm pool, you can delete it by calling the [DeleteWarmPool](https://docs.aws.amazon.com/autoscaling/ec2/APIReference/API_DeleteWarmPool.html) API.<br>For more information, see [Warm pools for Amazon EC2 Auto Scaling](https://docs.aws.amazon.com/autoscaling/ec2/userguide/ec2-auto-scaling-warm-pools.html) in the Amazon EC2 Auto Scaling User Guide.
- HTTP: `POST /` with `Action=PutWarmPool`
- CLI: `aws autoscaling put-warm-pool`
- boto3: `put_warm_pool` (client `autoscaling`)
- IAM actions: `autoscaling:PutWarmPool`

Request (`PutWarmPoolType`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `AutoScalingGroupName` | string | yes | length 1..255; pattern `^[\u0020-\uD7FF\uE000-\uFFFD\uD800\uDC00-\uDBFF\uDFFF\r\n\t]*$` | The name of the Auto Scaling group. |
| `MaxGroupPreparedCapacity` | integer | no | range -1.. | Specifies the maximum number of instances that are allowed to be in the warm pool or in any state except `Terminated` for the Auto Scaling group. This is an optional property. Specify it only if you do not want the warm pool size to be determined by the difference between the group's maximum capacity and its desired capacity.<br>Important:<br>If a value for `MaxGroupPreparedCapacity` is not specified, Amazon EC2 Auto Scaling launches and maintains the difference between the group's maximum capacity and its desired capacity. If you specify a value for `MaxGroupPreparedCapacity`, Amazon EC2 Auto Scaling uses the difference between the `MaxGroupPreparedCapacity` and the desired capacity instead.<br>The size of the warm pool is dynamic. Only when `MaxGroupPreparedCapacity` and `MinSize` are set to the same value does the warm pool have an absolute size.<br>If the desired capacity of the Auto Scaling group is higher than the `MaxGroupPreparedCapacity`, the capacity of the warm pool is 0, unless you specify a value for `MinSize`. To remove a value that you previously set, include the property but specify -1 for the value. |
| `MinSize` | integer | no | range 0.. | Specifies the minimum number of instances to maintain in the warm pool. This helps you to ensure that there is always a certain number of warmed instances available to handle traffic spikes. Defaults to 0 if not specified. |
| `PoolState` | [WarmPoolState](shapes-2.md#warmpoolstate) | no |  | Sets the instance state to transition to after the lifecycle actions are complete. Default is `Stopped`. |
| `InstanceReusePolicy` | [InstanceReusePolicy](shapes-1.md#instancereusepolicy) | no |  | Indicates whether instances in the Auto Scaling group can be returned to the warm pool on scale in. The default is to terminate instances in the Auto Scaling group when the group scales in. |

Response (`PutWarmPoolAnswer`):

(no members)

Errors: [`InstanceRefreshInProgressFault`](shapes-1.md#instancerefreshinprogressfault), [`LimitExceededFault`](shapes-1.md#limitexceededfault), [`ResourceContentionFault`](shapes-1.md#resourcecontentionfault)

Example from the model (`smithy.api#examples` of `PutWarmPool`, lines 10408-10419 of the model file, verbatim): To create a warm pool for an Auto Scaling group

```json
          {
            "title": "To create a warm pool for an Auto Scaling group",
            "documentation": "This example creates a warm pool for the specified Auto Scaling group.",
            "input": {
              "AutoScalingGroupName": "my-auto-scaling-group",
              "MinSize": 30,
              "PoolState": "Hibernated",
              "InstanceReusePolicy": {
                "ReuseOnScaleIn": true
              }
            }
          }
```

### `RecordLifecycleActionHeartbeat`

- Records a heartbeat for the lifecycle action associated with the specified token or instance. This extends the timeout by the length of time defined using the [PutLifecycleHook](https://docs.aws.amazon.com/autoscaling/ec2/APIReference/API_PutLifecycleHook.html) API call.<br>This step is a part of the procedure for adding a lifecycle hook to an Auto Scaling group:<br>- (Optional) Create a launch template or launch configuration with a user data script that runs while an instance is in a wait state due to a lifecycle hook.<br>- (Optional) Create a Lambda function and a rule that allows Amazon EventBridge to invoke your Lambda function when an instance is put into a wait state due to a lifecycle hook.<br>- (Optional) Create a notification target and an IAM role. The target can be either an Amazon SQS queue or an Amazon SNS topic. The role allows Amazon EC2 Auto Scaling to publish lifecycle notifications to the target.<br>- Create the lifecycle hook. Specify whether the hook is used when the instances launch or terminate.<br>- If you need more time, record the lifecycle action heartbeat to keep the instance in a wait state.<br>- If you finish before the timeout period ends, send a callback by using the [CompleteLifecycleAction](https://docs.aws.amazon.com/autoscaling/ec2/APIReference/API_CompleteLifecycleAction.html) API call.<br>For more information, see [Amazon EC2 Auto Scaling lifecycle hooks](https://docs.aws.amazon.com/autoscaling/ec2/userguide/lifecycle-hooks.html) in the Amazon EC2 Auto Scaling User Guide.
- HTTP: `POST /` with `Action=RecordLifecycleActionHeartbeat`
- CLI: `aws autoscaling record-lifecycle-action-heartbeat`
- boto3: `record_lifecycle_action_heartbeat` (client `autoscaling`)
- IAM actions: `autoscaling:RecordLifecycleActionHeartbeat`

Request (`RecordLifecycleActionHeartbeatType`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `LifecycleHookName` | string | yes | length 1..255; pattern `^[A-Za-z0-9\-_\/]+$` | The name of the lifecycle hook. |
| `AutoScalingGroupName` | string | yes | length 1..1600; pattern `^[\u0020-\uD7FF\uE000-\uFFFD\uD800\uDC00-\uDBFF\uDFFF\r\n\t]*$` | The name of the Auto Scaling group. |
| `LifecycleActionToken` | string | no | length 36..36 | A token that uniquely identifies a specific lifecycle action associated with an instance. Amazon EC2 Auto Scaling sends this token to the notification target that you specified when you created the lifecycle hook. |
| `InstanceId` | string | no | length 1..19; pattern `^[\u0020-\uD7FF\uE000-\uFFFD\uD800\uDC00-\uDBFF\uDFFF\r\n\t]*$` | The ID of the instance. |

Response (`RecordLifecycleActionHeartbeatAnswer`):

(no members)

Errors: [`ResourceContentionFault`](shapes-1.md#resourcecontentionfault)

### `ResumeProcesses`

- Resumes the specified suspended auto scaling processes, or all suspended process, for the specified Auto Scaling group.<br>For more information, see [Suspend and resume Amazon EC2 Auto Scaling processes](https://docs.aws.amazon.com/autoscaling/ec2/userguide/as-suspend-resume-processes.html) in the Amazon EC2 Auto Scaling User Guide.
- HTTP: `POST /` with `Action=ResumeProcesses`
- CLI: `aws autoscaling resume-processes`
- boto3: `resume_processes` (client `autoscaling`)
- IAM actions: `autoscaling:ResumeProcesses`

Request (`ScalingProcessQuery`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `AutoScalingGroupName` | string | yes | length 1..255; pattern `^[\u0020-\uD7FF\uE000-\uFFFD\uD800\uDC00-\uDBFF\uDFFF\r\n\t]*$` | The name of the Auto Scaling group. |
| `ScalingProcesses` | list<string> | no |  | One or more of the following processes:<br>- `Launch`<br>- `Terminate`<br>- `AddToLoadBalancer`<br>- `AlarmNotification`<br>- `AZRebalance`<br>- `HealthCheck`<br>- `InstanceRefresh`<br>- `ReplaceUnhealthy`<br>- `ScheduledActions`<br>If you omit this property, all processes are specified. |

Response: none

Errors: [`ResourceContentionFault`](shapes-1.md#resourcecontentionfault), [`ResourceInUseFault`](shapes-1.md#resourceinusefault)

Example from the model (`smithy.api#examples` of `ResumeProcesses`, lines 10705-10714 of the model file, verbatim): To resume Auto Scaling processes

```json
          {
            "title": "To resume Auto Scaling processes",
            "documentation": "This example resumes the specified suspended scaling process for the specified Auto Scaling group.",
            "input": {
              "AutoScalingGroupName": "my-auto-scaling-group",
              "ScalingProcesses": [
                "AlarmNotification"
              ]
            }
          }
```

### `RollbackInstanceRefresh`

- Cancels an instance refresh that is in progress and rolls back any changes that it made. Amazon EC2 Auto Scaling replaces any instances that were replaced during the instance refresh. This restores your Auto Scaling group to the configuration that it was using before the start of the instance refresh.<br>This operation is part of the [instance refresh feature](https://docs.aws.amazon.com/autoscaling/ec2/userguide/asg-instance-refresh.html) in Amazon EC2 Auto Scaling, which helps you update instances in your Auto Scaling group after you make configuration changes.<br>A rollback is not supported in the following situations:<br>- There is no desired configuration specified for the instance refresh.<br>- The Auto Scaling group has a launch template that uses an Amazon Web Services Systems Manager parameter instead of an AMI ID for the `ImageId` property.<br>- The Auto Scaling group uses the launch template's `$Latest` or `$Default` version.<br>When you receive a successful response from this operation, Amazon EC2 Auto Scaling immediately begins replacing instances. You can check the status of this operation through the [DescribeInstanceRefreshes](https://docs.aws.amazon.com/autoscaling/ec2/APIReference/API_DescribeInstanceRefreshes.html) API operation.
- HTTP: `POST /` with `Action=RollbackInstanceRefresh`
- CLI: `aws autoscaling rollback-instance-refresh`
- boto3: `rollback_instance_refresh` (client `autoscaling`)
- IAM actions: `autoscaling:RollbackInstanceRefresh`

Request (`RollbackInstanceRefreshType`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `AutoScalingGroupName` | string | yes | length 1..255; pattern `^[\u0020-\uD7FF\uE000-\uFFFD\uD800\uDC00-\uDBFF\uDFFF\r\n\t]*$` | The name of the Auto Scaling group. |

Response (`RollbackInstanceRefreshAnswer`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `InstanceRefreshId` | string | length 1..255; pattern `^[\u0020-\uD7FF\uE000-\uFFFD\uD800\uDC00-\uDBFF\uDFFF\r\n\t]*$` | The instance refresh ID associated with the request. This is the unique ID assigned to the instance refresh when it was started. |

Errors: [`ActiveInstanceRefreshNotFoundFault`](shapes-1.md#activeinstancerefreshnotfoundfault), [`IrreversibleInstanceRefreshFault`](shapes-1.md#irreversibleinstancerefreshfault), [`LimitExceededFault`](shapes-1.md#limitexceededfault), [`ResourceContentionFault`](shapes-1.md#resourcecontentionfault)

### `SetDesiredCapacity`

- Sets the size of the specified Auto Scaling group.<br>If a scale-in activity occurs as a result of a new `DesiredCapacity` value that is lower than the current size of the group, the Auto Scaling group uses its termination policy to determine which instances to terminate.<br>For more information, see [Manual scaling](https://docs.aws.amazon.com/autoscaling/ec2/userguide/ec2-auto-scaling-scaling-manually.html) in the Amazon EC2 Auto Scaling User Guide.
- HTTP: `POST /` with `Action=SetDesiredCapacity`
- CLI: `aws autoscaling set-desired-capacity`
- boto3: `set_desired_capacity` (client `autoscaling`)
- IAM actions: `autoscaling:SetDesiredCapacity`

Request (`SetDesiredCapacityType`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `AutoScalingGroupName` | string | yes | length 1..255; pattern `^[\u0020-\uD7FF\uE000-\uFFFD\uD800\uDC00-\uDBFF\uDFFF\r\n\t]*$` | The name of the Auto Scaling group. |
| `DesiredCapacity` | integer | yes |  | The desired capacity is the initial capacity of the Auto Scaling group after this operation completes and the capacity it attempts to maintain. |
| `HonorCooldown` | boolean | no |  | Indicates whether Amazon EC2 Auto Scaling waits for the cooldown period to complete before initiating a scaling activity to set your Auto Scaling group to its new capacity. By default, Amazon EC2 Auto Scaling does not honor the cooldown period during manual scaling activities. |

Response: none

Errors: [`ResourceContentionFault`](shapes-1.md#resourcecontentionfault), [`ScalingActivityInProgressFault`](shapes-1.md#scalingactivityinprogressfault)

Example from the model (`smithy.api#examples` of `SetDesiredCapacity`, lines 11345-11353 of the model file, verbatim): To set the desired capacity for an Auto Scaling group

```json
          {
            "title": "To set the desired capacity for an Auto Scaling group",
            "documentation": "This example sets the desired capacity for the specified Auto Scaling group.",
            "input": {
              "AutoScalingGroupName": "my-auto-scaling-group",
              "DesiredCapacity": 2,
              "HonorCooldown": true
            }
          }
```

### `SetInstanceHealth`

- Sets the health status of the specified instance.<br>For more information, see [Set up a custom health check for your Auto Scaling group](https://docs.aws.amazon.com/autoscaling/ec2/userguide/set-up-a-custom-health-check.html) in the Amazon EC2 Auto Scaling User Guide.
- HTTP: `POST /` with `Action=SetInstanceHealth`
- CLI: `aws autoscaling set-instance-health`
- boto3: `set_instance_health` (client `autoscaling`)
- IAM actions: `autoscaling:SetInstanceHealth`

Request (`SetInstanceHealthQuery`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `InstanceId` | string | yes | length 1..19; pattern `^[\u0020-\uD7FF\uE000-\uFFFD\uD800\uDC00-\uDBFF\uDFFF\r\n\t]*$` | The ID of the instance. |
| `HealthStatus` | string | yes | length 1..32; pattern `^[\u0020-\uD7FF\uE000-\uFFFD\uD800\uDC00-\uDBFF\uDFFF\r\n\t]*$` | The health status of the instance. Set to `Healthy` to have the instance remain in service. Set to `Unhealthy` to have the instance be out of service. Amazon EC2 Auto Scaling terminates and replaces the unhealthy instance. |
| `ShouldRespectGracePeriod` | boolean | no |  | If the Auto Scaling group of the specified instance has a `HealthCheckGracePeriod` specified for the group, by default, this call respects the grace period. Set this to `False`, to have the call not respect the grace period associated with the group.<br>For more information about the health check grace period, see [Set the health check grace period for an Auto Scaling group](https://docs.aws.amazon.com/autoscaling/ec2/userguide/health-check-grace-period.html) in the Amazon EC2 Auto Scaling User Guide. |

Response: none

Errors: [`ResourceContentionFault`](shapes-1.md#resourcecontentionfault)

Example from the model (`smithy.api#examples` of `SetInstanceHealth`, lines 11400-11407 of the model file, verbatim): To set the health status of an instance

```json
          {
            "title": "To set the health status of an instance",
            "documentation": "This example sets the health status of the specified instance to Unhealthy.",
            "input": {
              "InstanceId": "i-93633f9b",
              "HealthStatus": "Unhealthy"
            }
          }
```

### `SetInstanceProtection`

- Updates the instance protection settings of the specified instances. This operation cannot be called on instances in a warm pool.<br>For more information, see [Use instance scale-in protection](https://docs.aws.amazon.com/autoscaling/ec2/userguide/ec2-auto-scaling-instance-protection.html) in the Amazon EC2 Auto Scaling User Guide.<br>If you exceed your maximum limit of instance IDs, which is 50 per Auto Scaling group, the call fails.
- HTTP: `POST /` with `Action=SetInstanceProtection`
- CLI: `aws autoscaling set-instance-protection`
- boto3: `set_instance_protection` (client `autoscaling`)
- IAM actions: `autoscaling:SetInstanceProtection`

Request (`SetInstanceProtectionQuery`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `InstanceIds` | list<string> | yes |  | One or more instance IDs. You can specify up to 50 instances. |
| `AutoScalingGroupName` | string | yes | length 1..255; pattern `^[\u0020-\uD7FF\uE000-\uFFFD\uD800\uDC00-\uDBFF\uDFFF\r\n\t]*$` | The name of the Auto Scaling group. |
| `ProtectedFromScaleIn` | boolean | yes |  | Indicates whether the instance is protected from termination by Amazon EC2 Auto Scaling when scaling in. |

Response (`SetInstanceProtectionAnswer`):

(no members)

Errors: [`LimitExceededFault`](shapes-1.md#limitexceededfault), [`ResourceContentionFault`](shapes-1.md#resourcecontentionfault)

Example from the model (`smithy.api#examples` of `SetInstanceProtection`, lines 11457-11467 of the model file, verbatim): To enable instance protection for an instance

```json
          {
            "title": "To enable instance protection for an instance",
            "documentation": "This example enables instance protection for the specified instance.",
            "input": {
              "InstanceIds": [
                "i-93633f9b"
              ],
              "AutoScalingGroupName": "my-auto-scaling-group",
              "ProtectedFromScaleIn": true
            }
          },
```

Example from the model (`smithy.api#examples` of `SetInstanceProtection`, lines 11468-11478 of the model file, verbatim): To disable instance protection for an instance

```json
          {
            "title": "To disable instance protection for an instance",
            "documentation": "This example disables instance protection for the specified instance.",
            "input": {
              "InstanceIds": [
                "i-93633f9b"
              ],
              "AutoScalingGroupName": "my-auto-scaling-group",
              "ProtectedFromScaleIn": false
            }
          }
```

## Notes

- Source: https://github.com/aws/api-models-aws/blob/5f67801665323ce243c208079783ed895324e99a/models/auto-scaling/service/2011-01-01/auto-scaling-2011-01-01.json (api-models-aws commit `5f67801665323ce243c208079783ed895324e99a`, 2026-11-30). Generated from the Smithy JSON AST; descriptions are the model's `smithy.api#documentation` converted from HTML (paragraphs and list items joined with `<br>`).
- Source: https://docs.aws.amazon.com/service-authorization/latest/reference/list_autoscaling.html (Service Authorization Reference, retrieved 2026-12-01 as the Markdown twin https://docs.aws.amazon.com/service-authorization/latest/reference/full.md; CC BY-SA 4.0). IAM actions are the "IAM action" entries of the operation in the section "API operations defined by ..."; "not listed" means the documentation does not map the operation.
- Source: https://github.com/boto/botocore/blob/ba3471b9469e977642d72aea8df476b4dd26b2d1/botocore/data/autoscaling/2011-01-01/service-2.json (botocore 1.44.15: tag object `5fcd9d76a0711fdd02f93b0a402971921fdc2d9d`, commit `ba3471b9469e977642d72aea8df476b4dd26b2d1`; Apache-2.0). boto3 method names are botocore's `xform_name(operation, "_")` for operations present in that file.
- Not published: none for this service. The Service Authorization Reference JSON is used only for a local cross-check (it states no license); it maps no operation that the documentation leaves unmapped.
- 1 official example(s) of the operations on this page are not shown: the secret-pattern gate matched a value that is neither one of the documented AWS example credentials on its allowlist nor a value containing the uppercase placeholder marker `EXAMPLE`.
- Source: https://docs.aws.amazon.com/cli/latest/reference/autoscaling/index.html (AWS CLI v2 command reference 2.42.7, retrieved 2026-12-01). CLI commands are shown only when the reference lists them.

## Related

- [README](README.md)
