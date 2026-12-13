---
source: https://github.com/aws/api-models-aws/blob/5f67801665323ce243c208079783ed895324e99a/models/auto-scaling/service/2011-01-01/auto-scaling-2011-01-01.json
---

# Auto Scaling operations (auto-scaling) (part 1/3)

## Signature / Usage

Operations of `auto-scaling` (sdkId `Auto Scaling`, protocol `awsQuery`), from the Smithy model. Nested types link to `shapes-N.md`.

## Options / Props

### `AttachInstances`

- Attaches one or more EC2 instances to the specified Auto Scaling group.<br>When you attach instances, Amazon EC2 Auto Scaling increases the desired capacity of the group by the number of instances being attached. If the number of instances being attached plus the desired capacity of the group exceeds the maximum size of the group, the operation fails.<br>If there is a Classic Load Balancer attached to your Auto Scaling group, the instances are also registered with the load balancer. If there are target groups attached to your Auto Scaling group, the instances are also registered with the target groups.<br>For more information, see [Detach or attach instances](https://docs.aws.amazon.com/autoscaling/ec2/userguide/ec2-auto-scaling-detach-attach-instances.html) in the Amazon EC2 Auto Scaling User Guide.
- HTTP: `POST /` with `Action=AttachInstances`
- CLI: `aws autoscaling attach-instances`
- boto3: `attach_instances` (client `autoscaling`)
- IAM actions: `autoscaling:AttachInstances`

Request (`AttachInstancesQuery`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `InstanceIds` | list<string> | no |  | The IDs of the instances. You can specify up to 20 instances. |
| `AutoScalingGroupName` | string | yes | length 1..255; pattern `^[\u0020-\uD7FF\uE000-\uFFFD\uD800\uDC00-\uDBFF\uDFFF\r\n\t]*$` | The name of the Auto Scaling group. |

Response: none

Errors: [`ResourceContentionFault`](shapes-1.md#resourcecontentionfault), [`ServiceLinkedRoleFailure`](shapes-1.md#servicelinkedrolefailure)

Example from the model (`smithy.api#examples` of `AttachInstances`, lines 544-553 of the model file, verbatim): To attach an instance to an Auto Scaling group

```json
          {
            "title": "To attach an instance to an Auto Scaling group",
            "documentation": "This example attaches the specified instance to the specified Auto Scaling group.",
            "input": {
              "InstanceIds": [
                "i-93633f9b"
              ],
              "AutoScalingGroupName": "my-auto-scaling-group"
            }
          }
```

### `AttachLoadBalancerTargetGroups`

- Note:<br>This API operation is superseded by [AttachTrafficSources](https://docs.aws.amazon.com/autoscaling/ec2/APIReference/API_AttachTrafficSources.html), which can attach multiple traffic sources types. We recommend using `AttachTrafficSources` to simplify how you manage traffic sources. However, we continue to support `AttachLoadBalancerTargetGroups`. You can use both the original `AttachLoadBalancerTargetGroups` API operation and `AttachTrafficSources` on the same Auto Scaling group.<br>Attaches one or more target groups to the specified Auto Scaling group.<br>This operation is used with the following load balancer types:<br>- Application Load Balancer - Operates at the application layer (layer 7) and supports HTTP and HTTPS.<br>- Network Load Balancer - Operates at the transport layer (layer 4) and supports TCP, TLS, and UDP.<br>- Gateway Load Balancer - Operates at the network layer (layer 3).<br>To describe the target groups for an Auto Scaling group, call the [DescribeLoadBalancerTargetGroups](https://docs.aws.amazon.com/autoscaling/ec2/APIReference/API_DescribeLoadBalancerTargetGroups.html) API. To detach the target group from the Auto Scaling group, call the [DetachLoadBalancerTargetGroups](https://docs.aws.amazon.com/autoscaling/ec2/APIReference/API_DetachLoadBalancerTargetGroups.html) API.<br>This operation is additive and does not detach existing target groups or Classic Load Balancers from the Auto Scaling group.<br>For more information, see [Use Elastic Load Balancing to distribute traffic across the instances in your Auto Scaling group](https://docs.aws.amazon.com/autoscaling/ec2/userguide/autoscaling-load-balancer.html) in the Amazon EC2 Auto Scaling User Guide.
- HTTP: `POST /` with `Action=AttachLoadBalancerTargetGroups`
- CLI: `aws autoscaling attach-load-balancer-target-groups`
- boto3: `attach_load_balancer_target_groups` (client `autoscaling`)
- IAM actions: `autoscaling:AttachLoadBalancerTargetGroups`

Request (`AttachLoadBalancerTargetGroupsType`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `AutoScalingGroupName` | string | yes | length 1..255; pattern `^[\u0020-\uD7FF\uE000-\uFFFD\uD800\uDC00-\uDBFF\uDFFF\r\n\t]*$` | The name of the Auto Scaling group. |
| `TargetGroupARNs` | list<string> | yes |  | The Amazon Resource Names (ARNs) of the target groups. You can specify up to 10 target groups. To get the ARN of a target group, use the Elastic Load Balancing [DescribeTargetGroups](https://docs.aws.amazon.com/elasticloadbalancing/latest/APIReference/API_DescribeTargetGroups.html) API operation. |

Response (`AttachLoadBalancerTargetGroupsResultType`):

(no members)

Errors: [`InstanceRefreshInProgressFault`](shapes-1.md#instancerefreshinprogressfault), [`ResourceContentionFault`](shapes-1.md#resourcecontentionfault), [`ServiceLinkedRoleFailure`](shapes-1.md#servicelinkedrolefailure)

Example from the model (`smithy.api#examples` of `AttachLoadBalancerTargetGroups`, lines 598-607 of the model file, verbatim): To attach a target group to an Auto Scaling group

```json
          {
            "title": "To attach a target group to an Auto Scaling group",
            "documentation": "This example attaches the specified target group to the specified Auto Scaling group.",
            "input": {
              "AutoScalingGroupName": "my-auto-scaling-group",
              "TargetGroupARNs": [
                "arn:aws:elasticloadbalancing:us-west-2:123456789012:targetgroup/my-targets/73e2d6bc24d8a067"
              ]
            }
          }
```

### `AttachLoadBalancers`

- Note:<br>This API operation is superseded by [AttachTrafficSources](https://docs.aws.amazon.com/autoscaling/ec2/APIReference/API_AttachTrafficSources.html), which can attach multiple traffic sources types. We recommend using `AttachTrafficSources` to simplify how you manage traffic sources. However, we continue to support `AttachLoadBalancers`. You can use both the original `AttachLoadBalancers` API operation and `AttachTrafficSources` on the same Auto Scaling group.<br>Attaches one or more Classic Load Balancers to the specified Auto Scaling group. Amazon EC2 Auto Scaling registers the running instances with these Classic Load Balancers.<br>To describe the load balancers for an Auto Scaling group, call the [DescribeLoadBalancers](https://docs.aws.amazon.com/autoscaling/ec2/APIReference/API_DescribeLoadBalancers.html) API. To detach a load balancer from the Auto Scaling group, call the [DetachLoadBalancers](https://docs.aws.amazon.com/autoscaling/ec2/APIReference/API_DetachLoadBalancers.html) API.<br>This operation is additive and does not detach existing Classic Load Balancers or target groups from the Auto Scaling group.<br>For more information, see [Use Elastic Load Balancing to distribute traffic across the instances in your Auto Scaling group](https://docs.aws.amazon.com/autoscaling/ec2/userguide/autoscaling-load-balancer.html) in the Amazon EC2 Auto Scaling User Guide.
- HTTP: `POST /` with `Action=AttachLoadBalancers`
- CLI: `aws autoscaling attach-load-balancers`
- boto3: `attach_load_balancers` (client `autoscaling`)
- IAM actions: `autoscaling:AttachLoadBalancers`

Request (`AttachLoadBalancersType`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `AutoScalingGroupName` | string | yes | length 1..255; pattern `^[\u0020-\uD7FF\uE000-\uFFFD\uD800\uDC00-\uDBFF\uDFFF\r\n\t]*$` | The name of the Auto Scaling group. |
| `LoadBalancerNames` | list<string> | yes |  | The names of the load balancers. You can specify up to 10 load balancers. |

Response (`AttachLoadBalancersResultType`):

(no members)

Errors: [`InstanceRefreshInProgressFault`](shapes-1.md#instancerefreshinprogressfault), [`ResourceContentionFault`](shapes-1.md#resourcecontentionfault), [`ServiceLinkedRoleFailure`](shapes-1.md#servicelinkedrolefailure)

Example from the model (`smithy.api#examples` of `AttachLoadBalancers`, lines 658-667 of the model file, verbatim): To attach a load balancer to an Auto Scaling group

```json
          {
            "title": "To attach a load balancer to an Auto Scaling group",
            "documentation": "This example attaches the specified load balancer to the specified Auto Scaling group.",
            "input": {
              "AutoScalingGroupName": "my-auto-scaling-group",
              "LoadBalancerNames": [
                "my-load-balancer"
              ]
            }
          }
```

### `AttachTrafficSources`

- Attaches one or more traffic sources to the specified Auto Scaling group.<br>You can use any of the following as traffic sources for an Auto Scaling group:<br>- Application Load Balancer<br>- Classic Load Balancer<br>- Gateway Load Balancer<br>- Network Load Balancer<br>- VPC Lattice<br>This operation is additive and does not detach existing traffic sources from the Auto Scaling group.<br>After the operation completes, use the [DescribeTrafficSources](https://docs.aws.amazon.com/autoscaling/ec2/APIReference/API_DescribeTrafficSources.html) API to return details about the state of the attachments between traffic sources and your Auto Scaling group. To detach a traffic source from the Auto Scaling group, call the [DetachTrafficSources](https://docs.aws.amazon.com/autoscaling/ec2/APIReference/API_DetachTrafficSources.html) API.
- HTTP: `POST /` with `Action=AttachTrafficSources`
- CLI: `aws autoscaling attach-traffic-sources`
- boto3: `attach_traffic_sources` (client `autoscaling`)
- IAM actions: `autoscaling:AttachTrafficSources`

Request (`AttachTrafficSourcesType`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `AutoScalingGroupName` | string | yes | length 1..255; pattern `^[\u0020-\uD7FF\uE000-\uFFFD\uD800\uDC00-\uDBFF\uDFFF\r\n\t]*$` | The name of the Auto Scaling group. |
| `TrafficSources` | list<[TrafficSourceIdentifier](shapes-1.md#trafficsourceidentifier)> | yes |  | The unique identifiers of one or more traffic sources. You can specify up to 10 traffic sources. |
| `SkipZonalShiftValidation` | boolean | no |  | If you enable zonal shift with cross-zone disabled load balancers, capacity could become imbalanced across Availability Zones. To skip the validation, specify `true`. For more information, see [Auto Scaling group zonal shift](https://docs.aws.amazon.com/autoscaling/ec2/userguide/ec2-auto-scaling-zonal-shift.html) in the Amazon EC2 Auto Scaling User Guide. |

Response (`AttachTrafficSourcesResultType`):

(no members)

Errors: [`InstanceRefreshInProgressFault`](shapes-1.md#instancerefreshinprogressfault), [`ResourceContentionFault`](shapes-1.md#resourcecontentionfault), [`ServiceLinkedRoleFailure`](shapes-1.md#servicelinkedrolefailure)

Example from the model (`smithy.api#examples` of `AttachTrafficSources`, lines 718-730 of the model file, verbatim): To attach a target group to an Auto Scaling group

```json
          {
            "title": "To attach a target group to an Auto Scaling group",
            "documentation": "This example attaches the specified target group to the specified Auto Scaling group.",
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

### `BatchDeleteScheduledAction`

- Deletes one or more scheduled actions for the specified Auto Scaling group.
- HTTP: `POST /` with `Action=BatchDeleteScheduledAction`
- CLI: `aws autoscaling batch-delete-scheduled-action`
- boto3: `batch_delete_scheduled_action` (client `autoscaling`)
- IAM actions: `autoscaling:BatchDeleteScheduledAction`

Request (`BatchDeleteScheduledActionType`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `AutoScalingGroupName` | string | yes | length 1..255; pattern `^[\u0020-\uD7FF\uE000-\uFFFD\uD800\uDC00-\uDBFF\uDFFF\r\n\t]*$` | The name of the Auto Scaling group. |
| `ScheduledActionNames` | list<string> | yes |  | The names of the scheduled actions to delete. The maximum number allowed is 50. |

Response (`BatchDeleteScheduledActionAnswer`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `FailedScheduledActions` | list<[FailedScheduledUpdateGroupActionRequest](shapes-1.md#failedscheduledupdategroupactionrequest)> |  | The names of the scheduled actions that could not be deleted, including an error message. |

Errors: [`ResourceContentionFault`](shapes-1.md#resourcecontentionfault)

### `BatchPutScheduledUpdateGroupAction`

- Creates or updates one or more scheduled scaling actions for an Auto Scaling group.
- HTTP: `POST /` with `Action=BatchPutScheduledUpdateGroupAction`
- CLI: `aws autoscaling batch-put-scheduled-update-group-action`
- boto3: `batch_put_scheduled_update_group_action` (client `autoscaling`)
- IAM actions: `autoscaling:BatchPutScheduledUpdateGroupAction`

Request (`BatchPutScheduledUpdateGroupActionType`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `AutoScalingGroupName` | string | yes | length 1..255; pattern `^[\u0020-\uD7FF\uE000-\uFFFD\uD800\uDC00-\uDBFF\uDFFF\r\n\t]*$` | The name of the Auto Scaling group. |
| `ScheduledUpdateGroupActions` | list<[ScheduledUpdateGroupActionRequest](shapes-1.md#scheduledupdategroupactionrequest)> | yes |  | One or more scheduled actions. The maximum number allowed is 50. |

Response (`BatchPutScheduledUpdateGroupActionAnswer`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `FailedScheduledUpdateGroupActions` | list<[FailedScheduledUpdateGroupActionRequest](shapes-1.md#failedscheduledupdategroupactionrequest)> |  | The names of the scheduled actions that could not be created or updated, including an error message. |

Errors: [`AlreadyExistsFault`](shapes-1.md#alreadyexistsfault), [`LimitExceededFault`](shapes-1.md#limitexceededfault), [`ResourceContentionFault`](shapes-1.md#resourcecontentionfault)

### `CancelInstanceRefresh`

- Cancels an instance refresh or rollback that is in progress. If an instance refresh or rollback is not in progress, an `ActiveInstanceRefreshNotFound` error occurs.<br>This operation is part of the [instance refresh feature](https://docs.aws.amazon.com/autoscaling/ec2/userguide/asg-instance-refresh.html) in Amazon EC2 Auto Scaling, which helps you update instances in your Auto Scaling group after you make configuration changes.<br>When you cancel an instance refresh, this does not roll back any changes that it made. Use the [RollbackInstanceRefresh](https://docs.aws.amazon.com/autoscaling/ec2/APIReference/API_RollbackInstanceRefresh.html) API to roll back instead.
- HTTP: `POST /` with `Action=CancelInstanceRefresh`
- CLI: `aws autoscaling cancel-instance-refresh`
- boto3: `cancel_instance_refresh` (client `autoscaling`)
- IAM actions: `autoscaling:CancelInstanceRefresh`

Request (`CancelInstanceRefreshType`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `AutoScalingGroupName` | string | yes | length 1..255; pattern `^[\u0020-\uD7FF\uE000-\uFFFD\uD800\uDC00-\uDBFF\uDFFF\r\n\t]*$` | The name of the Auto Scaling group. |
| `WaitForTransitioningInstances` | boolean | no |  | When cancelling an instance refresh, this indicates whether to wait for in-flight launches and terminations to complete. The default is true.<br>When set to false, Amazon EC2 Auto Scaling cancels the instance refresh without waiting for any pending launches or terminations to complete. |

Response (`CancelInstanceRefreshAnswer`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `InstanceRefreshId` | string | length 1..255; pattern `^[\u0020-\uD7FF\uE000-\uFFFD\uD800\uDC00-\uDBFF\uDFFF\r\n\t]*$` | The instance refresh ID associated with the request. This is the unique ID assigned to the instance refresh when it was started. |

Errors: [`ActiveInstanceRefreshNotFoundFault`](shapes-1.md#activeinstancerefreshnotfoundfault), [`LimitExceededFault`](shapes-1.md#limitexceededfault), [`ResourceContentionFault`](shapes-1.md#resourcecontentionfault)

Example from the model (`smithy.api#examples` of `CancelInstanceRefresh`, lines 2990-2999 of the model file, verbatim): To cancel an instance refresh

```json
          {
            "title": "To cancel an instance refresh",
            "documentation": "This example cancels an instance refresh operation in progress.",
            "input": {
              "AutoScalingGroupName": "my-auto-scaling-group"
            },
            "output": {
              "InstanceRefreshId": "08b91cf7-8fa6-48af-b6a6-d227f40f1b9b"
            }
          }
```

### `CompleteLifecycleAction`

- Completes the lifecycle action for the specified token or instance with the specified result.<br>This step is a part of the procedure for adding a lifecycle hook to an Auto Scaling group:<br>- (Optional) Create a launch template or launch configuration with a user data script that runs while an instance is in a wait state due to a lifecycle hook.<br>- (Optional) Create a Lambda function and a rule that allows Amazon EventBridge to invoke your Lambda function when an instance is put into a wait state due to a lifecycle hook.<br>- (Optional) Create a notification target and an IAM role. The target can be either an Amazon SQS queue or an Amazon SNS topic. The role allows Amazon EC2 Auto Scaling to publish lifecycle notifications to the target.<br>- Create the lifecycle hook. Specify whether the hook is used when the instances launch or terminate.<br>- If you need more time, record the lifecycle action heartbeat to keep the instance in a wait state.<br>- If you finish before the timeout period ends, send a callback by using the [CompleteLifecycleAction](https://docs.aws.amazon.com/autoscaling/ec2/APIReference/API_CompleteLifecycleAction.html) API call.<br>For more information, see [Complete a lifecycle action](https://docs.aws.amazon.com/autoscaling/ec2/userguide/completing-lifecycle-hooks.html) in the Amazon EC2 Auto Scaling User Guide.
- HTTP: `POST /` with `Action=CompleteLifecycleAction`
- CLI: `aws autoscaling complete-lifecycle-action`
- boto3: `complete_lifecycle_action` (client `autoscaling`)
- IAM actions: `autoscaling:CompleteLifecycleAction`

Request (`CompleteLifecycleActionType`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `LifecycleHookName` | string | yes | length 1..255; pattern `^[A-Za-z0-9\-_\/]+$` | The name of the lifecycle hook. |
| `AutoScalingGroupName` | string | yes | length 1..1600; pattern `^[\u0020-\uD7FF\uE000-\uFFFD\uD800\uDC00-\uDBFF\uDFFF\r\n\t]*$` | The name of the Auto Scaling group. |
| `LifecycleActionToken` | string | no | length 36..36 | A universally unique identifier (UUID) that identifies a specific lifecycle action associated with an instance. Amazon EC2 Auto Scaling sends this token to the notification target you specified when you created the lifecycle hook. |
| `LifecycleActionResult` | string | yes |  | The action for the group to take. You can specify either `CONTINUE` or `ABANDON`. |
| `InstanceId` | string | no | length 1..19; pattern `^[\u0020-\uD7FF\uE000-\uFFFD\uD800\uDC00-\uDBFF\uDFFF\r\n\t]*$` | The ID of the instance. |

Response (`CompleteLifecycleActionAnswer`):

(no members)

Errors: [`ResourceContentionFault`](shapes-1.md#resourcecontentionfault)

### `CreateAutoScalingGroup`

- We strongly recommend using a launch template when calling this operation to ensure full functionality for Amazon EC2 Auto Scaling and Amazon EC2.<br>Creates an Auto Scaling group with the specified name and attributes.<br>If you exceed your maximum limit of Auto Scaling groups, the call fails. To query this limit, call the [DescribeAccountLimits](https://docs.aws.amazon.com/autoscaling/ec2/APIReference/API_DescribeAccountLimits.html) API. For information about updating this limit, see [Quotas for Amazon EC2 Auto Scaling](https://docs.aws.amazon.com/autoscaling/ec2/userguide/ec2-auto-scaling-quotas.html) in the Amazon EC2 Auto Scaling User Guide.<br>If you're new to Amazon EC2 Auto Scaling, see the introductory tutorials in [Get started with Amazon EC2 Auto Scaling](https://docs.aws.amazon.com/autoscaling/ec2/userguide/get-started-with-ec2-auto-scaling.html) in the Amazon EC2 Auto Scaling User Guide.<br>Every Auto Scaling group has three size properties (`DesiredCapacity`, `MaxSize`, and `MinSize`). Usually, you set these sizes based on a specific number of instances. However, if you configure a mixed instances policy that defines weights for the instance types, you must specify these sizes with the same units that you use for weighting instances.
- HTTP: `POST /` with `Action=CreateAutoScalingGroup`
- CLI: `aws autoscaling create-auto-scaling-group`
- boto3: `create_auto_scaling_group` (client `autoscaling`)
- IAM actions: `autoscaling:CreateAutoScalingGroup`, `autoscaling:CreateOrUpdateTags`, `iam:PassRole`

Request (`CreateAutoScalingGroupType`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `AutoScalingGroupName` | string | yes | length 1..255; pattern `^[\u0020-\uD7FF\uE000-\uFFFD\uD800\uDC00-\uDBFF\uDFFF\r\n\t]*$` | The name of the Auto Scaling group. This name must be unique per Region per account.<br>The name can contain any ASCII character 33 to 126 including most punctuation characters, digits, and upper and lowercased letters.<br>Note:<br>You cannot use a colon (:) in the name. |
| `LaunchConfigurationName` | string | no | length 1..255; pattern `^[\u0020-\uD7FF\uE000-\uFFFD\uD800\uDC00-\uDBFF\uDFFF\r\n\t]*$` | The name of the launch configuration to use to launch instances.<br>Conditional: You must specify either a launch template (`LaunchTemplate` or `MixedInstancesPolicy`) or a launch configuration (`LaunchConfigurationName` or `InstanceId`). |
| `LaunchTemplate` | [LaunchTemplateSpecification](shapes-1.md#launchtemplatespecification) | no |  | Information used to specify the launch template and version to use to launch instances.<br>Conditional: You must specify either a launch template (`LaunchTemplate` or `MixedInstancesPolicy`) or a launch configuration (`LaunchConfigurationName` or `InstanceId`).<br>Note:<br>The launch template that is specified must be configured for use with an Auto Scaling group. For more information, see [Create a launch template for an Auto Scaling group](https://docs.aws.amazon.com/autoscaling/ec2/userguide/create-launch-template.html) in the Amazon EC2 Auto Scaling User Guide. |
| `MixedInstancesPolicy` | [MixedInstancesPolicy](shapes-2.md#mixedinstancespolicy) | no |  | The mixed instances policy. For more information, see [Auto Scaling groups with multiple instance types and purchase options](https://docs.aws.amazon.com/autoscaling/ec2/userguide/ec2-auto-scaling-mixed-instances-groups.html) in the Amazon EC2 Auto Scaling User Guide. To learn how to prioritize multiple capacity types, see [Use Distribution Segments to target multiple capacity types](https://docs.aws.amazon.com/autoscaling/ec2/userguide/use-distribution-segments.html) in the Amazon EC2 Auto Scaling User Guide. |
| `InstanceId` | string | no | length 1..19; pattern `^[\u0020-\uD7FF\uE000-\uFFFD\uD800\uDC00-\uDBFF\uDFFF\r\n\t]*$` | The ID of the instance used to base the launch configuration on. If specified, Amazon EC2 Auto Scaling uses the configuration values from the specified instance to create a new launch configuration. To get the instance ID, use the Amazon EC2 [DescribeInstances](https://docs.aws.amazon.com/AWSEC2/latest/APIReference/API_DescribeInstances.html) API operation. For more information, see [Create an Auto Scaling group using parameters from an existing instance](https://docs.aws.amazon.com/autoscaling/ec2/userguide/create-asg-from-instance.html) in the Amazon EC2 Auto Scaling User Guide. |
| `MinSize` | integer | yes |  | The minimum size of the group. |
| `MaxSize` | integer | yes |  | The maximum size of the group.<br>Note:<br>With a mixed instances policy that uses instance weighting, Amazon EC2 Auto Scaling may need to go above `MaxSize` to meet your capacity requirements. In this event, Amazon EC2 Auto Scaling will never go above `MaxSize` by more than your largest instance weight (weights that define how many units each instance contributes to the desired capacity of the group). |
| `DesiredCapacity` | integer | no |  | The desired capacity is the initial capacity of the Auto Scaling group at the time of its creation and the capacity it attempts to maintain. It can scale beyond this capacity if you configure auto scaling. This number must be greater than or equal to the minimum size of the group and less than or equal to the maximum size of the group. If you do not specify a desired capacity, the default is the minimum size of the group. |
| `DefaultCooldown` | integer | no |  | Only needed if you use simple scaling policies.<br>The amount of time, in seconds, between one scaling activity ending and another one starting due to simple scaling policies. For more information, see [Scaling cooldowns for Amazon EC2 Auto Scaling](https://docs.aws.amazon.com/autoscaling/ec2/userguide/ec2-auto-scaling-scaling-cooldowns.html) in the Amazon EC2 Auto Scaling User Guide.<br>Default: `300` seconds |
| `AvailabilityZones` | list<string> | no |  | A list of Availability Zones where instances in the Auto Scaling group can be created. Used for launching into the default VPC subnet in each Availability Zone when not using the `VPCZoneIdentifier` property, or for attaching a network interface when an existing network interface ID is specified in a launch template. |
| `AvailabilityZoneIds` | list<string> | no |  | A list of Availability Zone IDs where the Auto Scaling group can launch instances. You cannot specify both AvailabilityZones and AvailabilityZoneIds in the same request. |
| `LoadBalancerNames` | list<string> | no |  | A list of Classic Load Balancers associated with this Auto Scaling group. For Application Load Balancers, Network Load Balancers, and Gateway Load Balancers, specify the `TargetGroupARNs` property instead. |
| `TargetGroupARNs` | list<string> | no |  | The Amazon Resource Names (ARN) of the Elastic Load Balancing target groups to associate with the Auto Scaling group. Instances are registered as targets with the target groups. The target groups receive incoming traffic and route requests to one or more registered targets. For more information, see [Use Elastic Load Balancing to distribute traffic across the instances in your Auto Scaling group](https://docs.aws.amazon.com/autoscaling/ec2/userguide/autoscaling-load-balancer.html) in the Amazon EC2 Auto Scaling User Guide. |
| `HealthCheckType` | string | no | length 1..32; pattern `^[\u0020-\uD7FF\uE000-\uFFFD\uD800\uDC00-\uDBFF\uDFFF\r\n\t]*$` | A comma-separated value string of one or more health check types.<br>The valid values are `EC2`, `EBS`, `ELB`, and `VPC_LATTICE`. `EC2` is the default health check and cannot be disabled. For more information, see [Health checks for instances in an Auto Scaling group](https://docs.aws.amazon.com/autoscaling/ec2/userguide/ec2-auto-scaling-health-checks.html) in the Amazon EC2 Auto Scaling User Guide.<br>Only specify `EC2` if you must clear a value that was previously set. |
| `HealthCheckGracePeriod` | integer | no |  | The amount of time, in seconds, that Amazon EC2 Auto Scaling waits before checking the health status of an EC2 instance that has come into service and marking it unhealthy due to a failed health check. This is useful if your instances do not immediately pass their health checks after they enter the `InService` state. For more information, see [Set the health check grace period for an Auto Scaling group](https://docs.aws.amazon.com/autoscaling/ec2/userguide/health-check-grace-period.html) in the Amazon EC2 Auto Scaling User Guide.<br>Default: `0` seconds |
| `PlacementGroup` | string | no | length 1..255; pattern `^[\u0020-\uD7FF\uE000-\uFFFD\uD800\uDC00-\uDBFF\uDFFF\r\n\t]*$` | The name of the placement group into which to launch your instances. For more information, see [Placement groups](https://docs.aws.amazon.com/AWSEC2/latest/UserGuide/placement-groups.html) in the Amazon EC2 User Guide.<br>Note:<br>A cluster placement group is a logical grouping of instances within a single Availability Zone. You cannot specify multiple Availability Zones and a cluster placement group. |
| `VPCZoneIdentifier` | string | no | length 1..5000; pattern `^[\u0020-\uD7FF\uE000-\uFFFD\uD800\uDC00-\uDBFF\uDFFF\r\n\t]*$` | A comma-separated list of subnet IDs for a virtual private cloud (VPC) where instances in the Auto Scaling group can be created. If you specify `VPCZoneIdentifier` with `AvailabilityZones`, the subnets that you specify must reside in those Availability Zones. |
| `TerminationPolicies` | list<string> | no |  | A policy or a list of policies that are used to select the instance to terminate. These policies are executed in the order that you list them. For more information, see [Configure termination policies for Amazon EC2 Auto Scaling](https://docs.aws.amazon.com/autoscaling/ec2/userguide/ec2-auto-scaling-termination-policies.html) in the Amazon EC2 Auto Scaling User Guide.<br>Valid values: `Default` \| `AllocationStrategy` \| `ClosestToNextInstanceHour` \| `NewestInstance` \| `OldestInstance` \| `OldestLaunchConfiguration` \| `OldestLaunchTemplate` \| `arn:aws:lambda:region:account-id:function:my-function:my-alias` |
| `NewInstancesProtectedFromScaleIn` | boolean | no |  | Indicates whether newly launched instances are protected from termination by Amazon EC2 Auto Scaling when scaling in. For more information about preventing instances from terminating on scale in, see [Use instance scale-in protection](https://docs.aws.amazon.com/autoscaling/ec2/userguide/ec2-auto-scaling-instance-protection.html) in the Amazon EC2 Auto Scaling User Guide. |
| `CapacityRebalance` | boolean | no |  | Indicates whether Capacity Rebalancing is enabled. Otherwise, Capacity Rebalancing is disabled. When you turn on Capacity Rebalancing, Amazon EC2 Auto Scaling attempts to launch a Spot Instance whenever Amazon EC2 notifies that a Spot Instance is at an elevated risk of interruption. After launching a new instance, it then terminates an old instance. For more information, see [Use Capacity Rebalancing to handle Amazon EC2 Spot Interruptions](https://docs.aws.amazon.com/autoscaling/ec2/userguide/ec2-auto-scaling-capacity-rebalancing.html) in the in the Amazon EC2 Auto Scaling User Guide. |
| `LifecycleHookSpecificationList` | list<[LifecycleHookSpecification](shapes-1.md#lifecyclehookspecification)> | no |  | One or more lifecycle hooks to add to the Auto Scaling group before instances are launched. |
| `DeletionProtection` | [DeletionProtection](shapes-1.md#deletionprotection) | no |  | The deletion protection setting for the Auto Scaling group. This setting helps safeguard your Auto Scaling group and its instances by controlling whether the `DeleteAutoScalingGroup` operation is allowed. When deletion protection is enabled, users cannot delete the Auto Scaling group according to the specified protection level until the setting is changed back to a less restrictive level.<br>The valid values are `none`, `prevent-force-deletion`, and `prevent-all-deletion`.<br>Default: `none`<br>For more information, see [Configure deletion protection for your Amazon EC2 Auto Scaling resources](https://docs.aws.amazon.com/autoscaling/ec2/userguide/resource-deletion-protection.html) in the Amazon EC2 Auto Scaling User Guide. |
| `Tags` | list<[Tag](shapes-1.md#tag)> | no |  | One or more tags. You can tag your Auto Scaling group and propagate the tags to the Amazon EC2 instances it launches. Tags are not propagated to Amazon EBS volumes. To add tags to Amazon EBS volumes, specify the tags in a launch template but use caution. If the launch template specifies an instance tag with a key that is also specified for the Auto Scaling group, Amazon EC2 Auto Scaling overrides the value of that instance tag with the value specified by the Auto Scaling group. For more information, see [Tag Auto Scaling groups and instances](https://docs.aws.amazon.com/autoscaling/ec2/userguide/ec2-auto-scaling-tagging.html) in the Amazon EC2 Auto Scaling User Guide. |
| `ServiceLinkedRoleARN` | string | no | length 1..1600; pattern `^[\u0020-\uD7FF\uE000-\uFFFD\uD800\uDC00-\uDBFF\uDFFF\r\n\t]*$` | The Amazon Resource Name (ARN) of the service-linked role that the Auto Scaling group uses to call other Amazon Web Services service on your behalf. By default, Amazon EC2 Auto Scaling uses a service-linked role named `AWSServiceRoleForAutoScaling`, which it creates if it does not exist. For more information, see [Service-linked roles](https://docs.aws.amazon.com/autoscaling/ec2/userguide/autoscaling-service-linked-role.html) in the Amazon EC2 Auto Scaling User Guide. |
| `MaxInstanceLifetime` | integer | no |  | The maximum amount of time, in seconds, that an instance can be in service. The default is null. If specified, the value must be either 0 or a number equal to or greater than 86,400 seconds (1 day). For more information, see [Replace Auto Scaling instances based on maximum instance lifetime](https://docs.aws.amazon.com/autoscaling/ec2/userguide/asg-max-instance-lifetime.html) in the Amazon EC2 Auto Scaling User Guide. |
| `Context` | string | no |  | Reserved. |
| `DesiredCapacityType` | string | no | length 1..255; pattern `^[\u0020-\uD7FF\uE000-\uFFFD\uD800\uDC00-\uDBFF\uDFFF\r\n\t]*$` | The unit of measurement for the value specified for desired capacity. Amazon EC2 Auto Scaling supports `DesiredCapacityType` for attribute-based instance type selection only. For more information, see [Create a mixed instances group using attribute-based instance type selection](https://docs.aws.amazon.com/autoscaling/ec2/userguide/create-mixed-instances-group-attribute-based-instance-type-selection.html) in the Amazon EC2 Auto Scaling User Guide.<br>By default, Amazon EC2 Auto Scaling specifies `units`, which translates into number of instances.<br>Valid values: `units` \| `vcpu` \| `memory-mib` |
| `DefaultInstanceWarmup` | integer | no |  | The amount of time, in seconds, until a new instance is considered to have finished initializing and resource consumption to become stable after it enters the `InService` state.<br>During an instance refresh, Amazon EC2 Auto Scaling waits for the warm-up period after it replaces an instance before it moves on to replacing the next instance. Amazon EC2 Auto Scaling also waits for the warm-up period before aggregating the metrics for new instances with existing instances in the Amazon CloudWatch metrics that are used for scaling, resulting in more reliable usage data. For more information, see [Set the default instance warmup for an Auto Scaling group](https://docs.aws.amazon.com/autoscaling/ec2/userguide/ec2-auto-scaling-default-instance-warmup.html) in the Amazon EC2 Auto Scaling User Guide.<br>Important:<br>To manage various warm-up settings at the group level, we recommend that you set the default instance warmup, even if it is set to 0 seconds. To remove a value that you previously set, include the property but specify `-1` for the value. However, we strongly recommend keeping the default instance warmup enabled by specifying a value of `0` or other nominal value.<br>Default: None |
| `TrafficSources` | list<[TrafficSourceIdentifier](shapes-1.md#trafficsourceidentifier)> | no |  | The list of traffic sources to attach to this Auto Scaling group. You can use any of the following as traffic sources for an Auto Scaling group: Classic Load Balancer, Application Load Balancer, Gateway Load Balancer, Network Load Balancer, and VPC Lattice. |
| `InstanceMaintenancePolicy` | [InstanceMaintenancePolicy](shapes-1.md#instancemaintenancepolicy) | no |  | An instance maintenance policy. For more information, see [Set instance maintenance policy](https://docs.aws.amazon.com/autoscaling/ec2/userguide/ec2-auto-scaling-instance-maintenance-policy.html) in the Amazon EC2 Auto Scaling User Guide. |
| `AvailabilityZoneDistribution` | [AvailabilityZoneDistribution](shapes-1.md#availabilityzonedistribution) | no |  | The instance capacity distribution across Availability Zones. |
| `AvailabilityZoneImpairmentPolicy` | [AvailabilityZoneImpairmentPolicy](shapes-1.md#availabilityzoneimpairmentpolicy) | no |  | The policy for Availability Zone impairment. |
| `SkipZonalShiftValidation` | boolean | no |  | If you enable zonal shift with cross-zone disabled load balancers, capacity could become imbalanced across Availability Zones. To skip the validation, specify `true`. For more information, see [Auto Scaling group zonal shift](https://docs.aws.amazon.com/autoscaling/ec2/userguide/ec2-auto-scaling-zonal-shift.html) in the Amazon EC2 Auto Scaling User Guide. |
| `CapacityReservationSpecification` | [CapacityReservationSpecification](shapes-1.md#capacityreservationspecification) | no |  | The capacity reservation specification for the Auto Scaling group. |
| `InstanceLifecyclePolicy` | [InstanceLifecyclePolicy](shapes-1.md#instancelifecyclepolicy) | no |  | The instance lifecycle policy for the Auto Scaling group. This policy controls instance behavior when an instance transitions through its lifecycle states. Configure retention triggers to specify when instances should move to a `Retained` state instead of automatic termination.<br>For more information, see [Control instance retention with instance lifecycle policies](https://docs.aws.amazon.com/autoscaling/ec2/userguide/instance-lifecycle-policy.html) in the Amazon EC2 Auto Scaling User Guide.<br>Note:<br>Instances in a Retained state will continue to incur standard EC2 charges until terminated. |
| `Operator` | [Operator](shapes-1.md#operator) | no |  | The entity that manages the Auto Scaling group. If you specify this parameter, Amazon EC2 Auto Scaling passes the operator identity to EC2 for instance launches and only allows the designated operator to make changes to the Auto Scaling group. All mutating API calls from non-operator callers are rejected with an `AccessDenied` exception. |

Response: none

Errors: [`AlreadyExistsFault`](shapes-1.md#alreadyexistsfault), [`LimitExceededFault`](shapes-1.md#limitexceededfault), [`ResourceContentionFault`](shapes-1.md#resourcecontentionfault), [`ServiceLinkedRoleFailure`](shapes-1.md#servicelinkedrolefailure)

Example from the model (`smithy.api#examples` of `CreateAutoScalingGroup`, lines 3350-3368 of the model file, verbatim): To create an Auto Scaling group with an attached target group

```json
          {
            "title": "To create an Auto Scaling group with an attached target group",
            "documentation": "This example creates an Auto Scaling group and attaches the specified target group.",
            "input": {
              "AutoScalingGroupName": "my-auto-scaling-group",
              "LaunchTemplate": {
                "LaunchTemplateName": "my-template-for-auto-scaling",
                "Version": "$Default"
              },
              "MinSize": 1,
              "MaxSize": 3,
              "TargetGroupARNs": [
                "arn:aws:elasticloadbalancing:us-west-2:123456789012:targetgroup/my-targets/73e2d6bc24d8a067"
              ],
              "HealthCheckType": "ELB",
              "HealthCheckGracePeriod": 300,
              "VPCZoneIdentifier": "subnet-057fa0918fEXAMPLE, subnet-610acd08EXAMPLE"
            }
          },
```

Example from the model (`smithy.api#examples` of `CreateAutoScalingGroup`, lines 3369-3407 of the model file, verbatim): To create an Auto Scaling group with a mixed instances policy

```json
          {
            "title": "To create an Auto Scaling group with a mixed instances policy",
            "documentation": "This example creates an Auto Scaling group with a mixed instances policy. It specifies the c5.large, c5a.large, and c6g.large instance types and defines a different launch template for the c6g.large instance type.",
            "input": {
              "AutoScalingGroupName": "my-asg",
              "MixedInstancesPolicy": {
                "LaunchTemplate": {
                  "LaunchTemplateSpecification": {
                    "LaunchTemplateName": "my-launch-template-for-x86",
                    "Version": "$Default"
                  },
                  "Overrides": [
                    {
                      "InstanceType": "c6g.large",
                      "LaunchTemplateSpecification": {
                        "LaunchTemplateName": "my-launch-template-for-arm",
                        "Version": "$Default"
                      }
                    },
                    {
                      "InstanceType": "c5.large"
                    },
                    {
                      "InstanceType": "c5a.large"
                    }
                  ]
                },
                "InstancesDistribution": {
                  "OnDemandBaseCapacity": 1,
                  "OnDemandPercentageAboveBaseCapacity": 50,
                  "SpotAllocationStrategy": "price-capacity-optimized"
                }
              },
              "MinSize": 1,
              "MaxSize": 5,
              "DesiredCapacity": 3,
              "VPCZoneIdentifier": "subnet-057fa0918fEXAMPLE, subnet-610acd08EXAMPLE"
            }
          },
```

Example from the model (`smithy.api#examples` of `CreateAutoScalingGroup`, lines 3408-3447 of the model file, verbatim): To create an Auto Scaling group using attribute-based instance type selection

```json
          {
            "title": "To create an Auto Scaling group using attribute-based instance type selection",
            "documentation": "This example creates an Auto Scaling group using attribute-based instance type selection. It requires the instance types to have a minimum of four vCPUs and a maximum of eight vCPUs, a minimum of 16,384 MiB of memory, and an Intel manufactured CPU.",
            "input": {
              "AutoScalingGroupName": "my-asg",
              "MixedInstancesPolicy": {
                "LaunchTemplate": {
                  "LaunchTemplateSpecification": {
                    "LaunchTemplateName": "my-template-for-auto-scaling",
                    "Version": "$Default"
                  },
                  "Overrides": [
                    {
                      "InstanceRequirements": {
                        "VCpuCount": {
                          "Min": 4,
                          "Max": 8
                        },
                        "MemoryMiB": {
                          "Min": 16384
                        },
                        "CpuManufacturers": [
                          "intel"
                        ]
                      }
                    }
                  ]
                },
                "InstancesDistribution": {
                  "OnDemandPercentageAboveBaseCapacity": 50,
                  "SpotAllocationStrategy": "price-capacity-optimized"
                }
              },
              "MinSize": 0,
              "MaxSize": 100,
              "DesiredCapacity": 4,
              "DesiredCapacityType": "units",
              "VPCZoneIdentifier": "subnet-057fa0918fEXAMPLE, subnet-610acd08EXAMPLE"
            }
          },
```

Example from the model (`smithy.api#examples` of `CreateAutoScalingGroup`, lines 3448-3494 of the model file, verbatim): To create an Auto Scaling group using Distribution Segments

```json
          {
            "title": "To create an Auto Scaling group using Distribution Segments",
            "documentation": "This example creates an Auto Scaling group that uses Distribution Segments to prioritize On-Demand Capacity Reservations, Capacity Blocks, interruptible Capacity Reservations, and then On-Demand capacity.",
            "input": {
              "AutoScalingGroupName": "my-asg",
              "MixedInstancesPolicy": {
                "LaunchTemplate": {
                  "LaunchTemplateSpecification": {
                    "LaunchTemplateName": "my-template-for-auto-scaling",
                    "Version": "$Default"
                  },
                  "Overrides": [
                    {
                      "InstanceType": "m5.24xlarge"
                    },
                    {
                      "InstanceType": "p5.48xlarge"
                    }
                  ]
                },
                "InstancesDistribution": {
                  "OnDemandAllocationStrategy": "prioritized",
                  "DistributionSegments": [
                    {
                      "TargetCapacityTypes": [
                        "on-demand-capacity-reservation",
                        "capacity-block",
                        "interruptible-capacity-reservation",
                        "on-demand"
                      ]
                    }
                  ]
                }
              },
              "CapacityReservationSpecification": {
                "CapacityReservationTarget": {
                  "CapacityReservationResourceGroupArns": [
                    "arn:aws:resource-groups:us-east-1:123456789012:group/my-capacity-reservation-group"
                  ]
                }
              },
              "MinSize": 0,
              "MaxSize": 10,
              "DesiredCapacity": 5,
              "VPCZoneIdentifier": "subnet-057fa0918fEXAMPLE"
            }
          },
```

Example from the model (`smithy.api#examples` of `CreateAutoScalingGroup`, lines 3495-3510 of the model file, verbatim): To create an Auto Scaling group

```json
          {
            "title": "To create an Auto Scaling group",
            "documentation": "This example creates an Auto Scaling group.",
            "input": {
              "AutoScalingGroupName": "my-auto-scaling-group",
              "LaunchTemplate": {
                "LaunchTemplateName": "my-template-for-auto-scaling",
                "Version": "$Default"
              },
              "MinSize": 1,
              "MaxSize": 3,
              "MaxInstanceLifetime": 2592000,
              "DefaultInstanceWarmup": 120,
              "VPCZoneIdentifier": "subnet-057fa0918fEXAMPLE"
            }
          }
```

### `CreateLaunchConfiguration`

- Creates a launch configuration.<br>If you exceed your maximum limit of launch configurations, the call fails. To query this limit, call the [DescribeAccountLimits](https://docs.aws.amazon.com/autoscaling/ec2/APIReference/API_DescribeAccountLimits.html) API. For information about updating this limit, see [Quotas for Amazon EC2 Auto Scaling](https://docs.aws.amazon.com/autoscaling/ec2/userguide/ec2-auto-scaling-quotas.html) in the Amazon EC2 Auto Scaling User Guide.<br>For more information, see [Launch configurations](https://docs.aws.amazon.com/autoscaling/ec2/userguide/launch-configurations.html) in the Amazon EC2 Auto Scaling User Guide.<br>Note:<br>Amazon EC2 Auto Scaling configures instances launched as part of an Auto Scaling group using either a launch template or a launch configuration. We strongly recommend that you do not use launch configurations. They do not provide full functionality for Amazon EC2 Auto Scaling or Amazon EC2. For information about using launch templates, see [Launch templates](https://docs.aws.amazon.com/autoscaling/ec2/userguide/launch-templates.html) in the Amazon EC2 Auto Scaling User Guide.
- HTTP: `POST /` with `Action=CreateLaunchConfiguration`
- CLI: `aws autoscaling create-launch-configuration`
- boto3: `create_launch_configuration` (client `autoscaling`)
- IAM actions: `autoscaling:CreateLaunchConfiguration`, `iam:PassRole`

Request (`CreateLaunchConfigurationType`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `LaunchConfigurationName` | string | yes | length 1..255; pattern `^[\u0020-\uD7FF\uE000-\uFFFD\uD800\uDC00-\uDBFF\uDFFF\r\n\t]*$` | The name of the launch configuration. This name must be unique per Region per account. |
| `ImageId` | string | no | length 1..255; pattern `^[\u0020-\uD7FF\uE000-\uFFFD\uD800\uDC00-\uDBFF\uDFFF\r\n\t]*$` | The ID of the Amazon Machine Image (AMI) that was assigned during registration. For more information, see [Find a Linux AMI](https://docs.aws.amazon.com/AWSEC2/latest/UserGuide/finding-an-ami.html) in the Amazon EC2 User Guide.<br>If you specify `InstanceId`, an `ImageId` is not required. |
| `KeyName` | string | no | length 1..255; pattern `^[\u0020-\uD7FF\uE000-\uFFFD\uD800\uDC00-\uDBFF\uDFFF\r\n\t]*$` | The name of the key pair. For more information, see [Amazon EC2 key pairs and Amazon EC2 instances](https://docs.aws.amazon.com/AWSEC2/latest/UserGuide/ec2-key-pairs.html) in the Amazon EC2 User Guide. |
| `SecurityGroups` | list<string> | no |  | A list that contains the security group IDs to assign to the instances in the Auto Scaling group. For more information, see [Control traffic to your Amazon Web Services resources using security groups](https://docs.aws.amazon.com/vpc/latest/userguide/vpc-security-groups.html) in the Amazon Virtual Private Cloud User Guide. |
| `ClassicLinkVPCId` | string | no | length 1..255; pattern `^[\u0020-\uD7FF\uE000-\uFFFD\uD800\uDC00-\uDBFF\uDFFF\r\n\t]*$` | Available for backward compatibility. |
| `ClassicLinkVPCSecurityGroups` | list<string> | no |  | Available for backward compatibility. |
| `UserData` | string | no | length 0..21847; pattern `^[\u0020-\uD7FF\uE000-\uFFFD\uD800\uDC00-\uDBFF\uDFFF\r\n\t]*$` | The user data to make available to the launched EC2 instances. For more information, see [Instance metadata and user data](https://docs.aws.amazon.com/AWSEC2/latest/UserGuide/ec2-instance-metadata.html) (Linux) and [Instance metadata and user data](https://docs.aws.amazon.com/AWSEC2/latest/WindowsGuide/ec2-instance-metadata.html) (Windows). If you are using a command line tool, base64-encoding is performed for you, and you can load the text from a file. Otherwise, you must provide base64-encoded text. User data is limited to 16 KB. |
| `InstanceId` | string | no | length 1..19; pattern `^[\u0020-\uD7FF\uE000-\uFFFD\uD800\uDC00-\uDBFF\uDFFF\r\n\t]*$` | The ID of the instance to use to create the launch configuration. The new launch configuration derives attributes from the instance, except for the block device mapping.<br>To create a launch configuration with a block device mapping or override any other instance attributes, specify them as part of the same request.<br>For more information, see [Create a launch configuration](https://docs.aws.amazon.com/autoscaling/ec2/userguide/create-launch-config.html) in the Amazon EC2 Auto Scaling User Guide. |
| `InstanceType` | string | no | length 1..255; pattern `^[\u0020-\uD7FF\uE000-\uFFFD\uD800\uDC00-\uDBFF\uDFFF\r\n\t]*$` | Specifies the instance type of the EC2 instance. For information about available instance types, see [Available instance types](https://docs.aws.amazon.com/AWSEC2/latest/UserGuide/instance-types.html#AvailableInstanceTypes) in the Amazon EC2 User Guide.<br>If you specify `InstanceId`, an `InstanceType` is not required. |
| `KernelId` | string | no | length 1..255; pattern `^[\u0020-\uD7FF\uE000-\uFFFD\uD800\uDC00-\uDBFF\uDFFF\r\n\t]*$` | The ID of the kernel associated with the AMI.<br>Note:<br>We recommend that you use PV-GRUB instead of kernels and RAM disks. For more information, see [User provided kernels](https://docs.aws.amazon.com/AWSEC2/latest/UserGuide/UserProvidedKernels.html) in the Amazon EC2 User Guide. |
| `RamdiskId` | string | no | length 1..255; pattern `^[\u0020-\uD7FF\uE000-\uFFFD\uD800\uDC00-\uDBFF\uDFFF\r\n\t]*$` | The ID of the RAM disk to select.<br>Note:<br>We recommend that you use PV-GRUB instead of kernels and RAM disks. For more information, see [User provided kernels](https://docs.aws.amazon.com/AWSEC2/latest/UserGuide/UserProvidedKernels.html) in the Amazon EC2 User Guide. |
| `BlockDeviceMappings` | list<[BlockDeviceMapping](shapes-1.md#blockdevicemapping)> | no |  | The block device mapping entries that define the block devices to attach to the instances at launch. By default, the block devices specified in the block device mapping for the AMI are used. For more information, see [Block device mappings](https://docs.aws.amazon.com/AWSEC2/latest/UserGuide/block-device-mapping-concepts.html) in the Amazon EC2 User Guide. |
| `InstanceMonitoring` | [InstanceMonitoring](shapes-1.md#instancemonitoring) | no |  | Controls whether instances in this group are launched with detailed (`true`) or basic (`false`) monitoring.<br>The default value is `true` (enabled).<br>Important:<br>When detailed monitoring is enabled, Amazon CloudWatch generates metrics every minute and your account is charged a fee. When you disable detailed monitoring, CloudWatch generates metrics every 5 minutes. For more information, see [Configure monitoring for Auto Scaling instances](https://docs.aws.amazon.com/autoscaling/latest/userguide/enable-as-instance-metrics.html) in the Amazon EC2 Auto Scaling User Guide. |
| `SpotPrice` | string | no | length 1..255 | The maximum hourly price to be paid for any Spot Instance launched to fulfill the request. Spot Instances are launched when the price you specify exceeds the current Spot price. For more information, see [Request Spot Instances for fault-tolerant and flexible applications](https://docs.aws.amazon.com/autoscaling/ec2/userguide/launch-template-spot-instances.html) in the Amazon EC2 Auto Scaling User Guide.<br>Valid Range: Minimum value of 0.001<br>Note:<br>When you change your maximum price by creating a new launch configuration, running instances will continue to run as long as the maximum price for those running instances is higher than the current Spot price. |
| `IamInstanceProfile` | string | no | length 1..1600; pattern `^[\u0020-\uD7FF\uE000-\uFFFD\uD800\uDC00-\uDBFF\uDFFF\r\n\t]*$` | The name or the Amazon Resource Name (ARN) of the instance profile associated with the IAM role for the instance. The instance profile contains the IAM role. For more information, see [IAM role for applications that run on Amazon EC2 instances](https://docs.aws.amazon.com/autoscaling/ec2/userguide/us-iam-role.html) in the Amazon EC2 Auto Scaling User Guide. |
| `EbsOptimized` | boolean | no |  | Specifies whether the launch configuration is optimized for EBS I/O (`true`) or not (`false`). The optimization provides dedicated throughput to Amazon EBS and an optimized configuration stack to provide optimal I/O performance. This optimization is not available with all instance types. Additional fees are incurred when you enable EBS optimization for an instance type that is not EBS-optimized by default. For more information, see [Amazon EBS-optimized instances](https://docs.aws.amazon.com/AWSEC2/latest/UserGuide/ebs-optimized.html) in the Amazon EC2 User Guide.<br>The default value is `false`. |
| `AssociatePublicIpAddress` | boolean | no |  | Specifies whether to assign a public IPv4 address to the group's instances. If the instance is launched into a default subnet, the default is to assign a public IPv4 address, unless you disabled the option to assign a public IPv4 address on the subnet. If the instance is launched into a nondefault subnet, the default is not to assign a public IPv4 address, unless you enabled the option to assign a public IPv4 address on the subnet.<br>If you specify `true`, each instance in the Auto Scaling group receives a unique public IPv4 address. For more information, see [Provide network connectivity for your Auto Scaling instances using Amazon VPC](https://docs.aws.amazon.com/autoscaling/ec2/userguide/asg-in-vpc.html) in the Amazon EC2 Auto Scaling User Guide.<br>If you specify this property, you must specify at least one subnet for `VPCZoneIdentifier` when you create your group. |
| `PlacementTenancy` | string | no | length 1..64; pattern `^[\u0020-\uD7FF\uE000-\uFFFD\uD800\uDC00-\uDBFF\uDFFF\r\n\t]*$` | The tenancy of the instance, either `default` or `dedicated`. An instance with `dedicated` tenancy runs on isolated, single-tenant hardware and can only be launched into a VPC. To launch dedicated instances into a shared tenancy VPC (a VPC with the instance placement tenancy attribute set to `default`), you must set the value of this property to `dedicated`.<br>If you specify `PlacementTenancy`, you must specify at least one subnet for `VPCZoneIdentifier` when you create your group.<br>Valid values: `default` \| `dedicated` |
| `MetadataOptions` | [InstanceMetadataOptions](shapes-1.md#instancemetadataoptions) | no |  | The metadata options for the instances. For more information, see [Configure the instance metadata options](https://docs.aws.amazon.com/autoscaling/ec2/userguide/create-launch-config.html#launch-configurations-imds) in the Amazon EC2 Auto Scaling User Guide. |

Response: none

Errors: [`AlreadyExistsFault`](shapes-1.md#alreadyexistsfault), [`LimitExceededFault`](shapes-1.md#limitexceededfault), [`ResourceContentionFault`](shapes-1.md#resourcecontentionfault)

Example from the model (`smithy.api#examples` of `CreateLaunchConfiguration`, lines 3763-3775 of the model file, verbatim): To create a launch configuration

```json
          {
            "title": "To create a launch configuration",
            "documentation": "This example creates a launch configuration.",
            "input": {
              "LaunchConfigurationName": "my-launch-config",
              "ImageId": "ami-12345678",
              "SecurityGroups": [
                "sg-eb2af88e"
              ],
              "InstanceType": "m3.medium",
              "IamInstanceProfile": "my-iam-role"
            }
          }
```

### `CreateOrUpdateTags`

- Creates or updates tags for the specified Auto Scaling group.<br>When you specify a tag with a key that already exists, the operation overwrites the previous tag definition, and you do not get an error message.<br>For more information, see [Tag Auto Scaling groups and instances](https://docs.aws.amazon.com/autoscaling/ec2/userguide/ec2-auto-scaling-tagging.html) in the Amazon EC2 Auto Scaling User Guide.
- HTTP: `POST /` with `Action=CreateOrUpdateTags`
- CLI: `aws autoscaling create-or-update-tags`
- boto3: `create_or_update_tags` (client `autoscaling`)
- IAM actions: `autoscaling:CreateOrUpdateTags`

Request (`CreateOrUpdateTagsType`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Tags` | list<[Tag](shapes-1.md#tag)> | yes |  | One or more tags. |

Response: none

Errors: [`AlreadyExistsFault`](shapes-1.md#alreadyexistsfault), [`LimitExceededFault`](shapes-1.md#limitexceededfault), [`ResourceContentionFault`](shapes-1.md#resourcecontentionfault), [`ResourceInUseFault`](shapes-1.md#resourceinusefault)

Example from the model (`smithy.api#examples` of `CreateOrUpdateTags`, lines 3925-3946 of the model file, verbatim): To create or update tags for an Auto Scaling group

```json
          {
            "title": "To create or update tags for an Auto Scaling group",
            "documentation": "This example adds two tags to the specified Auto Scaling group.",
            "input": {
              "Tags": [
                {
                  "ResourceId": "my-auto-scaling-group",
                  "ResourceType": "auto-scaling-group",
                  "Key": "Role",
                  "Value": "WebServer",
                  "PropagateAtLaunch": true
                },
                {
                  "ResourceId": "my-auto-scaling-group",
                  "ResourceType": "auto-scaling-group",
                  "Key": "Dept",
                  "Value": "Research",
                  "PropagateAtLaunch": true
                }
              ]
            }
          }
```

### `DeleteAutoScalingGroup`

- Deletes the specified Auto Scaling group.<br>If the group has instances or scaling activities in progress, you must specify the option to force the deletion in order for it to succeed. The force delete operation will also terminate the EC2 instances. If the group has a warm pool, the force delete option also deletes the warm pool.<br>To remove instances from the Auto Scaling group before deleting it, call the [DetachInstances](https://docs.aws.amazon.com/autoscaling/ec2/APIReference/API_DetachInstances.html) API with the list of instances and the option to decrement the desired capacity. This ensures that Amazon EC2 Auto Scaling does not launch replacement instances.<br>To terminate all instances before deleting the Auto Scaling group, call the [UpdateAutoScalingGroup](https://docs.aws.amazon.com/autoscaling/ec2/APIReference/API_UpdateAutoScalingGroup.html) API and set the minimum size and desired capacity of the Auto Scaling group to zero.<br>If the group has scaling policies, deleting the group deletes the policies, the underlying alarm actions, and any alarm that no longer has an associated action.<br>For more information, see [Delete your Auto Scaling infrastructure](https://docs.aws.amazon.com/autoscaling/ec2/userguide/as-process-shutdown.html) in the Amazon EC2 Auto Scaling User Guide.
- HTTP: `POST /` with `Action=DeleteAutoScalingGroup`
- CLI: `aws autoscaling delete-auto-scaling-group`
- boto3: `delete_auto_scaling_group` (client `autoscaling`)
- IAM actions: `autoscaling:DeleteAutoScalingGroup`

Request (`DeleteAutoScalingGroupType`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `AutoScalingGroupName` | string | yes | length 1..255; pattern `^[\u0020-\uD7FF\uE000-\uFFFD\uD800\uDC00-\uDBFF\uDFFF\r\n\t]*$` | The name of the Auto Scaling group. |
| `ForceDelete` | boolean | no |  | Specifies that the group is to be deleted along with all instances associated with the group, without waiting for all instances to be terminated. This action also deletes any outstanding lifecycle actions associated with the group. |

Response: none

Errors: [`ResourceContentionFault`](shapes-1.md#resourcecontentionfault), [`ResourceInUseFault`](shapes-1.md#resourceinusefault), [`ScalingActivityInProgressFault`](shapes-1.md#scalingactivityinprogressfault)

Example from the model (`smithy.api#examples` of `DeleteAutoScalingGroup`, lines 4038-4044 of the model file, verbatim): To delete an Auto Scaling group

```json
          {
            "title": "To delete an Auto Scaling group",
            "documentation": "This example deletes the specified Auto Scaling group.",
            "input": {
              "AutoScalingGroupName": "my-auto-scaling-group"
            }
          },
```

Example from the model (`smithy.api#examples` of `DeleteAutoScalingGroup`, lines 4045-4052 of the model file, verbatim): To delete an Auto Scaling group and all its instances

```json
          {
            "title": "To delete an Auto Scaling group and all its instances",
            "documentation": "This example deletes the specified Auto Scaling group and all its instances.",
            "input": {
              "AutoScalingGroupName": "my-auto-scaling-group",
              "ForceDelete": true
            }
          }
```

### `DeleteLaunchConfiguration`

- Deletes the specified launch configuration.<br>The launch configuration must not be attached to an Auto Scaling group. When this call completes, the launch configuration is no longer available for use.
- HTTP: `POST /` with `Action=DeleteLaunchConfiguration`
- CLI: `aws autoscaling delete-launch-configuration`
- boto3: `delete_launch_configuration` (client `autoscaling`)
- IAM actions: `autoscaling:DeleteLaunchConfiguration`

Request (`LaunchConfigurationNameType`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `LaunchConfigurationName` | string | yes | length 1..255; pattern `^[\u0020-\uD7FF\uE000-\uFFFD\uD800\uDC00-\uDBFF\uDFFF\r\n\t]*$` | The name of the launch configuration. |

Response: none

Errors: [`ResourceContentionFault`](shapes-1.md#resourcecontentionfault), [`ResourceInUseFault`](shapes-1.md#resourceinusefault)

Example from the model (`smithy.api#examples` of `DeleteLaunchConfiguration`, lines 4094-4100 of the model file, verbatim): To delete a launch configuration

```json
          {
            "title": "To delete a launch configuration",
            "documentation": "This example deletes the specified launch configuration.",
            "input": {
              "LaunchConfigurationName": "my-launch-config"
            }
          }
```

### `DeleteLifecycleHook`

- Deletes the specified lifecycle hook.<br>If there are any outstanding lifecycle actions, they are completed first (`ABANDON` for launching instances, `CONTINUE` for terminating instances).
- HTTP: `POST /` with `Action=DeleteLifecycleHook`
- CLI: `aws autoscaling delete-lifecycle-hook`
- boto3: `delete_lifecycle_hook` (client `autoscaling`)
- IAM actions: `autoscaling:DeleteLifecycleHook`

Request (`DeleteLifecycleHookType`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `LifecycleHookName` | string | yes | length 1..255; pattern `^[A-Za-z0-9\-_\/]+$` | The name of the lifecycle hook. |
| `AutoScalingGroupName` | string | yes | length 1..255; pattern `^[\u0020-\uD7FF\uE000-\uFFFD\uD800\uDC00-\uDBFF\uDFFF\r\n\t]*$` | The name of the Auto Scaling group. |

Response (`DeleteLifecycleHookAnswer`):

(no members)

Errors: [`ResourceContentionFault`](shapes-1.md#resourcecontentionfault)

Example from the model (`smithy.api#examples` of `DeleteLifecycleHook`, lines 4120-4127 of the model file, verbatim): To delete a lifecycle hook

```json
          {
            "title": "To delete a lifecycle hook",
            "documentation": "This example deletes the specified lifecycle hook.",
            "input": {
              "LifecycleHookName": "my-lifecycle-hook",
              "AutoScalingGroupName": "my-auto-scaling-group"
            }
          }
```

### `DeleteNotificationConfiguration`

- Deletes the specified notification.
- HTTP: `POST /` with `Action=DeleteNotificationConfiguration`
- CLI: `aws autoscaling delete-notification-configuration`
- boto3: `delete_notification_configuration` (client `autoscaling`)
- IAM actions: `autoscaling:DeleteNotificationConfiguration`

Request (`DeleteNotificationConfigurationType`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `AutoScalingGroupName` | string | yes | length 1..255; pattern `^[\u0020-\uD7FF\uE000-\uFFFD\uD800\uDC00-\uDBFF\uDFFF\r\n\t]*$` | The name of the Auto Scaling group. |
| `TopicARN` | string | yes | length 1..255; pattern `^[\u0020-\uD7FF\uE000-\uFFFD\uD800\uDC00-\uDBFF\uDFFF\r\n\t]*$` | The Amazon Resource Name (ARN) of the Amazon SNS topic. |

Response: none

Errors: [`ResourceContentionFault`](shapes-1.md#resourcecontentionfault)

Example from the model (`smithy.api#examples` of `DeleteNotificationConfiguration`, lines 4172-4179 of the model file, verbatim): To delete an Auto Scaling notification

```json
          {
            "title": "To delete an Auto Scaling notification",
            "documentation": "This example deletes the specified notification from the specified Auto Scaling group.",
            "input": {
              "AutoScalingGroupName": "my-auto-scaling-group",
              "TopicARN": "arn:aws:sns:us-west-2:123456789012:my-sns-topic"
            }
          }
```

### `DeletePolicy`

- Deletes the specified scaling policy.<br>Deleting either a step scaling policy or a simple scaling policy deletes the underlying alarm action, but does not delete the alarm, even if it no longer has an associated action.<br>For more information, see [Delete a scaling policy](https://docs.aws.amazon.com/autoscaling/ec2/userguide/deleting-scaling-policy.html) in the Amazon EC2 Auto Scaling User Guide.
- HTTP: `POST /` with `Action=DeletePolicy`
- CLI: `aws autoscaling delete-policy`
- boto3: `delete_policy` (client `autoscaling`)
- IAM actions: `autoscaling:DeletePolicy`

Request (`DeletePolicyType`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `AutoScalingGroupName` | string | no | length 1..255; pattern `^[\u0020-\uD7FF\uE000-\uFFFD\uD800\uDC00-\uDBFF\uDFFF\r\n\t]*$` | The name of the Auto Scaling group. |
| `PolicyName` | string | yes | length 1..1600; pattern `^[\u0020-\uD7FF\uE000-\uFFFD\uD800\uDC00-\uDBFF\uDFFF\r\n\t]*$` | The name or Amazon Resource Name (ARN) of the policy. |

Response: none

Errors: [`ResourceContentionFault`](shapes-1.md#resourcecontentionfault), [`ServiceLinkedRoleFailure`](shapes-1.md#servicelinkedrolefailure)

Example from the model (`smithy.api#examples` of `DeletePolicy`, lines 4223-4230 of the model file, verbatim): To delete an Auto Scaling policy

```json
          {
            "title": "To delete an Auto Scaling policy",
            "documentation": "This example deletes the specified Auto Scaling policy.",
            "input": {
              "AutoScalingGroupName": "my-auto-scaling-group",
              "PolicyName": "my-step-scale-out-policy"
            }
          }
```

### `DeleteScheduledAction`

- Deletes the specified scheduled action.
- HTTP: `POST /` with `Action=DeleteScheduledAction`
- CLI: `aws autoscaling delete-scheduled-action`
- boto3: `delete_scheduled_action` (client `autoscaling`)
- IAM actions: `autoscaling:DeleteScheduledAction`

Request (`DeleteScheduledActionType`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `AutoScalingGroupName` | string | yes | length 1..255; pattern `^[\u0020-\uD7FF\uE000-\uFFFD\uD800\uDC00-\uDBFF\uDFFF\r\n\t]*$` | The name of the Auto Scaling group. |
| `ScheduledActionName` | string | yes | length 1..255; pattern `^[\u0020-\uD7FF\uE000-\uFFFD\uD800\uDC00-\uDBFF\uDFFF\r\n\t]*$` | The name of the action to delete. |

Response: none

Errors: [`ResourceContentionFault`](shapes-1.md#resourcecontentionfault)

Example from the model (`smithy.api#examples` of `DeleteScheduledAction`, lines 4269-4276 of the model file, verbatim): To delete a scheduled action from an Auto Scaling group

```json
          {
            "title": "To delete a scheduled action from an Auto Scaling group",
            "documentation": "This example deletes the specified scheduled action from the specified Auto Scaling group.",
            "input": {
              "AutoScalingGroupName": "my-auto-scaling-group",
              "ScheduledActionName": "my-scheduled-action"
            }
          }
```

### `DeleteTags`

- Deletes the specified tags.
- HTTP: `POST /` with `Action=DeleteTags`
- CLI: `aws autoscaling delete-tags`
- boto3: `delete_tags` (client `autoscaling`)
- IAM actions: `autoscaling:DeleteTags`

Request (`DeleteTagsType`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Tags` | list<[Tag](shapes-1.md#tag)> | yes |  | One or more tags. |

Response: none

Errors: [`ResourceContentionFault`](shapes-1.md#resourcecontentionfault), [`ResourceInUseFault`](shapes-1.md#resourceinusefault)

Example from the model (`smithy.api#examples` of `DeleteTags`, lines 4320-4333 of the model file, verbatim): To delete a tag from an Auto Scaling group

```json
          {
            "title": "To delete a tag from an Auto Scaling group",
            "documentation": "This example deletes the specified tag from the specified Auto Scaling group.",
            "input": {
              "Tags": [
                {
                  "ResourceId": "my-auto-scaling-group",
                  "ResourceType": "auto-scaling-group",
                  "Key": "Dept",
                  "Value": "Research"
                }
              ]
            }
          }
```

### `DeleteWarmPool`

- Deletes the warm pool for the specified Auto Scaling group.<br>For more information, see [Warm pools for Amazon EC2 Auto Scaling](https://docs.aws.amazon.com/autoscaling/ec2/userguide/ec2-auto-scaling-warm-pools.html) in the Amazon EC2 Auto Scaling User Guide.
- HTTP: `POST /` with `Action=DeleteWarmPool`
- CLI: `aws autoscaling delete-warm-pool`
- boto3: `delete_warm_pool` (client `autoscaling`)
- IAM actions: `autoscaling:DeleteWarmPool`

Request (`DeleteWarmPoolType`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `AutoScalingGroupName` | string | yes | length 1..255; pattern `^[\u0020-\uD7FF\uE000-\uFFFD\uD800\uDC00-\uDBFF\uDFFF\r\n\t]*$` | The name of the Auto Scaling group. |
| `ForceDelete` | boolean | no |  | Specifies that the warm pool is to be deleted along with all of its associated instances, without waiting for all instances to be terminated. This parameter also deletes any outstanding lifecycle actions associated with the warm pool instances. |

Response (`DeleteWarmPoolAnswer`):

(no members)

Errors: [`LimitExceededFault`](shapes-1.md#limitexceededfault), [`ResourceContentionFault`](shapes-1.md#resourcecontentionfault), [`ResourceInUseFault`](shapes-1.md#resourceinusefault), [`ScalingActivityInProgressFault`](shapes-1.md#scalingactivityinprogressfault)

### `DescribeAccountLimits`

- Describes the current Amazon EC2 Auto Scaling resource quotas for your account.<br>When you establish an Amazon Web Services account, the account has initial quotas on the maximum number of Auto Scaling groups and launch configurations that you can create in a given Region. For more information, see [Quotas for Amazon EC2 Auto Scaling](https://docs.aws.amazon.com/autoscaling/ec2/userguide/ec2-auto-scaling-quotas.html) in the Amazon EC2 Auto Scaling User Guide.
- HTTP: `POST /` with `Action=DescribeAccountLimits`
- CLI: `aws autoscaling describe-account-limits`
- boto3: `describe_account_limits` (client `autoscaling`)
- IAM actions: `autoscaling:DescribeAccountLimits`

Request: none

Response (`DescribeAccountLimitsAnswer`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `MaxNumberOfAutoScalingGroups` | integer |  | The maximum number of groups allowed for your account. The default is 200 groups per Region. |
| `MaxNumberOfLaunchConfigurations` | integer |  | The maximum number of launch configurations allowed for your account. The default is 200 launch configurations per Region. |
| `NumberOfAutoScalingGroups` | integer |  | The current number of groups for your account. |
| `NumberOfLaunchConfigurations` | integer |  | The current number of launch configurations for your account. |

Errors: [`ResourceContentionFault`](shapes-1.md#resourcecontentionfault)

Example from the model (`smithy.api#examples` of `DescribeAccountLimits`, lines 4438-4447 of the model file, verbatim): To describe your Auto Scaling account limits

```json
          {
            "title": "To describe your Auto Scaling account limits",
            "documentation": "This example describes the Amazon EC2 Auto Scaling service quotas for your account.",
            "output": {
              "MaxNumberOfAutoScalingGroups": 20,
              "MaxNumberOfLaunchConfigurations": 100,
              "NumberOfAutoScalingGroups": 3,
              "NumberOfLaunchConfigurations": 5
            }
          }
```

### `DescribeAccountSettings`

- Describes the current Amazon EC2 Auto Scaling account settings for your account. Account settings are a framework that allows you to enable or disable features for your account. The framework also gives you visibility into features that will be enforced by a given date, providing a time window to prepare for backwards-incompatible changes.
- HTTP: `POST /` with `Action=DescribeAccountSettings`
- CLI: `aws autoscaling describe-account-settings`
- boto3: `describe_account_settings` (client `autoscaling`)
- IAM actions: `autoscaling:DescribeAccountSettings`

Request (`DescribeAccountSettingsType`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Name` | string | no | length 1..255; pattern `^[A-Za-z0-9\-_\/]+$` | The name of the account setting to describe. If you omit this parameter, all account settings are described. |
| `NextToken` | string | no | pattern `^[\u0020-\uD7FF\uE000-\uFFFD\uD800\uDC00-\uDBFF\uDFFF\r\n\t]*$` | The token for the next set of items to return. (You received this token from a previous call.) |
| `MaxRecords` | integer | no |  | The maximum number of items to return with this call. The default value is `50` and the maximum value is `100`. |

Response (`DescribeAccountSettingsAnswer`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `Settings` | list<[AccountSetting](shapes-1.md#accountsetting)> |  | Information about the account settings. |
| `NextToken` | string | pattern `^[\u0020-\uD7FF\uE000-\uFFFD\uD800\uDC00-\uDBFF\uDFFF\r\n\t]*$` | A string that indicates that the response contains more items than can be returned in a single response. To receive additional items, specify this string for the `NextToken` value when requesting the next set of items. This value is `null` when there are no more items to return. |

Errors: [`InvalidNextToken`](shapes-1.md#invalidnexttoken)

### `DescribeAdjustmentTypes`

- Describes the available adjustment types for step scaling and simple scaling policies.<br>The following adjustment types are supported:<br>- `ChangeInCapacity`<br>- `ExactCapacity`<br>- `PercentChangeInCapacity`
- HTTP: `POST /` with `Action=DescribeAdjustmentTypes`
- CLI: `aws autoscaling describe-adjustment-types`
- boto3: `describe_adjustment_types` (client `autoscaling`)
- IAM actions: `autoscaling:DescribeAdjustmentTypes`

Request: none

Response (`DescribeAdjustmentTypesAnswer`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `AdjustmentTypes` | list<[AdjustmentType](shapes-1.md#adjustmenttype)> |  | The policy adjustment types. |

Errors: [`ResourceContentionFault`](shapes-1.md#resourcecontentionfault)

Example from the model (`smithy.api#examples` of `DescribeAdjustmentTypes`, lines 4553-4569 of the model file): To describe the Amazon EC2 Auto Scaling adjustment types

Adapted (not in the official docs): the misspelled adjustment type `ExactCapcity` is changed to `ExactCapacity` (see Notes).

```json
          {
            "title": "To describe the Amazon EC2 Auto Scaling adjustment types",
            "documentation": "This example describes the available adjustment types.",
            "output": {
              "AdjustmentTypes": [
                {
                  "AdjustmentType": "ChangeInCapacity"
                },
                {
                  "AdjustmentType": "ExactCapacity"
                },
                {
                  "AdjustmentType": "PercentChangeInCapacity"
                }
              ]
            }
          }
```

### `DescribeAutoScalingGroups`

- Gets information about the Auto Scaling groups in the account and Region.<br>If you specify Auto Scaling group names, the output includes information for only the specified Auto Scaling groups. If you specify filters, the output includes information for only those Auto Scaling groups that meet the filter criteria. If you do not specify group names or filters, the output includes information for all Auto Scaling groups.<br>This operation also returns information about instances in Auto Scaling groups. To retrieve information about the instances in a warm pool, you must call the [DescribeWarmPool](https://docs.aws.amazon.com/autoscaling/ec2/APIReference/API_DescribeWarmPool.html) API.
- HTTP: `POST /` with `Action=DescribeAutoScalingGroups`
- CLI: `aws autoscaling describe-auto-scaling-groups`
- boto3: `describe_auto_scaling_groups` (client `autoscaling`)
- IAM actions: `autoscaling:DescribeAutoScalingGroups`
- Paginated: inputToken `NextToken`, outputToken `NextToken`, items `AutoScalingGroups`, pageSize `MaxRecords`

Request (`AutoScalingGroupNamesType`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `AutoScalingGroupNames` | list<string> | no |  | The names of the Auto Scaling groups. By default, you can only specify up to 50 names. You can optionally increase this limit using the `MaxRecords` property.<br>If you omit this property, all Auto Scaling groups are described. |
| `IncludeInstances` | boolean | no |  | Specifies whether to include information about Amazon EC2 instances in the response. When set to `true` (default), the response includes instance details. |
| `IncludeManagedResources` | boolean | no |  | Specifies whether to include managed Auto Scaling groups in the response. When set to `true` (default), the response includes managed Auto Scaling groups. |
| `NextToken` | string | no | pattern `^[\u0020-\uD7FF\uE000-\uFFFD\uD800\uDC00-\uDBFF\uDFFF\r\n\t]*$` | The token for the next set of items to return. (You received this token from a previous call.) |
| `MaxRecords` | integer | no |  | The maximum number of items to return with this call. The default value is `50` and the maximum value is `100`.<br>A response can contain fewer items than the value specified by `MaxRecords`, even when more items are available. To retrieve the additional items, use the `NextToken` value in a subsequent call rather than relying on the number of items in the response. |
| `Filters` | list<[Filter](shapes-1.md#filter)> | no |  | One or more filters to limit the results based on specific tags. |

Response (`AutoScalingGroupsType`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `AutoScalingGroups` | list<[AutoScalingGroup](shapes-2.md#autoscalinggroup)> |  | The groups. |
| `NextToken` | string | pattern `^[\u0020-\uD7FF\uE000-\uFFFD\uD800\uDC00-\uDBFF\uDFFF\r\n\t]*$` | A string that indicates that the response contains more items than can be returned in a single response. To receive additional items, specify this string for the `NextToken` value when requesting the next set of items. This value is null when there are no more items to return. |

Errors: [`InvalidNextToken`](shapes-1.md#invalidnexttoken), [`ResourceContentionFault`](shapes-1.md#resourcecontentionfault)

Example from the model (`smithy.api#examples` of `DescribeAutoScalingGroups`, lines 4603-4671 of the model file, verbatim): To describe an Auto Scaling group

```json
          {
            "title": "To describe an Auto Scaling group",
            "documentation": "This example describes the specified Auto Scaling group.",
            "input": {
              "AutoScalingGroupNames": [
                "my-auto-scaling-group"
              ]
            },
            "output": {
              "AutoScalingGroups": [
                {
                  "AutoScalingGroupName": "my-auto-scaling-group",
                  "AutoScalingGroupARN": "arn:aws:autoscaling:us-west-1:123456789012:autoScalingGroup:12345678-1234-1234-1234-123456789012:autoScalingGroupName/my-auto-scaling-group",
                  "LaunchConfigurationName": "my-launch-config",
                  "MinSize": 1,
                  "MaxSize": 5,
                  "DesiredCapacity": 2,
                  "DefaultCooldown": 300,
                  "AvailabilityZones": [
                    "us-west-2a",
                    "us-west-2b",
                    "us-west-2c"
                  ],
                  "AvailabilityZoneIds": [
                    "usw2-az1",
                    "usw2-az2",
                    "usw2-az3"
                  ],
                  "LoadBalancerNames": [],
                  "TargetGroupARNs": [],
                  "HealthCheckType": "EC2",
                  "HealthCheckGracePeriod": 300,
                  "Instances": [
                    {
                      "ProtectedFromScaleIn": false,
                      "AvailabilityZone": "us-west-2c",
                      "AvailabilityZoneId": "usw2-az3",
                      "LaunchConfigurationName": "my-launch-config",
                      "InstanceId": "i-05b4f7d5be44822a6",
                      "InstanceType": "t3.micro",
                      "HealthStatus": "Healthy",
                      "LifecycleState": "InService"
                    },
                    {
                      "ProtectedFromScaleIn": false,
                      "AvailabilityZone": "us-west-2b",
                      "AvailabilityZoneId": "usw2-az2",
                      "LaunchConfigurationName": "my-launch-config",
                      "InstanceId": "i-0c20ac468fa3049e8",
                      "InstanceType": "t3.micro",
                      "HealthStatus": "Healthy",
                      "LifecycleState": "InService"
                    }
                  ],
                  "CreatedTime": "2023-03-09T22:15:11.611Z",
                  "SuspendedProcesses": [],
                  "VPCZoneIdentifier": "subnet-5ea0c127,subnet-6194ea3b,subnet-c934b782",
                  "EnabledMetrics": [],
                  "Tags": [],
                  "TerminationPolicies": [
                    "Default"
                  ],
                  "NewInstancesProtectedFromScaleIn": false,
                  "ServiceLinkedRoleARN": "arn:aws:iam::123456789012:role/aws-service-role/autoscaling.amazonaws.com/AWSServiceRoleForAutoScaling",
                  "TrafficSources": []
                }
              ]
            }
          }
```

### `DescribeAutoScalingInstances`

- Gets information about the Auto Scaling instances in the account and Region.
- HTTP: `POST /` with `Action=DescribeAutoScalingInstances`
- CLI: `aws autoscaling describe-auto-scaling-instances`
- boto3: `describe_auto_scaling_instances` (client `autoscaling`)
- IAM actions: `autoscaling:DescribeAutoScalingInstances`
- Paginated: inputToken `NextToken`, outputToken `NextToken`, items `AutoScalingInstances`, pageSize `MaxRecords`

Request (`DescribeAutoScalingInstancesType`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `InstanceIds` | list<string> | no |  | The IDs of the instances. If you omit this property, all Auto Scaling instances are described. If you specify an ID that does not exist, it is ignored with no error.<br>Array Members: Maximum number of 50 items. |
| `IncludeManagedResources` | boolean | no |  | Specifies whether to include managed Auto Scaling instances in the response. When set to `true` (default), the response includes managed Auto Scaling instances. |
| `MaxRecords` | integer | no |  | The maximum number of items to return with this call. The default value is `50` and the maximum value is `50`.<br>A response can contain fewer items than the value specified by `MaxRecords`, even when more items are available. To retrieve the additional items, use the `NextToken` value in a subsequent call rather than relying on the number of items in the response. |
| `NextToken` | string | no | pattern `^[\u0020-\uD7FF\uE000-\uFFFD\uD800\uDC00-\uDBFF\uDFFF\r\n\t]*$` | The token for the next set of items to return. (You received this token from a previous call.) |

Response (`AutoScalingInstancesType`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `AutoScalingInstances` | list<[AutoScalingInstanceDetails](shapes-1.md#autoscalinginstancedetails)> |  | The instances. |
| `NextToken` | string | pattern `^[\u0020-\uD7FF\uE000-\uFFFD\uD800\uDC00-\uDBFF\uDFFF\r\n\t]*$` | A string that indicates that the response contains more items than can be returned in a single response. To receive additional items, specify this string for the `NextToken` value when requesting the next set of items. This value is null when there are no more items to return. |

Errors: [`InvalidNextToken`](shapes-1.md#invalidnexttoken), [`ResourceContentionFault`](shapes-1.md#resourcecontentionfault)

Example from the model (`smithy.api#examples` of `DescribeAutoScalingInstances`, lines 4777-4800 of the model file, verbatim): To describe one or more Auto Scaling instances

```json
          {
            "title": "To describe one or more Auto Scaling instances",
            "documentation": "This example describes the specified Auto Scaling instance.",
            "input": {
              "InstanceIds": [
                "i-05b4f7d5be44822a6"
              ]
            },
            "output": {
              "AutoScalingInstances": [
                {
                  "ProtectedFromScaleIn": false,
                  "AvailabilityZone": "us-west-2c",
                  "AvailabilityZoneId": "usw2-az2",
                  "LaunchConfigurationName": "my-launch-config",
                  "InstanceId": "i-05b4f7d5be44822a6",
                  "InstanceType": "t3.micro",
                  "AutoScalingGroupName": "my-auto-scaling-group",
                  "HealthStatus": "HEALTHY",
                  "LifecycleState": "InService"
                }
              ]
            }
          }
```

### `DescribeAutoScalingNotificationTypes`

- Describes the notification types that are supported by Amazon EC2 Auto Scaling.
- HTTP: `POST /` with `Action=DescribeAutoScalingNotificationTypes`
- CLI: `aws autoscaling describe-auto-scaling-notification-types`
- boto3: `describe_auto_scaling_notification_types` (client `autoscaling`)
- IAM actions: `autoscaling:DescribeAutoScalingNotificationTypes`

Request: none

Response (`DescribeAutoScalingNotificationTypesAnswer`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `AutoScalingNotificationTypes` | list<string> |  | The notification types. |

Errors: [`ResourceContentionFault`](shapes-1.md#resourcecontentionfault)

Example from the model (`smithy.api#examples` of `DescribeAutoScalingNotificationTypes`, lines 4855-4867 of the model file, verbatim): To describe the Auto Scaling notification types

```json
          {
            "title": "To describe the Auto Scaling notification types",
            "documentation": "This example describes the available notification types.",
            "output": {
              "AutoScalingNotificationTypes": [
                "autoscaling:EC2_INSTANCE_LAUNCH",
                "autoscaling:EC2_INSTANCE_LAUNCH_ERROR",
                "autoscaling:EC2_INSTANCE_TERMINATE",
                "autoscaling:EC2_INSTANCE_TERMINATE_ERROR",
                "autoscaling:TEST_NOTIFICATION"
              ]
            }
          }
```

### `DescribeInstanceRefreshes`

- Gets information about the instance refreshes for the specified Auto Scaling group from the previous six weeks.<br>This operation is part of the [instance refresh feature](https://docs.aws.amazon.com/autoscaling/ec2/userguide/asg-instance-refresh.html) in Amazon EC2 Auto Scaling, which helps you update instances in your Auto Scaling group after you make configuration changes.<br>To help you determine the status of an instance refresh, Amazon EC2 Auto Scaling returns information about the instance refreshes you previously initiated, including their status, start time, end time, the percentage of the instance refresh that is complete, and the number of instances remaining to update before the instance refresh is complete. If a rollback is initiated while an instance refresh is in progress, Amazon EC2 Auto Scaling also returns information about the rollback of the instance refresh.
- HTTP: `POST /` with `Action=DescribeInstanceRefreshes`
- CLI: `aws autoscaling describe-instance-refreshes`
- boto3: `describe_instance_refreshes` (client `autoscaling`)
- IAM actions: `autoscaling:DescribeInstanceRefreshes`
- Paginated: inputToken `NextToken`, outputToken `NextToken`, pageSize `MaxRecords`

Request (`DescribeInstanceRefreshesType`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `AutoScalingGroupName` | string | yes | length 1..255; pattern `^[\u0020-\uD7FF\uE000-\uFFFD\uD800\uDC00-\uDBFF\uDFFF\r\n\t]*$` | The name of the Auto Scaling group. |
| `InstanceRefreshIds` | list<string> | no |  | One or more instance refresh IDs. |
| `NextToken` | string | no | pattern `^[\u0020-\uD7FF\uE000-\uFFFD\uD800\uDC00-\uDBFF\uDFFF\r\n\t]*$` | The token for the next set of items to return. (You received this token from a previous call.) |
| `MaxRecords` | integer | no |  | The maximum number of items to return with this call. The default value is `50` and the maximum value is `100`. |

Response (`DescribeInstanceRefreshesAnswer`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `InstanceRefreshes` | list<[InstanceRefresh](shapes-2.md#instancerefresh)> |  | The instance refreshes for the specified group, sorted by creation timestamp in descending order. |
| `NextToken` | string | pattern `^[\u0020-\uD7FF\uE000-\uFFFD\uD800\uDC00-\uDBFF\uDFFF\r\n\t]*$` | A string that indicates that the response contains more items than can be returned in a single response. To receive additional items, specify this string for the `NextToken` value when requesting the next set of items. This value is null when there are no more items to return. |

Errors: [`InvalidNextToken`](shapes-1.md#invalidnexttoken), [`ResourceContentionFault`](shapes-1.md#resourcecontentionfault)

### `DescribeLaunchConfigurations`

- Gets information about the launch configurations in the account and Region.
- HTTP: `POST /` with `Action=DescribeLaunchConfigurations`
- CLI: `aws autoscaling describe-launch-configurations`
- boto3: `describe_launch_configurations` (client `autoscaling`)
- IAM actions: `autoscaling:DescribeLaunchConfigurations`
- Paginated: inputToken `NextToken`, outputToken `NextToken`, items `LaunchConfigurations`, pageSize `MaxRecords`

Request (`LaunchConfigurationNamesType`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `LaunchConfigurationNames` | list<string> | no |  | The launch configuration names. If you omit this property, all launch configurations are described.<br>Array Members: Maximum number of 50 items. |
| `NextToken` | string | no | pattern `^[\u0020-\uD7FF\uE000-\uFFFD\uD800\uDC00-\uDBFF\uDFFF\r\n\t]*$` | The token for the next set of items to return. (You received this token from a previous call.) |
| `MaxRecords` | integer | no |  | The maximum number of items to return with this call. The default value is `50` and the maximum value is `100`. |

Response (`LaunchConfigurationsType`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `LaunchConfigurations` | list<[LaunchConfiguration](shapes-1.md#launchconfiguration)> |  | The launch configurations. |
| `NextToken` | string | pattern `^[\u0020-\uD7FF\uE000-\uFFFD\uD800\uDC00-\uDBFF\uDFFF\r\n\t]*$` | A string that indicates that the response contains more items than can be returned in a single response. To receive additional items, specify this string for the `NextToken` value when requesting the next set of items. This value is null when there are no more items to return. |

Errors: [`InvalidNextToken`](shapes-1.md#invalidnexttoken), [`ResourceContentionFault`](shapes-1.md#resourcecontentionfault)

Example from the model (`smithy.api#examples` of `DescribeLaunchConfigurations`, lines 4974-5002 of the model file, verbatim): To describe Auto Scaling launch configurations

```json
          {
            "title": "To describe Auto Scaling launch configurations",
            "documentation": "This example describes the specified launch configuration.",
            "input": {
              "LaunchConfigurationNames": [
                "my-launch-config"
              ]
            },
            "output": {
              "LaunchConfigurations": [
                {
                  "EbsOptimized": false,
                  "LaunchConfigurationARN": "arn:aws:autoscaling:us-west-2:123456789012:launchConfiguration:98d3b196-4cf9-4e88-8ca1-8547c24ced8b:launchConfigurationName/my-launch-config",
                  "InstanceMonitoring": {
                    "Enabled": true
                  },
                  "ImageId": "ami-043a5034",
                  "CreatedTime": "2014-05-07T17:39:28.599Z",
                  "BlockDeviceMappings": [],
                  "SecurityGroups": [
                    "sg-67ef0308"
                  ],
                  "LaunchConfigurationName": "my-launch-config",
                  "InstanceType": "t1.micro",
                  "AssociatePublicIpAddress": true
                }
              ]
            }
          }
```

### `DescribeLifecycleHookTypes`

- Describes the available types of lifecycle hooks.<br>The following hook types are supported:<br>- `autoscaling:EC2_INSTANCE_LAUNCHING`<br>- `autoscaling:EC2_INSTANCE_TERMINATING`
- HTTP: `POST /` with `Action=DescribeLifecycleHookTypes`
- CLI: `aws autoscaling describe-lifecycle-hook-types`
- boto3: `describe_lifecycle_hook_types` (client `autoscaling`)
- IAM actions: `autoscaling:DescribeLifecycleHookTypes`

Request: none

Response (`DescribeLifecycleHookTypesAnswer`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `LifecycleHookTypes` | list<string> |  | The lifecycle hook types. |

Errors: [`ResourceContentionFault`](shapes-1.md#resourcecontentionfault)

Example from the model (`smithy.api#examples` of `DescribeLifecycleHookTypes`, lines 5028-5037 of the model file, verbatim): To describe the available types of lifecycle hooks

```json
          {
            "title": "To describe the available types of lifecycle hooks",
            "documentation": "This example describes the available lifecycle hook types.",
            "output": {
              "LifecycleHookTypes": [
                "autoscaling:EC2_INSTANCE_LAUNCHING",
                "autoscaling:EC2_INSTANCE_TERMINATING"
              ]
            }
          }
```

### `DescribeLifecycleHooks`

- Gets information about the lifecycle hooks for the specified Auto Scaling group.
- HTTP: `POST /` with `Action=DescribeLifecycleHooks`
- CLI: `aws autoscaling describe-lifecycle-hooks`
- boto3: `describe_lifecycle_hooks` (client `autoscaling`)
- IAM actions: `autoscaling:DescribeLifecycleHooks`

Request (`DescribeLifecycleHooksType`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `AutoScalingGroupName` | string | yes | length 1..255; pattern `^[\u0020-\uD7FF\uE000-\uFFFD\uD800\uDC00-\uDBFF\uDFFF\r\n\t]*$` | The name of the Auto Scaling group. |
| `LifecycleHookNames` | list<string> | no | length 0..50 | The names of one or more lifecycle hooks. If you omit this property, all lifecycle hooks are described. |

Response (`DescribeLifecycleHooksAnswer`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `LifecycleHooks` | list<[LifecycleHook](shapes-1.md#lifecyclehook)> |  | The lifecycle hooks for the specified group. |

Errors: [`ResourceContentionFault`](shapes-1.md#resourcecontentionfault)

Example from the model (`smithy.api#examples` of `DescribeLifecycleHooks`, lines 5068-5088 of the model file, verbatim): To describe your lifecycle hooks

```json
          {
            "title": "To describe your lifecycle hooks",
            "documentation": "This example describes the lifecycle hooks for the specified Auto Scaling group.",
            "input": {
              "AutoScalingGroupName": "my-auto-scaling-group"
            },
            "output": {
              "LifecycleHooks": [
                {
                  "GlobalTimeout": 172800,
                  "HeartbeatTimeout": 3600,
                  "RoleARN": "arn:aws:iam::123456789012:role/my-auto-scaling-role",
                  "AutoScalingGroupName": "my-auto-scaling-group",
                  "LifecycleHookName": "my-lifecycle-hook",
                  "DefaultResult": "ABANDON",
                  "NotificationTargetARN": "arn:aws:sns:us-west-2:123456789012:my-sns-topic",
                  "LifecycleTransition": "autoscaling:EC2_INSTANCE_LAUNCHING"
                }
              ]
            }
          }
```

### `DescribeLoadBalancerTargetGroups`

- Note:<br>This API operation is superseded by [DescribeTrafficSources](https://docs.aws.amazon.com/autoscaling/ec2/APIReference/API_DescribeTrafficSources.html), which can describe multiple traffic sources types. We recommend using `DescribeTrafficSources` to simplify how you manage traffic sources. However, we continue to support `DescribeLoadBalancerTargetGroups`. You can use both the original `DescribeLoadBalancerTargetGroups` API operation and `DescribeTrafficSources` on the same Auto Scaling group.<br>Gets information about the Elastic Load Balancing target groups for the specified Auto Scaling group.<br>To determine the attachment status of the target group, use the `State` element in the response. When you attach a target group to an Auto Scaling group, the initial `State` value is `Adding`. The state transitions to `Added` after all Auto Scaling instances are registered with the target group. If Elastic Load Balancing health checks are enabled for the Auto Scaling group, the state transitions to `InService` after at least one Auto Scaling instance passes the health check. When the target group is in the `InService` state, Amazon EC2 Auto Scaling can terminate and replace any instances that are reported as unhealthy. If no registered instances pass the health checks, the target group doesn't enter the `InService` state.<br>Target groups also have an `InService` state if you attach them in the [CreateAutoScalingGroup](https://docs.aws.amazon.com/autoscaling/ec2/APIReference/API_CreateAutoScalingGroup.html) API call. If your target group state is `InService`, but it is not working properly, check the scaling activities by calling [DescribeScalingActivities](https://docs.aws.amazon.com/autoscaling/ec2/APIReference/API_DescribeScalingActivities.html) and take any corrective actions necessary.<br>For help with failed health checks, see [Troubleshooting Amazon EC2 Auto Scaling: Health checks](https://docs.aws.amazon.com/autoscaling/ec2/userguide/ts-as-healthchecks.html) in the Amazon EC2 Auto Scaling User Guide. For more information, see [Use Elastic Load Balancing to distribute traffic across the instances in your Auto Scaling group](https://docs.aws.amazon.com/autoscaling/ec2/userguide/autoscaling-load-balancer.html) in the Amazon EC2 Auto Scaling User Guide.<br>Note:<br>You can use this operation to describe target groups that were attached by using [AttachLoadBalancerTargetGroups](https://docs.aws.amazon.com/autoscaling/ec2/APIReference/API_AttachLoadBalancerTargetGroups.html), but not for target groups that were attached by using [AttachTrafficSources](https://docs.aws.amazon.com/autoscaling/ec2/APIReference/API_AttachTrafficSources.html).
- HTTP: `POST /` with `Action=DescribeLoadBalancerTargetGroups`
- CLI: `aws autoscaling describe-load-balancer-target-groups`
- boto3: `describe_load_balancer_target_groups` (client `autoscaling`)
- IAM actions: `autoscaling:DescribeLoadBalancerTargetGroups`
- Paginated: inputToken `NextToken`, outputToken `NextToken`, pageSize `MaxRecords`

Request (`DescribeLoadBalancerTargetGroupsRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `AutoScalingGroupName` | string | yes | length 1..255; pattern `^[\u0020-\uD7FF\uE000-\uFFFD\uD800\uDC00-\uDBFF\uDFFF\r\n\t]*$` | The name of the Auto Scaling group. |
| `NextToken` | string | no | pattern `^[\u0020-\uD7FF\uE000-\uFFFD\uD800\uDC00-\uDBFF\uDFFF\r\n\t]*$` | The token for the next set of items to return. (You received this token from a previous call.) |
| `MaxRecords` | integer | no |  | The maximum number of items to return with this call. The default value is `100` and the maximum value is `100`. |

Response (`DescribeLoadBalancerTargetGroupsResponse`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `LoadBalancerTargetGroups` | list<[LoadBalancerTargetGroupState](shapes-1.md#loadbalancertargetgroupstate)> |  | Information about the target groups. |
| `NextToken` | string | pattern `^[\u0020-\uD7FF\uE000-\uFFFD\uD800\uDC00-\uDBFF\uDFFF\r\n\t]*$` | A string that indicates that the response contains more items than can be returned in a single response. To receive additional items, specify this string for the `NextToken` value when requesting the next set of items. This value is null when there are no more items to return. |

Errors: [`InvalidNextToken`](shapes-1.md#invalidnexttoken), [`ResourceContentionFault`](shapes-1.md#resourcecontentionfault)

Example from the model (`smithy.api#examples` of `DescribeLoadBalancerTargetGroups`, lines 5141-5155 of the model file, verbatim): To describe the target groups for an Auto Scaling group

```json
          {
            "title": "To describe the target groups for an Auto Scaling group",
            "documentation": "This example describes the target groups attached to the specified Auto Scaling group.",
            "input": {
              "AutoScalingGroupName": "my-auto-scaling-group"
            },
            "output": {
              "LoadBalancerTargetGroups": [
                {
                  "LoadBalancerTargetGroupARN": "arn:aws:elasticloadbalancing:us-west-2:123456789012:targetgroup/my-targets/73e2d6bc24d8a067",
                  "State": "Added"
                }
              ]
            }
          }
```

### `DescribeLoadBalancers`

- Note:<br>This API operation is superseded by [DescribeTrafficSources](https://docs.aws.amazon.com/autoscaling/ec2/APIReference/API_DescribeTrafficSources.html), which can describe multiple traffic sources types. We recommend using `DescribeTrafficSources` to simplify how you manage traffic sources. However, we continue to support `DescribeLoadBalancers`. You can use both the original `DescribeLoadBalancers` API operation and `DescribeTrafficSources` on the same Auto Scaling group.<br>Gets information about the load balancers for the specified Auto Scaling group.<br>This operation describes only Classic Load Balancers. If you have Application Load Balancers, Network Load Balancers, or Gateway Load Balancers, use the [DescribeLoadBalancerTargetGroups](https://docs.aws.amazon.com/autoscaling/ec2/APIReference/API_DescribeLoadBalancerTargetGroups.html) API instead.<br>To determine the attachment status of the load balancer, use the `State` element in the response. When you attach a load balancer to an Auto Scaling group, the initial `State` value is `Adding`. The state transitions to `Added` after all Auto Scaling instances are registered with the load balancer. If Elastic Load Balancing health checks are enabled for the Auto Scaling group, the state transitions to `InService` after at least one Auto Scaling instance passes the health check. When the load balancer is in the `InService` state, Amazon EC2 Auto Scaling can terminate and replace any instances that are reported as unhealthy. If no registered instances pass the health checks, the load balancer doesn't enter the `InService` state.<br>Load balancers also have an `InService` state if you attach them in the [CreateAutoScalingGroup](https://docs.aws.amazon.com/autoscaling/ec2/APIReference/API_CreateAutoScalingGroup.html) API call. If your load balancer state is `InService`, but it is not working properly, check the scaling activities by calling [DescribeScalingActivities](https://docs.aws.amazon.com/autoscaling/ec2/APIReference/API_DescribeScalingActivities.html) and take any corrective actions necessary.<br>For help with failed health checks, see [Troubleshooting Amazon EC2 Auto Scaling: Health checks](https://docs.aws.amazon.com/autoscaling/ec2/userguide/ts-as-healthchecks.html) in the Amazon EC2 Auto Scaling User Guide. For more information, see [Use Elastic Load Balancing to distribute traffic across the instances in your Auto Scaling group](https://docs.aws.amazon.com/autoscaling/ec2/userguide/autoscaling-load-balancer.html) in the Amazon EC2 Auto Scaling User Guide.
- HTTP: `POST /` with `Action=DescribeLoadBalancers`
- CLI: `aws autoscaling describe-load-balancers`
- boto3: `describe_load_balancers` (client `autoscaling`)
- IAM actions: `autoscaling:DescribeLoadBalancers`
- Paginated: inputToken `NextToken`, outputToken `NextToken`, pageSize `MaxRecords`

Request (`DescribeLoadBalancersRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `AutoScalingGroupName` | string | yes | length 1..255; pattern `^[\u0020-\uD7FF\uE000-\uFFFD\uD800\uDC00-\uDBFF\uDFFF\r\n\t]*$` | The name of the Auto Scaling group. |
| `NextToken` | string | no | pattern `^[\u0020-\uD7FF\uE000-\uFFFD\uD800\uDC00-\uDBFF\uDFFF\r\n\t]*$` | The token for the next set of items to return. (You received this token from a previous call.) |
| `MaxRecords` | integer | no |  | The maximum number of items to return with this call. The default value is `100` and the maximum value is `100`. |

Response (`DescribeLoadBalancersResponse`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `LoadBalancers` | list<[LoadBalancerState](shapes-1.md#loadbalancerstate)> |  | The load balancers. |
| `NextToken` | string | pattern `^[\u0020-\uD7FF\uE000-\uFFFD\uD800\uDC00-\uDBFF\uDFFF\r\n\t]*$` | A string that indicates that the response contains more items than can be returned in a single response. To receive additional items, specify this string for the `NextToken` value when requesting the next set of items. This value is null when there are no more items to return. |

Errors: [`InvalidNextToken`](shapes-1.md#invalidnexttoken), [`ResourceContentionFault`](shapes-1.md#resourcecontentionfault)

Example from the model (`smithy.api#examples` of `DescribeLoadBalancers`, lines 5231-5245 of the model file, verbatim): To describe the load balancers for an Auto Scaling group

```json
          {
            "title": "To describe the load balancers for an Auto Scaling group",
            "documentation": "This example describes the load balancers attached to the specified Auto Scaling group.",
            "input": {
              "AutoScalingGroupName": "my-auto-scaling-group"
            },
            "output": {
              "LoadBalancers": [
                {
                  "State": "Added",
                  "LoadBalancerName": "my-load-balancer"
                }
              ]
            }
          }
```

## Notes

- Source: https://github.com/aws/api-models-aws/blob/5f67801665323ce243c208079783ed895324e99a/models/auto-scaling/service/2011-01-01/auto-scaling-2011-01-01.json (api-models-aws commit `5f67801665323ce243c208079783ed895324e99a`, 2026-11-30). Generated from the Smithy JSON AST; descriptions are the model's `smithy.api#documentation` converted from HTML (paragraphs and list items joined with `<br>`).
- Source: https://docs.aws.amazon.com/service-authorization/latest/reference/list_autoscaling.html (Service Authorization Reference, retrieved 2026-12-01 as the Markdown twin https://docs.aws.amazon.com/service-authorization/latest/reference/full.md; CC BY-SA 4.0). IAM actions are the "IAM action" entries of the operation in the section "API operations defined by ..."; "not listed" means the documentation does not map the operation.
- Source: https://github.com/boto/botocore/blob/ba3471b9469e977642d72aea8df476b4dd26b2d1/botocore/data/autoscaling/2011-01-01/service-2.json (botocore 1.44.15: tag object `5fcd9d76a0711fdd02f93b0a402971921fdc2d9d`, commit `ba3471b9469e977642d72aea8df476b4dd26b2d1`; Apache-2.0). boto3 method names are botocore's `xform_name(operation, "_")` for operations present in that file.
- Adapted from the official docs: in the `DescribeAdjustmentTypes` example "To describe the Amazon EC2 Auto Scaling adjustment types", `"ExactCapcity"` is changed to `"ExactCapacity"`: the model documentation of `AdjustmentType.AdjustmentType` gives the valid values `ChangeInCapacity`, `ExactCapacity`, and `PercentChangeInCapacity`.
- Not published: none for this service. The Service Authorization Reference JSON is used only for a local cross-check (it states no license); it maps no operation that the documentation leaves unmapped.
- Corrected from the official docs: the model documentation of `DescribeLoadBalancerTargetGroups` says "We recommend using DetachTrafficSources to simplify how you manage traffic sources."; `DetachTrafficSources` detaches traffic sources and does not describe them; the same note says the operation is superseded by `DescribeTrafficSources` and that the original operation and `DescribeTrafficSources` can be used on the same Auto Scaling group, and the same note on the sibling describe operation `DescribeLoadBalancers` recommends `DescribeTrafficSources`. The API Reference page of `DescribeLoadBalancerTargetGroups` (https://docs.aws.amazon.com/autoscaling/ec2/APIReference/API_DescribeLoadBalancerTargetGroups.html, retrieved 2026-12-13) repeats the model text. The Amazon EC2 Auto Scaling API Reference (DescribeLoadBalancers) (https://docs.aws.amazon.com/autoscaling/ec2/APIReference/API_DescribeLoadBalancers.html, retrieved 2026-12-13) states "We recommend using `DescribeTrafficSources` to simplify how you manage traffic sources.". The page shows the corrected text "Note:<br>This API operation is superseded by [DescribeTrafficSources](https://docs.aws.amazon.com/autoscaling/ec2/APIReference/API_DescribeTrafficSources.html), which can describe multiple traffic sources types. We recommend using `DescribeTrafficSources` to simplify how you manage traffic sources. However, we continue to support `DescribeLoadBalancerTargetGroups`. You can use both the original `DescribeLoadBalancerTargetGroups` API operation and `DescribeTrafficSources` on the same Auto Scaling group.<br>Gets information about the Elastic Load Balancing target groups for the specified Auto Scaling group.<br>To determine the attachment status of the target group, use the `State` element in the response. When you attach a target group to an Auto Scaling group, the initial `State` value is `Adding`. The state transitions to `Added` after all Auto Scaling instances are registered with the target group. If Elastic Load Balancing health checks are enabled for the Auto Scaling group, the state transitions to `InService` after at least one Auto Scaling instance passes the health check. When the target group is in the `InService` state, Amazon EC2 Auto Scaling can terminate and replace any instances that are reported as unhealthy. If no registered instances pass the health checks, the target group doesn't enter the `InService` state.<br>Target groups also have an `InService` state if you attach them in the [CreateAutoScalingGroup](https://docs.aws.amazon.com/autoscaling/ec2/APIReference/API_CreateAutoScalingGroup.html) API call. If your target group state is `InService`, but it is not working properly, check the scaling activities by calling [DescribeScalingActivities](https://docs.aws.amazon.com/autoscaling/ec2/APIReference/API_DescribeScalingActivities.html) and take any corrective actions necessary.<br>For help with failed health checks, see [Troubleshooting Amazon EC2 Auto Scaling: Health checks](https://docs.aws.amazon.com/autoscaling/ec2/userguide/ts-as-healthchecks.html) in the Amazon EC2 Auto Scaling User Guide. For more information, see [Use Elastic Load Balancing to distribute traffic across the instances in your Auto Scaling group](https://docs.aws.amazon.com/autoscaling/ec2/userguide/autoscaling-load-balancer.html) in the Amazon EC2 Auto Scaling User Guide.<br>Note:<br>You can use this operation to describe target groups that were attached by using [AttachLoadBalancerTargetGroups](https://docs.aws.amazon.com/autoscaling/ec2/APIReference/API_AttachLoadBalancerTargetGroups.html), but not for target groups that were attached by using [AttachTrafficSources](https://docs.aws.amazon.com/autoscaling/ec2/APIReference/API_AttachTrafficSources.html)." instead of the model text.
- 1 official example(s) of the operations on this page are not shown: the secret-pattern gate matched a value that is neither one of the documented AWS example credentials on its allowlist nor a value containing the uppercase placeholder marker `EXAMPLE`.
- Source: https://docs.aws.amazon.com/cli/latest/reference/autoscaling/index.html (AWS CLI v2 command reference 2.42.7, retrieved 2026-12-01). CLI commands are shown only when the reference lists them.

## Related

- [README](README.md)
