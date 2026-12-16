---
source: https://docs.aws.amazon.com/service-authorization/latest/reference/list_autoscaling.html
---

# Amazon EC2 Auto Scaling IAM actions, resources and condition keys (`autoscaling`)

## Signature / Usage

Use `autoscaling:<Action>` in the `Action` element of an IAM policy. The tables below list the actions, resource types, condition keys and API operations of `autoscaling` from the Service Authorization Reference.

Snippet taken from https://docs.aws.amazon.com/IAM/latest/UserGuide/sts_example_sts_GetFederationToken_section.html (lines 24-52 of its Markdown twin https://docs.aws.amazon.com/IAM/latest/UserGuide/sts_example_sts_GetFederationToken_section.md, retrieved 2026-12-01, verbatim: a policy example from the IAM User Guide):

```json
{
    "Version":"2012-10-17",
    "Statement": [
        {
            "Effect": "Allow",
            "Action": "ec2:Describe*",
            "Resource": "*"
        },
        {
            "Effect": "Allow",
            "Action": "elasticloadbalancing:Describe*",
            "Resource": "*"
        },
        {
            "Effect": "Allow",
            "Action": [
                "cloudwatch:ListMetrics",
                "cloudwatch:GetMetricStatistics",
                "cloudwatch:Describe*"
            ],
            "Resource": "*"
        },
        {
            "Effect": "Allow",
            "Action": "autoscaling:Describe*",
            "Resource": "*"
        }
    ]
}
```

## Options / Props

### Actions

