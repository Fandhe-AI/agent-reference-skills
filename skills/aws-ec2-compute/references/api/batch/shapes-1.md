---
source: https://github.com/aws/api-models-aws/blob/5f67801665323ce243c208079783ed895324e99a/models/batch/service/2016-08-10/batch-2016-08-10.json
---

# AWS Batch data types (batch) (part 1/2)

## Signature / Usage

Structures, unions, enums and errors referenced by the operations of `batch`.

Snippet taken from https://github.com/aws/api-models-aws/blob/5f67801665323ce243c208079783ed895324e99a/models/batch/service/2016-08-10/batch-2016-08-10.json#L8229-L8239 (shape `JobStateTimeLimitActionsState`, lines 8229-8239 of the model file, verbatim):

```json
    "com.amazonaws.batch#JobStateTimeLimitActionsState": {
      "type": "enum",
      "members": {
        "RUNNABLE": {
          "target": "smithy.api#Unit",
          "traits": {
            "smithy.api#enumValue": "RUNNABLE"
          }
        }
      }
    },
```

## Options / Props

### ArrayJobDependency

- Kind: enum

| Value | Description |
|---|---|
| `N_TO_N` |  |
| `SEQUENTIAL` |  |

### ArrayProperties

- Kind: structure
- An object that represents an Batch array job.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `size` | integer | no |  | The size of the array job. |

### ArrayPropertiesDetail

- Kind: structure
- An object that represents the array properties of a job.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `statusSummary` | map<string, integer> | no |  | A summary of the number of array job children in each available job status. This parameter is returned for parent array jobs. |
| `statusSummaryLastUpdatedAt` | long | no |  | The Unix timestamp (in milliseconds) for when the `statusSummary` was last updated. |
| `size` | integer | no |  | The size of the array job. This parameter is returned for parent array jobs. |
| `index` | integer | no |  | The job index within the array that's associated with this job. This parameter is returned for array job children. |

### ArrayPropertiesSummary

- Kind: structure
- An object that represents the array properties of a job.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `size` | integer | no |  | The size of the array job. This parameter is returned for parent array jobs. |
| `index` | integer | no |  | The job index within the array that's associated with this job. This parameter is returned for children of array jobs. |
| `statusSummary` | map<string, integer> | no |  | A summary of the number of array job children in each available job status. This parameter is returned for parent array jobs. |
| `statusSummaryLastUpdatedAt` | long | no |  | The Unix timestamp (in milliseconds) for when the `statusSummary` was last updated. |

### AssignPublicIp

- Kind: enum

| Value | Description |
|---|---|
| `ENABLED` |  |
| `DISABLED` |  |

### AttemptContainerDetail

