---
source: https://github.com/aws/api-models-aws/blob/5f67801665323ce243c208079783ed895324e99a/models/arc-region-switch/service/2022-07-26/arc-region-switch-2022-07-26.json
---

# ARC - Region switch data types (arc-region-switch)

## Signature / Usage

Structures, unions, enums and errors referenced by the operations of `arc-region-switch`.

Snippet taken from https://github.com/aws/api-models-aws/blob/5f67801665323ce243c208079783ed895324e99a/models/arc-region-switch/service/2022-07-26/arc-region-switch-2022-07-26.json#L2110-L2120 (shape `DocumentDbUngracefulBehavior`, lines 2110-2120 of the model file, verbatim):

```json
    "com.amazonaws.arcregionswitch#DocumentDbUngracefulBehavior": {
      "type": "enum",
      "members": {
        "FAILOVER": {
          "target": "smithy.api#Unit",
          "traits": {
            "smithy.api#enumValue": "failover"
          }
        }
      }
    },
```

## Options / Props

### AbbreviatedExecution

- Kind: structure
- A summarized representation of a plan execution. This structure contains key information about an execution without all the detailed step data.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `planArn` | string | yes | pattern `^arn:aws[a-zA-Z-]*:arc-region-switch::[0-9]{12}:plan/([a-zA-Z0-9](?:[a-zA-Z0-9-]{0,30}[a-zA-Z0-9])?):([a-z0-9]{6})$` | The Amazon Resource Name (ARN) of the plan. |
| `executionId` | string | yes |  | The execution identifier of a plan execution. |
| `version` | string | no |  | The version for the plan. |
| `updatedAt` | timestamp | no |  | The timestamp when the plan execution was last updated. |
| `comment` | string | no |  | An optional comment about the plan execution. |
| `startTime` | timestamp | yes |  | The timestamp when the plan execution was started. |
| `endTime` | timestamp | no |  | The timestamp when the plan execution was ended. |
| `mode` | [ExecutionMode](shapes-1.md#executionmode) | yes |  | The plan execution mode. Valid values are `graceful`, for graceful executions, or `ungraceful`, for ungraceful executions. |
| `executionState` | [ExecutionState](shapes-1.md#executionstate) | yes |  | The plan execution state. Provides the state of a plan execution, for example, In Progress or Paused by Operator. |
| `executionAction` | [ExecutionAction](shapes-1.md#executionaction) | yes |  | The plan execution action. Valid values are `activate`, to activate an Amazon Web Services Region, or `deactivate`, to deactivate a Region. |
| `executionRegion` | string | yes |  | The Amazon Web Services Region for a plan execution. |
| `recoveryExecutionId` | string | no |  | The unique identifier of the most recent recovery execution. Required when starting a post-recovery execution. |
| `actualRecoveryTime` | string | no | pattern `^P(?!$)(\d+Y)?(\d+M)?(\d+D)?(T(?=\d)(\d+H)?(\d+M)?(\d+S)?)?$` | The actual recovery time that Region switch calculates for a plan execution. Actual recovery time includes the time for the plan to run added to the time elapsed until the application health alarms that you've specified are healthy again. |

### AbbreviatedPlan

- Kind: structure
- A summarized representation of a Region switch plan. This structure contains key information about a plan without all the detailed workflow and step data.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `arn` | string | yes | pattern `^arn:aws[a-zA-Z-]*:arc-region-switch::[0-9]{12}:plan/([a-zA-Z0-9](?:[a-zA-Z0-9-]{0,30}[a-zA-Z0-9])?):([a-z0-9]{6})$` | The Amazon Resource Name (ARN) of the Region switch plan. |
| `owner` | string | yes | pattern `^\d{12}$` | The owner of a Region switch plan. |
| `name` | string | yes | length 1..32; pattern `^[a-zA-Z0-9](?:[a-zA-Z0-9-]{0,30}[a-zA-Z0-9])?$` | The name of a Region switch plan. |
| `regions` | list<string> | yes | length 2..2 | The Amazon Web Services Region specified for a Region switch plan. |
| `recoveryApproach` | [RecoveryApproach](shapes-1.md#recoveryapproach) | yes |  | The recovery approach for a Region switch plan, which can be active/active (activeActive) or active/passive (activePassive). |
| `primaryRegion` | string | no | pattern `^[a-z]{2}-[a-z-]+-\d+$` | The primary Region for a plan. |
| `version` | string | no |  | The version for the plan. |
| `updatedAt` | timestamp | no |  | The timestamp when the plan execution was last updated. |
| `description` | string | no |  | The description of a Region switch plan. |
| `executionRole` | string | no |  | The execution role is a way to categorize a Region switch plan. |
| `activePlanExecution` | string | no |  | Specifies if this is the active plan execution at this time. |
| `recoveryTimeObjectiveMinutes` | integer | no | range 1..10080 | The recovery time objective that you've specified. |

### AccessDeniedException

- Kind: structure (error, client, HTTP 403)
- You do not have sufficient access to perform this action.<br>HTTP Status Code: 403

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `message` | string | yes |  |  |

### AlarmCondition

- Kind: enum

| Value | Description |
|---|---|
| `red` |  |
| `green` |  |

### AlarmType

- Kind: enum

| Value | Description |
|---|---|
| `applicationHealth` |  |
| `trigger` |  |

### Approval

- Kind: enum

| Value | Description |
|---|---|
| `approve` |  |
| `decline` |  |

### ArcRoutingControlConfiguration

- Kind: structure
- Configuration for ARC routing controls used in a Region switch plan. Routing controls are simple on/off switches that you can use to shift traffic away from an impaired Region.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `timeoutMinutes` | integer | no | range 1..; model default `60` | The timeout value specified for the configuration. |
| `crossAccountRole` | string | no | pattern `^arn:aws[a-zA-Z0-9-]*:iam::[0-9]{12}:role/.+$` | The cross account role for the configuration. |
| `externalId` | string | no |  | The external ID (secret key) for the configuration. |
| `regionAndRoutingControls` | map<string, list<[ArcRoutingControlState](shapes-1.md#arcroutingcontrolstate)>> | yes |  | The Region and ARC routing controls for the configuration. |

### ArcRoutingControlState

- Kind: structure
- Represents the state of an ARC routing control.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `routingControlArn` | string | yes |  | The Amazon Resource Name (ARN) of a routing control. |
| `state` | [RoutingControlStateChange](shapes-1.md#routingcontrolstatechange) | yes |  | The state of an ARC routing control, On or Off. |

### Asg

- Kind: structure
- Configuration for an Amazon EC2 Auto Scaling group used in a Region switch plan.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `crossAccountRole` | string | no | pattern `^arn:aws[a-zA-Z0-9-]*:iam::[0-9]{12}:role/.+$` | The cross account role for the configuration. |
| `externalId` | string | no |  | The external ID (secret key) for the configuration. |
| `arn` | string | no | pattern `^arn:aws[a-zA-Z-]*:autoscaling:[a-z0-9-]+:\d{12}:autoScalingGroup:[0-9a-f]{8}-[0-9a-f]{4}-[0-9a-f]{4}-[0-9a-f]{4}-[0-9a-f]{12}:autoScalingGroupName/[\S\s]{1,255}$` | The Amazon Resource Name (ARN) of the EC2 Auto Scaling group. |

### AssociatedAlarm

- Kind: structure
- An Amazon CloudWatch alarm associated with a Region switch plan. These alarms can be used to trigger automatic execution of the plan.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `crossAccountRole` | string | no | pattern `^arn:aws[a-zA-Z0-9-]*:iam::[0-9]{12}:role/.+$` | The cross account role for the configuration. |
| `externalId` | string | no |  | The external ID (secret key) for the configuration. |
| `resourceIdentifier` | string | yes |  | The resource identifier for alarms that you associate with a plan. |
| `alarmType` | [AlarmType](shapes-1.md#alarmtype) | yes |  | The alarm type for an associated alarm. An associated CloudWatch alarm can be an application health alarm or a trigger alarm. |

### AuroraProvisionedScalingConfiguration

- Kind: structure
- Configuration for Amazon Aurora provisioned cluster scaling used in a Region switch plan.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `timeoutMinutes` | integer | no | range 1..; model default `60` | The timeout value specified for the configuration. |
| `crossAccountRole` | string | no | pattern `^arn:aws[a-zA-Z0-9-]*:iam::[0-9]{12}:role/.+$` | The cross account role for the configuration. |
| `externalId` | string | no |  | The external ID (secret key) for the configuration. |
| `globalClusterIdentifier` | string | yes | length 1..255; pattern `^[A-Za-z][0-9A-Za-z-:._]*$` | The global cluster identifier for a global database. |
| `regionDatabaseClusterArns` | map<string, string> | yes | length 2..2 | Per-Region configuration that maps each Region to the Aurora database cluster ARN for scaling. |
| `instanceArns` | map<string, string> | yes | length 1..2 | Per-Region configuration that maps each Region to the Aurora database instance ARN for scaling. |

### AuroraServerlessScalingConfiguration

- Kind: structure
- Configuration for Amazon Aurora Serverless scaling used in a Region switch plan.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `timeoutMinutes` | integer | no | range 1..; model default `60` | The timeout value specified for the configuration. |
| `crossAccountRole` | string | no | pattern `^arn:aws[a-zA-Z0-9-]*:iam::[0-9]{12}:role/.+$` | The cross account role for the configuration. |
| `externalId` | string | no |  | The external ID (secret key) for the configuration. |
| `globalClusterIdentifier` | string | yes | length 1..255; pattern `^[A-Za-z][0-9A-Za-z-:._]*$` | The global cluster identifier for a global database. |
| `regionDatabaseClusterArns` | map<string, string> | yes | length 2..2 | Per-Region configuration that maps each Region to the Aurora database cluster ARN for scaling. |
| `targetPercent` | integer | no | model default `100` | The target capacity percentage for Aurora Serverless scaling. |

### ConflictException

- Kind: structure (error, client, HTTP 409)
- The client token was already used with different request parameters. A client token must map to the same parameters for every request. To retry this operation, provide a new client token.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `message` | string | yes |  |  |
| `resourceId` | string | no |  | The identifier of the resource involved in the client token conflict. |
| `resourceType` | string | no |  | The type of the resource involved in the client token conflict. |

### CustomActionLambdaConfiguration

- Kind: structure
- Configuration for Amazon Web Services Lambda functions that perform custom actions during a Region switch.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `timeoutMinutes` | integer | no | range 1..; model default `60` | The timeout value specified for the configuration. |
| `lambdas` | list<[Lambdas](shapes-1.md#lambdas)> | yes | length 1..2 | The Amazon Web Services Lambda functions for the execution block. |
| `retryIntervalMinutes` | float | yes |  | The retry interval specified. |
| `regionToRun` | [RegionToRunIn](shapes-1.md#regiontorunin) | yes |  | The Amazon Web Services Region for the function to run in. For recovery workflows use `activatingRegion` or `deactivatingRegion`. For post-recovery workflows, use `activeRegion` (the Region with customer traffic) or `inactiveRegion` (the Region with no customer traffic). |
| `ungraceful` | [LambdaUngraceful](shapes-1.md#lambdaungraceful) | no |  | The settings for ungraceful execution. |

### DocumentDbConfiguration

- Kind: structure
- Configuration for Amazon DocumentDB global clusters used in a Region switch plan.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `timeoutMinutes` | integer | no | range 1..; model default `60` | The timeout value specified for the configuration. |
| `crossAccountRole` | string | no | pattern `^arn:aws[a-zA-Z0-9-]*:iam::[0-9]{12}:role/.+$` | The cross account role for the configuration. |
| `externalId` | string | no |  | The external ID (secret key) for the configuration. |
| `behavior` | [DocumentDbDefaultBehavior](shapes-1.md#documentdbdefaultbehavior) | yes | model default `"switchoverOnly"` | The behavior for a global cluster, that is, only allow switchover or also allow failover. |
| `ungraceful` | [DocumentDbUngraceful](shapes-1.md#documentdbungraceful) | no |  | The settings for ungraceful execution. |
| `globalClusterIdentifier` | string | yes | pattern `^[A-Za-z][0-9A-Za-z-:._]*$` | The global cluster identifier for a DocumentDB global cluster. |
| `databaseClusterArns` | list<string> | yes |  | The database cluster Amazon Resource Names (ARNs) for a DocumentDB global cluster. |

### DocumentDbDefaultBehavior

- Kind: enum

| Value | Description |
|---|---|
| `switchoverOnly` |  |
| `failover` |  |

### DocumentDbUngraceful

- Kind: structure
- Configuration for handling failures when performing operations on DocumentDB global clusters.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `ungraceful` | [DocumentDbUngracefulBehavior](shapes-1.md#documentdbungracefulbehavior) | no |  | The settings for ungraceful execution. |

### DocumentDbUngracefulBehavior

- Kind: enum

| Value | Description |
|---|---|
| `failover` |  |

### Ec2AsgCapacityIncreaseConfiguration

- Kind: structure
- Configuration for increasing the capacity of Amazon EC2 Auto Scaling groups during a Region switch.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `timeoutMinutes` | integer | no | range 1..; model default `60` | The timeout value specified for the configuration. |
| `asgs` | list<[Asg](shapes-1.md#asg)> | yes | length 2..2 | The EC2 Auto Scaling groups for the configuration. |
| `ungraceful` | [Ec2Ungraceful](shapes-1.md#ec2ungraceful) | no |  | The settings for ungraceful execution. |
| `targetPercent` | integer | no | model default `100` | The target percentage that you specify for EC2 Auto Scaling groups. The default is 100. |
| `capacityMonitoringApproach` | [Ec2AsgCapacityMonitoringApproach](shapes-1.md#ec2asgcapacitymonitoringapproach) | no | model default `"sampledMaxInLast24Hours"` | The monitoring approach that you specify EC2 Auto Scaling groups for the configuration. |
| `waitELBTargetGroupHealthy` | [WaitELBTargetGroupHealthy](shapes-1.md#waitelbtargetgrouphealthy) | no |  | If enabled, the step completes only after each attached ELB target group reports a healthy target count that matches the group's new desired capacity calculated in the step. |

### Ec2AsgCapacityMonitoringApproach

- Kind: enum

| Value | Description |
|---|---|
| `sampledMaxInLast24Hours` |  |
| `autoscalingMaxInLast24Hours` |  |

### Ec2Ungraceful

- Kind: structure
- Configuration for handling failures when performing operations on EC2 resources.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `minimumSuccessPercentage` | integer | yes | range 0..99 | The minimum success percentage that you specify for EC2 Auto Scaling groups. |

### EcsCapacityIncreaseConfiguration

- Kind: structure
- The configuration for an Amazon Web Services ECS capacity increase.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `timeoutMinutes` | integer | no | range 1..; model default `60` | The timeout value specified for the configuration. |
| `services` | list<[Service](shapes-1.md#service)> | yes | length 2..2 | The services specified for the configuration. |
| `ungraceful` | [EcsUngraceful](shapes-1.md#ecsungraceful) | no |  | The settings for ungraceful execution. |
| `targetPercent` | integer | no | model default `100` | The target percentage specified for the configuration. The default is 100. |
| `capacityMonitoringApproach` | [EcsCapacityMonitoringApproach](shapes-1.md#ecscapacitymonitoringapproach) | no | model default `"sampledMaxInLast24Hours"` | The monitoring approach specified for the configuration, for example, `Most_Recent`. |
| `waitELBTargetGroupHealthy` | [WaitELBTargetGroupHealthy](shapes-1.md#waitelbtargetgrouphealthy) | no |  | If enabled, the step completes only after each attached ELB target group reports a healthy target count that matches the service's new desired task count calculated in the step. |

### EcsCapacityMonitoringApproach

- Kind: enum

| Value | Description |
|---|---|
| `sampledMaxInLast24Hours` |  |
| `containerInsightsMaxInLast24Hours` |  |

### EcsUngraceful

- Kind: structure
- The settings for ungraceful execution.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `minimumSuccessPercentage` | integer | yes | range 0..99 | The minimum success percentage specified for the configuration. |

### EksCapacityMonitoringApproach

- Kind: enum

| Value | Description |
|---|---|
| `sampledMaxInLast24Hours` |  |

### EksCluster

- Kind: structure
- The Amazon Web Services EKS cluster execution block configuration.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `crossAccountRole` | string | no | pattern `^arn:aws[a-zA-Z0-9-]*:iam::[0-9]{12}:role/.+$` | The cross account role for the configuration. |
| `externalId` | string | no |  | The external ID (secret key) for the configuration. |
| `clusterArn` | string | yes | pattern `^arn:aws[a-zA-Z-]*:eks:[a-z0-9-]+:\d{12}:cluster/[a-zA-Z0-9][a-zA-Z0-9-_]{0,99}$` | The Amazon Resource Name (ARN) of an Amazon Web Services EKS cluster. |

### EksResourceScalingConfiguration

- Kind: structure
- The Amazon Web Services EKS resource scaling configuration.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `timeoutMinutes` | integer | no | range 1..; model default `60` | The timeout value specified for the configuration. |
| `kubernetesResourceType` | [KubernetesResourceType](shapes-1.md#kubernetesresourcetype) | yes |  | The Kubernetes resource type for the configuration. |
| `scalingResources` | list<map<string, map<string, [KubernetesScalingResource](shapes-1.md#kubernetesscalingresource)>>> | no | length 1.. | The scaling resources for the configuration. |
| `eksClusters` | list<[EksCluster](shapes-1.md#ekscluster)> | no | length 2.. | The clusters for the configuration. |
| `ungraceful` | [EksResourceScalingUngraceful](shapes-1.md#eksresourcescalingungraceful) | no |  | The settings for ungraceful execution. |
| `targetPercent` | integer | no | range 1..; model default `100` | The target percentage for the configuration. The default is 100. |
| `capacityMonitoringApproach` | [EksCapacityMonitoringApproach](shapes-1.md#ekscapacitymonitoringapproach) | no | model default `"sampledMaxInLast24Hours"` | The monitoring approach for the configuration, that is, whether it was sampled in the last 24 hours or autoscaled in the last 24 hours. |

### EksResourceScalingUngraceful

- Kind: structure
- The ungraceful settings for Amazon Web Services EKS resource scaling.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `minimumSuccessPercentage` | integer | yes | range 0..99 | The minimum success percentage for the configuration. |

### EvaluationStatus

- Kind: enum

| Value | Description |
|---|---|
| `passed` |  |
| `actionRequired` |  |
| `pendingEvaluation` |  |
| `unknown` |  |

### EventSourceMapping

- Kind: structure
- The Amazon Web Services Lambda event source mapping configuration, containing the resource ARN and optional cross-account configuration.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `crossAccountRole` | string | no | pattern `^arn:aws[a-zA-Z0-9-]*:iam::[0-9]{12}:role/.+$` | The cross account role for the configuration. |
| `externalId` | string | no |  | The external ID (secret key) for the configuration. |
| `arn` | string | yes | pattern `^arn:aws[a-zA-Z-]*:lambda:[a-z0-9-]+:\d{12}:event-source-mapping:[0-9a-fA-F]{8}-[0-9a-fA-F]{4}-[0-9a-fA-F]{4}-[0-9a-fA-F]{4}-[0-9a-fA-F]{12}$` | The Amazon Resource Name (ARN) of the Lambda event source mapping. |

### EventSourceMappingAction

- Kind: enum

| Value | Description |
|---|---|
| `enable` |  |
| `disable` |  |

### ExecutionAction

- Kind: enum

| Value | Description |
|---|---|
| `activate` |  |
| `deactivate` |  |
| `postRecovery` |  |

### ExecutionApprovalConfiguration

- Kind: structure
- Configuration for approval steps in a Region switch plan execution. Approval steps require manual intervention before the execution can proceed.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `timeoutMinutes` | integer | no | range 1..; model default `60` | The timeout value specified for the configuration. |
| `approvalRole` | string | yes |  | The IAM approval role for the configuration. |

### ExecutionBlockConfiguration

- Kind: union
- Execution block configurations for a workflow in a Region switch plan. An execution block represents a specific type of action to perform during a Region switch.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `customActionLambdaConfig` | [CustomActionLambdaConfiguration](shapes-1.md#customactionlambdaconfiguration) | no |  | An Amazon Web Services Lambda execution block. |
| `ec2AsgCapacityIncreaseConfig` | [Ec2AsgCapacityIncreaseConfiguration](shapes-1.md#ec2asgcapacityincreaseconfiguration) | no |  | An EC2 Auto Scaling group execution block. |
| `executionApprovalConfig` | [ExecutionApprovalConfiguration](shapes-1.md#executionapprovalconfiguration) | no |  | A manual approval execution block. |
| `arcRoutingControlConfig` | [ArcRoutingControlConfiguration](shapes-1.md#arcroutingcontrolconfiguration) | no |  | An ARC routing control execution block. |
| `globalAuroraConfig` | [GlobalAuroraConfiguration](shapes-1.md#globalauroraconfiguration) | no |  | An Aurora Global Database execution block. |
| `parallelConfig` | [ParallelExecutionBlockConfiguration](shapes-1.md#parallelexecutionblockconfiguration) | no |  | A parallel configuration execution block. |
| `regionSwitchPlanConfig` | [RegionSwitchPlanConfiguration](shapes-1.md#regionswitchplanconfiguration) | no |  | A Region switch plan execution block. |
| `ecsCapacityIncreaseConfig` | [EcsCapacityIncreaseConfiguration](shapes-1.md#ecscapacityincreaseconfiguration) | no |  | The capacity increase specified for the configuration. |
| `eksResourceScalingConfig` | [EksResourceScalingConfiguration](shapes-1.md#eksresourcescalingconfiguration) | no |  | An Amazon Web Services EKS resource scaling execution block. |
| `route53HealthCheckConfig` | [Route53HealthCheckConfiguration](shapes-1.md#route53healthcheckconfiguration) | no |  | The Amazon Route 53 health check configuration. |
| `documentDbConfig` | [DocumentDbConfiguration](shapes-1.md#documentdbconfiguration) | no |  |  |
| `rdsPromoteReadReplicaConfig` | [RdsPromoteReadReplicaConfiguration](shapes-1.md#rdspromotereadreplicaconfiguration) | no |  | An Amazon RDS promote read replica execution block. |
| `rdsCreateCrossRegionReadReplicaConfig` | [RdsCreateCrossRegionReplicaConfiguration](shapes-1.md#rdscreatecrossregionreplicaconfiguration) | no |  | An Amazon RDS create cross-Region replica execution block. |
| `lambdaEventSourceMappingConfig` | [LambdaEventSourceMappingConfiguration](shapes-1.md#lambdaeventsourcemappingconfiguration) | no |  | A Lambda event source mapping execution block. |
| `auroraServerlessScalingConfig` | [AuroraServerlessScalingConfiguration](shapes-1.md#auroraserverlessscalingconfiguration) | no |  | An Aurora Serverless scaling execution block. |
| `auroraProvisionedScalingConfig` | [AuroraProvisionedScalingConfiguration](shapes-1.md#auroraprovisionedscalingconfiguration) | no |  | An Aurora provisioned cluster scaling execution block. |
| `neptuneGlobalDatabaseConfig` | [NeptuneGlobalDatabaseConfiguration](shapes-1.md#neptuneglobaldatabaseconfiguration) | no |  | A Neptune global database execution block. |
| `rdsSwitchoverReadReplicaConfig` | [RdsSwitchoverReadReplicaConfiguration](shapes-1.md#rdsswitchoverreadreplicaconfiguration) | no |  | An Amazon RDS switchover read replica execution block. |
| `ssmSendCommandConfig` | [SsmSendCommandConfiguration](shapes-1.md#ssmsendcommandconfiguration) | no |  | Specifies an AWS Systems Manager `SendCommand` execution block. |

### ExecutionBlockType

- Kind: enum

| Value | Description |
|---|---|
| `CustomActionLambda` |  |
| `ManualApproval` |  |
| `AuroraGlobalDatabase` |  |
| `EC2AutoScaling` |  |
| `ARCRoutingControl` |  |
| `ARCRegionSwitchPlan` |  |
| `Parallel` |  |
| `ECSServiceScaling` |  |
| `EKSResourceScaling` |  |
| `Route53HealthCheck` |  |
| `DocumentDb` |  |
| `RdsPromoteReadReplica` |  |
| `RdsCreateCrossRegionReplica` |  |
| `LambdaEventSourceMapping` |  |
| `AuroraServerlessScaling` |  |
| `AuroraProvisionedScaling` |  |
| `NeptuneGlobalDatabase` |  |
| `RdsSwitchoverReadReplica` |  |
| `SSMSendCommand` |  |

### ExecutionEvent

- Kind: structure
- Represents an event that occurred during a plan execution. These events provide a detailed timeline of the execution process.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `timestamp` | timestamp | no |  | The timestamp for an execution event. |
| `type` | [ExecutionEventType](shapes-1.md#executioneventtype) | no |  | The type of an execution event. |
| `stepName` | string | no |  | The step name for an execution event. |
| `executionBlockType` | [ExecutionBlockType](shapes-1.md#executionblocktype) | no |  | The execution block type for an execution event. |
| `resources` | list<string> | no |  | The resources for an execution event. |
| `error` | string | no |  | Errors for an execution event. |
| `description` | string | no |  | The description for an execution event. |
| `eventId` | string | yes |  | The event ID for an execution event. |
| `previousEventId` | string | no |  | The event ID of the previous execution event. |

### ExecutionEventType

- Kind: enum

| Value | Description |
|---|---|
| `unknown` |  |
| `executionPending` |  |
| `executionStarted` |  |
| `executionSucceeded` |  |
| `executionFailed` |  |
| `executionPausing` |  |
| `executionPaused` |  |
| `executionCanceling` |  |
| `executionCanceled` |  |
| `executionPendingApproval` |  |
| `executionBehaviorChangedToUngraceful` |  |
| `executionBehaviorChangedToGraceful` |  |
| `executionPendingChildPlanManualApproval` |  |
| `executionSuccessMonitoringApplicationHealth` |  |
| `stepStarted` |  |
| `stepUpdate` |  |
| `stepSucceeded` |  |
| `stepFailed` |  |
| `stepSkipped` |  |
| `stepPausedByError` |  |
| `stepPausedByOperator` |  |
| `stepCanceled` |  |
| `stepPendingApproval` |  |
| `stepExecutionBehaviorChangedToUngraceful` |  |
| `stepPendingApplicationHealthMonitor` |  |
| `planEvaluationWarning` |  |

### ExecutionMode

- Kind: enum

| Value | Description |
|---|---|
| `graceful` |  |
| `ungraceful` |  |

### ExecutionState

- Kind: enum

| Value | Description |
|---|---|
| `inProgress` |  |
| `pausedByFailedStep` |  |
| `pausedByOperator` |  |
| `completed` |  |
| `completedWithExceptions` |  |
| `canceled` |  |
| `planExecutionTimedOut` |  |
| `pendingManualApproval` |  |
| `failed` |  |
| `pending` |  |
| `completedMonitoringApplicationHealth` |  |

### FailedReportErrorCode

- Kind: enum

| Value | Description |
|---|---|
| `insufficientPermissions` |  |
| `invalidResource` |  |
| `configurationError` |  |

### FailedReportOutput

- Kind: structure
- Information about a report generation that failed.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `errorCode` | [FailedReportErrorCode](shapes-1.md#failedreporterrorcode) | no |  | The error code for the failed report generation. |
| `errorMessage` | string | no |  | The error message for the failed report generation. |

### GeneratedReport

- Kind: structure
- Information about a generated execution report.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `reportGenerationTime` | timestamp | no |  | The timestamp when the report was generated. |
| `reportOutput` | [ReportOutput](shapes-1.md#reportoutput) | no |  | The output location or cause of a failure in report generation. |

### GlobalAuroraConfiguration

- Kind: structure
- Configuration for Amazon Aurora global databases used in a Region switch plan.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `timeoutMinutes` | integer | no | range 1..; model default `60` | The timeout value specified for the configuration. |
| `crossAccountRole` | string | no | pattern `^arn:aws[a-zA-Z0-9-]*:iam::[0-9]{12}:role/.+$` | The cross account role for the configuration. |
| `externalId` | string | no |  | The external ID (secret key) for the configuration. |
| `behavior` | [GlobalAuroraDefaultBehavior](shapes-1.md#globalauroradefaultbehavior) | yes | model default `"switchoverOnly"` | The default behavior for the Aurora global database execution block. Valid values:<br>- `switchoverOnly` - Calls `SwitchoverGlobalCluster` for a zero-data-loss switchover during graceful execution.<br>- `failover` - Calls `FailoverGlobalCluster` with `AllowDataLoss` set to `true`. This operation might cause data loss, including during graceful execution. |
| `ungraceful` | [GlobalAuroraUngraceful](shapes-1.md#globalauroraungraceful) | no |  | The behavior to use when the plan runs in ungraceful mode. If you omit this value, Region switch uses the value of `behavior`. |
| `globalClusterIdentifier` | string | yes | length 1..255; pattern `^[A-Za-z][0-9A-Za-z-:._]*$` | The global cluster identifier for a global database. |
| `databaseClusterArns` | list<string> | yes |  | The database cluster Amazon Resource Names (ARNs) for a global database. |

### GlobalAuroraDefaultBehavior

- Kind: enum

| Value | Description |
|---|---|
| `switchoverOnly` |  |
| `failover` |  |

### GlobalAuroraUngraceful

- Kind: structure
- Configuration for an Aurora global database execution block in ungraceful mode.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `ungraceful` | [GlobalAuroraUngracefulBehavior](shapes-1.md#globalauroraungracefulbehavior) | no |  | The ungraceful behavior. The only valid value is `failover`, which calls `FailoverGlobalCluster` with `AllowDataLoss` set to `true` and might cause data loss. |

### GlobalAuroraUngracefulBehavior

- Kind: enum

| Value | Description |
|---|---|
| `failover` |  |

### IllegalArgumentException

- Kind: structure (error, client, HTTP 400)
- The request processing has an invalid argument.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `message` | string | yes |  |  |

### IllegalStateException

- Kind: structure (error, client, HTTP 400)
- The operation failed because the current state of the resource doesn't allow the operation to proceed.<br>HTTP Status Code: 400

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `message` | string | yes |  |  |

### InternalServerException

- Kind: structure (error, server, HTTP 500)
- The request processing has failed because of an unknown error, exception, or failure.<br>HTTP Status Code: 500

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `message` | string | yes |  |  |

### KubernetesResourceType

- Kind: structure
- Defines the type of Kubernetes resource to scale in an Amazon EKS cluster.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `apiVersion` | string | yes |  | The API version type for the Kubernetes resource. |
| `kind` | string | yes |  | The kind for the Kubernetes resource. |

### KubernetesScalingResource

- Kind: structure
- Defines a Kubernetes resource to scale in an Amazon EKS cluster.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `namespace` | string | yes | pattern `^[a-z0-9][a-z0-9-]{0,61}[a-z0-9]$` | The namespace for the Kubernetes resource. |
| `name` | string | yes |  | The name for the Kubernetes resource. |
| `hpaName` | string | no |  | The hpaname for the Kubernetes resource. |

### LambdaEventSourceMappingConfiguration

- Kind: structure
- Configuration for Amazon Web Services Lambda event source mappings used in a Region switch plan.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `timeoutMinutes` | integer | no | range 1..; model default `60` | The timeout value specified for the configuration. |
| `action` | [EventSourceMappingAction](shapes-1.md#eventsourcemappingaction) | yes |  | The action to take - whether to `enable` or `disable` an event source mapping. |
| `regionEventSourceMappings` | map<string, [EventSourceMapping](shapes-1.md#eventsourcemapping)> | yes | length 1..2 | Per-region configuration for which Lambda event source mapping to enable or disable when activating or deactivating a region. |
| `ungraceful` | [LambdaEventSourceMappingUngraceful](shapes-1.md#lambdaeventsourcemappingungraceful) | no |  | The settings for ungraceful execution. |

### LambdaEventSourceMappingUngraceful

- Kind: structure
- Specifies whether to skip enabling or disabling an event source mapping during an ungraceful execution.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `behavior` | [LambdaEventSourceMappingUngracefulBehavior](shapes-1.md#lambdaeventsourcemappingungracefulbehavior) | no | model default `"skip"` | Set to `skip` to skip executing this event source mapping step during an ungraceful execution. |

### LambdaEventSourceMappingUngracefulBehavior

- Kind: enum

| Value | Description |
|---|---|
| `skip` |  |

### LambdaUngraceful

- Kind: structure
- Configuration for handling failures when invoking Lambda functions.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `behavior` | [LambdaUngracefulBehavior](shapes-1.md#lambdaungracefulbehavior) | no | model default `"skip"` | The ungraceful behavior for a Lambda function, which must be set to `skip`. |

### LambdaUngracefulBehavior

- Kind: enum

| Value | Description |
|---|---|
| `skip` |  |

### Lambdas

- Kind: structure
- Configuration for Amazon Web Services Lambda functions used in a Region switch plan.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `crossAccountRole` | string | no | pattern `^arn:aws[a-zA-Z0-9-]*:iam::[0-9]{12}:role/.+$` | The cross account role for the configuration. |
| `externalId` | string | no |  | The external ID (secret key) for the configuration. |
| `arn` | string | no |  | The Amazon Resource Name (ARN) of the Lambda function. |
| `payload` | string | no | length 1..786432; sensitive | The JSON payload to send to the Lambda function invocation. If you don't specify a payload, Region switch invokes the function with only the execution metadata.<br>If you provide a JSON object, Region switch merges execution metadata keys (`InvokedBy`, `PlanArn`, `ExecutionId`, `StepName`) into the top level. If one of your keys has the same name as a metadata key, your key takes precedence.<br>If you provide any other JSON type (string, number, boolean, or array), Region switch forwards it to the Lambda function unchanged, without adding metadata. |

### MinimalWorkflow

- Kind: structure
- A simplified representation of a workflow in a Region switch plan.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `action` | [ExecutionAction](shapes-1.md#executionaction) | no |  | The action for a minimal workflow, which can be Activate or Deactivate. |
| `name` | string | no |  | The name for a minimal workflow |

### NeptuneDefaultBehavior

- Kind: enum

| Value | Description |
|---|---|
| `switchoverOnly` |  |
| `failover` |  |

### NeptuneGlobalDatabaseConfiguration

- Kind: structure
- Configuration for Amazon Neptune global databases used in a Region switch plan.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `timeoutMinutes` | integer | no | range 1..; model default `60` | The timeout value specified for the configuration. |
| `crossAccountRole` | string | no | pattern `^arn:aws[a-zA-Z0-9-]*:iam::[0-9]{12}:role/.+$` | The cross account role for the configuration. |
| `externalId` | string | no |  | The external ID (secret key) for the configuration. |
| `behavior` | [NeptuneDefaultBehavior](shapes-1.md#neptunedefaultbehavior) | yes | model default `"switchoverOnly"` | The behavior for a global database, that is, only allow switchover or also allow failover. |
| `ungraceful` | [NeptuneUngraceful](shapes-1.md#neptuneungraceful) | no |  | The settings for ungraceful execution. |
| `globalClusterIdentifier` | string | yes | length 1..63; pattern `^[A-Za-z][0-9A-Za-z-]*$` | The global cluster identifier for a Neptune global database. |
| `regionDatabaseClusterArns` | map<string, string> | yes | length 2..2 | The database cluster Amazon Resource Names (ARNs) for a Neptune global database. |

### NeptuneUngraceful

- Kind: structure
- Configuration for handling failures when performing operations on Neptune global databases.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `ungraceful` | [NeptuneUngracefulBehavior](shapes-1.md#neptuneungracefulbehavior) | no |  | The settings for ungraceful execution. |

### NeptuneUngracefulBehavior

- Kind: enum

| Value | Description |
|---|---|
| `failover` |  |

### ParallelExecutionBlockConfiguration

- Kind: structure
- Configuration for steps that should be executed in parallel during a Region switch.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `steps` | list<[Step](shapes-1.md#step)> | yes |  | The steps for a parallel execution block. |

### Plan

- Kind: structure
- Represents a Region switch plan. A plan defines the steps required to shift traffic from one Amazon Web Services Region to another.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `arn` | string | yes | pattern `^arn:aws[a-zA-Z-]*:arc-region-switch::[0-9]{12}:plan/([a-zA-Z0-9](?:[a-zA-Z0-9-]{0,30}[a-zA-Z0-9])?):([a-z0-9]{6})$` | The Amazon Resource Name (ARN) of the plan. |
| `description` | string | no |  | The description for a plan. |
| `workflows` | list<[Workflow](shapes-1.md#workflow)> | yes |  | The workflows for a plan. |
| `executionRole` | string | yes | pattern `^arn:aws[a-zA-Z0-9-]*:iam::[0-9]{12}:role/.+$` | The execution role for a plan. |
| `recoveryTimeObjectiveMinutes` | integer | no | range 1..10080 | The recovery time objective for a plan. |
| `associatedAlarms` | map<string, [AssociatedAlarm](shapes-1.md#associatedalarm)> | no |  | The associated application health alarms for a plan. |
| `triggers` | list<[Trigger](shapes-1.md#trigger)> | no |  | The triggers for a plan. |
| `reportConfiguration` | [ReportConfiguration](shapes-1.md#reportconfiguration) | no |  | The report configuration for a plan. |
| `serviceQuotaChecksEnabled` | boolean | no |  | Indicates whether service quota checks are enabled for the Region switch plan. When enabled, Region switch compares the applied service quota values across the plan's Amazon Web Services Regions and creates a warning when a quota in one Region is lower than the value required for the matching resource in another Region. Service quota checks are advisory and don't prevent you from creating, evaluating, or executing a plan. |
| `name` | string | yes | length 1..32; pattern `^[a-zA-Z0-9](?:[a-zA-Z0-9-]{0,30}[a-zA-Z0-9])?$` | The name for a plan. |
| `regions` | list<string> | yes | length 2..2 | The Amazon Web Services Regions for a plan. |
| `recoveryApproach` | [RecoveryApproach](shapes-1.md#recoveryapproach) | yes |  | The recovery approach for a Region switch plan, which can be active/active (activeActive) or active/passive (activePassive). |
| `primaryRegion` | string | no | pattern `^[a-z]{2}-[a-z-]+-\d+$` | The primary Region for a plan. |
| `owner` | string | yes | pattern `^\d{12}$` | The owner of a plan. |
| `version` | string | no |  | The version for the plan. |
| `updatedAt` | timestamp | no |  | The timestamp when the plan was last updated. |

### RdsCreateCrossRegionReplicaConfiguration

- Kind: structure
- Configuration for creating an Amazon RDS cross-Region read replica during post-recovery in a Region switch.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `timeoutMinutes` | integer | no | range 1..; model default `60` | The timeout value specified for the configuration. |
| `crossAccountRole` | string | no | pattern `^arn:aws[a-zA-Z0-9-]*:iam::[0-9]{12}:role/.+$` | The cross-account role for the configuration. |
| `externalId` | string | no |  | The external ID (secret key) for the configuration. |
| `dbInstanceArnMap` | map<string, string> | yes |  | A map of database instance ARNs for each Region in the plan. |

### RdsPromoteReadReplicaConfiguration

- Kind: structure
- Configuration for promoting an Amazon RDS read replica to a standalone database instance during a Region switch.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `timeoutMinutes` | integer | no | range 1..; model default `60` | The timeout value specified for the configuration. |
| `crossAccountRole` | string | no | pattern `^arn:aws[a-zA-Z0-9-]*:iam::[0-9]{12}:role/.+$` | The cross-account role for the configuration. |
| `externalId` | string | no |  | The external ID (secret key) for the configuration. |
| `dbInstanceArnMap` | map<string, string> | yes |  | A map of database instance ARNs for each Region in the plan. |

### RdsSwitchoverReadReplicaConfiguration

- Kind: structure
- Configuration for switching over an Amazon RDS read replica to become the new primary database instance during a Region switch.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `timeoutMinutes` | integer | no | range 1..; model default `60` | The timeout value specified for the configuration. |
| `crossAccountRole` | string | no | pattern `^arn:aws[a-zA-Z0-9-]*:iam::[0-9]{12}:role/.+$` | The cross-account role for the configuration. |
| `externalId` | string | no |  | The external ID (secret key) for the configuration. |
| `dbInstanceArnMap` | map<string, string> | yes |  | A map of database instance ARNs for each Region in the plan. |
| `ungraceful` | [RdsUngraceful](shapes-1.md#rdsungraceful) | no |  | The ungraceful execution settings for the configuration. |

### RdsUngraceful

- Kind: structure
- The ungraceful execution settings for an Amazon RDS switchover read replica execution block.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `ungraceful` | [RdsUngracefulBehavior](shapes-1.md#rdsungracefulbehavior) | no |  | The ungraceful behavior to perform if switching to ungraceful execution. |

### RdsUngracefulBehavior

- Kind: enum
- The ungraceful behavior for an Amazon RDS switchover read replica, that is, promote the read replica to a standalone primary.

| Value | Description |
|---|---|
| `promoteReadReplica` |  |

### RecoveryApproach

- Kind: enum

| Value | Description |
|---|---|
| `activeActive` |  |
| `activePassive` |  |

### RegionSwitchPlanConfiguration

- Kind: structure
- Configuration for nested Region switch plans. This allows one Region switch plan to trigger another plan as part of its execution.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `crossAccountRole` | string | no | pattern `^arn:aws[a-zA-Z0-9-]*:iam::[0-9]{12}:role/.+$` | The cross account role for the configuration. |
| `externalId` | string | no |  | The external ID (secret key) for the configuration. |
| `arn` | string | yes | pattern `^arn:aws[a-zA-Z-]*:arc-region-switch::[0-9]{12}:plan/([a-zA-Z0-9](?:[a-zA-Z0-9-]{0,30}[a-zA-Z0-9])?):([a-z0-9]{6})$` | The Amazon Resource Name (ARN) of the plan configuration. |

### RegionToRunIn

- Kind: enum

| Value | Description |
|---|---|
| `activatingRegion` |  |
| `deactivatingRegion` |  |
| `activeRegion` |  |
| `inactiveRegion` |  |

### ReportConfiguration

- Kind: structure
- Configuration for automatic report generation for plan executions. When configured, Region switch automatically generates a report after each plan execution that includes execution events, plan configuration, and CloudWatch alarm states.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `reportOutput` | list<[ReportOutputConfiguration](shapes-1.md#reportoutputconfiguration)> | no | length 1..1 | The output configuration for the report. |

### ReportOutput

- Kind: union
- The output location or cause of a failure in report generation.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `s3ReportOutput` | [S3ReportOutput](shapes-1.md#s3reportoutput) | no |  | Information about a report delivered to Amazon S3. |
| `failedReportOutput` | [FailedReportOutput](shapes-1.md#failedreportoutput) | no |  | The details about a failed report generation. |

### ReportOutputConfiguration

- Kind: union
- Configuration for report output destinations used in a Region switch plan.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `s3Configuration` | [S3ReportOutputConfiguration](shapes-1.md#s3reportoutputconfiguration) | no |  | Configuration for delivering reports to an Amazon S3 bucket. |

### ResourceNotFoundException

- Kind: structure (error, client, HTTP 404)
- The specified resource was not found.<br>HTTP Status Code: 404

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `message` | string | yes |  |  |

### ResourceWarning

- Kind: structure
- Represents a warning about a resource in a Region switch plan.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `workflow` | [MinimalWorkflow](shapes-1.md#minimalworkflow) | no |  | The workflow for the resource warning. |
| `version` | string | yes |  | The version for the resource warning. |
| `stepName` | string | no |  | The name of the step for the resource warning. |
| `resourceArn` | string | no |  | The Amazon Resource Name (ARN) of the resource. |
| `warningStatus` | [ResourceWarningStatus](shapes-1.md#resourcewarningstatus) | yes |  | The status of the resource warning. |
| `warningUpdatedTime` | timestamp | yes |  | The timestamp when the warning was last updated. |
| `warningMessage` | string | yes |  | The warning message about what needs to be corrected. |

### ResourceWarningStatus

- Kind: enum

| Value | Description |
|---|---|
| `active` |  |
| `resolved` |  |

### RetryableConflictException

- Kind: structure (error, client, HTTP 409)
- The request conflicted with a concurrent modification of the same resource and did not take effect.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `message` | string | yes |  |  |
| `resourceId` | string | no |  | The identifier of the resource involved in the concurrent modification. |
| `resourceType` | string | no |  | The type of the resource involved in the concurrent modification. |

### Route53HealthCheck

- Kind: structure
- The Amazon Route 53 health check.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `hostedZoneId` | string | yes | length 1..32 | The Amazon Route 53 health check hosted zone ID. |
| `recordName` | string | yes | length 1..1024 | The Amazon Route 53 record name. |
| `healthCheckId` | string | no | length 1..64 | The Amazon Route 53 health check ID. |
| `status` | [Route53HealthCheckStatus](shapes-1.md#route53healthcheckstatus) | no |  | The Amazon Route 53 health check status. |
| `region` | string | yes | pattern `^[a-z]{2}-[a-z-]+-\d+$` | The Amazon Route 53 Region. |

### Route53HealthCheckConfiguration

- Kind: structure
- The Amazon Route 53 health check configuration.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `timeoutMinutes` | integer | no | range 1..; model default `60` | The Amazon Route 53 health check configuration time out (in minutes). |
| `crossAccountRole` | string | no | pattern `^arn:aws[a-zA-Z0-9-]*:iam::[0-9]{12}:role/.+$` | The cross account role for the configuration. |
| `externalId` | string | no |  | The external ID (secret key) for the configuration. |
| `hostedZoneId` | string | yes | length 1..32 | The Amazon Route 53 health check configuration hosted zone ID. |
| `recordName` | string | yes | length 1..1024 | The Amazon Route 53 health check configuration record name. |
| `recordSets` | list<[Route53ResourceRecordSet](shapes-1.md#route53resourcerecordset)> | no |  | The Amazon Route 53 health check configuration record sets. |

### Route53HealthCheckStatus

- Kind: enum

| Value | Description |
|---|---|
| `healthy` |  |
| `unhealthy` |  |
| `unknown` |  |

### Route53ResourceRecordSet

- Kind: structure
- The Amazon Route 53 record set.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `recordSetIdentifier` | string | no | length 1..1024 | The Amazon Route 53 record set identifier. |
| `region` | string | no | pattern `^[a-z]{2}-[a-z-]+-\d+$` | The Amazon Route 53 record set Region. |

### RoutingControlStateChange

- Kind: enum

| Value | Description |
|---|---|
| `On` |  |
| `Off` |  |

### S3ReportOutput

- Kind: structure
- Information about a report delivered to Amazon S3.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `s3ObjectKey` | string | no |  | The S3 object key where the generated report is stored. |

### S3ReportOutputConfiguration

- Kind: structure
- Configuration for delivering generated reports to an Amazon S3 bucket.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `bucketPath` | string | no | length 3..512; pattern `^(?:s3://)?[a-z0-9][a-z0-9-]{1,61}[a-z0-9](?:/[^/ ][^/]*)*/?$` | The S3 bucket name and optional prefix where reports are stored. Format: bucket-name or bucket-name/prefix. |
| `bucketOwner` | string | no | pattern `^\d{12}$` | The Amazon Web Services account ID that owns the S3 bucket. Required to ensure the bucket is still owned by the same expected owner at generation time. |

### Service

- Kind: structure
- The service for a cross account role.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `crossAccountRole` | string | no | pattern `^arn:aws[a-zA-Z0-9-]*:iam::[0-9]{12}:role/.+$` | The cross account role for a service. |
| `externalId` | string | no |  | The external ID (secret key) for the service. |
| `clusterArn` | string | no | pattern `^arn:aws[a-zA-Z-]*:ecs:[a-z0-9-]+:\d{12}:cluster/[a-zA-Z0-9_-]{1,255}$` | The cluster Amazon Resource Name (ARN) for a service. |
| `serviceArn` | string | no | pattern `^arn:aws[a-zA-Z-]*:ecs:[a-z0-9-]+:\d{12}:service/[a-zA-Z0-9_-]+/[a-zA-Z0-9_-]{1,255}$` | The Amazon Resource Name (ARN) for a service. |

### ServiceQuotaWarningStatus

- Kind: enum
- The status of a service quota warning. Valid values:<br>`pending` - Region switch submitted a quota increase request that is still open.<br>`denied` - The quota increase request was denied.<br>`insufficientPermissions` - The plan's execution role is missing a permission that service quota checks require.<br>`maxRegionSwitchRequestsExceeded` - Region switch reached its limit on the number of open quota increase requests.<br>`maxAccountRequestsExceeded` - The account reached the maximum number of open quota increase requests.

| Value | Description |
|---|---|
| `pending` |  |
| `denied` |  |
| `insufficientPermissions` |  |
| `maxRegionSwitchRequestsExceeded` |  |
| `maxAccountRequestsExceeded` |  |

### ServiceQuotaWarningSummary

- Kind: structure
- A service quota warning for a plan. Region switch creates a warning when the applied quota value in one Region of a plan is lower than the value for the matching resource in another Region or account in the plan, or when it can't complete a service quota check.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `accountId` | string | yes | pattern `^\d{12}$` | The Amazon Web Services account ID that owns the plan that the warning applies to. |
| `quotaRegion` | string | yes | pattern `^[a-z]{2}-[a-z-]+-\d+$` | The Amazon Web Services Region that the quota applies to. |
| `serviceCode` | string | no |  | The service code of the service that the quota belongs to, as defined in Service Quotas. For example, `ec2`. |
| `quotaCode` | string | no |  | The quota code of the quota that the warning applies to, as defined in Service Quotas. |
| `quotaName` | string | no |  | The name of the quota that the warning applies to, as defined in Service Quotas. |
| `status` | [ServiceQuotaWarningStatus](shapes-1.md#servicequotawarningstatus) | yes |  | The status of the service quota warning. |
| `planArn` | string | yes | pattern `^arn:aws[a-zA-Z-]*:arc-region-switch::[0-9]{12}:plan/([a-zA-Z0-9](?:[a-zA-Z0-9-]{0,30}[a-zA-Z0-9])?):([a-z0-9]{6})$` | The Amazon Resource Name (ARN) of the plan that the warning applies to. |
| `requestId` | string | no |  | The ID of the quota increase request that Region switch submitted, if it submitted one for this quota. |
| `caseId` | string | no |  | The ID of the support case associated with the quota increase request, if Region switch submitted one for this quota. |
| `warningMessage` | string | no |  | A message that describes the service quota warning. |
| `lastCheckedAt` | timestamp | no |  | The time (UTC) when Region switch last checked this quota. |
| `warningCreatedAt` | timestamp | no |  | The time (UTC) when Region switch created this warning. |

### SsmDocumentConfig

- Kind: structure
- The Systems Manager document to run and the managed nodes to target for a single Amazon Web Services Region.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `crossAccountRole` | string | no | pattern `^arn:aws[a-zA-Z0-9-]*:iam::[0-9]{12}:role/.+$` | The cross-account role for the configuration. |
| `externalId` | string | no |  | The external ID (secret key) for the configuration. |
| `documentArn` | string | yes | length 20..256; pattern `^arn:[a-z0-9\-]+:ssm:[a-z0-9\-]+:([0-9]{12})?:document/[a-zA-Z0-9_.\-]+$` | The Amazon Resource Name (ARN) of the Systems Manager document to run. |
| `targets` | list<[SsmTarget](shapes-1.md#ssmtarget)> | yes | length 1..5 | The target filters that Systems Manager resolves to managed nodes when the command runs. To target specific managed nodes, use the `InstanceIds` key. You can specify up to five target filters. |
| `parameters` | map<string, list<string>> | no | length ..30 | The parameters that are passed to this Region's Systems Manager document. You set parameters for each document, so each Region can run its document with its own parameters. |
| `documentVersion` | string | no | length 1..8; pattern `^([$]LATEST\|[$]DEFAULT\|[1-9][0-9]*)$` | The version of the Systems Manager document to run for this Region. When you omit it, Systems Manager runs the document's default version. |

### SsmSendCommandConfiguration

- Kind: structure
- Configuration for an AWS Systems Manager `SendCommand` execution block in a Region switch plan. This execution block runs a Systems Manager document on the managed nodes that you target in each Amazon Web Services Region of the plan.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `timeoutMinutes` | integer | no | range 1..; model default `60` | The timeout value specified for the configuration. |
| `regionDocuments` | map<string, [SsmDocumentConfig](shapes-1.md#ssmdocumentconfig)> | yes | length 1..2 | The Systems Manager document and target configuration for each Amazon Web Services Region in the plan. Provide an entry for each Amazon Web Services Region that you want the command to run in. |
| `retryIntervalMinutes` | float | yes |  | How often, in minutes, Region switch retries the command if it returns a failure. |
| `ungraceful` | [SsmSendCommandUngraceful](shapes-1.md#ssmsendcommandungraceful) | no |  | Specifies the settings that determine how the execution block behaves when the plan runs ungracefully, such as whether to skip the command. |

### SsmSendCommandUngraceful

- Kind: structure
- The ungraceful execution settings for an AWS Systems Manager `SendCommand` execution block.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `behavior` | [SsmSendCommandUngracefulBehavior](shapes-1.md#ssmsendcommandungracefulbehavior) | no |  | Specifies whether to skip running this command during an ungraceful execution. Set to `skip` to skip the command. |

### SsmSendCommandUngracefulBehavior

- Kind: enum
- The ungraceful behavior for an AWS Systems Manager `SendCommand` execution block, which must be set to `skip`.

| Value | Description |
|---|---|
| `skip` |  |

### SsmTarget

- Kind: structure
- A single `SendCommand` target filter, consisting of a target key and the values matched by that key.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `key` | string | yes | length 1..163; pattern `^[\p{L}\p{Z}\p{N}_.:/=\-@]*$` | The target key, such as `tag:Environment` or `InstanceIds`. |
| `values` | list<string> | yes | length 1..50 | The values matched by this target key. Multiple values combine with a logical OR. |

### Step

- Kind: structure
- Represents a step in a Region switch plan workflow. Each step performs a specific action during the Region switch process.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `name` | string | yes |  | The name of a step in a workflow. |
| `description` | string | no |  | The description of a step in a workflow. |
| `executionBlockConfiguration` | [ExecutionBlockConfiguration](shapes-1.md#executionblockconfiguration) | yes |  | The configuration for an execution block in a workflow. |
| `executionBlockType` | [ExecutionBlockType](shapes-1.md#executionblocktype) | yes |  | The type of an execution block in a workflow. |

### StepState

- Kind: structure
- Represents the state of a step in a plan execution.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `name` | string | no |  | The name of a step in a workflow. |
| `status` | [StepStatus](shapes-1.md#stepstatus) | no |  | The status of a step in a workflow. For example, a status might be Completed or Pending Approval. |
| `startTime` | timestamp | no |  | The timestamp when a step started execution. |
| `endTime` | timestamp | no |  | The timestamp when a step endeded execution. |
| `stepMode` | [ExecutionMode](shapes-1.md#executionmode) | no |  | The mode for a step execution. The mode can be Graceful or Ungraceful. |

### StepStatus

- Kind: enum

| Value | Description |
|---|---|
| `notStarted` |  |
| `running` |  |
| `failed` |  |
| `completed` |  |
| `canceled` |  |
| `skipped` |  |
| `pendingApproval` |  |

### Trigger

- Kind: structure
- Defines a condition that can automatically trigger the execution of a Region switch plan.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `description` | string | no |  | The description for a trigger. |
| `targetRegion` | string | yes | pattern `^[a-z]{2}-[a-z-]+-\d+$` | The Amazon Web Services Region for a trigger. |
| `action` | [WorkflowTargetAction](shapes-1.md#workflowtargetaction) | yes |  | The action to perform when the trigger fires. Valid values include `activate` and `deactivate`. |
| `conditions` | list<[TriggerCondition](shapes-1.md#triggercondition)> | yes | length 1..10 | The conditions that must be met for the trigger to fire. |
| `minDelayMinutesBetweenExecutions` | integer | yes |  | The minimum time, in minutes, that must elapse between automatic executions of the plan. |

### TriggerCondition

- Kind: structure
- Defines a condition that must be met for a trigger to fire.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `associatedAlarmName` | string | yes |  | The name of the CloudWatch alarm associated with the condition. |
| `condition` | [AlarmCondition](shapes-1.md#alarmcondition) | yes |  | The condition that must be met. Valid values include `green` and `red`. |

### UpdatePlanExecutionAction

- Kind: enum

| Value | Description |
|---|---|
| `switchToGraceful` |  |
| `switchToUngraceful` |  |
| `pause` |  |
| `resume` |  |

### UpdatePlanExecutionStepAction

- Kind: enum

| Value | Description |
|---|---|
| `switchToUngraceful` |  |
| `skip` |  |

### WaitELBTargetGroupHealthy

- Kind: enum

| Value | Description |
|---|---|
| `enabled` |  |
| `disabled` |  |

### Workflow

- Kind: structure
- Represents a workflow in a Region switch plan. A workflow defines a sequence of steps to execute during a Region switch.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `steps` | list<[Step](shapes-1.md#step)> | no |  | The steps that make up the workflow. |
| `workflowTargetAction` | [WorkflowTargetAction](shapes-1.md#workflowtargetaction) | yes |  | The action that the workflow performs. Valid values include `activate` and `deactivate`. |
| `workflowTargetRegion` | string | no | pattern `^[a-z]{2}-[a-z-]+-\d+$` | The Amazon Web Services Region that the workflow targets. |
| `workflowDescription` | string | no |  | The description of the workflow. |

### WorkflowTargetAction

- Kind: enum

| Value | Description |
|---|---|
| `activate` |  |
| `deactivate` |  |
| `postRecovery` |  |

## Notes

- Source: https://github.com/aws/api-models-aws/blob/5f67801665323ce243c208079783ed895324e99a/models/arc-region-switch/service/2022-07-26/arc-region-switch-2022-07-26.json (api-models-aws commit `5f67801665323ce243c208079783ed895324e99a`, 2026-11-30).

## Related

- [README](README.md)