| Action | Description | Access level | Resource types (*required) | Condition keys |
|---|---|---|---|---|
| `autoscaling:AttachInstances` | Grants permission to attach one or more EC2 instances to the specified Auto Scaling group | Write | autoScalingGroup\* | `autoscaling:ResourceTag/${TagKey}`, `aws:ResourceTag/${TagKey}` |
| `autoscaling:AttachLoadBalancerTargetGroups` | Grants permission to attach one or more target groups to the specified Auto Scaling group | Write | autoScalingGroup\* | `autoscaling:ResourceTag/${TagKey}`, `autoscaling:TargetGroupARNs`, `aws:ResourceTag/${TagKey}` |
| `autoscaling:AttachLoadBalancers` | Grants permission to attach one or more load balancers to the specified Auto Scaling group | Write | autoScalingGroup\* | `autoscaling:LoadBalancerNames`, `autoscaling:ResourceTag/${TagKey}`, `aws:ResourceTag/${TagKey}` |
| `autoscaling:AttachTrafficSources` | Grants permission to attach one or more traffic sources to an Auto Scaling group | Write | autoScalingGroup\* | `autoscaling:ResourceTag/${TagKey}`, `autoscaling:TrafficSourceIdentifiers`, `aws:ResourceTag/${TagKey}` |
| `autoscaling:BatchDeleteScheduledAction` | Grants permission to delete the specified scheduled actions | Write | autoScalingGroup\* | `autoscaling:ResourceTag/${TagKey}`, `aws:ResourceTag/${TagKey}` |
| `autoscaling:BatchPutScheduledUpdateGroupAction` | Grants permission to create or update multiple scheduled scaling actions for an Auto Scaling group | Write | autoScalingGroup\* | `autoscaling:ResourceTag/${TagKey}`, `aws:ResourceTag/${TagKey}` |
| `autoscaling:CancelInstanceRefresh` | Grants permission to cancel an instance refresh operation in progress | Write | autoScalingGroup\* | `autoscaling:ResourceTag/${TagKey}`, `aws:ResourceTag/${TagKey}` |
| `autoscaling:CompleteLifecycleAction` | Grants permission to complete the lifecycle action for the specified token or instance with the specified result | Write | autoScalingGroup\* | `autoscaling:ResourceTag/${TagKey}`, `aws:ResourceTag/${TagKey}` |
| `autoscaling:CreateAutoScalingGroup` | Grants permission to create an Auto Scaling group with the specified name and attributes | Write | autoScalingGroup\* | `autoscaling:CapacityReservationIds`, `autoscaling:CapacityReservationResourceGroupArns`, `autoscaling:ImageId`, `autoscaling:InstanceTypes`, `autoscaling:LaunchConfigurationName`, `autoscaling:LaunchTemplateVersionSpecified`, `autoscaling:LoadBalancerNames`, `autoscaling:MaxSize`, `autoscaling:MinSize`, `autoscaling:OperatorPrincipal`, `autoscaling:ResourceTag/${TagKey}`, `autoscaling:TargetCapacityTypes`, `autoscaling:TargetGroupARNs`, `autoscaling:TrafficSourceIdentifiers`, `autoscaling:VPCZoneIdentifiers`, `aws:RequestTag/${TagKey}`, `aws:ResourceTag/${TagKey}`, `aws:TagKeys` |
| `autoscaling:CreateLaunchConfiguration` | Grants permission to create a launch configuration | Write | launchConfiguration\* | `autoscaling:ImageId`, `autoscaling:InstanceType`, `autoscaling:MetadataHttpEndpoint`, `autoscaling:MetadataHttpPutResponseHopLimit`, `autoscaling:MetadataHttpTokens`, `autoscaling:SpotPrice` |
| `autoscaling:CreateOrUpdateTags` | Grants permission to create or update tags for the specified Auto Scaling group | Tagging, Write | autoScalingGroup\* | `autoscaling:ResourceTag/${TagKey}`, `aws:RequestTag/${TagKey}`, `aws:ResourceTag/${TagKey}`, `aws:TagKeys` |
| `autoscaling:DeleteAutoScalingGroup` | Grants permission to delete the specified Auto Scaling group | Write | autoScalingGroup\* | `autoscaling:ForceDelete`, `autoscaling:ResourceTag/${TagKey}`, `aws:ResourceTag/${TagKey}` |
| `autoscaling:DeleteLaunchConfiguration` | Grants permission to delete the specified launch configuration | Write | launchConfiguration\* | not listed |
| `autoscaling:DeleteLifecycleHook` | Grants permission to deletes the specified lifecycle hook | Write | autoScalingGroup\* | `autoscaling:ResourceTag/${TagKey}`, `aws:ResourceTag/${TagKey}` |
| `autoscaling:DeleteNotificationConfiguration` | Grants permission to delete the specified notification | Write | autoScalingGroup\* | `autoscaling:ResourceTag/${TagKey}`, `aws:ResourceTag/${TagKey}` |
| `autoscaling:DeletePolicy` | Grants permission to delete the specified Auto Scaling policy | Write | autoScalingGroup\* | `autoscaling:ResourceTag/${TagKey}`, `aws:ResourceTag/${TagKey}` |
| `autoscaling:DeleteScheduledAction` | Grants permission to delete the specified scheduled action | Write | autoScalingGroup\* | `autoscaling:ResourceTag/${TagKey}`, `aws:ResourceTag/${TagKey}` |
| `autoscaling:DeleteTags` | Grants permission to delete the specified tags | Tagging, Write | autoScalingGroup\* | `autoscaling:ResourceTag/${TagKey}`, `aws:RequestTag/${TagKey}`, `aws:ResourceTag/${TagKey}`, `aws:TagKeys` |
| `autoscaling:DeleteWarmPool` | Grants permission to delete the warm pool associated with the Auto Scaling group | Write | autoScalingGroup\* | `autoscaling:ResourceTag/${TagKey}`, `aws:ResourceTag/${TagKey}` |
| `autoscaling:DescribeAccountLimits` | Grants permission to describe the current Auto Scaling resource limits for your AWS account | List | not listed | not listed |
| `autoscaling:DescribeAccountSettings` | Grants permission to describe the current Amazon EC2 Auto Scaling account settings for your account | List | not listed | not listed |
| `autoscaling:DescribeAdjustmentTypes` | Grants permission to describe the policy adjustment types for use with PutScalingPolicy | List | not listed | not listed |
| `autoscaling:DescribeAutoScalingGroups` | Grants permission to describe one or more Auto Scaling groups. If a list of names is not provided, the call describes all Auto Scaling groups | List | not listed | not listed |
| `autoscaling:DescribeAutoScalingInstances` | Grants permission to describe one or more Auto Scaling instances. If a list is not provided, the call describes all instances | List | not listed | not listed |
| `autoscaling:DescribeAutoScalingNotificationTypes` | Grants permission to describe the notification types that are supported by Auto Scaling | List | not listed | not listed |
| `autoscaling:DescribeInstanceRefreshes` | Grants permission to describe one or more instance refreshes for an Auto Scaling group | List | not listed | not listed |
| `autoscaling:DescribeLaunchConfigurations` | Grants permission to describe one or more launch configurations. If you omit the list of names, then the call describes all launch configurations | List | not listed | not listed |
| `autoscaling:DescribeLifecycleHookTypes` | Grants permission to describe the available types of lifecycle hooks | List | not listed | not listed |
| `autoscaling:DescribeLifecycleHooks` | Grants permission to describe the lifecycle hooks for the specified Auto Scaling group | List | not listed | not listed |
| `autoscaling:DescribeLoadBalancerTargetGroups` | Grants permission to describe the target groups for the specified Auto Scaling group | List | not listed | not listed |
| `autoscaling:DescribeLoadBalancers` | Grants permission to describe the load balancers for the specified Auto Scaling group | List | not listed | not listed |
| `autoscaling:DescribeMetricCollectionTypes` | Grants permission to describe the available CloudWatch metrics for Auto Scaling | List | not listed | not listed |
| `autoscaling:DescribeNotificationConfigurations` | Grants permission to describe the notification actions associated with the specified Auto Scaling group | List | not listed | not listed |
| `autoscaling:DescribePolicies` | Grants permission to describe the policies for the specified Auto Scaling group | List | not listed | not listed |
| `autoscaling:DescribeScalingActivities` | Grants permission to describe one or more scaling activities for the specified Auto Scaling group | List | not listed | not listed |
| `autoscaling:DescribeScalingProcessTypes` | Grants permission to describe the scaling process types for use with ResumeProcesses and SuspendProcesses | List | not listed | not listed |
| `autoscaling:DescribeScheduledActions` | Grants permission to describe the actions scheduled for your Auto Scaling group that haven't run | List | not listed | not listed |
| `autoscaling:DescribeTags` | Grants permission to describe the specified tags | Read | not listed | not listed |
| `autoscaling:DescribeTerminationPolicyTypes` | Grants permission to describe the termination policies supported by Auto Scaling | List | not listed | not listed |
| `autoscaling:DescribeTrafficSources` | Grants permission to describe the target groups for the specified Auto Scaling group | List | not listed | not listed |
| `autoscaling:DescribeWarmPool` | Grants permission to describe the warm pool associated with the Auto Scaling group | List | not listed | not listed |
| `autoscaling:DetachInstances` | Grants permission to remove one or more instances from the specified Auto Scaling group | Write | autoScalingGroup\* | `autoscaling:ResourceTag/${TagKey}`, `aws:ResourceTag/${TagKey}` |
| `autoscaling:DetachLoadBalancerTargetGroups` | Grants permission to detach one or more target groups from the specified Auto Scaling group | Write | autoScalingGroup\* | `autoscaling:ResourceTag/${TagKey}`, `autoscaling:TargetGroupARNs`, `aws:ResourceTag/${TagKey}` |
| `autoscaling:DetachLoadBalancers` | Grants permission to remove one or more load balancers from the specified Auto Scaling group | Write | autoScalingGroup\* | `autoscaling:LoadBalancerNames`, `autoscaling:ResourceTag/${TagKey}`, `aws:ResourceTag/${TagKey}` |
| `autoscaling:DetachTrafficSources` | Grants permission to detach one or more traffic sources from an Auto Scaling group | Write | autoScalingGroup\* | `autoscaling:ResourceTag/${TagKey}`, `autoscaling:TrafficSourceIdentifiers`, `aws:ResourceTag/${TagKey}` |
| `autoscaling:DisableMetricsCollection` | Grants permission to disable monitoring of the specified metrics for the specified Auto Scaling group | Write | autoScalingGroup\* | `autoscaling:ResourceTag/${TagKey}`, `aws:ResourceTag/${TagKey}` |
| `autoscaling:EnableMetricsCollection` | Grants permission to enable monitoring of the specified metrics for the specified Auto Scaling group | Write | autoScalingGroup\* | `autoscaling:ResourceTag/${TagKey}`, `aws:ResourceTag/${TagKey}` |
| `autoscaling:EnterStandby` | Grants permission to move the specified instances into Standby mode | Write | autoScalingGroup\* | `autoscaling:ResourceTag/${TagKey}`, `aws:ResourceTag/${TagKey}` |
| `autoscaling:ExecutePolicy` | Grants permission to execute the specified policy | Write | autoScalingGroup\* | `autoscaling:ResourceTag/${TagKey}`, `aws:ResourceTag/${TagKey}` |
| `autoscaling:ExitStandby` | Grants permission to move the specified instances out of Standby mode | Write | autoScalingGroup\* | `autoscaling:ResourceTag/${TagKey}`, `aws:ResourceTag/${TagKey}` |
| `autoscaling:GetPredictiveScalingForecast` | Grants permission to retrieve the forecast data for a predictive scaling policy | List | not listed | not listed |
| `autoscaling:LaunchInstances` | Grants permission to launch one or more EC2 instances in the specified Auto Scaling group | Write | autoScalingGroup\* | `autoscaling:ResourceTag/${TagKey}`, `aws:ResourceTag/${TagKey}` |
| `autoscaling:PutAccountSetting` | Grants permission to modify an account setting for your account | Write | not listed | not listed |
| `autoscaling:PutLifecycleHook` | Grants permission to create or update a lifecycle hook for the specified Auto Scaling Group | Write | autoScalingGroup\* | `autoscaling:ResourceTag/${TagKey}`, `aws:ResourceTag/${TagKey}` |
| `autoscaling:PutNotificationConfiguration` | Grants permission to configure an Auto Scaling group to send notifications when specified events take place | Write | autoScalingGroup\* | `autoscaling:ResourceTag/${TagKey}`, `aws:ResourceTag/${TagKey}` |
| `autoscaling:PutScalingPolicy` | Grants permission to create or update a policy for an Auto Scaling group | Write | autoScalingGroup\* | `autoscaling:ResourceTag/${TagKey}`, `aws:ResourceTag/${TagKey}` |
| `autoscaling:PutScheduledUpdateGroupAction` | Grants permission to create or update a scheduled scaling action for an Auto Scaling group | Write | autoScalingGroup\* | `autoscaling:MaxSize`, `autoscaling:MinSize`, `autoscaling:ResourceTag/${TagKey}`, `aws:ResourceTag/${TagKey}` |
| `autoscaling:PutWarmPool` | Grants permission to create or update the warm pool associated with the specified Auto Scaling group | Write | autoScalingGroup\* | `autoscaling:ResourceTag/${TagKey}`, `aws:ResourceTag/${TagKey}` |
| `autoscaling:RecordLifecycleActionHeartbeat` | Grants permission to record a heartbeat for the lifecycle action associated with the specified token or instance | Write | autoScalingGroup\* | `autoscaling:ResourceTag/${TagKey}`, `aws:ResourceTag/${TagKey}` |
| `autoscaling:ResumeProcesses` | Grants permission to resume the specified suspended Auto Scaling processes, or all suspended process, for the specified Auto Scaling group | Write | autoScalingGroup\* | `autoscaling:ResourceTag/${TagKey}`, `aws:ResourceTag/${TagKey}` |
| `autoscaling:RollbackInstanceRefresh` | Grants permission to rollback an instance refresh operation in progress | Write | autoScalingGroup\* | `autoscaling:ResourceTag/${TagKey}`, `aws:ResourceTag/${TagKey}` |
| `autoscaling:SetDesiredCapacity` | Grants permission to set the size of the specified Auto Scaling group | Write | autoScalingGroup\* | `autoscaling:ResourceTag/${TagKey}`, `aws:ResourceTag/${TagKey}` |
| `autoscaling:SetInstanceHealth` | Grants permission to set the health status of the specified instance | Write | autoScalingGroup\* | `autoscaling:ResourceTag/${TagKey}`, `aws:ResourceTag/${TagKey}` |
| `autoscaling:SetInstanceProtection` | Grants permission to update the instance protection settings of the specified instances | Write | autoScalingGroup\* | `autoscaling:ResourceTag/${TagKey}`, `aws:ResourceTag/${TagKey}` |
| `autoscaling:StartInstanceRefresh` | Grants permission to start a new instance refresh operation | Write | autoScalingGroup\* | `autoscaling:ImageId`, `autoscaling:ResourceTag/${TagKey}`, `autoscaling:TargetCapacityTypes`, `aws:ResourceTag/${TagKey}` |
| `autoscaling:SuspendProcesses` | Grants permission to suspend the specified Auto Scaling processes, or all processes, for the specified Auto Scaling group | Write | autoScalingGroup\* | `autoscaling:ResourceTag/${TagKey}`, `aws:ResourceTag/${TagKey}` |
| `autoscaling:TerminateInstanceInAutoScalingGroup` | Grants permission to terminate the specified instance and optionally adjust the desired group size | Write | autoScalingGroup\* | `autoscaling:ResourceTag/${TagKey}`, `aws:ResourceTag/${TagKey}` |
| `autoscaling:UpdateAutoScalingGroup` | Grants permission to update the configuration for the specified Auto Scaling group | Write | autoScalingGroup\* | `autoscaling:CapacityReservationIds`, `autoscaling:CapacityReservationResourceGroupArns`, `autoscaling:ImageId`, `autoscaling:InstanceTypes`, `autoscaling:LaunchConfigurationName`, `autoscaling:LaunchTemplateVersionSpecified`, `autoscaling:MaxSize`, `autoscaling:MinSize`, `autoscaling:ResourceTag/${TagKey}`, `autoscaling:TargetCapacityTypes`, `autoscaling:VPCZoneIdentifiers`, `aws:ResourceTag/${TagKey}` |

