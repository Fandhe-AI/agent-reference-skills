---
source: https://github.com/aws/api-models-aws/blob/2db75858fb106a3570a7f936172e785c7b2f12c1/models/codedeploy/service/2014-10-06/codedeploy-2014-10-06.json
---

# AWS CodeDeploy data types (codedeploy) (part 2/2)

## Signature / Usage

Structures, unions, enums and errors referenced by the operations of `codedeploy`.

Snippet taken from https://github.com/aws/api-models-aws/blob/2db75858fb106a3570a7f936172e785c7b2f12c1/models/codedeploy/service/2014-10-06/codedeploy-2014-10-06.json#L4276-L4289 (shape `DeploymentQueue`, lines 4276-4289 of the model file, verbatim):

```json
    "com.amazonaws.codedeploy#DeploymentQueue": {
      "type": "structure",
      "members": {
        "status": {
          "target": "com.amazonaws.codedeploy#DeploymentQueueStatus",
          "traits": {
            "smithy.api#documentation": "<p>Indicates whether deployment queuing is turned on for the deployment group. If this\n            option is set to <code>ENABLED</code>, a deployment created while another deployment is\n            in progress waits with status <code>Queued</code> and starts when the deployment group\n            is free. Only one such deployment can wait at a time. If this option is set to\n            <code>DISABLED</code> or is unspecified, a deployment created while another deployment\n            is in progress fails with <code>DeploymentLimitExceededException</code>.</p>"
          }
        }
      },
      "traits": {
        "smithy.api#documentation": "<p>Information about deployment queuing for the deployment group.</p>"
      }
    },
```

## Options / Props

### CloudFormationTarget

