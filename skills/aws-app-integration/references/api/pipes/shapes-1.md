---
source: https://github.com/aws/api-models-aws/blob/5f67801665323ce243c208079783ed895324e99a/models/pipes/service/2015-10-07/pipes-2015-10-07.json
---

# Amazon EventBridge Pipes data types (pipes)

## Signature / Usage

Structures, unions, enums and errors referenced by the operations of `pipes`.

Snippet taken from https://github.com/aws/api-models-aws/blob/5f67801665323ce243c208079783ed895324e99a/models/pipes/service/2015-10-07/pipes-2015-10-07.json#L2134-L2146 (shape `NotFoundException`, lines 2134-2146 of the model file, verbatim):

```json
    "com.amazonaws.pipes#NotFoundException": {
      "type": "structure",
      "members": {
        "message": {
          "target": "com.amazonaws.pipes#ErrorMessage"
        }
      },
      "traits": {
        "smithy.api#documentation": "<p>An entity that you specified does not exist.</p>",
        "smithy.api#error": "client",
        "smithy.api#httpError": 404
      }
    },
```

## Options / Props

### AwsVpcConfiguration

- Kind: structure
- This structure specifies the VPC subnets and security groups for the task, and whether a public IP address is to be used. This structure is relevant only for ECS tasks that use the `awsvpc` network mode.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Subnets` | list<string> | yes | length 0..16 | Specifies the subnets associated with the task. These subnets must all be in the same VPC. You can specify as many as 16 subnets. |
| `SecurityGroups` | list<string> | no | length 0..5 | Specifies the security groups associated with the task. These security groups must all be in the same VPC. You can specify as many as five security groups. If you do not specify a security group, the default security group for the VPC is used. |
| `AssignPublicIp` | string | no |  | Specifies whether the task's elastic network interface receives a public IP address. You can specify `ENABLED` only when `LaunchType` in `EcsParameters` is set to `FARGATE`. |

### BatchArrayProperties

- Kind: structure
- The array properties for the submitted job, such as the size of the array. The array size can be between 2 and 10,000. If you specify array properties for a job, it becomes an array job. This parameter is used only if the target is an Batch job.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Size` | integer | no | range 2..10000 | The size of the array, if this is an array batch job. |

### BatchContainerOverrides

- Kind: structure
- The overrides that are sent to a container.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Command` | list<string> | no |  | The command to send to the container that overrides the default command from the Docker image or the task definition. |
| `Environment` | list<[BatchEnvironmentVariable](shapes-1.md#batchenvironmentvariable)> | no |  | The environment variables to send to the container. You can add new environment variables, which are added to the container at launch, or you can override the existing environment variables from the Docker image or the task definition.<br>Note:<br>Environment variables cannot start with "`Batch`". This naming convention is reserved for variables that Batch sets. |
| `InstanceType` | string | no |  | The instance type to use for a multi-node parallel job.<br>Note:<br>This parameter isn't applicable to single-node container jobs or jobs that run on Fargate resources, and shouldn't be provided. |
| `ResourceRequirements` | list<[BatchResourceRequirement](shapes-1.md#batchresourcerequirement)> | no |  | The type and amount of resources to assign to a container. This overrides the settings in the job definition. The supported resources include `GPU`, `MEMORY`, and `VCPU`. |

### BatchEnvironmentVariable

- Kind: structure
- The environment variables to send to the container. You can add new environment variables, which are added to the container at launch, or you can override the existing environment variables from the Docker image or the task definition.<br>Note:<br>Environment variables cannot start with "`Batch`". This naming convention is reserved for variables that Batch sets.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Name` | string | no |  | The name of the key-value pair. For environment variables, this is the name of the environment variable. |
| `Value` | string | no |  | The value of the key-value pair. For environment variables, this is the value of the environment variable. |

### BatchJobDependency

- Kind: structure
- An object that represents an Batch job dependency.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `JobId` | string | no |  | The job ID of the Batch job that's associated with this dependency. |
| `Type` | string | no |  | The type of the job dependency. |

### BatchResourceRequirement

- Kind: structure
- The type and amount of a resource to assign to a container. The supported resources include `GPU`, `MEMORY`, and `VCPU`.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Type` | string | yes |  | The type of resource to assign to a container. The supported resources include `GPU`, `MEMORY`, and `VCPU`. |
| `Value` | string | yes |  | The quantity of the specified resource to reserve for the container. The values vary based on the `type` specified.<br>type="GPU"<br>The number of physical GPUs to reserve for the container. Make sure that the number of GPUs reserved for all containers in a job doesn't exceed the number of available GPUs on the compute resource that the job is launched on.<br>Note:<br>GPUs aren't available for jobs that are running on Fargate resources.<br>type="MEMORY"<br>The memory hard limit (in MiB) present to the container. This parameter is supported for jobs that are running on EC2 resources. If your container attempts to exceed the memory specified, the container is terminated. This parameter maps to `Memory` in the [Create a container](https://docs.docker.com/engine/api/v1.23/#create-a-container) section of the [Docker Remote API](https://docs.docker.com/engine/api/v1.23/) and the `--memory` option to [docker run](https://docs.docker.com/engine/reference/run/). You must specify at least 4 MiB of memory for a job. This is required but can be specified in several places for multi-node parallel (MNP) jobs. It must be specified for each node at least once. This parameter maps to `Memory` in the [Create a container](https://docs.docker.com/engine/api/v1.23/#create-a-container) section of the [Docker Remote API](https://docs.docker.com/engine/api/v1.23/) and the `--memory` option to [docker run](https://docs.docker.com/engine/reference/run/).<br>Note:<br>If you're trying to maximize your resource utilization by providing your jobs as much memory as possible for a particular instance type, see [Memory management](https://docs.aws.amazon.com/batch/latest/userguide/memory-management.html) in the Batch User Guide.<br>For jobs that are running on Fargate resources, then `value` is the hard limit (in MiB), and must match one of the supported values and the `VCPU` values must be one of the values supported for that memory value.<br>value = 512<br>`VCPU` = 0.25<br>value = 1024<br>`VCPU` = 0.25 or 0.5<br>value = 2048<br>`VCPU` = 0.25, 0.5, or 1<br>value = 3072<br>`VCPU` = 0.5, or 1<br>value = 4096<br>`VCPU` = 0.5, 1, or 2<br>value = 5120, 6144, or 7168<br>`VCPU` = 1 or 2<br>value = 8192<br>`VCPU` = 1, 2, 4, or 8<br>value = 9216, 10240, 11264, 12288, 13312, 14336, or 15360<br>`VCPU` = 2 or 4<br>value = 16384<br>`VCPU` = 2, 4, or 8<br>value = 17408, 18432, 19456, 21504, 22528, 23552, 25600, 26624, 27648, 29696, or 30720<br>`VCPU` = 4<br>value = 20480, 24576, or 28672<br>`VCPU` = 4 or 8<br>value = 36864, 45056, 53248, or 61440<br>`VCPU` = 8<br>value = 32768, 40960, 49152, or 57344<br>`VCPU` = 8 or 16<br>value = 65536, 73728, 81920, 90112, 98304, 106496, 114688, or 122880<br>`VCPU` = 16<br>type="VCPU"<br>The number of vCPUs reserved for the container. This parameter maps to `CpuShares` in the [Create a container](https://docs.docker.com/engine/api/v1.23/#create-a-container) section of the [Docker Remote API](https://docs.docker.com/engine/api/v1.23/) and the `--cpu-shares` option to [docker run](https://docs.docker.com/engine/reference/run/). Each vCPU is equivalent to 1,024 CPU shares. For EC2 resources, you must specify at least one vCPU. This is required but can be specified in several places; it must be specified for each node at least once.<br>The default for the Fargate On-Demand vCPU resource count quota is 6 vCPUs. For more information about Fargate quotas, see [Fargate quotas](https://docs.aws.amazon.com/general/latest/gr/ecs-service.html#service-quotas-fargate) in the Amazon Web Services General Reference.<br>For jobs that are running on Fargate resources, then `value` must match one of the supported values and the `MEMORY` values must be one of the values supported for that `VCPU` value. The supported values are 0.25, 0.5, 1, 2, 4, 8, and 16<br>value = 0.25<br>`MEMORY` = 512, 1024, or 2048<br>value = 0.5<br>`MEMORY` = 1024, 2048, 3072, or 4096<br>value = 1<br>`MEMORY` = 2048, 3072, 4096, 5120, 6144, 7168, or 8192<br>value = 2<br>`MEMORY` = 4096, 5120, 6144, 7168, 8192, 9216, 10240, 11264, 12288, 13312, 14336, 15360, or 16384<br>value = 4<br>`MEMORY` = 8192, 9216, 10240, 11264, 12288, 13312, 14336, 15360, 16384, 17408, 18432, 19456, 20480, 21504, 22528, 23552, 24576, 25600, 26624, 27648, 28672, 29696, or 30720<br>value = 8<br>`MEMORY` = 16384, 20480, 24576, 28672, 32768, 36864, 40960, 45056, 49152, 53248, 57344, or 61440<br>value = 16<br>`MEMORY` = 32768, 40960, 49152, 57344, 65536, 73728, 81920, 90112, 98304, 106496, 114688, or 122880 |

### BatchRetryStrategy

- Kind: structure
- The retry strategy that's associated with a job. For more information, see [Automated job retries](https://docs.aws.amazon.com/batch/latest/userguide/job_retries.html) in the Batch User Guide.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Attempts` | integer | no | range 1..10 | The number of times to move a job to the `RUNNABLE` status. If the value of `attempts` is greater than one, the job is retried on failure the same number of attempts as the value. |

### CapacityProviderStrategyItem