- Kind: structure
- An object that represents the details of a container that's part of a job attempt.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `containerInstanceArn` | string | no |  | The Amazon Resource Name (ARN) of the Amazon ECS container instance that hosts the job attempt. |
| `taskArn` | string | no |  | The Amazon Resource Name (ARN) of the Amazon ECS task that's associated with the job attempt. Each container attempt receives a task ARN when they reach the `STARTING` status. |
| `exitCode` | integer | no |  | The exit code for the job attempt. A non-zero exit code is considered failed. |
| `reason` | string | no |  | A short (255 max characters) human-readable string to provide additional details for a running or stopped container. |
| `logStreamName` | string | no |  | The name of the CloudWatch Logs log stream that's associated with the container. The log group for Batch jobs is `/aws/batch/job`. Each container attempt receives a log stream name when they reach the `RUNNING` status. |
| `networkInterfaces` | list<[NetworkInterface](shapes-1.md#networkinterface)> | no |  | The network interfaces that are associated with the job attempt. |

### AttemptDetail

- Kind: structure
- An object that represents a job attempt.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `container` | [AttemptContainerDetail](shapes-1.md#attemptcontainerdetail) | no |  | The details for the container in this job attempt. |
| `startedAt` | long | no |  | The Unix timestamp (in milliseconds) for when the attempt was started (when the attempt transitioned from the `STARTING` state to the `RUNNING` state). |
| `stoppedAt` | long | no |  | The Unix timestamp (in milliseconds) for when the attempt was stopped (when the attempt transitioned from the `RUNNING` state to a terminal state, such as `SUCCEEDED` or `FAILED`). |
| `statusReason` | string | no |  | A short, human-readable string to provide additional details for the current status of the job attempt. |
| `taskProperties` | list<[AttemptEcsTaskDetails](shapes-1.md#attemptecstaskdetails)> | no |  | The properties for a task definition that describes the container and volume definitions of an Amazon ECS task. |

### AttemptEcsTaskDetails

- Kind: structure
- An object that represents the details of a task.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `containerInstanceArn` | string | no |  | The Amazon Resource Name (ARN) of the container instance that hosts the task. |
| `taskArn` | string | no |  | The ARN of the Amazon ECS task. |
| `containers` | list<[AttemptTaskContainerDetails](shapes-1.md#attempttaskcontainerdetails)> | no |  | A list of containers that are included in the `taskProperties` list. |

### AttemptTaskContainerDetails

- Kind: structure
- An object that represents the details of a container that's part of a job attempt.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `exitCode` | integer | no |  | The exit code for the container’s attempt. A non-zero exit code is considered failed. |
| `name` | string | no |  | The name of a container. |
| `reason` | string | no |  | A short (255 max characters) string that's easy to understand and provides additional details for a running or stopped container. |
| `logStreamName` | string | no |  | The name of the Amazon CloudWatch Logs log stream that's associated with the container. The log group for Batch jobs is `/aws/batch/job`. Each container attempt receives a log stream name when they reach the `RUNNING` status. |
| `networkInterfaces` | list<[NetworkInterface](shapes-1.md#networkinterface)> | no |  | The network interfaces that are associated with the job attempt. |

### CEState

- Kind: enum

| Value | Description |
|---|---|
| `ENABLED` |  |
| `DISABLED` |  |

### CEStatus

- Kind: enum

| Value | Description |
|---|---|
| `CREATING` |  |
| `UPDATING` |  |
| `DELETING` |  |
| `DELETED` |  |
| `VALID` |  |
| `INVALID` |  |

### CEType

- Kind: enum

| Value | Description |
|---|---|
| `MANAGED` |  |
| `UNMANAGED` |  |

### CRAllocationStrategy

- Kind: enum

| Value | Description |
|---|---|
| `BEST_FIT` |  |
| `BEST_FIT_PROGRESSIVE` |  |
| `BEST_FIT_PROGRESSIVE_ORDERED` |  |
| `SPOT_CAPACITY_OPTIMIZED` |  |
| `SPOT_PRICE_CAPACITY_OPTIMIZED` |  |
| `SPOT_CAPACITY_OPTIMIZED_PRIORITIZED` |  |

### CRType

- Kind: enum

| Value | Description |
|---|---|
| `EC2` |  |
| `SPOT` |  |
| `FARGATE` |  |
| `FARGATE_SPOT` |  |
| `ECS_MANAGED_INSTANCES` |  |

### CRUpdateAllocationStrategy

- Kind: enum

| Value | Description |
|---|---|
| `BEST_FIT_PROGRESSIVE` |  |
| `BEST_FIT_PROGRESSIVE_ORDERED` |  |
| `SPOT_CAPACITY_OPTIMIZED` |  |
| `SPOT_PRICE_CAPACITY_OPTIMIZED` |  |
| `SPOT_CAPACITY_OPTIMIZED_PRIORITIZED` |  |

### CancelJobsErrorDetail

- Kind: structure
- An object that contains the details of a job that couldn't be cancelled by a `CancelJobs` operation.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `job` | string | yes |  | The Batch job ID of the job that couldn't be cancelled. |
| `code` | string | yes |  | An error code that identifies the reason the job couldn't be cancelled. Valid values are:<br>- `ValidationException` – A job identifier in the request is malformed or isn't valid.<br>- `ClientException` – The request failed because of a client error.<br>- `ThrottlingException` – The request was throttled. Retry the request.<br>- `ServerException` – An internal error occurred. Retry the request.<br>- `AccessDenied` – The caller isn't authorized to perform the action on the specified job. |
| `message` | string | yes |  | A message that describes the reason the job couldn't be cancelled. |

### CapacityLimit

- Kind: structure
- Defines the type and maximum quantity of resources that can be allocated to service jobs in a service environment.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `maxCapacity` | integer | no |  | The maximum capacity available for the service environment. For a quota management enabled service environment, this value represents the maximum quantity of a particular resource type (specified by `capacityUnit`) that can be allocated to service jobs. For other service environments, this value represents the maximum quantity of all resources that can be allocated to service jobs.<br>For example, if `maxCapacity=50` and `capacityUnit=NUM_INSTANCES`, you can run up to 50 instances concurrently. If you run 5 SageMaker Training jobs that each use 10 instances, a subsequent job requiring 10 instances waits in the queue until capacity is available. In a quota management enabled service environment with `capacityUnit=ml.m5.large`, only `ml.m5.large` instances count against this limit, and jobs requiring other instance types wait until a matching capacity limit is configured. |
| `capacityUnit` | string | no |  | The unit of measure for the capacity limit, which defines how `maxCapacity` is interpreted. For `SAGEMAKER_TRAINING` jobs in a quota management enabled service environment, specify the [instance type](https://docs.aws.amazon.com/sagemaker/latest/APIReference/API_ResourceConfig.html#sagemaker-Type-ResourceConfig-InstanceType) (for example, `ml.m5.large`). Otherwise, use `NUM_INSTANCES`. |

### CapacityReservationRequest

- Kind: structure
- The capacity reservation configuration for Amazon ECS Managed Instances. Use this to target On-Demand Capacity Reservations or Reserved Instances.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `reservationGroupArn` | string | no |  | The Amazon Resource Name (ARN) of the capacity reservation group to target. |
| `reservationPreference` | string | no |  | The capacity reservation preference. Valid values:<br>- `RESERVATIONS_ONLY` — Use only capacity reservations.<br>- `RESERVATIONS_FIRST` — Prefer capacity reservations but fall back to On-Demand if unavailable.<br>- `RESERVATIONS_EXCLUDED` — Do not use capacity reservations. |

### ClientException

- Kind: structure (error, client, HTTP 400)
- These errors are usually caused by a client action. One example cause is using an action or resource on behalf of a user that doesn't have permissions to use the action or resource. Another cause is specifying an identifier that's not valid.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `message` | string | no |  |  |

### ComputeEnvironmentOrder

- Kind: structure
- The order that compute environments are tried in for job placement within a queue. Compute environments are tried in ascending order. For example, if two compute environments are associated with a job queue, the compute environment with a lower order integer value is tried for job placement first. Compute environments must be in the `VALID` state before you can associate them with a job queue. All of the compute environments must be either EC2 (`EC2` or `SPOT`) or Fargate (`FARGATE` or `FARGATE_SPOT`); Amazon EC2 and Fargate compute environments can't be mixed.<br>Note:<br>All compute environments that are associated with a job queue must share the same architecture. Batch doesn't support mixing compute environment architecture types in a single job queue.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `order` | integer | yes |  | The order of the compute environment. Compute environments are tried in ascending order. For example, if two compute environments are associated with a job queue, the compute environment with a lower `order` integer value is tried for job placement first. |
| `computeEnvironment` | string | yes |  | The Amazon Resource Name (ARN) of the compute environment. |

### ComputeScalingPolicy

- Kind: structure
- An object that represents a scaling policy for a compute environment.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `minScaleDownDelayMinutes` | integer | no |  | The minimum time (in minutes) that Batch keeps instances running in the compute environment after their jobs complete. For each instance, the delay period begins when the last job finishes. If no new jobs are placed on the instance during this delay, Batch terminates the instance once the delay expires.<br>Valid Range: Minimum value of 20. Maximum value of 10080. Use 0 to unset and disable the scale down delay.<br>Note:<br>Idle instances retained during the scale-down delay period are billable at standard EC2 pricing.<br>Note:<br>The scale down delay does not apply to:<br>- Instances being replaced during infrastructure updates<br>- Newly launched instances that have not yet run any jobs<br>- Spot instances reclaimed due to interruption |

### ConsumableResourceProperties

- Kind: structure
- Contains a list of consumable resources required by a job.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `consumableResourceList` | list<[ConsumableResourceRequirement](shapes-1.md#consumableresourcerequirement)> | no |  | The list of consumable resources required by a job. |

### ConsumableResourceRequirement

- Kind: structure
- Information about a consumable resource required to run a job.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `consumableResource` | string | no |  | The name or ARN of the consumable resource. |
| `quantity` | long | no |  | The quantity of the consumable resource that is needed. |

### ConsumableResourceSummary

- Kind: structure
- Current information about a consumable resource.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `consumableResourceArn` | string | yes |  | The Amazon Resource Name (ARN) of the consumable resource. |
| `consumableResourceName` | string | yes |  | The name of the consumable resource. |
| `totalQuantity` | long | no |  | The total amount of the consumable resource that is available. |
| `inUseQuantity` | long | no |  | The amount of the consumable resource that is currently in use. |
| `resourceType` | string | no |  | Indicates whether the resource is available to be re-used after a job completes. Can be one of:<br>- `REPLENISHABLE`<br>- `NON_REPLENISHABLE` |

### ContainerInsights

- Kind: enum
- Specifies the CloudWatch Container Insights mode for the compute environment.

| Value | Description |
|---|---|
| `ENABLED` |  |
| `ENHANCED` |  |
| `DISABLED` |  |

### ContainerOverrides

- Kind: structure
- The overrides that should be sent to a container.<br>For information about using Batch overrides when you connect event sources to targets, see [BatchContainerOverrides](https://docs.aws.amazon.com/eventbridge/latest/pipes-reference/API_BatchContainerOverrides.html).

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `vcpus` | integer | no | deprecated: This field is deprecated, use resourceRequirements instead. | This parameter is deprecated, use `resourceRequirements` to override the `vcpus` parameter that's set in the job definition. It's not supported for jobs running on Fargate resources. For jobs that run on Amazon EC2 resources, it overrides the `vcpus` parameter set in the job definition, but doesn't override any vCPU requirement specified in the `resourceRequirements` structure in the job definition. To override vCPU requirements that are specified in the `resourceRequirements` structure in the job definition, `resourceRequirements` must be specified in the `SubmitJob` request, with `type` set to `VCPU` and `value` set to the new value. For more information, see [Can't override job definition resource requirements](https://docs.aws.amazon.com/batch/latest/userguide/troubleshooting.html#override-resource-requirements) in the Batch User Guide. |
| `memory` | integer | no | deprecated: This field is deprecated, use resourceRequirements instead. | This parameter is deprecated, use `resourceRequirements` to override the memory requirements specified in the job definition. It's not supported for jobs running on Fargate resources. For jobs that run on Amazon EC2 resources, it overrides the `memory` parameter set in the job definition, but doesn't override any memory requirement that's specified in the `resourceRequirements` structure in the job definition. To override memory requirements that are specified in the `resourceRequirements` structure in the job definition, `resourceRequirements` must be specified in the `SubmitJob` request, with `type` set to `MEMORY` and `value` set to the new value. For more information, see [Can't override job definition resource requirements](https://docs.aws.amazon.com/batch/latest/userguide/troubleshooting.html#override-resource-requirements) in the Batch User Guide. |
| `command` | list<string> | no |  | The command to send to the container that overrides the default command from the Docker image or the job definition.<br>Note:<br>This parameter can't contain an empty string. |
| `instanceType` | string | no |  | The instance type to use for a multi-node parallel job.<br>Note:<br>This parameter isn't applicable to single-node container jobs or jobs that run on Fargate resources, and shouldn't be provided. |
| `environment` | list<[KeyValuePair](shapes-1.md#keyvaluepair)> | no |  | The environment variables to send to the container. You can add new environment variables, which are added to the container at launch, or you can override the existing environment variables from the Docker image or the job definition.<br>Note:<br>Environment variables cannot start with "`AWS_BATCH`". This naming convention is reserved for variables that Batch sets. |
| `resourceRequirements` | list<[ResourceRequirement](shapes-1.md#resourcerequirement)> | no |  | The type and amount of resources to assign to a container. This overrides the settings in the job definition. The supported resources include `GPU`, `MEMORY`, and `VCPU`. |

### ContainerSummary

- Kind: structure
- An object that represents summary details of a container within a job.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `exitCode` | integer | no |  | The exit code to return upon completion. |
| `reason` | string | no |  | A short (255 max characters) human-readable string to provide additional details for a running or stopped container. |

### Device

- Kind: structure
- An object that represents a container instance host device.<br>Note:<br>This object isn't applicable to jobs that are running on Fargate resources and shouldn't be provided.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `hostPath` | string | yes |  | The path for the device on the host container instance. |
| `containerPath` | string | no |  | The path inside the container that's used to expose the host device. By default, the `hostPath` value is used. |
| `permissions` | list<[DeviceCgroupPermission](shapes-1.md#devicecgrouppermission)> | no |  | The explicit permissions to provide to the container for the device. By default, the container has permissions for `read`, `write`, and `mknod` for the device. |

### DeviceCgroupPermission

- Kind: enum

| Value | Description |
|---|---|
| `READ` |  |
| `WRITE` |  |
| `MKNOD` |  |

### EFSAuthorizationConfig

- Kind: structure
- The authorization configuration details for the Amazon EFS file system.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `accessPointId` | string | no |  | The Amazon EFS access point ID to use. If an access point is specified, the root directory value specified in the `EFSVolumeConfiguration` must either be omitted or set to `/` which enforces the path set on the EFS access point. If an access point is used, transit encryption must be enabled in the `EFSVolumeConfiguration`. For more information, see [Working with Amazon EFS access points](https://docs.aws.amazon.com/efs/latest/ug/efs-access-points.html) in the Amazon Elastic File System User Guide. |
| `iam` | [EFSAuthorizationConfigIAM](shapes-1.md#efsauthorizationconfigiam) | no |  | Whether or not to use the Batch job IAM role defined in a job definition when mounting the Amazon EFS file system. If enabled, transit encryption must be enabled in the `EFSVolumeConfiguration`. If this parameter is omitted, the default value of `DISABLED` is used. For more information, see [Using Amazon EFS access points](https://docs.aws.amazon.com/batch/latest/userguide/efs-volumes.html#efs-volume-accesspoints) in the Batch User Guide. EFS IAM authorization requires that `TransitEncryption` be `ENABLED` and that a `JobRoleArn` is specified. |

### EFSAuthorizationConfigIAM

- Kind: enum

| Value | Description |
|---|---|
| `ENABLED` |  |
| `DISABLED` |  |

### EFSTransitEncryption

- Kind: enum

| Value | Description |
|---|---|
| `ENABLED` |  |
| `DISABLED` |  |

### EFSVolumeConfiguration

- Kind: structure
- This is used when you're using an Amazon Elastic File System file system for job storage. For more information, see [Amazon EFS Volumes](https://docs.aws.amazon.com/batch/latest/userguide/efs-volumes.html) in the Batch User Guide.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `fileSystemId` | string | yes |  | The Amazon EFS file system ID to use. |
| `rootDirectory` | string | no |  | The directory within the Amazon EFS file system to mount as the root directory inside the host. If this parameter is omitted, the root of the Amazon EFS volume is used instead. Specifying `/` has the same effect as omitting this parameter. The maximum length is 4,096 characters.<br>Important:<br>If an EFS access point is specified in the `authorizationConfig`, the root directory parameter must either be omitted or set to `/`, which enforces the path set on the Amazon EFS access point. |
| `transitEncryption` | [EFSTransitEncryption](shapes-1.md#efstransitencryption) | no |  | Determines whether to enable encryption for Amazon EFS data in transit between the Amazon ECS host and the Amazon EFS server. Transit encryption must be enabled if Amazon EFS IAM authorization is used. If this parameter is omitted, the default value of `DISABLED` is used. For more information, see [Encrypting data in transit](https://docs.aws.amazon.com/efs/latest/ug/encryption-in-transit.html) in the Amazon Elastic File System User Guide. |
| `transitEncryptionPort` | integer | no |  | The port to use when sending encrypted data between the Amazon ECS host and the Amazon EFS server. If you don't specify a transit encryption port, it uses the port selection strategy that the Amazon EFS mount helper uses. The value must be between 0 and 65,535. For more information, see [EFS mount helper](https://docs.aws.amazon.com/efs/latest/ug/efs-mount-helper.html) in the Amazon Elastic File System User Guide. |
| `authorizationConfig` | [EFSAuthorizationConfig](shapes-1.md#efsauthorizationconfig) | no |  | The authorization configuration details for the Amazon EFS file system. |

### Ec2Configuration

- Kind: structure
- Provides information used to select Amazon Machine Images (AMIs) for instances in the compute environment. If `Ec2Configuration` isn't specified, the default is `ECS_AL2023` ([Amazon ECS-optimized Amazon Linux 2023](https://docs.aws.amazon.com/AmazonECS/latest/developerguide/ecs-optimized_AMI.html)) for EC2 (ECS) compute environments and `EKS_AL2023` ([Amazon EKS-optimized Amazon Linux 2023 AMI](https://docs.aws.amazon.com/eks/latest/userguide/eks-optimized-ami.html)) for EKS compute environments.<br>Note:<br>This object isn't applicable to jobs that are running on Fargate resources.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `imageType` | string | yes | length 1..256 | The image type to match with the instance type to select an AMI. The supported values are different for `ECS` and `EKS` resources.<br>ECS<br>If the `imageIdOverride` parameter isn't specified, then a recent [Amazon ECS-optimized Amazon Linux 2023 AMI](https://docs.aws.amazon.com/AmazonECS/latest/developerguide/ecs-optimized_AMI.html) (`ECS_AL2023`) is used. If a new image type is specified in an update, but neither an `imageId` nor a `imageIdOverride` parameter is specified, then the latest Amazon ECS optimized AMI for that image type that's supported by Batch is used.<br>Important:<br>Amazon Web Services is ending support for Amazon ECS Amazon Linux 2-optimized and accelerated AMIs on June 30, 2026. On January 12, 2026, Batch changed the default AMI for new Amazon ECS compute environments from Amazon Linux 2 to Amazon Linux 2023. Effective June 30, 2026, Batch will block creation of new Amazon ECS compute environments using Batch-provided Amazon Linux 2 AMIs. We strongly recommend migrating your existing Batch Amazon ECS compute environments to Amazon Linux 2023 prior to June 30, 2026. For more information on upgrading from AL2 to AL2023, see [How to migrate from ECS AL2 to ECS AL2023](https://docs.aws.amazon.com/batch/latest/userguide/ecs-migration-2023.html) in the Batch User Guide.<br>ECS_AL2<br>[Amazon Linux 2](https://docs.aws.amazon.com/AmazonECS/latest/developerguide/ecs-optimized_AMI.html): Used for non-GPU instance families.<br>ECS_AL2_NVIDIA<br>[Amazon Linux 2 (GPU)](https://docs.aws.amazon.com/AmazonECS/latest/developerguide/ecs-optimized_AMI.html#gpuami): Used for GPU instance families (for example `P4` and `G4`) and non Amazon Web Services Graviton-based instance types.<br>ECS_AL2023<br>[Amazon Linux 2023](https://docs.aws.amazon.com/AmazonECS/latest/developerguide/ecs-optimized_AMI.html): Default for all non-GPU instance families.<br>Note:<br>Amazon Linux 2023 does not support `A1` instances.<br>ECS_AL2023_NVIDIA<br>[Amazon Linux 2023 (GPU)](https://docs.aws.amazon.com/AmazonECS/latest/developerguide/ecs-optimized_AMI.html#gpuami): Default for all GPU instance families and can be used for all non Amazon Web Services Graviton-based instance types.<br>Note:<br>ECS_AL2023_NVIDIA doesn't support `p3` and `g3` instance types.<br>EKS<br>If the `imageIdOverride` parameter isn't specified, then a recent [Amazon EKS-optimized Amazon Linux 2023 AMI](https://docs.aws.amazon.com/eks/latest/userguide/eks-optimized-ami.html) (`EKS_AL2023`) is used. If a new image type is specified in an update, but neither an `imageId` nor a `imageIdOverride` parameter is specified, then the latest Amazon EKS optimized AMI for that image type that Batch supports is used.<br>Important:<br>Amazon Linux 2023 AMIs are the default on Batch for Amazon EKS.<br>Amazon Web Services ended support for Amazon EKS AL2-optimized and AL2-accelerated AMIs on November 26, 2025. Batch Amazon EKS compute environments using Amazon Linux 2 will no longer receive software updates, security patches, or bug fixes from Amazon Web Services. We recommend migrating to Amazon Linux 2023. For more information on upgrading from AL2 to AL2023, see [How to upgrade from EKS AL2 to EKS AL2023](https://docs.aws.amazon.com/batch/latest/userguide/eks-migration-2023.html) in the Batch User Guide.<br>EKS_AL2<br>[Amazon Linux 2](https://docs.aws.amazon.com/eks/latest/userguide/eks-optimized-ami.html): Used for non-GPU instance families.<br>EKS_AL2_NVIDIA<br>[Amazon Linux 2 (accelerated)](https://docs.aws.amazon.com/eks/latest/userguide/eks-optimized-ami.html): Used for GPU instance families (for example, `P4` and `G4`) and can be used for all non Amazon Web Services Graviton-based instance types.<br>EKS_AL2023<br>[Amazon Linux 2023](https://docs.aws.amazon.com/eks/latest/userguide/eks-optimized-ami.html): Default for non-GPU instance families.<br>Note:<br>Amazon Linux 2023 does not support `A1` instances.<br>EKS_AL2023_NVIDIA<br>[Amazon Linux 2023 (accelerated)](https://docs.aws.amazon.com/eks/latest/userguide/eks-optimized-ami.html): Default for GPU instance families and can be used for all non Amazon Web Services Graviton-based instance types. |
| `imageIdOverride` | string | no | length 1..256 | The AMI ID used for instances launched in the compute environment that match the image type. This setting overrides the `imageId` set in the `computeResource` object.<br>Note:<br>The AMI that you choose for a compute environment must match the architecture of the instance types that you intend to use for that compute environment. For example, if your compute environment uses A1 instance types, the compute resource AMI that you choose must support ARM instances. Amazon ECS vends both x86 and ARM versions of the Amazon ECS-optimized Amazon Linux 2023 AMI. For more information, see [Amazon ECS-optimized Amazon Linux 2023 AMI](https://docs.aws.amazon.com/AmazonECS/latest/developerguide/ecs-optimized_AMI.html#ecs-optimized-ami-linux-variants.html) in the Amazon Elastic Container Service Developer Guide. |
| `batchImageStatus` | string | no |  | The status of the Batch-provided default AMIs associated with the `imageType`.<br>The field only appears after the compute environment has begun scaling instances using the `imageType`. The field is not present when an image is specified in `ComputeResources.imageId` (deprecated), the default launch template, or `Ec2Configuration.imageIdOverride`. The field is also not present when the compute environment has a launch template override. For more information on image selection, see [AMI selection order](https://docs.aws.amazon.com/batch/latest/userguide/ami-selection-order.html).<br>Note:<br>This field is read-only and only appears in the [DescribeComputeEnvironments](https://docs.aws.amazon.com/batch/latest/APIReference/API_DescribeComputeEnvironments.html) response.<br>- `LATEST` − Using the most recent AMI supported<br>- `UPDATE_AVAILABLE` − An updated AMI is available<br>- If a compute environment has multiple AMIs for the `imageType` and any one AMI has `UPDATE_AVAILABLE`, the status shows `UPDATE_AVAILABLE`.<br>- For compute environments that use `BEST_FIT` as their allocation strategy, you can perform a [blue/green update](https://docs.aws.amazon.com/batch/latest/userguide/blue-green-updates.html) to update the AMI.<br>- For all other compute environments, you can perform an [AMI version update](https://docs.aws.amazon.com/batch/latest/userguide/managing-ami-versions.html#updating-ami-versions) to update the AMI to the latest version. |
| `imageKubernetesVersion` | string | no | length 1..256 | The Kubernetes version for the compute environment. If you don't specify a value, the latest version that Batch supports is used. |

### EcsSettings

- Kind: structure
- The Amazon ECS settings for a compute environment, including the CloudWatch Container Insights mode. Use this structure with `CreateComputeEnvironment` and `UpdateComputeEnvironment`.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `containerInsights` | [ContainerInsights](shapes-1.md#containerinsights) | no |  | Specifies the CloudWatch Container Insights mode for the compute environment. Valid values are:<br>ENABLED<br>Turns on standard Container Insights, which collects CPU, memory, disk, and network utilization metrics for the compute environment.<br>ENHANCED<br>Turns on enhanced Container Insights, which collects the standard metrics along with additional per-task observability metrics.<br>DISABLED<br>Turns off Container Insights for the compute environment.<br>If you don't specify a value, the default is `DISABLED`. For more information, see [Container Insights](https://docs.aws.amazon.com/batch/latest/userguide/cloudwatch-container-insights.html) in the Batch User Guide. |

### EksAccessEntry

- Kind: structure
- Configures whether Batch manages an Amazon EKS access entry on the cluster for the compute environment. For information on how the fields interact with the cluster's `authenticationMode` and with other compute environments that share the cluster, see [Amazon EKS access entry authentication](https://docs.aws.amazon.com/batch/latest/userguide/eks-access-entries.html) in the Batch User Guide.<br>Note:<br>Setting `desiredState=ENABLED` on a single compute environment does not guarantee that Batch creates an access entry, and setting `desiredState=DISABLED` on a single compute environment does not guarantee that Batch deletes one. Batch compares the `desiredState` across all compute environments that target the same cluster. The Batch-managed access entry is created only when all compute environments have `desiredState=ENABLED`, and deleted only when all have `desiredState=DISABLED`. If you have multiple compute environments on the same cluster, set `desiredState` consistently across all of them to avoid uncertainty. For more information, see [Reconciling desiredState across compute environments](https://docs.aws.amazon.com/batch/latest/userguide/eks-access-entries.html#eks-access-entries-reconciliation) in the Batch User Guide.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `desiredState` | [EksAccessEntryDesiredState](shapes-1.md#eksaccessentrydesiredstate) | yes |  | The desired access entry state for the compute environment. Valid values:<br>ENABLED<br>Batch manages an access entry on the cluster for the compute environment.<br>DISABLED<br>Batch deletes the Batch-managed access entry for the cluster. This value is rejected if the cluster's `authenticationMode` is `API`, because such a cluster doesn't support the `aws-auth` ConfigMap.<br>INHERIT_FROM_CLUSTER<br>Batch defers to the cluster's current access entry `status`. On a cluster whose authentication mode is `API`, Batch creates and manages an access entry. On a cluster whose authentication mode is `API_AND_CONFIG_MAP` or `CONFIG_MAP`, Batch neither adds nor removes an access entry. |
| `status` | [EksAccessEntryStatus](shapes-1.md#eksaccessentrystatus) | no |  | The observed state of the access entry on the cluster. `ACTIVE` means that an access entry for the compute environment exists on the cluster and takes precedence over the `aws-auth` ConfigMap. `INACTIVE` means that no Batch-managed access entry is present. This is a read-only field returned by `DescribeComputeEnvironments`. |

### EksAccessEntryDesiredState

- Kind: enum
- The desired state for the Batch-managed Amazon EKS access entry on a compute environment.

| Value | Description |
|---|---|
| `ENABLED` |  |
| `DISABLED` |  |
| `INHERIT_FROM_CLUSTER` |  |

### EksAccessEntryStatus

- Kind: enum
- The observed state of the Batch-managed Amazon EKS access entry on a compute environment.

| Value | Description |
|---|---|
| `ACTIVE` |  |
| `INACTIVE` |  |

### EksAttemptContainerDetail

- Kind: structure
- An object that represents the details for an attempt for a job attempt that an Amazon EKS container runs.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `name` | string | no |  | The name of a container. |
| `containerID` | string | no |  | The ID for the container. |
| `exitCode` | integer | no |  | The exit code returned for the job attempt. A non-zero exit code is considered failed. |
| `reason` | string | no |  | A short (255 max characters) human-readable string to provide additional details for a running or stopped container. |

### EksAttemptDetail

- Kind: structure
- An object that represents the details of a job attempt for a job attempt by an Amazon EKS container.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `containers` | list<[EksAttemptContainerDetail](shapes-1.md#eksattemptcontainerdetail)> | no |  | The details for the final status of the containers for this job attempt. |
| `initContainers` | list<[EksAttemptContainerDetail](shapes-1.md#eksattemptcontainerdetail)> | no |  | The details for the init containers. |
| `eksClusterArn` | string | no |  | The Amazon Resource Name (ARN) of the Amazon EKS cluster. |
| `podName` | string | no |  | The name of the pod for this job attempt. |
| `podNamespace` | string | no |  | The namespace of the Amazon EKS cluster that the pod exists in. |
| `nodeName` | string | no |  | The name of the node for this job attempt. |
| `startedAt` | long | no |  | The Unix timestamp (in milliseconds) for when the attempt was started (when the attempt transitioned from the `STARTING` state to the `RUNNING` state). |
| `stoppedAt` | long | no |  | The Unix timestamp (in milliseconds) for when the attempt was stopped. This happens when the attempt transitioned from the `RUNNING` state to a terminal state, such as `SUCCEEDED` or `FAILED`. |
| `statusReason` | string | no |  | A short, human-readable string to provide additional details for the current status of the job attempt. |

### EksConfiguration

- Kind: structure
- Configuration for the Amazon EKS cluster that supports the Batch compute environment. The cluster must exist before the compute environment can be created.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `eksClusterArn` | string | yes |  | The Amazon Resource Name (ARN) of the Amazon EKS cluster. An example is `arn:aws:eks:us-east-1:123456789012:cluster/ClusterForBatch`. |
| `kubernetesNamespace` | string | yes |  | The namespace of the Amazon EKS cluster. Batch manages pods in this namespace. The value can't left empty or null. It must be fewer than 64 characters long, can't be set to `default`, can't start with "`kube-`," and must match this regular expression: `^[a-z0-9]([-a-z0-9]*[a-z0-9])?$`. For more information, see [Namespaces](https://kubernetes.io/docs/concepts/overview/working-with-objects/namespaces/) in the Kubernetes documentation. |
| `accessEntry` | [EksAccessEntry](shapes-1.md#eksaccessentry) | no |  | The Batch-managed Amazon EKS access entry for the compute environment. Set `desiredState` to declare whether Batch manages an access entry on the cluster. In a `DescribeComputeEnvironments` response, `desiredState` is the value that Batch recorded for the compute environment and `status` is the observed state of the access entry on the cluster. To change the access entry on an existing compute environment, use [`EksConfigurationUpdate.accessEntry`](https://docs.aws.amazon.com/batch/latest/APIReference/API_EksConfigurationUpdate.html#Batch-Type-EksConfigurationUpdate-accessEntry).<br>Whether the entry is provisioned on the cluster depends on the cluster's `authenticationMode` and the `desiredState` recorded for each Batch compute environment targeting the cluster. For more information, see [Amazon EKS access entry authentication](https://docs.aws.amazon.com/batch/latest/userguide/eks-access-entries.html) in the Batch User Guide.<br>If you don't specify this field, Batch doesn't record a `desiredState` for the compute environment and `DescribeComputeEnvironments` doesn't return one. For the purpose of provisioning the access entry, Batch behaves as it does for `INHERIT_FROM_CLUSTER`. |

### EksConfigurationUpdate

- Kind: structure
- An object that represents the attributes of an Batch compute environment's Amazon EKS configuration that can be updated. Currently `accessEntry` is the only attribute that you can change after the compute environment is created. For more information, see [Amazon EKS access entry authentication](https://docs.aws.amazon.com/batch/latest/userguide/eks-access-entries.html) in the Batch User Guide.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `accessEntry` | [EksAccessEntry](shapes-1.md#eksaccessentry) | no |  | The updated access entry configuration for the compute environment. Set `desiredState` to declare whether Batch will manage an access entry on the cluster. For the accepted values, see [`EksAccessEntry`](https://docs.aws.amazon.com/batch/latest/APIReference/API_EksAccessEntry.html). |

### EksContainer

- Kind: structure
- EKS container properties are used in job definitions for Amazon EKS based job definitions to describe the properties for a container node in the pod that's launched as part of a job. This can't be specified for Amazon ECS based job definitions.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `name` | string | no |  | The name of the container. If the name isn't specified, the default name "`Default`" is used. Each container in a pod must have a unique name. |
| `image` | string | yes |  | The Docker image used to start the container. |
| `imagePullPolicy` | string | no |  | The image pull policy for the container. Supported values are `Always`, `IfNotPresent`, and `Never`. This parameter defaults to `IfNotPresent`. However, if the `:latest` tag is specified, it defaults to `Always`. For more information, see [Updating images](https://kubernetes.io/docs/concepts/containers/images/#updating-images) in the Kubernetes documentation. |
| `command` | list<string> | no |  | The entrypoint for the container. This isn't run within a shell. If this isn't specified, the `ENTRYPOINT` of the container image is used. Environment variable references are expanded using the container's environment.<br>If the referenced environment variable doesn't exist, the reference in the command isn't changed. For example, if the reference is to "`$(NAME1)`" and the `NAME1` environment variable doesn't exist, the command string will remain "`$(NAME1)`." `$$` is replaced with `$` and the resulting string isn't expanded. For example, `$$(VAR_NAME)` will be passed as `$(VAR_NAME)` whether or not the `VAR_NAME` environment variable exists. The entrypoint can't be updated. For more information, see [ENTRYPOINT](https://docs.docker.com/engine/reference/builder/#entrypoint) in the Dockerfile reference and [Define a command and arguments for a container](https://kubernetes.io/docs/tasks/inject-data-application/define-command-argument-container/) and [Entrypoint](https://kubernetes.io/docs/reference/kubernetes-api/workload-resources/pod-v1/#entrypoint) in the Kubernetes documentation. |
| `args` | list<string> | no |  | An array of arguments to the entrypoint. If this isn't specified, the `CMD` of the container image is used. This corresponds to the `args` member in the [Entrypoint](https://kubernetes.io/docs/reference/kubernetes-api/workload-resources/pod-v1/#entrypoint) portion of the [Pod](https://kubernetes.io/docs/reference/kubernetes-api/workload-resources/pod-v1/) in Kubernetes. Environment variable references are expanded using the container's environment.<br>If the referenced environment variable doesn't exist, the reference in the command isn't changed. For example, if the reference is to "`$(NAME1)`" and the `NAME1` environment variable doesn't exist, the command string will remain "`$(NAME1)`." `$$` is replaced with `$`, and the resulting string isn't expanded. For example, `$$(VAR_NAME)` is passed as `$(VAR_NAME)` whether or not the `VAR_NAME` environment variable exists. For more information, see [Dockerfile reference: CMD](https://docs.docker.com/engine/reference/builder/#cmd) and [Define a command and arguments for a pod](https://kubernetes.io/docs/tasks/inject-data-application/define-command-argument-container/) in the Kubernetes documentation. |
| `env` | list<[EksContainerEnvironmentVariable](shapes-1.md#ekscontainerenvironmentvariable)> | no |  | The environment variables to pass to a container.<br>Note:<br>Environment variables cannot start with "`AWS_BATCH`". This naming convention is reserved for variables that Batch sets. |
| `resources` | [EksContainerResourceRequirements](shapes-1.md#ekscontainerresourcerequirements) | no |  | The type and amount of resources to assign to a container. The supported resources include `memory`, `cpu`, and `nvidia.com/gpu`. For more information, see [Resource management for pods and containers](https://kubernetes.io/docs/concepts/configuration/manage-resources-containers/) in the Kubernetes documentation. |
| `volumeMounts` | list<[EksContainerVolumeMount](shapes-1.md#ekscontainervolumemount)> | no |  | The volume mounts for the container. Batch supports `emptyDir`, `hostPath`, and `secret` volume types. For more information about volumes and volume mounts in Kubernetes, see [Volumes](https://kubernetes.io/docs/concepts/storage/volumes/) in the Kubernetes documentation. |
| `securityContext` | [EksContainerSecurityContext](shapes-1.md#ekscontainersecuritycontext) | no |  | The security context for a job. For more information, see [Configure a security context for a pod or container](https://kubernetes.io/docs/tasks/configure-pod-container/security-context/) in the Kubernetes documentation. |

### EksContainerDetail

- Kind: structure
- The details for container properties that are returned by `DescribeJobs` for jobs that use Amazon EKS.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `name` | string | no |  | The name of the container. If the name isn't specified, the default name "`Default`" is used. Each container in a pod must have a unique name. |
| `image` | string | no |  | The Docker image used to start the container. |
| `imagePullPolicy` | string | no |  | The image pull policy for the container. Supported values are `Always`, `IfNotPresent`, and `Never`. This parameter defaults to `Always` if the `:latest` tag is specified, `IfNotPresent` otherwise. For more information, see [Updating images](https://kubernetes.io/docs/concepts/containers/images/#updating-images) in the Kubernetes documentation. |
| `command` | list<string> | no |  | The entrypoint for the container. For more information, see [Entrypoint](https://kubernetes.io/docs/reference/kubernetes-api/workload-resources/pod-v1/#entrypoint) in the Kubernetes documentation. |
| `args` | list<string> | no |  | An array of arguments to the entrypoint. If this isn't specified, the `CMD` of the container image is used. This corresponds to the `args` member in the [Entrypoint](https://kubernetes.io/docs/reference/kubernetes-api/workload-resources/pod-v1/#entrypoint) portion of the [Pod](https://kubernetes.io/docs/reference/kubernetes-api/workload-resources/pod-v1/) in Kubernetes. Environment variable references are expanded using the container's environment.<br>If the referenced environment variable doesn't exist, the reference in the command isn't changed. For example, if the reference is to "`$(NAME1)`" and the `NAME1` environment variable doesn't exist, the command string will remain "`$(NAME1)`". `$$` is replaced with `$` and the resulting string isn't expanded. For example, `$$(VAR_NAME)` is passed as `$(VAR_NAME)` whether or not the `VAR_NAME` environment variable exists. For more information, see [Dockerfile reference: CMD](https://docs.docker.com/engine/reference/builder/#cmd) and [Define a command and arguments for a pod](https://kubernetes.io/docs/tasks/inject-data-application/define-command-argument-container/) in the Kubernetes documentation. |
| `env` | list<[EksContainerEnvironmentVariable](shapes-1.md#ekscontainerenvironmentvariable)> | no |  | The environment variables to pass to a container.<br>Note:<br>Environment variables cannot start with "`AWS_BATCH`". This naming convention is reserved for variables that Batch sets. |
| `resources` | [EksContainerResourceRequirements](shapes-1.md#ekscontainerresourcerequirements) | no |  | The type and amount of resources to assign to a container. The supported resources include `memory`, `cpu`, and `nvidia.com/gpu`. For more information, see [Resource management for pods and containers](https://kubernetes.io/docs/concepts/configuration/manage-resources-containers/) in the Kubernetes documentation. |
| `exitCode` | integer | no |  | The exit code returned for the job attempt. A non-zero exit code is considered failed. |
| `reason` | string | no |  | A short human-readable string to provide additional details for a running or stopped container. It can be up to 255 characters long. |
| `volumeMounts` | list<[EksContainerVolumeMount](shapes-1.md#ekscontainervolumemount)> | no |  | The volume mounts for the container. Batch supports `emptyDir`, `hostPath`, and `secret` volume types. For more information about volumes and volume mounts in Kubernetes, see [Volumes](https://kubernetes.io/docs/concepts/storage/volumes/) in the Kubernetes documentation. |
| `securityContext` | [EksContainerSecurityContext](shapes-1.md#ekscontainersecuritycontext) | no |  | The security context for a job. For more information, see [Configure a security context for a pod or container](https://kubernetes.io/docs/tasks/configure-pod-container/security-context/) in the Kubernetes documentation. |

### EksContainerEnvironmentVariable

- Kind: structure
- An environment variable.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `name` | string | yes |  | The name of the environment variable. |
| `value` | string | no |  | The value of the environment variable. |

### EksContainerLinuxCapabilities

- Kind: structure
- The Linux capabilities for the container. For more information, see [Set capabilities for a container](https://kubernetes.io/docs/tasks/configure-pod-container/security-context/#set-capabilities-for-a-container) in the Kubernetes documentation.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `add` | list<string> | no | length 0..64 | The Linux capabilities to add to the default capability set for the container. This parameter contains up to 64 values. Specify capability names without the `CAP_` prefix. |
| `drop` | list<string> | no | length 0..64 | The Linux capabilities to remove from the default capability set for the container. This parameter contains up to 64 values. Specify capability names without the `CAP_` prefix. |

### EksContainerOverride

- Kind: structure
- Object representing any Kubernetes overrides to a job definition that's used in a [SubmitJob](https://docs.aws.amazon.com/batch/latest/APIReference/API_SubmitJob.html) API operation.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `name` | string | no |  | A pointer to the container that you want to override. The name must match a unique container name that you wish to override. |
| `image` | string | no |  | The override of the Docker image that's used to start the container. |
| `command` | list<string> | no |  | The command to send to the container that overrides the default command from the Docker image or the job definition. |
| `args` | list<string> | no |  | The arguments to the entrypoint to send to the container that overrides the default arguments from the Docker image or the job definition. For more information, see [Dockerfile reference: CMD](https://docs.docker.com/engine/reference/builder/#cmd) and [Define a command an arguments for a pod](https://kubernetes.io/docs/tasks/inject-data-application/define-command-argument-container/) in the Kubernetes documentation. |
| `env` | list<[EksContainerEnvironmentVariable](shapes-1.md#ekscontainerenvironmentvariable)> | no |  | The environment variables to send to the container. You can add new environment variables, which are added to the container at launch. Or, you can override the existing environment variables from the Docker image or the job definition.<br>Note:<br>Environment variables cannot start with "`AWS_BATCH`". This naming convention is reserved for variables that Batch sets. |
| `resources` | [EksContainerResourceRequirements](shapes-1.md#ekscontainerresourcerequirements) | no |  | The type and amount of resources to assign to a container. These override the settings in the job definition. The supported resources include `memory`, `cpu`, and `nvidia.com/gpu`. For more information, see [Resource management for pods and containers](https://kubernetes.io/docs/concepts/configuration/manage-resources-containers/) in the Kubernetes documentation. |

### EksContainerResourceRequirements

- Kind: structure
- The type and amount of resources to assign to a container. The supported resources include `memory`, `cpu`, and `nvidia.com/gpu`. For more information, see [Resource management for pods and containers](https://kubernetes.io/docs/concepts/configuration/manage-resources-containers/) in the Kubernetes documentation.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `limits` | map<string, string> | no |  | The type and quantity of the resources to reserve for the container. The values vary based on the `name` that's specified. Resources can be requested using either the `limits` or the `requests` objects.<br>memory<br>The memory hard limit (in MiB) for the container, using whole integers, with a "Mi" suffix. If your container attempts to exceed the memory specified, the container is terminated. You must specify at least 4 MiB of memory for a job. `memory` can be specified in `limits`, `requests`, or both. If `memory` is specified in both places, then the value that's specified in `limits` must be equal to the value that's specified in `requests`.<br>Note:<br>To maximize your resource utilization, provide your jobs with as much memory as possible for the specific instance type that you are using. To learn how, see [Memory management](https://docs.aws.amazon.com/batch/latest/userguide/memory-management.html) in the Batch User Guide.<br>cpu<br>The number of CPUs that's reserved for the container. Values must be an even multiple of `0.25`. `cpu` can be specified in `limits`, `requests`, or both. If `cpu` is specified in both places, then the value that's specified in `limits` must be at least as large as the value that's specified in `requests`.<br>nvidia.com/gpu<br>The number of GPUs that's reserved for the container. Values must be a whole integer. `memory` can be specified in `limits`, `requests`, or both. If `memory` is specified in both places, then the value that's specified in `limits` must be equal to the value that's specified in `requests`. |
| `requests` | map<string, string> | no |  | The type and quantity of the resources to request for the container. The values vary based on the `name` that's specified. Resources can be requested by using either the `limits` or the `requests` objects.<br>memory<br>The memory hard limit (in MiB) for the container, using whole integers, with a "Mi" suffix. If your container attempts to exceed the memory specified, the container is terminated. You must specify at least 4 MiB of memory for a job. `memory` can be specified in `limits`, `requests`, or both. If `memory` is specified in both, then the value that's specified in `limits` must be equal to the value that's specified in `requests`.<br>Note:<br>If you're trying to maximize your resource utilization by providing your jobs as much memory as possible for a particular instance type, see [Memory management](https://docs.aws.amazon.com/batch/latest/userguide/memory-management.html) in the Batch User Guide.<br>cpu<br>The number of CPUs that are reserved for the container. Values must be an even multiple of `0.25`. `cpu` can be specified in `limits`, `requests`, or both. If `cpu` is specified in both, then the value that's specified in `limits` must be at least as large as the value that's specified in `requests`.<br>nvidia.com/gpu<br>The number of GPUs that are reserved for the container. Values must be a whole integer. `nvidia.com/gpu` can be specified in `limits`, `requests`, or both. If `nvidia.com/gpu` is specified in both, then the value that's specified in `limits` must be equal to the value that's specified in `requests`. |

### EksContainerSecurityContext

- Kind: structure
- The security context for a job. For more information, see [Configure a security context for a pod or container](https://kubernetes.io/docs/tasks/configure-pod-container/security-context/) in the Kubernetes documentation.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `runAsUser` | long | no |  | When this parameter is specified, the container is run as the specified user ID (`uid`). If this parameter isn't specified, the default is the user that's specified in the image metadata. The supported value range is `0` through `2147483647`. This parameter maps to `RunAsUser` and `MustRunAs` policy in the [Users and groups pod security policies](https://kubernetes.io/docs/concepts/security/pod-security-policy/#users-and-groups) in the Kubernetes documentation. |
| `runAsGroup` | long | no |  | When this parameter is specified, the container is run as the specified group ID (`gid`). If this parameter isn't specified, the default is the group that's specified in the image metadata. The supported value range is `0` through `2147483647`. This parameter maps to `RunAsGroup` and `MustRunAs` policy in the [Users and groups pod security policies](https://kubernetes.io/docs/concepts/security/pod-security-policy/#users-and-groups) in the Kubernetes documentation. |
| `privileged` | boolean | no |  | When this parameter is `true`, the container is given elevated permissions on the host container instance. The level of permissions are similar to the `root` user permissions. The default value is `false`. This parameter maps to `privileged` policy in the [Privileged pod security policies](https://kubernetes.io/docs/concepts/security/pod-security-policy/#privileged) in the Kubernetes documentation. |
| `allowPrivilegeEscalation` | boolean | no |  | Whether or not a container or a Kubernetes pod is allowed to gain more privileges than its parent process. The default value is `false`. |
| `readOnlyRootFilesystem` | boolean | no |  | When this parameter is `true`, the container is given read-only access to its root file system. The default value is `false`. This parameter maps to `ReadOnlyRootFilesystem` policy in the [Volumes and file systems pod security policies](https://kubernetes.io/docs/concepts/security/pod-security-policy/#volumes-and-file-systems) in the Kubernetes documentation. |
| `runAsNonRoot` | boolean | no |  | When this parameter is specified, the container is run as a user with a `uid` other than 0. If this parameter isn't specified, so such rule is enforced. This parameter maps to `RunAsUser` and `MustRunAsNonRoot` policy in the [Users and groups pod security policies](https://kubernetes.io/docs/concepts/security/pod-security-policy/#users-and-groups) in the Kubernetes documentation. |
| `capabilities` | [EksContainerLinuxCapabilities](shapes-1.md#ekscontainerlinuxcapabilities) | no |  | Adds or removes Linux capabilities from the container's default capability set. With Linux capabilities, you can grant specific privileges without granting full root permissions. |
| `seccompProfile` | [EksSeccompProfile](shapes-1.md#eksseccompprofile) | no |  | The seccomp profile for the container. A container-level seccomp profile overrides the profile in the pod security context, which defines security settings that apply to all containers in the pod unless a container overrides them. If this parameter isn't specified, the container uses the pod security context's seccomp profile when one is specified. |

### EksContainerVolumeMount

- Kind: structure
- The volume mounts for a container for an Amazon EKS job. For more information about volumes and volume mounts in Kubernetes, see [Volumes](https://kubernetes.io/docs/concepts/storage/volumes/) in the Kubernetes documentation.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `name` | string | no |  | The name the volume mount. This must match the name of one of the volumes in the pod. |
| `mountPath` | string | no |  | The path on the container where the volume is mounted. |
| `subPath` | string | no |  | A sub-path inside the referenced volume instead of its root. |
| `readOnly` | boolean | no |  | If this value is `true`, the container has read-only access to the volume. Otherwise, the container can write to the volume. The default value is `false`. |

### EksEmptyDir

- Kind: structure
- Specifies the configuration of a Kubernetes `emptyDir` volume. An `emptyDir` volume is first created when a pod is assigned to a node. It exists as long as that pod is running on that node. The `emptyDir` volume is initially empty. All containers in the pod can read and write the files in the `emptyDir` volume. However, the `emptyDir` volume can be mounted at the same or different paths in each container. When a pod is removed from a node for any reason, the data in the `emptyDir` is deleted permanently. For more information, see [emptyDir](https://kubernetes.io/docs/concepts/storage/volumes/#emptydir) in the Kubernetes documentation.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `medium` | string | no |  | The medium to store the volume. The default value is an empty string, which uses the storage of the node.<br>""<br>(Default) Use the disk storage of the node.<br>"Memory"<br>Use the `tmpfs` volume that's backed by the RAM of the node. Contents of the volume are lost when the node reboots, and any storage on the volume counts against the container's memory limit. |
| `sizeLimit` | string | no | length 1..256 | The maximum size of the volume. By default, there's no maximum size defined. |

### EksHostPath

- Kind: structure
- Specifies the configuration of a Kubernetes `hostPath` volume. A `hostPath` volume mounts an existing file or directory from the host node's filesystem into your pod. For more information, see [hostPath](https://kubernetes.io/docs/concepts/storage/volumes/#hostpath) in the Kubernetes documentation.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `path` | string | no |  | The path of the file or directory on the host to mount into containers on the pod. |

### EksMetadata

- Kind: structure
- Describes and uniquely identifies Kubernetes resources. For example, the compute environment that a pod runs in or the `jobID` for a job running in the pod. For more information, see [Understanding Kubernetes Objects](https://kubernetes.io/docs/concepts/overview/working-with-objects/kubernetes-objects/) in the Kubernetes documentation.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `labels` | map<string, string> | no |  | Key-value pairs used to identify, sort, and organize cube resources. Can contain up to 63 uppercase letters, lowercase letters, numbers, hyphens (-), and underscores (\_). Labels can be added or modified at any time. Each resource can have multiple labels, but each key must be unique for a given object. |
| `annotations` | map<string, string> | no |  | Key-value pairs used to attach arbitrary, non-identifying metadata to Kubernetes objects. Valid annotation keys have two segments: an optional prefix and a name, separated by a slash (/).<br>- The prefix is optional and must be 253 characters or less. If specified, the prefix must be a DNS subdomain− a series of DNS labels separated by dots (.), and it must end with a slash (/).<br>- The name segment is required and must be 63 characters or less. It can include alphanumeric characters ([a-z0-9A-Z]), dashes (-), underscores (\_), and dots (.), but must begin and end with an alphanumeric character.<br>Note:<br>Annotation values must be 255 characters or less.<br>Annotations can be added or modified at any time. Each resource can have multiple annotations. |
| `namespace` | string | no |  | The namespace of the Amazon EKS cluster. In Kubernetes, namespaces provide a mechanism for isolating groups of resources within a single cluster. Names of resources need to be unique within a namespace, but not across namespaces. Batch places Batch Job pods in this namespace. If this field is provided, the value can't be empty or null. It must meet the following requirements:<br>- 1-63 characters long<br>- Can't be set to default<br>- Can't start with `kube`<br>- Must match the following regular expression: `^[a-z0-9]([-a-z0-9]*[a-z0-9])?$`<br>For more information, see [Namespaces](https://kubernetes.io/docs/concepts/overview/working-with-objects/namespaces/) in the Kubernetes documentation. This namespace can be different from the `kubernetesNamespace` set in the compute environment's `EksConfiguration`, but must have identical role-based access control (RBAC) roles as the compute environment's `kubernetesNamespace`. For multi-node parallel jobs, the same value must be provided across all the node ranges. |

### EksPersistentVolumeClaim

- Kind: structure
- A `persistentVolumeClaim` volume is used to mount a [PersistentVolume](https://kubernetes.io/docs/concepts/storage/persistent-volumes/) into a Pod. PersistentVolumeClaims are a way for users to "claim" durable storage without knowing the details of the particular cloud environment. See the information about [PersistentVolumes](https://kubernetes.io/docs/concepts/storage/persistent-volumes/) in the Kubernetes documentation.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `claimName` | string | yes |  | The name of the `persistentVolumeClaim` bounded to a `persistentVolume`. For more information, see [Persistent Volume Claims](https://kubernetes.io/docs/concepts/storage/persistent-volumes/#persistentvolumeclaims) in the Kubernetes documentation. |
| `readOnly` | boolean | no |  | An optional boolean value indicating if the mount is read only. Default is false. For more information, see [Read Only Mounts](https://kubernetes.io/docs/concepts/storage/volumes/#read-only-mounts) in the Kubernetes documentation. |

### EksPodProperties

- Kind: structure
- The properties for the pod.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `serviceAccountName` | string | no |  | The name of the service account that's used to run the pod. For more information, see [Kubernetes service accounts](https://docs.aws.amazon.com/eks/latest/userguide/service-accounts.html) and [Configure a Kubernetes service account to assume an IAM role](https://docs.aws.amazon.com/eks/latest/userguide/associate-service-account-role.html) in the Amazon EKS User Guide and [Configure service accounts for pods](https://kubernetes.io/docs/tasks/configure-pod-container/configure-service-account/) in the Kubernetes documentation. |
| `hostNetwork` | boolean | no |  | Indicates if the pod uses the hosts' network IP address. The default value is `true`. Setting this to `false` enables the Kubernetes pod networking model. Most Batch workloads are egress-only and don't require the overhead of IP allocation for each pod for incoming connections. For more information, see [Host namespaces](https://kubernetes.io/docs/concepts/security/pod-security-policy/#host-namespaces) and [Pod networking](https://kubernetes.io/docs/concepts/workloads/pods/#pod-networking) in the Kubernetes documentation. |
| `dnsPolicy` | string | no |  | The DNS policy for the pod. The default value is `ClusterFirst`. If the `hostNetwork` parameter is not specified, the default is `ClusterFirstWithHostNet`. `ClusterFirst` indicates that any DNS query that does not match the configured cluster domain suffix is forwarded to the upstream nameserver inherited from the node. For more information, see [Pod's DNS policy](https://kubernetes.io/docs/concepts/services-networking/dns-pod-service/#pod-s-dns-policy) in the Kubernetes documentation.<br>Valid values: `Default` \| `ClusterFirst` \| `ClusterFirstWithHostNet` |
| `imagePullSecrets` | list<[ImagePullSecret](shapes-1.md#imagepullsecret)> | no |  | References a Kubernetes secret resource. It holds a list of secrets. These secrets help to gain access to pull an images from a private registry.<br>`ImagePullSecret$name` is required when this object is used. |
| `containers` | list<[EksContainer](shapes-1.md#ekscontainer)> | no |  | The properties of the container that's used on the Amazon EKS pod.<br>Note:<br>This object is limited to 10 elements. |
| `initContainers` | list<[EksContainer](shapes-1.md#ekscontainer)> | no |  | These containers run before application containers, always runs to completion, and must complete successfully before the next container starts. These containers are registered with the Amazon EKS Connector agent and persists the registration information in the Kubernetes backend data store. For more information, see [Init Containers](https://kubernetes.io/docs/concepts/workloads/pods/init-containers/) in the Kubernetes documentation.<br>Note:<br>This object is limited to 10 elements. |
| `volumes` | list<[EksVolume](shapes-1.md#eksvolume)> | no |  | Specifies the volumes for a job definition that uses Amazon EKS resources. |
| `metadata` | [EksMetadata](shapes-1.md#eksmetadata) | no |  | Metadata about the Kubernetes pod. For more information, see [Understanding Kubernetes Objects](https://kubernetes.io/docs/concepts/overview/working-with-objects/kubernetes-objects/) in the Kubernetes documentation. |
| `shareProcessNamespace` | boolean | no |  | Indicates if the processes in a container are shared, or visible, to other containers in the same pod. For more information, see [Share Process Namespace between Containers in a Pod](https://kubernetes.io/docs/tasks/configure-pod-container/share-process-namespace/). |
| `securityContext` | [EksPodSecurityContext](shapes-1.md#ekspodsecuritycontext) | no |  | The security context to apply to the pod. The settings apply to all containers in the pod unless an individual container specifies an overriding value. |

### EksPodPropertiesDetail

- Kind: structure
- The details for the pod.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `serviceAccountName` | string | no |  | The name of the service account that's used to run the pod. For more information, see [Kubernetes service accounts](https://docs.aws.amazon.com/eks/latest/userguide/service-accounts.html) and [Configure a Kubernetes service account to assume an IAM role](https://docs.aws.amazon.com/eks/latest/userguide/associate-service-account-role.html) in the Amazon EKS User Guide and [Configure service accounts for pods](https://kubernetes.io/docs/tasks/configure-pod-container/configure-service-account/) in the Kubernetes documentation. |
| `hostNetwork` | boolean | no |  | Indicates if the pod uses the hosts' network IP address. The default value is `true`. Setting this to `false` enables the Kubernetes pod networking model. Most Batch workloads are egress-only and don't require the overhead of IP allocation for each pod for incoming connections. For more information, see [Host namespaces](https://kubernetes.io/docs/concepts/security/pod-security-policy/#host-namespaces) and [Pod networking](https://kubernetes.io/docs/concepts/workloads/pods/#pod-networking) in the Kubernetes documentation. |
| `dnsPolicy` | string | no |  | The DNS policy for the pod. The default value is `ClusterFirst`. If the `hostNetwork` parameter is not specified, the default is `ClusterFirstWithHostNet`. `ClusterFirst` indicates that any DNS query that does not match the configured cluster domain suffix is forwarded to the upstream nameserver inherited from the node. If no value was specified for `dnsPolicy` in the [RegisterJobDefinition](https://docs.aws.amazon.com/batch/latest/APIReference/API_RegisterJobDefinition.html) API operation, then no value will be returned for `dnsPolicy` by either of [DescribeJobDefinitions](https://docs.aws.amazon.com/batch/latest/APIReference/API_DescribeJobDefinitions.html) or [DescribeJobs](https://docs.aws.amazon.com/batch/latest/APIReference/API_DescribeJobs.html) API operations. The pod spec setting will contain either `ClusterFirst` or `ClusterFirstWithHostNet`, depending on the value of the `hostNetwork` parameter. For more information, see [Pod's DNS policy](https://kubernetes.io/docs/concepts/services-networking/dns-pod-service/#pod-s-dns-policy) in the Kubernetes documentation.<br>Valid values: `Default` \| `ClusterFirst` \| `ClusterFirstWithHostNet` |
| `imagePullSecrets` | list<[ImagePullSecret](shapes-1.md#imagepullsecret)> | no |  | Displays the reference pointer to the Kubernetes secret resource. These secrets help to gain access to pull an images from a private registry. |
| `containers` | list<[EksContainerDetail](shapes-1.md#ekscontainerdetail)> | no |  | The properties of the container that's used on the Amazon EKS pod. |
| `initContainers` | list<[EksContainerDetail](shapes-1.md#ekscontainerdetail)> | no |  | The container registered with the Amazon EKS Connector agent and persists the registration information in the Kubernetes backend data store. |
| `volumes` | list<[EksVolume](shapes-1.md#eksvolume)> | no |  | Specifies the volumes for a job definition using Amazon EKS resources. |
| `podName` | string | no |  | The name of the pod for this job. |
| `nodeName` | string | no |  | The name of the node for this job. |
| `metadata` | [EksMetadata](shapes-1.md#eksmetadata) | no |  | Describes and uniquely identifies Kubernetes resources. For example, the compute environment that a pod runs in or the `jobID` for a job running in the pod. For more information, see [Understanding Kubernetes Objects](https://kubernetes.io/docs/concepts/overview/working-with-objects/kubernetes-objects/) in the Kubernetes documentation. |
| `shareProcessNamespace` | boolean | no |  | Indicates if the processes in a container are shared, or visible, to other containers in the same pod. For more information, see [Share Process Namespace between Containers in a Pod](https://kubernetes.io/docs/tasks/configure-pod-container/share-process-namespace/). |
| `securityContext` | [EksPodSecurityContext](shapes-1.md#ekspodsecuritycontext) | no |  | The security context applied to the pod. The settings apply to all containers in the pod unless an individual container specifies an overriding value. |

### EksPodPropertiesOverride

- Kind: structure
- An object that contains overrides for the Kubernetes pod properties of a job.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `containers` | list<[EksContainerOverride](shapes-1.md#ekscontaineroverride)> | no |  | The overrides for the container that's used on the Amazon EKS pod. |
| `initContainers` | list<[EksContainerOverride](shapes-1.md#ekscontaineroverride)> | no |  | The overrides for the `initContainers` defined in the Amazon EKS pod. These containers run before application containers, always run to completion, and must complete successfully before the next container starts. These containers are registered with the Amazon EKS Connector agent and persists the registration information in the Kubernetes backend data store. For more information, see [Init Containers](https://kubernetes.io/docs/concepts/workloads/pods/init-containers/) in the Kubernetes documentation. |
| `metadata` | [EksMetadata](shapes-1.md#eksmetadata) | no |  | Metadata about the overrides for the container that's used on the Amazon EKS pod. |

### EksPodSecurityContext

- Kind: structure
- The security context for the pod. The settings apply to all containers in the pod when the container does not specify an overriding value. For more information, see [Set the security context for a Pod](https://kubernetes.io/docs/tasks/configure-pod-container/security-context/#set-the-security-context-for-a-pod) in the Kubernetes documentation.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `runAsUser` | long | no |  | The user ID that runs containers in the pod when a container does not specify its own user ID. The supported value range is `0` through `2147483647`. |
| `runAsGroup` | long | no |  | The primary group ID that runs containers in the pod when a container does not specify its own group ID. The supported value range is `0` through `2147483647`. |
| `runAsNonRoot` | boolean | no |  | Specifies whether Kubernetes validates that containers in the pod don't run as the root user unless a container specifies an overriding value. |
| `seccompProfile` | [EksSeccompProfile](shapes-1.md#eksseccompprofile) | no |  | The default seccomp profile for containers in the pod. A container-level seccomp profile overrides this value. |
| `fsGroup` | long | no |  | A special supplemental group that is applied to all containers in the pod. Some volume types allow Kubernetes to change the ownership and permissions of the volume contents to this group when the volume is mounted. The supported value range is `0` through `2147483647`. |

### EksProperties

- Kind: structure
- An object that contains the properties for the Kubernetes resources of a job.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `podProperties` | [EksPodProperties](shapes-1.md#ekspodproperties) | no |  | The properties for the Kubernetes pod resources of a job. |

### EksPropertiesDetail

- Kind: structure
- An object that contains the details for the Kubernetes resources of a job.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `podProperties` | [EksPodPropertiesDetail](shapes-1.md#ekspodpropertiesdetail) | no |  | The properties for the Kubernetes pod resources of a job. |

### EksPropertiesOverride

- Kind: structure
- An object that contains overrides for the Kubernetes resources of a job.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `podProperties` | [EksPodPropertiesOverride](shapes-1.md#ekspodpropertiesoverride) | no |  | The overrides for the Kubernetes pod resources of a job. |

### EksSeccompProfile

- Kind: structure
- The Linux seccomp profile for a pod or container. For more information, see [Restrict a Container's Syscalls with seccomp](https://kubernetes.io/docs/tutorials/security/seccomp/) in the Kubernetes documentation.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `type` | [EksSeccompProfileType](shapes-1.md#eksseccompprofiletype) | yes |  | The seccomp profile type can be one of the following values:<br>RuntimeDefault<br>The `RuntimeDefault` value uses the container runtime's default seccomp profile.<br>Unconfined<br>The `Unconfined` value doesn't filter the container with seccomp.<br>Localhost<br>The `Localhost` value uses a custom profile at the path specified by `localhostProfile`. |
| `localhostProfile` | string | no | length 1..4095 | The path of the profile on the node, relative to the configured seccomp profile location. You must specify this parameter when `type` is `Localhost`. Don't set this parameter for any other type. You are responsible for ensuring that the profile exists on every eligible worker node. For information about providing files to Amazon EKS nodes, see [Use a launch template with Batch on Amazon EKS](https://docs.aws.amazon.com/batch/latest/userguide/eks-launch-templates.html) in the Batch User Guide. |

### EksSeccompProfileType

- Kind: enum

| Value | Description |
|---|---|
| `RuntimeDefault` |  |
| `Localhost` |  |
| `Unconfined` |  |

### EksSecret

- Kind: structure
- Specifies the configuration of a Kubernetes `secret` volume. For more information, see [secret](https://kubernetes.io/docs/concepts/storage/volumes/#secret) in the Kubernetes documentation.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `secretName` | string | yes |  | The name of the secret. The name must be allowed as a DNS subdomain name. For more information, see [DNS subdomain names](https://kubernetes.io/docs/concepts/overview/working-with-objects/names/#dns-subdomain-names) in the Kubernetes documentation. |
| `optional` | boolean | no |  | Specifies whether the secret or the secret's keys must be defined. |

### EksVolume

- Kind: structure
- Specifies an Amazon EKS volume for a job definition.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `name` | string | yes |  | The name of the volume. The name must be allowed as a DNS subdomain name. For more information, see [DNS subdomain names](https://kubernetes.io/docs/concepts/overview/working-with-objects/names/#dns-subdomain-names) in the Kubernetes documentation. |
| `hostPath` | [EksHostPath](shapes-1.md#ekshostpath) | no |  | Specifies the configuration of a Kubernetes `hostPath` volume. For more information, see [hostPath](https://kubernetes.io/docs/concepts/storage/volumes/#hostpath) in the Kubernetes documentation. |
| `emptyDir` | [EksEmptyDir](shapes-1.md#eksemptydir) | no |  | Specifies the configuration of a Kubernetes `emptyDir` volume. For more information, see [emptyDir](https://kubernetes.io/docs/concepts/storage/volumes/#emptydir) in the Kubernetes documentation. |
| `secret` | [EksSecret](shapes-1.md#ekssecret) | no |  | Specifies the configuration of a Kubernetes `secret` volume. For more information, see [secret](https://kubernetes.io/docs/concepts/storage/volumes/#secret) in the Kubernetes documentation. |
| `persistentVolumeClaim` | [EksPersistentVolumeClaim](shapes-1.md#ekspersistentvolumeclaim) | no |  | Specifies the configuration of a Kubernetes `persistentVolumeClaim` bounded to a `persistentVolume`. For more information, see [Persistent Volume Claims](https://kubernetes.io/docs/concepts/storage/persistent-volumes/#persistentvolumeclaims) in the Kubernetes documentation. |

### EphemeralStorage

- Kind: structure
- The amount of ephemeral storage to allocate for the task. This parameter is used to expand the total amount of ephemeral storage available, beyond the default amount, for tasks hosted on Fargate.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `sizeInGiB` | integer | yes |  | The total amount, in GiB, of ephemeral storage to set for the task. The minimum supported value is `21` GiB and the maximum supported value is `200` GiB. |

### EvaluateOnExit

- Kind: structure
- Specifies an array of up to 5 conditions to be met, and an action to take (`RETRY` or `EXIT`) if all conditions are met. If none of the `EvaluateOnExit` conditions in a `RetryStrategy` match, then the job is retried.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `onStatusReason` | string | no |  | Contains a glob pattern to match against the `StatusReason` returned for a job. The pattern can contain up to 512 characters. It can contain letters, numbers, periods (.), colons (:), and white spaces (including spaces or tabs). It can optionally end with an asterisk (\*) so that only the start of the string needs to be an exact match. |
| `onReason` | string | no |  | Contains a glob pattern to match against the `Reason` returned for a job. The pattern can contain up to 512 characters. It can contain letters, numbers, periods (.), colons (:), and white space (including spaces and tabs). It can optionally end with an asterisk (\*) so that only the start of the string needs to be an exact match. |
| `onExitCode` | string | no |  | Contains a glob pattern to match against the decimal representation of the `ExitCode` returned for a job. The pattern can be up to 512 characters long. It can contain only numbers, and can end with an asterisk (\*) so that only the start of the string needs to be an exact match.<br>The string can contain up to 512 characters. |
| `action` | [RetryAction](shapes-1.md#retryaction) | yes |  | Specifies the action to take if all of the specified conditions (`onStatusReason`, `onReason`, and `onExitCode`) are met. The values aren't case sensitive. |

### FairshareCapacityUsage

- Kind: structure
- The capacity usage for a fairshare scheduling job queue.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `capacityUnit` | string | no |  | The unit of measure for the capacity usage. For compute jobs, this is `VCPU` for Amazon EC2 and `cpu` for Amazon EKS. For service jobs, this is the instance type. |
| `quantity` | double | no |  | The quantity of capacity being used, measured in the units specified by `capacityUnit`. |

### FairshareCapacityUtilization

- Kind: structure
- The capacity utilization for a specific share in a fairshare scheduling job queue, including the share identifier and its current usage.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `shareIdentifier` | string | no |  | The share identifier for the fairshare scheduling job queue. |
| `capacityUsage` | list<[FairshareCapacityUsage](shapes-1.md#fairsharecapacityusage)> | no |  | The capacity usage information for this share, including the unit of measure and quantity being used. This is `VCPU` for Amazon EC2 and `cpu` for Amazon EKS. |

### FairshareUtilizationDetail

- Kind: structure
- The fairshare utilization for a job queue, including the number of active shares and top capacity utilization.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `activeShareCount` | long | no |  | The total number of active shares in the fairshare scheduling job queue that are currently utilizing capacity. |
| `topCapacityUtilization` | list<[FairshareCapacityUtilization](shapes-1.md#fairsharecapacityutilization)> | no |  | A list of the top 20 shares with the highest capacity utilization, ordered by usage amount. |

### FargatePlatformConfiguration

- Kind: structure
- The platform configuration for jobs that are running on Fargate resources. Jobs that run on Amazon EC2 resources must not specify this parameter.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `platformVersion` | string | no |  | The Fargate platform version where the jobs are running. A platform version is specified only for jobs that are running on Fargate resources. If one isn't specified, the `LATEST` platform version is used by default. This uses a recent, approved version of the Fargate platform for compute resources. For more information, see [Fargate platform versions](https://docs.aws.amazon.com/AmazonECS/latest/developerguide/platform_versions.html) in the Amazon Elastic Container Service Developer Guide. |

### FirelensConfiguration

- Kind: structure
- The FireLens configuration for the container. This is used to specify and configure a log router for container logs. For more information, see [Custom log](https://docs.aws.amazon.com/AmazonECS/latest/developerguide/using_firelens.html) routing in the Amazon Elastic Container Service Developer Guide.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `type` | [FirelensConfigurationType](shapes-1.md#firelensconfigurationtype) | yes |  | The log router to use. The valid values are `fluentd` or `fluentbit`. |
| `options` | map<string, string> | no |  | The options to use when configuring the log router. This field is optional and can be used to specify a custom configuration file or to add additional metadata, such as the task, task definition, cluster, and container instance details to the log event. If specified, the syntax to use is `"options":{"enable-ecs-log-metadata":"true\|false","config-file-type:"s3\|file","config-file-value":"arn:aws:s3:::mybucket/fluent.conf\|filepath"}`. For more information, see [Creating a task definition that uses a FireLens configuration](https://docs.aws.amazon.com/AmazonECS/latest/developerguide/using_firelens.html#firelens-taskdef) in the Amazon Elastic Container Service Developer Guide. |

### FirelensConfigurationType

- Kind: enum

| Value | Description |
|---|---|
| `fluentd` |  |
| `fluentbit` |  |

### FrontOfQueueDetail

- Kind: structure
- Contains a list of the first 100 `RUNNABLE` jobs associated to a single job queue.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `jobs` | list<[FrontOfQueueJobSummary](shapes-1.md#frontofqueuejobsummary)> | no |  | The Amazon Resource Names (ARNs) of the first 100 `RUNNABLE` jobs in a named job queue. For first-in-first-out (FIFO) job queues, jobs are ordered based on their submission time. For fair-share scheduling (FSS) job queues, jobs are ordered based on their job priority and share usage. |
| `lastUpdatedAt` | long | no |  | The Unix timestamp (in milliseconds) for when each of the first 100 `RUNNABLE` jobs were last updated. |

### FrontOfQueueJobSummary

- Kind: structure
- An object that represents summary details for the first 100 `RUNNABLE` jobs in a job queue.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `jobArn` | string | no |  | The ARN for a job in a named job queue. |
| `earliestTimeAtPosition` | long | no |  | The Unix timestamp (in milliseconds) for when the job transitioned to its current position in the job queue. |

### FrontOfQuotaShareJobSummary

- Kind: structure
- An object that represents summary details for the first `RUNNABLE` job in a quota share.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `jobArn` | string | no |  | The ARN for a job in a named quota share. |
| `earliestTimeAtPosition` | long | no |  | The Unix timestamp (in milliseconds) for when the job transitioned to its current position in the quota share. |

### FrontOfQuotaSharesDetail

- Kind: structure
- An object that represents the details of the first `RUNNABLE` job in each named quota share associated with a single job queue.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `quotaShares` | map<string, list<[FrontOfQuotaShareJobSummary](shapes-1.md#frontofquotasharejobsummary)>> | no |  | Contains a list of the first `RUNNABLE` job in each named quota share. |
| `lastUpdatedAt` | long | no |  | The Unix timestamp (in milliseconds) for when the first `RUNNABLE` job per quota share were all last updated. |

### Host

- Kind: structure
- Determine whether your data volume persists on the host container instance and where it's stored. If this parameter is empty, then the Docker daemon assigns a host path for your data volume. However, the data isn't guaranteed to persist after the containers that are associated with it stop running.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `sourcePath` | string | no |  | The path on the host container instance that's presented to the container. If this parameter is empty, then the Docker daemon has assigned a host path for you. If this parameter contains a file location, then the data volume persists at the specified location on the host container instance until you delete it manually. If the source path location doesn't exist on the host container instance, the Docker daemon creates it. If the location does exist, the contents of the source path folder are exported.<br>Note:<br>This parameter isn't applicable to jobs that run on Fargate resources. Don't provide this for these jobs. |

### ImagePullSecret

- Kind: structure
- References a Kubernetes secret resource. This name of the secret must start and end with an alphanumeric character, is required to be lowercase, can include periods (.) and hyphens (-), and can't contain more than 253 characters.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `name` | string | yes |  | Provides a unique identifier for the `ImagePullSecret`. This object is required when `EksPodProperties$imagePullSecrets` is used. |

### InfrastructureOptimization

- Kind: structure
- The infrastructure optimization configuration for an Amazon ECS Managed Instances capacity provider. Specifies the idle-instance scale-in behavior.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `scaleInAfter` | integer | no |  | The number of seconds an instance can remain idle before it is terminated. Valid values are `-1` or `0` to `3600`. Use `-1` as a special value to disable scale-in (instances are never terminated for being idle). If not specified, a default value applies. |

### InstanceLaunchTemplate

- Kind: structure
- The instance launch configuration for an Amazon ECS Managed Instances capacity provider. Specifies the instance profile, networking, instance selection constraints, capacity pricing model, storage, and monitoring settings.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `ec2InstanceProfileArn` | string | yes |  | The Amazon Resource Name (ARN) of the Amazon EC2 instance profile for the managed instances. The instance profile must use the `AmazonECSInstanceRolePolicyForManagedInstances` managed policy with a trust policy for `ec2.amazonaws.com`. |
| `networkConfiguration` | [ManagedInstancesNetworkConfiguration](shapes-1.md#managedinstancesnetworkconfiguration) | yes |  | The network configuration for the managed instances. Specifies the VPC subnets and security groups where instances are launched. |
| `instanceRequirements` | [InstanceRequirementsRequest](shapes-1.md#instancerequirementsrequest) | no |  | The instance type requirements for the capacity provider. Use this to constrain which Amazon EC2 instance types Amazon ECS can launch. If not specified, all available instance types are eligible. |
| `capacityOptionType` | string | no |  | The capacity pricing model for the managed instances. Valid values:<br>- `ON_DEMAND` (default) — On-Demand pricing.<br>- `SPOT` — Spot Instances, which can provide significant cost savings for fault-tolerant workloads. |
| `storageConfiguration` | [ManagedInstancesStorageConfiguration](shapes-1.md#managedinstancesstorageconfiguration) | no |  | The storage configuration for the managed instances. Configures the root EBS volume size. If not specified, the service uses the default EBS volume size for the instance type. |
| `monitoring` | string | no |  | The level of CloudWatch monitoring for the managed instances. Valid values are `BASIC` and `DETAILED`. |
| `fipsEnabled` | boolean | no |  | Specifies whether FIPS 140-2 validated cryptographic modules are enabled on the managed instances. Not available in all Regions. |
| `capacityReservations` | [CapacityReservationRequest](shapes-1.md#capacityreservationrequest) | no |  | The capacity reservation configuration for the managed instances. Use this to target On-Demand Capacity Reservations or Reserved Instances for predictable capacity and cost optimization. |
| `instanceMetadataTagsPropagation` | boolean | no |  | Specifies whether instance tags are accessible from the instance metadata service (IMDS). If not specified, instance tags are not accessible from IMDS. |
| `localStorageConfiguration` | [ManagedInstancesLocalStorageConfiguration](shapes-1.md#managedinstanceslocalstorageconfiguration) | no |  | The local storage configuration for the managed instances. If not specified, instance store volumes are not available to containers. |

### InstanceLaunchTemplateUpdate

- Kind: structure
- The instance launch configuration for updating an Amazon ECS Managed Instances capacity provider. You cannot change `capacityOptionType` or `fipsEnabled` after the compute environment is created.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `ec2InstanceProfileArn` | string | no |  | The updated Amazon Resource Name (ARN) of the Amazon EC2 instance profile for the managed instances. |
| `networkConfiguration` | [ManagedInstancesNetworkConfiguration](shapes-1.md#managedinstancesnetworkconfiguration) | no |  | The updated network configuration for the managed instances. |
| `instanceRequirements` | [InstanceRequirementsRequest](shapes-1.md#instancerequirementsrequest) | no |  | The updated instance type requirements for the capacity provider. |
| `storageConfiguration` | [ManagedInstancesStorageConfiguration](shapes-1.md#managedinstancesstorageconfiguration) | no |  | The updated storage configuration for the managed instances. |
| `monitoring` | string | no |  | The updated monitoring level. Valid values are `BASIC` and `DETAILED`. |
| `capacityReservations` | [CapacityReservationRequest](shapes-1.md#capacityreservationrequest) | no |  | The updated capacity reservation configuration. |
| `instanceMetadataTagsPropagation` | boolean | no |  | Specifies whether instance tags are accessible from the instance metadata service (IMDS). |
| `localStorageConfiguration` | [ManagedInstancesLocalStorageConfiguration](shapes-1.md#managedinstanceslocalstorageconfiguration) | no |  | The updated local storage configuration. |

### InstanceRequirementsRequest

- Kind: structure
- The instance type requirements for the Amazon ECS Managed Instances capacity provider. Use this to specify which Amazon EC2 instance types or instance families Amazon ECS can launch.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `allowedInstanceTypes` | list<string> | no |  | A list of specific instance types or instance families that Amazon ECS can launch (for example, `m5.large` or `g5`). When specified, only these instance types are used. |

### JQState

- Kind: enum

| Value | Description |
|---|---|
| `ENABLED` |  |
| `DISABLED` |  |

### JQStatus

- Kind: enum

| Value | Description |
|---|---|
| `CREATING` |  |
| `UPDATING` |  |
| `DELETING` |  |
| `DELETED` |  |
| `VALID` |  |
| `INVALID` |  |

### JobCapacityUsageSummary

- Kind: structure
- The capacity usage for a job, including the unit of measure and quantity of resources being used.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `capacityUnit` | string | no |  | The unit of measure for the capacity usage. This is `VCPU` for Amazon EC2 and `cpu` for Amazon EKS. |
| `quantity` | double | no |  | The quantity of capacity being used by the job, measured in the units specified by `capacityUnit`. |

### JobDefinitionType

- Kind: enum

| Value | Description |
|---|---|
| `container` |  |
| `multinode` |  |

### JobDependency

- Kind: structure
- An object that represents an Batch job dependency.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `jobId` | string | no |  | The job ID of the Batch job that's associated with this dependency. |
| `type` | [ArrayJobDependency](shapes-1.md#arrayjobdependency) | no |  | The type of the job dependency. |

### JobQueueType

- Kind: enum

| Value | Description |
|---|---|
| `EKS` |  |
| `ECS` |  |
| `ECS_FARGATE` |  |
| `SAGEMAKER_TRAINING` |  |
| `ECS_MANAGED_INSTANCES` |  |

### JobStateTimeLimitAction

- Kind: structure
- Specifies an action that Batch will take after the job has remained at the head of the queue in the specified state for longer than the specified time.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `reason` | string | yes |  | The reason to log for the action being taken. |
| `state` | [JobStateTimeLimitActionsState](shapes-1.md#jobstatetimelimitactionsstate) | yes |  | The state of the job needed to trigger the action. The only supported value is `RUNNABLE`. |
| `maxTimeSeconds` | integer | yes |  | The approximate amount of time, in seconds, that must pass with the job in the specified state before the action is taken. The minimum value is 600 (10 minutes) and the maximum value is 86,400 (24 hours). |
| `action` | [JobStateTimeLimitActionsAction](shapes-1.md#jobstatetimelimitactionsaction) | yes |  | The action to take when a job is at the head of the job queue in the specified state for the specified period of time. For job queues connected to a `ECS`, `FARGATE` or `EKS` compute environment, the only supported value is `CANCEL`, which will cancel the job. For job queues connected to a `SAGEMAKER_TRAINING` service environment, the only supported value is `TERMINATE`, which will terminate the job. |

### JobStateTimeLimitActionsAction

- Kind: enum

| Value | Description |
|---|---|
| `CANCEL` |  |
| `TERMINATE` |  |

### JobStateTimeLimitActionsState

- Kind: enum

| Value | Description |
|---|---|
| `RUNNABLE` |  |

### JobStatus

- Kind: enum

| Value | Description |
|---|---|
| `SUBMITTED` |  |
| `PENDING` |  |
| `RUNNABLE` |  |
| `STARTING` |  |
| `RUNNING` |  |
| `SUCCEEDED` |  |
| `FAILED` |  |

### JobSummary

- Kind: structure
- An object that represents summary details of a job.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `jobArn` | string | no |  | The Amazon Resource Name (ARN) of the job. |
| `jobId` | string | yes |  | The job ID. |
| `jobName` | string | yes |  | The job name. |
| `capacityUsage` | list<[JobCapacityUsageSummary](shapes-1.md#jobcapacityusagesummary)> | no |  | The configured capacity usage information for this job, including the unit of measure and quantity of resources. |
| `createdAt` | long | no |  | The Unix timestamp (in milliseconds) for when the job was created. For non-array jobs and parent array jobs, this is when the job entered the `SUBMITTED` state (at the time [SubmitJob](https://docs.aws.amazon.com/batch/latest/APIReference/API_SubmitJob.html) was called). For array child jobs, this is when the child job was spawned by its parent and entered the `PENDING` state. |
| `scheduledAt` | long | no |  | The Unix timestamp (in milliseconds) for when the job was scheduled for execution. For more information on job statues, see [Service job status](https://docs.aws.amazon.com/batch/latest/userguide/service-job-status.html) in the Batch User Guide. |
| `shareIdentifier` | string | no |  | The share identifier for the fairshare scheduling queue that this job is associated with. |
| `status` | [JobStatus](shapes-1.md#jobstatus) | no |  | The current status for the job. |
| `statusReason` | string | no |  | A short, human-readable string to provide more details for the current status of the job. |
| `startedAt` | long | no |  | The Unix timestamp for when the job was started. More specifically, it's when the job transitioned from the `STARTING` state to the `RUNNING` state. |
| `stoppedAt` | long | no |  | The Unix timestamp for when the job was stopped. More specifically, it's when the job transitioned from the `RUNNING` state to a terminal state, such as `SUCCEEDED` or `FAILED`. |
| `container` | [ContainerSummary](shapes-1.md#containersummary) | no |  | An object that represents the details of the container that's associated with the job. |
| `arrayProperties` | [ArrayPropertiesSummary](shapes-1.md#arraypropertiessummary) | no |  | The array properties of the job, if it's an array job. |
| `nodeProperties` | [NodePropertiesSummary](shapes-1.md#nodepropertiessummary) | no |  | The node properties for a single node in a job summary list.<br>Note:<br>This isn't applicable to jobs that are running on Fargate resources. |
| `jobDefinition` | string | no |  | The Amazon Resource Name (ARN) of the job definition. |
| `isCancelled` | boolean | no |  | Indicates whether a cancellation request has been accepted for the job. This field is only present when the value is `true`. |
| `isTerminated` | boolean | no |  | Indicates whether a termination request has been accepted for the job. This field is only present when the value is `true`. |

### JobTimeout

- Kind: structure
- An object that represents a job timeout configuration.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `attemptDurationSeconds` | integer | no |  | The job timeout time (in seconds) that's measured from the job attempt's `startedAt` timestamp. After this time passes, Batch terminates your jobs if they aren't finished. The minimum value for the timeout is 60 seconds.<br>For array jobs, the timeout applies to the child jobs, not to the parent array job.<br>For multi-node parallel (MNP) jobs, the timeout applies to the whole job, not to the individual nodes. |

### KeyValuePair

- Kind: structure
- A key-value pair object.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `name` | string | no |  | The name of the key-value pair. For environment variables, this is the name of the environment variable. |
| `value` | string | no |  | The value of the key-value pair. For environment variables, this is the value of the environment variable. |

### KeyValuesPair

- Kind: structure
- A filter name and value pair that's used to return a more specific list of results from a `ListJobs` or `ListJobsByConsumableResource` API operation.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `name` | string | no |  | The name of the filter. Filter names are case sensitive. |
| `values` | list<string> | no |  | The filter values. |

### ListJobsByConsumableResourceSummary

- Kind: structure
- Current information about a consumable resource required by a job.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `jobArn` | string | yes |  | The Amazon Resource Name (ARN) of the job. |
| `jobQueueArn` | string | yes |  | The Amazon Resource Name (ARN) of the job queue. |
| `jobName` | string | yes |  | The name of the job. |
| `jobDefinitionArn` | string | no |  | The Amazon Resource Name (ARN) of the job definition. |
| `shareIdentifier` | string | no |  | The fair-share scheduling identifier for the job. |
| `jobStatus` | string | yes |  | The status of the job. Can be one of:<br>- `SUBMITTED`<br>- `PENDING`<br>- `RUNNABLE`<br>- `STARTING`<br>- `RUNNING`<br>- `SUCCEEDED`<br>- `FAILED` |
| `quantity` | long | yes |  | The total amount of the consumable resource that is available. |
| `statusReason` | string | no |  | A short, human-readable string to provide more details for the current status of the job. |
| `startedAt` | long | no |  | The Unix timestamp for when the job was started. More specifically, it's when the job transitioned from the `STARTING` state to the `RUNNING` state. |
| `createdAt` | long | yes |  | The Unix timestamp (in milliseconds) for when the consumable resource was created. |
| `consumableResourceProperties` | [ConsumableResourceProperties](shapes-1.md#consumableresourceproperties) | yes |  | Contains a list of consumable resources required by the job. |

### LogDriver

- Kind: enum

| Value | Description |
|---|---|
| `json-file` |  |
| `syslog` |  |
| `journald` |  |
| `gelf` |  |
| `fluentd` |  |
| `awslogs` |  |
| `splunk` |  |
| `awsfirelens` |  |

### ManagedInstancesLocalStorageConfiguration

- Kind: structure
- The local storage configuration for Amazon ECS Managed Instances.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `useLocalStorage` | boolean | no |  | Specifies whether instance store volumes (local NVMe SSDs) are available to containers. When enabled, containers can use the instance store for high-performance temporary storage. |

### ManagedInstancesNetworkConfiguration

- Kind: structure
- The network configuration for Amazon ECS Managed Instances. Specifies the VPC subnets and security groups where instances are launched.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `subnets` | list<string> | yes |  | The VPC subnets where managed instances are launched. If your subnets don't provide public IP addresses, they must have a NAT gateway for outbound internet access. |
| `securityGroups` | list<string> | yes |  | The VPC security groups to associate with the managed instances. |

### ManagedInstancesProvider

- Kind: structure
- The configuration for an Amazon ECS Managed Instances capacity provider. This object is required when creating a compute environment with `computeResources.type` set to `ECS_MANAGED_INSTANCES`.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `propagateTags` | string | no |  | Specifies whether tags on the capacity provider are propagated to the Amazon EC2 instances it launches. Valid values:<br>- `CAPACITY_PROVIDER` — Propagates tags to instances.<br>- `NONE` (default) — Does not propagate tags to instances. |
| `infrastructureRoleArn` | string | yes |  | The Amazon Resource Name (ARN) of the IAM role that Amazon ECS assumes to manage Amazon EC2 instances on your behalf. This role must have a trust policy for `ecs.amazonaws.com`. You must have the `iam:PassRole` permission for this role with the condition `iam:PassedToService: ecs.amazonaws.com`. |
| `instanceLaunchTemplate` | [InstanceLaunchTemplate](shapes-1.md#instancelaunchtemplate) | yes |  | The instance launch configuration for the Amazon ECS Managed Instances capacity provider. Contains networking, instance profile, instance requirements, capacity type, storage, and monitoring configuration. |
| `infrastructureOptimization` | [InfrastructureOptimization](shapes-1.md#infrastructureoptimization) | no |  | The infrastructure optimization configuration for the capacity provider. Specifies the idle-instance scale-in behavior. |

### ManagedInstancesStorageConfiguration

- Kind: structure
- The storage configuration for Amazon ECS Managed Instances.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `storageSizeGiB` | integer | no |  | The size of the root EBS volume in GiB for the managed instances. |

### MountPoint

- Kind: structure
- Details for a Docker volume mount point that's used in a job's container properties. This parameter maps to `Volumes` in the [Create a container](https://docs.docker.com/engine/api/latest/#tag/Container/operation/ContainerCreate) section of the Docker Remote API and the `--volume` option to docker run.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `containerPath` | string | no |  | The path on the container where the host volume is mounted. |
| `readOnly` | boolean | no |  | If this value is `true`, the container has read-only access to the volume. Otherwise, the container can write to the volume. The default value is `false`. |
| `sourceVolume` | string | no |  | The name of the volume to mount. |

### NetworkConfiguration

- Kind: structure
- The network configuration for jobs that are running on Fargate resources. Jobs that are running on Amazon EC2 resources must not specify this parameter.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `assignPublicIp` | [AssignPublicIp](shapes-1.md#assignpublicip) | no |  | Indicates whether the job has a public IP address. For a job that's running on Fargate resources in a private subnet to send outbound traffic to the internet (for example, to pull container images), the private subnet requires a NAT gateway be attached to route requests to the internet. For more information, see [Amazon ECS task networking](https://docs.aws.amazon.com/AmazonECS/latest/developerguide/task-networking.html) in the Amazon Elastic Container Service Developer Guide. The default value is "`DISABLED`". |

### NetworkInterface

- Kind: structure
- An object that represents the elastic network interface for a multi-node parallel job node.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `attachmentId` | string | no |  | The attachment ID for the network interface. |
| `ipv6Address` | string | no |  | The private IPv6 address for the network interface. |
| `privateIpv4Address` | string | no |  | The private IPv4 address for the network interface. |

### NodeDetails

- Kind: structure
- An object that represents the details of a multi-node parallel job node.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `nodeIndex` | integer | no |  | The node index for the node. Node index numbering starts at zero. This index is also available on the node with the `AWS_BATCH_JOB_NODE_INDEX` environment variable. |
| `isMainNode` | boolean | no |  | Specifies whether the current node is the main node for a multi-node parallel job. |

### NodePropertiesSummary

- Kind: structure
- An object that represents the properties of a node that's associated with a multi-node parallel job.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `isMainNode` | boolean | no |  | Specifies whether the current node is the main node for a multi-node parallel job. |
| `numNodes` | integer | no |  | The number of nodes that are associated with a multi-node parallel job. |
| `nodeIndex` | integer | no |  | The node index for the node. Node index numbering begins at zero. This index is also available on the node with the `AWS_BATCH_JOB_NODE_INDEX` environment variable. |

### OrchestrationType

- Kind: enum

| Value | Description |
|---|---|
| `ECS` |  |
| `EKS` |  |

### PlatformCapability

- Kind: enum

| Value | Description |
|---|---|
| `EC2` |  |
| `FARGATE` |  |
| `MANAGED_INSTANCES` |  |

### QueueSnapshotCapacityUsage

- Kind: structure
- The configured capacity usage for a job queue snapshot, including the unit of measure and quantity of resources being used.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `capacityUnit` | string | no |  | The unit of measure for the capacity usage. For compute jobs, this is `VCPU` for Amazon EC2 and `cpu` for Amazon EKS. For service jobs, this is the instance type. |
| `quantity` | double | no |  | The quantity of capacity being used in the queue snapshot, measured in the units specified by `capacityUnit`. |

### QueueSnapshotUtilizationDetail

- Kind: structure
- The job queue utilization at a specific point in time, including total capacity usage, and quota share or fairshare utilization breakdown depending on the job queue scheduling policy.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `totalCapacityUsage` | list<[QueueSnapshotCapacityUsage](shapes-1.md#queuesnapshotcapacityusage)> | no |  | The total capacity usage for the entire job queue. |
| `fairshareUtilization` | [FairshareUtilizationDetail](shapes-1.md#fairshareutilizationdetail) | no |  | The utilization information for a fairshare scheduling job queues, including active share count and top capacity utilization by share. |
| `quotaShareUtilization` | [QuotaShareUtilizationDetail](shapes-1.md#quotashareutilizationdetail) | no |  | The utilization information for a job queue with a quota share scheduling policy. |
| `lastUpdatedAt` | long | no |  | The Unix timestamp (in milliseconds) for when the queue utilization information was last updated. |

### QuotaShareCapacityLimit

- Kind: structure
- Defines the capacity limit for a quota share, or the type and maximum quantity of a particular resource that can be allocated to jobs in the quota share without borrowing.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `maxCapacity` | integer | yes |  | The maximum capacity available for the quota share. This value represents the maximum quantity of a resource that can be allocated to jobs in the quota share without borrowing. |
| `capacityUnit` | string | yes |  | The unit of compute capacity for the capacityLimit. For example, `ml.m5.large`. |

### QuotaShareCapacityUsage

- Kind: structure
- The capacity usage for a quota share, including units of compute capacity and quantity of resources being used.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `capacityUnit` | string | no |  | The unit of compute capacity for the capacity usage. |
| `quantity` | double | no |  | The quantity of capacity being used. |

### QuotaShareCapacityUtilization

- Kind: structure
- The capacity utilization for a specific quota share, including the quota share name and its current usage.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `quotaShareName` | string | no |  | The name of the quota share. |
| `capacityUsage` | list<[QuotaShareCapacityUsage](shapes-1.md#quotasharecapacityusage)> | no |  | The capacity usage information for this quota share, including the units of compute capacity and quantity being used. |

### QuotaShareDetail

- Kind: structure
- Detailed information about a quota share, including its configuration, state, and capacity limits.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `quotaShareName` | string | no |  | The name of the quota share. |
| `quotaShareArn` | string | no |  | The Amazon Resource Name (ARN) of the quota share. |
| `jobQueueArn` | string | no |  | The Amazon Resource Name (ARN) of the job queue associated with the quota share. |
| `capacityLimits` | list<[QuotaShareCapacityLimit](shapes-1.md#quotasharecapacitylimit)> | no |  | A list that specifies the quantity and type of compute capacity allocated to the quota share. |
| `resourceSharingConfiguration` | [QuotaShareResourceSharingConfiguration](shapes-1.md#quotashareresourcesharingconfiguration) | no |  | Specifies whether a quota share reserves, lends, or both lends and borrows idle compute capacity. |
| `preemptionConfiguration` | [QuotaSharePreemptionConfiguration](shapes-1.md#quotasharepreemptionconfiguration) | no |  | Specifies the preemption behavior for jobs in a quota share. |
| `state` | [QuotaShareState](shapes-1.md#quotasharestate) | no |  | The state of the quota share. |
| `status` | [QuotaShareStatus](shapes-1.md#quotasharestatus) | no |  | The current status of the quota share. |

### QuotaShareIdleResourceAssignmentStrategy

- Kind: enum

| Value | Description |
|---|---|
| `FIFO` |  |

### QuotaShareInSharePreemptionState

- Kind: enum

| Value | Description |
|---|---|
| `ENABLED` |  |
| `DISABLED` |  |

### QuotaSharePolicy

- Kind: structure
- The quota share scheduling policy details for a job queue.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `idleResourceAssignmentStrategy` | [QuotaShareIdleResourceAssignmentStrategy](shapes-1.md#quotashareidleresourceassignmentstrategy) | yes |  | The strategy that determines how idle resources are assigned to quota shares that are borrowing capacity. Currently, only `FIFO` is supported. |

### QuotaSharePreemptionConfiguration

- Kind: structure
- Specifies the preemption behavior for jobs in a quota share.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `inSharePreemption` | [QuotaShareInSharePreemptionState](shapes-1.md#quotashareinsharepreemptionstate) | yes |  | Specifies whether jobs within a quota share can be preempted by another, higher priority job in the same quota share. |

### QuotaShareResourceSharingConfiguration

- Kind: structure
- Specifies whether a quota share reserves, lends, or both lends and borrows idle compute capacity.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `strategy` | [QuotaShareResourceSharingStrategy](shapes-1.md#quotashareresourcesharingstrategy) | yes |  | The resource sharing strategy for the quota share. The `RESERVE` strategy allows a quota share to reserve idle capacity for itself. `LEND` configures the share to lend its idle capacity to another share in need of capacity. The `LEND_AND_BORROW` strategy configures the share to borrow idle capacity from an underutilized share, as well as lend to another share. |
| `borrowLimit` | integer | no |  | The maximum percentage of additional capacity that the quota share can borrow from other shares. `borrowLimit` can only be applied to quota shares with a strategy of `LEND_AND_BORROW`. This value is expressed as a percentage of the quota share's configured [CapacityLimits](https://docs.aws.amazon.com/batch/latest/APIReference/API_QuotaShareCapacityLimit.html).<br>The `borrowLimit` is applied uniformly across all capacity units. For example, if the `borrowLimit` is 200, the quota share can borrow up to 200% of its configured `maxCapacity` for each capacity unit. The default `borrowLimit` is -1, which indicates unlimited borrowing. |

### QuotaShareResourceSharingStrategy

- Kind: enum

| Value | Description |
|---|---|
| `RESERVE` |  |
| `LEND` |  |
| `LEND_AND_BORROW` |  |

### QuotaShareState

- Kind: enum

| Value | Description |
|---|---|
| `ENABLED` |  |
| `DISABLED` |  |

### QuotaShareStatus

- Kind: enum

| Value | Description |
|---|---|
| `CREATING` |  |
| `VALID` |  |
| `INVALID` |  |
| `UPDATING` |  |
| `DELETING` |  |

### QuotaShareUtilizationDetail

- Kind: structure
- An object that represents the capacity utilization details of all quota shares associated with a single job queue.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `topCapacityUtilization` | list<[QuotaShareCapacityUtilization](shapes-1.md#quotasharecapacityutilization)> | no |  | A list of the top capacity utilizations across quota shares associated with a job queue. |

### RepositoryCredentials

- Kind: structure
- The repository credentials for private registry authentication.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `credentialsParameter` | string | yes |  | The Amazon Resource Name (ARN) of the secret containing the private repository credentials. |

### ResourceRequirement

- Kind: structure
- The type and amount of a resource to assign to a container. The supported resources include `GPU`, `MEMORY`, and `VCPU`.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `value` | string | yes |  | The quantity of the specified resource to reserve for the container. The values vary based on the `type` specified.<br>type="GPU"<br>The number of physical GPUs to reserve for the container. Make sure that the number of GPUs reserved for all containers in a job doesn't exceed the number of available GPUs on the compute resource that the job is launched on.<br>Note:<br>GPUs aren't available for jobs that are running on Fargate resources.<br>type="MEMORY"<br>The memory hard limit (in MiB) present to the container. This parameter is supported for jobs that are running on Amazon EC2 resources. If your container attempts to exceed the memory specified, the container is terminated. This parameter maps to `Memory` in the [Create a container](https://docs.docker.com/engine/api/latest/#tag/Container/operation/ContainerCreate) section of the [Docker Remote API](https://docs.docker.com/engine/api/latest/) and the `--memory` option to [docker run](https://docs.docker.com/engine/reference/run/). You must specify at least 4 MiB of memory for a job. This is required but can be specified in several places for multi-node parallel (MNP) jobs. It must be specified for each node at least once. This parameter maps to `Memory` in the [Create a container](https://docs.docker.com/engine/api/latest/#tag/Container/operation/ContainerCreate) section of the [Docker Remote API](https://docs.docker.com/engine/api/latest/) and the `--memory` option to [docker run](https://docs.docker.com/engine/reference/run/).<br>Note:<br>If you're trying to maximize your resource utilization by providing your jobs as much memory as possible for a particular instance type, see [Memory management](https://docs.aws.amazon.com/batch/latest/userguide/memory-management.html) in the Batch User Guide.<br>For jobs that are running on Fargate resources, then `value` is the hard limit (in MiB), and must match one of the supported values and the `VCPU` values must be one of the values supported for that memory value.<br>value = 512<br>`VCPU` = 0.25<br>value = 1024<br>`VCPU` = 0.25 or 0.5<br>value = 2048<br>`VCPU` = 0.25, 0.5, or 1<br>value = 3072<br>`VCPU` = 0.5, or 1<br>value = 4096<br>`VCPU` = 0.5, 1, or 2<br>value = 5120, 6144, or 7168<br>`VCPU` = 1 or 2<br>value = 8192<br>`VCPU` = 1, 2, or 4<br>value = 9216, 10240, 11264, 12288, 13312, 14336, or 15360<br>`VCPU` = 2 or 4<br>value = 16384<br>`VCPU` = 2, 4, or 8<br>value = 17408, 18432, 19456, 21504, 22528, 23552, 25600, 26624, 27648, 29696, or 30720<br>`VCPU` = 4<br>value = 20480, 24576, or 28672<br>`VCPU` = 4 or 8<br>value = 36864, 45056, or 53248<br>`VCPU` = 8<br>value = 61440<br>`VCPU` = 8 or 32<br>value = 32768, 40960, 49152, or 57344<br>`VCPU` = 8 or 16<br>value = 65536, 73728, 81920, 90112, 98304, 106496, or 114688<br>`VCPU` = 16<br>value = 122880<br>`VCPU` = 16 or 32<br>value = 249856<br>`VCPU` = 32<br>type="VCPU"<br>The number of vCPUs reserved for the container. This parameter maps to `CpuShares` in the [Create a container](https://docs.docker.com/engine/api/latest/#tag/Container/operation/ContainerCreate) section of the [Docker Remote API](https://docs.docker.com/engine/api/latest/) and the `--cpu-shares` option to [docker run](https://docs.docker.com/engine/reference/run/). Each vCPU is equivalent to 1,024 CPU shares. For Amazon EC2 resources, you must specify at least one vCPU. This is required but can be specified in several places; it must be specified for each node at least once.<br>The default for the Fargate On-Demand vCPU resource count quota is 6 vCPUs. For more information about Fargate quotas, see [Fargate quotas](https://docs.aws.amazon.com/general/latest/gr/ecs-service.html#service-quotas-fargate) in the Amazon Web Services General Reference.<br>For jobs that are running on Fargate resources, then `value` must match one of the supported values and the `MEMORY` values must be one of the values supported for that `VCPU` value. The supported values are 0.25, 0.5, 1, 2, 4, 8, 16, and 32.<br>value = 0.25<br>`MEMORY` = 512, 1024, or 2048<br>value = 0.5<br>`MEMORY` = 1024, 2048, 3072, or 4096<br>value = 1<br>`MEMORY` = 2048, 3072, 4096, 5120, 6144, 7168, or 8192<br>value = 2<br>`MEMORY` = 4096, 5120, 6144, 7168, 8192, 9216, 10240, 11264, 12288, 13312, 14336, 15360, or 16384<br>value = 4<br>`MEMORY` = 8192, 9216, 10240, 11264, 12288, 13312, 14336, 15360, 16384, 17408, 18432, 19456, 20480, 21504, 22528, 23552, 24576, 25600, 26624, 27648, 28672, 29696, or 30720<br>value = 8<br>`MEMORY` = 16384, 20480, 24576, 28672, 32768, 36864, 40960, 45056, 49152, 53248, 57344, or 61440<br>value = 16<br>`MEMORY` = 32768, 40960, 49152, 57344, 65536, 73728, 81920, 90112, 98304, 106496, 114688, or 122880<br>value = 32<br>`MEMORY` = 61440, 122880, or 249856 |
| `type` | [ResourceType](shapes-1.md#resourcetype) | yes |  | The type of resource to assign to a container. The supported resources include `GPU`, `MEMORY`, and `VCPU`. |

### ResourceType

- Kind: enum

| Value | Description |
|---|---|
| `GPU` |  |
| `VCPU` |  |
| `MEMORY` |  |

### RetryAction

- Kind: enum

| Value | Description |
|---|---|
| `RETRY` |  |
| `EXIT` |  |

### RetryStrategy

- Kind: structure
- The retry strategy that's associated with a job. For more information, see [Automated job retries](https://docs.aws.amazon.com/batch/latest/userguide/job_retries.html) in the Batch User Guide.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `attempts` | integer | no |  | The number of times to move a job to the `RUNNABLE` status. You can specify between 1 and 10 attempts. If the value of `attempts` is greater than one, the job is retried on failure the same number of attempts as the value. |
| `evaluateOnExit` | list<[EvaluateOnExit](shapes-1.md#evaluateonexit)> | no |  | Array of up to 5 objects that specify the conditions where jobs are retried or failed. If this parameter is specified, then the `attempts` parameter must also be specified. If none of the listed conditions match, then the job is retried. |

## Notes

- Source: https://github.com/aws/api-models-aws/blob/5f67801665323ce243c208079783ed895324e99a/models/batch/service/2016-08-10/batch-2016-08-10.json (api-models-aws commit `5f67801665323ce243c208079783ed895324e99a`, 2026-11-30).
- Deprecated: members of the data type `ContainerOverrides`: `vcpus` is marked deprecated in the Smithy model (`smithy.api#deprecated`, message "This field is deprecated, use resourceRequirements instead."); `memory` is marked deprecated in the Smithy model (`smithy.api#deprecated`, message "This field is deprecated, use resourceRequirements instead.").
- Mentions deprecation: members of the data type `Ec2Configuration`: the model description of `batchImageStatus` says "The field only appears after the compute environment has begun scaling instances using the imageType. The field is not present when an image is specified in ComputeResources.imageId (deprecated), the default launch template, or Ec2Configuration.imageIdOverride. The field is also not present when the compute environment has a launch template override. For more information on image selection, see AMI selection order." (no `smithy.api#deprecated` trait on these members; each text may refer to another item or to a status value, so read it for what is deprecated).

## Related

- [README](README.md)
