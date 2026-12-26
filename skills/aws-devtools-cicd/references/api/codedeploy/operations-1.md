---
source: https://github.com/aws/api-models-aws/blob/2db75858fb106a3570a7f936172e785c7b2f12c1/models/codedeploy/service/2014-10-06/codedeploy-2014-10-06.json
---

# AWS CodeDeploy operations (codedeploy)

## Signature / Usage

Operations of `codedeploy` (sdkId `CodeDeploy`, protocol `awsJson1_1`), from the Smithy model. Nested types link to `shapes-N.md`.

Generated example (not in the official docs): the request line of `AddTagsToOnPremisesInstances`, built from the `awsJson1_1` protocol (`X-Amz-Target: <service>.<operation>`); no values or body.

```http
POST / HTTP/1.1
X-Amz-Target: CodeDeploy_20141006.AddTagsToOnPremisesInstances
```

## Options / Props

### `AddTagsToOnPremisesInstances`

- Adds tags to on-premises instances.
- HTTP: `POST /` with `X-Amz-Target: CodeDeploy_20141006.AddTagsToOnPremisesInstances`
- CLI: `aws deploy add-tags-to-on-premises-instances`
- boto3: `add_tags_to_on_premises_instances` (client `codedeploy`)
- IAM actions: `codedeploy:AddTagsToOnPremisesInstances`

