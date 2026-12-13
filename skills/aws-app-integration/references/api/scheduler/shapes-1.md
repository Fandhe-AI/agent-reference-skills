---
source: https://github.com/aws/api-models-aws/blob/5f67801665323ce243c208079783ed895324e99a/models/scheduler/service/2021-06-30/scheduler-2021-06-30.json
---

# Amazon EventBridge Scheduler data types (scheduler)

## Signature / Usage

Structures, unions, enums and errors referenced by the operations of `scheduler`.

Snippet taken from https://github.com/aws/api-models-aws/blob/5f67801665323ce243c208079783ed895324e99a/models/scheduler/service/2021-06-30/scheduler-2021-06-30.json#L1558-L1571 (shape `EventBridgePutRawEventsParameters`, lines 1558-1571 of the model file, verbatim):

```json
    "com.amazonaws.scheduler#EventBridgePutRawEventsParameters": {
      "type": "structure",
      "members": {
        "Metadata": {
          "target": "com.amazonaws.scheduler#EventBridgeMetadataMap",
          "traits": {
            "smithy.api#documentation": "<p>Optional metadata key-value pairs you define. Keys must be 1-128 characters and must not contain \"/\".</p>"
          }
        }
      },
      "traits": {
        "smithy.api#documentation": "<p>The templated target type for the EventBridge event bus v2 <a href=\"https://docs.aws.amazon.com/eventbridgev2/latest/APIReference/API_PutRawEvents.html\"> <code>PutRawEvents</code> </a> API operation.</p>"
      }
    },
```

## Options / Props

### AwsVpcConfiguration

- Kind: structure
- This structure specifies the VPC subnets and security groups for the task, and whether a public IP address is to be used. This structure is relevant only for ECS tasks that use the awsvpc network mode.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Subnets` | list<string> | yes | length 1..16 | Specifies the subnets associated with the task. These subnets must all be in the same VPC. You can specify as many as 16 subnets. |
| `SecurityGroups` | list<string> | no | length 1..5 | Specifies the security groups associated with the task. These security groups must all be in the same VPC. You can specify as many as five security groups. If you do not specify a security group, the default security group for the VPC is used. |
| `AssignPublicIp` | string | no |  | Specifies whether the task's elastic network interface receives a public IP address. You can specify `ENABLED` only when `LaunchType` in `EcsParameters` is set to `FARGATE`. |

### CapacityProviderStrategyItem

- Kind: structure
- The details of a capacity provider strategy.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `capacityProvider` | string | yes | length 1..255 | The short name of the capacity provider. |
| `weight` | integer | no | range 0..1000; model default `0` | The weight value designates the relative percentage of the total number of tasks launched that should use the specified capacity provider. The weight value is taken into consideration after the base value, if defined, is satisfied. |
| `base` | integer | no | range 0..100000; model default `0` | The base value designates how many tasks, at a minimum, to run on the specified capacity provider. Only one capacity provider in a capacity provider strategy can have a base defined. If no value is specified, the default value of `0` is used. |

### ConflictException

- Kind: structure (error, client, HTTP 409)
- Updating or deleting the resource can cause an inconsistent state.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Message` | string | yes |  |  |

### DeadLetterConfig

