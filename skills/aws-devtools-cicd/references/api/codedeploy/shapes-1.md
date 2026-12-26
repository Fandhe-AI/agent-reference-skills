---
source: https://github.com/aws/api-models-aws/blob/2db75858fb106a3570a7f936172e785c7b2f12c1/models/codedeploy/service/2014-10-06/codedeploy-2014-10-06.json
---

# AWS CodeDeploy data types (codedeploy) (part 1/2)

## Signature / Usage

Structures, unions, enums and errors referenced by the operations of `codedeploy`.

Snippet taken from https://github.com/aws/api-models-aws/blob/2db75858fb106a3570a7f936172e785c7b2f12c1/models/codedeploy/service/2014-10-06/codedeploy-2014-10-06.json#L98-L111 (shape `Alarm`, lines 98-111 of the model file, verbatim):

```json
    "com.amazonaws.codedeploy#Alarm": {
      "type": "structure",
      "members": {
        "name": {
          "target": "com.amazonaws.codedeploy#AlarmName",
          "traits": {
            "smithy.api#documentation": "<p>The name of the alarm. Maximum length is 255 characters. Each alarm name can be used\n            only once in a list of alarms.</p>"
          }
        }
      },
      "traits": {
        "smithy.api#documentation": "<p>Information about an alarm.</p>"
      }
    },
```

## Options / Props

### Alarm

- Kind: structure
- Information about an alarm.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `name` | string | no |  | The name of the alarm. Maximum length is 255 characters. Each alarm name can be used only once in a list of alarms. |

### AlarmConfiguration