Request (`AddTagsToOnPremisesInstancesInput`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `tags` | list<[Tag](shapes-2.md#tag)> | yes |  | The tag key-value pairs to add to the on-premises instances.<br>Keys and values are both required. Keys cannot be null or empty strings. Value-only tags are not allowed. |
| `instanceNames` | list<string> | yes |  | The names of the on-premises instances to which to add tags. |

Response: none

Errors: [`InstanceLimitExceededException`](shapes-1.md#instancelimitexceededexception), [`InstanceNameRequiredException`](shapes-1.md#instancenamerequiredexception), [`InstanceNotRegisteredException`](shapes-1.md#instancenotregisteredexception), [`InvalidInstanceNameException`](shapes-1.md#invalidinstancenameexception), [`InvalidTagException`](shapes-1.md#invalidtagexception), [`TagLimitExceededException`](shapes-2.md#taglimitexceededexception), [`TagRequiredException`](shapes-2.md#tagrequiredexception)

### `BatchGetApplicationRevisions`

- Gets information about one or more application revisions. The maximum number of application revisions that can be returned is 25.
- HTTP: `POST /` with `X-Amz-Target: CodeDeploy_20141006.BatchGetApplicationRevisions`
- CLI: `aws deploy batch-get-application-revisions`
- boto3: `batch_get_application_revisions` (client `codedeploy`)
- IAM actions: `codedeploy:BatchGetApplicationRevisions`

Request (`BatchGetApplicationRevisionsInput`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `applicationName` | string | yes | length 1..100; pattern `^[A-Za-z0-9+=,.@_-]*$` | The name of an CodeDeploy application about which to get revision information. |
| `revisions` | list<[RevisionLocation](shapes-2.md#revisionlocation)> | yes |  | An array of `RevisionLocation` objects that specify information to get about the application revisions, including type and location. The maximum number of `RevisionLocation` objects you can specify is 25. |

Response (`BatchGetApplicationRevisionsOutput`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `applicationName` | string | length 1..100; pattern `^[A-Za-z0-9+=,.@_-]*$` | The name of the application that corresponds to the revisions. |
| `errorMessage` | string |  | Information about errors that might have occurred during the API call. |
| `revisions` | list<[RevisionInfo](shapes-2.md#revisioninfo)> |  | Additional information about the revisions, including the type and location. |

Errors: [`ApplicationDoesNotExistException`](shapes-1.md#applicationdoesnotexistexception), [`ApplicationNameRequiredException`](shapes-1.md#applicationnamerequiredexception), [`BatchLimitExceededException`](shapes-1.md#batchlimitexceededexception), [`InvalidApplicationNameException`](shapes-1.md#invalidapplicationnameexception), [`InvalidRevisionException`](shapes-1.md#invalidrevisionexception), [`RevisionRequiredException`](shapes-2.md#revisionrequiredexception)

### `BatchGetApplications`

- Gets information about one or more applications. The maximum number of applications that can be returned is 100.
- HTTP: `POST /` with `X-Amz-Target: CodeDeploy_20141006.BatchGetApplications`
- CLI: `aws deploy batch-get-applications`
- boto3: `batch_get_applications` (client `codedeploy`)
- IAM actions: `codedeploy:BatchGetApplications`

Request (`BatchGetApplicationsInput`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `applicationNames` | list<string> | yes |  | A list of application names separated by spaces. The maximum number of application names you can specify is 100. |

Response (`BatchGetApplicationsOutput`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `applicationsInfo` | list<[ApplicationInfo](shapes-1.md#applicationinfo)> |  | Information about the applications. |

Errors: [`ApplicationDoesNotExistException`](shapes-1.md#applicationdoesnotexistexception), [`ApplicationNameRequiredException`](shapes-1.md#applicationnamerequiredexception), [`BatchLimitExceededException`](shapes-1.md#batchlimitexceededexception), [`InvalidApplicationNameException`](shapes-1.md#invalidapplicationnameexception)

### `BatchGetDeploymentGroups`

- Gets information about one or more deployment groups.
- HTTP: `POST /` with `X-Amz-Target: CodeDeploy_20141006.BatchGetDeploymentGroups`
- CLI: `aws deploy batch-get-deployment-groups`
- boto3: `batch_get_deployment_groups` (client `codedeploy`)
- IAM actions: `codedeploy:BatchGetDeploymentGroups`

Request (`BatchGetDeploymentGroupsInput`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `applicationName` | string | yes | length 1..100; pattern `^[A-Za-z0-9+=,.@_-]*$` | The name of an CodeDeploy application associated with the applicable user or Amazon Web Services account. |
| `deploymentGroupNames` | list<string> | yes |  | The names of the deployment groups. |

Response (`BatchGetDeploymentGroupsOutput`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `deploymentGroupsInfo` | list<[DeploymentGroupInfo](shapes-2.md#deploymentgroupinfo)> |  | Information about the deployment groups. |
| `errorMessage` | string |  | Information about errors that might have occurred during the API call. |

Errors: [`ApplicationDoesNotExistException`](shapes-1.md#applicationdoesnotexistexception), [`ApplicationNameRequiredException`](shapes-1.md#applicationnamerequiredexception), [`BatchLimitExceededException`](shapes-1.md#batchlimitexceededexception), [`DeploymentConfigDoesNotExistException`](shapes-1.md#deploymentconfigdoesnotexistexception), [`DeploymentGroupNameRequiredException`](shapes-1.md#deploymentgroupnamerequiredexception), [`InvalidApplicationNameException`](shapes-1.md#invalidapplicationnameexception), [`InvalidDeploymentGroupNameException`](shapes-1.md#invaliddeploymentgroupnameexception)

### `BatchGetDeploymentInstances`

- Deprecated: This operation is deprecated, use BatchGetDeploymentTargets instead.
- Note:<br>This method works, but is deprecated. Use `BatchGetDeploymentTargets` instead.<br>Returns an array of one or more instances associated with a deployment. This method works with EC2/On-premises and Lambda compute platforms. The newer `BatchGetDeploymentTargets` works with all compute platforms. The maximum number of instances that can be returned is 25.
- HTTP: `POST /` with `X-Amz-Target: CodeDeploy_20141006.BatchGetDeploymentInstances`
- CLI: not listed in the AWS CLI v2 command reference (2.44.8)
- boto3: `batch_get_deployment_instances` (client `codedeploy`)
- IAM actions: `codedeploy:BatchGetDeploymentInstances`

Request (`BatchGetDeploymentInstancesInput`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `deploymentId` | string | yes |  | The unique ID of a deployment. |
| `instanceIds` | list<string> | yes |  | The unique IDs of instances used in the deployment. The maximum number of instance IDs you can specify is 25. |

Response (`BatchGetDeploymentInstancesOutput`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `instancesSummary` | list<[InstanceSummary](shapes-1.md#instancesummary)> |  | Information about the instance. |
| `errorMessage` | string |  | Information about errors that might have occurred during the API call. |

Errors: [`BatchLimitExceededException`](shapes-1.md#batchlimitexceededexception), [`DeploymentDoesNotExistException`](shapes-1.md#deploymentdoesnotexistexception), [`DeploymentIdRequiredException`](shapes-1.md#deploymentidrequiredexception), [`InstanceIdRequiredException`](shapes-1.md#instanceidrequiredexception), [`InvalidComputePlatformException`](shapes-1.md#invalidcomputeplatformexception), [`InvalidDeploymentIdException`](shapes-1.md#invaliddeploymentidexception), [`InvalidInstanceNameException`](shapes-1.md#invalidinstancenameexception)

### `BatchGetDeploymentTargets`

- Returns an array of one or more targets associated with a deployment. This method works with all compute types and should be used instead of the deprecated `BatchGetDeploymentInstances`. The maximum number of targets that can be returned is 25.<br>The type of targets returned depends on the deployment's compute platform or deployment method:<br>- EC2/On-premises: Information about Amazon EC2 instance targets.<br>- Lambda: Information about Lambda functions targets.<br>- Amazon ECS: Information about Amazon ECS service targets.<br>- CloudFormation: Information about targets of blue/green deployments initiated by a CloudFormation stack update.
- HTTP: `POST /` with `X-Amz-Target: CodeDeploy_20141006.BatchGetDeploymentTargets`
- CLI: `aws deploy batch-get-deployment-targets`
- boto3: `batch_get_deployment_targets` (client `codedeploy`)
- IAM actions: `codedeploy:BatchGetDeploymentTargets`

Request (`BatchGetDeploymentTargetsInput`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `deploymentId` | string | yes |  | The unique ID of a deployment. |
| `targetIds` | list<string> | yes |  | The unique IDs of the deployment targets. The compute platform of the deployment determines the type of the targets and their formats. The maximum number of deployment target IDs you can specify is 25.<br>- For deployments that use the EC2/On-premises compute platform, the target IDs are Amazon EC2 or on-premises instances IDs, and their target type is `instanceTarget`.<br>- For deployments that use the Lambda compute platform, the target IDs are the names of Lambda functions, and their target type is `instanceTarget`.<br>- For deployments that use the Amazon ECS compute platform, the target IDs are pairs of Amazon ECS clusters and services specified using the format `<clustername>:<servicename>`. Their target type is `ecsTarget`.<br>- For deployments that are deployed with CloudFormation, the target IDs are CloudFormation stack IDs. Their target type is `cloudFormationTarget`. |

Response (`BatchGetDeploymentTargetsOutput`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `deploymentTargets` | list<[DeploymentTarget](shapes-2.md#deploymenttarget)> |  | A list of target objects for a deployment. Each target object contains details about the target, such as its status and lifecycle events. The type of the target objects depends on the deployment' compute platform.<br>- EC2/On-premises: Each target object is an Amazon EC2 or on-premises instance.<br>- Lambda: The target object is a specific version of an Lambda function.<br>- Amazon ECS: The target object is an Amazon ECS service.<br>- CloudFormation: The target object is an CloudFormation blue/green deployment. |

Errors: [`DeploymentDoesNotExistException`](shapes-1.md#deploymentdoesnotexistexception), [`DeploymentIdRequiredException`](shapes-1.md#deploymentidrequiredexception), [`DeploymentNotStartedException`](shapes-1.md#deploymentnotstartedexception), [`DeploymentTargetDoesNotExistException`](shapes-1.md#deploymenttargetdoesnotexistexception), [`DeploymentTargetIdRequiredException`](shapes-1.md#deploymenttargetidrequiredexception), [`DeploymentTargetListSizeExceededException`](shapes-1.md#deploymenttargetlistsizeexceededexception), [`InstanceDoesNotExistException`](shapes-1.md#instancedoesnotexistexception), [`InvalidDeploymentIdException`](shapes-1.md#invaliddeploymentidexception), [`InvalidDeploymentTargetIdException`](shapes-1.md#invaliddeploymenttargetidexception)

### `BatchGetDeployments`

- Gets information about one or more deployments. The maximum number of deployments that can be returned is 25.
- HTTP: `POST /` with `X-Amz-Target: CodeDeploy_20141006.BatchGetDeployments`
- CLI: `aws deploy batch-get-deployments`
- boto3: `batch_get_deployments` (client `codedeploy`)
- IAM actions: `codedeploy:BatchGetDeployments`

Request (`BatchGetDeploymentsInput`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `deploymentIds` | list<string> | yes |  | A list of deployment IDs, separated by spaces. The maximum number of deployment IDs you can specify is 25. |

Response (`BatchGetDeploymentsOutput`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `deploymentsInfo` | list<[DeploymentInfo](shapes-2.md#deploymentinfo)> |  | Information about the deployments. |

Errors: [`BatchLimitExceededException`](shapes-1.md#batchlimitexceededexception), [`DeploymentIdRequiredException`](shapes-1.md#deploymentidrequiredexception), [`InvalidDeploymentIdException`](shapes-1.md#invaliddeploymentidexception)

### `BatchGetOnPremisesInstances`

- Gets information about one or more on-premises instances. The maximum number of on-premises instances that can be returned is 25.
- HTTP: `POST /` with `X-Amz-Target: CodeDeploy_20141006.BatchGetOnPremisesInstances`
- CLI: `aws deploy batch-get-on-premises-instances`
- boto3: `batch_get_on_premises_instances` (client `codedeploy`)
- IAM actions: `codedeploy:BatchGetOnPremisesInstances`

Request (`BatchGetOnPremisesInstancesInput`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `instanceNames` | list<string> | yes |  | The names of the on-premises instances about which to get information. The maximum number of instance names you can specify is 25. |

Response (`BatchGetOnPremisesInstancesOutput`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `instanceInfos` | list<[InstanceInfo](shapes-2.md#instanceinfo)> |  | Information about the on-premises instances. |

Errors: [`BatchLimitExceededException`](shapes-1.md#batchlimitexceededexception), [`InstanceNameRequiredException`](shapes-1.md#instancenamerequiredexception), [`InvalidInstanceNameException`](shapes-1.md#invalidinstancenameexception)

### `ContinueDeployment`

- For a blue/green deployment, starts the process of rerouting traffic from instances in the original environment to instances in the replacement environment without waiting for a specified wait time to elapse. (Traffic rerouting, which is achieved by registering instances in the replacement environment with the load balancer, can start as soon as all instances have a status of Ready.)
- HTTP: `POST /` with `X-Amz-Target: CodeDeploy_20141006.ContinueDeployment`
- CLI: `aws deploy continue-deployment`
- boto3: `continue_deployment` (client `codedeploy`)
- IAM actions: `codedeploy:ContinueDeployment`

Request (`ContinueDeploymentInput`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `deploymentId` | string | no |  | The unique ID of a blue/green deployment for which you want to start rerouting traffic to the replacement environment. |
| `deploymentWaitType` | [DeploymentWaitType](shapes-1.md#deploymentwaittype) | no |  | The status of the deployment's waiting period. `READY_WAIT` indicates that the deployment is ready to start shifting traffic. `TERMINATION_WAIT` indicates that the traffic is shifted, but the original target is not terminated. |

Response: none

Errors: [`DeploymentAlreadyCompletedException`](shapes-1.md#deploymentalreadycompletedexception), [`DeploymentDoesNotExistException`](shapes-1.md#deploymentdoesnotexistexception), [`DeploymentIdRequiredException`](shapes-1.md#deploymentidrequiredexception), [`DeploymentIsNotInReadyStateException`](shapes-1.md#deploymentisnotinreadystateexception), [`InvalidDeploymentIdException`](shapes-1.md#invaliddeploymentidexception), [`InvalidDeploymentStatusException`](shapes-1.md#invaliddeploymentstatusexception), [`InvalidDeploymentWaitTypeException`](shapes-1.md#invaliddeploymentwaittypeexception), [`UnsupportedActionForDeploymentTypeException`](shapes-2.md#unsupportedactionfordeploymenttypeexception)

### `CreateApplication`

- Creates an application.
- HTTP: `POST /` with `X-Amz-Target: CodeDeploy_20141006.CreateApplication`
- CLI: `aws deploy create-application`
- boto3: `create_application` (client `codedeploy`)
- IAM actions: `codedeploy:CreateApplication`, `codedeploy:TagResource`

Request (`CreateApplicationInput`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `applicationName` | string | yes | length 1..100; pattern `^[A-Za-z0-9+=,.@_-]*$` | The name of the application. This name must be unique with the applicable user or Amazon Web Services account. |
| `computePlatform` | [ComputePlatform](shapes-1.md#computeplatform) | no |  | The destination platform type for the deployment (`Lambda`, `Server`, or `ECS`). |
| `tags` | list<[Tag](shapes-2.md#tag)> | no |  | The metadata that you apply to CodeDeploy applications to help you organize and categorize them. Each tag consists of a key and an optional value, both of which you define. |

Response (`CreateApplicationOutput`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `applicationId` | string |  | A unique application ID. |

Errors: [`ApplicationAlreadyExistsException`](shapes-1.md#applicationalreadyexistsexception), [`ApplicationLimitExceededException`](shapes-1.md#applicationlimitexceededexception), [`ApplicationNameRequiredException`](shapes-1.md#applicationnamerequiredexception), [`InvalidApplicationNameException`](shapes-1.md#invalidapplicationnameexception), [`InvalidComputePlatformException`](shapes-1.md#invalidcomputeplatformexception), [`InvalidTagsToAddException`](shapes-1.md#invalidtagstoaddexception), [`ThrottlingException`](shapes-2.md#throttlingexception)

### `CreateDeployment`

- Deploys an application revision through the specified deployment group.
- HTTP: `POST /` with `X-Amz-Target: CodeDeploy_20141006.CreateDeployment`
- CLI: `aws deploy create-deployment`
- boto3: `create_deployment` (client `codedeploy`)
- IAM actions: `codedeploy:CreateDeployment`, `codedeploy:GetApplicationRevision`, `codedeploy:GetDeploymentConfig`, `codedeploy:RegisterApplicationRevision`, `codedeploy:StopDeployment`, `codedeploy:UpdateDeploymentGroup`

Request (`CreateDeploymentInput`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `applicationName` | string | yes | length 1..100; pattern `^[A-Za-z0-9+=,.@_-]*$` | The name of an CodeDeploy application associated with the user or Amazon Web Services account. |
| `deploymentGroupName` | string | no | length 1..100; pattern `^[A-Za-z0-9+=,.@_-]*$` | The name of the deployment group. |
| `revision` | [RevisionLocation](shapes-2.md#revisionlocation) | no |  | The type and location of the revision to deploy. |
| `deploymentConfigName` | string | no | length 1..100; pattern `^[A-Za-z0-9+=,.@_-]*$` | The name of a deployment configuration associated with the user or Amazon Web Services account.<br>If not specified, the value configured in the deployment group is used as the default. If the deployment group does not have a deployment configuration associated with it, `CodeDeployDefault`.`OneAtATime` is used by default. |
| `description` | string | no |  | A comment about the deployment. |
| `ignoreApplicationStopFailures` | boolean | no | model default `false` | If true, then if an `ApplicationStop`, `BeforeBlockTraffic`, or `AfterBlockTraffic` deployment lifecycle event to an instance fails, then the deployment continues to the next deployment lifecycle event. For example, if `ApplicationStop` fails, the deployment continues with `DownloadBundle`. If `BeforeBlockTraffic` fails, the deployment continues with `BlockTraffic`. If `AfterBlockTraffic` fails, the deployment continues with `ApplicationStop`.<br>If false or not specified, then if a lifecycle event fails during a deployment to an instance, that deployment fails. If deployment to that instance is part of an overall deployment and the number of healthy hosts is not less than the minimum number of healthy hosts, then a deployment to the next instance is attempted.<br>During a deployment, the CodeDeploy agent runs the scripts specified for `ApplicationStop`, `BeforeBlockTraffic`, and `AfterBlockTraffic` in the AppSpec file from the previous successful deployment. (All other scripts are run from the AppSpec file in the current deployment.) If one of these scripts contains an error and does not run successfully, the deployment can fail.<br>If the cause of the failure is a script from the last successful deployment that will never run successfully, create a new deployment and use `ignoreApplicationStopFailures` to specify that the `ApplicationStop`, `BeforeBlockTraffic`, and `AfterBlockTraffic` failures should be ignored. |
| `targetInstances` | [TargetInstances](shapes-2.md#targetinstances) | no |  | Information about the instances that belong to the replacement environment in a blue/green deployment. |
| `autoRollbackConfiguration` | [AutoRollbackConfiguration](shapes-1.md#autorollbackconfiguration) | no |  | Configuration information for an automatic rollback that is added when a deployment is created. |
| `updateOutdatedInstancesOnly` | boolean | no | model default `false` | Indicates whether to deploy to all instances or only to instances that are not running the latest application revision. |
| `fileExistsBehavior` | [FileExistsBehavior](shapes-1.md#fileexistsbehavior) | no |  | Information about how CodeDeploy handles files that already exist in a deployment target location but weren't part of the previous successful deployment.<br>The `fileExistsBehavior` parameter takes any of the following values:<br>- DISALLOW: The deployment fails. This is also the default behavior if no option is specified.<br>- OVERWRITE: The version of the file from the application revision currently being deployed replaces the version already on the instance.<br>- RETAIN: The version of the file already on the instance is kept and used as part of the new deployment. |
| `deploymentMode` | [DeploymentMode](shapes-1.md#deploymentmode) | no |  | The type of deployment to create. Valid values are:<br>- `STANDARD`: Deploys the specified revision. This is the default behavior if `deploymentMode` is not specified.<br>- `RESTART`: Restarts the application on the target instances using the revision from the deployment group's last successful deployment, without downloading a new revision. `RESTART` is supported only for EC2/On-premises in-place deployments.<br>When `deploymentMode` is `RESTART`, the following apply:<br>- The call is rejected for Amazon ECS and Lambda deployments.<br>- The `revision` parameter (including its `s3Location` and `gitHubLocation`) must not be specified, and is rejected if provided. The revision is resolved by the service from the deployment group's last successful deployment.<br>- The `updateOutdatedInstancesOnly` parameter must not be set to `true`, and is rejected if provided. |
| `overrideAlarmConfiguration` | [AlarmConfiguration](shapes-1.md#alarmconfiguration) | no |  | Allows you to specify information about alarms associated with a deployment. The alarm configuration that you specify here will override the alarm configuration at the deployment group level. Consider overriding the alarm configuration if you have set up alarms at the deployment group level that are causing deployment failures. In this case, you would call `CreateDeployment` to create a new deployment that uses a previous application revision that is known to work, and set its alarm configuration to turn off alarm polling. Turning off alarm polling ensures that the new deployment proceeds without being blocked by the alarm that was generated by the previous, failed, deployment.<br>Note:<br>If you specify an `overrideAlarmConfiguration`, you need the `UpdateDeploymentGroup` IAM permission when calling `CreateDeployment`. |
| `ec2DeploymentOptions` | [EC2DeploymentOptions](shapes-1.md#ec2deploymentoptions) | no |  |  |
| `priority` | [DeploymentPriority](shapes-2.md#deploymentpriority) | no |  | The priority of the deployment. Valid values are `NORMAL` and `EXPEDITED`. Values are case-sensitive. If you don't specify a priority, `NORMAL` is used. Any other value is rejected with an `InvalidInputException`.<br>To create an `EXPEDITED` deployment on any deployment group, you need permission for `codedeploy:StopDeployment` on that deployment group, because an expedited deployment can stop a waiting deployment. Without it, the request fails with an `AccessDeniedException`.<br>On a deployment group that uses deployment queuing, an `EXPEDITED` deployment replaces the deployment that is waiting, regardless of who created it. The replaced deployment ends with status `Stopped` and error code `DEPLOYMENT_PREEMPTED`. Rollbacks are never replaced. On other deployment groups, the priority has no effect. |

Response (`CreateDeploymentOutput`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `deploymentId` | string |  | The unique ID of a deployment. |

Errors: [`AlarmsLimitExceededException`](shapes-1.md#alarmslimitexceededexception), [`ApplicationDoesNotExistException`](shapes-1.md#applicationdoesnotexistexception), [`ApplicationNameRequiredException`](shapes-1.md#applicationnamerequiredexception), [`DeploymentConfigDoesNotExistException`](shapes-1.md#deploymentconfigdoesnotexistexception), [`DeploymentGroupDoesNotExistException`](shapes-1.md#deploymentgroupdoesnotexistexception), [`DeploymentGroupNameRequiredException`](shapes-1.md#deploymentgroupnamerequiredexception), [`DeploymentLimitExceededException`](shapes-1.md#deploymentlimitexceededexception), [`DescriptionTooLongException`](shapes-1.md#descriptiontoolongexception), [`InvalidAlarmConfigException`](shapes-1.md#invalidalarmconfigexception), [`InvalidApplicationNameException`](shapes-1.md#invalidapplicationnameexception), [`InvalidAutoRollbackConfigException`](shapes-1.md#invalidautorollbackconfigexception), [`InvalidAutoScalingGroupException`](shapes-1.md#invalidautoscalinggroupexception), [`InvalidAutoScalingGroupProcessToSuspendException`](shapes-1.md#invalidautoscalinggroupprocesstosuspendexception), [`InvalidComputePlatformException`](shapes-1.md#invalidcomputeplatformexception), [`InvalidDeploymentConfigNameException`](shapes-1.md#invaliddeploymentconfignameexception), [`InvalidDeploymentGroupNameException`](shapes-1.md#invaliddeploymentgroupnameexception), [`InvalidECSServiceException`](shapes-1.md#invalidecsserviceexception), [`InvalidFileExistsBehaviorException`](shapes-1.md#invalidfileexistsbehaviorexception), [`InvalidGitHubAccountTokenException`](shapes-1.md#invalidgithubaccounttokenexception), [`InvalidIgnoreApplicationStopFailuresValueException`](shapes-1.md#invalidignoreapplicationstopfailuresvalueexception), [`InvalidInputException`](shapes-1.md#invalidinputexception), [`InvalidLoadBalancerInfoException`](shapes-1.md#invalidloadbalancerinfoexception), [`InvalidRevisionException`](shapes-1.md#invalidrevisionexception), [`InvalidRoleException`](shapes-1.md#invalidroleexception), [`InvalidTargetInstancesException`](shapes-1.md#invalidtargetinstancesexception), [`InvalidTrafficRoutingConfigurationException`](shapes-1.md#invalidtrafficroutingconfigurationexception), [`InvalidUpdateOutdatedInstancesOnlyValueException`](shapes-1.md#invalidupdateoutdatedinstancesonlyvalueexception), [`RevisionDoesNotExistException`](shapes-2.md#revisiondoesnotexistexception), [`RevisionRequiredException`](shapes-2.md#revisionrequiredexception), [`ThrottlingException`](shapes-2.md#throttlingexception)

### `CreateDeploymentConfig`

- Creates a deployment configuration.
- HTTP: `POST /` with `X-Amz-Target: CodeDeploy_20141006.CreateDeploymentConfig`
- CLI: `aws deploy create-deployment-config`
- boto3: `create_deployment_config` (client `codedeploy`)
- IAM actions: `codedeploy:CreateDeploymentConfig`

Request (`CreateDeploymentConfigInput`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `deploymentConfigName` | string | yes | length 1..100; pattern `^[A-Za-z0-9+=,.@_-]*$` | The name of the deployment configuration to create. |
| `minimumHealthyHosts` | [MinimumHealthyHosts](shapes-2.md#minimumhealthyhosts) | no |  | The minimum number of healthy instances that should be available at any time during the deployment. There are two parameters expected in the input: type and value.<br>The type parameter takes either of the following values:<br>- HOST_COUNT: The value parameter represents the minimum number of healthy instances as an absolute value.<br>- FLEET_PERCENT: The value parameter represents the minimum number of healthy instances as a percentage of the total number of instances in the deployment. If you specify FLEET_PERCENT, at the start of the deployment, CodeDeploy converts the percentage to the equivalent number of instances and rounds up fractional instances.<br>The value parameter takes an integer.<br>For example, to set a minimum of 95% healthy instance, specify a type of FLEET_PERCENT and a value of 95. |
| `trafficRoutingConfig` | [TrafficRoutingConfig](shapes-2.md#trafficroutingconfig) | no |  | The configuration that specifies how the deployment traffic is routed. |
| `computePlatform` | [ComputePlatform](shapes-1.md#computeplatform) | no |  | The destination platform type for the deployment (`Lambda`, `Server`, or `ECS`). |
| `zonalConfig` | [ZonalConfig](shapes-2.md#zonalconfig) | no |  | Configure the `ZonalConfig` object if you want CodeDeploy to deploy your application to one [Availability Zone](https://docs.aws.amazon.com/AWSEC2/latest/UserGuide/using-regions-availability-zones.html#concepts-availability-zones) at a time, within an Amazon Web Services Region.<br>For more information about the zonal configuration feature, see [zonal configuration](https://docs.aws.amazon.com/codedeploy/latest/userguide/deployment-configurations-create.html#zonal-config) in the CodeDeploy User Guide. |

Response (`CreateDeploymentConfigOutput`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `deploymentConfigId` | string |  | A unique deployment configuration ID. |

Errors: [`DeploymentConfigAlreadyExistsException`](shapes-1.md#deploymentconfigalreadyexistsexception), [`DeploymentConfigLimitExceededException`](shapes-1.md#deploymentconfiglimitexceededexception), [`DeploymentConfigNameRequiredException`](shapes-1.md#deploymentconfignamerequiredexception), [`InvalidComputePlatformException`](shapes-1.md#invalidcomputeplatformexception), [`InvalidDeploymentConfigNameException`](shapes-1.md#invaliddeploymentconfignameexception), [`InvalidMinimumHealthyHostValueException`](shapes-1.md#invalidminimumhealthyhostvalueexception), [`InvalidTrafficRoutingConfigurationException`](shapes-1.md#invalidtrafficroutingconfigurationexception), [`InvalidZonalDeploymentConfigurationException`](shapes-1.md#invalidzonaldeploymentconfigurationexception)

### `CreateDeploymentGroup`

- Creates a deployment group to which application revisions are deployed.
- HTTP: `POST /` with `X-Amz-Target: CodeDeploy_20141006.CreateDeploymentGroup`
- CLI: `aws deploy create-deployment-group`
- boto3: `create_deployment_group` (client `codedeploy`)
- IAM actions: `codedeploy:CreateDeploymentGroup`, `codedeploy:TagResource`, `iam:PassRole`

Request (`CreateDeploymentGroupInput`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `applicationName` | string | yes | length 1..100; pattern `^[A-Za-z0-9+=,.@_-]*$` | The name of an CodeDeploy application associated with the user or Amazon Web Services account. |
| `deploymentGroupName` | string | yes | length 1..100; pattern `^[A-Za-z0-9+=,.@_-]*$` | The name of a new deployment group for the specified application. |
| `deploymentConfigName` | string | no | length 1..100; pattern `^[A-Za-z0-9+=,.@_-]*$` | If specified, the deployment configuration name can be either one of the predefined configurations provided with CodeDeploy or a custom deployment configuration that you create by calling the create deployment configuration operation.<br>`CodeDeployDefault.OneAtATime` is the default deployment configuration. It is used if a configuration isn't specified for the deployment or deployment group.<br>For more information about the predefined deployment configurations in CodeDeploy, see [Working with Deployment Configurations in CodeDeploy](https://docs.aws.amazon.com/codedeploy/latest/userguide/deployment-configurations.html) in the CodeDeploy User Guide. |
| `ec2TagFilters` | list<[EC2TagFilter](shapes-1.md#ec2tagfilter)> | no |  | The Amazon EC2 tags on which to filter. The deployment group includes Amazon EC2 instances with any of the specified tags. Cannot be used in the same call as ec2TagSet. |
| `onPremisesInstanceTagFilters` | list<[TagFilter](shapes-2.md#tagfilter)> | no |  | The on-premises instance tags on which to filter. The deployment group includes on-premises instances with any of the specified tags. Cannot be used in the same call as `OnPremisesTagSet`. |
| `autoScalingGroups` | list<string> | no |  | A list of associated Amazon EC2 Auto Scaling groups. |
| `serviceRoleArn` | string | yes |  | A service role Amazon Resource Name (ARN) that allows CodeDeploy to act on the user's behalf when interacting with Amazon Web Services services. |
| `triggerConfigurations` | list<[TriggerConfig](shapes-2.md#triggerconfig)> | no |  | Information about triggers to create when the deployment group is created. For examples, see [Create a Trigger for an CodeDeploy Event](https://docs.aws.amazon.com/codedeploy/latest/userguide/how-to-notify-sns.html) in the CodeDeploy User Guide. |
| `alarmConfiguration` | [AlarmConfiguration](shapes-1.md#alarmconfiguration) | no |  | Information to add about Amazon CloudWatch alarms when the deployment group is created. |
| `autoRollbackConfiguration` | [AutoRollbackConfiguration](shapes-1.md#autorollbackconfiguration) | no |  | Configuration information for an automatic rollback that is added when a deployment group is created. |
| `outdatedInstancesStrategy` | [OutdatedInstancesStrategy](shapes-2.md#outdatedinstancesstrategy) | no |  | Indicates what happens when new Amazon EC2 instances are launched mid-deployment and do not receive the deployed application revision.<br>If this option is set to `UPDATE` or is unspecified, CodeDeploy initiates one or more 'auto-update outdated instances' deployments to apply the deployed application revision to the new Amazon EC2 instances.<br>If this option is set to `IGNORE`, CodeDeploy does not initiate a deployment to update the new Amazon EC2 instances. This may result in instances having different revisions. |
| `deploymentStyle` | [DeploymentStyle](shapes-1.md#deploymentstyle) | no |  | Information about the type of deployment, in-place or blue/green, that you want to run and whether to route deployment traffic behind a load balancer. |
| `blueGreenDeploymentConfiguration` | [BlueGreenDeploymentConfiguration](shapes-1.md#bluegreendeploymentconfiguration) | no |  | Information about blue/green deployment options for a deployment group. |
| `loadBalancerInfo` | [LoadBalancerInfo](shapes-2.md#loadbalancerinfo) | no |  | Information about the load balancer used in a deployment. |
| `ec2TagSet` | [EC2TagSet](shapes-1.md#ec2tagset) | no |  | Information about groups of tags applied to Amazon EC2 instances. The deployment group includes only Amazon EC2 instances identified by all the tag groups. Cannot be used in the same call as `ec2TagFilters`. |
| `ecsServices` | list<[ECSService](shapes-1.md#ecsservice)> | no |  | The target Amazon ECS services in the deployment group. This applies only to deployment groups that use the Amazon ECS compute platform. A target Amazon ECS service is specified as an Amazon ECS cluster and service name pair using the format `<clustername>:<servicename>`. |
| `onPremisesTagSet` | [OnPremisesTagSet](shapes-2.md#onpremisestagset) | no |  | Information about groups of tags applied to on-premises instances. The deployment group includes only on-premises instances identified by all of the tag groups. Cannot be used in the same call as `onPremisesInstanceTagFilters`. |
| `tags` | list<[Tag](shapes-2.md#tag)> | no |  | The metadata that you apply to CodeDeploy deployment groups to help you organize and categorize them. Each tag consists of a key and an optional value, both of which you define. |
| `ec2DeploymentOptions` | [EC2DeploymentOptions](shapes-1.md#ec2deploymentoptions) | no |  |  |
| `deploymentQueue` | [DeploymentQueue](shapes-2.md#deploymentqueue) | no |  | Information about deployment queuing for the deployment group. |
| `terminationHookEnabled` | boolean | no |  | This parameter only applies if you are using CodeDeploy with Amazon EC2 Auto Scaling. For more information, see [Integrating CodeDeploy with Amazon EC2 Auto Scaling](https://docs.aws.amazon.com/codedeploy/latest/userguide/integrations-aws-auto-scaling.html) in the CodeDeploy User Guide.<br>Set `terminationHookEnabled` to `true` to have CodeDeploy install a termination hook into your Auto Scaling group when you create a deployment group. When this hook is installed, CodeDeploy will perform termination deployments.<br>For information about termination deployments, see [Enabling termination deployments during Auto Scaling scale-in events](https://docs.aws.amazon.com/codedeploy/latest/userguide/integrations-aws-auto-scaling.html#integrations-aws-auto-scaling-behaviors-hook-enable) in the CodeDeploy User Guide.<br>For more information about Auto Scaling scale-in events, see the [Scale in](https://docs.aws.amazon.com/autoscaling/ec2/userguide/ec2-auto-scaling-lifecycle.html#as-lifecycle-scale-in) topic in the Amazon EC2 Auto Scaling User Guide. |

Response (`CreateDeploymentGroupOutput`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `deploymentGroupId` | string |  | A unique deployment group ID. |

Errors: [`AlarmsLimitExceededException`](shapes-1.md#alarmslimitexceededexception), [`ApplicationDoesNotExistException`](shapes-1.md#applicationdoesnotexistexception), [`ApplicationNameRequiredException`](shapes-1.md#applicationnamerequiredexception), [`DeploymentConfigDoesNotExistException`](shapes-1.md#deploymentconfigdoesnotexistexception), [`DeploymentGroupAlreadyExistsException`](shapes-1.md#deploymentgroupalreadyexistsexception), [`DeploymentGroupLimitExceededException`](shapes-1.md#deploymentgrouplimitexceededexception), [`DeploymentGroupNameRequiredException`](shapes-1.md#deploymentgroupnamerequiredexception), [`ECSServiceMappingLimitExceededException`](shapes-1.md#ecsservicemappinglimitexceededexception), [`InvalidAlarmConfigException`](shapes-1.md#invalidalarmconfigexception), [`InvalidApplicationNameException`](shapes-1.md#invalidapplicationnameexception), [`InvalidAutoRollbackConfigException`](shapes-1.md#invalidautorollbackconfigexception), [`InvalidAutoScalingGroupException`](shapes-1.md#invalidautoscalinggroupexception), [`InvalidAutoScalingGroupProcessToSuspendException`](shapes-1.md#invalidautoscalinggroupprocesstosuspendexception), [`InvalidBlueGreenDeploymentConfigurationException`](shapes-1.md#invalidbluegreendeploymentconfigurationexception), [`InvalidDeploymentConfigNameException`](shapes-1.md#invaliddeploymentconfignameexception), [`InvalidDeploymentGroupNameException`](shapes-1.md#invaliddeploymentgroupnameexception), [`InvalidDeploymentStyleException`](shapes-1.md#invaliddeploymentstyleexception), [`InvalidEC2TagCombinationException`](shapes-1.md#invalidec2tagcombinationexception), [`InvalidEC2TagException`](shapes-1.md#invalidec2tagexception), [`InvalidECSServiceException`](shapes-1.md#invalidecsserviceexception), [`InvalidInputException`](shapes-1.md#invalidinputexception), [`InvalidLoadBalancerInfoException`](shapes-1.md#invalidloadbalancerinfoexception), [`InvalidOnPremisesTagCombinationException`](shapes-1.md#invalidonpremisestagcombinationexception), [`InvalidRoleException`](shapes-1.md#invalidroleexception), [`InvalidTagException`](shapes-1.md#invalidtagexception), [`InvalidTagsToAddException`](shapes-1.md#invalidtagstoaddexception), [`InvalidTargetGroupPairException`](shapes-1.md#invalidtargetgrouppairexception), [`InvalidTrafficRoutingConfigurationException`](shapes-1.md#invalidtrafficroutingconfigurationexception), [`InvalidTriggerConfigException`](shapes-1.md#invalidtriggerconfigexception), [`LifecycleHookLimitExceededException`](shapes-1.md#lifecyclehooklimitexceededexception), [`RoleRequiredException`](shapes-2.md#rolerequiredexception), [`TagSetListLimitExceededException`](shapes-2.md#tagsetlistlimitexceededexception), [`ThrottlingException`](shapes-2.md#throttlingexception), [`TriggerTargetsLimitExceededException`](shapes-2.md#triggertargetslimitexceededexception)

### `DeleteApplication`

- Deletes an application.
- HTTP: `POST /` with `X-Amz-Target: CodeDeploy_20141006.DeleteApplication`
- CLI: `aws deploy delete-application`
- boto3: `delete_application` (client `codedeploy`)
- IAM actions: `codedeploy:DeleteApplication`

Request (`DeleteApplicationInput`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `applicationName` | string | yes | length 1..100; pattern `^[A-Za-z0-9+=,.@_-]*$` | The name of an CodeDeploy application associated with the user or Amazon Web Services account. |

Response: none

Errors: [`ApplicationNameRequiredException`](shapes-1.md#applicationnamerequiredexception), [`InvalidApplicationNameException`](shapes-1.md#invalidapplicationnameexception), [`InvalidRoleException`](shapes-1.md#invalidroleexception)

### `DeleteDeploymentConfig`

- Deletes a deployment configuration.<br>Note:<br>A deployment configuration cannot be deleted if it is currently in use. Predefined configurations cannot be deleted.
- HTTP: `POST /` with `X-Amz-Target: CodeDeploy_20141006.DeleteDeploymentConfig`
- CLI: `aws deploy delete-deployment-config`
- boto3: `delete_deployment_config` (client `codedeploy`)
- IAM actions: `codedeploy:DeleteDeploymentConfig`

Request (`DeleteDeploymentConfigInput`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `deploymentConfigName` | string | yes | length 1..100; pattern `^[A-Za-z0-9+=,.@_-]*$` | The name of a deployment configuration associated with the user or Amazon Web Services account. |

Response: none

Errors: [`DeploymentConfigInUseException`](shapes-1.md#deploymentconfiginuseexception), [`DeploymentConfigNameRequiredException`](shapes-1.md#deploymentconfignamerequiredexception), [`InvalidDeploymentConfigNameException`](shapes-1.md#invaliddeploymentconfignameexception), [`InvalidOperationException`](shapes-1.md#invalidoperationexception)

### `DeleteDeploymentGroup`

- Deletes a deployment group.
- HTTP: `POST /` with `X-Amz-Target: CodeDeploy_20141006.DeleteDeploymentGroup`
- CLI: `aws deploy delete-deployment-group`
- boto3: `delete_deployment_group` (client `codedeploy`)
- IAM actions: `codedeploy:DeleteDeploymentGroup`

Request (`DeleteDeploymentGroupInput`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `applicationName` | string | yes | length 1..100; pattern `^[A-Za-z0-9+=,.@_-]*$` | The name of an CodeDeploy application associated with the user or Amazon Web Services account. |
| `deploymentGroupName` | string | yes | length 1..100; pattern `^[A-Za-z0-9+=,.@_-]*$` | The name of a deployment group for the specified application. |

Response (`DeleteDeploymentGroupOutput`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `hooksNotCleanedUp` | list<[AutoScalingGroup](shapes-1.md#autoscalinggroup)> |  | If the output contains no data, and the corresponding deployment group contained at least one Auto Scaling group, CodeDeploy successfully removed all corresponding Auto Scaling lifecycle event hooks from the Amazon EC2 instances in the Auto Scaling group. If the output contains data, CodeDeploy could not remove some Auto Scaling lifecycle event hooks from the Amazon EC2 instances in the Auto Scaling group. |

Errors: [`ApplicationNameRequiredException`](shapes-1.md#applicationnamerequiredexception), [`DeploymentGroupNameRequiredException`](shapes-1.md#deploymentgroupnamerequiredexception), [`InvalidApplicationNameException`](shapes-1.md#invalidapplicationnameexception), [`InvalidDeploymentGroupNameException`](shapes-1.md#invaliddeploymentgroupnameexception), [`InvalidRoleException`](shapes-1.md#invalidroleexception)

### `DeleteGitHubAccountToken`

- Deletes a GitHub account connection.
- HTTP: `POST /` with `X-Amz-Target: CodeDeploy_20141006.DeleteGitHubAccountToken`
- CLI: `aws deploy delete-git-hub-account-token`
- boto3: `delete_git_hub_account_token` (client `codedeploy`)
- IAM actions: `codedeploy:DeleteGitHubAccountToken`

Request (`DeleteGitHubAccountTokenInput`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `tokenName` | string | no |  | The name of the GitHub account connection to delete. |

Response (`DeleteGitHubAccountTokenOutput`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `tokenName` | string |  | The name of the GitHub account connection that was deleted. |

Errors: [`GitHubAccountTokenDoesNotExistException`](shapes-1.md#githubaccounttokendoesnotexistexception), [`GitHubAccountTokenNameRequiredException`](shapes-1.md#githubaccounttokennamerequiredexception), [`InvalidGitHubAccountTokenNameException`](shapes-1.md#invalidgithubaccounttokennameexception), [`OperationNotSupportedException`](shapes-2.md#operationnotsupportedexception), [`ResourceValidationException`](shapes-2.md#resourcevalidationexception)

### `DeleteResourcesByExternalId`

- Deletes resources linked to an external ID. This action only applies if you have configured blue/green deployments through CloudFormation.<br>Note:<br>It is not necessary to call this action directly. CloudFormation calls it on your behalf when it needs to delete stack resources. This action is offered publicly in case you need to delete resources to comply with General Data Protection Regulation (GDPR) requirements.
- HTTP: `POST /` with `X-Amz-Target: CodeDeploy_20141006.DeleteResourcesByExternalId`
- CLI: `aws deploy delete-resources-by-external-id`
- boto3: `delete_resources_by_external_id` (client `codedeploy`)
- IAM actions: `codedeploy:DeleteResourcesByExternalId`

Request (`DeleteResourcesByExternalIdInput`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `externalId` | string | no |  | The unique ID of an external resource (for example, a CloudFormation stack ID) that is linked to one or more CodeDeploy resources. |

Response (`DeleteResourcesByExternalIdOutput`):

(no members)

### `DeregisterOnPremisesInstance`

- Deregisters an on-premises instance.
- HTTP: `POST /` with `X-Amz-Target: CodeDeploy_20141006.DeregisterOnPremisesInstance`
- CLI: `aws deploy deregister-on-premises-instance`
- boto3: `deregister_on_premises_instance` (client `codedeploy`)
- IAM actions: `codedeploy:DeregisterOnPremisesInstance`

Request (`DeregisterOnPremisesInstanceInput`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `instanceName` | string | yes |  | The name of the on-premises instance to deregister. |

Response: none

Errors: [`InstanceNameRequiredException`](shapes-1.md#instancenamerequiredexception), [`InvalidInstanceNameException`](shapes-1.md#invalidinstancenameexception)

### `GetApplication`

- Gets information about an application.
- HTTP: `POST /` with `X-Amz-Target: CodeDeploy_20141006.GetApplication`
- CLI: `aws deploy get-application`
- boto3: `get_application` (client `codedeploy`)
- IAM actions: `codedeploy:GetApplication`

Request (`GetApplicationInput`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `applicationName` | string | yes | length 1..100; pattern `^[A-Za-z0-9+=,.@_-]*$` | The name of an CodeDeploy application associated with the user or Amazon Web Services account. |

Response (`GetApplicationOutput`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `application` | [ApplicationInfo](shapes-1.md#applicationinfo) |  | Information about the application. |

Errors: [`ApplicationDoesNotExistException`](shapes-1.md#applicationdoesnotexistexception), [`ApplicationNameRequiredException`](shapes-1.md#applicationnamerequiredexception), [`InvalidApplicationNameException`](shapes-1.md#invalidapplicationnameexception)

### `GetApplicationRevision`

- Gets information about an application revision.
- HTTP: `POST /` with `X-Amz-Target: CodeDeploy_20141006.GetApplicationRevision`
- CLI: `aws deploy get-application-revision`
- boto3: `get_application_revision` (client `codedeploy`)
- IAM actions: `codedeploy:GetApplicationRevision`

Request (`GetApplicationRevisionInput`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `applicationName` | string | yes | length 1..100; pattern `^[A-Za-z0-9+=,.@_-]*$` | The name of the application that corresponds to the revision. |
| `revision` | [RevisionLocation](shapes-2.md#revisionlocation) | yes |  | Information about the application revision to get, including type and location. |

Response (`GetApplicationRevisionOutput`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `applicationName` | string | length 1..100; pattern `^[A-Za-z0-9+=,.@_-]*$` | The name of the application that corresponds to the revision. |
| `revision` | [RevisionLocation](shapes-2.md#revisionlocation) |  | Additional information about the revision, including type and location. |
| `revisionInfo` | [GenericRevisionInfo](shapes-1.md#genericrevisioninfo) |  | General information about the revision. |

Errors: [`ApplicationDoesNotExistException`](shapes-1.md#applicationdoesnotexistexception), [`ApplicationNameRequiredException`](shapes-1.md#applicationnamerequiredexception), [`InvalidApplicationNameException`](shapes-1.md#invalidapplicationnameexception), [`InvalidRevisionException`](shapes-1.md#invalidrevisionexception), [`RevisionDoesNotExistException`](shapes-2.md#revisiondoesnotexistexception), [`RevisionRequiredException`](shapes-2.md#revisionrequiredexception)

### `GetDeployment`

- Gets information about a deployment.<br>Note:<br>The `content` property of the `appSpecContent` object in the returned revision is always null. Use `GetApplicationRevision` and the `sha256` property of the returned `appSpecContent` object to get the content of the deployment’s AppSpec file.
- HTTP: `POST /` with `X-Amz-Target: CodeDeploy_20141006.GetDeployment`
- CLI: `aws deploy get-deployment`
- boto3: `get_deployment` (client `codedeploy`)
- IAM actions: `codedeploy:GetDeployment`

Request (`GetDeploymentInput`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `deploymentId` | string | yes |  | The unique ID of a deployment associated with the user or Amazon Web Services account. |

Response (`GetDeploymentOutput`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `deploymentInfo` | [DeploymentInfo](shapes-2.md#deploymentinfo) |  | Information about the deployment. |

Errors: [`DeploymentDoesNotExistException`](shapes-1.md#deploymentdoesnotexistexception), [`DeploymentIdRequiredException`](shapes-1.md#deploymentidrequiredexception), [`InvalidDeploymentIdException`](shapes-1.md#invaliddeploymentidexception)

### `GetDeploymentConfig`

- Gets information about a deployment configuration.
- HTTP: `POST /` with `X-Amz-Target: CodeDeploy_20141006.GetDeploymentConfig`
- CLI: `aws deploy get-deployment-config`
- boto3: `get_deployment_config` (client `codedeploy`)
- IAM actions: `codedeploy:GetDeploymentConfig`

Request (`GetDeploymentConfigInput`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `deploymentConfigName` | string | yes | length 1..100; pattern `^[A-Za-z0-9+=,.@_-]*$` | The name of a deployment configuration associated with the user or Amazon Web Services account. |

Response (`GetDeploymentConfigOutput`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `deploymentConfigInfo` | [DeploymentConfigInfo](shapes-2.md#deploymentconfiginfo) |  | Information about the deployment configuration. |

Errors: [`DeploymentConfigDoesNotExistException`](shapes-1.md#deploymentconfigdoesnotexistexception), [`DeploymentConfigNameRequiredException`](shapes-1.md#deploymentconfignamerequiredexception), [`InvalidComputePlatformException`](shapes-1.md#invalidcomputeplatformexception), [`InvalidDeploymentConfigNameException`](shapes-1.md#invaliddeploymentconfignameexception)

### `GetDeploymentGroup`

- Gets information about a deployment group.
- HTTP: `POST /` with `X-Amz-Target: CodeDeploy_20141006.GetDeploymentGroup`
- CLI: `aws deploy get-deployment-group`
- boto3: `get_deployment_group` (client `codedeploy`)
- IAM actions: `codedeploy:GetDeploymentGroup`

Request (`GetDeploymentGroupInput`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `applicationName` | string | yes | length 1..100; pattern `^[A-Za-z0-9+=,.@_-]*$` | The name of an CodeDeploy application associated with the user or Amazon Web Services account. |
| `deploymentGroupName` | string | yes | length 1..100; pattern `^[A-Za-z0-9+=,.@_-]*$` | The name of a deployment group for the specified application. |

Response (`GetDeploymentGroupOutput`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `deploymentGroupInfo` | [DeploymentGroupInfo](shapes-2.md#deploymentgroupinfo) |  | Information about the deployment group. |

Errors: [`ApplicationDoesNotExistException`](shapes-1.md#applicationdoesnotexistexception), [`ApplicationNameRequiredException`](shapes-1.md#applicationnamerequiredexception), [`DeploymentConfigDoesNotExistException`](shapes-1.md#deploymentconfigdoesnotexistexception), [`DeploymentGroupDoesNotExistException`](shapes-1.md#deploymentgroupdoesnotexistexception), [`DeploymentGroupNameRequiredException`](shapes-1.md#deploymentgroupnamerequiredexception), [`InvalidApplicationNameException`](shapes-1.md#invalidapplicationnameexception), [`InvalidDeploymentGroupNameException`](shapes-1.md#invaliddeploymentgroupnameexception)

### `GetDeploymentInstance`

- Deprecated: This operation is deprecated, use GetDeploymentTarget instead.
- Gets information about an instance as part of a deployment.
- HTTP: `POST /` with `X-Amz-Target: CodeDeploy_20141006.GetDeploymentInstance`
- CLI: not listed in the AWS CLI v2 command reference (2.44.8)
- boto3: `get_deployment_instance` (client `codedeploy`)
- IAM actions: `codedeploy:GetDeploymentInstance`

Request (`GetDeploymentInstanceInput`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `deploymentId` | string | yes |  | The unique ID of a deployment. |
| `instanceId` | string | yes |  | The unique ID of an instance in the deployment group. |

Response (`GetDeploymentInstanceOutput`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `instanceSummary` | [InstanceSummary](shapes-1.md#instancesummary) |  | Information about the instance. |

Errors: [`DeploymentDoesNotExistException`](shapes-1.md#deploymentdoesnotexistexception), [`DeploymentIdRequiredException`](shapes-1.md#deploymentidrequiredexception), [`InstanceDoesNotExistException`](shapes-1.md#instancedoesnotexistexception), [`InstanceIdRequiredException`](shapes-1.md#instanceidrequiredexception), [`InvalidComputePlatformException`](shapes-1.md#invalidcomputeplatformexception), [`InvalidDeploymentIdException`](shapes-1.md#invaliddeploymentidexception), [`InvalidInstanceNameException`](shapes-1.md#invalidinstancenameexception)

### `GetDeploymentTarget`

- Returns information about a deployment target.
- HTTP: `POST /` with `X-Amz-Target: CodeDeploy_20141006.GetDeploymentTarget`
- CLI: `aws deploy get-deployment-target`
- boto3: `get_deployment_target` (client `codedeploy`)
- IAM actions: `codedeploy:GetDeploymentTarget`

Request (`GetDeploymentTargetInput`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `deploymentId` | string | yes |  | The unique ID of a deployment. |
| `targetId` | string | yes |  | The unique ID of a deployment target. |

Response (`GetDeploymentTargetOutput`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `deploymentTarget` | [DeploymentTarget](shapes-2.md#deploymenttarget) |  | A deployment target that contains information about a deployment such as its status, lifecycle events, and when it was last updated. It also contains metadata about the deployment target. The deployment target metadata depends on the deployment target's type (`instanceTarget`, `lambdaTarget`, or `ecsTarget`). |

Errors: [`DeploymentDoesNotExistException`](shapes-1.md#deploymentdoesnotexistexception), [`DeploymentIdRequiredException`](shapes-1.md#deploymentidrequiredexception), [`DeploymentNotStartedException`](shapes-1.md#deploymentnotstartedexception), [`DeploymentTargetDoesNotExistException`](shapes-1.md#deploymenttargetdoesnotexistexception), [`DeploymentTargetIdRequiredException`](shapes-1.md#deploymenttargetidrequiredexception), [`InvalidDeploymentIdException`](shapes-1.md#invaliddeploymentidexception), [`InvalidDeploymentTargetIdException`](shapes-1.md#invaliddeploymenttargetidexception), [`InvalidInstanceNameException`](shapes-1.md#invalidinstancenameexception)

### `GetOnPremisesInstance`

- Gets information about an on-premises instance.
- HTTP: `POST /` with `X-Amz-Target: CodeDeploy_20141006.GetOnPremisesInstance`
- CLI: `aws deploy get-on-premises-instance`
- boto3: `get_on_premises_instance` (client `codedeploy`)
- IAM actions: `codedeploy:GetOnPremisesInstance`

Request (`GetOnPremisesInstanceInput`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `instanceName` | string | yes |  | The name of the on-premises instance about which to get information. |

Response (`GetOnPremisesInstanceOutput`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `instanceInfo` | [InstanceInfo](shapes-2.md#instanceinfo) |  | Information about the on-premises instance. |

Errors: [`InstanceNameRequiredException`](shapes-1.md#instancenamerequiredexception), [`InstanceNotRegisteredException`](shapes-1.md#instancenotregisteredexception), [`InvalidInstanceNameException`](shapes-1.md#invalidinstancenameexception)

### `ListApplicationRevisions`

- Lists information about revisions for an application.
- HTTP: `POST /` with `X-Amz-Target: CodeDeploy_20141006.ListApplicationRevisions`
- CLI: `aws deploy list-application-revisions`
- boto3: `list_application_revisions` (client `codedeploy`)
- IAM actions: `codedeploy:ListApplicationRevisions`
- Paginated: inputToken `nextToken`, outputToken `nextToken`, items `revisions`

Request (`ListApplicationRevisionsInput`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `applicationName` | string | yes | length 1..100; pattern `^[A-Za-z0-9+=,.@_-]*$` | The name of an CodeDeploy application associated with the user or Amazon Web Services account. |
| `sortBy` | [ApplicationRevisionSortBy](shapes-1.md#applicationrevisionsortby) | no |  | The column name to use to sort the list results:<br>- `registerTime`: Sort by the time the revisions were registered with CodeDeploy.<br>- `firstUsedTime`: Sort by the time the revisions were first used in a deployment.<br>- `lastUsedTime`: Sort by the time the revisions were last used in a deployment.<br>If not specified or set to null, the results are returned in an arbitrary order. |
| `sortOrder` | [SortOrder](shapes-2.md#sortorder) | no |  | The order in which to sort the list results:<br>- `ascending`: ascending order.<br>- `descending`: descending order.<br>If not specified, the results are sorted in ascending order.<br>If set to null, the results are sorted in an arbitrary order. |
| `s3Bucket` | string | no |  | An Amazon S3 bucket name to limit the search for revisions.<br>If set to null, all of the user's buckets are searched. |
| `s3KeyPrefix` | string | no |  | A key prefix for the set of Amazon S3 objects to limit the search for revisions. |
| `deployed` | [ListStateFilterAction](shapes-1.md#liststatefilteraction) | no |  | Whether to list revisions based on whether the revision is the target revision of a deployment group:<br>- `include`: List revisions that are target revisions of a deployment group.<br>- `exclude`: Do not list revisions that are target revisions of a deployment group.<br>- `ignore`: List all revisions. |
| `nextToken` | string | no |  | An identifier returned from the previous `ListApplicationRevisions` call. It can be used to return the next set of applications in the list. |

Response (`ListApplicationRevisionsOutput`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `revisions` | list<[RevisionLocation](shapes-2.md#revisionlocation)> |  | A list of locations that contain the matching revisions. |
| `nextToken` | string |  | If a large amount of information is returned, an identifier is also returned. It can be used in a subsequent list application revisions call to return the next set of application revisions in the list. |

Errors: [`ApplicationDoesNotExistException`](shapes-1.md#applicationdoesnotexistexception), [`ApplicationNameRequiredException`](shapes-1.md#applicationnamerequiredexception), [`BucketNameFilterRequiredException`](shapes-1.md#bucketnamefilterrequiredexception), [`InvalidApplicationNameException`](shapes-1.md#invalidapplicationnameexception), [`InvalidBucketNameFilterException`](shapes-1.md#invalidbucketnamefilterexception), [`InvalidDeployedStateFilterException`](shapes-1.md#invaliddeployedstatefilterexception), [`InvalidKeyPrefixFilterException`](shapes-1.md#invalidkeyprefixfilterexception), [`InvalidNextTokenException`](shapes-1.md#invalidnexttokenexception), [`InvalidSortByException`](shapes-1.md#invalidsortbyexception), [`InvalidSortOrderException`](shapes-1.md#invalidsortorderexception)

### `ListApplications`

- Lists the applications registered with the user or Amazon Web Services account.
- HTTP: `POST /` with `X-Amz-Target: CodeDeploy_20141006.ListApplications`
- CLI: `aws deploy list-applications`
- boto3: `list_applications` (client `codedeploy`)
- IAM actions: `codedeploy:ListApplications`
- Paginated: inputToken `nextToken`, outputToken `nextToken`, items `applications`

Request (`ListApplicationsInput`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `nextToken` | string | no |  | An identifier returned from the previous list applications call. It can be used to return the next set of applications in the list. |

Response (`ListApplicationsOutput`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `applications` | list<string> |  | A list of application names. |
| `nextToken` | string |  | If a large amount of information is returned, an identifier is also returned. It can be used in a subsequent list applications call to return the next set of applications in the list. |

Errors: [`InvalidNextTokenException`](shapes-1.md#invalidnexttokenexception)

### `ListDeploymentConfigs`

- Lists the deployment configurations with the user or Amazon Web Services account.
- HTTP: `POST /` with `X-Amz-Target: CodeDeploy_20141006.ListDeploymentConfigs`
- CLI: `aws deploy list-deployment-configs`
- boto3: `list_deployment_configs` (client `codedeploy`)
- IAM actions: `codedeploy:ListDeploymentConfigs`
- Paginated: inputToken `nextToken`, outputToken `nextToken`, items `deploymentConfigsList`

Request (`ListDeploymentConfigsInput`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `nextToken` | string | no |  | An identifier returned from the previous `ListDeploymentConfigs` call. It can be used to return the next set of deployment configurations in the list. |

Response (`ListDeploymentConfigsOutput`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `deploymentConfigsList` | list<string> |  | A list of deployment configurations, including built-in configurations such as `CodeDeployDefault.OneAtATime`. |
| `nextToken` | string |  | If a large amount of information is returned, an identifier is also returned. It can be used in a subsequent list deployment configurations call to return the next set of deployment configurations in the list. |

Errors: [`InvalidNextTokenException`](shapes-1.md#invalidnexttokenexception)

### `ListDeploymentGroups`

- Lists the deployment groups for an application registered with the Amazon Web Services user or Amazon Web Services account.
- HTTP: `POST /` with `X-Amz-Target: CodeDeploy_20141006.ListDeploymentGroups`
- CLI: `aws deploy list-deployment-groups`
- boto3: `list_deployment_groups` (client `codedeploy`)
- IAM actions: `codedeploy:ListDeploymentGroups`
- Paginated: inputToken `nextToken`, outputToken `nextToken`, items `deploymentGroups`

Request (`ListDeploymentGroupsInput`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `applicationName` | string | yes | length 1..100; pattern `^[A-Za-z0-9+=,.@_-]*$` | The name of an CodeDeploy application associated with the user or Amazon Web Services account. |
| `nextToken` | string | no |  | An identifier returned from the previous list deployment groups call. It can be used to return the next set of deployment groups in the list. |

Response (`ListDeploymentGroupsOutput`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `applicationName` | string | length 1..100; pattern `^[A-Za-z0-9+=,.@_-]*$` | The application name. |
| `deploymentGroups` | list<string> |  | A list of deployment group names. |
| `nextToken` | string |  | If a large amount of information is returned, an identifier is also returned. It can be used in a subsequent list deployment groups call to return the next set of deployment groups in the list. |

Errors: [`ApplicationDoesNotExistException`](shapes-1.md#applicationdoesnotexistexception), [`ApplicationNameRequiredException`](shapes-1.md#applicationnamerequiredexception), [`InvalidApplicationNameException`](shapes-1.md#invalidapplicationnameexception), [`InvalidNextTokenException`](shapes-1.md#invalidnexttokenexception)

### `ListDeploymentInstances`

- Deprecated: This operation is deprecated, use ListDeploymentTargets instead.
- Note:<br>The newer `BatchGetDeploymentTargets` should be used instead because it works with all compute types. `ListDeploymentInstances` throws an exception if it is used with a compute platform other than EC2/On-premises or Lambda.<br>Lists the instance for a deployment associated with the user or Amazon Web Services account.
- HTTP: `POST /` with `X-Amz-Target: CodeDeploy_20141006.ListDeploymentInstances`
- CLI: not listed in the AWS CLI v2 command reference (2.44.8)
- boto3: `list_deployment_instances` (client `codedeploy`)
- IAM actions: `codedeploy:ListDeploymentInstances`
- Paginated: inputToken `nextToken`, outputToken `nextToken`, items `instancesList`

Request (`ListDeploymentInstancesInput`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `deploymentId` | string | yes |  | The unique ID of a deployment. |
| `nextToken` | string | no |  | An identifier returned from the previous list deployment instances call. It can be used to return the next set of deployment instances in the list. |
| `instanceStatusFilter` | list<[InstanceStatus](shapes-1.md#instancestatus)> | no |  | A subset of instances to list by status:<br>- `Pending`: Include those instances with pending deployments.<br>- `InProgress`: Include those instances where deployments are still in progress.<br>- `Succeeded`: Include those instances with successful deployments.<br>- `Failed`: Include those instances with failed deployments.<br>- `Skipped`: Include those instances with skipped deployments.<br>- `Unknown`: Include those instances with deployments in an unknown state. |
| `instanceTypeFilter` | list<[InstanceType](shapes-1.md#instancetype)> | no |  | The set of instances in a blue/green deployment, either those in the original environment ("BLUE") or those in the replacement environment ("GREEN"), for which you want to view instance information. |

Response (`ListDeploymentInstancesOutput`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `instancesList` | list<string> |  | A list of instance IDs. |
| `nextToken` | string |  | If a large amount of information is returned, an identifier is also returned. It can be used in a subsequent list deployment instances call to return the next set of deployment instances in the list. |

Errors: [`ApplicationDoesNotExistException`](shapes-1.md#applicationdoesnotexistexception), [`DeploymentDoesNotExistException`](shapes-1.md#deploymentdoesnotexistexception), [`DeploymentGroupDoesNotExistException`](shapes-1.md#deploymentgroupdoesnotexistexception), [`DeploymentIdRequiredException`](shapes-1.md#deploymentidrequiredexception), [`DeploymentNotStartedException`](shapes-1.md#deploymentnotstartedexception), [`InvalidComputePlatformException`](shapes-1.md#invalidcomputeplatformexception), [`InvalidDeploymentIdException`](shapes-1.md#invaliddeploymentidexception), [`InvalidDeploymentInstanceTypeException`](shapes-1.md#invaliddeploymentinstancetypeexception), [`InvalidInstanceStatusException`](shapes-1.md#invalidinstancestatusexception), [`InvalidInstanceTypeException`](shapes-1.md#invalidinstancetypeexception), [`InvalidNextTokenException`](shapes-1.md#invalidnexttokenexception), [`InvalidTargetFilterNameException`](shapes-1.md#invalidtargetfilternameexception)

### `ListDeploymentTargets`

- Returns an array of target IDs that are associated a deployment.
- HTTP: `POST /` with `X-Amz-Target: CodeDeploy_20141006.ListDeploymentTargets`
- CLI: `aws deploy list-deployment-targets`
- boto3: `list_deployment_targets` (client `codedeploy`)
- IAM actions: `codedeploy:ListDeploymentTargets`

Request (`ListDeploymentTargetsInput`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `deploymentId` | string | yes |  | The unique ID of a deployment. |
| `nextToken` | string | no |  | A token identifier returned from the previous `ListDeploymentTargets` call. It can be used to return the next set of deployment targets in the list. |
| `targetFilters` | map<[TargetFilterName](shapes-2.md#targetfiltername), list<string>> | no |  | A key used to filter the returned targets. The two valid values are:<br>- `TargetStatus` - A `TargetStatus` filter string can be `Failed`, `InProgress`, `Pending`, `Ready`, `Skipped`, `Succeeded`, or `Unknown`.<br>- `ServerInstanceLabel` - A `ServerInstanceLabel` filter string can be `Blue` or `Green`. |

Response (`ListDeploymentTargetsOutput`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `targetIds` | list<string> |  | The unique IDs of deployment targets. |
| `nextToken` | string |  | If a large amount of information is returned, a token identifier is also returned. It can be used in a subsequent `ListDeploymentTargets` call to return the next set of deployment targets in the list. |

Errors: [`ApplicationDoesNotExistException`](shapes-1.md#applicationdoesnotexistexception), [`DeploymentDoesNotExistException`](shapes-1.md#deploymentdoesnotexistexception), [`DeploymentGroupDoesNotExistException`](shapes-1.md#deploymentgroupdoesnotexistexception), [`DeploymentIdRequiredException`](shapes-1.md#deploymentidrequiredexception), [`DeploymentNotStartedException`](shapes-1.md#deploymentnotstartedexception), [`InvalidDeploymentIdException`](shapes-1.md#invaliddeploymentidexception), [`InvalidDeploymentInstanceTypeException`](shapes-1.md#invaliddeploymentinstancetypeexception), [`InvalidInstanceStatusException`](shapes-1.md#invalidinstancestatusexception), [`InvalidInstanceTypeException`](shapes-1.md#invalidinstancetypeexception), [`InvalidNextTokenException`](shapes-1.md#invalidnexttokenexception), [`InvalidTargetFilterNameException`](shapes-1.md#invalidtargetfilternameexception)

### `ListDeployments`

- Lists the deployments in a deployment group for an application registered with the user or Amazon Web Services account.
- HTTP: `POST /` with `X-Amz-Target: CodeDeploy_20141006.ListDeployments`
- CLI: `aws deploy list-deployments`
- boto3: `list_deployments` (client `codedeploy`)
- IAM actions: `codedeploy:ListDeployments`
- Paginated: inputToken `nextToken`, outputToken `nextToken`, items `deployments`

Request (`ListDeploymentsInput`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `applicationName` | string | no | length 1..100; pattern `^[A-Za-z0-9+=,.@_-]*$` | The name of an CodeDeploy application associated with the user or Amazon Web Services account.<br>Note:<br>If `applicationName` is specified, then `deploymentGroupName` must be specified. If it is not specified, then `deploymentGroupName` must not be specified. |
| `deploymentGroupName` | string | no | length 1..100; pattern `^[A-Za-z0-9+=,.@_-]*$` | The name of a deployment group for the specified application.<br>Note:<br>If `deploymentGroupName` is specified, then `applicationName` must be specified. If it is not specified, then `applicationName` must not be specified. |
| `externalId` | string | no |  | The unique ID of an external resource for returning deployments linked to the external resource. |
| `includeOnlyStatuses` | list<[DeploymentStatus](shapes-1.md#deploymentstatus)> | no |  | A subset of deployments to list by status:<br>- `Created`: Include created deployments in the resulting list.<br>- `Queued`: Include queued deployments in the resulting list.<br>- `In Progress`: Include in-progress deployments in the resulting list.<br>- `Succeeded`: Include successful deployments in the resulting list.<br>- `Failed`: Include failed deployments in the resulting list.<br>- `Stopped`: Include stopped deployments in the resulting list. |
| `createTimeRange` | [TimeRange](shapes-2.md#timerange) | no |  | A time range (start and end) for returning a subset of the list of deployments. |
| `nextToken` | string | no |  | An identifier returned from the previous list deployments call. It can be used to return the next set of deployments in the list. |

Response (`ListDeploymentsOutput`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `deployments` | list<string> |  | A list of deployment IDs. |
| `nextToken` | string |  | If a large amount of information is returned, an identifier is also returned. It can be used in a subsequent list deployments call to return the next set of deployments in the list. |

Errors: [`ApplicationDoesNotExistException`](shapes-1.md#applicationdoesnotexistexception), [`ApplicationNameRequiredException`](shapes-1.md#applicationnamerequiredexception), [`DeploymentGroupDoesNotExistException`](shapes-1.md#deploymentgroupdoesnotexistexception), [`DeploymentGroupNameRequiredException`](shapes-1.md#deploymentgroupnamerequiredexception), [`InvalidApplicationNameException`](shapes-1.md#invalidapplicationnameexception), [`InvalidDeploymentGroupNameException`](shapes-1.md#invaliddeploymentgroupnameexception), [`InvalidDeploymentStatusException`](shapes-1.md#invaliddeploymentstatusexception), [`InvalidExternalIdException`](shapes-1.md#invalidexternalidexception), [`InvalidInputException`](shapes-1.md#invalidinputexception), [`InvalidNextTokenException`](shapes-1.md#invalidnexttokenexception), [`InvalidTimeRangeException`](shapes-1.md#invalidtimerangeexception)

### `ListGitHubAccountTokenNames`

- Lists the names of stored connections to GitHub accounts.
- HTTP: `POST /` with `X-Amz-Target: CodeDeploy_20141006.ListGitHubAccountTokenNames`
- CLI: `aws deploy list-git-hub-account-token-names`
- boto3: `list_git_hub_account_token_names` (client `codedeploy`)
- IAM actions: `codedeploy:ListGitHubAccountTokenNames`

Request (`ListGitHubAccountTokenNamesInput`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `nextToken` | string | no |  | An identifier returned from the previous `ListGitHubAccountTokenNames` call. It can be used to return the next set of names in the list. |

Response (`ListGitHubAccountTokenNamesOutput`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `tokenNameList` | list<string> |  | A list of names of connections to GitHub accounts. |
| `nextToken` | string |  | If a large amount of information is returned, an identifier is also returned. It can be used in a subsequent `ListGitHubAccountTokenNames` call to return the next set of names in the list. |

Errors: [`InvalidNextTokenException`](shapes-1.md#invalidnexttokenexception), [`OperationNotSupportedException`](shapes-2.md#operationnotsupportedexception), [`ResourceValidationException`](shapes-2.md#resourcevalidationexception)

### `ListOnPremisesInstances`

- Gets a list of names for one or more on-premises instances.<br>Unless otherwise specified, both registered and deregistered on-premises instance names are listed. To list only registered or deregistered on-premises instance names, use the registration status parameter.
- HTTP: `POST /` with `X-Amz-Target: CodeDeploy_20141006.ListOnPremisesInstances`
- CLI: `aws deploy list-on-premises-instances`
- boto3: `list_on_premises_instances` (client `codedeploy`)
- IAM actions: `codedeploy:ListOnPremisesInstances`

Request (`ListOnPremisesInstancesInput`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `registrationStatus` | [RegistrationStatus](shapes-2.md#registrationstatus) | no |  | The registration status of the on-premises instances:<br>- `Deregistered`: Include deregistered on-premises instances in the resulting list.<br>- `Registered`: Include registered on-premises instances in the resulting list. |
| `tagFilters` | list<[TagFilter](shapes-2.md#tagfilter)> | no |  | The on-premises instance tags that are used to restrict the on-premises instance names returned. |
| `nextToken` | string | no |  | An identifier returned from the previous list on-premises instances call. It can be used to return the next set of on-premises instances in the list. |

Response (`ListOnPremisesInstancesOutput`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `instanceNames` | list<string> |  | The list of matching on-premises instance names. |
| `nextToken` | string |  | If a large amount of information is returned, an identifier is also returned. It can be used in a subsequent list on-premises instances call to return the next set of on-premises instances in the list. |

Errors: [`InvalidNextTokenException`](shapes-1.md#invalidnexttokenexception), [`InvalidRegistrationStatusException`](shapes-1.md#invalidregistrationstatusexception), [`InvalidTagFilterException`](shapes-1.md#invalidtagfilterexception)

### `ListTagsForResource`

- Returns a list of tags for the resource identified by a specified Amazon Resource Name (ARN). Tags are used to organize and categorize your CodeDeploy resources.
- HTTP: `POST /` with `X-Amz-Target: CodeDeploy_20141006.ListTagsForResource`
- CLI: `aws deploy list-tags-for-resource`
- boto3: `list_tags_for_resource` (client `codedeploy`)
- IAM actions: `codedeploy:ListTagsForResource`

Request (`ListTagsForResourceInput`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `ResourceArn` | string | yes | length 1..1011 | The ARN of a CodeDeploy resource. `ListTagsForResource` returns all the tags associated with the resource that is identified by the `ResourceArn`. |
| `NextToken` | string | no |  | An identifier returned from the previous `ListTagsForResource` call. It can be used to return the next set of applications in the list. |

Response (`ListTagsForResourceOutput`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `Tags` | list<[Tag](shapes-2.md#tag)> |  | A list of tags returned by `ListTagsForResource`. The tags are associated with the resource identified by the input `ResourceArn` parameter. |
| `NextToken` | string |  | If a large amount of information is returned, an identifier is also returned. It can be used in a subsequent list application revisions call to return the next set of application revisions in the list. |

Errors: [`ArnNotSupportedException`](shapes-1.md#arnnotsupportedexception), [`InvalidArnException`](shapes-1.md#invalidarnexception), [`ResourceArnRequiredException`](shapes-2.md#resourcearnrequiredexception)

### `PutLifecycleEventHookExecutionStatus`

- Sets the result of a Lambda validation function. The function validates lifecycle hooks during a deployment that uses the Lambda or Amazon ECS compute platform. For Lambda deployments, the available lifecycle hooks are `BeforeAllowTraffic` and `AfterAllowTraffic`. For Amazon ECS deployments, the available lifecycle hooks are `BeforeInstall`, `AfterInstall`, `AfterAllowTestTraffic`, `BeforeAllowTraffic`, and `AfterAllowTraffic`. Lambda validation functions return `Succeeded` or `Failed`. For more information, see [AppSpec 'hooks' Section for an Lambda Deployment](https://docs.aws.amazon.com/codedeploy/latest/userguide/reference-appspec-file-structure-hooks.html#appspec-hooks-lambda) and [AppSpec 'hooks' Section for an Amazon ECS Deployment](https://docs.aws.amazon.com/codedeploy/latest/userguide/reference-appspec-file-structure-hooks.html#appspec-hooks-ecs).
- HTTP: `POST /` with `X-Amz-Target: CodeDeploy_20141006.PutLifecycleEventHookExecutionStatus`
- CLI: `aws deploy put-lifecycle-event-hook-execution-status`
- boto3: `put_lifecycle_event_hook_execution_status` (client `codedeploy`)
- IAM actions: `codedeploy:CreateCloudFormationDeployment`, `codedeploy:PutLifecycleEventHookExecutionStatus`

Request (`PutLifecycleEventHookExecutionStatusInput`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `deploymentId` | string | no |  | The unique ID of a deployment. Pass this ID to a Lambda function that validates a deployment lifecycle event. |
| `lifecycleEventHookExecutionId` | string | no |  | The execution ID of a deployment's lifecycle hook. A deployment lifecycle hook is specified in the `hooks` section of the AppSpec file. |
| `status` | [LifecycleEventStatus](shapes-1.md#lifecycleeventstatus) | no |  | The result of a Lambda function that validates a deployment lifecycle event. The values listed in Valid Values are valid for lifecycle statuses in general; however, only `Succeeded` and `Failed` can be passed successfully in your API call. |

Response (`PutLifecycleEventHookExecutionStatusOutput`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `lifecycleEventHookExecutionId` | string |  | The execution ID of the lifecycle event hook. A hook is specified in the `hooks` section of the deployment's AppSpec file. |

Errors: [`DeploymentDoesNotExistException`](shapes-1.md#deploymentdoesnotexistexception), [`DeploymentIdRequiredException`](shapes-1.md#deploymentidrequiredexception), [`InvalidDeploymentIdException`](shapes-1.md#invaliddeploymentidexception), [`InvalidLifecycleEventHookExecutionIdException`](shapes-1.md#invalidlifecycleeventhookexecutionidexception), [`InvalidLifecycleEventHookExecutionStatusException`](shapes-1.md#invalidlifecycleeventhookexecutionstatusexception), [`LifecycleEventAlreadyCompletedException`](shapes-1.md#lifecycleeventalreadycompletedexception), [`UnsupportedActionForDeploymentTypeException`](shapes-2.md#unsupportedactionfordeploymenttypeexception)

### `RegisterApplicationRevision`

- Registers with CodeDeploy a revision for the specified application.
- HTTP: `POST /` with `X-Amz-Target: CodeDeploy_20141006.RegisterApplicationRevision`
- CLI: `aws deploy register-application-revision`
- boto3: `register_application_revision` (client `codedeploy`)
- IAM actions: `codedeploy:RegisterApplicationRevision`

Request (`RegisterApplicationRevisionInput`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `applicationName` | string | yes | length 1..100; pattern `^[A-Za-z0-9+=,.@_-]*$` | The name of an CodeDeploy application associated with the user or Amazon Web Services account. |
| `description` | string | no |  | A comment about the revision. |
| `revision` | [RevisionLocation](shapes-2.md#revisionlocation) | yes |  | Information about the application revision to register, including type and location. |

Response: none

Errors: [`ApplicationDoesNotExistException`](shapes-1.md#applicationdoesnotexistexception), [`ApplicationNameRequiredException`](shapes-1.md#applicationnamerequiredexception), [`DescriptionTooLongException`](shapes-1.md#descriptiontoolongexception), [`InvalidApplicationNameException`](shapes-1.md#invalidapplicationnameexception), [`InvalidRevisionException`](shapes-1.md#invalidrevisionexception), [`RevisionRequiredException`](shapes-2.md#revisionrequiredexception)

### `RegisterOnPremisesInstance`

- Registers an on-premises instance.<br>Note:<br>Only one IAM ARN (an IAM session ARN or IAM user ARN) is supported in the request. You cannot use both.
- HTTP: `POST /` with `X-Amz-Target: CodeDeploy_20141006.RegisterOnPremisesInstance`
- CLI: `aws deploy register-on-premises-instance`
- boto3: `register_on_premises_instance` (client `codedeploy`)
- IAM actions: `codedeploy:RegisterOnPremisesInstance`

Request (`RegisterOnPremisesInstanceInput`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `instanceName` | string | yes |  | The name of the on-premises instance to register. |
| `iamSessionArn` | string | no |  | The ARN of the IAM session to associate with the on-premises instance. |
| `iamUserArn` | string | no |  | The ARN of the user to associate with the on-premises instance. |

Response: none

Errors: [`IamArnRequiredException`](shapes-1.md#iamarnrequiredexception), [`IamSessionArnAlreadyRegisteredException`](shapes-1.md#iamsessionarnalreadyregisteredexception), [`IamUserArnAlreadyRegisteredException`](shapes-1.md#iamuserarnalreadyregisteredexception), [`IamUserArnRequiredException`](shapes-1.md#iamuserarnrequiredexception), [`InstanceNameAlreadyRegisteredException`](shapes-1.md#instancenamealreadyregisteredexception), [`InstanceNameRequiredException`](shapes-1.md#instancenamerequiredexception), [`InvalidIamSessionArnException`](shapes-1.md#invalidiamsessionarnexception), [`InvalidIamUserArnException`](shapes-1.md#invalidiamuserarnexception), [`InvalidInstanceNameException`](shapes-1.md#invalidinstancenameexception), [`MultipleIamArnsProvidedException`](shapes-2.md#multipleiamarnsprovidedexception)

### `RemoveTagsFromOnPremisesInstances`

- Removes one or more tags from one or more on-premises instances.
- HTTP: `POST /` with `X-Amz-Target: CodeDeploy_20141006.RemoveTagsFromOnPremisesInstances`
- CLI: `aws deploy remove-tags-from-on-premises-instances`
- boto3: `remove_tags_from_on_premises_instances` (client `codedeploy`)
- IAM actions: `codedeploy:RemoveTagsFromOnPremisesInstances`

Request (`RemoveTagsFromOnPremisesInstancesInput`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `tags` | list<[Tag](shapes-2.md#tag)> | yes |  | The tag key-value pairs to remove from the on-premises instances. |
| `instanceNames` | list<string> | yes |  | The names of the on-premises instances from which to remove tags. |

Response: none

Errors: [`InstanceLimitExceededException`](shapes-1.md#instancelimitexceededexception), [`InstanceNameRequiredException`](shapes-1.md#instancenamerequiredexception), [`InstanceNotRegisteredException`](shapes-1.md#instancenotregisteredexception), [`InvalidInstanceNameException`](shapes-1.md#invalidinstancenameexception), [`InvalidTagException`](shapes-1.md#invalidtagexception), [`TagLimitExceededException`](shapes-2.md#taglimitexceededexception), [`TagRequiredException`](shapes-2.md#tagrequiredexception)

### `SkipWaitTimeForInstanceTermination`

- Deprecated: This operation is deprecated, use ContinueDeployment with DeploymentWaitType instead.
- In a blue/green deployment, overrides any specified wait time and starts terminating instances immediately after the traffic routing is complete.
- HTTP: `POST /` with `X-Amz-Target: CodeDeploy_20141006.SkipWaitTimeForInstanceTermination`
- CLI: not listed in the AWS CLI v2 command reference (2.44.8)
- boto3: `skip_wait_time_for_instance_termination` (client `codedeploy`)
- IAM actions: `codedeploy:SkipWaitTimeForInstanceTermination`

Request (`SkipWaitTimeForInstanceTerminationInput`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `deploymentId` | string | no |  | The unique ID of a blue/green deployment for which you want to skip the instance termination wait time. |

Response: none

Errors: [`DeploymentAlreadyCompletedException`](shapes-1.md#deploymentalreadycompletedexception), [`DeploymentDoesNotExistException`](shapes-1.md#deploymentdoesnotexistexception), [`DeploymentIdRequiredException`](shapes-1.md#deploymentidrequiredexception), [`DeploymentNotStartedException`](shapes-1.md#deploymentnotstartedexception), [`InvalidDeploymentIdException`](shapes-1.md#invaliddeploymentidexception), [`UnsupportedActionForDeploymentTypeException`](shapes-2.md#unsupportedactionfordeploymenttypeexception)

### `StopDeployment`

- Attempts to stop an ongoing deployment, or a deployment that is waiting to start.
- HTTP: `POST /` with `X-Amz-Target: CodeDeploy_20141006.StopDeployment`
- CLI: `aws deploy stop-deployment`
- boto3: `stop_deployment` (client `codedeploy`)
- IAM actions: `codedeploy:CreateCloudFormationDeployment`, `codedeploy:StopDeployment`

Request (`StopDeploymentInput`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `deploymentId` | string | yes |  | The unique ID of a deployment. |
| `autoRollbackEnabled` | boolean | no |  | Indicates, when a deployment is stopped, whether instances that have been updated should be rolled back to the previous version of the application revision. |

Response (`StopDeploymentOutput`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `status` | [StopStatus](shapes-2.md#stopstatus) |  | The status of the stop deployment operation:<br>- Pending: The stop operation is pending.<br>- Succeeded: The stop operation was successful. |
| `statusMessage` | string |  | An accompanying status message. |

Errors: [`DeploymentAlreadyCompletedException`](shapes-1.md#deploymentalreadycompletedexception), [`DeploymentDoesNotExistException`](shapes-1.md#deploymentdoesnotexistexception), [`DeploymentGroupDoesNotExistException`](shapes-1.md#deploymentgroupdoesnotexistexception), [`DeploymentIdRequiredException`](shapes-1.md#deploymentidrequiredexception), [`InvalidDeploymentIdException`](shapes-1.md#invaliddeploymentidexception), [`UnsupportedActionForDeploymentTypeException`](shapes-2.md#unsupportedactionfordeploymenttypeexception)

### `TagResource`

- Associates the list of tags in the input `Tags` parameter with the resource identified by the `ResourceArn` input parameter.
- HTTP: `POST /` with `X-Amz-Target: CodeDeploy_20141006.TagResource`
- CLI: `aws deploy tag-resource`
- boto3: `tag_resource` (client `codedeploy`)
- IAM actions: `codedeploy:TagResource`

Request (`TagResourceInput`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `ResourceArn` | string | yes | length 1..1011 | The ARN of a resource, such as a CodeDeploy application or deployment group. |
| `Tags` | list<[Tag](shapes-2.md#tag)> | yes |  | A list of tags that `TagResource` associates with a resource. The resource is identified by the `ResourceArn` input parameter. |

Response (`TagResourceOutput`):

(no members)

Errors: [`ApplicationDoesNotExistException`](shapes-1.md#applicationdoesnotexistexception), [`ArnNotSupportedException`](shapes-1.md#arnnotsupportedexception), [`DeploymentConfigDoesNotExistException`](shapes-1.md#deploymentconfigdoesnotexistexception), [`DeploymentGroupDoesNotExistException`](shapes-1.md#deploymentgroupdoesnotexistexception), [`InvalidArnException`](shapes-1.md#invalidarnexception), [`InvalidTagsToAddException`](shapes-1.md#invalidtagstoaddexception), [`ResourceArnRequiredException`](shapes-2.md#resourcearnrequiredexception), [`TagRequiredException`](shapes-2.md#tagrequiredexception)

### `UntagResource`

- Disassociates a resource from a list of tags. The resource is identified by the `ResourceArn` input parameter. The tags are identified by the list of keys in the `TagKeys` input parameter.
- HTTP: `POST /` with `X-Amz-Target: CodeDeploy_20141006.UntagResource`
- CLI: `aws deploy untag-resource`
- boto3: `untag_resource` (client `codedeploy`)
- IAM actions: `codedeploy:UntagResource`

Request (`UntagResourceInput`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `ResourceArn` | string | yes | length 1..1011 | The Amazon Resource Name (ARN) that specifies from which resource to disassociate the tags with the keys in the `TagKeys` input parameter. |
| `TagKeys` | list<string> | yes |  | A list of keys of `Tag` objects. The `Tag` objects identified by the keys are disassociated from the resource specified by the `ResourceArn` input parameter. |

Response (`UntagResourceOutput`):

(no members)

Errors: [`ApplicationDoesNotExistException`](shapes-1.md#applicationdoesnotexistexception), [`ArnNotSupportedException`](shapes-1.md#arnnotsupportedexception), [`DeploymentConfigDoesNotExistException`](shapes-1.md#deploymentconfigdoesnotexistexception), [`DeploymentGroupDoesNotExistException`](shapes-1.md#deploymentgroupdoesnotexistexception), [`InvalidArnException`](shapes-1.md#invalidarnexception), [`InvalidTagsToAddException`](shapes-1.md#invalidtagstoaddexception), [`ResourceArnRequiredException`](shapes-2.md#resourcearnrequiredexception), [`TagRequiredException`](shapes-2.md#tagrequiredexception)

### `UpdateApplication`

- Changes the name of an application.
- HTTP: `POST /` with `X-Amz-Target: CodeDeploy_20141006.UpdateApplication`
- CLI: `aws deploy update-application`
- boto3: `update_application` (client `codedeploy`)
- IAM actions: `codedeploy:UpdateApplication`

Request (`UpdateApplicationInput`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `applicationName` | string | no | length 1..100; pattern `^[A-Za-z0-9+=,.@_-]*$` | The current name of the application you want to change. |
| `newApplicationName` | string | no | length 1..100; pattern `^[A-Za-z0-9+=,.@_-]*$` | The new name to give the application. |

Response: none

Errors: [`ApplicationAlreadyExistsException`](shapes-1.md#applicationalreadyexistsexception), [`ApplicationDoesNotExistException`](shapes-1.md#applicationdoesnotexistexception), [`ApplicationNameRequiredException`](shapes-1.md#applicationnamerequiredexception), [`InvalidApplicationNameException`](shapes-1.md#invalidapplicationnameexception)

### `UpdateDeploymentGroup`

- Changes information about a deployment group.
- HTTP: `POST /` with `X-Amz-Target: CodeDeploy_20141006.UpdateDeploymentGroup`
- CLI: `aws deploy update-deployment-group`
- boto3: `update_deployment_group` (client `codedeploy`)
- IAM actions: `codedeploy:UpdateDeploymentGroup`, `iam:PassRole`

Request (`UpdateDeploymentGroupInput`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `applicationName` | string | yes | length 1..100; pattern `^[A-Za-z0-9+=,.@_-]*$` | The application name that corresponds to the deployment group to update. |
| `currentDeploymentGroupName` | string | yes | length 1..100; pattern `^[A-Za-z0-9+=,.@_-]*$` | The current name of the deployment group. |
| `newDeploymentGroupName` | string | no | length 1..100; pattern `^[A-Za-z0-9+=,.@_-]*$` | The new name of the deployment group, if you want to change it. |
| `deploymentConfigName` | string | no | length 1..100; pattern `^[A-Za-z0-9+=,.@_-]*$` | The replacement deployment configuration name to use, if you want to change it. |
| `ec2TagFilters` | list<[EC2TagFilter](shapes-1.md#ec2tagfilter)> | no |  | The replacement set of Amazon EC2 tags on which to filter, if you want to change them. To keep the existing tags, enter their names. To remove tags, do not enter any tag names. |
| `onPremisesInstanceTagFilters` | list<[TagFilter](shapes-2.md#tagfilter)> | no |  | The replacement set of on-premises instance tags on which to filter, if you want to change them. To keep the existing tags, enter their names. To remove tags, do not enter any tag names. |
| `autoScalingGroups` | list<string> | no |  | The replacement list of Auto Scaling groups to be included in the deployment group, if you want to change them.<br>- To keep the Auto Scaling groups, enter their names or do not specify this parameter.<br>- To remove Auto Scaling groups, specify a non-null empty list of Auto Scaling group names to detach all CodeDeploy-managed Auto Scaling lifecycle hooks. For examples, see [Amazon EC2 instances in an Amazon EC2 Auto Scaling group fail to launch and receive the error "Heartbeat Timeout"](https://docs.aws.amazon.com/codedeploy/latest/userguide/troubleshooting-auto-scaling.html#troubleshooting-auto-scaling-heartbeat) in the CodeDeploy User Guide. |
| `serviceRoleArn` | string | no |  | A replacement ARN for the service role, if you want to change it. |
| `triggerConfigurations` | list<[TriggerConfig](shapes-2.md#triggerconfig)> | no |  | Information about triggers to change when the deployment group is updated. For examples, see [Edit a Trigger in a CodeDeploy Deployment Group](https://docs.aws.amazon.com/codedeploy/latest/userguide/how-to-notify-edit.html) in the CodeDeploy User Guide. |
| `alarmConfiguration` | [AlarmConfiguration](shapes-1.md#alarmconfiguration) | no |  | Information to add or change about Amazon CloudWatch alarms when the deployment group is updated. |
| `autoRollbackConfiguration` | [AutoRollbackConfiguration](shapes-1.md#autorollbackconfiguration) | no |  | Information for an automatic rollback configuration that is added or changed when a deployment group is updated. |
| `outdatedInstancesStrategy` | [OutdatedInstancesStrategy](shapes-2.md#outdatedinstancesstrategy) | no |  | Indicates what happens when new Amazon EC2 instances are launched mid-deployment and do not receive the deployed application revision.<br>If this option is set to `UPDATE` or is unspecified, CodeDeploy initiates one or more 'auto-update outdated instances' deployments to apply the deployed application revision to the new Amazon EC2 instances.<br>If this option is set to `IGNORE`, CodeDeploy does not initiate a deployment to update the new Amazon EC2 instances. This may result in instances having different revisions. |
| `deploymentStyle` | [DeploymentStyle](shapes-1.md#deploymentstyle) | no |  | Information about the type of deployment, either in-place or blue/green, you want to run and whether to route deployment traffic behind a load balancer. |
| `blueGreenDeploymentConfiguration` | [BlueGreenDeploymentConfiguration](shapes-1.md#bluegreendeploymentconfiguration) | no |  | Information about blue/green deployment options for a deployment group. |
| `loadBalancerInfo` | [LoadBalancerInfo](shapes-2.md#loadbalancerinfo) | no |  | Information about the load balancer used in a deployment. |
| `ec2TagSet` | [EC2TagSet](shapes-1.md#ec2tagset) | no |  | Information about groups of tags applied to on-premises instances. The deployment group includes only Amazon EC2 instances identified by all the tag groups. |
| `ecsServices` | list<[ECSService](shapes-1.md#ecsservice)> | no |  | The target Amazon ECS services in the deployment group. This applies only to deployment groups that use the Amazon ECS compute platform. A target Amazon ECS service is specified as an Amazon ECS cluster and service name pair using the format `<clustername>:<servicename>`. |
| `onPremisesTagSet` | [OnPremisesTagSet](shapes-2.md#onpremisestagset) | no |  | Information about an on-premises instance tag set. The deployment group includes only on-premises instances identified by all the tag groups. |
| `ec2DeploymentOptions` | [EC2DeploymentOptions](shapes-1.md#ec2deploymentoptions) | no |  |  |
| `deploymentQueue` | [DeploymentQueue](shapes-2.md#deploymentqueue) | no |  | Information about deployment queuing for the deployment group. |
| `terminationHookEnabled` | boolean | no |  | This parameter only applies if you are using CodeDeploy with Amazon EC2 Auto Scaling. For more information, see [Integrating CodeDeploy with Amazon EC2 Auto Scaling](https://docs.aws.amazon.com/codedeploy/latest/userguide/integrations-aws-auto-scaling.html) in the CodeDeploy User Guide.<br>Set `terminationHookEnabled` to `true` to have CodeDeploy install a termination hook into your Auto Scaling group when you update a deployment group. When this hook is installed, CodeDeploy will perform termination deployments.<br>For information about termination deployments, see [Enabling termination deployments during Auto Scaling scale-in events](https://docs.aws.amazon.com/codedeploy/latest/userguide/integrations-aws-auto-scaling.html#integrations-aws-auto-scaling-behaviors-hook-enable) in the CodeDeploy User Guide.<br>For more information about Auto Scaling scale-in events, see the [Scale in](https://docs.aws.amazon.com/autoscaling/ec2/userguide/ec2-auto-scaling-lifecycle.html#as-lifecycle-scale-in) topic in the Amazon EC2 Auto Scaling User Guide. |

Response (`UpdateDeploymentGroupOutput`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `hooksNotCleanedUp` | list<[AutoScalingGroup](shapes-1.md#autoscalinggroup)> |  | If the output contains no data, and the corresponding deployment group contained at least one Auto Scaling group, CodeDeploy successfully removed all corresponding Auto Scaling lifecycle event hooks from the Amazon Web Services account. If the output contains data, CodeDeploy could not remove some Auto Scaling lifecycle event hooks from the Amazon Web Services account. |

Errors: [`AlarmsLimitExceededException`](shapes-1.md#alarmslimitexceededexception), [`ApplicationDoesNotExistException`](shapes-1.md#applicationdoesnotexistexception), [`ApplicationNameRequiredException`](shapes-1.md#applicationnamerequiredexception), [`DeploymentConfigDoesNotExistException`](shapes-1.md#deploymentconfigdoesnotexistexception), [`DeploymentGroupAlreadyExistsException`](shapes-1.md#deploymentgroupalreadyexistsexception), [`DeploymentGroupDoesNotExistException`](shapes-1.md#deploymentgroupdoesnotexistexception), [`DeploymentGroupNameRequiredException`](shapes-1.md#deploymentgroupnamerequiredexception), [`ECSServiceMappingLimitExceededException`](shapes-1.md#ecsservicemappinglimitexceededexception), [`InvalidAlarmConfigException`](shapes-1.md#invalidalarmconfigexception), [`InvalidApplicationNameException`](shapes-1.md#invalidapplicationnameexception), [`InvalidAutoRollbackConfigException`](shapes-1.md#invalidautorollbackconfigexception), [`InvalidAutoScalingGroupException`](shapes-1.md#invalidautoscalinggroupexception), [`InvalidAutoScalingGroupProcessToSuspendException`](shapes-1.md#invalidautoscalinggroupprocesstosuspendexception), [`InvalidBlueGreenDeploymentConfigurationException`](shapes-1.md#invalidbluegreendeploymentconfigurationexception), [`InvalidDeploymentConfigNameException`](shapes-1.md#invaliddeploymentconfignameexception), [`InvalidDeploymentGroupNameException`](shapes-1.md#invaliddeploymentgroupnameexception), [`InvalidDeploymentStyleException`](shapes-1.md#invaliddeploymentstyleexception), [`InvalidEC2TagCombinationException`](shapes-1.md#invalidec2tagcombinationexception), [`InvalidEC2TagException`](shapes-1.md#invalidec2tagexception), [`InvalidECSServiceException`](shapes-1.md#invalidecsserviceexception), [`InvalidInputException`](shapes-1.md#invalidinputexception), [`InvalidLoadBalancerInfoException`](shapes-1.md#invalidloadbalancerinfoexception), [`InvalidOnPremisesTagCombinationException`](shapes-1.md#invalidonpremisestagcombinationexception), [`InvalidRoleException`](shapes-1.md#invalidroleexception), [`InvalidTagException`](shapes-1.md#invalidtagexception), [`InvalidTargetGroupPairException`](shapes-1.md#invalidtargetgrouppairexception), [`InvalidTrafficRoutingConfigurationException`](shapes-1.md#invalidtrafficroutingconfigurationexception), [`InvalidTriggerConfigException`](shapes-1.md#invalidtriggerconfigexception), [`LifecycleHookLimitExceededException`](shapes-1.md#lifecyclehooklimitexceededexception), [`TagSetListLimitExceededException`](shapes-2.md#tagsetlistlimitexceededexception), [`ThrottlingException`](shapes-2.md#throttlingexception), [`TriggerTargetsLimitExceededException`](shapes-2.md#triggertargetslimitexceededexception)

## Notes

- Source: https://github.com/aws/api-models-aws/blob/2db75858fb106a3570a7f936172e785c7b2f12c1/models/codedeploy/service/2014-10-06/codedeploy-2014-10-06.json (api-models-aws commit `2db75858fb106a3570a7f936172e785c7b2f12c1`, 2026-12-23). Generated from the Smithy JSON AST; descriptions are the model's `smithy.api#documentation` converted from HTML (paragraphs and list items joined with `<br>`).
- Deprecated: the operation `BatchGetDeploymentInstances` is marked deprecated in the Smithy model (`smithy.api#deprecated`, message "This operation is deprecated, use BatchGetDeploymentTargets instead.").
- Deprecated: the operation `GetDeploymentInstance` is marked deprecated in the Smithy model (`smithy.api#deprecated`, message "This operation is deprecated, use GetDeploymentTarget instead.").
- Deprecated: the operation `ListDeploymentInstances` is marked deprecated in the Smithy model (`smithy.api#deprecated`, message "This operation is deprecated, use ListDeploymentTargets instead.").
- Deprecated: the operation `SkipWaitTimeForInstanceTermination` is marked deprecated in the Smithy model (`smithy.api#deprecated`, message "This operation is deprecated, use ContinueDeployment with DeploymentWaitType instead.").
- Mentions deprecation: the model description of the operation `BatchGetDeploymentTargets` says "Returns an array of one or more targets associated with a deployment. This method works with all compute types and should be used instead of the deprecated BatchGetDeploymentInstances. The maximum number of targets that can be returned is 25." (no `smithy.api#deprecated` trait; the text may refer to another item or to a status value, so read it for what is deprecated).
- Source: https://docs.aws.amazon.com/service-authorization/latest/reference/list_codedeploy.html (Service Authorization Reference, retrieved 2026-12-26 as the Markdown twin https://docs.aws.amazon.com/service-authorization/latest/reference/full.md; CC BY-SA 4.0). IAM actions are the "IAM action" entries of the operation in the section "API operations defined by ..."; "not listed" means the documentation does not map the operation.
- Source: https://github.com/boto/botocore/blob/93adfcc4416bbc214dd719b54710844bd8b16394/botocore/data/codedeploy/2014-10-06/service-2.json (botocore 1.45.8: tag object `8b3527426eb0010989a84c5932a38b68700aa79c`, commit `93adfcc4416bbc214dd719b54710844bd8b16394`; Apache-2.0). boto3 method names are botocore's `xform_name(operation, "_")` for operations present in that file.
- Not published: none for this service. The Service Authorization Reference JSON is used only for a local cross-check (it states no license); it maps no operation that the documentation leaves unmapped.
- Source: https://docs.aws.amazon.com/cli/latest/reference/deploy/index.html (AWS CLI v2 command reference 2.44.8, retrieved 2026-12-26). CLI commands are shown only when the reference lists them.

## Related

- [README](README.md)