- Kind: structure
- The details of a capacity provider strategy. To learn more, see [CapacityProviderStrategyItem](https://docs.aws.amazon.com/AmazonECS/latest/APIReference/API_CapacityProviderStrategyItem.html) in the Amazon ECS API Reference.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `capacityProvider` | string | yes | length 1..255; sensitive | The short name of the capacity provider. |
| `weight` | integer | no | range 0..1000; model default `0` | The weight value designates the relative percentage of the total number of tasks launched that should use the specified capacity provider. The weight value is taken into consideration after the base value, if defined, is satisfied. |
| `base` | integer | no | range 0..100000; model default `0` | The base value designates how many tasks, at a minimum, to run on the specified capacity provider. Only one capacity provider in a capacity provider strategy can have a base defined. If no value is specified, the default value of 0 is used. |

### CloudwatchLogsLogDestination

- Kind: structure
- The Amazon CloudWatch Logs logging configuration settings for the pipe.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `LogGroupArn` | string | no | length 1..1600; pattern `^(^arn:aws([a-z]\|\-)*:logs:([a-z]{2,4}((-gov)\|(-de)\|(-iso([a-z]?)))?-[a-z]+(-\d{1})?):(\d{12}):log-group:[\.\-_/#A-Za-z0-9]{1,512}(:\*)?)$` | The Amazon Web Services Resource Name (ARN) for the CloudWatch log group to which EventBridge sends the log records. |

### CloudwatchLogsLogDestinationParameters

- Kind: structure
- The Amazon CloudWatch Logs logging configuration settings for the pipe.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `LogGroupArn` | string | yes | length 1..1600; pattern `^(^arn:aws([a-z]\|\-)*:logs:([a-z]{2,4}((-gov)\|(-de)\|(-iso([a-z]?)))?-[a-z]+(-\d{1})?):(\d{12}):log-group:[\.\-_/#A-Za-z0-9]{1,512}(:\*)?)$` | The Amazon Web Services Resource Name (ARN) for the CloudWatch log group to which EventBridge sends the log records. |

### ConflictException

- Kind: structure (error, client, HTTP 409)
- An action you attempted resulted in an exception.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `message` | string | yes |  |  |
| `resourceId` | string | yes |  | The ID of the resource that caused the exception. |
| `resourceType` | string | yes |  | The type of resource that caused the exception. |

### DeadLetterConfig

- Kind: structure
- A `DeadLetterConfig` object that contains information about a dead-letter queue configuration.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Arn` | string | no | length 1..1600; pattern `^arn:(aws[a-zA-Z0-9-]*):([a-zA-Z0-9\-]+):([a-z]{2,4}((-gov)\|(-de)\|(-iso([a-z]?)))?-[a-z]+(-\d{1})?)?:(\d{12})?:(.+)$` | The ARN of the specified target for the dead-letter queue.<br>For Amazon Kinesis stream and Amazon DynamoDB stream sources, specify either an Amazon SNS topic or Amazon SQS queue ARN. |

### DimensionMapping

- Kind: structure
- Maps source data to a dimension in the target Timestream for LiveAnalytics table.<br>For more information, see [Amazon Timestream for LiveAnalytics concepts](https://docs.aws.amazon.com/timestream/latest/developerguide/concepts.html)

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `DimensionValue` | string | yes | length 1..2048 | Dynamic path to the dimension value in the source event. |
| `DimensionValueType` | string | yes |  | The data type of the dimension for the time-series data. |
| `DimensionName` | string | yes | length 1..256 | The metadata attributes of the time series. For example, the name and Availability Zone of an Amazon EC2 instance or the name of the manufacturer of a wind turbine are dimensions. |

### EcsContainerOverride

- Kind: structure
- The overrides that are sent to a container. An empty container override can be passed in. An example of an empty container override is `{"containerOverrides": [ ] }`. If a non-empty container override is specified, the `name` parameter must be included.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Command` | list<string> | no |  | The command to send to the container that overrides the default command from the Docker image or the task definition. You must also specify a container name. |
| `Cpu` | integer | no |  | The number of `cpu` units reserved for the container, instead of the default value from the task definition. You must also specify a container name. |
| `Environment` | list<[EcsEnvironmentVariable](shapes-1.md#ecsenvironmentvariable)> | no |  | The environment variables to send to the container. You can add new environment variables, which are added to the container at launch, or you can override the existing environment variables from the Docker image or the task definition. You must also specify a container name. |
| `EnvironmentFiles` | list<[EcsEnvironmentFile](shapes-1.md#ecsenvironmentfile)> | no |  | A list of files containing the environment variables to pass to a container, instead of the value from the container definition. |
| `Memory` | integer | no |  | The hard limit (in MiB) of memory to present to the container, instead of the default value from the task definition. If your container attempts to exceed the memory specified here, the container is killed. You must also specify a container name. |
| `MemoryReservation` | integer | no |  | The soft limit (in MiB) of memory to reserve for the container, instead of the default value from the task definition. You must also specify a container name. |
| `Name` | string | no |  | The name of the container that receives the override. This parameter is required if any override is specified. |
| `ResourceRequirements` | list<[EcsResourceRequirement](shapes-1.md#ecsresourcerequirement)> | no |  | The type and amount of a resource to assign to a container, instead of the default value from the task definition. The only supported resource is a GPU. |

### EcsEnvironmentFile

- Kind: structure
- A list of files containing the environment variables to pass to a container. You can specify up to ten environment files. The file must have a `.env` file extension. Each line in an environment file should contain an environment variable in `VARIABLE=VALUE` format. Lines beginning with `#` are treated as comments and are ignored. For more information about the environment variable file syntax, see [Declare default environment variables in file](https://docs.docker.com/compose/env-file/).<br>If there are environment variables specified using the `environment` parameter in a container definition, they take precedence over the variables contained within an environment file. If multiple environment files are specified that contain the same variable, they're processed from the top down. We recommend that you use unique variable names. For more information, see [Specifying environment variables](https://docs.aws.amazon.com/AmazonECS/latest/developerguide/taskdef-envfiles.html) in the Amazon Elastic Container Service Developer Guide.<br>This parameter is only supported for tasks hosted on Fargate using the following platform versions:<br>- Linux platform version `1.4.0` or later.<br>- Windows platform version `1.0.0` or later.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `type` | string | yes |  | The file type to use. The only supported value is `s3`. |
| `value` | string | yes |  | The Amazon Resource Name (ARN) of the Amazon S3 object containing the environment variable file. |

### EcsEnvironmentVariable

- Kind: structure
- The environment variables to send to the container. You can add new environment variables, which are added to the container at launch, or you can override the existing environment variables from the Docker image or the task definition. You must also specify a container name.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `name` | string | no |  | The name of the key-value pair. For environment variables, this is the name of the environment variable. |
| `value` | string | no |  | The value of the key-value pair. For environment variables, this is the value of the environment variable. |

### EcsEphemeralStorage

- Kind: structure
- The amount of ephemeral storage to allocate for the task. This parameter is used to expand the total amount of ephemeral storage available, beyond the default amount, for tasks hosted on Fargate. For more information, see [Fargate task storage](https://docs.aws.amazon.com/AmazonECS/latest/userguide/using_data_volumes.html) in the Amazon ECS User Guide for Fargate.<br>Note:<br>This parameter is only supported for tasks hosted on Fargate using Linux platform version `1.4.0` or later. This parameter is not supported for Windows containers on Fargate.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `sizeInGiB` | integer | yes | range 21..200 | The total amount, in GiB, of ephemeral storage to set for the task. The minimum supported value is `21` GiB and the maximum supported value is `200` GiB. |

### EcsInferenceAcceleratorOverride

- Kind: structure
- Details on an Elastic Inference accelerator task override. This parameter is used to override the Elastic Inference accelerator specified in the task definition. For more information, see [Working with Amazon Elastic Inference on Amazon ECS](https://docs.aws.amazon.com/AmazonECS/latest/userguide/ecs-inference.html) in the Amazon Elastic Container Service Developer Guide.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `deviceName` | string | no |  | The Elastic Inference accelerator device name to override for the task. This parameter must match a `deviceName` specified in the task definition. |
| `deviceType` | string | no |  | The Elastic Inference accelerator type to use. |

### EcsResourceRequirement

- Kind: structure
- The type and amount of a resource to assign to a container. The supported resource types are GPUs and Elastic Inference accelerators. For more information, see [Working with GPUs on Amazon ECS](https://docs.aws.amazon.com/AmazonECS/latest/developerguide/ecs-gpu.html) or [Working with Amazon Elastic Inference on Amazon ECS](https://docs.aws.amazon.com/AmazonECS/latest/developerguide/ecs-inference.html) in the Amazon Elastic Container Service Developer Guide

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `type` | string | yes |  | The type of resource to assign to a container. The supported values are `GPU` or `InferenceAccelerator`. |
| `value` | string | yes |  | The value for the specified resource type.<br>If the `GPU` type is used, the value is the number of physical `GPUs` the Amazon ECS container agent reserves for the container. The number of GPUs that's reserved for all containers in a task can't exceed the number of available GPUs on the container instance that the task is launched on.<br>If the `InferenceAccelerator` type is used, the `value` matches the `deviceName` for an InferenceAccelerator specified in a task definition. |

### EcsTaskOverride

- Kind: structure
- The overrides that are associated with a task.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `ContainerOverrides` | list<[EcsContainerOverride](shapes-1.md#ecscontaineroverride)> | no |  | One or more container overrides that are sent to a task. |
| `Cpu` | string | no |  | The cpu override for the task. |
| `EphemeralStorage` | [EcsEphemeralStorage](shapes-1.md#ecsephemeralstorage) | no |  | The ephemeral storage setting override for the task.<br>Note:<br>This parameter is only supported for tasks hosted on Fargate that use the following platform versions:<br>- Linux platform version `1.4.0` or later.<br>- Windows platform version `1.0.0` or later. |
| `ExecutionRoleArn` | string | no | length 1..1600; pattern `^arn:(aws[a-zA-Z0-9-]*):([a-zA-Z0-9\-]+):([a-z]{2,4}((-gov)\|(-de)\|(-iso([a-z]?)))?-[a-z]+(-\d{1})?)?:(\d{12})?:(.+)\|(\$(\.[\w/_-]+(\[(\d+\|\*)\])*)*)$` | The Amazon Resource Name (ARN) of the task execution IAM role override for the task. For more information, see [Amazon ECS task execution IAM role](https://docs.aws.amazon.com/AmazonECS/latest/developerguide/task_execution_IAM_role.html) in the Amazon Elastic Container Service Developer Guide. |
| `InferenceAcceleratorOverrides` | list<[EcsInferenceAcceleratorOverride](shapes-1.md#ecsinferenceacceleratoroverride)> | no |  | The Elastic Inference accelerator override for the task. |
| `Memory` | string | no |  | The memory override for the task. |
| `TaskRoleArn` | string | no | length 1..1600; pattern `^arn:(aws[a-zA-Z0-9-]*):([a-zA-Z0-9\-]+):([a-z]{2,4}((-gov)\|(-de)\|(-iso([a-z]?)))?-[a-z]+(-\d{1})?)?:(\d{12})?:(.+)\|(\$(\.[\w/_-]+(\[(\d+\|\*)\])*)*)$` | The Amazon Resource Name (ARN) of the IAM role that containers in this task can assume. All containers in this task are granted the permissions that are specified in this role. For more information, see [IAM Role for Tasks](https://docs.aws.amazon.com/AmazonECS/latest/developerguide/task-iam-roles.html) in the Amazon Elastic Container Service Developer Guide. |

### Filter

- Kind: structure
- Filter events using an event pattern. For more information, see [Events and Event Patterns](https://docs.aws.amazon.com/eventbridge/latest/userguide/eventbridge-and-event-patterns.html) in the Amazon EventBridge User Guide.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Pattern` | string | no | length 0..4096; sensitive | The event pattern. |

### FilterCriteria

- Kind: structure
- The collection of event patterns used to filter events.<br>To remove a filter, specify a `FilterCriteria` object with an empty array of `Filter` objects.<br>For more information, see [Events and Event Patterns](https://docs.aws.amazon.com/eventbridge/latest/userguide/eventbridge-and-event-patterns.html) in the Amazon EventBridge User Guide.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Filters` | list<[Filter](shapes-1.md#filter)> | no | length 0..5 | The event patterns. |

### FirehoseLogDestination

- Kind: structure
- The Amazon Data Firehose logging configuration settings for the pipe.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `DeliveryStreamArn` | string | no | length 1..1600; pattern `^(^arn:aws([a-z]\|\-)*:firehose:([a-z]{2,4}((-gov)\|(-de)\|(-iso([a-z]?)))?-[a-z]+(-\d{1})?):(\d{12}):deliverystream/[a-zA-Z0-9_.-]{1,64})$` | The Amazon Resource Name (ARN) of the Firehose delivery stream to which EventBridge delivers the pipe log records. |

### FirehoseLogDestinationParameters

- Kind: structure
- The Amazon Data Firehose logging configuration settings for the pipe.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `DeliveryStreamArn` | string | yes | length 1..1600; pattern `^(^arn:aws([a-z]\|\-)*:firehose:([a-z]{2,4}((-gov)\|(-de)\|(-iso([a-z]?)))?-[a-z]+(-\d{1})?):(\d{12}):deliverystream/[a-zA-Z0-9_.-]{1,64})$` | Specifies the Amazon Resource Name (ARN) of the Firehose delivery stream to which EventBridge delivers the pipe log records. |

### InternalException

- Kind: structure (error, server, HTTP 500)
- This exception occurs due to unexpected causes.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `message` | string | yes |  |  |
| `retryAfterSeconds` | integer | no |  | The number of seconds to wait before retrying the action that caused the exception. |

### MQBrokerAccessCredentials

- Kind: union
- The Secrets Manager secret that stores your broker credentials.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `BasicAuth` | string | no | length 1..1600; pattern `^(^arn:aws([a-z]\|\-)*:secretsmanager:([a-z]{2,4}((-gov)\|(-de)\|(-iso([a-z]?)))?-[a-z]+(-\d{1})?):(\d{12}):secret:.+)$` | The ARN of the Secrets Manager secret. |

### MSKAccessCredentials

- Kind: union
- The Secrets Manager secret that stores your stream credentials.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `SaslScram512Auth` | string | no | length 1..1600; pattern `^(^arn:aws([a-z]\|\-)*:secretsmanager:([a-z]{2,4}((-gov)\|(-de)\|(-iso([a-z]?)))?-[a-z]+(-\d{1})?):(\d{12}):secret:.+)$` | The ARN of the Secrets Manager secret. |
| `ClientCertificateTlsAuth` | string | no | length 1..1600; pattern `^(^arn:aws([a-z]\|\-)*:secretsmanager:([a-z]{2,4}((-gov)\|(-de)\|(-iso([a-z]?)))?-[a-z]+(-\d{1})?):(\d{12}):secret:.+)$` | The ARN of the Secrets Manager secret. |

### MultiMeasureAttributeMapping

- Kind: structure
- A mapping of a source event data field to a measure in a Timestream for LiveAnalytics record.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `MeasureValue` | string | yes | length 1..2048 | Dynamic path to the measurement attribute in the source event. |
| `MeasureValueType` | string | yes |  | Data type of the measurement attribute in the source event. |
| `MultiMeasureAttributeName` | string | yes | length 1..256 | Target measure name to be used. |

### MultiMeasureMapping

- Kind: structure
- Maps multiple measures from the source event to the same Timestream for LiveAnalytics record.<br>For more information, see [Amazon Timestream for LiveAnalytics concepts](https://docs.aws.amazon.com/timestream/latest/developerguide/concepts.html)

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `MultiMeasureName` | string | yes | length 1..256 | The name of the multiple measurements per record (multi-measure). |
| `MultiMeasureAttributeMappings` | list<[MultiMeasureAttributeMapping](shapes-1.md#multimeasureattributemapping)> | yes | length 1..256 | Mappings that represent multiple source event fields mapped to measures in the same Timestream for LiveAnalytics record. |

### NetworkConfiguration

- Kind: structure
- This structure specifies the network configuration for an Amazon ECS task.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `awsvpcConfiguration` | [AwsVpcConfiguration](shapes-1.md#awsvpcconfiguration) | no |  | Use this structure to specify the VPC subnets and security groups for the task, and whether a public IP address is to be used. This structure is relevant only for ECS tasks that use the `awsvpc` network mode. |

### NotFoundException

- Kind: structure (error, client, HTTP 404)
- An entity that you specified does not exist.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `message` | string | no |  |  |

### Pipe

- Kind: structure
- An object that represents a pipe. Amazon EventBridgePipes connect event sources to targets and reduces the need for specialized knowledge and integration code.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Name` | string | no | length 1..64; pattern `^[\.\-_A-Za-z0-9]+$` | The name of the pipe. |
| `Arn` | string | no | length 1..1600; pattern `^arn:aws([a-z]\|\-)*:([a-zA-Z0-9\-]+):([a-z]\|\d\|\-)*:([0-9]{12})?:(.+)$` | The ARN of the pipe. |
| `DesiredState` | string | no |  | The state the pipe should be in. |
| `CurrentState` | string | no |  | The state the pipe is in. |
| `StateReason` | string | no | length 0..512; pattern `^.*$` | The reason the pipe is in its current state. |
| `CreationTime` | timestamp | no |  | The time the pipe was created. |
| `LastModifiedTime` | timestamp | no |  | When the pipe was last updated, in [ISO-8601 format](https://www.w3.org/TR/NOTE-datetime) (YYYY-MM-DDThh:mm:ss.sTZD). |
| `Source` | string | no | length 1..1600; pattern `^smk://(([a-zA-Z0-9]\|[a-zA-Z0-9][a-zA-Z0-9\-]*[a-zA-Z0-9])\.)*([A-Za-z0-9]\|[A-Za-z0-9][A-Za-z0-9\-]*[A-Za-z0-9]):[0-9]{1,5}\|arn:(aws[a-zA-Z0-9-]*):([a-zA-Z0-9\-]+):([a-z]{2,4}((-gov)\|(-de)\|(-iso([a-z]?)))?-[a-z]+(-\d{1})?)?:(\d{12})?:(.+)$` | The ARN of the source resource. |
| `Target` | string | no | length 1..1600; pattern `^arn:(aws[a-zA-Z0-9-]*):([a-zA-Z0-9\-]+):([a-z]{2,4}((-gov)\|(-de)\|(-iso([a-z]?)))?-[a-z]+(-\d{1})?)?:(\d{12})?:(.+)$` | The ARN of the target resource. |
| `Enrichment` | string | no | length 0..1600; pattern `^$\|arn:(aws[a-zA-Z0-9-]*):([a-zA-Z0-9\-]+):([a-z]{2,4}((-gov)\|(-de)\|(-iso([a-z]?)))?-[a-z]+(-\d{1})?)?:(\d{12})?:(.+)$` | The ARN of the enrichment resource. |

### PipeEnrichmentHttpParameters

- Kind: structure
- These are custom parameter to be used when the target is an API Gateway REST APIs or EventBridge ApiDestinations. In the latter case, these are merged with any InvocationParameters specified on the Connection, with any values from the Connection taking precedence.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `PathParameterValues` | list<string> | no |  | The path parameter values to be used to populate API Gateway REST API or EventBridge ApiDestination path wildcards ("\*"). |
| `HeaderParameters` | map<string, string> | no |  | The headers that need to be sent as part of request invoking the API Gateway REST API or EventBridge ApiDestination. |
| `QueryStringParameters` | map<string, string> | no |  | The query string keys/values that need to be sent as part of request invoking the API Gateway REST API or EventBridge ApiDestination. |

### PipeEnrichmentParameters

- Kind: structure
- The parameters required to set up enrichment on your pipe.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `InputTemplate` | string | no | length 0..8192; sensitive | Valid JSON text passed to the enrichment. In this case, nothing from the event itself is passed to the enrichment. For more information, see [The JavaScript Object Notation (JSON) Data Interchange Format](http://www.rfc-editor.org/rfc/rfc7159.txt).<br>To remove an input template, specify an empty string. |
| `HttpParameters` | [PipeEnrichmentHttpParameters](shapes-1.md#pipeenrichmenthttpparameters) | no |  | Contains the HTTP parameters to use when the target is a API Gateway REST endpoint or EventBridge ApiDestination.<br>If you specify an API Gateway REST API or EventBridge ApiDestination as a target, you can use this parameter to specify headers, path parameters, and query string keys/values as part of your target invoking request. If you're using ApiDestinations, the corresponding Connection can also have these values configured. In case of any conflicting keys, values from the Connection take precedence. |

### PipeLogConfiguration

- Kind: structure
- The logging configuration settings for the pipe.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `S3LogDestination` | [S3LogDestination](shapes-1.md#s3logdestination) | no |  | The Amazon S3 logging configuration settings for the pipe. |
| `FirehoseLogDestination` | [FirehoseLogDestination](shapes-1.md#firehoselogdestination) | no |  | The Amazon Data Firehose logging configuration settings for the pipe. |
| `CloudwatchLogsLogDestination` | [CloudwatchLogsLogDestination](shapes-1.md#cloudwatchlogslogdestination) | no |  | The Amazon CloudWatch Logs logging configuration settings for the pipe. |
| `Level` | string | no |  | The level of logging detail to include. This applies to all log destinations for the pipe. |
| `IncludeExecutionData` | list<string> | no |  | Whether the execution data (specifically, the `payload`, `awsRequest`, and `awsResponse` fields) is included in the log messages for this pipe.<br>This applies to all log destinations for the pipe.<br>For more information, see [Including execution data in logs](https://docs.aws.amazon.com/eventbridge/latest/userguide/eb-pipes-logs.html#eb-pipes-logs-execution-data) in the Amazon EventBridge User Guide. |

### PipeLogConfigurationParameters

- Kind: structure
- Specifies the logging configuration settings for the pipe.<br>When you call `UpdatePipe`, EventBridge updates the fields in the `PipeLogConfigurationParameters` object atomically as one and overrides existing values. This is by design. If you don't specify an optional field in any of the Amazon Web Services service parameters objects (`CloudwatchLogsLogDestinationParameters`, `FirehoseLogDestinationParameters`, or `S3LogDestinationParameters`), EventBridge sets that field to its system-default value during the update.<br>For example, suppose when you created the pipe you specified a Firehose stream log destination. You then update the pipe to add an Amazon S3 log destination. In addition to specifying the `S3LogDestinationParameters` for the new log destination, you must also specify the fields in the `FirehoseLogDestinationParameters` object in order to retain the Firehose stream log destination.<br>For more information on generating pipe log records, see Log EventBridge Pipes in the Amazon EventBridge User Guide.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `S3LogDestination` | [S3LogDestinationParameters](shapes-1.md#s3logdestinationparameters) | no |  | The Amazon S3 logging configuration settings for the pipe. |
| `FirehoseLogDestination` | [FirehoseLogDestinationParameters](shapes-1.md#firehoselogdestinationparameters) | no |  | The Amazon Data Firehose logging configuration settings for the pipe. |
| `CloudwatchLogsLogDestination` | [CloudwatchLogsLogDestinationParameters](shapes-1.md#cloudwatchlogslogdestinationparameters) | no |  | The Amazon CloudWatch Logs logging configuration settings for the pipe. |
| `Level` | string | yes |  | The level of logging detail to include. This applies to all log destinations for the pipe.<br>For more information, see [Specifying EventBridge Pipes log level](https://docs.aws.amazon.com/eventbridge/latest/userguide/eb-pipes-logs.html#eb-pipes-logs-level) in the Amazon EventBridge User Guide. |
| `IncludeExecutionData` | list<string> | no |  | Specify `ALL` to include the execution data (specifically, the `payload`, `awsRequest`, and `awsResponse` fields) in the log messages for this pipe.<br>This applies to all log destinations for the pipe.<br>For more information, see [Including execution data in logs](https://docs.aws.amazon.com/eventbridge/latest/userguide/eb-pipes-logs.html#eb-pipes-logs-execution-data) in the Amazon EventBridge User Guide.<br>By default, execution data is not included. |

### PipeSourceActiveMQBrokerParameters

- Kind: structure
- The parameters for using an Active MQ broker as a source.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Credentials` | [MQBrokerAccessCredentials](shapes-1.md#mqbrokeraccesscredentials) | yes |  | The credentials needed to access the resource. |
| `QueueName` | string | yes | length 1..1000; pattern `^[\s\S]*$`; sensitive | The name of the destination queue to consume. |
| `BatchSize` | integer | no | range 1..10000 | The maximum number of records to include in each batch. |
| `MaximumBatchingWindowInSeconds` | integer | no | range 0..300 | The maximum length of a time to wait for events. |

### PipeSourceDynamoDBStreamParameters

- Kind: structure
- The parameters for using a DynamoDB stream as a source.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `BatchSize` | integer | no | range 1..10000 | The maximum number of records to include in each batch. |
| `DeadLetterConfig` | [DeadLetterConfig](shapes-1.md#deadletterconfig) | no |  | Define the target queue to send dead-letter queue events to. |
| `OnPartialBatchItemFailure` | string | no |  | Define how to handle item process failures. `AUTOMATIC_BISECT` halves each batch and retry each half until all the records are processed or there is one failed message left in the batch. |
| `MaximumBatchingWindowInSeconds` | integer | no | range 0..300 | The maximum length of a time to wait for events. |
| `MaximumRecordAgeInSeconds` | integer | no | range -1..604800 | Discard records older than the specified age. The default value is -1, which sets the maximum age to infinite. When the value is set to infinite, EventBridge never discards old records. |
| `MaximumRetryAttempts` | integer | no | range -1..10000 | Discard records after the specified number of retries. The default value is -1, which sets the maximum number of retries to infinite. When MaximumRetryAttempts is infinite, EventBridge retries failed records until the record expires in the event source. |
| `ParallelizationFactor` | integer | no | range 1..10 | The number of batches to process concurrently from each shard. The default value is 1. |
| `StartingPosition` | string | yes |  | The position in a stream from which to start reading. |

### PipeSourceKinesisStreamParameters

- Kind: structure
- The parameters for using a Kinesis stream as a source.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `BatchSize` | integer | no | range 1..10000 | The maximum number of records to include in each batch. |
| `DeadLetterConfig` | [DeadLetterConfig](shapes-1.md#deadletterconfig) | no |  | Define the target queue to send dead-letter queue events to. |
| `OnPartialBatchItemFailure` | string | no |  | Define how to handle item process failures. `AUTOMATIC_BISECT` halves each batch and retry each half until all the records are processed or there is one failed message left in the batch. |
| `MaximumBatchingWindowInSeconds` | integer | no | range 0..300 | The maximum length of a time to wait for events. |
| `MaximumRecordAgeInSeconds` | integer | no | range -1..604800 | Discard records older than the specified age. The default value is -1, which sets the maximum age to infinite. When the value is set to infinite, EventBridge never discards old records. |
| `MaximumRetryAttempts` | integer | no | range -1..10000 | Discard records after the specified number of retries. The default value is -1, which sets the maximum number of retries to infinite. When MaximumRetryAttempts is infinite, EventBridge retries failed records until the record expires in the event source. |
| `ParallelizationFactor` | integer | no | range 1..10 | The number of batches to process concurrently from each shard. The default value is 1. |
| `StartingPosition` | string | yes |  | The position in a stream from which to start reading. |
| `StartingPositionTimestamp` | timestamp | no |  | With `StartingPosition` set to `AT_TIMESTAMP`, the time from which to start reading, in Unix time seconds. |

### PipeSourceManagedStreamingKafkaParameters

- Kind: structure
- The parameters for using an MSK stream as a source.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `TopicName` | string | yes | length 1..249; pattern `^[^.]([a-zA-Z0-9\-_.]+)$`; sensitive | The name of the topic that the pipe will read from. |
| `StartingPosition` | string | no |  | The position in a stream from which to start reading. |
| `BatchSize` | integer | no | range 1..10000 | The maximum number of records to include in each batch. |
| `MaximumBatchingWindowInSeconds` | integer | no | range 0..300 | The maximum length of a time to wait for events. |
| `ConsumerGroupID` | string | no | length 1..200; pattern `^[a-zA-Z0-9-\/*:_+=.@-]*$`; sensitive | The name of the destination queue to consume. |
| `Credentials` | [MSKAccessCredentials](shapes-1.md#mskaccesscredentials) | no |  | The credentials needed to access the resource. |

### PipeSourceParameters

- Kind: structure
- The parameters required to set up a source for your pipe.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `FilterCriteria` | [FilterCriteria](shapes-1.md#filtercriteria) | no |  | The collection of event patterns used to filter events.<br>To remove a filter, specify a `FilterCriteria` object with an empty array of `Filter` objects.<br>For more information, see [Events and Event Patterns](https://docs.aws.amazon.com/eventbridge/latest/userguide/eventbridge-and-event-patterns.html) in the Amazon EventBridge User Guide. |
| `KinesisStreamParameters` | [PipeSourceKinesisStreamParameters](shapes-1.md#pipesourcekinesisstreamparameters) | no |  | The parameters for using a Kinesis stream as a source. |
| `DynamoDBStreamParameters` | [PipeSourceDynamoDBStreamParameters](shapes-1.md#pipesourcedynamodbstreamparameters) | no |  | The parameters for using a DynamoDB stream as a source. |
| `SqsQueueParameters` | [PipeSourceSqsQueueParameters](shapes-1.md#pipesourcesqsqueueparameters) | no |  | The parameters for using a Amazon SQS stream as a source. |
| `ActiveMQBrokerParameters` | [PipeSourceActiveMQBrokerParameters](shapes-1.md#pipesourceactivemqbrokerparameters) | no |  | The parameters for using an Active MQ broker as a source. |
| `RabbitMQBrokerParameters` | [PipeSourceRabbitMQBrokerParameters](shapes-1.md#pipesourcerabbitmqbrokerparameters) | no |  | The parameters for using a Rabbit MQ broker as a source. |
| `ManagedStreamingKafkaParameters` | [PipeSourceManagedStreamingKafkaParameters](shapes-1.md#pipesourcemanagedstreamingkafkaparameters) | no |  | The parameters for using an MSK stream as a source. |
| `SelfManagedKafkaParameters` | [PipeSourceSelfManagedKafkaParameters](shapes-1.md#pipesourceselfmanagedkafkaparameters) | no |  | The parameters for using a self-managed Apache Kafka stream as a source.<br>A self managed cluster refers to any Apache Kafka cluster not hosted by Amazon Web Services. This includes both clusters you manage yourself, as well as those hosted by a third-party provider, such as [Confluent Cloud](https://www.confluent.io/), [CloudKarafka](https://www.cloudkarafka.com/), or [Redpanda](https://redpanda.com/). For more information, see [Apache Kafka streams as a source](https://docs.aws.amazon.com/eventbridge/latest/userguide/eb-pipes-kafka.html) in the Amazon EventBridge User Guide. |

### PipeSourceRabbitMQBrokerParameters

- Kind: structure
- The parameters for using a Rabbit MQ broker as a source.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Credentials` | [MQBrokerAccessCredentials](shapes-1.md#mqbrokeraccesscredentials) | yes |  | The credentials needed to access the resource. |
| `QueueName` | string | yes | length 1..1000; pattern `^[\s\S]*$`; sensitive | The name of the destination queue to consume. |
| `VirtualHost` | string | no | length 1..200; pattern `^[a-zA-Z0-9-\/*:_+=.@-]*$`; sensitive | The name of the virtual host associated with the source broker. |
| `BatchSize` | integer | no | range 1..10000 | The maximum number of records to include in each batch. |
| `MaximumBatchingWindowInSeconds` | integer | no | range 0..300 | The maximum length of a time to wait for events. |

### PipeSourceSelfManagedKafkaParameters

- Kind: structure
- The parameters for using a self-managed Apache Kafka stream as a source.<br>A self managed cluster refers to any Apache Kafka cluster not hosted by Amazon Web Services. This includes both clusters you manage yourself, as well as those hosted by a third-party provider, such as [Confluent Cloud](https://www.confluent.io/), [CloudKarafka](https://www.cloudkarafka.com/), or [Redpanda](https://redpanda.com/). For more information, see [Apache Kafka streams as a source](https://docs.aws.amazon.com/eventbridge/latest/userguide/eb-pipes-kafka.html) in the Amazon EventBridge User Guide.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `TopicName` | string | yes | length 1..249; pattern `^[^.]([a-zA-Z0-9\-_.]+)$`; sensitive | The name of the topic that the pipe will read from. |
| `StartingPosition` | string | no |  | The position in a stream from which to start reading. |
| `AdditionalBootstrapServers` | list<string> | no | length 0..2 | An array of server URLs. |
| `BatchSize` | integer | no | range 1..10000 | The maximum number of records to include in each batch. |
| `MaximumBatchingWindowInSeconds` | integer | no | range 0..300 | The maximum length of a time to wait for events. |
| `ConsumerGroupID` | string | no | length 1..200; pattern `^[a-zA-Z0-9-\/*:_+=.@-]*$`; sensitive | The name of the destination queue to consume. |
| `Credentials` | [SelfManagedKafkaAccessConfigurationCredentials](shapes-1.md#selfmanagedkafkaaccessconfigurationcredentials) | no |  | The credentials needed to access the resource. |
| `ServerRootCaCertificate` | string | no | length 1..1600; pattern `^(^arn:aws([a-z]\|\-)*:secretsmanager:([a-z]{2,4}((-gov)\|(-de)\|(-iso([a-z]?)))?-[a-z]+(-\d{1})?):(\d{12}):secret:.+)$` | The ARN of the Secrets Manager secret used for certification. |
| `Vpc` | [SelfManagedKafkaAccessConfigurationVpc](shapes-1.md#selfmanagedkafkaaccessconfigurationvpc) | no |  | This structure specifies the VPC subnets and security groups for the stream, and whether a public IP address is to be used. |

### PipeSourceSqsQueueParameters

- Kind: structure
- The parameters for using a Amazon SQS stream as a source.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `BatchSize` | integer | no | range 1..10000 | The maximum number of records to include in each batch. |
| `MaximumBatchingWindowInSeconds` | integer | no | range 0..300 | The maximum length of a time to wait for events. |

### PipeTargetBatchJobParameters

- Kind: structure
- The parameters for using an Batch job as a target.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `JobDefinition` | string | yes |  | The job definition used by this job. This value can be one of `name`, `name:revision`, or the Amazon Resource Name (ARN) for the job definition. If name is specified without a revision then the latest active revision is used. |
| `JobName` | string | yes |  | The name of the job. It can be up to 128 letters long. The first character must be alphanumeric, can contain uppercase and lowercase letters, numbers, hyphens (-), and underscores (\_). |
| `ArrayProperties` | [BatchArrayProperties](shapes-1.md#batcharrayproperties) | no |  | The array properties for the submitted job, such as the size of the array. The array size can be between 2 and 10,000. If you specify array properties for a job, it becomes an array job. This parameter is used only if the target is an Batch job. |
| `RetryStrategy` | [BatchRetryStrategy](shapes-1.md#batchretrystrategy) | no |  | The retry strategy to use for failed jobs. When a retry strategy is specified here, it overrides the retry strategy defined in the job definition. |
| `ContainerOverrides` | [BatchContainerOverrides](shapes-1.md#batchcontaineroverrides) | no |  | The overrides that are sent to a container. |
| `DependsOn` | list<[BatchJobDependency](shapes-1.md#batchjobdependency)> | no | length 0..20 | A list of dependencies for the job. A job can depend upon a maximum of 20 jobs. You can specify a `SEQUENTIAL` type dependency without specifying a job ID for array jobs so that each child array job completes sequentially, starting at index 0. You can also specify an `N_TO_N` type dependency with a job ID for array jobs. In that case, each index child of this job must wait for the corresponding index child of each dependency to complete before it can begin. |
| `Parameters` | map<string, string> | no |  | Additional parameters passed to the job that replace parameter substitution placeholders that are set in the job definition. Parameters are specified as a key and value pair mapping. Parameters included here override any corresponding parameter defaults from the job definition. |

### PipeTargetCloudWatchLogsParameters

- Kind: structure
- The parameters for using an CloudWatch Logs log stream as a target.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `LogStreamName` | string | no | length 1..256 | The name of the log stream. |
| `Timestamp` | string | no | length 1..256; pattern `^\$(\.[\w/_-]+(\[(\d+\|\*)\])*)*$` | The time the event occurred, expressed as the number of milliseconds after Jan 1, 1970 00:00:00 UTC. |

### PipeTargetEcsTaskParameters

- Kind: structure
- The parameters for using an Amazon ECS task as a target.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `TaskDefinitionArn` | string | yes | length 1..1600; pattern `^arn:(aws[a-zA-Z0-9-]*):([a-zA-Z0-9\-]+):([a-z]{2,4}((-gov)\|(-de)\|(-iso([a-z]?)))?-[a-z]+(-\d{1})?)?:(\d{12})?:(.+)\|(\$(\.[\w/_-]+(\[(\d+\|\*)\])*)*)$` | The ARN of the task definition to use if the event target is an Amazon ECS task. |
| `TaskCount` | integer | no | range 1.. | The number of tasks to create based on `TaskDefinition`. The default is 1. |
| `LaunchType` | string | no |  | Specifies the launch type on which your task is running. The launch type that you specify here must match one of the launch type (compatibilities) of the target task. The `FARGATE` value is supported only in the Regions where Fargate with Amazon ECS is supported. For more information, see [Fargate on Amazon ECS](https://docs.aws.amazon.com/AmazonECS/latest/developerguide/AWS-Fargate.html) in the Amazon Elastic Container Service Developer Guide. |
| `NetworkConfiguration` | [NetworkConfiguration](shapes-1.md#networkconfiguration) | no |  | Use this structure if the Amazon ECS task uses the `awsvpc` network mode. This structure specifies the VPC subnets and security groups associated with the task, and whether a public IP address is to be used. This structure is required if `LaunchType` is `FARGATE` because the `awsvpc` mode is required for Fargate tasks.<br>If you specify `NetworkConfiguration` when the target ECS task does not use the `awsvpc` network mode, the task fails. |
| `PlatformVersion` | string | no |  | Specifies the platform version for the task. Specify only the numeric portion of the platform version, such as `1.1.0`.<br>This structure is used only if `LaunchType` is `FARGATE`. For more information about valid platform versions, see [Fargate Platform Versions](https://docs.aws.amazon.com/AmazonECS/latest/developerguide/platform_versions.html) in the Amazon Elastic Container Service Developer Guide. |
| `Group` | string | no |  | Specifies an Amazon ECS task group for the task. The maximum length is 255 characters. |
| `CapacityProviderStrategy` | list<[CapacityProviderStrategyItem](shapes-1.md#capacityproviderstrategyitem)> | no | length 0..6 | The capacity provider strategy to use for the task.<br>If a `capacityProviderStrategy` is specified, the `launchType` parameter must be omitted. If no `capacityProviderStrategy` or launchType is specified, the `defaultCapacityProviderStrategy` for the cluster is used. |
| `EnableECSManagedTags` | boolean | no | model default `false` | Specifies whether to enable Amazon ECS managed tags for the task. For more information, see [Tagging Your Amazon ECS Resources](https://docs.aws.amazon.com/AmazonECS/latest/developerguide/ecs-using-tags.html) in the Amazon Elastic Container Service Developer Guide. |
| `EnableExecuteCommand` | boolean | no | model default `false` | Whether or not to enable the execute command functionality for the containers in this task. If true, this enables execute command functionality on all containers in the task. |
| `PlacementConstraints` | list<[PlacementConstraint](shapes-1.md#placementconstraint)> | no | length 0..10 | An array of placement constraint objects to use for the task. You can specify up to 10 constraints per task (including constraints in the task definition and those specified at runtime). |
| `PlacementStrategy` | list<[PlacementStrategy](shapes-1.md#placementstrategy)> | no | length 0..5 | The placement strategy objects to use for the task. You can specify a maximum of five strategy rules per task. |
| `PropagateTags` | string | no |  | Specifies whether to propagate the tags from the task definition to the task. If no value is specified, the tags are not propagated. Tags can only be propagated to the task during task creation. To add tags to a task after task creation, use the `TagResource` API action. |
| `ReferenceId` | string | no | length 0..1024; sensitive | The reference ID to use for the task. |
| `Overrides` | [EcsTaskOverride](shapes-1.md#ecstaskoverride) | no |  | The overrides that are associated with a task. |
| `Tags` | list<[Tag](shapes-1.md#tag)> | no |  | The metadata that you apply to the task to help you categorize and organize them. Each tag consists of a key and an optional value, both of which you define. To learn more, see [RunTask](https://docs.aws.amazon.com/AmazonECS/latest/APIReference/API_RunTask.html#ECS-RunTask-request-tags) in the Amazon ECS API Reference. |

### PipeTargetEventBridgeEventBusParameters

- Kind: structure
- The parameters for using an EventBridge event bus as a target.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `EndpointId` | string | no | length 1..50; pattern `^[A-Za-z0-9\-]+[\.][A-Za-z0-9\-]+$`; sensitive | The URL subdomain of the endpoint. For example, if the URL for Endpoint is https://abcde.veo.endpoints.event.amazonaws.com, then the EndpointId is `abcde.veo`. |
| `DetailType` | string | no | length 1..128; sensitive | A free-form string, with a maximum of 128 characters, used to decide what fields to expect in the event detail. |
| `Source` | string | no | length 1..256; pattern `(?=[/\.\-_A-Za-z0-9]+)((?!aws\.).*)\|(\$(\.[\w/_-]+(\[(\d+\|\*)\])*)*)`; sensitive | The source of the event. |
| `Resources` | list<string> | no | length 0..10 | Amazon Web Services resources, identified by Amazon Resource Name (ARN), which the event primarily concerns. Any number, including zero, may be present. |
| `Time` | string | no | length 1..256; pattern `^\$(\.[\w/_-]+(\[(\d+\|\*)\])*)*$` | The time stamp of the event, per [RFC3339](https://www.rfc-editor.org/rfc/rfc3339.txt). If no time stamp is provided, the time stamp of the [PutEvents](https://docs.aws.amazon.com/eventbridge/latest/APIReference/API_PutEvents.html) call is used. |

### PipeTargetHttpParameters

- Kind: structure
- These are custom parameter to be used when the target is an API Gateway REST APIs or EventBridge ApiDestinations.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `PathParameterValues` | list<string> | no |  | The path parameter values to be used to populate API Gateway REST API or EventBridge ApiDestination path wildcards ("\*"). |
| `HeaderParameters` | map<string, string> | no |  | The headers that need to be sent as part of request invoking the API Gateway REST API or EventBridge ApiDestination. |
| `QueryStringParameters` | map<string, string> | no |  | The query string keys/values that need to be sent as part of request invoking the API Gateway REST API or EventBridge ApiDestination. |

### PipeTargetKinesisStreamParameters

- Kind: structure
- The parameters for using a Kinesis stream as a target.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `PartitionKey` | string | yes | length 0..256; sensitive | Determines which shard in the stream the data record is assigned to. Partition keys are Unicode strings with a maximum length limit of 256 characters for each key. Amazon Kinesis Data Streams uses the partition key as input to a hash function that maps the partition key and associated data to a specific shard. Specifically, an MD5 hash function is used to map partition keys to 128-bit integer values and to map associated data records to shards. As a result of this hashing mechanism, all data records with the same partition key map to the same shard within the stream. |

### PipeTargetLambdaFunctionParameters

- Kind: structure
- The parameters for using a Lambda function as a target.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `InvocationType` | string | no |  | Specify whether to invoke the function synchronously or asynchronously.<br>- `REQUEST_RESPONSE` (default) - Invoke synchronously. This corresponds to the `RequestResponse` option in the `InvocationType` parameter for the Lambda [Invoke](https://docs.aws.amazon.com/lambda/latest/dg/API_Invoke.html#API_Invoke_RequestSyntax) API.<br>- `FIRE_AND_FORGET` - Invoke asynchronously. This corresponds to the `Event` option in the `InvocationType` parameter for the Lambda [Invoke](https://docs.aws.amazon.com/lambda/latest/dg/API_Invoke.html#API_Invoke_RequestSyntax) API.<br>For more information, see [Invocation types](https://docs.aws.amazon.com/eventbridge/latest/userguide/eb-pipes.html#pipes-invocation) in the Amazon EventBridge User Guide. |

### PipeTargetParameters

- Kind: structure
- The parameters required to set up a target for your pipe.<br>For more information about pipe target parameters, including how to use dynamic path parameters, see [Target parameters](https://docs.aws.amazon.com/eventbridge/latest/userguide/eb-pipes-event-target.html) in the Amazon EventBridge User Guide.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `InputTemplate` | string | no | length 0..8192; sensitive | Valid JSON text passed to the target. In this case, nothing from the event itself is passed to the target. For more information, see [The JavaScript Object Notation (JSON) Data Interchange Format](http://www.rfc-editor.org/rfc/rfc7159.txt).<br>To remove an input template, specify an empty string. |
| `LambdaFunctionParameters` | [PipeTargetLambdaFunctionParameters](shapes-1.md#pipetargetlambdafunctionparameters) | no |  | The parameters for using a Lambda function as a target. |
| `StepFunctionStateMachineParameters` | [PipeTargetStateMachineParameters](shapes-1.md#pipetargetstatemachineparameters) | no |  | The parameters for using a Step Functions state machine as a target. |
| `KinesisStreamParameters` | [PipeTargetKinesisStreamParameters](shapes-1.md#pipetargetkinesisstreamparameters) | no |  | The parameters for using a Kinesis stream as a target. |
| `EcsTaskParameters` | [PipeTargetEcsTaskParameters](shapes-1.md#pipetargetecstaskparameters) | no |  | The parameters for using an Amazon ECS task as a target. |
| `BatchJobParameters` | [PipeTargetBatchJobParameters](shapes-1.md#pipetargetbatchjobparameters) | no |  | The parameters for using an Batch job as a target. |
| `SqsQueueParameters` | [PipeTargetSqsQueueParameters](shapes-1.md#pipetargetsqsqueueparameters) | no |  | The parameters for using a Amazon SQS stream as a target. |
| `HttpParameters` | [PipeTargetHttpParameters](shapes-1.md#pipetargethttpparameters) | no |  | These are custom parameter to be used when the target is an API Gateway REST APIs or EventBridge ApiDestinations. |
| `RedshiftDataParameters` | [PipeTargetRedshiftDataParameters](shapes-1.md#pipetargetredshiftdataparameters) | no |  | These are custom parameters to be used when the target is a Amazon Redshift cluster to invoke the Amazon Redshift Data API BatchExecuteStatement. |
| `SageMakerPipelineParameters` | [PipeTargetSageMakerPipelineParameters](shapes-1.md#pipetargetsagemakerpipelineparameters) | no |  | The parameters for using a SageMaker pipeline as a target. |
| `EventBridgeEventBusParameters` | [PipeTargetEventBridgeEventBusParameters](shapes-1.md#pipetargeteventbridgeeventbusparameters) | no |  | The parameters for using an EventBridge event bus as a target. |
| `CloudWatchLogsParameters` | [PipeTargetCloudWatchLogsParameters](shapes-1.md#pipetargetcloudwatchlogsparameters) | no |  | The parameters for using an CloudWatch Logs log stream as a target. |
| `TimestreamParameters` | [PipeTargetTimestreamParameters](shapes-1.md#pipetargettimestreamparameters) | no |  | The parameters for using a Timestream for LiveAnalytics table as a target. |

### PipeTargetRedshiftDataParameters

- Kind: structure
- These are custom parameters to be used when the target is a Amazon Redshift cluster to invoke the Amazon Redshift Data API BatchExecuteStatement.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `SecretManagerArn` | string | no | length 1..1600; pattern `^(^arn:aws([a-z]\|\-)*:secretsmanager:([a-z]{2,4}((-gov)\|(-de)\|(-iso([a-z]?)))?-[a-z]+(-\d{1})?):(\d{12}):secret:.+)\|(\$(\.[\w/_-]+(\[(\d+\|\*)\])*)*)$` | The name or ARN of the secret that enables access to the database. Required when authenticating using Secrets Manager. |
| `Database` | string | yes | length 1..64; sensitive | The name of the database. Required when authenticating using temporary credentials. |
| `DbUser` | string | no | length 1..128; sensitive | The database user name. Required when authenticating using temporary credentials. |
| `StatementName` | string | no | length 1..500; sensitive | The name of the SQL statement. You can name the SQL statement when you create it to identify the query. |
| `WithEvent` | boolean | no | model default `false` | Indicates whether to send an event back to EventBridge after the SQL statement runs. |
| `Sqls` | list<string> | yes | length 1..40 | The SQL statement text to run. |

### PipeTargetSageMakerPipelineParameters

- Kind: structure
- The parameters for using a SageMaker pipeline as a target.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `PipelineParameterList` | list<[SageMakerPipelineParameter](shapes-1.md#sagemakerpipelineparameter)> | no | length 0..200 | List of Parameter names and values for SageMaker Model Building Pipeline execution. |

### PipeTargetSqsQueueParameters

- Kind: structure
- The parameters for using a Amazon SQS stream as a target.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `MessageGroupId` | string | no | length 0..100; sensitive | The FIFO message group ID to use as the target. |
| `MessageDeduplicationId` | string | no | length 0..100; sensitive | This parameter applies only to FIFO (first-in-first-out) queues.<br>The token used for deduplication of sent messages. |

### PipeTargetStateMachineParameters

- Kind: structure
- The parameters for using a Step Functions state machine as a target.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `InvocationType` | string | no |  | Specify whether to invoke the Step Functions state machine synchronously or asynchronously.<br>- `REQUEST_RESPONSE` (default) - Invoke synchronously. For more information, see [StartSyncExecution](https://docs.aws.amazon.com/step-functions/latest/apireference/API_StartSyncExecution.html) in the Step Functions API Reference.<br>Note:<br>`REQUEST_RESPONSE` is not supported for `STANDARD` state machine workflows.<br>- `FIRE_AND_FORGET` - Invoke asynchronously. For more information, see [StartExecution](https://docs.aws.amazon.com/step-functions/latest/apireference/API_StartExecution.html) in the Step Functions API Reference.<br>For more information, see [Invocation types](https://docs.aws.amazon.com/eventbridge/latest/userguide/eb-pipes.html#pipes-invocation) in the Amazon EventBridge User Guide. |

### PipeTargetTimestreamParameters

- Kind: structure
- The parameters for using a Timestream for LiveAnalytics table as a target.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `TimeValue` | string | yes | length 1..256 | Dynamic path to the source data field that represents the time value for your data. |
| `EpochTimeUnit` | string | no |  | The granularity of the time units used. Default is `MILLISECONDS`.<br>Required if `TimeFieldType` is specified as `EPOCH`. |
| `TimeFieldType` | string | no |  | The type of time value used.<br>The default is `EPOCH`. |
| `TimestampFormat` | string | no | length 1..256 | How to format the timestamps. For example, `yyyy-MM-dd'T'HH:mm:ss'Z'`.<br>Required if `TimeFieldType` is specified as `TIMESTAMP_FORMAT`. |
| `VersionValue` | string | yes | length 1..256 | 64 bit version value or source data field that represents the version value for your data.<br>Write requests with a higher version number will update the existing measure values of the record and version. In cases where the measure value is the same, the version will still be updated.<br>Default value is 1.<br>Timestream for LiveAnalytics does not support updating partial measure values in a record.<br>Write requests for duplicate data with a higher version number will update the existing measure value and version. In cases where the measure value is the same, `Version` will still be updated. Default value is `1`.<br>Note:<br>`Version` must be `1` or greater, or you will receive a `ValidationException` error. |
| `DimensionMappings` | list<[DimensionMapping](shapes-1.md#dimensionmapping)> | yes | length 1..128 | Map source data to dimensions in the target Timestream for LiveAnalytics table.<br>For more information, see [Amazon Timestream for LiveAnalytics concepts](https://docs.aws.amazon.com/timestream/latest/developerguide/concepts.html) |
| `SingleMeasureMappings` | list<[SingleMeasureMapping](shapes-1.md#singlemeasuremapping)> | no | length 0..8192 | Mappings of single source data fields to individual records in the specified Timestream for LiveAnalytics table. |
| `MultiMeasureMappings` | list<[MultiMeasureMapping](shapes-1.md#multimeasuremapping)> | no | length 0..1024 | Maps multiple measures from the source event to the same record in the specified Timestream for LiveAnalytics table. |

### PlacementConstraint

- Kind: structure
- An object representing a constraint on task placement. To learn more, see [Task Placement Constraints](https://docs.aws.amazon.com/AmazonECS/latest/developerguide/task-placement-constraints.html) in the Amazon Elastic Container Service Developer Guide.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `type` | string | no |  | The type of constraint. Use distinctInstance to ensure that each task in a particular group is running on a different container instance. Use memberOf to restrict the selection to a group of valid candidates. |
| `expression` | string | no | length 0..2000; sensitive | A cluster query language expression to apply to the constraint. You cannot specify an expression if the constraint type is `distinctInstance`. To learn more, see [Cluster Query Language](https://docs.aws.amazon.com/AmazonECS/latest/developerguide/cluster-query-language.html) in the Amazon Elastic Container Service Developer Guide. |

### PlacementStrategy

- Kind: structure
- The task placement strategy for a task or service. To learn more, see [Task Placement Strategies](https://docs.aws.amazon.com/AmazonECS/latest/developerguide/task-placement-strategies.html) in the Amazon Elastic Container Service Service Developer Guide.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `type` | string | no |  | The type of placement strategy. The random placement strategy randomly places tasks on available candidates. The spread placement strategy spreads placement across available candidates evenly based on the field parameter. The binpack strategy places tasks on available candidates that have the least available amount of the resource that is specified with the field parameter. For example, if you binpack on memory, a task is placed on the instance with the least amount of remaining memory (but still enough to run the task). |
| `field` | string | no | length 0..255; sensitive | The field to apply the placement strategy against. For the spread placement strategy, valid values are instanceId (or host, which has the same effect), or any platform or custom attribute that is applied to a container instance, such as attribute:ecs.availability-zone. For the binpack placement strategy, valid values are cpu and memory. For the random placement strategy, this field is not used. |

### S3LogDestination

- Kind: structure
- The Amazon S3 logging configuration settings for the pipe.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `BucketName` | string | no |  | The name of the Amazon S3 bucket to which EventBridge delivers the log records for the pipe. |
| `Prefix` | string | no |  | The prefix text with which to begin Amazon S3 log object names.<br>For more information, see [Organizing objects using prefixes](https://docs.aws.amazon.com/AmazonS3/latest/userguide/using-prefixes.html) in the Amazon Simple Storage Service User Guide. |
| `BucketOwner` | string | no |  | The Amazon Web Services account that owns the Amazon S3 bucket to which EventBridge delivers the log records for the pipe. |
| `OutputFormat` | string | no |  | The format EventBridge uses for the log records.<br>EventBridge currently only supports `json` formatting. |

### S3LogDestinationParameters

- Kind: structure
- The Amazon S3 logging configuration settings for the pipe.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `BucketName` | string | yes | length 3..63 | Specifies the name of the Amazon S3 bucket to which EventBridge delivers the log records for the pipe. |
| `BucketOwner` | string | yes | pattern `^\d{12}$` | Specifies the Amazon Web Services account that owns the Amazon S3 bucket to which EventBridge delivers the log records for the pipe. |
| `OutputFormat` | string | no |  | How EventBridge should format the log records.<br>EventBridge currently only supports `json` formatting. |
| `Prefix` | string | no | length ..256 | Specifies any prefix text with which to begin Amazon S3 log object names.<br>You can use prefixes to organize the data that you store in Amazon S3 buckets. A prefix is a string of characters at the beginning of the object key name. A prefix can be any length, subject to the maximum length of the object key name (1,024 bytes). For more information, see [Organizing objects using prefixes](https://docs.aws.amazon.com/AmazonS3/latest/userguide/using-prefixes.html) in the Amazon Simple Storage Service User Guide. |

### SageMakerPipelineParameter

- Kind: structure
- Name/Value pair of a parameter to start execution of a SageMaker Model Building Pipeline.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Name` | string | yes | length 1..256; pattern `^[a-zA-Z0-9](-*[a-zA-Z0-9])*\|(\$(\.[\w/_-]+(\[(\d+\|\*)\])*)*)$`; sensitive | Name of parameter to start execution of a SageMaker Model Building Pipeline. |
| `Value` | string | yes | length 0..1024; sensitive | Value of parameter to start execution of a SageMaker Model Building Pipeline. |

### SelfManagedKafkaAccessConfigurationCredentials

- Kind: union
- The Secrets Manager secret that stores your stream credentials.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `BasicAuth` | string | no | length 1..1600; pattern `^(^arn:aws([a-z]\|\-)*:secretsmanager:([a-z]{2,4}((-gov)\|(-de)\|(-iso([a-z]?)))?-[a-z]+(-\d{1})?):(\d{12}):secret:.+)$` | The ARN of the Secrets Manager secret. |
| `SaslScram512Auth` | string | no | length 1..1600; pattern `^(^arn:aws([a-z]\|\-)*:secretsmanager:([a-z]{2,4}((-gov)\|(-de)\|(-iso([a-z]?)))?-[a-z]+(-\d{1})?):(\d{12}):secret:.+)$` | The ARN of the Secrets Manager secret. |
| `SaslScram256Auth` | string | no | length 1..1600; pattern `^(^arn:aws([a-z]\|\-)*:secretsmanager:([a-z]{2,4}((-gov)\|(-de)\|(-iso([a-z]?)))?-[a-z]+(-\d{1})?):(\d{12}):secret:.+)$` | The ARN of the Secrets Manager secret. |
| `ClientCertificateTlsAuth` | string | no | length 1..1600; pattern `^(^arn:aws([a-z]\|\-)*:secretsmanager:([a-z]{2,4}((-gov)\|(-de)\|(-iso([a-z]?)))?-[a-z]+(-\d{1})?):(\d{12}):secret:.+)$` | The ARN of the Secrets Manager secret. |

### SelfManagedKafkaAccessConfigurationVpc

- Kind: structure
- This structure specifies the VPC subnets and security groups for the stream, and whether a public IP address is to be used.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Subnets` | list<string> | no | length 1..16 | Specifies the subnets associated with the stream. These subnets must all be in the same VPC. You can specify as many as 16 subnets. |
| `SecurityGroup` | list<string> | no | length 1..5 | Specifies the security groups associated with the stream. These security groups must all be in the same VPC. You can specify as many as five security groups. |

### ServiceQuotaExceededException

- Kind: structure (error, client, HTTP 402)
- A quota has been exceeded.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `message` | string | yes |  |  |
| `resourceId` | string | yes |  | The ID of the resource that caused the exception. |
| `resourceType` | string | yes |  | The type of resource that caused the exception. |
| `serviceCode` | string | yes |  | The identifier of the service that caused the exception. |
| `quotaCode` | string | yes |  | The identifier of the quota that caused the exception. |

### SingleMeasureMapping

- Kind: structure
- Maps a single source data field to a single record in the specified Timestream for LiveAnalytics table.<br>For more information, see [Amazon Timestream for LiveAnalytics concepts](https://docs.aws.amazon.com/timestream/latest/developerguide/concepts.html)

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `MeasureValue` | string | yes | length 1..2048 | Dynamic path of the source field to map to the measure in the record. |
| `MeasureValueType` | string | yes |  | Data type of the source field. |
| `MeasureName` | string | yes | length 1..1024 | Target measure name for the measurement attribute in the Timestream table. |

### Tag

- Kind: structure
- A key-value pair associated with an Amazon Web Services resource. In EventBridge, rules and event buses support tagging.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Key` | string | yes | length 1..128 | A string you can use to assign a value. The combination of tag keys and values can help you organize and categorize your resources. |
| `Value` | string | yes | length 0..256; sensitive | The value for the specified tag key. |

### ThrottlingException

- Kind: structure (error, client, HTTP 429)
- An action was throttled.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `message` | string | yes |  |  |
| `serviceCode` | string | no |  | The identifier of the service that caused the exception. |
| `quotaCode` | string | no |  | The identifier of the quota that caused the exception. |
| `retryAfterSeconds` | integer | no |  | The number of seconds to wait before retrying the action that caused the exception. |

### UpdatePipeSourceActiveMQBrokerParameters

- Kind: structure
- The parameters for using an Active MQ broker as a source.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Credentials` | [MQBrokerAccessCredentials](shapes-1.md#mqbrokeraccesscredentials) | yes |  | The credentials needed to access the resource. |
| `BatchSize` | integer | no | range 1..10000 | The maximum number of records to include in each batch. |
| `MaximumBatchingWindowInSeconds` | integer | no | range 0..300 | The maximum length of a time to wait for events. |

### UpdatePipeSourceDynamoDBStreamParameters

- Kind: structure
- The parameters for using a DynamoDB stream as a source.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `BatchSize` | integer | no | range 1..10000 | The maximum number of records to include in each batch. |
| `DeadLetterConfig` | [DeadLetterConfig](shapes-1.md#deadletterconfig) | no |  | Define the target queue to send dead-letter queue events to. |
| `OnPartialBatchItemFailure` | string | no |  | Define how to handle item process failures. `AUTOMATIC_BISECT` halves each batch and retry each half until all the records are processed or there is one failed message left in the batch. |
| `MaximumBatchingWindowInSeconds` | integer | no | range 0..300 | The maximum length of a time to wait for events. |
| `MaximumRecordAgeInSeconds` | integer | no | range -1..604800 | Discard records older than the specified age. The default value is -1, which sets the maximum age to infinite. When the value is set to infinite, EventBridge never discards old records. |
| `MaximumRetryAttempts` | integer | no | range -1..10000 | Discard records after the specified number of retries. The default value is -1, which sets the maximum number of retries to infinite. When MaximumRetryAttempts is infinite, EventBridge retries failed records until the record expires in the event source. |
| `ParallelizationFactor` | integer | no | range 1..10 | The number of batches to process concurrently from each shard. The default value is 1. |

### UpdatePipeSourceKinesisStreamParameters

- Kind: structure
- The parameters for using a Kinesis stream as a source.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `BatchSize` | integer | no | range 1..10000 | The maximum number of records to include in each batch. |
| `DeadLetterConfig` | [DeadLetterConfig](shapes-1.md#deadletterconfig) | no |  | Define the target queue to send dead-letter queue events to. |
| `OnPartialBatchItemFailure` | string | no |  | Define how to handle item process failures. `AUTOMATIC_BISECT` halves each batch and retry each half until all the records are processed or there is one failed message left in the batch. |
| `MaximumBatchingWindowInSeconds` | integer | no | range 0..300 | The maximum length of a time to wait for events. |
| `MaximumRecordAgeInSeconds` | integer | no | range -1..604800 | Discard records older than the specified age. The default value is -1, which sets the maximum age to infinite. When the value is set to infinite, EventBridge never discards old records. |
| `MaximumRetryAttempts` | integer | no | range -1..10000 | Discard records after the specified number of retries. The default value is -1, which sets the maximum number of retries to infinite. When MaximumRetryAttempts is infinite, EventBridge retries failed records until the record expires in the event source. |
| `ParallelizationFactor` | integer | no | range 1..10 | The number of batches to process concurrently from each shard. The default value is 1. |

### UpdatePipeSourceManagedStreamingKafkaParameters

- Kind: structure
- The parameters for using an MSK stream as a source.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `BatchSize` | integer | no | range 1..10000 | The maximum number of records to include in each batch. |
| `Credentials` | [MSKAccessCredentials](shapes-1.md#mskaccesscredentials) | no |  | The credentials needed to access the resource. |
| `MaximumBatchingWindowInSeconds` | integer | no | range 0..300 | The maximum length of a time to wait for events. |

### UpdatePipeSourceParameters

- Kind: structure
- The parameters required to set up a source for your pipe.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `FilterCriteria` | [FilterCriteria](shapes-1.md#filtercriteria) | no |  | The collection of event patterns used to filter events.<br>To remove a filter, specify a `FilterCriteria` object with an empty array of `Filter` objects.<br>For more information, see [Events and Event Patterns](https://docs.aws.amazon.com/eventbridge/latest/userguide/eventbridge-and-event-patterns.html) in the Amazon EventBridge User Guide. |
| `KinesisStreamParameters` | [UpdatePipeSourceKinesisStreamParameters](shapes-1.md#updatepipesourcekinesisstreamparameters) | no |  | The parameters for using a Kinesis stream as a source. |
| `DynamoDBStreamParameters` | [UpdatePipeSourceDynamoDBStreamParameters](shapes-1.md#updatepipesourcedynamodbstreamparameters) | no |  | The parameters for using a DynamoDB stream as a source. |
| `SqsQueueParameters` | [UpdatePipeSourceSqsQueueParameters](shapes-1.md#updatepipesourcesqsqueueparameters) | no |  | The parameters for using a Amazon SQS stream as a source. |
| `ActiveMQBrokerParameters` | [UpdatePipeSourceActiveMQBrokerParameters](shapes-1.md#updatepipesourceactivemqbrokerparameters) | no |  | The parameters for using an Active MQ broker as a source. |
| `RabbitMQBrokerParameters` | [UpdatePipeSourceRabbitMQBrokerParameters](shapes-1.md#updatepipesourcerabbitmqbrokerparameters) | no |  | The parameters for using a Rabbit MQ broker as a source. |
| `ManagedStreamingKafkaParameters` | [UpdatePipeSourceManagedStreamingKafkaParameters](shapes-1.md#updatepipesourcemanagedstreamingkafkaparameters) | no |  | The parameters for using an MSK stream as a source. |
| `SelfManagedKafkaParameters` | [UpdatePipeSourceSelfManagedKafkaParameters](shapes-1.md#updatepipesourceselfmanagedkafkaparameters) | no |  | The parameters for using a self-managed Apache Kafka stream as a source.<br>A self managed cluster refers to any Apache Kafka cluster not hosted by Amazon Web Services. This includes both clusters you manage yourself, as well as those hosted by a third-party provider, such as [Confluent Cloud](https://www.confluent.io/), [CloudKarafka](https://www.cloudkarafka.com/), or [Redpanda](https://redpanda.com/). For more information, see [Apache Kafka streams as a source](https://docs.aws.amazon.com/eventbridge/latest/userguide/eb-pipes-kafka.html) in the Amazon EventBridge User Guide. |

### UpdatePipeSourceRabbitMQBrokerParameters

- Kind: structure
- The parameters for using a Rabbit MQ broker as a source.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Credentials` | [MQBrokerAccessCredentials](shapes-1.md#mqbrokeraccesscredentials) | yes |  | The credentials needed to access the resource. |
| `BatchSize` | integer | no | range 1..10000 | The maximum number of records to include in each batch. |
| `MaximumBatchingWindowInSeconds` | integer | no | range 0..300 | The maximum length of a time to wait for events. |

### UpdatePipeSourceSelfManagedKafkaParameters

- Kind: structure
- The parameters for using a self-managed Apache Kafka stream as a source.<br>A self managed cluster refers to any Apache Kafka cluster not hosted by Amazon Web Services. This includes both clusters you manage yourself, as well as those hosted by a third-party provider, such as [Confluent Cloud](https://www.confluent.io/), [CloudKarafka](https://www.cloudkarafka.com/), or [Redpanda](https://redpanda.com/). For more information, see [Apache Kafka streams as a source](https://docs.aws.amazon.com/eventbridge/latest/userguide/eb-pipes-kafka.html) in the Amazon EventBridge User Guide.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `BatchSize` | integer | no | range 1..10000 | The maximum number of records to include in each batch. |
| `MaximumBatchingWindowInSeconds` | integer | no | range 0..300 | The maximum length of a time to wait for events. |
| `Credentials` | [SelfManagedKafkaAccessConfigurationCredentials](shapes-1.md#selfmanagedkafkaaccessconfigurationcredentials) | no |  | The credentials needed to access the resource. |
| `ServerRootCaCertificate` | string | no | length 1..1600; pattern `^(^arn:aws([a-z]\|\-)*:secretsmanager:([a-z]{2,4}((-gov)\|(-de)\|(-iso([a-z]?)))?-[a-z]+(-\d{1})?):(\d{12}):secret:.+)$` | The ARN of the Secrets Manager secret used for certification. |
| `Vpc` | [SelfManagedKafkaAccessConfigurationVpc](shapes-1.md#selfmanagedkafkaaccessconfigurationvpc) | no |  | This structure specifies the VPC subnets and security groups for the stream, and whether a public IP address is to be used. |

### UpdatePipeSourceSqsQueueParameters

- Kind: structure
- The parameters for using a Amazon SQS stream as a source.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `BatchSize` | integer | no | range 1..10000 | The maximum number of records to include in each batch. |
| `MaximumBatchingWindowInSeconds` | integer | no | range 0..300 | The maximum length of a time to wait for events. |

### ValidationException

- Kind: structure (error, client, HTTP 400)
- Indicates that an error has occurred while performing a validate operation.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `message` | string | no |  |  |
| `fieldList` | list<[ValidationExceptionField](shapes-1.md#validationexceptionfield)> | no |  | The list of fields for which validation failed and the corresponding failure messages. |

### ValidationExceptionField

- Kind: structure
- Indicates that an error has occurred while performing a validate operation.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `name` | string | yes |  | The name of the exception. |
| `message` | string | yes |  | The message of the exception. |

## Notes

- Source: https://github.com/aws/api-models-aws/blob/5f67801665323ce243c208079783ed895324e99a/models/pipes/service/2015-10-07/pipes-2015-10-07.json (api-models-aws commit `5f67801665323ce243c208079783ed895324e99a`, 2026-11-30).

## Related

- [README](README.md)