- Kind: structure
- An object that contains information about an Amazon SQS queue that EventBridge Scheduler uses as a dead-letter queue for your schedule. If specified, EventBridge Scheduler delivers failed events that could not be successfully delivered to a target to the queue.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Arn` | string | no | pattern `^arn:aws[a-z-]*:sqs:[a-z0-9\-]+:\d{12}:[a-zA-Z0-9\-_]+$`; length 1..1600 | The Amazon Resource Name (ARN) of the SQS queue specified as the destination for the dead-letter queue. |

### EcsParameters

- Kind: structure
- The templated target type for the Amazon ECS [`RunTask`](https://docs.aws.amazon.com/AmazonECS/latest/APIReference/API_RunTask.html) API operation.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `TaskDefinitionArn` | string | yes | length 1..1600 | The Amazon Resource Name (ARN) of the task definition to use if the event target is an Amazon ECS task. |
| `TaskCount` | integer | no | range 1..10 | The number of tasks to create based on `TaskDefinition`. The default is `1`. |
| `LaunchType` | string | no |  | Specifies the launch type on which your task is running. The launch type that you specify here must match one of the launch type (compatibilities) of the target task. The `FARGATE` value is supported only in the Regions where Fargate with Amazon ECS is supported. For more information, see [Amazon Web Services Fargate on Amazon ECS](https://docs.aws.amazon.com/AmazonECS/latest/developerguide/AWS_Fargate.html) in the Amazon ECS Developer Guide. |
| `NetworkConfiguration` | [NetworkConfiguration](shapes-1.md#networkconfiguration) | no |  | This structure specifies the network configuration for an ECS task. |
| `PlatformVersion` | string | no | length 1..64 | Specifies the platform version for the task. Specify only the numeric portion of the platform version, such as `1.1.0`. |
| `Group` | string | no | length 1..255 | Specifies an ECS task group for the task. The maximum length is 255 characters. |
| `CapacityProviderStrategy` | list<[CapacityProviderStrategyItem](shapes-1.md#capacityproviderstrategyitem)> | no | length ..6 | The capacity provider strategy to use for the task. |
| `EnableECSManagedTags` | boolean | no |  | Specifies whether to enable Amazon ECS managed tags for the task. For more information, see [Tagging Your Amazon ECS Resources](https://docs.aws.amazon.com/AmazonECS/latest/developerguide/ecs-using-tags.html) in the Amazon ECS Developer Guide. |
| `EnableExecuteCommand` | boolean | no |  | Whether or not to enable the execute command functionality for the containers in this task. If true, this enables execute command functionality on all containers in the task. |
| `PlacementConstraints` | list<[PlacementConstraint](shapes-1.md#placementconstraint)> | no | length ..10 | An array of placement constraint objects to use for the task. You can specify up to 10 constraints per task (including constraints in the task definition and those specified at runtime). |
| `PlacementStrategy` | list<[PlacementStrategy](shapes-1.md#placementstrategy)> | no | length ..5 | The task placement strategy for a task or service. |
| `PropagateTags` | string | no |  | Specifies whether to propagate the tags from the task definition to the task. If no value is specified, the tags are not propagated. Tags can only be propagated to the task during task creation. To add tags to a task after task creation, use Amazon ECS's [`TagResource`](https://docs.aws.amazon.com/AmazonECS/latest/APIReference/API_TagResource.html) API action. |
| `ReferenceId` | string | no | length ..1024 | The reference ID to use for the task. |
| `Tags` | list<map<string, string>> | no | length 0..50 | The metadata that you apply to the task to help you categorize and organize them. Each tag consists of a key and an optional value, both of which you define. For more information, see [`RunTask`](https://docs.aws.amazon.com/AmazonECS/latest/APIReference/API_RunTask.html) in the Amazon ECS API Reference. |

### EventBridgeParameters

- Kind: structure
- The templated target type for the EventBridge [`PutEvents`](https://docs.aws.amazon.com/eventbridge/latest/APIReference/API_PutEvents.html) API operation.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `DetailType` | string | yes | length 1..128 | A free-form string, with a maximum of 128 characters, used to decide what fields to expect in the event detail. |
| `Source` | string | yes | length 1..256; pattern `^(?=[/\.\-_A-Za-z0-9]+)((?!aws\.).*)\|(\$(\.[\w_-]+(\[(\d+\|\*)\])*)*)$` | The source of the event. |

### EventBridgePutEventsV2Parameters

- Kind: structure
- The templated target type for the EventBridge event bus v2 [`PutEvents`](https://docs.aws.amazon.com/eventbridgev2/latest/APIReference/API_PutEvents.html) API operation.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `DetailType` | string | yes | length 1..128 | A free-form string, with a maximum of 128 characters, used to decide what fields to expect in the event detail. |
| `Source` | string | yes | length 1..256; pattern `^(?=[/\.\-_A-Za-z0-9]+)((?!aws\.).*)\|(\$(\.[\w_-]+(\[(\d+\|\*)\])*)*)$` | The source of the event. The source can't start with the `aws.` prefix. |

### EventBridgePutRawEventsParameters

- Kind: structure
- The templated target type for the EventBridge event bus v2 [`PutRawEvents`](https://docs.aws.amazon.com/eventbridgev2/latest/APIReference/API_PutRawEvents.html) API operation.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Metadata` | map<string, string> | no | length 0..100 | Optional metadata key-value pairs you define. Keys must be 1-128 characters and must not contain "/". |