- Kind: structure
- Information about the target to be updated by an CloudFormation blue/green deployment. This target type is used for all deployments initiated by a CloudFormation stack update.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `deploymentId` | string | no |  | The unique ID of an CloudFormation blue/green deployment. |
| `targetId` | string | no |  | The unique ID of a deployment target that has a type of `CloudFormationTarget`. |
| `lastUpdatedAt` | timestamp | no |  | The date and time when the target application was updated by an CloudFormation blue/green deployment. |
| `lifecycleEvents` | list<[LifecycleEvent](shapes-1.md#lifecycleevent)> | no |  | The lifecycle events of the CloudFormation blue/green deployment to this target application. |
| `status` | [TargetStatus](shapes-2.md#targetstatus) | no |  | The status of an CloudFormation blue/green deployment's target application. |
| `resourceType` | string | no |  | The resource type for the CloudFormation blue/green deployment. |
| `targetVersionWeight` | double | no | model default `0` | The percentage of production traffic that the target version of an CloudFormation blue/green deployment receives. |

### DeploymentConfigInfo

- Kind: structure
- Information about a deployment configuration.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `deploymentConfigId` | string | no |  | The deployment configuration ID. |
| `deploymentConfigName` | string | no | length 1..100; pattern `^[A-Za-z0-9+=,.@_-]*$` | The deployment configuration name. |
| `minimumHealthyHosts` | [MinimumHealthyHosts](shapes-2.md#minimumhealthyhosts) | no |  | Information about the number or percentage of minimum healthy instances. |
| `createTime` | timestamp | no |  | The time at which the deployment configuration was created. |
| `computePlatform` | [ComputePlatform](shapes-1.md#computeplatform) | no |  | The destination platform type for the deployment (`Lambda`, `Server`, or `ECS`). |
| `trafficRoutingConfig` | [TrafficRoutingConfig](shapes-2.md#trafficroutingconfig) | no |  | The configuration that specifies how the deployment traffic is routed. Used for deployments with a Lambda or Amazon ECS compute platform only. |
| `zonalConfig` | [ZonalConfig](shapes-2.md#zonalconfig) | no |  | Information about a zonal configuration. |

### DeploymentGroupInfo

- Kind: structure
- Information about a deployment group.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `applicationName` | string | no | length 1..100; pattern `^[A-Za-z0-9+=,.@_-]*$` | The application name. |
| `deploymentGroupId` | string | no |  | The deployment group ID. |
| `deploymentGroupName` | string | no | length 1..100; pattern `^[A-Za-z0-9+=,.@_-]*$` | The deployment group name. |
| `deploymentConfigName` | string | no | length 1..100; pattern `^[A-Za-z0-9+=,.@_-]*$` | The deployment configuration name. |
| `ec2TagFilters` | list<[EC2TagFilter](shapes-1.md#ec2tagfilter)> | no |  | The Amazon EC2 tags on which to filter. The deployment group includes EC2 instances with any of the specified tags. |
| `onPremisesInstanceTagFilters` | list<[TagFilter](shapes-2.md#tagfilter)> | no |  | The on-premises instance tags on which to filter. The deployment group includes on-premises instances with any of the specified tags. |
| `autoScalingGroups` | list<[AutoScalingGroup](shapes-1.md#autoscalinggroup)> | no |  | A list of associated Auto Scaling groups. |
| `serviceRoleArn` | string | no |  | A service role Amazon Resource Name (ARN) that grants CodeDeploy permission to make calls to Amazon Web Services services on your behalf. For more information, see [Create a Service Role for CodeDeploy](https://docs.aws.amazon.com/codedeploy/latest/userguide/getting-started-create-service-role.html) in the CodeDeploy User Guide. |
| `targetRevision` | [RevisionLocation](shapes-2.md#revisionlocation) | no |  | Information about the deployment group's target revision, including type and location. |
| `triggerConfigurations` | list<[TriggerConfig](shapes-2.md#triggerconfig)> | no |  | Information about triggers associated with the deployment group. |
| `alarmConfiguration` | [AlarmConfiguration](shapes-1.md#alarmconfiguration) | no |  | A list of alarms associated with the deployment group. |
| `autoRollbackConfiguration` | [AutoRollbackConfiguration](shapes-1.md#autorollbackconfiguration) | no |  | Information about the automatic rollback configuration associated with the deployment group. |
| `deploymentStyle` | [DeploymentStyle](shapes-1.md#deploymentstyle) | no |  | Information about the type of deployment, either in-place or blue/green, you want to run and whether to route deployment traffic behind a load balancer. |
| `outdatedInstancesStrategy` | [OutdatedInstancesStrategy](shapes-2.md#outdatedinstancesstrategy) | no |  | Indicates what happens when new Amazon EC2 instances are launched mid-deployment and do not receive the deployed application revision.<br>If this option is set to `UPDATE` or is unspecified, CodeDeploy initiates one or more 'auto-update outdated instances' deployments to apply the deployed application revision to the new Amazon EC2 instances.<br>If this option is set to `IGNORE`, CodeDeploy does not initiate a deployment to update the new Amazon EC2 instances. This may result in instances having different revisions. |
| `blueGreenDeploymentConfiguration` | [BlueGreenDeploymentConfiguration](shapes-1.md#bluegreendeploymentconfiguration) | no |  | Information about blue/green deployment options for a deployment group. |
| `loadBalancerInfo` | [LoadBalancerInfo](shapes-2.md#loadbalancerinfo) | no |  | Information about the load balancer to use in a deployment. |
| `lastSuccessfulDeployment` | [LastDeploymentInfo](shapes-1.md#lastdeploymentinfo) | no |  | Information about the most recent successful deployment to the deployment group. |
| `lastAttemptedDeployment` | [LastDeploymentInfo](shapes-1.md#lastdeploymentinfo) | no |  | Information about the most recent attempted deployment to the deployment group. |
| `ec2TagSet` | [EC2TagSet](shapes-1.md#ec2tagset) | no |  | Information about groups of tags applied to an Amazon EC2 instance. The deployment group includes only Amazon EC2 instances identified by all of the tag groups. Cannot be used in the same call as ec2TagFilters. |
| `onPremisesTagSet` | [OnPremisesTagSet](shapes-2.md#onpremisestagset) | no |  | Information about groups of tags applied to an on-premises instance. The deployment group includes only on-premises instances identified by all the tag groups. Cannot be used in the same call as onPremisesInstanceTagFilters. |
| `computePlatform` | [ComputePlatform](shapes-1.md#computeplatform) | no |  | The destination platform type for the deployment (`Lambda`, `Server`, or `ECS`). |
| `ecsServices` | list<[ECSService](shapes-1.md#ecsservice)> | no |  | The target Amazon ECS services in the deployment group. This applies only to deployment groups that use the Amazon ECS compute platform. A target Amazon ECS service is specified as an Amazon ECS cluster and service name pair using the format `<clustername>:<servicename>`. |
| `ec2DeploymentOptions` | [EC2DeploymentOptions](shapes-1.md#ec2deploymentoptions) | no |  |  |
| `deploymentQueue` | [DeploymentQueue](shapes-2.md#deploymentqueue) | no |  | Information about deployment queuing for the deployment group. |
| `terminationHookEnabled` | boolean | no | model default `false` | Indicates whether the deployment group was configured to have CodeDeploy install a termination hook into an Auto Scaling group.<br>For more information about the termination hook, see [How Amazon EC2 Auto Scaling works with CodeDeploy](https://docs.aws.amazon.com/codedeploy/latest/userguide/integrations-aws-auto-scaling.html#integrations-aws-auto-scaling-behaviors) in the CodeDeploy User Guide. |

### DeploymentInfo

- Kind: structure
- Information about a deployment.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `applicationName` | string | no | length 1..100; pattern `^[A-Za-z0-9+=,.@_-]*$` | The application name. |
| `deploymentGroupName` | string | no | length 1..100; pattern `^[A-Za-z0-9+=,.@_-]*$` | The deployment group name. |
| `deploymentConfigName` | string | no | length 1..100; pattern `^[A-Za-z0-9+=,.@_-]*$` | The deployment configuration name. |
| `deploymentId` | string | no |  | The unique ID of a deployment. |
| `previousRevision` | [RevisionLocation](shapes-2.md#revisionlocation) | no |  | Information about the application revision that was deployed to the deployment group before the most recent successful deployment. |
| `revision` | [RevisionLocation](shapes-2.md#revisionlocation) | no |  | Information about the location of stored application artifacts and the service from which to retrieve them. |
| `status` | [DeploymentStatus](shapes-1.md#deploymentstatus) | no |  | The current state of the deployment as a whole. |
| `errorInformation` | [ErrorInformation](shapes-1.md#errorinformation) | no |  | Information about any error associated with this deployment. |
| `createTime` | timestamp | no |  | A timestamp that indicates when the deployment was created. |
| `startTime` | timestamp | no |  | A timestamp that indicates when the deployment was deployed to the deployment group.<br>In some cases, the reported value of the start time might be later than the complete time. This is due to differences in the clock settings of backend servers that participate in the deployment process. |
| `completeTime` | timestamp | no |  | A timestamp that indicates when the deployment was complete. |
| `deploymentOverview` | [DeploymentOverview](shapes-1.md#deploymentoverview) | no |  | A summary of the deployment status of the instances in the deployment. |
| `description` | string | no |  | A comment about the deployment. |
| `creator` | [DeploymentCreator](shapes-1.md#deploymentcreator) | no |  | The means by which the deployment was created:<br>- `user`: A user created the deployment.<br>- `autoscaling`: Amazon EC2 Auto Scaling created the deployment.<br>- `codeDeployRollback`: A rollback process created the deployment.<br>- `CodeDeployAutoUpdate`: An auto-update process created the deployment when it detected outdated Amazon EC2 instances. |
| `ignoreApplicationStopFailures` | boolean | no | model default `false` | If true, then if an `ApplicationStop`, `BeforeBlockTraffic`, or `AfterBlockTraffic` deployment lifecycle event to an instance fails, then the deployment continues to the next deployment lifecycle event. For example, if `ApplicationStop` fails, the deployment continues with DownloadBundle. If `BeforeBlockTraffic` fails, the deployment continues with `BlockTraffic`. If `AfterBlockTraffic` fails, the deployment continues with `ApplicationStop`.<br>If false or not specified, then if a lifecycle event fails during a deployment to an instance, that deployment fails. If deployment to that instance is part of an overall deployment and the number of healthy hosts is not less than the minimum number of healthy hosts, then a deployment to the next instance is attempted.<br>During a deployment, the CodeDeploy agent runs the scripts specified for `ApplicationStop`, `BeforeBlockTraffic`, and `AfterBlockTraffic` in the AppSpec file from the previous successful deployment. (All other scripts are run from the AppSpec file in the current deployment.) If one of these scripts contains an error and does not run successfully, the deployment can fail.<br>If the cause of the failure is a script from the last successful deployment that will never run successfully, create a new deployment and use `ignoreApplicationStopFailures` to specify that the `ApplicationStop`, `BeforeBlockTraffic`, and `AfterBlockTraffic` failures should be ignored. |
| `autoRollbackConfiguration` | [AutoRollbackConfiguration](shapes-1.md#autorollbackconfiguration) | no |  | Information about the automatic rollback configuration associated with the deployment. |
| `updateOutdatedInstancesOnly` | boolean | no | model default `false` | Indicates whether only instances that are not running the latest application revision are to be deployed to. |
| `rollbackInfo` | [RollbackInfo](shapes-2.md#rollbackinfo) | no |  | Information about a deployment rollback. |
| `deploymentStyle` | [DeploymentStyle](shapes-1.md#deploymentstyle) | no |  | Information about the type of deployment, either in-place or blue/green, you want to run and whether to route deployment traffic behind a load balancer. |
| `targetInstances` | [TargetInstances](shapes-2.md#targetinstances) | no |  | Information about the instances that belong to the replacement environment in a blue/green deployment. |
| `instanceTerminationWaitTimeStarted` | boolean | no | model default `false` | Indicates whether the wait period set for the termination of instances in the original environment has started. Status is 'false' if the KEEP_ALIVE option is specified. Otherwise, 'true' as soon as the termination wait period starts. |
| `blueGreenDeploymentConfiguration` | [BlueGreenDeploymentConfiguration](shapes-1.md#bluegreendeploymentconfiguration) | no |  | Information about blue/green deployment options for this deployment. |
| `loadBalancerInfo` | [LoadBalancerInfo](shapes-2.md#loadbalancerinfo) | no |  | Information about the load balancer used in the deployment. |
| `additionalDeploymentStatusInfo` | string | no |  | Provides information about the results of a deployment, such as whether instances in the original environment in a blue/green deployment were not terminated. |
| `fileExistsBehavior` | [FileExistsBehavior](shapes-1.md#fileexistsbehavior) | no |  | Information about how CodeDeploy handles files that already exist in a deployment target location but weren't part of the previous successful deployment.<br>- `DISALLOW`: The deployment fails. This is also the default behavior if no option is specified.<br>- `OVERWRITE`: The version of the file from the application revision currently being deployed replaces the version already on the instance.<br>- `RETAIN`: The version of the file already on the instance is kept and used as part of the new deployment. |
| `deploymentMode` | [DeploymentMode](shapes-1.md#deploymentmode) | no |  | The deployment's type. Valid values are:<br>- `STANDARD`: The deployment installed the specified revision.<br>- `RESTART`: The deployment restarted the application on the target instances using the revision from the deployment group's last successful deployment, without downloading a new revision.<br>This field is absent for deployments created before `deploymentMode` existed, and for `STANDARD` deployments. An absent value must not be interpreted as `STANDARD`; it simply means no value was recorded either way. |
| `deploymentStatusMessages` | list<string> | no |  | Messages that contain information about the status of a deployment. |
| `computePlatform` | [ComputePlatform](shapes-1.md#computeplatform) | no |  | The destination platform type for the deployment (`Lambda`, `Server`, or `ECS`). |
| `externalId` | string | no |  | The unique ID for an external resource (for example, a CloudFormation stack ID) that is linked to this deployment. |
| `relatedDeployments` | [RelatedDeployments](shapes-2.md#relateddeployments) | no |  |  |
| `overrideAlarmConfiguration` | [AlarmConfiguration](shapes-1.md#alarmconfiguration) | no |  |  |
| `ec2DeploymentOptions` | [EC2DeploymentOptions](shapes-1.md#ec2deploymentoptions) | no |  |  |
| `waitInfo` | [DeploymentWaitInfo](shapes-2.md#deploymentwaitinfo) | no |  | Information about why the deployment has not started yet and which deployment it is waiting behind. Present only while the deployment's status is `Queued` and it is waiting to start. It can also be absent for a waiting deployment, when its wait details could not be read. |
| `priority` | [DeploymentPriority](shapes-2.md#deploymentpriority) | no |  | The priority from the `CreateDeployment` request. Valid values are `NORMAL` and `EXPEDITED`. If the request didn't specify a priority, the value is `NORMAL`. This value isn't set for rollbacks, for 'auto-update outdated instances' deployments, for deployments that Amazon EC2 Auto Scaling creates, or for blue/green deployments that CloudFormation creates. It also isn't set for deployments that were created before CodeDeploy started recording the priority. |

### DeploymentPriority

- Kind: enum
- The priority of a deployment. Valid values are `NORMAL` (the default) and `EXPEDITED`.

| Value | Description |
|---|---|
| `NORMAL` |  |
| `EXPEDITED` |  |

### DeploymentQueue

- Kind: structure
- Information about deployment queuing for the deployment group.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `status` | [DeploymentQueueStatus](shapes-2.md#deploymentqueuestatus) | no |  | Indicates whether deployment queuing is turned on for the deployment group. If this option is set to `ENABLED`, a deployment created while another deployment is in progress waits with status `Queued` and starts when the deployment group is free. Only one such deployment can wait at a time. If this option is set to `DISABLED` or is unspecified, a deployment created while another deployment is in progress fails with `DeploymentLimitExceededException`. |

### DeploymentQueueStatus

- Kind: enum
- Indicates whether deployment queuing is turned on for a deployment group. Valid values are `ENABLED` and `DISABLED`.

| Value | Description |
|---|---|
| `ENABLED` |  |
| `DISABLED` |  |

### DeploymentTarget

- Kind: structure
- Information about the deployment target.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `deploymentTargetType` | [DeploymentTargetType](shapes-1.md#deploymenttargettype) | no |  | The deployment type that is specific to the deployment's compute platform or deployments initiated by a CloudFormation stack update. |
| `instanceTarget` | [InstanceTarget](shapes-2.md#instancetarget) | no |  | Information about the target for a deployment that uses the EC2/On-premises compute platform. |
| `lambdaTarget` | [LambdaTarget](shapes-2.md#lambdatarget) | no |  | Information about the target for a deployment that uses the Lambda compute platform. |
| `ecsTarget` | [ECSTarget](shapes-2.md#ecstarget) | no |  | Information about the target for a deployment that uses the Amazon ECS compute platform. |
| `cloudFormationTarget` | [CloudFormationTarget](shapes-2.md#cloudformationtarget) | no |  |  |

### DeploymentWaitInfo

- Kind: structure
- Information about a deployment that is waiting to start.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `reason` | [DeploymentWaitReason](shapes-2.md#deploymentwaitreason) | yes |  | Why the deployment is waiting. The valid value is:<br>- `TARGET_BUSY`: Another deployment is running in the deployment group, or the group is reserved for a rollback. The deployment starts when the group is free. Rollbacks start before deployments that you create.<br>A waiting deployment fails with error code `TIMEOUT` if it waits longer than the maximum wait time, measured from when it was created. The default is 48 hours. Your account can have a different limit, from 1 hour to 7 days. Rollbacks can wait up to 7 days. |
| `waitingBehindDeploymentId` | string | no |  | The ID of the deployment that this deployment is waiting behind. It can be a deployment that CodeDeploy created in your account, such as a rollback or an update of outdated instances. Deployments that Amazon EC2 Auto Scaling starts never block a waiting deployment, so they never appear here. Absent when no deployment is running in the deployment group. |

### DeploymentWaitReason

- Kind: enum
- Why a waiting deployment has not started yet. The valid value is `TARGET_BUSY`. New values might be added. Treat a value you don't recognize as waiting for an unknown reason.

| Value | Description |
|---|---|
| `TARGET_BUSY` |  |

### ECSTarget

- Kind: structure
- Information about the target of an Amazon ECS deployment.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `deploymentId` | string | no |  | The unique ID of a deployment. |
| `targetId` | string | no |  | The unique ID of a deployment target that has a type of `ecsTarget`. |
| `targetArn` | string | no |  | The Amazon Resource Name (ARN) of the target. |
| `lastUpdatedAt` | timestamp | no |  | The date and time when the target Amazon ECS application was updated by a deployment. |
| `lifecycleEvents` | list<[LifecycleEvent](shapes-1.md#lifecycleevent)> | no |  | The lifecycle events of the deployment to this target Amazon ECS application. |
| `status` | [TargetStatus](shapes-2.md#targetstatus) | no |  | The status an Amazon ECS deployment's target ECS application. |
| `taskSetsInfo` | list<[ECSTaskSet](shapes-2.md#ecstaskset)> | no |  | The `ECSTaskSet` objects associated with the ECS target. |

### ECSTaskSet

- Kind: structure
- Information about a set of Amazon ECS tasks in an CodeDeploy deployment. An Amazon ECS task set includes details such as the desired number of tasks, how many tasks are running, and whether the task set serves production traffic. An CodeDeploy application that uses the Amazon ECS compute platform deploys a containerized application in an Amazon ECS service as a task set.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `identifer` | string | no |  | A unique ID of an `ECSTaskSet`. |
| `desiredCount` | long | no | model default `0` | The number of tasks in a task set. During a deployment that uses the Amazon ECS compute type, CodeDeploy instructs Amazon ECS to create a new task set and uses this value to determine how many tasks to create. After the updated task set is created, CodeDeploy shifts traffic to the new task set. |
| `pendingCount` | long | no | model default `0` | The number of tasks in the task set that are in the `PENDING` status during an Amazon ECS deployment. A task in the `PENDING` state is preparing to enter the `RUNNING` state. A task set enters the `PENDING` status when it launches for the first time, or when it is restarted after being in the `STOPPED` state. |
| `runningCount` | long | no | model default `0` | The number of tasks in the task set that are in the `RUNNING` status during an Amazon ECS deployment. A task in the `RUNNING` state is running and ready for use. |
| `status` | string | no |  | The status of the task set. There are three valid task set statuses:<br>- `PRIMARY`: Indicates the task set is serving production traffic.<br>- `ACTIVE`: Indicates the task set is not serving production traffic.<br>- `DRAINING`: Indicates the tasks in the task set are being stopped and their corresponding targets are being deregistered from their target group. |
| `trafficWeight` | double | no | model default `0` | The percentage of traffic served by this task set. |
| `targetGroup` | [TargetGroupInfo](shapes-2.md#targetgroupinfo) | no |  | The target group associated with the task set. The target group is used by CodeDeploy to manage traffic to a task set. |
| `taskSetLabel` | [TargetLabel](shapes-2.md#targetlabel) | no |  | A label that identifies whether the ECS task set is an original target (`BLUE`) or a replacement target (`GREEN`). |

### InstanceInfo

- Kind: structure
- Information about an on-premises instance.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `instanceName` | string | no |  | The name of the on-premises instance. |
| `iamSessionArn` | string | no |  | The ARN of the IAM session associated with the on-premises instance. |
| `iamUserArn` | string | no |  | The user ARN associated with the on-premises instance. |
| `instanceArn` | string | no |  | The ARN of the on-premises instance. |
| `registerTime` | timestamp | no |  | The time at which the on-premises instance was registered. |
| `deregisterTime` | timestamp | no |  | If the on-premises instance was deregistered, the time at which the on-premises instance was deregistered. |
| `tags` | list<[Tag](shapes-2.md#tag)> | no |  | The tags currently associated with the on-premises instance. |

### InstanceTarget

- Kind: structure
- A target Amazon EC2 or on-premises instance during a deployment that uses the EC2/On-premises compute platform.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `deploymentId` | string | no |  | The unique ID of a deployment. |
| `targetId` | string | no |  | The unique ID of a deployment target that has a type of `instanceTarget`. |
| `targetArn` | string | no |  | The Amazon Resource Name (ARN) of the target. |
| `status` | [TargetStatus](shapes-2.md#targetstatus) | no |  | The status an EC2/On-premises deployment's target instance. |
| `lastUpdatedAt` | timestamp | no |  | The date and time when the target instance was updated by a deployment. |
| `lifecycleEvents` | list<[LifecycleEvent](shapes-1.md#lifecycleevent)> | no |  | The lifecycle events of the deployment to this target instance. |
| `instanceLabel` | [TargetLabel](shapes-2.md#targetlabel) | no |  | A label that identifies whether the instance is an original target (`BLUE`) or a replacement target (`GREEN`). |

### LambdaTarget

- Kind: structure
- Information about the target Lambda function during an Lambda deployment.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `deploymentId` | string | no |  | The unique ID of a deployment. |
| `targetId` | string | no |  | The unique ID of a deployment target that has a type of `lambdaTarget`. |
| `targetArn` | string | no |  | The Amazon Resource Name (ARN) of the target. |
| `status` | [TargetStatus](shapes-2.md#targetstatus) | no |  | The status an Lambda deployment's target Lambda function. |
| `lastUpdatedAt` | timestamp | no |  | The date and time when the target Lambda function was updated by a deployment. |
| `lifecycleEvents` | list<[LifecycleEvent](shapes-1.md#lifecycleevent)> | no |  | The lifecycle events of the deployment to this target Lambda function. |
| `lambdaFunctionInfo` | [LambdaFunctionInfo](shapes-1.md#lambdafunctioninfo) | no |  | A `LambdaFunctionInfo` object that describes a target Lambda function. |

### LoadBalancerInfo

- Kind: structure
- Information about the Elastic Load Balancing load balancer or target group used in a deployment.<br>You can use load balancers and target groups in combination. For example, if you have two Classic Load Balancers, and five target groups tied to an Application Load Balancer, you can specify the two Classic Load Balancers in `elbInfoList`, and the five target groups in `targetGroupInfoList`.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `elbInfoList` | list<[ELBInfo](shapes-1.md#elbinfo)> | no |  | An array that contains information about the load balancers to use for load balancing in a deployment. If you're using Classic Load Balancers, specify those load balancers in this array.<br>Note:<br>You can add up to 10 load balancers to the array.<br>Note:<br>If you're using Application Load Balancers or Network Load Balancers, use the `targetGroupInfoList` array instead of this one. |
| `targetGroupInfoList` | list<[TargetGroupInfo](shapes-2.md#targetgroupinfo)> | no |  | An array that contains information about the target groups to use for load balancing in a deployment. If you're using Application Load Balancers and Network Load Balancers, specify their associated target groups in this array.<br>Note:<br>You can add up to 10 target groups to the array.<br>Note:<br>If you're using Classic Load Balancers, use the `elbInfoList` array instead of this one. |
| `targetGroupPairInfoList` | list<[TargetGroupPairInfo](shapes-2.md#targetgrouppairinfo)> | no |  | The target group pair information. This is an array of `TargeGroupPairInfo` objects with a maximum size of one. |

### MinimumHealthyHosts

- Kind: structure
- Information about the minimum number of healthy instances.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `type` | [MinimumHealthyHostsType](shapes-2.md#minimumhealthyhoststype) | no |  | The minimum healthy instance type:<br>- `HOST_COUNT`: The minimum number of healthy instances as an absolute value.<br>- `FLEET_PERCENT`: The minimum number of healthy instances as a percentage of the total number of instances in the deployment.<br>In an example of nine instances, if a HOST_COUNT of six is specified, deploy to up to three instances at a time. The deployment is successful if six or more instances are deployed to successfully. Otherwise, the deployment fails. If a FLEET_PERCENT of 40 is specified, deploy to up to five instances at a time. The deployment is successful if four or more instances are deployed to successfully. Otherwise, the deployment fails.<br>Note:<br>In a call to the `GetDeploymentConfig`, CodeDeployDefault.OneAtATime returns a minimum healthy instance type of MOST_CONCURRENCY and a value of 1. This means a deployment to only one instance at a time. (You cannot set the type to MOST_CONCURRENCY, only to HOST_COUNT or FLEET_PERCENT.) In addition, with CodeDeployDefault.OneAtATime, CodeDeploy attempts to ensure that all instances but one are kept in a healthy state during the deployment. Although this allows one instance at a time to be taken offline for a new deployment, it also means that if the deployment to the last instance fails, the overall deployment is still successful.<br>For more information, see [CodeDeploy Instance Health](https://docs.aws.amazon.com/codedeploy/latest/userguide/instances-health.html) in the CodeDeploy User Guide. |
| `value` | integer | no | model default `0` | The minimum healthy instance value. |

### MinimumHealthyHostsPerZone

- Kind: structure
- Information about the minimum number of healthy instances per Availability Zone.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `type` | [MinimumHealthyHostsPerZoneType](shapes-2.md#minimumhealthyhostsperzonetype) | no |  | The `type` associated with the `MinimumHealthyHostsPerZone` option. |
| `value` | integer | no | model default `0` | The `value` associated with the `MinimumHealthyHostsPerZone` option. |

### MinimumHealthyHostsPerZoneType

- Kind: enum

| Value | Description |
|---|---|
| `HOST_COUNT` |  |
| `FLEET_PERCENT` |  |

### MinimumHealthyHostsType

- Kind: enum

| Value | Description |
|---|---|
| `HOST_COUNT` |  |
| `FLEET_PERCENT` |  |

### MultipleIamArnsProvidedException

- Kind: structure (error, client)
- Both an user ARN and an IAM session ARN were included in the request. Use only one ARN type.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `message` | string | no |  | The message that corresponds to the exception thrown by CodeDeploy. |

### OnPremisesTagSet

- Kind: structure
- Information about groups of on-premises instance tags.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `onPremisesTagSetList` | list<list<[TagFilter](shapes-2.md#tagfilter)>> | no |  | A list that contains other lists of on-premises instance tag groups. For an instance to be included in the deployment group, it must be identified by all of the tag groups in the list. |

### OperationNotSupportedException

- Kind: structure (error, client)
- The API used does not support the deployment.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `message` | string | no |  | The message that corresponds to the exception thrown by CodeDeploy. |

### OutdatedInstancesStrategy

- Kind: enum

| Value | Description |
|---|---|
| `UPDATE` |  |
| `IGNORE` |  |

### RawString

- Kind: structure
- Deprecated: RawString and String revision type are deprecated, use AppSpecContent type instead.
- A revision for an Lambda deployment that is a YAML-formatted or JSON-formatted string. For Lambda deployments, the revision is the same as the AppSpec file.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `content` | string | no |  | The YAML-formatted or JSON-formatted revision string. It includes information about which Lambda function to update and optional Lambda functions that validate deployment lifecycle events. |
| `sha256` | string | no |  | The SHA256 hash value of the revision content. |

### RegistrationStatus

- Kind: enum

| Value | Description |
|---|---|
| `Registered` |  |
| `Deregistered` |  |

### RelatedDeployments

- Kind: structure
- Information about deployments related to the specified deployment.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `autoUpdateOutdatedInstancesRootDeploymentId` | string | no |  | The deployment ID of the root deployment that triggered this deployment. |
| `autoUpdateOutdatedInstancesDeploymentIds` | list<string> | no |  | The deployment IDs of 'auto-update outdated instances' deployments triggered by this deployment. |

### ResourceArnRequiredException

- Kind: structure (error, client)
- The ARN of a resource is required, but was not found.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `message` | string | no |  | The message that corresponds to the exception thrown by CodeDeploy. |

### ResourceValidationException

- Kind: structure (error, client)
- The specified resource could not be validated.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `message` | string | no |  | The message that corresponds to the exception thrown by CodeDeploy. |

### RevisionDoesNotExistException

- Kind: structure (error, client)
- The named revision does not exist with the user or Amazon Web Services account.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `message` | string | no |  | The message that corresponds to the exception thrown by CodeDeploy. |

### RevisionInfo

- Kind: structure
- Information about an application revision.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `revisionLocation` | [RevisionLocation](shapes-2.md#revisionlocation) | no |  | Information about the location and type of an application revision. |
| `genericRevisionInfo` | [GenericRevisionInfo](shapes-1.md#genericrevisioninfo) | no |  | Information about an application revision, including usage details and associated deployment groups. |

### RevisionLocation

- Kind: structure
- Information about the location of an application revision.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `revisionType` | [RevisionLocationType](shapes-2.md#revisionlocationtype) | no |  | The type of application revision:<br>- S3: An application revision stored in Amazon S3.<br>- GitHub: An application revision stored in GitHub (EC2/On-premises deployments only).<br>- String: A YAML-formatted or JSON-formatted string (Lambda deployments only).<br>- AppSpecContent: An `AppSpecContent` object that contains the contents of an AppSpec file for an Lambda or Amazon ECS deployment. The content is formatted as JSON or YAML stored as a RawString. |
| `s3Location` | [S3Location](shapes-2.md#s3location) | no |  | Information about the location of a revision stored in Amazon S3. |
| `gitHubLocation` | [GitHubLocation](shapes-1.md#githublocation) | no |  | Information about the location of application artifacts stored in GitHub. |
| `string` | [RawString](shapes-2.md#rawstring) | no |  | Information about the location of an Lambda deployment revision stored as a RawString. |
| `appSpecContent` | [AppSpecContent](shapes-1.md#appspeccontent) | no |  | The content of an AppSpec file for an Lambda or Amazon ECS deployment. The content is formatted as JSON or YAML and stored as a RawString. |

### RevisionLocationType

- Kind: enum

| Value | Description |
|---|---|
| `S3` |  |
| `GitHub` |  |
| `String` |  |
| `AppSpecContent` |  |

### RevisionRequiredException

- Kind: structure (error, client)
- The revision ID was not specified.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `message` | string | no |  | The message that corresponds to the exception thrown by CodeDeploy. |

### RoleRequiredException

- Kind: structure (error, client)
- The role ID was not specified.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `message` | string | no |  | The message that corresponds to the exception thrown by CodeDeploy. |

### RollbackInfo

- Kind: structure
- Information about a deployment rollback.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `rollbackDeploymentId` | string | no |  | The ID of the deployment rollback. |
| `rollbackTriggeringDeploymentId` | string | no |  | The deployment ID of the deployment that was underway and triggered a rollback deployment because it failed or was stopped. |
| `rollbackMessage` | string | no |  | Information that describes the status of a deployment rollback (for example, whether the deployment can't be rolled back, is in progress, failed, or succeeded). |

### S3Location

- Kind: structure
- Information about the location of application artifacts stored in Amazon S3.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `bucket` | string | no |  | The name of the Amazon S3 bucket where the application revision is stored. |
| `key` | string | no |  | The name of the Amazon S3 object that represents the bundled artifacts for the application revision. |
| `bundleType` | [BundleType](shapes-1.md#bundletype) | no |  | The file type of the application revision. Must be one of the following:<br>- `tar`: A tar archive file.<br>- `tgz`: A compressed tar archive file.<br>- `zip`: A zip archive file.<br>- `YAML`: A YAML-formatted file.<br>- `JSON`: A JSON-formatted file. |
| `version` | string | no |  | A specific version of the Amazon S3 object that represents the bundled artifacts for the application revision.<br>If the version is not specified, the system uses the most recent version by default. |
| `eTag` | string | no |  | The ETag of the Amazon S3 object that represents the bundled artifacts for the application revision.<br>If the ETag is not specified as an input parameter, ETag validation of the object is skipped. |

### SortOrder

- Kind: enum

| Value | Description |
|---|---|
| `ascending` |  |
| `descending` |  |

### StopStatus

- Kind: enum

| Value | Description |
|---|---|
| `Pending` |  |
| `Succeeded` |  |

### Tag

- Kind: structure
- Information about a tag.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Key` | string | no |  | The tag's key. |
| `Value` | string | no |  | The tag's value. |

### TagFilter

- Kind: structure
- Information about an on-premises instance tag filter.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Key` | string | no |  | The on-premises instance tag filter key. |
| `Value` | string | no |  | The on-premises instance tag filter value. |
| `Type` | [TagFilterType](shapes-2.md#tagfiltertype) | no |  | The on-premises instance tag filter type:<br>- KEY_ONLY: Key only.<br>- VALUE_ONLY: Value only.<br>- KEY_AND_VALUE: Key and value. |

### TagFilterType

- Kind: enum

| Value | Description |
|---|---|
| `KEY_ONLY` |  |
| `VALUE_ONLY` |  |
| `KEY_AND_VALUE` |  |

### TagLimitExceededException

- Kind: structure (error, client)
- The maximum allowed number of tags was exceeded.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `message` | string | no |  | The message that corresponds to the exception thrown by CodeDeploy. |

### TagRequiredException

- Kind: structure (error, client)
- A tag was not specified.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `message` | string | no |  | The message that corresponds to the exception thrown by CodeDeploy. |

### TagSetListLimitExceededException

- Kind: structure (error, client)
- The number of tag groups included in the tag set list exceeded the maximum allowed limit of 3.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `message` | string | no |  | The message that corresponds to the exception thrown by CodeDeploy. |

### TargetFilterName

- Kind: enum

| Value | Description |
|---|---|
| `TargetStatus` |  |
| `ServerInstanceLabel` |  |

### TargetGroupInfo

- Kind: structure
- Information about a target group in Elastic Load Balancing to use in a deployment. Instances are registered as targets in a target group, and traffic is routed to the target group.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `name` | string | no |  | For blue/green deployments, the name of the target group that instances in the original environment are deregistered from, and instances in the replacement environment are registered with. For in-place deployments, the name of the target group that instances are deregistered from, so they are not serving traffic during a deployment, and then re-registered with after the deployment is complete. |

### TargetGroupPairInfo

- Kind: structure
- Information about two target groups and how traffic is routed during an Amazon ECS deployment. An optional test traffic route can be specified.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `targetGroups` | list<[TargetGroupInfo](shapes-2.md#targetgroupinfo)> | no |  | One pair of target groups. One is associated with the original task set. The second is associated with the task set that serves traffic after the deployment is complete. |
| `prodTrafficRoute` | [TrafficRoute](shapes-2.md#trafficroute) | no |  | The path used by a load balancer to route production traffic when an Amazon ECS deployment is complete. |
| `testTrafficRoute` | [TrafficRoute](shapes-2.md#trafficroute) | no |  | An optional path used by a load balancer to route test traffic after an Amazon ECS deployment. Validation can occur while test traffic is served during a deployment. |

### TargetInstances

- Kind: structure
- Information about the instances to be used in the replacement environment in a blue/green deployment.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `tagFilters` | list<[EC2TagFilter](shapes-1.md#ec2tagfilter)> | no |  | The tag filter key, type, and value used to identify Amazon EC2 instances in a replacement environment for a blue/green deployment. Cannot be used in the same call as `ec2TagSet`. |
| `autoScalingGroups` | list<string> | no |  | The names of one or more Auto Scaling groups to identify a replacement environment for a blue/green deployment. |
| `ec2TagSet` | [EC2TagSet](shapes-1.md#ec2tagset) | no |  | Information about the groups of Amazon EC2 instance tags that an instance must be identified by in order for it to be included in the replacement environment for a blue/green deployment. Cannot be used in the same call as `tagFilters`. |

### TargetLabel

- Kind: enum

| Value | Description |
|---|---|
| `Blue` |  |
| `Green` |  |

### TargetStatus

- Kind: enum

| Value | Description |
|---|---|
| `Pending` |  |
| `InProgress` |  |
| `Succeeded` |  |
| `Failed` |  |
| `Skipped` |  |
| `Unknown` |  |
| `Ready` |  |

### ThrottlingException

- Kind: structure (error, client)
- An API function was called too frequently.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `message` | string | no |  | The message that corresponds to the exception thrown by CodeDeploy. |

### TimeBasedCanary

- Kind: structure
- A configuration that shifts traffic from one version of a Lambda function or Amazon ECS task set to another in two increments. The original and target Lambda function versions or ECS task sets are specified in the deployment's AppSpec file.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `canaryPercentage` | integer | no | model default `0` | The percentage of traffic to shift in the first increment of a `TimeBasedCanary` deployment. |
| `canaryInterval` | integer | no | model default `0` | The number of minutes between the first and second traffic shifts of a `TimeBasedCanary` deployment. |

### TimeBasedLinear

- Kind: structure
- A configuration that shifts traffic from one version of a Lambda function or ECS task set to another in equal increments, with an equal number of minutes between each increment. The original and target Lambda function versions or ECS task sets are specified in the deployment's AppSpec file.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `linearPercentage` | integer | no | model default `0` | The percentage of traffic that is shifted at the start of each increment of a `TimeBasedLinear` deployment. |
| `linearInterval` | integer | no | model default `0` | The number of minutes between each incremental traffic shift of a `TimeBasedLinear` deployment. |

### TimeRange

- Kind: structure
- Information about a time range.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `start` | timestamp | no |  | The start time of the time range.<br>Note:<br>Specify null to leave the start time open-ended. |
| `end` | timestamp | no |  | The end time of the time range.<br>Note:<br>Specify null to leave the end time open-ended. |

### TrafficRoute

- Kind: structure
- Information about a listener. The listener contains the path used to route traffic that is received from the load balancer to a target group.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `listenerArns` | list<string> | no |  | The Amazon Resource Name (ARN) of one listener. The listener identifies the route between a target group and a load balancer. This is an array of strings with a maximum size of one. |

### TrafficRoutingConfig

- Kind: structure
- The configuration that specifies how traffic is shifted from one version of a Lambda function to another version during an Lambda deployment, or from one Amazon ECS task set to another during an Amazon ECS deployment.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `type` | [TrafficRoutingType](shapes-2.md#trafficroutingtype) | no |  | The type of traffic shifting (`TimeBasedCanary` or `TimeBasedLinear`) used by a deployment configuration. |
| `timeBasedCanary` | [TimeBasedCanary](shapes-2.md#timebasedcanary) | no |  | A configuration that shifts traffic from one version of a Lambda function or ECS task set to another in two increments. The original and target Lambda function versions or ECS task sets are specified in the deployment's AppSpec file. |
| `timeBasedLinear` | [TimeBasedLinear](shapes-2.md#timebasedlinear) | no |  | A configuration that shifts traffic from one version of a Lambda function or Amazon ECS task set to another in equal increments, with an equal number of minutes between each increment. The original and target Lambda function versions or Amazon ECS task sets are specified in the deployment's AppSpec file. |

### TrafficRoutingType

- Kind: enum

| Value | Description |
|---|---|
| `TimeBasedCanary` |  |
| `TimeBasedLinear` |  |
| `AllAtOnce` |  |

### TriggerConfig

- Kind: structure
- Information about notification triggers for the deployment group.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `triggerName` | string | no |  | The name of the notification trigger. |
| `triggerTargetArn` | string | no |  | The Amazon Resource Name (ARN) of the Amazon Simple Notification Service topic through which notifications about deployment or instance events are sent. |
| `triggerEvents` | list<[TriggerEventType](shapes-2.md#triggereventtype)> | no |  | The event type or types for which notifications are triggered. |

### TriggerEventType

- Kind: enum

| Value | Description |
|---|---|
| `DeploymentStart` |  |
| `DeploymentSuccess` |  |
| `DeploymentFailure` |  |
| `DeploymentStop` |  |
| `DeploymentRollback` |  |
| `DeploymentReady` |  |
| `InstanceStart` |  |
| `InstanceSuccess` |  |
| `InstanceFailure` |  |
| `InstanceReady` |  |

### TriggerTargetsLimitExceededException

- Kind: structure (error, client)
- The maximum allowed number of triggers was exceeded.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `message` | string | no |  | The message that corresponds to the exception thrown by CodeDeploy. |

### UnsupportedActionForDeploymentTypeException

- Kind: structure (error, client)
- A call was submitted that is not supported for the specified deployment type.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `message` | string | no |  | The message that corresponds to the exception thrown by CodeDeploy. |

### ZonalConfig

- Kind: structure
- Configure the `ZonalConfig` object if you want CodeDeploy to deploy your application to one [Availability Zone](https://docs.aws.amazon.com/AWSEC2/latest/UserGuide/using-regions-availability-zones.html#concepts-availability-zones) at a time, within an Amazon Web Services Region. By deploying to one Availability Zone at a time, you can expose your deployment to a progressively larger audience as confidence in the deployment's performance and viability grows. If you don't configure the `ZonalConfig` object, CodeDeploy deploys your application to a random selection of hosts across a Region.<br>For more information about the zonal configuration feature, see [zonal configuration](https://docs.aws.amazon.com/codedeploy/latest/userguide/deployment-configurations-create.html#zonal-config) in the CodeDeploy User Guide.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `firstZoneMonitorDurationInSeconds` | long | no |  | The period of time, in seconds, that CodeDeploy must wait after completing a deployment to the first Availability Zone. CodeDeploy will wait this amount of time before starting a deployment to the second Availability Zone. You might set this option if you want to allow extra bake time for the first Availability Zone. If you don't specify a value for `firstZoneMonitorDurationInSeconds`, then CodeDeploy uses the `monitorDurationInSeconds` value for the first Availability Zone.<br>For more information about the zonal configuration feature, see [zonal configuration](https://docs.aws.amazon.com/codedeploy/latest/userguide/deployment-configurations-create.html#zonal-config) in the CodeDeploy User Guide. |
| `monitorDurationInSeconds` | long | no |  | The period of time, in seconds, that CodeDeploy must wait after completing a deployment to an Availability Zone. CodeDeploy will wait this amount of time before starting a deployment to the next Availability Zone. Consider adding a monitor duration to give the deployment some time to prove itself (or 'bake') in one Availability Zone before it is released in the next zone. If you don't specify a `monitorDurationInSeconds`, CodeDeploy starts deploying to the next Availability Zone immediately.<br>For more information about the zonal configuration feature, see [zonal configuration](https://docs.aws.amazon.com/codedeploy/latest/userguide/deployment-configurations-create.html#zonal-config) in the CodeDeploy User Guide. |
| `minimumHealthyHostsPerZone` | [MinimumHealthyHostsPerZone](shapes-2.md#minimumhealthyhostsperzone) | no |  | The number or percentage of instances that must remain available per Availability Zone during a deployment. This option works in conjunction with the `MinimumHealthyHosts` option. For more information, see [About the minimum number of healthy hosts per Availability Zone](https://docs.aws.amazon.com/codedeploy/latest/userguide/instances-health.html#minimum-healthy-hosts-az) in the CodeDeploy User Guide.<br>If you don't specify the `minimumHealthyHostsPerZone` option, then CodeDeploy uses a default value of `0` percent.<br>For more information about the zonal configuration feature, see [zonal configuration](https://docs.aws.amazon.com/codedeploy/latest/userguide/deployment-configurations-create.html#zonal-config) in the CodeDeploy User Guide. |

## Notes

- Source: https://github.com/aws/api-models-aws/blob/2db75858fb106a3570a7f936172e785c7b2f12c1/models/codedeploy/service/2014-10-06/codedeploy-2014-10-06.json (api-models-aws commit `2db75858fb106a3570a7f936172e785c7b2f12c1`, 2026-12-23).
- Deprecated: the data type `RawString` is marked deprecated in the Smithy model (`smithy.api#deprecated`, message "RawString and String revision type are deprecated, use AppSpecContent type instead.").

## Related

- [README](README.md)
