# Auto Scaling API (auto-scaling)

| Name | Description | Path |
|---|---|---|
| `AttachInstances` | Attaches one or more EC2 instances to the specified Auto Scaling group. | [operations-1.md](operations-1.md#attachinstances) |
| `AttachLoadBalancerTargetGroups` | Attaches one or more target groups to the specified Auto Scaling group. | [operations-1.md](operations-1.md#attachloadbalancertargetgroups) |
| `AttachLoadBalancers` | Attaches one or more Classic Load Balancers to the specified Auto Scaling group. | [operations-1.md](operations-1.md#attachloadbalancers) |
| `AttachTrafficSources` | Attaches one or more traffic sources to the specified Auto Scaling group. | [operations-1.md](operations-1.md#attachtrafficsources) |
| `BatchDeleteScheduledAction` | Deletes one or more scheduled actions for the specified Auto Scaling group. | [operations-1.md](operations-1.md#batchdeletescheduledaction) |
| `BatchPutScheduledUpdateGroupAction` | Creates or updates one or more scheduled scaling actions for an Auto Scaling group. | [operations-1.md](operations-1.md#batchputscheduledupdategroupaction) |
| `CancelInstanceRefresh` | Cancels an instance refresh or rollback that is in progress. | [operations-1.md](operations-1.md#cancelinstancerefresh) |
| `CompleteLifecycleAction` | Completes the lifecycle action for the specified token or instance with the specified result. | [operations-1.md](operations-1.md#completelifecycleaction) |
| `CreateAutoScalingGroup` | We strongly recommend using a launch template when calling this operation to ensure full functionality for Amazon EC2 ... | [operations-1.md](operations-1.md#createautoscalinggroup) |
| `CreateLaunchConfiguration` | Creates a launch configuration. | [operations-1.md](operations-1.md#createlaunchconfiguration) |
| `CreateOrUpdateTags` | Creates or updates tags for the specified Auto Scaling group. | [operations-1.md](operations-1.md#createorupdatetags) |
| `DeleteAutoScalingGroup` | Deletes the specified Auto Scaling group. | [operations-1.md](operations-1.md#deleteautoscalinggroup) |
| `DeleteLaunchConfiguration` | Deletes the specified launch configuration. | [operations-1.md](operations-1.md#deletelaunchconfiguration) |
| `DeleteLifecycleHook` | Deletes the specified lifecycle hook. | [operations-1.md](operations-1.md#deletelifecyclehook) |
| `DeleteNotificationConfiguration` | Deletes the specified notification. | [operations-1.md](operations-1.md#deletenotificationconfiguration) |
| `DeletePolicy` | Deletes the specified scaling policy. | [operations-1.md](operations-1.md#deletepolicy) |
| `DeleteScheduledAction` | Deletes the specified scheduled action. | [operations-1.md](operations-1.md#deletescheduledaction) |
| `DeleteTags` | Deletes the specified tags. | [operations-1.md](operations-1.md#deletetags) |
| `DeleteWarmPool` | Deletes the warm pool for the specified Auto Scaling group. | [operations-1.md](operations-1.md#deletewarmpool) |
| `DescribeAccountLimits` | Describes the current Amazon EC2 Auto Scaling resource quotas for your account. | [operations-1.md](operations-1.md#describeaccountlimits) |
| `DescribeAccountSettings` | Describes the current Amazon EC2 Auto Scaling account settings for your account. | [operations-1.md](operations-1.md#describeaccountsettings) |
| `DescribeAdjustmentTypes` | Describes the available adjustment types for step scaling and simple scaling policies. | [operations-1.md](operations-1.md#describeadjustmenttypes) |
| `DescribeAutoScalingGroups` | Gets information about the Auto Scaling groups in the account and Region. | [operations-1.md](operations-1.md#describeautoscalinggroups) |
| `DescribeAutoScalingInstances` | Gets information about the Auto Scaling instances in the account and Region. | [operations-1.md](operations-1.md#describeautoscalinginstances) |
| `DescribeAutoScalingNotificationTypes` | Describes the notification types that are supported by Amazon EC2 Auto Scaling. | [operations-1.md](operations-1.md#describeautoscalingnotificationtypes) |
| `DescribeInstanceRefreshes` | Gets information about the instance refreshes for the specified Auto Scaling group from the previous six weeks. | [operations-1.md](operations-1.md#describeinstancerefreshes) |
| `DescribeLaunchConfigurations` | Gets information about the launch configurations in the account and Region. | [operations-1.md](operations-1.md#describelaunchconfigurations) |
| `DescribeLifecycleHookTypes` | Describes the available types of lifecycle hooks. | [operations-1.md](operations-1.md#describelifecyclehooktypes) |
| `DescribeLifecycleHooks` | Gets information about the lifecycle hooks for the specified Auto Scaling group. | [operations-1.md](operations-1.md#describelifecyclehooks) |
| `DescribeLoadBalancerTargetGroups` | Gets information about the Elastic Load Balancing target groups for the specified Auto Scaling group. | [operations-1.md](operations-1.md#describeloadbalancertargetgroups) |
| `DescribeLoadBalancers` | Gets information about the load balancers for the specified Auto Scaling group. | [operations-1.md](operations-1.md#describeloadbalancers) |
| `DescribeMetricCollectionTypes` | Describes the available CloudWatch metrics for Amazon EC2 Auto Scaling. | [operations-2.md](operations-2.md#describemetriccollectiontypes) |
| `DescribeNotificationConfigurations` | Gets information about the Amazon SNS notifications that are configured for one or more Auto Scaling groups. | [operations-2.md](operations-2.md#describenotificationconfigurations) |
| `DescribePolicies` | Gets information about the scaling policies in the account and Region. | [operations-2.md](operations-2.md#describepolicies) |
| `DescribeScalingActivities` | Gets information about the scaling activities in the account and Region. | [operations-2.md](operations-2.md#describescalingactivities) |
| `DescribeScalingProcessTypes` | Describes the scaling process types for use with the ResumeProcesses and SuspendProcesses APIs. | [operations-2.md](operations-2.md#describescalingprocesstypes) |
| `DescribeScheduledActions` | Gets information about the scheduled actions that haven't run or that have not reached their end time. | [operations-2.md](operations-2.md#describescheduledactions) |
| `DescribeTags` | Describes the specified tags. | [operations-2.md](operations-2.md#describetags) |
| `DescribeTerminationPolicyTypes` | Describes the termination policies supported by Amazon EC2 Auto Scaling. | [operations-2.md](operations-2.md#describeterminationpolicytypes) |
| `DescribeTrafficSources` | Gets information about the traffic sources for the specified Auto Scaling group. | [operations-2.md](operations-2.md#describetrafficsources) |
| `DescribeWarmPool` | Gets information about a warm pool and its instances. | [operations-2.md](operations-2.md#describewarmpool) |
| `DetachInstances` | Removes one or more instances from the specified Auto Scaling group. | [operations-2.md](operations-2.md#detachinstances) |
| `DetachLoadBalancerTargetGroups` | Detaches one or more target groups from the specified Auto Scaling group. | [operations-2.md](operations-2.md#detachloadbalancertargetgroups) |
| `DetachLoadBalancers` | Detaches one or more Classic Load Balancers from the specified Auto Scaling group. | [operations-2.md](operations-2.md#detachloadbalancers) |
| `DetachTrafficSources` | Detaches one or more traffic sources from the specified Auto Scaling group. | [operations-2.md](operations-2.md#detachtrafficsources) |
| `DisableMetricsCollection` | Disables group metrics collection for the specified Auto Scaling group. | [operations-2.md](operations-2.md#disablemetricscollection) |
| `EnableMetricsCollection` | Enables group metrics collection for the specified Auto Scaling group. | [operations-2.md](operations-2.md#enablemetricscollection) |
| `EnterStandby` | Moves the specified instances into the standby state. | [operations-2.md](operations-2.md#enterstandby) |
| `ExecutePolicy` | Executes the specified policy. | [operations-2.md](operations-2.md#executepolicy) |
| `ExitStandby` | Moves the specified instances out of the standby state. | [operations-2.md](operations-2.md#exitstandby) |
| `GetPredictiveScalingForecast` | Retrieves the forecast data for a predictive scaling policy. | [operations-2.md](operations-2.md#getpredictivescalingforecast) |
| `LaunchInstances` | Launches a specified number of instances in an Auto Scaling group. | [operations-2.md](operations-2.md#launchinstances) |
| `PutAccountSetting` | Modifies an account setting for your account. | [operations-2.md](operations-2.md#putaccountsetting) |
| `PutLifecycleHook` | Creates or updates a lifecycle hook for the specified Auto Scaling group. | [operations-2.md](operations-2.md#putlifecyclehook) |
| `PutNotificationConfiguration` | Configures an Auto Scaling group to send notifications when specified events take place. | [operations-2.md](operations-2.md#putnotificationconfiguration) |
| `PutScalingPolicy` | Creates or updates a scaling policy for an Auto Scaling group. | [operations-2.md](operations-2.md#putscalingpolicy) |
| `PutScheduledUpdateGroupAction` | Creates or updates a scheduled scaling action for an Auto Scaling group. | [operations-2.md](operations-2.md#putscheduledupdategroupaction) |
| `PutWarmPool` | Creates or updates a warm pool for the specified Auto Scaling group. | [operations-2.md](operations-2.md#putwarmpool) |
| `RecordLifecycleActionHeartbeat` | Records a heartbeat for the lifecycle action associated with the specified token or instance. | [operations-2.md](operations-2.md#recordlifecycleactionheartbeat) |
| `ResumeProcesses` | Resumes the specified suspended auto scaling processes, or all suspended process, for the specified Auto Scaling group. | [operations-2.md](operations-2.md#resumeprocesses) |
| `RollbackInstanceRefresh` | Cancels an instance refresh that is in progress and rolls back any changes that it made. | [operations-2.md](operations-2.md#rollbackinstancerefresh) |
| `SetDesiredCapacity` | Sets the size of the specified Auto Scaling group. | [operations-2.md](operations-2.md#setdesiredcapacity) |
| `SetInstanceHealth` | Sets the health status of the specified instance. | [operations-2.md](operations-2.md#setinstancehealth) |
| `SetInstanceProtection` | Updates the instance protection settings of the specified instances. | [operations-2.md](operations-2.md#setinstanceprotection) |
| `StartInstanceRefresh` | Starts an instance refresh. | [operations-3.md](operations-3.md#startinstancerefresh) |
| `SuspendProcesses` | Suspends the specified auto scaling processes, or all processes, for the specified Auto Scaling group. | [operations-3.md](operations-3.md#suspendprocesses) |
| `TerminateInstanceInAutoScalingGroup` | Terminates the specified instance and optionally adjusts the desired group size. | [operations-3.md](operations-3.md#terminateinstanceinautoscalinggroup) |
| `UpdateAutoScalingGroup` | We strongly recommend that all Auto Scaling groups use launch templates to ensure full functionality for Amazon EC2 ... | [operations-3.md](operations-3.md#updateautoscalinggroup) |
| Data types (shapes-1) | Structures, unions, enums and errors referenced by the operations of `auto-scaling`. | [shapes-1.md](shapes-1.md) |
| Data types (shapes-2) | Structures, unions, enums and errors referenced by the operations of `auto-scaling`. | [shapes-2.md](shapes-2.md) |