### FlexibleTimeWindow

- Kind: structure
- Allows you to configure a time window during which EventBridge Scheduler invokes the schedule.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Mode` | string | yes |  | Determines whether the schedule is invoked within a flexible time window. |
| `MaximumWindowInMinutes` | integer | no | range 1..1440 | The maximum time window during which a schedule can be invoked. |

### InternalServerException

- Kind: structure (error, server, HTTP 500)
- Unexpected error encountered while processing the request.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Message` | string | yes |  |  |

### KinesisParameters

- Kind: structure
- The templated target type for the Amazon Kinesis [`PutRecord`](https://docs.aws.amazon.com/kinesis/latest/APIReference/API_PutRecord.html) API operation.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `PartitionKey` | string | yes | length 1..256 | Specifies the shard to which EventBridge Scheduler sends the event. For more information, see [Amazon Kinesis Data Streams terminology and concepts](https://docs.aws.amazon.com/streams/latest/dev/key-concepts.html) in the Amazon Kinesis Streams Developer Guide. |

### NetworkConfiguration

- Kind: structure
- Specifies the network configuration for an ECS task.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `awsvpcConfiguration` | [AwsVpcConfiguration](shapes-1.md#awsvpcconfiguration) | no |  | Specifies the Amazon VPC subnets and security groups for the task, and whether a public IP address is to be used. This structure is relevant only for ECS tasks that use the awsvpc network mode. |

### PlacementConstraint

- Kind: structure
- An object representing a constraint on task placement.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `type` | string | no |  | The type of constraint. Use `distinctInstance` to ensure that each task in a particular group is running on a different container instance. Use `memberOf` to restrict the selection to a group of valid candidates. |
| `expression` | string | no | length ..2000 | A cluster query language expression to apply to the constraint. You cannot specify an expression if the constraint type is `distinctInstance`. For more information, see [Cluster query language](https://docs.aws.amazon.com/AmazonECS/latest/developerguide/cluster-query-language.html) in the Amazon ECS Developer Guide. |

### PlacementStrategy

- Kind: structure
- The task placement strategy for a task or service.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `type` | string | no |  | The type of placement strategy. The random placement strategy randomly places tasks on available candidates. The spread placement strategy spreads placement across available candidates evenly based on the field parameter. The binpack strategy places tasks on available candidates that have the least available amount of the resource that is specified with the field parameter. For example, if you binpack on memory, a task is placed on the instance with the least amount of remaining memory (but still enough to run the task). |
| `field` | string | no | length ..255 | The field to apply the placement strategy against. For the spread placement strategy, valid values are `instanceId` (or `instanceId`, which has the same effect), or any platform or custom attribute that is applied to a container instance, such as `attribute:ecs.availability-zone`. For the binpack placement strategy, valid values are `cpu` and `memory`. For the random placement strategy, this field is not used. |

### ResourceNotFoundException

- Kind: structure (error, client, HTTP 404)
- The request references a resource which does not exist.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Message` | string | yes |  |  |

### RetryPolicy

- Kind: structure
- A `RetryPolicy` object that includes information about the retry policy settings, including the maximum age of an event, and the maximum number of times EventBridge Scheduler will try to deliver the event to a target.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `MaximumEventAgeInSeconds` | integer | no | range 60..86400 | The maximum amount of time, in seconds, to continue to make retry attempts. |
| `MaximumRetryAttempts` | integer | no | range 0..185 | The maximum number of retry attempts to make before the request fails. Retry attempts with exponential backoff continue until either the maximum number of attempts is made or until the duration of the `MaximumEventAgeInSeconds` is reached. |

### SageMakerPipelineParameter

- Kind: structure
- The name and value pair of a parameter to use to start execution of a SageMaker Model Building Pipeline.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Name` | string | yes | length 1..256; pattern `^[A-Za-z0-9\-_]*$` | Name of parameter to start execution of a SageMaker Model Building Pipeline. |
| `Value` | string | yes | length 1..1024 | Value of parameter to start execution of a SageMaker Model Building Pipeline. |

### SageMakerPipelineParameters

- Kind: structure
- The templated target type for the Amazon SageMaker [`StartPipelineExecution`](https://docs.aws.amazon.com/sagemaker/latest/APIReference/API_StartPipelineExecution.html) API operation.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `PipelineParameterList` | list<[SageMakerPipelineParameter](shapes-1.md#sagemakerpipelineparameter)> | no | length 0..200 | List of parameter names and values to use when executing the SageMaker Model Building Pipeline. |

### ScheduleGroupSummary

- Kind: structure
- The details of a schedule group.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Arn` | string | no | length 1..1224; pattern `^arn:aws[a-z-]*:scheduler:[a-z0-9\-]+:\d{12}:schedule-group\/[0-9a-zA-Z-_.]+$` | The Amazon Resource Name (ARN) of the schedule group. |
| `Name` | string | no | length 1..64; pattern `^[0-9a-zA-Z-_.]+$` | The name of the schedule group. |
| `State` | string | no |  | Specifies the state of the schedule group. |
| `CreationDate` | timestamp | no |  | The time at which the schedule group was created. |
| `LastModificationDate` | timestamp | no |  | The time at which the schedule group was last modified. |

### ScheduleSummary

- Kind: structure
- The details of a schedule.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Arn` | string | no | length 1..1224; pattern `^arn:aws[a-z-]*:scheduler:[a-z0-9\-]+:\d{12}:schedule\/[0-9a-zA-Z-_.]+\/[0-9a-zA-Z-_.]+$` | The Amazon Resource Name (ARN) of the schedule. |
| `Name` | string | no | length 1..64; pattern `^[0-9a-zA-Z-_.]+$` | The name of the schedule. |
| `GroupName` | string | no | length 1..64; pattern `^[0-9a-zA-Z-_.]+$` | The name of the schedule group associated with this schedule. |
| `State` | string | no |  | Specifies whether the schedule is enabled or disabled. |
| `CreationDate` | timestamp | no |  | The time at which the schedule was created. |
| `LastModificationDate` | timestamp | no |  | The time at which the schedule was last modified. |
| `Target` | [TargetSummary](shapes-1.md#targetsummary) | no |  | The schedule's target details. |

### ServiceQuotaExceededException

- Kind: structure (error, client, HTTP 402)
- The request exceeds a service quota.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Message` | string | yes |  |  |

### SqsParameters

- Kind: structure
- The templated target type for the Amazon SQS [`SendMessage`](https://docs.aws.amazon.com/AWSSimpleQueueService/latest/APIReference/API_SendMessage.html) API operation. Contains the message group ID to use when the target is a FIFO queue. If you specify an Amazon SQS FIFO queue as a target, the queue must have content-based deduplication enabled. For more information, see [Using the Amazon SQS message deduplication ID](https://docs.aws.amazon.com/AWSSimpleQueueService/latest/SQSDeveloperGuide/using-messagededuplicationid-property.html) in the Amazon SQS Developer Guide.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `MessageGroupId` | string | no | length 1..128 | The FIFO message group ID to use as the target. |

### Tag

- Kind: structure
- Tag to associate with a schedule group.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Key` | string | yes | length 1..128 | The key for the tag. |
| `Value` | string | yes | length 1..256 | The value for the tag. |

### Target

- Kind: structure
- The schedule's target. EventBridge Scheduler supports templated target that invoke common API operations, as well as universal targets that you can customize to invoke over 6,000 API operations across more than 270 services. You can only specify one templated or universal target for a schedule.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Arn` | string | yes | length 1..1600 | The Amazon Resource Name (ARN) of the target. |
| `RoleArn` | string | yes | length 1..1600; pattern `^arn:aws[a-z-]*:iam::\d{12}:role\/[\w+=,.@\/-]+$` | The Amazon Resource Name (ARN) of the IAM role that EventBridge Scheduler will use for this target when the schedule is invoked. |
| `DeadLetterConfig` | [DeadLetterConfig](shapes-1.md#deadletterconfig) | no |  | An object that contains information about an Amazon SQS queue that EventBridge Scheduler uses as a dead-letter queue for your schedule. If specified, EventBridge Scheduler delivers failed events that could not be successfully delivered to a target to the queue. |
| `RetryPolicy` | [RetryPolicy](shapes-1.md#retrypolicy) | no |  | A `RetryPolicy` object that includes information about the retry policy settings, including the maximum age of an event, and the maximum number of times EventBridge Scheduler will try to deliver the event to a target. |
| `Input` | string | no | length 1.. | The text, or well-formed JSON, passed to the target. If you are configuring a templated Lambda, Amazon Web Services Step Functions, or Amazon EventBridge target, the input must be a well-formed JSON. For all other target types, a JSON is not required. If you do not specify anything for this field, EventBridge Scheduler delivers a default notification to the target. The maximum size of the `Input` field is 256 KB. |
| `EcsParameters` | [EcsParameters](shapes-1.md#ecsparameters) | no |  | The templated target type for the Amazon ECS [`RunTask`](https://docs.aws.amazon.com/AmazonECS/latest/APIReference/API_RunTask.html) API operation. |
| `EventBridgeParameters` | [EventBridgeParameters](shapes-1.md#eventbridgeparameters) | no |  | The templated target type for the EventBridge [`PutEvents`](https://docs.aws.amazon.com/eventbridge/latest/APIReference/API_PutEvents.html) API operation. |
| `EventBridgePutEventsV2Parameters` | [EventBridgePutEventsV2Parameters](shapes-1.md#eventbridgeputeventsv2parameters) | no |  | The templated target type for the EventBridge event bus v2 [`PutEvents`](https://docs.aws.amazon.com/eventbridgev2/latest/APIReference/API_PutEvents.html) API operation. |
| `EventBridgePutRawEventsParameters` | [EventBridgePutRawEventsParameters](shapes-1.md#eventbridgeputraweventsparameters) | no |  | The templated target type for the EventBridge event bus v2 [`PutRawEvents`](https://docs.aws.amazon.com/eventbridgev2/latest/APIReference/API_PutRawEvents.html) API operation. |
| `KinesisParameters` | [KinesisParameters](shapes-1.md#kinesisparameters) | no |  | The templated target type for the Amazon Kinesis [`PutRecord`](https://docs.aws.amazon.com/kinesis/latest/APIReference/API_PutRecord.html) API operation. |
| `SageMakerPipelineParameters` | [SageMakerPipelineParameters](shapes-1.md#sagemakerpipelineparameters) | no |  | The templated target type for the Amazon SageMaker [`StartPipelineExecution`](https://docs.aws.amazon.com/sagemaker/latest/APIReference/API_StartPipelineExecution.html) API operation. |
| `SqsParameters` | [SqsParameters](shapes-1.md#sqsparameters) | no |  | The templated target type for the Amazon SQS [`SendMessage`](https://docs.aws.amazon.com/AWSSimpleQueueService/latest/APIReference/API_SendMessage.html) API operation. Contains the message group ID to use when the target is a FIFO queue. If you specify an Amazon SQS FIFO queue as a target, the queue must have content-based deduplication enabled. For more information, see [Using the Amazon SQS message deduplication ID](https://docs.aws.amazon.com/AWSSimpleQueueService/latest/SQSDeveloperGuide/using-messagededuplicationid-property.html) in the Amazon SQS Developer Guide. |

### TargetSummary

- Kind: structure
- The details of a target.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Arn` | string | yes | length 1..1600 | The Amazon Resource Name (ARN) of the target. |

### ThrottlingException

- Kind: structure (error, client, HTTP 429)
- The request was denied due to request throttling.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Message` | string | yes |  |  |

### ValidationException

- Kind: structure (error, client, HTTP 400)
- The input fails to satisfy the constraints specified by an Amazon Web Services service.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Message` | string | yes |  |  |

## Notes

- Source: https://github.com/aws/api-models-aws/blob/5f67801665323ce243c208079783ed895324e99a/models/scheduler/service/2021-06-30/scheduler-2021-06-30.json (api-models-aws commit `5f67801665323ce243c208079783ed895324e99a`, 2026-11-30).

## Related

- [README](README.md)