### Resource types

| Resource type | ARN | Condition keys |
|---|---|---|
| `autoScalingGroup` | `arn:${Partition}:autoscaling:${Region}:${Account}:autoScalingGroup:${GroupId}:autoScalingGroupName/${GroupFriendlyName}` | `autoscaling:ResourceTag/${TagKey}`, `aws:ResourceTag/${TagKey}` |
| `launchConfiguration` | `arn:${Partition}:autoscaling:${Region}:${Account}:launchConfiguration:${Id}:launchConfigurationName/${LaunchConfigurationName}` | not listed |

### Condition keys

| Condition key | Description | Type |
|---|---|---|
| `autoscaling:CapacityReservationIds` | Filters access based on the Capacity Reservation IDs | ArrayOfString |
| `autoscaling:CapacityReservationResourceGroupArns` | Filters access based on the ARN of a Capacity Reservation resource group | ArrayOfString |
| `autoscaling:ForceDelete` | Filters access based on whether the force delete option is specified when deleting an Auto Scaling group | Bool |
| `autoscaling:ImageId` | Filters access based on the AMI ID for the launch configuration | String |
| `autoscaling:InstanceType` | Filters access based on the instance type for the launch configuration | String |
| `autoscaling:InstanceTypes` | Filters access based on the instance types present as overrides to a launch template for a mixed instances policy. Use it to qualify which instance types can be explicitly defined in the policy | String |
| `autoscaling:LaunchConfigurationName` | Filters access based on the name of a launch configuration | String |
| `autoscaling:LaunchTemplateVersionSpecified` | Filters access based on whether users can specify any version of a launch template or only the Latest or Default version | Bool |
| `autoscaling:LoadBalancerNames` | Filters access based on the name of the load balancer | ArrayOfString |
| `autoscaling:MaxSize` | Filters access based on the maximum scaling size in the request | Numeric |
| `autoscaling:MetadataHttpEndpoint` | Filters access based on whether the HTTP endpoint is enabled for the instance metadata service | String |
| `autoscaling:MetadataHttpPutResponseHopLimit` | Filters access based on the allowed number of hops when calling the instance metadata service | Numeric |
| `autoscaling:MetadataHttpTokens` | Filters access based on whether tokens are required when calling the instance metadata service (optional or required) | String |
| `autoscaling:MinSize` | Filters access based on the minimum scaling size in the request | Numeric |
| `autoscaling:OperatorPrincipal` | Filters access based on the the operator for EC2 Managed Instances | String |
| `autoscaling:ResourceTag/${TagKey}` | Filters access based on the tags associated with the resource | String |
| `autoscaling:SpotPrice` | Filters access based on the price for Spot Instances for the launch configuration | Numeric |
| `autoscaling:TargetCapacityTypes` | Filters access based on the target capacity types present in the distribution segments of a mixed instances policy. Use it to qualify which capacity types can be explicitly defined in the policy | ArrayOfString |
| `autoscaling:TargetGroupARNs` | Filters access based on the ARN of a target group | ArrayOfARN |
| `autoscaling:TrafficSourceIdentifiers` | Filters access based on the identifiers of the traffic sources | ArrayOfString |
| `autoscaling:VPCZoneIdentifiers` | Filters access based on the identifier of a VPC zone | ArrayOfString |
| `aws:RequestTag/${TagKey}` | Filters access based on the tags that are passed in the request | String |
| `aws:ResourceTag/${TagKey}` | Filters access based on the tags associated with the resource | String |
| `aws:TagKeys` | Filters access based on the tag keys that are passed in the request | ArrayOfString |