- Kind: structure
- Information about alarms associated with a deployment or deployment group.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `enabled` | boolean | no | model default `false` | Indicates whether the alarm configuration is enabled. |
| `ignorePollAlarmFailure` | boolean | no | model default `false` | Indicates whether a deployment should continue if information about the current state of alarms cannot be retrieved from Amazon CloudWatch. The default value is false.<br>- `true`: The deployment proceeds even if alarm status information can't be retrieved from Amazon CloudWatch.<br>- `false`: The deployment stops if alarm status information can't be retrieved from Amazon CloudWatch. |
| `alarms` | list<[Alarm](shapes-1.md#alarm)> | no |  | A list of alarms configured for the deployment or deployment group. A maximum of 10 alarms can be added. |

### AlarmsLimitExceededException

- Kind: structure (error, client)
- The maximum number of alarms for a deployment group (10) was exceeded.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `message` | string | no |  | The message that corresponds to the exception thrown by CodeDeploy. |

### AppSpecContent

- Kind: structure
- A revision for an Lambda or Amazon ECS deployment that is a YAML-formatted or JSON-formatted string. For Lambda and Amazon ECS deployments, the revision is the same as the AppSpec file. This method replaces the deprecated `RawString` data type.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `content` | string | no |  | The YAML-formatted or JSON-formatted revision string.<br>For an Lambda deployment, the content includes a Lambda function name, the alias for its original version, and the alias for its replacement version. The deployment shifts traffic from the original version of the Lambda function to the replacement version.<br>For an Amazon ECS deployment, the content includes the task name, information about the load balancer that serves traffic to the container, and more.<br>For both types of deployments, the content can specify Lambda functions that run at specified hooks, such as `BeforeInstall`, during a deployment. |
| `sha256` | string | no |  | The SHA256 hash value of the revision content. |

### ApplicationAlreadyExistsException

- Kind: structure (error, client)
- An application with the specified name with the user or Amazon Web Services account already exists.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `message` | string | no |  | The message that corresponds to the exception thrown by CodeDeploy. |

### ApplicationDoesNotExistException

- Kind: structure (error, client)
- The application does not exist with the user or Amazon Web Services account.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `message` | string | no |  | The message that corresponds to the exception thrown by CodeDeploy. |

### ApplicationInfo

- Kind: structure
- Information about an application.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `applicationId` | string | no |  | The application ID. |
| `applicationName` | string | no | length 1..100; pattern `^[A-Za-z0-9+=,.@_-]*$` | The application name. |
| `createTime` | timestamp | no |  | The time at which the application was created. |
| `linkedToGitHub` | boolean | no | model default `false` | True if the user has authenticated with GitHub for the specified application. Otherwise, false. |
| `gitHubAccountName` | string | no |  | The name for a connection to a GitHub account. |
| `computePlatform` | [ComputePlatform](shapes-1.md#computeplatform) | no |  | The destination platform type for deployment of the application (`Lambda` or `Server`). |

### ApplicationLimitExceededException

- Kind: structure (error, client)
- More applications were attempted to be created than are allowed.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `message` | string | no |  | The message that corresponds to the exception thrown by CodeDeploy. |

### ApplicationNameRequiredException

- Kind: structure (error, client)
- The minimum number of required application names was not specified.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `message` | string | no |  | The message that corresponds to the exception thrown by CodeDeploy. |

### ApplicationRevisionSortBy

- Kind: enum

| Value | Description |
|---|---|
| `registerTime` |  |
| `firstUsedTime` |  |
| `lastUsedTime` |  |

### ArnNotSupportedException

- Kind: structure (error, client)
- The specified ARN is not supported. For example, it might be an ARN for a resource that is not expected.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `message` | string | no |  | The message that corresponds to the exception thrown by CodeDeploy. |

### AutoRollbackConfiguration

- Kind: structure
- Information about a configuration for automatically rolling back to a previous version of an application revision when a deployment is not completed successfully.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `enabled` | boolean | no | model default `false` | Indicates whether a defined automatic rollback configuration is currently enabled. |
| `events` | list<[AutoRollbackEvent](shapes-1.md#autorollbackevent)> | no |  | The event type or types that trigger a rollback. |

### AutoRollbackEvent

- Kind: enum

| Value | Description |
|---|---|
| `DEPLOYMENT_FAILURE` |  |
| `DEPLOYMENT_STOP_ON_ALARM` |  |
| `DEPLOYMENT_STOP_ON_REQUEST` |  |

### AutoScalingGroup

- Kind: structure
- Information about an Auto Scaling group.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `name` | string | no |  | The Auto Scaling group name. |
| `hook` | string | no |  | The name of the launch hook that CodeDeploy installed into the Auto Scaling group.<br>For more information about the launch hook, see [How Amazon EC2 Auto Scaling works with CodeDeploy](https://docs.aws.amazon.com/codedeploy/latest/userguide/integrations-aws-auto-scaling.html#integrations-aws-auto-scaling-behaviors) in the CodeDeploy User Guide. |
| `terminationHook` | string | no |  | The name of the termination hook that CodeDeploy installed into the Auto Scaling group.<br>For more information about the termination hook, see [Enabling termination deployments during Auto Scaling scale-in events](https://docs.aws.amazon.com/codedeploy/latest/userguide/integrations-aws-auto-scaling.html#integrations-aws-auto-scaling-behaviors-hook-enable) in the CodeDeploy User Guide. |

### AutoScalingGroupProcess

- Kind: enum
- An Amazon EC2 Auto Scaling process that CodeDeploy can suspend during an in-place deployment. Valid values are `Terminate`, `AZRebalance`, `InstanceRefresh`, and `ScheduledActions`.

| Value | Description |
|---|---|
| `Terminate` |  |
| `AZRebalance` |  |
| `InstanceRefresh` |  |
| `ScheduledActions` |  |

### BatchLimitExceededException

- Kind: structure (error, client)
- The maximum number of names or IDs allowed for this request (100) was exceeded.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `message` | string | no |  | The message that corresponds to the exception thrown by CodeDeploy. |

### BlueGreenDeploymentConfiguration

- Kind: structure
- Information about blue/green deployment options for a deployment group.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `terminateBlueInstancesOnDeploymentSuccess` | [BlueInstanceTerminationOption](shapes-1.md#blueinstanceterminationoption) | no |  | Information about whether to terminate instances in the original fleet during a blue/green deployment. |
| `deploymentReadyOption` | [DeploymentReadyOption](shapes-1.md#deploymentreadyoption) | no |  | Information about the action to take when newly provisioned instances are ready to receive traffic in a blue/green deployment. |
| `greenFleetProvisioningOption` | [GreenFleetProvisioningOption](shapes-1.md#greenfleetprovisioningoption) | no |  | Information about how instances are provisioned for a replacement environment in a blue/green deployment. |

### BlueInstanceTerminationOption

- Kind: structure
- Information about whether instances in the original environment are terminated when a blue/green deployment is successful. `BlueInstanceTerminationOption` does not apply to Lambda deployments.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `action` | [InstanceAction](shapes-1.md#instanceaction) | no |  | The action to take on instances in the original environment after a successful blue/green deployment.<br>- `TERMINATE`: Instances are terminated after a specified wait time.<br>- `KEEP_ALIVE`: Instances are left running after they are deregistered from the load balancer and removed from the deployment group. |
| `terminationWaitTimeInMinutes` | integer | no | model default `0` | For an Amazon EC2 deployment, the number of minutes to wait after a successful blue/green deployment before terminating instances from the original environment.<br>For an Amazon ECS deployment, the number of minutes before deleting the original (blue) task set. During an Amazon ECS deployment, CodeDeploy shifts traffic from the original (blue) task set to a replacement (green) task set.<br>The maximum setting is 2880 minutes (2 days). |

### BucketNameFilterRequiredException

- Kind: structure (error, client)
- A bucket name is required, but was not provided.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `message` | string | no |  | The message that corresponds to the exception thrown by CodeDeploy. |

### BundleType

- Kind: enum

| Value | Description |
|---|---|
| `tar` |  |
| `tgz` |  |
| `zip` |  |
| `YAML` |  |
| `JSON` |  |

### ComputePlatform

- Kind: enum

| Value | Description |
|---|---|
| `Server` |  |
| `Lambda` |  |
| `ECS` |  |

### DeploymentAlreadyCompletedException

- Kind: structure (error, client)
- The deployment is already complete.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `message` | string | no |  | The message that corresponds to the exception thrown by CodeDeploy. |

### DeploymentConfigAlreadyExistsException

- Kind: structure (error, client)
- A deployment configuration with the specified name with the user or Amazon Web Services account already exists.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `message` | string | no |  | The message that corresponds to the exception thrown by CodeDeploy. |

### DeploymentConfigDoesNotExistException

- Kind: structure (error, client)
- The deployment configuration does not exist with the user or Amazon Web Services account.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `message` | string | no |  | The message that corresponds to the exception thrown by CodeDeploy. |

### DeploymentConfigInUseException

- Kind: structure (error, client)
- The deployment configuration is still in use.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `message` | string | no |  | The message that corresponds to the exception thrown by CodeDeploy. |

### DeploymentConfigLimitExceededException

- Kind: structure (error, client)
- The deployment configurations limit was exceeded.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `message` | string | no |  | The message that corresponds to the exception thrown by CodeDeploy. |

### DeploymentConfigNameRequiredException

- Kind: structure (error, client)
- The deployment configuration name was not specified.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `message` | string | no |  | The message that corresponds to the exception thrown by CodeDeploy. |

### DeploymentCreator

- Kind: enum

| Value | Description |
|---|---|
| `user` |  |
| `autoscaling` |  |
| `codeDeployRollback` |  |
| `CodeDeploy` |  |
| `CodeDeployAutoUpdate` |  |
| `CloudFormation` |  |
| `CloudFormationRollback` |  |
| `autoscalingTermination` |  |

### DeploymentDoesNotExistException

- Kind: structure (error, client)
- The deployment with the user or Amazon Web Services account does not exist.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `message` | string | no |  | The message that corresponds to the exception thrown by CodeDeploy. |

### DeploymentGroupAlreadyExistsException

- Kind: structure (error, client)
- A deployment group with the specified name with the user or Amazon Web Services account already exists.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `message` | string | no |  | The message that corresponds to the exception thrown by CodeDeploy. |

### DeploymentGroupDoesNotExistException

- Kind: structure (error, client)
- The named deployment group with the user or Amazon Web Services account does not exist.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `message` | string | no |  | The message that corresponds to the exception thrown by CodeDeploy. |

### DeploymentGroupLimitExceededException

- Kind: structure (error, client)
- The deployment groups limit was exceeded.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `message` | string | no |  | The message that corresponds to the exception thrown by CodeDeploy. |

### DeploymentGroupNameRequiredException

- Kind: structure (error, client)
- The deployment group name was not specified.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `message` | string | no |  | The message that corresponds to the exception thrown by CodeDeploy. |

### DeploymentIdRequiredException

- Kind: structure (error, client)
- At least one deployment ID must be specified.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `message` | string | no |  | The message that corresponds to the exception thrown by CodeDeploy. |

### DeploymentIsNotInReadyStateException

- Kind: structure (error, client)
- The deployment does not have a status of Ready and can't continue yet.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `message` | string | no |  | The message that corresponds to the exception thrown by CodeDeploy. |

### DeploymentLimitExceededException

- Kind: structure (error, client)
- The number of allowed deployments was exceeded.<br>On a deployment group that uses deployment queuing, only one deployment that you create can wait at a time. Rollbacks and updates of outdated instances wait separately and start first. A new deployment is rejected with this exception if another deployment is already waiting, unless its `priority` is `EXPEDITED`. The error message names the waiting deployment.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `message` | string | no |  | The message that corresponds to the exception thrown by CodeDeploy. |

### DeploymentMode

- Kind: enum

| Value | Description |
|---|---|
| `STANDARD` |  |
| `RESTART` |  |

### DeploymentNotStartedException

- Kind: structure (error, client)
- The specified deployment has not started.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `message` | string | no |  | The message that corresponds to the exception thrown by CodeDeploy. |

### DeploymentOption

- Kind: enum

| Value | Description |
|---|---|
| `WITH_TRAFFIC_CONTROL` |  |
| `WITHOUT_TRAFFIC_CONTROL` |  |

### DeploymentOverview

- Kind: structure
- Information about the deployment status of the instances in the deployment.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Pending` | long | no | model default `0` | The number of instances in the deployment in a pending state. |
| `InProgress` | long | no | model default `0` | The number of instances in which the deployment is in progress. |
| `Succeeded` | long | no | model default `0` | The number of instances in the deployment to which revisions have been successfully deployed. |
| `Failed` | long | no | model default `0` | The number of instances in the deployment in a failed state. |
| `Skipped` | long | no | model default `0` | The number of instances in the deployment in a skipped state. |
| `Ready` | long | no | model default `0` | The number of instances in a replacement environment ready to receive traffic in a blue/green deployment. |

### DeploymentReadyAction

- Kind: enum

| Value | Description |
|---|---|
| `CONTINUE_DEPLOYMENT` |  |
| `STOP_DEPLOYMENT` |  |

### DeploymentReadyOption

- Kind: structure
- Information about how traffic is rerouted to instances in a replacement environment in a blue/green deployment.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `actionOnTimeout` | [DeploymentReadyAction](shapes-1.md#deploymentreadyaction) | no |  | Information about when to reroute traffic from an original environment to a replacement environment in a blue/green deployment.<br>- CONTINUE_DEPLOYMENT: Register new instances with the load balancer immediately after the new application revision is installed on the instances in the replacement environment.<br>- STOP_DEPLOYMENT: Do not register new instances with a load balancer unless traffic rerouting is started using ContinueDeployment. If traffic rerouting is not started before the end of the specified wait period, the deployment status is changed to Stopped. |
| `waitTimeInMinutes` | integer | no | model default `0` | The number of minutes to wait before the status of a blue/green deployment is changed to Stopped if rerouting is not started manually. Applies only to the `STOP_DEPLOYMENT` option for `actionOnTimeout`. |

### DeploymentStatus

- Kind: enum

| Value | Description |
|---|---|
| `Created` |  |
| `Queued` |  |
| `InProgress` |  |
| `Baking` |  |
| `Succeeded` |  |
| `Failed` |  |
| `Stopped` |  |
| `Ready` |  |

### DeploymentStyle

- Kind: structure
- Information about the type of deployment, either in-place or blue/green, you want to run and whether to route deployment traffic behind a load balancer.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `deploymentType` | [DeploymentType](shapes-1.md#deploymenttype) | no |  | Indicates whether to run an in-place deployment or a blue/green deployment. |
| `deploymentOption` | [DeploymentOption](shapes-1.md#deploymentoption) | no |  | Indicates whether to route deployment traffic behind a load balancer. |

### DeploymentTargetDoesNotExistException

- Kind: structure (error, client)
- The provided target ID does not belong to the attempted deployment.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `message` | string | no |  | The message that corresponds to the exception thrown by CodeDeploy. |

### DeploymentTargetIdRequiredException

- Kind: structure (error, client)
- A deployment target ID was not provided.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `message` | string | no |  | The message that corresponds to the exception thrown by CodeDeploy. |

### DeploymentTargetListSizeExceededException

- Kind: structure (error, client)
- The maximum number of targets that can be associated with an Amazon ECS or Lambda deployment was exceeded. The target list of both types of deployments must have exactly one item. This exception does not apply to EC2/On-premises deployments.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `message` | string | no |  | The message that corresponds to the exception thrown by CodeDeploy. |

### DeploymentTargetType

- Kind: enum

| Value | Description |
|---|---|
| `InstanceTarget` |  |
| `LambdaTarget` |  |
| `ECSTarget` |  |
| `CloudFormationTarget` |  |

### DeploymentType

- Kind: enum

| Value | Description |
|---|---|
| `IN_PLACE` |  |
| `BLUE_GREEN` |  |

### DeploymentWaitType

- Kind: enum

| Value | Description |
|---|---|
| `READY_WAIT` |  |
| `TERMINATION_WAIT` |  |

### DescriptionTooLongException

- Kind: structure (error, client)
- The description is too long.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `message` | string | no |  | The message that corresponds to the exception thrown by CodeDeploy. |

### Diagnostics

- Kind: structure
- Diagnostic information about executable scripts that are part of a deployment.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `errorCode` | [LifecycleErrorCode](shapes-1.md#lifecycleerrorcode) | no |  | The associated error code:<br>- Success: The specified script ran.<br>- ScriptMissing: The specified script was not found in the specified location.<br>- ScriptNotExecutable: The specified script is not a recognized executable file type.<br>- ScriptTimedOut: The specified script did not finish running in the specified time period.<br>- ScriptFailed: The specified script failed to run as expected.<br>- UnknownError: The specified script did not run for an unknown reason. |
| `scriptName` | string | no |  | The name of the script. |
| `message` | string | no |  | The message associated with the error. |
| `logTail` | string | no |  | The last portion of the diagnostic log.<br>If available, CodeDeploy returns up to the last 4 KB of the diagnostic log. |

### EC2DeploymentOptions

- Kind: structure
- Options that control how CodeDeploy manages Amazon EC2 Auto Scaling groups during a deployment.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `autoScalingGroupProcessesToSuspend` | list<[AutoScalingGroupProcess](shapes-1.md#autoscalinggroupprocess)> | no | length 0..4 | The Amazon EC2 Auto Scaling processes to suspend during the deployment. CodeDeploy suspends these processes before it deploys to instances in an Auto Scaling group, and resumes them when the deployment succeeds, fails, or is stopped. Valid values are `Terminate`, `AZRebalance`, `InstanceRefresh`, and `ScheduledActions`.<br>This parameter applies only to in-place deployments on the EC2/On-premises compute platform. If the list is empty, or if the deployment does not target instances in an Auto Scaling group, no processes are suspended.<br>The service role for the deployment group must have permission to call `autoscaling:SuspendProcesses` and `autoscaling:ResumeProcesses` on the target Auto Scaling groups. If the processes cannot be suspended, the deployment fails before any instance is updated.<br>If you suspend `ScheduledActions`, scheduled actions with a start time during the deployment are skipped and do not run after the process resumes.<br>Note:<br>If CodeDeploy cannot resume the processes, the deployment fails and the processes stay suspended until you resume them with the Auto Scaling `ResumeProcesses` action. While `Terminate` is suspended, Auto Scaling does not replace unhealthy instances. If you suspend `Terminate`, configure a trigger that notifies you when a deployment fails. |

### EC2TagFilter

- Kind: structure
- Information about an EC2 tag filter.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Key` | string | no |  | The tag filter key. |
| `Value` | string | no |  | The tag filter value. |
| `Type` | [EC2TagFilterType](shapes-1.md#ec2tagfiltertype) | no |  | The tag filter type:<br>- `KEY_ONLY`: Key only.<br>- `VALUE_ONLY`: Value only.<br>- `KEY_AND_VALUE`: Key and value. |

### EC2TagFilterType

- Kind: enum

| Value | Description |
|---|---|
| `KEY_ONLY` |  |
| `VALUE_ONLY` |  |
| `KEY_AND_VALUE` |  |

### EC2TagSet

- Kind: structure
- Information about groups of Amazon EC2 instance tags.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `ec2TagSetList` | list<list<[EC2TagFilter](shapes-1.md#ec2tagfilter)>> | no |  | A list that contains other lists of Amazon EC2 instance tag groups. For an instance to be included in the deployment group, it must be identified by all of the tag groups in the list. |

### ECSService

- Kind: structure
- Contains the service and cluster names used to identify an Amazon ECS deployment's target.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `serviceName` | string | no |  | The name of the target Amazon ECS service. |
| `clusterName` | string | no |  | The name of the cluster that the Amazon ECS service is associated with. |

### ECSServiceMappingLimitExceededException

- Kind: structure (error, client)
- The Amazon ECS service is associated with more than one deployment groups. An Amazon ECS service can be associated with only one deployment group.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `message` | string | no |  | The message that corresponds to the exception thrown by CodeDeploy. |

### ELBInfo

- Kind: structure
- Information about a Classic Load Balancer in Elastic Load Balancing to use in a deployment. Instances are registered directly with a load balancer, and traffic is routed to the load balancer.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `name` | string | no |  | For blue/green deployments, the name of the Classic Load Balancer that is used to route traffic from original instances to replacement instances in a blue/green deployment. For in-place deployments, the name of the Classic Load Balancer that instances are deregistered from so they are not serving traffic during a deployment, and then re-registered with after the deployment is complete. |

### ErrorCode

- Kind: enum

| Value | Description |
|---|---|
| `AGENT_ISSUE` |  |
| `ALARM_ACTIVE` |  |
| `APPLICATION_MISSING` |  |
| `AUTOSCALING_VALIDATION_ERROR` |  |
| `AUTO_SCALING_CONFIGURATION` |  |
| `AUTO_SCALING_IAM_ROLE_PERMISSIONS` |  |
| `CODEDEPLOY_RESOURCE_CANNOT_BE_FOUND` |  |
| `CUSTOMER_APPLICATION_UNHEALTHY` |  |
| `DEPLOYMENT_GROUP_MISSING` |  |
| `ECS_UPDATE_ERROR` |  |
| `ELASTIC_LOAD_BALANCING_INVALID` |  |
| `ELB_INVALID_INSTANCE` |  |
| `HEALTH_CONSTRAINTS` |  |
| `HEALTH_CONSTRAINTS_INVALID` |  |
| `HOOK_EXECUTION_FAILURE` |  |
| `IAM_ROLE_MISSING` |  |
| `IAM_ROLE_PERMISSIONS` |  |
| `INTERNAL_ERROR` |  |
| `INVALID_ECS_SERVICE` |  |
| `INVALID_LAMBDA_CONFIGURATION` |  |
| `INVALID_LAMBDA_FUNCTION` |  |
| `INVALID_REVISION` |  |
| `MANUAL_STOP` |  |
| `MISSING_BLUE_GREEN_DEPLOYMENT_CONFIGURATION` |  |
| `MISSING_ELB_INFORMATION` |  |
| `MISSING_GITHUB_TOKEN` |  |
| `NO_EC2_SUBSCRIPTION` |  |
| `NO_INSTANCES` |  |
| `OVER_MAX_INSTANCES` |  |
| `RESOURCE_LIMIT_EXCEEDED` |  |
| `REVISION_MISSING` |  |
| `THROTTLED` |  |
| `TIMEOUT` |  |
| `CLOUDFORMATION_STACK_FAILURE` |  |
| `DEPLOYMENT_PREEMPTED` |  |

### ErrorInformation

- Kind: structure
- Information about a deployment error.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `code` | [ErrorCode](shapes-1.md#errorcode) | no |  | For more information, see [Error Codes for CodeDeploy](https://docs.aws.amazon.com/codedeploy/latest/userguide/error-codes.html) in the [CodeDeploy User Guide](https://docs.aws.amazon.com/codedeploy/latest/userguide).<br>The error code:<br>- APPLICATION_MISSING: The application was missing. This error code is most likely raised if the application is deleted after the deployment is created, but before it is started.<br>- DEPLOYMENT_GROUP_MISSING: The deployment group was missing. This error code is most likely raised if the deployment group is deleted after the deployment is created, but before it is started.<br>- DEPLOYMENT_PREEMPTED: An expedited deployment replaced this deployment while it was waiting to start. The deployment ends with status `Stopped`. It didn't change any targets, so no rollback is needed.<br>- HEALTH_CONSTRAINTS: The deployment failed on too many instances to be successfully deployed within the instance health constraints specified.<br>- HEALTH_CONSTRAINTS_INVALID: The revision cannot be successfully deployed within the instance health constraints specified.<br>- IAM_ROLE_MISSING: The service role cannot be accessed.<br>- IAM_ROLE_PERMISSIONS: The service role does not have the correct permissions.<br>- INTERNAL_ERROR: There was an internal error.<br>- NO_EC2_SUBSCRIPTION: The calling account is not subscribed to Amazon EC2.<br>- NO_INSTANCES: No instances were specified, or no instances can be found.<br>- OVER_MAX_INSTANCES: The maximum number of instances was exceeded.<br>- THROTTLED: The operation was throttled because the calling account exceeded the throttling limits of one or more Amazon Web Services services.<br>- TIMEOUT: The deployment has timed out.<br>- REVISION_MISSING: The revision ID was missing. This error code is most likely raised if the revision is deleted after the deployment is created, but before it is started. |
| `message` | string | no |  | An accompanying error message. |

### FileExistsBehavior

- Kind: enum

| Value | Description |
|---|---|
| `DISALLOW` |  |
| `OVERWRITE` |  |
| `RETAIN` |  |

### GenericRevisionInfo

- Kind: structure
- Information about an application revision.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `description` | string | no |  | A comment about the revision. |
| `deploymentGroups` | list<string> | no |  | The deployment groups for which this is the current target revision. |
| `firstUsedTime` | timestamp | no |  | When the revision was first used by CodeDeploy. |
| `lastUsedTime` | timestamp | no |  | When the revision was last used by CodeDeploy. |
| `registerTime` | timestamp | no |  | When the revision was registered with CodeDeploy. |

### GitHubAccountTokenDoesNotExistException

- Kind: structure (error, client)
- No GitHub account connection exists with the named specified in the call.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `message` | string | no |  | The message that corresponds to the exception thrown by CodeDeploy. |

### GitHubAccountTokenNameRequiredException

- Kind: structure (error, client)
- The call is missing a required GitHub account connection name.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `message` | string | no |  | The message that corresponds to the exception thrown by CodeDeploy. |

### GitHubLocation

- Kind: structure
- Information about the location of application artifacts stored in GitHub.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `repository` | string | no |  | The GitHub account and repository pair that stores a reference to the commit that represents the bundled artifacts for the application revision.<br>Specified as account/repository. |
| `commitId` | string | no |  | The SHA1 commit ID of the GitHub commit that represents the bundled artifacts for the application revision. |

### GreenFleetProvisioningAction

- Kind: enum

| Value | Description |
|---|---|
| `DISCOVER_EXISTING` |  |
| `COPY_AUTO_SCALING_GROUP` |  |

### GreenFleetProvisioningOption

- Kind: structure
- Information about the instances that belong to the replacement environment in a blue/green deployment.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `action` | [GreenFleetProvisioningAction](shapes-1.md#greenfleetprovisioningaction) | no |  | The method used to add instances to a replacement environment.<br>- `DISCOVER_EXISTING`: Use instances that already exist or will be created manually.<br>- `COPY_AUTO_SCALING_GROUP`: Use settings from a specified Auto Scaling group to define and create instances in a new Auto Scaling group. |

### IamArnRequiredException

- Kind: structure (error, client)
- No IAM ARN was included in the request. You must use an IAM session ARN or user ARN in the request.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `message` | string | no |  | The message that corresponds to the exception thrown by CodeDeploy. |

### IamSessionArnAlreadyRegisteredException

- Kind: structure (error, client)
- The request included an IAM session ARN that has already been used to register a different instance.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `message` | string | no |  | The message that corresponds to the exception thrown by CodeDeploy. |

### IamUserArnAlreadyRegisteredException

- Kind: structure (error, client)
- The specified user ARN is already registered with an on-premises instance.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `message` | string | no |  | The message that corresponds to the exception thrown by CodeDeploy. |

### IamUserArnRequiredException

- Kind: structure (error, client)
- An user ARN was not specified.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `message` | string | no |  | The message that corresponds to the exception thrown by CodeDeploy. |

### InstanceAction

- Kind: enum

| Value | Description |
|---|---|
| `TERMINATE` |  |
| `KEEP_ALIVE` |  |

### InstanceDoesNotExistException

- Kind: structure (error, client)
- Deprecated: This exception is deprecated, use DeploymentTargetDoesNotExistException instead.
- The specified instance does not exist in the deployment group.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `message` | string | no |  | The message that corresponds to the exception thrown by CodeDeploy. |

### InstanceIdRequiredException

- Kind: structure (error, client)
- Deprecated: This exception is deprecated, use DeploymentTargetIdRequiredException instead.
- The instance ID was not specified.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `message` | string | no |  | The message that corresponds to the exception thrown by CodeDeploy. |

### InstanceLimitExceededException

- Kind: structure (error, client)
- The maximum number of allowed on-premises instances in a single call was exceeded.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `message` | string | no |  | The message that corresponds to the exception thrown by CodeDeploy. |

### InstanceNameAlreadyRegisteredException

- Kind: structure (error, client)
- The specified on-premises instance name is already registered.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `message` | string | no |  | The message that corresponds to the exception thrown by CodeDeploy. |

### InstanceNameRequiredException

- Kind: structure (error, client)
- An on-premises instance name was not specified.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `message` | string | no |  | The message that corresponds to the exception thrown by CodeDeploy. |

### InstanceNotRegisteredException

- Kind: structure (error, client)
- The specified on-premises instance is not registered.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `message` | string | no |  | The message that corresponds to the exception thrown by CodeDeploy. |

### InstanceStatus

- Kind: enum
- Deprecated: InstanceStatus is deprecated, use TargetStatus instead.

| Value | Description |
|---|---|
| `Pending` |  |
| `InProgress` |  |
| `Succeeded` |  |
| `Failed` |  |
| `Skipped` |  |
| `Unknown` |  |
| `Ready` |  |

### InstanceSummary

- Kind: structure
- Deprecated: InstanceSummary is deprecated, use DeploymentTarget instead.
- Information about an instance in a deployment.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `deploymentId` | string | no |  | The unique ID of a deployment. |
| `instanceId` | string | no |  | The instance ID. |
| `status` | [InstanceStatus](shapes-1.md#instancestatus) | no |  | The deployment status for this instance:<br>- `Pending`: The deployment is pending for this instance.<br>- `In Progress`: The deployment is in progress for this instance.<br>- `Succeeded`: The deployment has succeeded for this instance.<br>- `Failed`: The deployment has failed for this instance.<br>- `Skipped`: The deployment has been skipped for this instance.<br>- `Unknown`: The deployment status is unknown for this instance. |
| `lastUpdatedAt` | timestamp | no |  | A timestamp that indicates when the instance information was last updated. |
| `lifecycleEvents` | list<[LifecycleEvent](shapes-1.md#lifecycleevent)> | no |  | A list of lifecycle events for this instance. |
| `instanceType` | [InstanceType](shapes-1.md#instancetype) | no |  | Information about which environment an instance belongs to in a blue/green deployment.<br>- BLUE: The instance is part of the original environment.<br>- GREEN: The instance is part of the replacement environment. |

### InstanceType

- Kind: enum

| Value | Description |
|---|---|
| `Blue` |  |
| `Green` |  |

### InvalidAlarmConfigException

- Kind: structure (error, client)
- The format of the alarm configuration is invalid. Possible causes include:<br>- The alarm list is null.<br>- The alarm object is null.<br>- The alarm name is empty or null or exceeds the limit of 255 characters.<br>- Two alarms with the same name have been specified.<br>- The alarm configuration is enabled, but the alarm list is empty.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `message` | string | no |  | The message that corresponds to the exception thrown by CodeDeploy. |

### InvalidApplicationNameException

- Kind: structure (error, client)
- The application name was specified in an invalid format.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `message` | string | no |  | The message that corresponds to the exception thrown by CodeDeploy. |

### InvalidArnException

- Kind: structure (error, client)
- The specified ARN is not in a valid format.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `message` | string | no |  | The message that corresponds to the exception thrown by CodeDeploy. |

### InvalidAutoRollbackConfigException

- Kind: structure (error, client)
- The automatic rollback configuration was specified in an invalid format. For example, automatic rollback is enabled, but an invalid triggering event type or no event types were listed.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `message` | string | no |  | The message that corresponds to the exception thrown by CodeDeploy. |

### InvalidAutoScalingGroupException

- Kind: structure (error, client)
- The Auto Scaling group was specified in an invalid format or does not exist.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `message` | string | no |  | The message that corresponds to the exception thrown by CodeDeploy. |

### InvalidAutoScalingGroupProcessToSuspendException

- Kind: structure (error, client)
- The `autoScalingGroupProcessesToSuspend` list in `ec2DeploymentOptions` contains a process that is not valid. Valid values are `Terminate`, `AZRebalance`, `InstanceRefresh`, and `ScheduledActions`. Process names are case sensitive.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `message` | string | no |  | The message that corresponds to the exception thrown by CodeDeploy. |

### InvalidBlueGreenDeploymentConfigurationException

- Kind: structure (error, client)
- The configuration for the blue/green deployment group was provided in an invalid format. For information about deployment configuration format, see CreateDeploymentConfig.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `message` | string | no |  | The message that corresponds to the exception thrown by CodeDeploy. |

### InvalidBucketNameFilterException

- Kind: structure (error, client)
- The bucket name either doesn't exist or was specified in an invalid format.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `message` | string | no |  | The message that corresponds to the exception thrown by CodeDeploy. |

### InvalidComputePlatformException

- Kind: structure (error, client)
- The computePlatform is invalid. The computePlatform should be `Lambda`, `Server`, or `ECS`.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `message` | string | no |  | The message that corresponds to the exception thrown by CodeDeploy. |

### InvalidDeployedStateFilterException

- Kind: structure (error, client)
- The deployed state filter was specified in an invalid format.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `message` | string | no |  | The message that corresponds to the exception thrown by CodeDeploy. |

### InvalidDeploymentConfigNameException

- Kind: structure (error, client)
- The deployment configuration name was specified in an invalid format.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `message` | string | no |  | The message that corresponds to the exception thrown by CodeDeploy. |

### InvalidDeploymentGroupNameException

- Kind: structure (error, client)
- The deployment group name was specified in an invalid format.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `message` | string | no |  | The message that corresponds to the exception thrown by CodeDeploy. |

### InvalidDeploymentIdException

- Kind: structure (error, client)
- At least one of the deployment IDs was specified in an invalid format.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `message` | string | no |  | The message that corresponds to the exception thrown by CodeDeploy. |

### InvalidDeploymentInstanceTypeException

- Kind: structure (error, client)
- An instance type was specified for an in-place deployment. Instance types are supported for blue/green deployments only.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `message` | string | no |  | The message that corresponds to the exception thrown by CodeDeploy. |

### InvalidDeploymentStatusException

- Kind: structure (error, client)
- The specified deployment status doesn't exist or cannot be determined.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `message` | string | no |  | The message that corresponds to the exception thrown by CodeDeploy. |

### InvalidDeploymentStyleException

- Kind: structure (error, client)
- An invalid deployment style was specified. Valid deployment types include "IN_PLACE" and "BLUE_GREEN." Valid deployment options include "WITH_TRAFFIC_CONTROL" and "WITHOUT_TRAFFIC_CONTROL."

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `message` | string | no |  | The message that corresponds to the exception thrown by CodeDeploy. |

### InvalidDeploymentTargetIdException

- Kind: structure (error, client)
- The target ID provided was not valid.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `message` | string | no |  | The message that corresponds to the exception thrown by CodeDeploy. |

### InvalidDeploymentWaitTypeException

- Kind: structure (error, client)
- The wait type is invalid.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `message` | string | no |  | The message that corresponds to the exception thrown by CodeDeploy. |

### InvalidEC2TagCombinationException

- Kind: structure (error, client)
- A call was submitted that specified both Ec2TagFilters and Ec2TagSet, but only one of these data types can be used in a single call.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `message` | string | no |  | The message that corresponds to the exception thrown by CodeDeploy. |

### InvalidEC2TagException

- Kind: structure (error, client)
- The tag was specified in an invalid format.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `message` | string | no |  | The message that corresponds to the exception thrown by CodeDeploy. |

### InvalidECSServiceException

- Kind: structure (error, client)
- The Amazon ECS service identifier is not valid.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `message` | string | no |  | The message that corresponds to the exception thrown by CodeDeploy. |

### InvalidExternalIdException

- Kind: structure (error, client)
- The external ID was specified in an invalid format.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `message` | string | no |  | The message that corresponds to the exception thrown by CodeDeploy. |

### InvalidFileExistsBehaviorException

- Kind: structure (error, client)
- An invalid fileExistsBehavior option was specified to determine how CodeDeploy handles files or directories that already exist in a deployment target location, but weren't part of the previous successful deployment. Valid values include "DISALLOW," "OVERWRITE," and "RETAIN."

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `message` | string | no |  | The message that corresponds to the exception thrown by CodeDeploy. |

### InvalidGitHubAccountTokenException

- Kind: structure (error, client)
- The GitHub token is not valid.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `message` | string | no |  | The message that corresponds to the exception thrown by CodeDeploy. |

### InvalidGitHubAccountTokenNameException

- Kind: structure (error, client)
- The format of the specified GitHub account connection name is invalid.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `message` | string | no |  | The message that corresponds to the exception thrown by CodeDeploy. |

### InvalidIamSessionArnException

- Kind: structure (error, client)
- The IAM session ARN was specified in an invalid format.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `message` | string | no |  | The message that corresponds to the exception thrown by CodeDeploy. |

### InvalidIamUserArnException

- Kind: structure (error, client)
- The user ARN was specified in an invalid format.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `message` | string | no |  | The message that corresponds to the exception thrown by CodeDeploy. |

### InvalidIgnoreApplicationStopFailuresValueException

- Kind: structure (error, client)
- The IgnoreApplicationStopFailures value is invalid. For Lambda deployments, `false` is expected. For EC2/On-premises deployments, `true` or `false` is expected.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `message` | string | no |  | The message that corresponds to the exception thrown by CodeDeploy. |

### InvalidInputException

- Kind: structure (error, client)
- The input was specified in an invalid format.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `message` | string | no |  | The message that corresponds to the exception thrown by CodeDeploy. |

### InvalidInstanceNameException

- Kind: structure (error, client)
- The on-premises instance name was specified in an invalid format.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `message` | string | no |  | The message that corresponds to the exception thrown by CodeDeploy. |

### InvalidInstanceStatusException

- Kind: structure (error, client)
- The specified instance status does not exist.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `message` | string | no |  | The message that corresponds to the exception thrown by CodeDeploy. |

### InvalidInstanceTypeException

- Kind: structure (error, client)
- An invalid instance type was specified for instances in a blue/green deployment. Valid values include "Blue" for an original environment and "Green" for a replacement environment.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `message` | string | no |  | The message that corresponds to the exception thrown by CodeDeploy. |

### InvalidKeyPrefixFilterException

- Kind: structure (error, client)
- The specified key prefix filter was specified in an invalid format.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `message` | string | no |  | The message that corresponds to the exception thrown by CodeDeploy. |

### InvalidLifecycleEventHookExecutionIdException

- Kind: structure (error, client)
- A lifecycle event hook is invalid. Review the `hooks` section in your AppSpec file to ensure the lifecycle events and `hooks` functions are valid.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `message` | string | no |  | The message that corresponds to the exception thrown by CodeDeploy. |

### InvalidLifecycleEventHookExecutionStatusException

- Kind: structure (error, client)
- The result of a Lambda validation function that verifies a lifecycle event is invalid. It should return `Succeeded` or `Failed`.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `message` | string | no |  | The message that corresponds to the exception thrown by CodeDeploy. |

### InvalidLoadBalancerInfoException

- Kind: structure (error, client)
- An invalid load balancer name, or no load balancer name, was specified.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `message` | string | no |  | The message that corresponds to the exception thrown by CodeDeploy. |

### InvalidMinimumHealthyHostValueException

- Kind: structure (error, client)
- The minimum healthy instance value was specified in an invalid format.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `message` | string | no |  | The message that corresponds to the exception thrown by CodeDeploy. |

### InvalidNextTokenException

- Kind: structure (error, client)
- The next token was specified in an invalid format.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `message` | string | no |  | The message that corresponds to the exception thrown by CodeDeploy. |

### InvalidOnPremisesTagCombinationException

- Kind: structure (error, client)
- A call was submitted that specified both OnPremisesTagFilters and OnPremisesTagSet, but only one of these data types can be used in a single call.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `message` | string | no |  | The message that corresponds to the exception thrown by CodeDeploy. |

### InvalidOperationException

- Kind: structure (error, client)
- An invalid operation was detected.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `message` | string | no |  | The message that corresponds to the exception thrown by CodeDeploy. |

### InvalidRegistrationStatusException

- Kind: structure (error, client)
- The registration status was specified in an invalid format.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `message` | string | no |  | The message that corresponds to the exception thrown by CodeDeploy. |

### InvalidRevisionException

- Kind: structure (error, client)
- The revision was specified in an invalid format.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `message` | string | no |  | The message that corresponds to the exception thrown by CodeDeploy. |

### InvalidRoleException

- Kind: structure (error, client)
- The service role ARN was specified in an invalid format. Or, if an Auto Scaling group was specified, the specified service role does not grant the appropriate permissions to Amazon EC2 Auto Scaling.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `message` | string | no |  | The message that corresponds to the exception thrown by CodeDeploy. |

### InvalidSortByException

- Kind: structure (error, client)
- The column name to sort by is either not present or was specified in an invalid format.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `message` | string | no |  | The message that corresponds to the exception thrown by CodeDeploy. |

### InvalidSortOrderException

- Kind: structure (error, client)
- The sort order was specified in an invalid format.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `message` | string | no |  | The message that corresponds to the exception thrown by CodeDeploy. |

### InvalidTagException

- Kind: structure (error, client)
- The tag was specified in an invalid format.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `message` | string | no |  | The message that corresponds to the exception thrown by CodeDeploy. |

### InvalidTagFilterException

- Kind: structure (error, client)
- The tag filter was specified in an invalid format.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `message` | string | no |  | The message that corresponds to the exception thrown by CodeDeploy. |

### InvalidTagsToAddException

- Kind: structure (error, client)
- The specified tags are not valid.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `message` | string | no |  | The message that corresponds to the exception thrown by CodeDeploy. |

### InvalidTargetFilterNameException

- Kind: structure (error, client)
- The target filter name is invalid.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `message` | string | no |  | The message that corresponds to the exception thrown by CodeDeploy. |

### InvalidTargetGroupPairException

- Kind: structure (error, client)
- A target group pair associated with this deployment is not valid.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `message` | string | no |  | The message that corresponds to the exception thrown by CodeDeploy. |

### InvalidTargetInstancesException

- Kind: structure (error, client)
- The target instance configuration is invalid. Possible causes include:<br>- Configuration data for target instances was entered for an in-place deployment.<br>- The limit of 10 tags for a tag type was exceeded.<br>- The combined length of the tag names exceeded the limit.<br>- A specified tag is not currently applied to any instances.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `message` | string | no |  | The message that corresponds to the exception thrown by CodeDeploy. |

### InvalidTimeRangeException

- Kind: structure (error, client)
- The specified time range was specified in an invalid format.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `message` | string | no |  | The message that corresponds to the exception thrown by CodeDeploy. |

### InvalidTrafficRoutingConfigurationException

- Kind: structure (error, client)
- The configuration that specifies how traffic is routed during a deployment is invalid.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `message` | string | no |  | The message that corresponds to the exception thrown by CodeDeploy. |

### InvalidTriggerConfigException

- Kind: structure (error, client)
- The trigger was specified in an invalid format.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `message` | string | no |  | The message that corresponds to the exception thrown by CodeDeploy. |

### InvalidUpdateOutdatedInstancesOnlyValueException

- Kind: structure (error, client)
- The UpdateOutdatedInstancesOnly value is invalid. For Lambda deployments, `false` is expected. For EC2/On-premises deployments, `true` or `false` is expected.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `message` | string | no |  | The message that corresponds to the exception thrown by CodeDeploy. |

### InvalidZonalDeploymentConfigurationException

- Kind: structure (error, client)
- The `ZonalConfig` object is not valid.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `message` | string | no |  | The message that corresponds to the exception thrown by CodeDeploy. |

### LambdaFunctionInfo

- Kind: structure
- Information about a Lambda function specified in a deployment.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `functionName` | string | no |  | The name of a Lambda function. |
| `functionAlias` | string | no |  | The alias of a Lambda function. For more information, see [Lambda Function Aliases](https://docs.aws.amazon.com/lambda/latest/dg/aliases-intro.html) in the Lambda Developer Guide. |
| `currentVersion` | string | no |  | The version of a Lambda function that production traffic points to. |
| `targetVersion` | string | no |  | The version of a Lambda function that production traffic points to after the Lambda function is deployed. |
| `targetVersionWeight` | double | no | model default `0` | The percentage of production traffic that the target version of a Lambda function receives. |

### LastDeploymentInfo

- Kind: structure
- Information about the most recent attempted or successful deployment to a deployment group.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `deploymentId` | string | no |  | The unique ID of a deployment. |
| `status` | [DeploymentStatus](shapes-1.md#deploymentstatus) | no |  | The status of the most recent deployment. |
| `endTime` | timestamp | no |  | A timestamp that indicates when the most recent deployment to the deployment group was complete. |
| `createTime` | timestamp | no |  | A timestamp that indicates when the most recent deployment to the deployment group started. |

### LifecycleErrorCode

- Kind: enum

| Value | Description |
|---|---|
| `Success` |  |
| `ScriptMissing` |  |
| `ScriptNotExecutable` |  |
| `ScriptTimedOut` |  |
| `ScriptFailed` |  |
| `UnknownError` |  |

### LifecycleEvent

- Kind: structure
- Information about a deployment lifecycle event.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `lifecycleEventName` | string | no |  | The deployment lifecycle event name, such as `ApplicationStop`, `BeforeInstall`, `AfterInstall`, `ApplicationStart`, or `ValidateService`. |
| `diagnostics` | [Diagnostics](shapes-1.md#diagnostics) | no |  | Diagnostic information about the deployment lifecycle event. |
| `startTime` | timestamp | no |  | A timestamp that indicates when the deployment lifecycle event started. |
| `endTime` | timestamp | no |  | A timestamp that indicates when the deployment lifecycle event ended. |
| `status` | [LifecycleEventStatus](shapes-1.md#lifecycleeventstatus) | no |  | The deployment lifecycle event status:<br>- Pending: The deployment lifecycle event is pending.<br>- InProgress: The deployment lifecycle event is in progress.<br>- Succeeded: The deployment lifecycle event ran successfully.<br>- Failed: The deployment lifecycle event has failed.<br>- Skipped: The deployment lifecycle event has been skipped.<br>- Unknown: The deployment lifecycle event is unknown. |

### LifecycleEventAlreadyCompletedException

- Kind: structure (error, client)
- An attempt to return the status of an already completed lifecycle event occurred.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `message` | string | no |  | The message that corresponds to the exception thrown by CodeDeploy. |

### LifecycleEventStatus

- Kind: enum

| Value | Description |
|---|---|
| `Pending` |  |
| `InProgress` |  |
| `Succeeded` |  |
| `Failed` |  |
| `Skipped` |  |
| `Unknown` |  |

### LifecycleHookLimitExceededException

- Kind: structure (error, client)
- The limit for lifecycle hooks was exceeded.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `message` | string | no |  | The message that corresponds to the exception thrown by CodeDeploy. |

### ListStateFilterAction

- Kind: enum

| Value | Description |
|---|---|
| `include` |  |
| `exclude` |  |
| `ignore` |  |

## Notes

- Source: https://github.com/aws/api-models-aws/blob/2db75858fb106a3570a7f936172e785c7b2f12c1/models/codedeploy/service/2014-10-06/codedeploy-2014-10-06.json (api-models-aws commit `2db75858fb106a3570a7f936172e785c7b2f12c1`, 2026-12-23).
- Deprecated: the data type `InstanceDoesNotExistException` is marked deprecated in the Smithy model (`smithy.api#deprecated`, message "This exception is deprecated, use DeploymentTargetDoesNotExistException instead.").
- Deprecated: the data type `InstanceIdRequiredException` is marked deprecated in the Smithy model (`smithy.api#deprecated`, message "This exception is deprecated, use DeploymentTargetIdRequiredException instead.").
- Deprecated: the data type `InstanceStatus` is marked deprecated in the Smithy model (`smithy.api#deprecated`, message "InstanceStatus is deprecated, use TargetStatus instead.").
- Deprecated: the data type `InstanceSummary` is marked deprecated in the Smithy model (`smithy.api#deprecated`, message "InstanceSummary is deprecated, use DeploymentTarget instead.").
- Mentions deprecation: the model description of the data type `AppSpecContent` says "A revision for an Lambda or Amazon ECS deployment that is a YAML-formatted or JSON-formatted string. For Lambda and Amazon ECS deployments, the revision is the same as the AppSpec file. This method replaces the deprecated RawString data type." (no `smithy.api#deprecated` trait; the text may refer to another item or to a status value, so read it for what is deprecated).

## Related

- [README](README.md)
