---
source: https://github.com/aws/api-models-aws/blob/5f67801665323ce243c208079783ed895324e99a/models/auto-scaling/service/2011-01-01/auto-scaling-2011-01-01.json
---

# Auto Scaling operations (auto-scaling) (part 3/3)

## Signature / Usage

Operations of `auto-scaling` (sdkId `Auto Scaling`, protocol `awsQuery`), from the Smithy model. Nested types link to `shapes-N.md`.

## Options / Props

### `StartInstanceRefresh`

- Starts an instance refresh.<br>This operation is part of the [instance refresh feature](https://docs.aws.amazon.com/autoscaling/ec2/userguide/asg-instance-refresh.html) in Amazon EC2 Auto Scaling, which helps you update instances in your Auto Scaling group. This feature is helpful, for example, when you have a new AMI or a new user data script. You just need to create a new launch template that specifies the new AMI or user data script. Then start an instance refresh to immediately begin the process of updating instances in the group.<br>If successful, the request's response contains a unique ID that you can use to track the progress of the instance refresh. To query its status, call the [DescribeInstanceRefreshes](https://docs.aws.amazon.com/autoscaling/ec2/APIReference/API_DescribeInstanceRefreshes.html) API. To describe the instance refreshes that have already run, call the [DescribeInstanceRefreshes](https://docs.aws.amazon.com/autoscaling/ec2/APIReference/API_DescribeInstanceRefreshes.html) API. To cancel an instance refresh that is in progress, use the [CancelInstanceRefresh](https://docs.aws.amazon.com/autoscaling/ec2/APIReference/API_CancelInstanceRefresh.html) API.<br>An instance refresh might fail for several reasons, such as EC2 launch failures, misconfigured health checks, or not ignoring or allowing the termination of instances that are in `Standby` state or protected from scale in. You can monitor for failed EC2 launches using the scaling activities. To find the scaling activities, call the [DescribeScalingActivities](https://docs.aws.amazon.com/autoscaling/ec2/APIReference/API_DescribeScalingActivities.html) API.<br>If you enable auto rollback, your Auto Scaling group will be rolled back automatically when the instance refresh fails. You can enable this feature before starting an instance refresh by specifying the `AutoRollback` property in the instance refresh preferences. Otherwise, to roll back an instance refresh before it finishes, use the [RollbackInstanceRefresh](https://docs.aws.amazon.com/autoscaling/ec2/APIReference/API_RollbackInstanceRefresh.html) API.
- HTTP: `POST /` with `Action=StartInstanceRefresh`
- CLI: `aws autoscaling start-instance-refresh`
- boto3: `start_instance_refresh` (client `autoscaling`)
- IAM actions: `autoscaling:StartInstanceRefresh`

Request (`StartInstanceRefreshType`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `AutoScalingGroupName` | string | yes | length 1..255; pattern `^[\u0020-\uD7FF\uE000-\uFFFD\uD800\uDC00-\uDBFF\uDFFF\r\n\t]*$` | The name of the Auto Scaling group. |
| `Strategy` | [RefreshStrategy](shapes-1.md#refreshstrategy) | no |  | The strategy to use for the instance refresh. The default value is `Rolling`. |
| `DesiredConfiguration` | [DesiredConfiguration](shapes-2.md#desiredconfiguration) | no |  | The desired configuration. For example, the desired configuration can specify a new launch template or a new version of the current launch template.<br>Once the instance refresh succeeds, Amazon EC2 Auto Scaling updates the settings of the Auto Scaling group to reflect the new desired configuration.<br>Note:<br>When you specify a new launch template or a new version of the current launch template for your desired configuration, consider enabling the `SkipMatching` property in preferences. If it's enabled, Amazon EC2 Auto Scaling skips replacing instances that already use the specified launch template and instance types. This can help you reduce the number of replacements that are required to apply updates. |
| `Preferences` | [RefreshPreferences](shapes-1.md#refreshpreferences) | no |  | Sets your preferences for the instance refresh so that it performs as expected when you start it. Includes the instance warmup time, the minimum and maximum healthy percentages, and the behaviors that you want Amazon EC2 Auto Scaling to use if instances that are in `Standby` state or protected from scale in are found. You can also choose to enable additional features, such as the following:<br>- Auto rollback<br>- Checkpoints<br>- CloudWatch alarms<br>- Skip matching<br>- Bake time |

Response (`StartInstanceRefreshAnswer`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `InstanceRefreshId` | string | length 1..255; pattern `^[\u0020-\uD7FF\uE000-\uFFFD\uD800\uDC00-\uDBFF\uDFFF\r\n\t]*$` | A unique ID for tracking the progress of the instance refresh. |

Errors: [`InstanceRefreshInProgressFault`](shapes-1.md#instancerefreshinprogressfault), [`LimitExceededFault`](shapes-1.md#limitexceededfault), [`ResourceContentionFault`](shapes-1.md#resourcecontentionfault)

Example from the model (`smithy.api#examples` of `StartInstanceRefresh`, lines 11584-11610 of the model file): To start an instance refresh

Adapted (not in the official docs): the launch template version in `DesiredConfiguration` is changed from `$Latest` to the numbered version `1` because the example sets `"AutoRollback": true`, and a rollback is not supported when the Auto Scaling group uses the launch template's `$Latest` or `$Default` version (see Notes).

```json
          {
            "title": "To start an instance refresh",
            "documentation": "This example starts an instance refresh for the specified Auto Scaling group.",
            "input": {
              "AutoScalingGroupName": "my-auto-scaling-group",
              "DesiredConfiguration": {
                "LaunchTemplate": {
                  "LaunchTemplateName": "my-template-for-auto-scaling",
                  "Version": "1"
                }
              },
              "Preferences": {
                "AutoRollback": true,
                "InstanceWarmup": 200,
                "MinHealthyPercentage": 90,
                "MaxHealthyPercentage": 120,
                "AlarmSpecification": {
                  "Alarms": [
                    "my-alarm"
                  ]
                }
              }
            },
            "output": {
              "InstanceRefreshId": "08b91cf7-8fa6-48af-b6a6-d227f40f1b9b"
            }
          }
```

### `SuspendProcesses`

- Suspends the specified auto scaling processes, or all processes, for the specified Auto Scaling group.<br>If you suspend either the `Launch` or `Terminate` process types, it can prevent other process types from functioning properly. For more information, see [Suspend and resume Amazon EC2 Auto Scaling processes](https://docs.aws.amazon.com/autoscaling/ec2/userguide/as-suspend-resume-processes.html) in the Amazon EC2 Auto Scaling User Guide.<br>To resume processes that have been suspended, call the [ResumeProcesses](https://docs.aws.amazon.com/autoscaling/ec2/APIReference/API_ResumeProcesses.html) API.
- HTTP: `POST /` with `Action=SuspendProcesses`
- CLI: `aws autoscaling suspend-processes`
- boto3: `suspend_processes` (client `autoscaling`)
- IAM actions: `autoscaling:SuspendProcesses`

Request (`ScalingProcessQuery`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `AutoScalingGroupName` | string | yes | length 1..255; pattern `^[\u0020-\uD7FF\uE000-\uFFFD\uD800\uDC00-\uDBFF\uDFFF\r\n\t]*$` | The name of the Auto Scaling group. |
| `ScalingProcesses` | list<string> | no |  | One or more of the following processes:<br>- `Launch`<br>- `Terminate`<br>- `AddToLoadBalancer`<br>- `AlarmNotification`<br>- `AZRebalance`<br>- `HealthCheck`<br>- `InstanceRefresh`<br>- `ReplaceUnhealthy`<br>- `ScheduledActions`<br>If you omit this property, all processes are specified. |

Response: none

Errors: [`ResourceContentionFault`](shapes-1.md#resourcecontentionfault), [`ResourceInUseFault`](shapes-1.md#resourceinusefault)

Example from the model (`smithy.api#examples` of `SuspendProcesses`, lines 11724-11733 of the model file, verbatim): To suspend Auto Scaling processes

```json
          {
            "title": "To suspend Auto Scaling processes",
            "documentation": "This example suspends the specified scaling process for the specified Auto Scaling group.",
            "input": {
              "AutoScalingGroupName": "my-auto-scaling-group",
              "ScalingProcesses": [
                "AlarmNotification"
              ]
            }
          }
```

### `TerminateInstanceInAutoScalingGroup`

- Terminates the specified instance and optionally adjusts the desired group size. This operation cannot be called on instances in a warm pool.<br>This call simply makes a termination request. The instances are not terminated immediately. When an instance is terminated, the instance status changes to `terminated`. You can't connect to or start an instance after you've terminated it.<br>If you do not specify the option to decrement the desired capacity, Amazon EC2 Auto Scaling launches instances to replace the ones that are terminated.<br>To terminate multiple instances in a single call, use the `InstanceIds` and `AutoScalingGroupName` parameters instead of `InstanceId`. When terminating multiple instances, the response populates `Activities` instead of `Activity`.<br>By default, Amazon EC2 Auto Scaling balances instances across all Availability Zones. If you decrement the desired capacity, your Auto Scaling group can become unbalanced between Availability Zones. Amazon EC2 Auto Scaling tries to rebalance the group, and rebalancing might terminate instances in other zones. For more information, see [Manual scaling](https://docs.aws.amazon.com/autoscaling/ec2/userguide/ec2-auto-scaling-scaling-manually.html) in the Amazon EC2 Auto Scaling User Guide.
- HTTP: `POST /` with `Action=TerminateInstanceInAutoScalingGroup`
- CLI: `aws autoscaling terminate-instance-in-auto-scaling-group`
- boto3: `terminate_instance_in_auto_scaling_group` (client `autoscaling`)
- IAM actions: `autoscaling:TerminateInstanceInAutoScalingGroup`

Request (`TerminateInstanceInAutoScalingGroupType`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `InstanceId` | string | no | length 1..19; pattern `^[\u0020-\uD7FF\uE000-\uFFFD\uD800\uDC00-\uDBFF\uDFFF\r\n\t]*$` | The ID of the instance. |
| `InstanceIds` | list<string> | no | length 1..100 | The IDs of the instances. You can specify up to 100 instances.<br>This parameter requires that you also specify `AutoScalingGroupName`. |
| `AutoScalingGroupName` | string | no | length 1..255; pattern `^[\u0020-\uD7FF\uE000-\uFFFD\uD800\uDC00-\uDBFF\uDFFF\r\n\t]*$` | The name of the Auto Scaling group. Required when using `InstanceIds`. |
| `ShouldDecrementDesiredCapacity` | boolean | yes |  | Indicates whether terminating the instance also decrements the size of the Auto Scaling group. |

Response (`ActivityType`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `Activity` | [Activity](shapes-1.md#activity) |  | A scaling activity. |
| `Activities` | list<[Activity](shapes-1.md#activity)> |  | The scaling activities related to terminating the instances from the Auto Scaling group. |

Errors: [`ResourceContentionFault`](shapes-1.md#resourcecontentionfault), [`ScalingActivityInProgressFault`](shapes-1.md#scalingactivityinprogressfault)

Example from the model (`smithy.api#examples` of `TerminateInstanceInAutoScalingGroup`, lines 12072-12079 of the model file, verbatim): To terminate an instance in an Auto Scaling group

```json
          {
            "title": "To terminate an instance in an Auto Scaling group",
            "documentation": "This example terminates the specified instance from the specified Auto Scaling group without updating the size of the group. Auto Scaling launches a replacement instance after the specified instance terminates.",
            "input": {
              "InstanceId": "i-93633f9b",
              "ShouldDecrementDesiredCapacity": false
            }
          },
```

Example from the model (`smithy.api#examples` of `TerminateInstanceInAutoScalingGroup`, lines 12080-12113 of the model file, verbatim): To terminate multiple instances in an Auto Scaling group

```json
          {
            "title": "To terminate multiple instances in an Auto Scaling group",
            "documentation": "This example terminates multiple instances from the specified Auto Scaling group without updating the size of the group. Auto Scaling launches replacement instances after the specified instances terminate.",
            "input": {
              "InstanceIds": [
                "i-93633f9b",
                "i-ab4d5e6f7"
              ],
              "AutoScalingGroupName": "my-asg",
              "ShouldDecrementDesiredCapacity": false
            },
            "output": {
              "Activities": [
                {
                  "ActivityId": "12345678-1234-1234-1234-123456789012",
                  "AutoScalingGroupName": "my-asg",
                  "Description": "Terminating EC2 instance: i-93633f9b",
                  "Cause": "At 2024-03-14T00:07:30Z instance i-93633f9b was taken out of service in response to a user request.",
                  "StartTime": "2024-03-14T00:07:30.280Z",
                  "StatusCode": "InProgress",
                  "Progress": 0
                },
                {
                  "ActivityId": "12345678-1234-1234-1234-123456789013",
                  "AutoScalingGroupName": "my-asg",
                  "Description": "Terminating EC2 instance: i-ab4d5e6f7",
                  "Cause": "At 2024-03-14T00:07:30Z instance i-ab4d5e6f7 was taken out of service in response to a user request.",
                  "StartTime": "2024-03-14T00:07:30.280Z",
                  "StatusCode": "InProgress",
                  "Progress": 0
                }
              ]
            }
          }
```

### `UpdateAutoScalingGroup`

- We strongly recommend that all Auto Scaling groups use launch templates to ensure full functionality for Amazon EC2 Auto Scaling and Amazon EC2.<br>Updates the configuration for the specified Auto Scaling group.<br>To update an Auto Scaling group, specify the name of the group and the property that you want to change. Any properties that you don't specify are not changed by this update request. The new settings take effect on any scaling activities after this call returns.<br>If you associate a new launch configuration or template with an Auto Scaling group, all new instances will get the updated configuration. Existing instances continue to run with the configuration that they were originally launched with. When you update a group to specify a mixed instances policy instead of a launch configuration or template, existing instances may be replaced to match the new purchasing options that you specified in the policy. For example, if the group currently has 100% On-Demand capacity and the policy specifies 50% Spot capacity, this means that half of your instances will be gradually terminated and relaunched as Spot Instances. When replacing instances, Amazon EC2 Auto Scaling launches new instances before terminating the old ones, so that updating your group does not compromise the performance or availability of your application.<br>Note the following about changing `DesiredCapacity`, `MaxSize`, or `MinSize`:<br>- If a scale-in activity occurs as a result of a new `DesiredCapacity` value that is lower than the current size of the group, the Auto Scaling group uses its termination policy to determine which instances to terminate.<br>- If you specify a new value for `MinSize` without specifying a value for `DesiredCapacity`, and the new `MinSize` is larger than the current size of the group, this sets the group's `DesiredCapacity` to the new `MinSize` value.<br>- If you specify a new value for `MaxSize` without specifying a value for `DesiredCapacity`, and the new `MaxSize` is smaller than the current size of the group, this sets the group's `DesiredCapacity` to the new `MaxSize` value.<br>To see which properties have been set, call the [DescribeAutoScalingGroups](https://docs.aws.amazon.com/autoscaling/ec2/APIReference/API_DescribeAutoScalingGroups.html) API. To view the scaling policies for an Auto Scaling group, call the [DescribePolicies](https://docs.aws.amazon.com/autoscaling/ec2/APIReference/API_DescribePolicies.html) API. If the group has scaling policies, you can update them by calling the [PutScalingPolicy](https://docs.aws.amazon.com/autoscaling/ec2/APIReference/API_PutScalingPolicy.html) API.
- HTTP: `POST /` with `Action=UpdateAutoScalingGroup`
- CLI: `aws autoscaling update-auto-scaling-group`
- boto3: `update_auto_scaling_group` (client `autoscaling`)
- IAM actions: `autoscaling:UpdateAutoScalingGroup`, `iam:PassRole`

Request (`UpdateAutoScalingGroupType`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `AutoScalingGroupName` | string | yes | length 1..255; pattern `^[\u0020-\uD7FF\uE000-\uFFFD\uD800\uDC00-\uDBFF\uDFFF\r\n\t]*$` | The name of the Auto Scaling group. |
| `LaunchConfigurationName` | string | no | length 1..255; pattern `^[\u0020-\uD7FF\uE000-\uFFFD\uD800\uDC00-\uDBFF\uDFFF\r\n\t]*$` | The name of the launch configuration. If you specify `LaunchConfigurationName` in your update request, you can't specify `LaunchTemplate` or `MixedInstancesPolicy`. |
| `LaunchTemplate` | [LaunchTemplateSpecification](shapes-1.md#launchtemplatespecification) | no |  | The launch template and version to use to specify the updates. If you specify `LaunchTemplate` in your update request, you can't specify `LaunchConfigurationName` or `MixedInstancesPolicy`. |
| `MixedInstancesPolicy` | [MixedInstancesPolicy](shapes-2.md#mixedinstancespolicy) | no |  | The mixed instances policy. For more information, see [Auto Scaling groups with multiple instance types and purchase options](https://docs.aws.amazon.com/autoscaling/ec2/userguide/ec2-auto-scaling-mixed-instances-groups.html) in the Amazon EC2 Auto Scaling User Guide.<br>You can remove the Distribution Segments configuration by specifying `OnDemandBaseCapacity` or `OnDemandPercentageAboveBaseCapacity`. You can also remove it explicitly by specifying an empty list for `DistributionSegments`. |
| `MinSize` | integer | no |  | The minimum size of the Auto Scaling group. |
| `MaxSize` | integer | no |  | The maximum size of the Auto Scaling group.<br>Note:<br>With a mixed instances policy that uses instance weighting, Amazon EC2 Auto Scaling may need to go above `MaxSize` to meet your capacity requirements. In this event, Amazon EC2 Auto Scaling will never go above `MaxSize` by more than your largest instance weight (weights that define how many units each instance contributes to the desired capacity of the group). |
| `DesiredCapacity` | integer | no |  | The desired capacity is the initial capacity of the Auto Scaling group after this operation completes and the capacity it attempts to maintain. This number must be greater than or equal to the minimum size of the group and less than or equal to the maximum size of the group. |
| `DefaultCooldown` | integer | no |  | Only needed if you use simple scaling policies.<br>The amount of time, in seconds, between one scaling activity ending and another one starting due to simple scaling policies. For more information, see [Scaling cooldowns for Amazon EC2 Auto Scaling](https://docs.aws.amazon.com/autoscaling/ec2/userguide/ec2-auto-scaling-scaling-cooldowns.html) in the Amazon EC2 Auto Scaling User Guide. |
| `AvailabilityZones` | list<string> | no |  | One or more Availability Zones for the group. |
| `AvailabilityZoneIds` | list<string> | no |  | A list of Availability Zone IDs for the Auto Scaling group. You cannot specify both AvailabilityZones and AvailabilityZoneIds in the same request. |
| `HealthCheckType` | string | no | length 1..32; pattern `^[\u0020-\uD7FF\uE000-\uFFFD\uD800\uDC00-\uDBFF\uDFFF\r\n\t]*$` | A comma-separated value string of one or more health check types.<br>The valid values are `EC2`, `EBS`, `ELB`, and `VPC_LATTICE`. `EC2` is the default health check and cannot be disabled. For more information, see [Health checks for instances in an Auto Scaling group](https://docs.aws.amazon.com/autoscaling/ec2/userguide/ec2-auto-scaling-health-checks.html) in the Amazon EC2 Auto Scaling User Guide.<br>Only specify `EC2` if you must clear a value that was previously set. |
| `HealthCheckGracePeriod` | integer | no |  | The amount of time, in seconds, that Amazon EC2 Auto Scaling waits before checking the health status of an EC2 instance that has come into service and marking it unhealthy due to a failed health check. This is useful if your instances do not immediately pass their health checks after they enter the `InService` state. For more information, see [Set the health check grace period for an Auto Scaling group](https://docs.aws.amazon.com/autoscaling/ec2/userguide/health-check-grace-period.html) in the Amazon EC2 Auto Scaling User Guide. |
| `PlacementGroup` | string | no | length 0..255; pattern `^[\u0020-\uD7FF\uE000-\uFFFD\uD800\uDC00-\uDBFF\uDFFF\r\n\t]*$` | The name of an existing placement group into which to launch your instances. To remove the placement group setting, pass an empty string for `placement-group`. For more information about placement groups, see [Placement groups](https://docs.aws.amazon.com/AWSEC2/latest/UserGuide/placement-groups.html) in the Amazon EC2 User Guide.<br>Note:<br>A cluster placement group is a logical grouping of instances within a single Availability Zone. You cannot specify multiple Availability Zones and a cluster placement group. |
| `VPCZoneIdentifier` | string | no | length 1..5000; pattern `^[\u0020-\uD7FF\uE000-\uFFFD\uD800\uDC00-\uDBFF\uDFFF\r\n\t]*$` | A comma-separated list of subnet IDs for a virtual private cloud (VPC). If you specify `VPCZoneIdentifier` with `AvailabilityZones`, the subnets that you specify must reside in those Availability Zones. |
| `TerminationPolicies` | list<string> | no |  | A policy or a list of policies that are used to select the instances to terminate. The policies are executed in the order that you list them. For more information, see [Configure termination policies for Amazon EC2 Auto Scaling](https://docs.aws.amazon.com/autoscaling/ec2/userguide/ec2-auto-scaling-termination-policies.html) in the Amazon EC2 Auto Scaling User Guide.<br>Valid values: `Default` \| `AllocationStrategy` \| `ClosestToNextInstanceHour` \| `NewestInstance` \| `OldestInstance` \| `OldestLaunchConfiguration` \| `OldestLaunchTemplate` \| `arn:aws:lambda:region:account-id:function:my-function:my-alias` |
| `NewInstancesProtectedFromScaleIn` | boolean | no |  | Indicates whether newly launched instances are protected from termination by Amazon EC2 Auto Scaling when scaling in. For more information about preventing instances from terminating on scale in, see [Use instance scale-in protection](https://docs.aws.amazon.com/autoscaling/ec2/userguide/ec2-auto-scaling-instance-protection.html) in the Amazon EC2 Auto Scaling User Guide. |
| `ServiceLinkedRoleARN` | string | no | length 1..1600; pattern `^[\u0020-\uD7FF\uE000-\uFFFD\uD800\uDC00-\uDBFF\uDFFF\r\n\t]*$` | The Amazon Resource Name (ARN) of the service-linked role that the Auto Scaling group uses to call other Amazon Web Services on your behalf. For more information, see [Service-linked roles](https://docs.aws.amazon.com/autoscaling/ec2/userguide/autoscaling-service-linked-role.html) in the Amazon EC2 Auto Scaling User Guide. |
| `MaxInstanceLifetime` | integer | no |  | The maximum amount of time, in seconds, that an instance can be in service. The default is null. If specified, the value must be either 0 or a number equal to or greater than 86,400 seconds (1 day). To clear a previously set value, specify a new value of 0. For more information, see [Replacing Auto Scaling instances based on maximum instance lifetime](https://docs.aws.amazon.com/autoscaling/ec2/userguide/asg-max-instance-lifetime.html) in the Amazon EC2 Auto Scaling User Guide. |
| `CapacityRebalance` | boolean | no |  | Enables or disables Capacity Rebalancing. If Capacity Rebalancing is disabled, proactive replacement of at-risk Spot Instances does not occur. For more information, see [Capacity Rebalancing in Auto Scaling to replace at-risk Spot Instances](https://docs.aws.amazon.com/autoscaling/ec2/userguide/ec2-auto-scaling-capacity-rebalancing.html) in the Amazon EC2 Auto Scaling User Guide.<br>Note:<br>To suspend rebalancing across Availability Zones, use the [SuspendProcesses](https://docs.aws.amazon.com/autoscaling/ec2/APIReference/API_SuspendedProcess.html) API. |
| `Context` | string | no |  | Reserved. |
| `DesiredCapacityType` | string | no | length 1..255; pattern `^[\u0020-\uD7FF\uE000-\uFFFD\uD800\uDC00-\uDBFF\uDFFF\r\n\t]*$` | The unit of measurement for the value specified for desired capacity. Amazon EC2 Auto Scaling supports `DesiredCapacityType` for attribute-based instance type selection only. For more information, see [Create a mixed instances group using attribute-based instance type selection](https://docs.aws.amazon.com/autoscaling/ec2/userguide/create-mixed-instances-group-attribute-based-instance-type-selection.html) in the Amazon EC2 Auto Scaling User Guide.<br>By default, Amazon EC2 Auto Scaling specifies `units`, which translates into number of instances.<br>Valid values: `units` \| `vcpu` \| `memory-mib` |
| `DefaultInstanceWarmup` | integer | no |  | The amount of time, in seconds, until a new instance is considered to have finished initializing and resource consumption to become stable after it enters the `InService` state.<br>During an instance refresh, Amazon EC2 Auto Scaling waits for the warm-up period after it replaces an instance before it moves on to replacing the next instance. Amazon EC2 Auto Scaling also waits for the warm-up period before aggregating the metrics for new instances with existing instances in the Amazon CloudWatch metrics that are used for scaling, resulting in more reliable usage data. For more information, see [Set the default instance warmup for an Auto Scaling group](https://docs.aws.amazon.com/autoscaling/ec2/userguide/ec2-auto-scaling-default-instance-warmup.html) in the Amazon EC2 Auto Scaling User Guide.<br>Important:<br>To manage various warm-up settings at the group level, we recommend that you set the default instance warmup, even if it is set to 0 seconds. To remove a value that you previously set, include the property but specify `-1` for the value. However, we strongly recommend keeping the default instance warmup enabled by specifying a value of `0` or other nominal value. |
| `InstanceMaintenancePolicy` | [InstanceMaintenancePolicy](shapes-1.md#instancemaintenancepolicy) | no |  | An instance maintenance policy. For more information, see [Set instance maintenance policy](https://docs.aws.amazon.com/autoscaling/ec2/userguide/ec2-auto-scaling-instance-maintenance-policy.html) in the Amazon EC2 Auto Scaling User Guide. |
| `AvailabilityZoneDistribution` | [AvailabilityZoneDistribution](shapes-1.md#availabilityzonedistribution) | no |  | The instance capacity distribution across Availability Zones. |
| `AvailabilityZoneImpairmentPolicy` | [AvailabilityZoneImpairmentPolicy](shapes-1.md#availabilityzoneimpairmentpolicy) | no |  | The policy for Availability Zone impairment. |
| `SkipZonalShiftValidation` | boolean | no |  | If you enable zonal shift with cross-zone disabled load balancers, capacity could become imbalanced across Availability Zones. To skip the validation, specify `true`. For more information, see [Auto Scaling group zonal shift](https://docs.aws.amazon.com/autoscaling/ec2/userguide/ec2-auto-scaling-zonal-shift.html) in the Amazon EC2 Auto Scaling User Guide. |
| `CapacityReservationSpecification` | [CapacityReservationSpecification](shapes-1.md#capacityreservationspecification) | no |  | The capacity reservation specification for the Auto Scaling group. |
| `InstanceLifecyclePolicy` | [InstanceLifecyclePolicy](shapes-1.md#instancelifecyclepolicy) | no |  | The instance lifecycle policy for the Auto Scaling group. This policy controls instance behavior when an instance transitions through its lifecycle states. Configure retention triggers to specify when instances should move to a `Retained` state instead of automatic termination.<br>For more information, see [Control instance retention with instance lifecycle policies](https://docs.aws.amazon.com/autoscaling/ec2/userguide/instance-lifecycle-policy.html) in the Amazon EC2 Auto Scaling User Guide. |
| `DeletionProtection` | [DeletionProtection](shapes-1.md#deletionprotection) | no |  | The deletion protection setting for the Auto Scaling group. This setting helps safeguard your Auto Scaling group and its instances by controlling whether the `DeleteAutoScalingGroup` operation is allowed. When deletion protection is enabled, users cannot delete the Auto Scaling group according to the specified protection level until the setting is changed back to a less restrictive level.<br>The valid values are `none`, `prevent-force-deletion`, and `prevent-all-deletion`.<br>Default: `none`<br>For more information, see [Configure deletion protection for your Amazon EC2 Auto Scaling resources](https://docs.aws.amazon.com/autoscaling/ec2/userguide/resource-deletion-protection.html) in the Amazon EC2 Auto Scaling User Guide. |

Response: none

Errors: [`ResourceContentionFault`](shapes-1.md#resourcecontentionfault), [`ScalingActivityInProgressFault`](shapes-1.md#scalingactivityinprogressfault), [`ServiceLinkedRoleFailure`](shapes-1.md#servicelinkedrolefailure)

Example from the model (`smithy.api#examples` of `UpdateAutoScalingGroup`, lines 12280-12293 of the model file, verbatim): To update an Auto Scaling group

```json
          {
            "title": "To update an Auto Scaling group",
            "documentation": "This example updates multiple properties at the same time.",
            "input": {
              "AutoScalingGroupName": "my-auto-scaling-group",
              "LaunchTemplate": {
                "LaunchTemplateName": "my-template-for-auto-scaling",
                "Version": "2"
              },
              "MinSize": 1,
              "MaxSize": 5,
              "NewInstancesProtectedFromScaleIn": true
            }
          }
```

## Notes

- Source: https://github.com/aws/api-models-aws/blob/5f67801665323ce243c208079783ed895324e99a/models/auto-scaling/service/2011-01-01/auto-scaling-2011-01-01.json (api-models-aws commit `5f67801665323ce243c208079783ed895324e99a`, 2026-11-30). Generated from the Smithy JSON AST; descriptions are the model's `smithy.api#documentation` converted from HTML (paragraphs and list items joined with `<br>`).
- Source: https://docs.aws.amazon.com/service-authorization/latest/reference/list_autoscaling.html (Service Authorization Reference, retrieved 2026-12-01 as the Markdown twin https://docs.aws.amazon.com/service-authorization/latest/reference/full.md; CC BY-SA 4.0). IAM actions are the "IAM action" entries of the operation in the section "API operations defined by ..."; "not listed" means the documentation does not map the operation.
- Source: https://github.com/boto/botocore/blob/ba3471b9469e977642d72aea8df476b4dd26b2d1/botocore/data/autoscaling/2011-01-01/service-2.json (botocore 1.44.15: tag object `5fcd9d76a0711fdd02f93b0a402971921fdc2d9d`, commit `ba3471b9469e977642d72aea8df476b4dd26b2d1`; Apache-2.0). boto3 method names are botocore's `xform_name(operation, "_")` for operations present in that file.
- Adapted from the official docs: in the `StartInstanceRefresh` example "To start an instance refresh", `"Version": "$Latest"` is changed to `"Version": "1"`. The example sets `"AutoRollback": true`, while the model documentation of `RefreshPreferences.AutoRollback` says a rollback is not supported when "The Auto Scaling group uses the launch template's `$Latest` or `$Default` version", and the Amazon EC2 Auto Scaling User Guide (https://docs.aws.amazon.com/autoscaling/ec2/userguide/instance-refresh-rollback.html, retrieved 2026-12-13) states "You can only roll back to a previous version of a launch template if the version is a specific numbered version. The rollback option is not available if the Auto Scaling group is configured to use the `$Latest` or `$Default` launch template version." Its auto rollback example uses `"Version": "1"`.
- Not published: none for this service. The Service Authorization Reference JSON is used only for a local cross-check (it states no license); it maps no operation that the documentation leaves unmapped.
- Source: https://docs.aws.amazon.com/cli/latest/reference/autoscaling/index.html (AWS CLI v2 command reference 2.42.7, retrieved 2026-12-01). CLI commands are shown only when the reference lists them.

## Related

- [README](README.md)