### API operations and the actions they authorize

| Operation | SDK client | IAM actions |
|---|---|---|
| `AttachInstances` | not listed | `autoscaling:AttachInstances` |
| `AttachLoadBalancerTargetGroups` | not listed | `autoscaling:AttachLoadBalancerTargetGroups` |
| `AttachLoadBalancers` | not listed | `autoscaling:AttachLoadBalancers` |
| `AttachTrafficSources` | not listed | `autoscaling:AttachTrafficSources` |
| `BatchDeleteScheduledAction` | not listed | `autoscaling:BatchDeleteScheduledAction` |
| `BatchPutScheduledUpdateGroupAction` | not listed | `autoscaling:BatchPutScheduledUpdateGroupAction` |
| `CancelInstanceRefresh` | not listed | `autoscaling:CancelInstanceRefresh` |
| `CompleteLifecycleAction` | not listed | `autoscaling:CompleteLifecycleAction` |
| `CreateAutoScalingGroup` | not listed | `autoscaling:CreateAutoScalingGroup`, `autoscaling:CreateOrUpdateTags`, `iam:PassRole` |
| `CreateLaunchConfiguration` | not listed | `autoscaling:CreateLaunchConfiguration`, `iam:PassRole` |
| `CreateOrUpdateTags` | not listed | `autoscaling:CreateOrUpdateTags` |
| `DeleteAutoScalingGroup` | not listed | `autoscaling:DeleteAutoScalingGroup` |
| `DeleteLaunchConfiguration` | not listed | `autoscaling:DeleteLaunchConfiguration` |
| `DeleteLifecycleHook` | not listed | `autoscaling:DeleteLifecycleHook` |
| `DeleteNotificationConfiguration` | not listed | `autoscaling:DeleteNotificationConfiguration` |
| `DeletePolicy` | not listed | `autoscaling:DeletePolicy` |
| `DeleteScheduledAction` | not listed | `autoscaling:DeleteScheduledAction` |
| `DeleteTags` | not listed | `autoscaling:DeleteTags` |
| `DeleteWarmPool` | not listed | `autoscaling:DeleteWarmPool` |
| `DescribeAccountLimits` | not listed | `autoscaling:DescribeAccountLimits` |
| `DescribeAccountSettings` | not listed | `autoscaling:DescribeAccountSettings` |
| `DescribeAdjustmentTypes` | not listed | `autoscaling:DescribeAdjustmentTypes` |
| `DescribeAutoScalingGroups` | not listed | `autoscaling:DescribeAutoScalingGroups` |
| `DescribeAutoScalingInstances` | not listed | `autoscaling:DescribeAutoScalingInstances` |
| `DescribeAutoScalingNotificationTypes` | not listed | `autoscaling:DescribeAutoScalingNotificationTypes` |
| `DescribeInstanceRefreshes` | not listed | `autoscaling:DescribeInstanceRefreshes` |
| `DescribeLaunchConfigurations` | not listed | `autoscaling:DescribeLaunchConfigurations` |
| `DescribeLifecycleHookTypes` | not listed | `autoscaling:DescribeLifecycleHookTypes` |
| `DescribeLifecycleHooks` | not listed | `autoscaling:DescribeLifecycleHooks` |
| `DescribeLoadBalancerTargetGroups` | not listed | `autoscaling:DescribeLoadBalancerTargetGroups` |
| `DescribeLoadBalancers` | not listed | `autoscaling:DescribeLoadBalancers` |
| `DescribeMetricCollectionTypes` | not listed | `autoscaling:DescribeMetricCollectionTypes` |
| `DescribeNotificationConfigurations` | not listed | `autoscaling:DescribeNotificationConfigurations` |
| `DescribePolicies` | not listed | `autoscaling:DescribePolicies` |
| `DescribeScalingActivities` | not listed | `autoscaling:DescribeScalingActivities` |
| `DescribeScalingProcessTypes` | not listed | `autoscaling:DescribeScalingProcessTypes` |
| `DescribeScheduledActions` | not listed | `autoscaling:DescribeScheduledActions` |
| `DescribeTags` | not listed | `autoscaling:DescribeTags` |
| `DescribeTerminationPolicyTypes` | not listed | `autoscaling:DescribeTerminationPolicyTypes` |
| `DescribeTrafficSources` | not listed | `autoscaling:DescribeTrafficSources` |
| `DescribeWarmPool` | not listed | `autoscaling:DescribeWarmPool` |
| `DetachInstances` | not listed | `autoscaling:DetachInstances` |
| `DetachLoadBalancerTargetGroups` | not listed | `autoscaling:DetachLoadBalancerTargetGroups` |
| `DetachLoadBalancers` | not listed | `autoscaling:DetachLoadBalancers` |
| `DetachTrafficSources` | not listed | `autoscaling:DetachTrafficSources` |
| `DisableMetricsCollection` | not listed | `autoscaling:DisableMetricsCollection` |
| `EnableMetricsCollection` | not listed | `autoscaling:EnableMetricsCollection` |
| `EnterStandby` | not listed | `autoscaling:EnterStandby` |
| `ExecutePolicy` | not listed | `autoscaling:ExecutePolicy` |
| `ExitStandby` | not listed | `autoscaling:ExitStandby` |
| `GetPredictiveScalingForecast` | not listed | `autoscaling:GetPredictiveScalingForecast` |
| `LaunchInstances` | not listed | `autoscaling:LaunchInstances` |
| `PutAccountSetting` | not listed | `autoscaling:PutAccountSetting` |
| `PutLifecycleHook` | not listed | `autoscaling:PutLifecycleHook`, `iam:PassRole` |
| `PutNotificationConfiguration` | not listed | `autoscaling:PutNotificationConfiguration` |
| `PutScalingPolicy` | not listed | `autoscaling:PutScalingPolicy` |
| `PutScheduledUpdateGroupAction` | not listed | `autoscaling:PutScheduledUpdateGroupAction` |
| `PutWarmPool` | not listed | `autoscaling:PutWarmPool` |
| `RecordLifecycleActionHeartbeat` | not listed | `autoscaling:RecordLifecycleActionHeartbeat` |
| `ResumeProcesses` | not listed | `autoscaling:ResumeProcesses` |
| `RollbackInstanceRefresh` | not listed | `autoscaling:RollbackInstanceRefresh` |
| `SetDesiredCapacity` | not listed | `autoscaling:SetDesiredCapacity` |
| `SetInstanceHealth` | not listed | `autoscaling:SetInstanceHealth` |
| `SetInstanceProtection` | not listed | `autoscaling:SetInstanceProtection` |
| `StartInstanceRefresh` | not listed | `autoscaling:StartInstanceRefresh` |
| `SuspendProcesses` | not listed | `autoscaling:SuspendProcesses` |
| `TerminateInstanceInAutoScalingGroup` | not listed | `autoscaling:TerminateInstanceInAutoScalingGroup` |
| `UpdateAutoScalingGroup` | not listed | `autoscaling:UpdateAutoScalingGroup`, `iam:PassRole` |

## Notes

- Source: https://docs.aws.amazon.com/service-authorization/latest/reference/list_autoscaling.html (Service Authorization Reference, retrieved 2026-12-01 as the Markdown twin https://docs.aws.amazon.com/service-authorization/latest/reference/full.md; CC BY-SA 4.0). All names, descriptions, access levels, ARN formats, condition-key types and the operation-to-action mapping are as written there. "not listed" means the documentation has no value.
- Source: https://docs.aws.amazon.com/IAM/latest/UserGuide/sts_example_sts_GetFederationToken_section.html (retrieved 2026-12-01 as the Markdown twin https://docs.aws.amazon.com/IAM/latest/UserGuide/sts_example_sts_GetFederationToken_section.md). The policy example in Signature / Usage is copied from this page of the IAM User Guide (code in the AWS documentation: MIT-0).
- Not published: none. The Service Authorization Reference JSON (used only for a local cross-check, not published) lists nothing for this prefix that the documentation page lacks.

## Related

- [README](README.md)
