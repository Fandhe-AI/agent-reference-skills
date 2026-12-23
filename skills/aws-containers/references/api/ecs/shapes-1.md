---
source: https://github.com/aws/api-models-aws/blob/b62fee37db08daa9e8155b8217b59c755bf40ea0/models/ecs/service/2014-11-13/ecs-2014-11-13.json
---

# Amazon EC2 Container Service data types (ecs) (part 1/4)

## Signature / Usage

Structures, unions, enums and errors referenced by the operations of `ecs`.

Snippet taken from https://github.com/aws/api-models-aws/blob/b62fee37db08daa9e8155b8217b59c755bf40ea0/models/ecs/service/2014-11-13/ecs-2014-11-13.json#L2432-L2442 (shape `CapacityProviderField`, lines 2432-2442 of the model file, verbatim):

```json
    "com.amazonaws.ecs#CapacityProviderField": {
      "type": "enum",
      "members": {
        "TAGS": {
          "target": "smithy.api#Unit",
          "traits": {
            "smithy.api#enumValue": "TAGS"
          }
        }
      }
    },
```

## Options / Props

### AcceleratorCountRequest

- Kind: structure
- The minimum and maximum number of accelerators (such as GPUs) for instance type selection. This is used for workloads that require specific numbers of accelerators.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `min` | integer | no |  | The minimum number of accelerators. Instance types with fewer accelerators are excluded from selection. |
| `max` | integer | no |  | The maximum number of accelerators. Instance types with more accelerators are excluded from selection. |

### AcceleratorManufacturer

- Kind: enum

| Value | Description |
|---|---|
| `amazon-web-services` |  |
| `amd` |  |
| `nvidia` |  |
| `xilinx` |  |
| `habana` |  |

### AcceleratorName

- Kind: enum

| Value | Description |
|---|---|
| `a100` |  |
| `inferentia` |  |
| `k520` |  |
| `k80` |  |
| `m60` |  |
| `radeon-pro-v520` |  |
| `t4` |  |
| `vu9p` |  |
| `v100` |  |
| `a10g` |  |
| `h100` |  |
| `t4g` |  |
| `l40s` |  |
| `l4` |  |

### AcceleratorTotalMemoryMiBRequest

- Kind: structure
- The minimum and maximum total accelerator memory in mebibytes (MiB) for instance type selection. This is important for GPU workloads that require specific amounts of video memory.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `min` | integer | no |  | The minimum total accelerator memory in MiB. Instance types with less accelerator memory are excluded from selection. |
| `max` | integer | no |  | The maximum total accelerator memory in MiB. Instance types with more accelerator memory are excluded from selection. |

### AcceleratorType

- Kind: enum

| Value | Description |
|---|---|
| `gpu` |  |
| `fpga` |  |
| `inference` |  |

### AccessDeniedException

- Kind: structure (error, client, HTTP 403)
- You don't have authorization to perform the requested action.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `message` | string | no |  | Message that describes the cause of the exception. |

### AccessType

- Kind: enum
- Specifies whether a resource is publicly accessible from the internet or private to a VPC.

| Value | Description |
|---|---|
| `PUBLIC` | The resource is publicly accessible from the internet. |
| `PRIVATE` | The resource is private and reachable only from within the VPC. |

### AdvancedConfiguration

- Kind: structure
- The advanced settings for a load balancer used in blue/green deployments. Specify the alternate target group, listener rules, and IAM role required for traffic shifting during blue/green deployments. For more information, see [Required resources for Amazon ECS blue/green deployments](https://docs.aws.amazon.com/AmazonECS/latest/developerguide/blue-green-deployment-implementation.html) in the Amazon Elastic Container Service Developer Guide.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `alternateTargetGroupArn` | string | no |  | The Amazon Resource Name (ARN) of the alternate target group for Amazon ECS blue/green deployments. |
| `productionListenerRule` | string | no |  | The Amazon Resource Name (ARN) that that identifies the production listener rule (in the case of an Application Load Balancer) or listener (in the case for an Network Load Balancer) for routing production traffic. |
| `testListenerRule` | string | no |  | The Amazon Resource Name (ARN) that identifies ) that identifies the test listener rule (in the case of an Application Load Balancer) or listener (in the case for an Network Load Balancer) for routing test traffic. |
| `roleArn` | string | no |  | The Amazon Resource Name (ARN) of the IAM role that grants Amazon ECS permission to call the Elastic Load Balancing APIs for you. |

### AgentUpdateStatus

- Kind: enum

| Value | Description |
|---|---|
| `PENDING` |  |
| `STAGING` |  |
| `STAGED` |  |
| `UPDATING` |  |
| `UPDATED` |  |
| `FAILED` |  |

### ApplicationProtocol

- Kind: enum

| Value | Description |
|---|---|
| `http` |  |
| `http2` |  |
| `grpc` |  |

### AssignPublicIp

- Kind: enum

| Value | Description |
|---|---|
| `ENABLED` |  |
| `DISABLED` |  |

### AttachmentStateChange

- Kind: structure
- An object representing a change in state for a task attachment.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `attachmentArn` | string | yes |  | The Amazon Resource Name (ARN) of the attachment. |
| `status` | string | yes |  | The status of the attachment. |

### AttestationPolicyStatus

- Kind: enum
- The status of the attestation policy for a task that uses the `CONFIDENTIAL_SANDBOX` isolation mode.

| Value | Description |
|---|---|
| `CONFIGURED` | An attestation policy is configured for the task. |

### AttributeLimitExceededException

- Kind: structure (error, client)
- You can apply up to 10 custom attributes for each resource. You can view the attributes of a resource with [ListAttributes](https://docs.aws.amazon.com/AmazonECS/latest/APIReference/API_ListAttributes.html). You can remove existing attributes on a resource with [DeleteAttributes](https://docs.aws.amazon.com/AmazonECS/latest/APIReference/API_DeleteAttributes.html).

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `message` | string | no |  | Message that describes the cause of the exception. |

### AutoRepairActionsStatus

- Kind: enum

| Value | Description |
|---|---|
| `ENABLED` |  |
| `DISABLED` |  |

### AutoRepairConfiguration

- Kind: structure
- The auto repair configuration for an Amazon ECS Managed Instances capacity provider. When enabled, Amazon ECS automatically replaces container instances that are detected as unhealthy based on container instance health checks, including accelerated compute device and daemon health checks.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `actionsStatus` | [AutoRepairActionsStatus](shapes-1.md#autorepairactionsstatus) | no |  | The status of auto repair actions for the capacity provider. When set to `ENABLED`, Amazon ECS automatically replaces container instances with an `IMPAIRED` health status. When set to `DISABLED`, Amazon ECS still monitors container instance health but does not automatically replace impaired instances. |

### AvailabilityZoneRebalancing

- Kind: enum

| Value | Description |
|---|---|
| `ENABLED` |  |
| `DISABLED` |  |

### AwsVpcConfiguration

- Kind: structure
- An object representing the networking details for a task or service. For example `awsVpcConfiguration={subnets=["subnet-12344321"],securityGroups=["sg-12344321"]}`.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `subnets` | list<string> | yes |  | The IDs of the subnets associated with the task or service. There's a limit of 16 subnets that can be specified.<br>Note:<br>All specified subnets must be from the same VPC. |
| `securityGroups` | list<string> | no |  | The IDs of the security groups associated with the task or service. If you don't specify a security group, the default security group for the VPC is used. There's a limit of 5 security groups that can be specified.<br>Note:<br>All specified security groups must be from the same VPC. |
| `assignPublicIp` | [AssignPublicIp](shapes-1.md#assignpublicip) | no |  | Whether the task's elastic network interface receives a public IP address.<br>Consider the following when you set this value:<br>- When you use `create-service` or `update-service`, the default is `DISABLED`.<br>- When the service `deploymentController` is `ECS`, the value must be `DISABLED`. |

### BareMetal

- Kind: enum

| Value | Description |
|---|---|
| `included` |  |
| `required` |  |
| `excluded` |  |

### BaselineEbsBandwidthMbpsRequest

- Kind: structure
- The minimum and maximum baseline Amazon EBS bandwidth in megabits per second (Mbps) for instance type selection. This is important for workloads with high storage I/O requirements.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `min` | integer | no |  | The minimum baseline Amazon EBS bandwidth in Mbps. Instance types with lower Amazon EBS bandwidth are excluded from selection. |
| `max` | integer | no |  | The maximum baseline Amazon EBS bandwidth in Mbps. Instance types with higher Amazon EBS bandwidth are excluded from selection. |

### BlockedException

- Kind: structure (error, client)
- Your Amazon Web Services account was blocked. For more information, contact [Amazon Web Services Support](http://aws.amazon.com/contact-us/).

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `message` | string | no |  | Message that describes the cause of the exception. |

### BurstablePerformance

- Kind: enum

| Value | Description |
|---|---|
| `included` |  |
| `required` |  |
| `excluded` |  |

### CPUArchitecture

- Kind: enum

| Value | Description |
|---|---|
| `X86_64` |  |
| `ARM64` |  |

### CanaryConfiguration

- Kind: structure
- Configuration for a canary deployment strategy that shifts a fixed percentage of traffic to the new service revision, waits for a specified bake time, then shifts the remaining traffic.<br>This is only valid when you run `CreateService` or `UpdateService` with `deploymentController` set to `ECS` and a `deploymentConfiguration` with a strategy set to `CANARY`.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `canaryPercent` | double | no |  | The percentage of production traffic to shift to the new service revision during the canary phase. Valid values are multiples of 0.1 from 0.1 to 100.0. The default value is 5.0. |
| `canaryBakeTimeInMinutes` | integer | no |  | The amount of time in minutes to wait during the canary phase before shifting the remaining production traffic to the new service revision. Valid values are 0 to 1440 minutes (24 hours). The default value is 10. |

### CapacityOptionType

- Kind: enum

| Value | Description |
|---|---|
| `ON_DEMAND` |  |
| `SPOT` |  |
| `RESERVED` |  |

### CapacityProviderField

- Kind: enum

| Value | Description |
|---|---|
| `TAGS` |  |

### CapacityProviderStatus

- Kind: enum

| Value | Description |
|---|---|
| `PROVISIONING` |  |
| `ACTIVE` |  |
| `DEPROVISIONING` |  |
| `INACTIVE` |  |

### CapacityProviderStrategyItem

- Kind: structure
- The details of a capacity provider strategy. A capacity provider strategy can be set when using the [RunTask](https://docs.aws.amazon.com/AmazonECS/latest/APIReference/API_RunTask.html)or [CreateCluster](https://docs.aws.amazon.com/AmazonECS/latest/APIReference/API_CreateCluster.html) APIs or as the default capacity provider strategy for a cluster with the `CreateCluster` API.<br>Only capacity providers that are already associated with a cluster and have an `ACTIVE` or `UPDATING` status can be used in a capacity provider strategy. The [PutClusterCapacityProviders](https://docs.aws.amazon.com/AmazonECS/latest/APIReference/API_PutClusterCapacityProviders.html) API is used to associate a capacity provider with a cluster.<br>If specifying a capacity provider that uses an Auto Scaling group, the capacity provider must already be created. New Auto Scaling group capacity providers can be created with the [CreateClusterCapacityProvider](https://docs.aws.amazon.com/AmazonECS/latest/APIReference/API_CreateClusterCapacityProvider.html) API operation.<br>To use a Fargate capacity provider, specify either the `FARGATE` or `FARGATE_SPOT` capacity providers. The Fargate capacity providers are available to all accounts and only need to be associated with a cluster to be used in a capacity provider strategy.<br>With `FARGATE_SPOT`, you can run interruption tolerant tasks at a rate that's discounted compared to the `FARGATE` price. `FARGATE_SPOT` runs tasks on spare compute capacity. When Amazon Web Services needs the capacity back, your tasks are interrupted with a two-minute warning. `FARGATE_SPOT` supports Linux tasks with the X86_64 architecture on platform version 1.3.0 or later. `FARGATE_SPOT` supports Linux tasks with the ARM64 architecture on platform version 1.4.0 or later.<br>A capacity provider strategy can contain a maximum of 20 capacity providers.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `capacityProvider` | string | yes |  | The short name of the capacity provider. |
| `weight` | integer | no | range 0..1000; model default `0` | The weight value designates the relative percentage of the total number of tasks launched that should use the specified capacity provider. The `weight` value is taken into consideration after the `base` value, if defined, is satisfied.<br>If no `weight` value is specified, the default value of `0` is used. When multiple capacity providers are specified within a capacity provider strategy, at least one of the capacity providers must have a weight value greater than zero and any capacity providers with a weight of `0` can't be used to place tasks. If you specify multiple capacity providers in a strategy that all have a weight of `0`, any `RunTask` or `CreateService` actions using the capacity provider strategy will fail.<br>Weight value characteristics:<br>- Weight is considered after the base value is satisfied<br>- The default value is `0` if not specified<br>- The valid range is 0 to 1,000<br>- At least one capacity provider must have a weight greater than zero<br>- Capacity providers with weight of `0` cannot place tasks<br>Task distribution logic:<br>- Base satisfaction: The minimum number of tasks specified by the base value are placed on that capacity provider<br>- Weight distribution: After base requirements are met, additional tasks are distributed according to weight ratios<br>Examples:<br>Equal Distribution: Two capacity providers both with weight `1` will split tasks evenly after base requirements are met.<br>Weighted Distribution: If capacityProviderA has weight `1` and capacityProviderB has weight `4`, then for every 1 task on A, 4 tasks will run on B. |
| `base` | integer | no | range 0..100000; model default `0` | The base value designates how many tasks, at a minimum, to run on the specified capacity provider for each service. Only one capacity provider in a capacity provider strategy can have a base defined. If no value is specified, the default value of `0` is used.<br>Base value characteristics:<br>- Only one capacity provider in a strategy can have a base defined<br>- The default value is `0` if not specified<br>- The valid range is 0 to 100,000<br>- Base requirements are satisfied first before weight distribution |

### CapacityProviderType

- Kind: enum

| Value | Description |
|---|---|
| `EC2_AUTOSCALING` |  |
| `MANAGED_INSTANCES` |  |
| `FARGATE` |  |
| `FARGATE_SPOT` |  |

### CapacityProviderUpdateStatus

- Kind: enum

| Value | Description |
|---|---|
| `CREATE_IN_PROGRESS` |  |
| `CREATE_COMPLETE` |  |
| `CREATE_FAILED` |  |
| `DELETE_IN_PROGRESS` |  |
| `DELETE_COMPLETE` |  |
| `DELETE_FAILED` |  |
| `UPDATE_IN_PROGRESS` |  |
| `UPDATE_COMPLETE` |  |
| `UPDATE_FAILED` |  |

### CapacityReservationPreference

- Kind: enum

| Value | Description |
|---|---|
| `RESERVATIONS_ONLY` |  |
| `RESERVATIONS_FIRST` |  |
| `RESERVATIONS_EXCLUDED` |  |

### CapacityReservationRequest

- Kind: structure
- The Capacity Reservation configurations to be used when using the `RESERVED` capacity option type.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `reservationGroupArn` | string | no |  | The ARN of the Capacity Reservation resource group in which to run the instance. |
| `reservationPreference` | [CapacityReservationPreference](shapes-1.md#capacityreservationpreference) | no |  | The preference on when capacity reservations should be used.<br>Valid values are:<br>- `RESERVATIONS_ONLY` - Exclusively launch instances into capacity reservations that match the instance requirements configured for the capacity provider. If none exist, instances will fail to provision.<br>- `RESERVATIONS_FIRST` - Prefer to launch instances into a capacity reservation if any exist that match the instance requirements configured for the capacity provider. If none exist, fall back to launching instances On-Demand.<br>- `RESERVATIONS_EXCLUDED` - Avoid using capacity reservations and launch exclusively On-Demand. |

### ClientException

- Kind: structure (error, client)
- These errors are usually caused by a client action. This client action might be using an action or resource on behalf of a user that doesn't have permissions to use the action or resource. Or, it might be specifying an identifier that isn't valid.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `message` | string | no |  | Message that describes the cause of the exception. |

### ClusterContainsCapacityProviderException

- Kind: structure (error, client)
- The cluster contains one or more capacity providers that prevent the requested operation. This exception occurs when you try to delete a cluster that still has active capacity providers, including Amazon ECS Managed Instances capacity providers. You must first delete all capacity providers from the cluster before you can delete the cluster itself.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `message` | string | no |  | Message that describes the cause of the exception. |

### ClusterContainsContainerInstancesException

- Kind: structure (error, client)
- You can't delete a cluster that has registered container instances. First, deregister the container instances before you can delete the cluster. For more information, see [DeregisterContainerInstance](https://docs.aws.amazon.com/AmazonECS/latest/APIReference/API_DeregisterContainerInstance.html).

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `message` | string | no |  | Message that describes the cause of the exception. |

### ClusterContainsServicesException

- Kind: structure (error, client)
- You can't delete a cluster that contains services. First, update the service to reduce its desired task count to 0, and then delete the service. For more information, see [UpdateService](https://docs.aws.amazon.com/AmazonECS/latest/APIReference/API_UpdateService.html) and [DeleteService](https://docs.aws.amazon.com/AmazonECS/latest/APIReference/API_DeleteService.html).

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `message` | string | no |  | Message that describes the cause of the exception. |

### ClusterContainsTasksException

- Kind: structure (error, client)
- You can't delete a cluster that has active tasks.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `message` | string | no |  | Message that describes the cause of the exception. |

### ClusterField

- Kind: enum

| Value | Description |
|---|---|
| `ATTACHMENTS` |  |
| `CONFIGURATIONS` |  |
| `SETTINGS` |  |
| `STATISTICS` |  |
| `TAGS` |  |

### ClusterNotFoundException

- Kind: structure (error, client)
- The specified cluster wasn't found. You can view your available clusters with [ListClusters](https://docs.aws.amazon.com/AmazonECS/latest/APIReference/API_ListClusters.html). Amazon ECS clusters are Region specific.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `message` | string | no |  | Message that describes the cause of the exception. |

### ClusterServiceConnectDefaults

- Kind: structure
- Use this parameter to set a default Service Connect namespace. After you set a default Service Connect namespace, any new services with Service Connect turned on that are created in the cluster are added as client services in the namespace. This setting only applies to new services that set the `enabled` parameter to `true` in the `ServiceConnectConfiguration`. You can set the namespace of each service individually in the `ServiceConnectConfiguration` to override this default parameter.<br>Tasks that run in a namespace can use short names to connect to services in the namespace. Tasks can connect to services across all of the clusters in the namespace. Tasks connect through a managed proxy container that collects logs and metrics for increased visibility. Only the tasks that Amazon ECS services create are supported with Service Connect. For more information, see [Service Connect](https://docs.aws.amazon.com/AmazonECS/latest/developerguide/service-connect.html) in the Amazon Elastic Container Service Developer Guide.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `namespace` | string | no |  | The namespace name or full Amazon Resource Name (ARN) of the Cloud Map namespace. When you create a service and don't specify a Service Connect configuration, this namespace is used. |

### ClusterServiceConnectDefaultsRequest

- Kind: structure
- Use this parameter to set a default Service Connect namespace. After you set a default Service Connect namespace, any new services with Service Connect turned on that are created in the cluster are added as client services in the namespace. This setting only applies to new services that set the `enabled` parameter to `true` in the `ServiceConnectConfiguration`. You can set the namespace of each service individually in the `ServiceConnectConfiguration` to override this default parameter.<br>Tasks that run in a namespace can use short names to connect to services in the namespace. Tasks can connect to services across all of the clusters in the namespace. Tasks connect through a managed proxy container that collects logs and metrics for increased visibility. Only the tasks that Amazon ECS services create are supported with Service Connect. For more information, see [Service Connect](https://docs.aws.amazon.com/AmazonECS/latest/developerguide/service-connect.html) in the Amazon Elastic Container Service Developer Guide.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `namespace` | string | yes |  | The namespace name or full Amazon Resource Name (ARN) of the Cloud Map namespace that's used when you create a service and don't specify a Service Connect configuration. The namespace name can include up to 1024 characters. The name is case-sensitive. The name can't include greater than (>), less than (\<), double quotation marks ("), or slash (/).<br>If you enter an existing namespace name or ARN, then that namespace will be used. Any namespace type is supported. The namespace must be in this account and this Amazon Web Services Region.<br>If you enter a new name, a Cloud Map namespace will be created. Amazon ECS creates a Cloud Map namespace with the "API calls" method of instance discovery only. This instance discovery method is the "HTTP" namespace type in the Command Line Interface. Other types of instance discovery aren't used by Service Connect.<br>If you update the cluster with an empty string `""` for the namespace name, the cluster configuration for Service Connect is removed. Note that the namespace will remain in Cloud Map and must be deleted separately.<br>For more information about Cloud Map, see [Working with Services](https://docs.aws.amazon.com/cloud-map/latest/dg/working-with-services.html) in the Cloud Map Developer Guide. |

### ClusterSetting

- Kind: structure
- The settings to use when creating a cluster. This parameter is used to turn on CloudWatch Container Insights with enhanced observability or CloudWatch Container Insights for a cluster.<br>Container Insights with enhanced observability provides all the Container Insights metrics, plus additional task and container metrics. This version supports enhanced observability for Amazon ECS clusters using the Amazon EC2 and Fargate launch types. After you configure Container Insights with enhanced observability on Amazon ECS, Container Insights auto-collects detailed infrastructure telemetry from the cluster level down to the container level in your environment and displays these critical performance data in curated dashboards removing the heavy lifting in observability set-up.<br>For more information, see [Monitor Amazon ECS containers using Container Insights with enhanced observability](https://docs.aws.amazon.com/AmazonECS/latest/developerguide/cloudwatch-container-insights.html) in the Amazon Elastic Container Service Developer Guide.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `name` | [ClusterSettingName](shapes-1.md#clustersettingname) | no |  | The name of the cluster setting. The value is `containerInsights`. |
| `value` | string | no |  | The value to set for the cluster setting. The supported values are `enhanced`, `enabled`, and `disabled`.<br>To use Container Insights with enhanced observability, set the `containerInsights` account setting to `enhanced`.<br>To use Container Insights, set the `containerInsights` account setting to `enabled`.<br>If a cluster value is specified, it will override the `containerInsights` value set with [PutAccountSetting](https://docs.aws.amazon.com/AmazonECS/latest/APIReference/API_PutAccountSetting.html) or [PutAccountSettingDefault](https://docs.aws.amazon.com/AmazonECS/latest/APIReference/API_PutAccountSettingDefault.html). |

### ClusterSettingName

- Kind: enum

| Value | Description |
|---|---|
| `containerInsights` |  |

### Compatibility

- Kind: enum

| Value | Description |
|---|---|
| `EC2` |  |
| `FARGATE` |  |
| `EXTERNAL` |  |
| `MANAGED_INSTANCES` |  |

### ConflictException

- Kind: structure (error, client)
- The request could not be processed because of conflict in the current state of the resource.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `resourceIds` | list<string> | no |  | The existing task ARNs which are already associated with the `clientToken`. |
| `message` | string | no |  | Message that describes the cause of the exception. |

### Connectivity

- Kind: enum

| Value | Description |
|---|---|
| `CONNECTED` |  |
| `DISCONNECTED` |  |

### ContainerCondition

- Kind: enum

| Value | Description |
|---|---|
| `START` |  |
| `COMPLETE` |  |
| `SUCCESS` |  |
| `HEALTHY` |  |

### ContainerDependency

- Kind: structure
- The dependencies defined for container startup and shutdown. A container can contain multiple dependencies. When a dependency is defined for container startup, for container shutdown it is reversed.<br>Your Amazon ECS container instances require at least version 1.26.0 of the container agent to use container dependencies. However, we recommend using the latest container agent version. For information about checking your agent version and updating to the latest version, see [Updating the Amazon ECS Container Agent](https://docs.aws.amazon.com/AmazonECS/latest/developerguide/ecs-agent-update.html) in the Amazon Elastic Container Service Developer Guide. If you're using an Amazon ECS-optimized Linux AMI, your instance needs at least version 1.26.0-1 of the `ecs-init` package. If your container instances are launched from version `20190301` or later, then they contain the required versions of the container agent and `ecs-init`. For more information, see [Amazon ECS-optimized Linux AMI](https://docs.aws.amazon.com/AmazonECS/latest/developerguide/ecs-optimized_AMI.html) in the Amazon Elastic Container Service Developer Guide.<br>Note:<br>For tasks that use the Fargate launch type, the task or service requires the following platforms:<br>- Linux platform version `1.3.0` or later.<br>- Windows platform version `1.0.0` or later.<br>For more information about how to create a container dependency, see [Container dependency](https://docs.aws.amazon.com/AmazonECS/latest/developerguide/example_task_definitions.html#example_task_definition-containerdependency) in the Amazon Elastic Container Service Developer Guide.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `containerName` | string | yes |  | The name of a container. |
| `condition` | [ContainerCondition](shapes-1.md#containercondition) | yes |  | The dependency condition of the container. The following are the available conditions and their behavior:<br>- `START` - This condition emulates the behavior of links and volumes today. It validates that a dependent container is started before permitting other containers to start.<br>- `COMPLETE` - This condition validates that a dependent container runs to completion (exits) before permitting other containers to start. This can be useful for nonessential containers that run a script and then exit. This condition can't be set on an essential container.<br>- `SUCCESS` - This condition is the same as `COMPLETE`, but it also requires that the container exits with a `zero` status. This condition can't be set on an essential container.<br>- `HEALTHY` - This condition validates that the dependent container passes its Docker health check before permitting other containers to start. This requires that the dependent container has health checks configured. This condition is confirmed only at task startup. |

### ContainerImage

- Kind: structure
- The details about the container image a service revision uses.<br>To ensure that all tasks in a service use the same container image, Amazon ECS resolves container image names and any image tags specified in the task definition to container image digests.<br>After the container image digest has been established, Amazon ECS uses the digest to start any other desired tasks, and for any future service and service revision updates. This leads to all tasks in a service always running identical container images, resulting in version consistency for your software. For more information, see [Container image resolution](https://docs.aws.amazon.com/AmazonECS/latest/developerguide/deployment-type-ecs.html#deployment-container-image-stability) in the Amazon ECS Developer Guide.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `containerName` | string | no |  | The name of the container. |
| `imageDigest` | string | no |  | The container image digest. |
| `image` | string | no |  | The container image. |

### ContainerInstanceField

- Kind: enum

| Value | Description |
|---|---|
| `TAGS` |  |
| `CONTAINER_INSTANCE_HEALTH` |  |

### ContainerInstanceStatus

- Kind: enum

| Value | Description |
|---|---|
| `ACTIVE` |  |
| `DRAINING` |  |
| `REGISTERING` |  |
| `DEREGISTERING` |  |
| `REGISTRATION_FAILED` |  |

### ContainerRestartPolicy

- Kind: structure
- You can enable a restart policy for each container defined in your task definition, to overcome transient failures faster and maintain task availability. When you enable a restart policy for a container, Amazon ECS can restart the container if it exits, without needing to replace the task. For more information, see [Restart individual containers in Amazon ECS tasks with container restart policies](https://docs.aws.amazon.com/AmazonECS/latest/developerguide/container-restart-policy.html) in the Amazon Elastic Container Service Developer Guide.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `enabled` | boolean | yes |  | Specifies whether a restart policy is enabled for the container. |
| `ignoredExitCodes` | list<integer> | no |  | A list of exit codes that Amazon ECS will ignore and not attempt a restart on. You can specify a maximum of 50 container exit codes. By default, Amazon ECS does not ignore any exit codes. |
| `restartAttemptPeriod` | integer | no |  | A period of time (in seconds) that the container must run for before a restart can be attempted. A container can be restarted only once every `restartAttemptPeriod` seconds. If a container isn't able to run for this time period and exits early, it will not be restarted. You can set a minimum `restartAttemptPeriod` of 60 seconds and a maximum `restartAttemptPeriod` of 1800 seconds. By default, a container must run for 300 seconds before it can be restarted. |

### CpuManufacturer

- Kind: enum

| Value | Description |
|---|---|
| `intel` |  |
| `amd` |  |
| `amazon-web-services` |  |

### CreatedAt

- Kind: structure
- The optional filter to narrow the `ListServiceDeployment` results.<br>If you do not specify a value, service deployments that were created before the current time are included in the result.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `before` | timestamp | no |  | Include service deployments in the result that were created before this time. The format is yyyy-MM-dd HH:mm:ss.SSSSSS. |
| `after` | timestamp | no |  | Include service deployments in the result that were created after this time. The format is yyyy-MM-dd HH:mm:ss.SSSSSS. |

### DaemonAlarmConfiguration

- Kind: structure
- The CloudWatch alarm configuration for a daemon. When enabled, CloudWatch alarms determine whether a daemon deployment has failed.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `alarmNames` | list<string> | no |  | The CloudWatch alarm names to monitor during a daemon deployment. |
| `enable` | boolean | no | model default `false` | Determines whether to use the CloudWatch alarm option in the daemon deployment process. The default value is `false`. |

### DaemonCapacityProvider

- Kind: structure
- Information about a capacity provider associated with a daemon revision.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `arn` | string | no |  | The Amazon Resource Name (ARN) of the capacity provider. |
| `runningCount` | integer | no | model default `0` | The number of daemon tasks running on this capacity provider. |
| `withoutDaemonCount` | integer | no | model default `0` | The number of instances on this capacity provider that are running without the daemon task. This applies to daemons that aren't critical, where the instance remains available for your other tasks even if the daemon task can't start or stops. These instances aren't included in `runningCount`. |

### DaemonCircuitBreaker

- Kind: structure
- Information about the circuit breaker used to determine when a daemon deployment has failed.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `failureCount` | integer | no | model default `0` | The number of times the circuit breaker detected a daemon deployment failure. |
| `status` | [DaemonDeploymentRollbackMonitorsStatus](shapes-1.md#daemondeploymentrollbackmonitorsstatus) | no |  | The circuit breaker status. Amazon ECS is not using the circuit breaker for daemon deployment failures when the status is `DISABLED`. |
| `threshold` | integer | no | model default `0` | The threshold which determines that the daemon deployment failed. |

### DaemonContainerImage

- Kind: structure
- The details about the container image a daemon revision uses.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `containerName` | string | no |  | The name of the container. |
| `imageDigest` | string | no |  | The container image digest. |
| `image` | string | no |  | The container image. |

### DaemonDeployment

- Kind: structure
- Information about a daemon deployment. A daemon deployment orchestrates the progressive rollout of daemon task updates across container instances.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `daemonDeploymentArn` | string | no |  | The Amazon Resource Name (ARN) of the daemon deployment. |
| `clusterArn` | string | no |  | The Amazon Resource Name (ARN) of the cluster that hosts the daemon. |
| `status` | [DaemonDeploymentStatus](shapes-1.md#daemondeploymentstatus) | no |  | The status of the daemon deployment. |
| `statusReason` | string | no |  | Information about why the daemon deployment is in the current status. |
| `targetDaemonRevision` | [DaemonDeploymentRevisionDetail](shapes-1.md#daemondeploymentrevisiondetail) | no |  | The daemon revision being deployed. |
| `sourceDaemonRevisions` | list<[DaemonDeploymentRevisionDetail](shapes-1.md#daemondeploymentrevisiondetail)> | no |  | The currently deployed daemon revisions that are being replaced. |
| `circuitBreaker` | [DaemonCircuitBreaker](shapes-1.md#daemoncircuitbreaker) | no |  | The circuit breaker configuration that determines when a daemon deployment has failed. |
| `alarms` | [DaemonDeploymentAlarms](shapes-1.md#daemondeploymentalarms) | no |  | The CloudWatch alarms that determine when a daemon deployment fails. |
| `rollback` | [DaemonRollback](shapes-1.md#daemonrollback) | no |  | The rollback options for the daemon deployment. |
| `deploymentConfiguration` | [DaemonDeploymentConfiguration](shapes-1.md#daemondeploymentconfiguration) | no |  | The deployment configuration used for this daemon deployment. |
| `createdAt` | timestamp | no |  | The time the daemon deployment was created. The format is yyyy-MM-dd HH:mm:ss.SSSSSS. |
| `startedAt` | timestamp | no |  | The time the daemon deployment started. The format is yyyy-MM-dd HH:mm:ss.SSSSSS. |
| `stoppedAt` | timestamp | no |  | The time the daemon deployment stopped. The format is yyyy-MM-dd HH:mm:ss.SSSSSS. |
| `finishedAt` | timestamp | no |  | The time the daemon deployment finished. The format is yyyy-MM-dd HH:mm:ss.SSSSSS. |

### DaemonDeploymentAlarms

- Kind: structure
- The CloudWatch alarms used to determine a daemon deployment failed.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `status` | [DaemonDeploymentRollbackMonitorsStatus](shapes-1.md#daemondeploymentrollbackmonitorsstatus) | no |  | The status of the alarms check. Amazon ECS is not using alarms for daemon deployment failures when the status is `DISABLED`. |
| `alarmNames` | list<string> | no |  | The name of the CloudWatch alarms that determine when a daemon deployment failed. |
| `triggeredAlarmNames` | list<string> | no |  | One or more CloudWatch alarm names that have been triggered during the daemon deployment. |

### DaemonDeploymentCapacityProvider

- Kind: structure
- Information about a capacity provider during a daemon deployment.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `arn` | string | no |  | The Amazon Resource Name (ARN) of the capacity provider. |
| `runningInstanceCount` | integer | no |  | The number of instances running daemon tasks on this capacity provider. |
| `withoutDaemonInstanceCount` | integer | no |  | The number of instances on this capacity provider that are running without the daemon task. This applies to daemons that aren't critical, where the instance remains available for your other tasks even if the daemon task can't start or stops. These instances aren't included in `runningInstanceCount`. |
| `drainingInstanceCount` | integer | no |  | The number of instances being drained on this capacity provider during the deployment. |

### DaemonDeploymentConfiguration

- Kind: structure
- Optional deployment parameters that control how a daemon rolls out updates across container instances.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `drainPercent` | double | no | range 0.0..100.0 | The percentage of container instances to drain simultaneously during a daemon deployment. Valid values are between 0.0 and 100.0. |
| `alarms` | [DaemonAlarmConfiguration](shapes-1.md#daemonalarmconfiguration) | no |  | The CloudWatch alarm configuration for the daemon deployment. When alarms are triggered during a deployment, the deployment can be automatically rolled back. |
| `bakeTimeInMinutes` | integer | no | model default `0` | The amount of time (in minutes) to wait after a successful deployment step before proceeding. This allows time to monitor for issues before continuing. The default value is 0. |

### DaemonDeploymentRevisionDetail

- Kind: structure
- Details about a daemon revision during a deployment, including running and draining instance counts per capacity provider.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `arn` | string | no |  | The Amazon Resource Name (ARN) of the daemon revision. |
| `capacityProviders` | list<[DaemonDeploymentCapacityProvider](shapes-1.md#daemondeploymentcapacityprovider)> | no |  | The capacity providers associated with this daemon revision during the deployment. |
| `totalRunningInstanceCount` | integer | no |  | The total number of instances running daemon tasks for this revision. |
| `totalWithoutDaemonInstanceCount` | integer | no |  | The total number of instances running without the daemon task for this revision, across all capacity providers. These instances aren't included in `totalRunningInstanceCount`. |
| `totalDrainingInstanceCount` | integer | no |  | The total number of instances being drained for this revision during the deployment. |

### DaemonDeploymentRollbackMonitorsStatus

- Kind: enum

| Value | Description |
|---|---|
| `TRIGGERED` |  |
| `MONITORING` |  |
| `MONITORING_COMPLETE` |  |
| `DISABLED` |  |

### DaemonDeploymentStatus

- Kind: enum

| Value | Description |
|---|---|
| `PENDING` |  |
| `SUCCESSFUL` |  |
| `STOPPED` |  |
| `STOP_REQUESTED` |  |
| `IN_PROGRESS` |  |
| `ROLLBACK_IN_PROGRESS` |  |
| `ROLLBACK_SUCCESSFUL` |  |
| `ROLLBACK_FAILED` |  |

### DaemonDeploymentSummary

- Kind: structure
- A summary of a daemon deployment.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `daemonDeploymentArn` | string | no |  | The Amazon Resource Name (ARN) of the daemon deployment. |
| `daemonArn` | string | no |  | The Amazon Resource Name (ARN) of the daemon. |
| `clusterArn` | string | no |  | The Amazon Resource Name (ARN) of the cluster that hosts the daemon. |
| `status` | [DaemonDeploymentStatus](shapes-1.md#daemondeploymentstatus) | no |  | The status of the daemon deployment. |
| `statusReason` | string | no |  | Information about why the daemon deployment is in the current status. |
| `targetDaemonRevisionArn` | string | no |  | The ARN of the daemon revision being deployed. |
| `createdAt` | timestamp | no |  | The time the daemon deployment was created. |
| `startedAt` | timestamp | no |  | The time the daemon deployment started. |
| `stoppedAt` | timestamp | no |  | The time the daemon deployment stopped. |
| `finishedAt` | timestamp | no |  | The time the daemon deployment finished. |

### DaemonDetail

- Kind: structure
- The detailed information about a daemon.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `daemonArn` | string | no |  | The Amazon Resource Name (ARN) of the daemon. |
| `clusterArn` | string | no |  | The Amazon Resource Name (ARN) of the cluster that the daemon is running in. |
| `status` | [DaemonStatus](shapes-1.md#daemonstatus) | no |  | The status of the daemon. |
| `currentRevisions` | list<[DaemonRevisionDetail](shapes-1.md#daemonrevisiondetail)> | no |  | The current daemon revision details, including the running task counts per capacity provider. |
| `deploymentArn` | string | no |  | The Amazon Resource Name (ARN) of the most recent daemon deployment. |
| `createdAt` | timestamp | no |  | The Unix timestamp for the time when the daemon was created. |
| `updatedAt` | timestamp | no |  | The Unix timestamp for the time when the daemon was last updated. |

### DaemonIpcMode

- Kind: enum

| Value | Description |
|---|---|
| `none` | The daemon gets its own isolated IPC namespace. |
| `shared` | The daemon shares the IPC namespace with co-located tasks on the same container instance. |

### DaemonNotActiveException

- Kind: structure (error, client)
- The specified daemon isn't active. You can't update a daemon that's inactive. If you have previously deleted a daemon, you can re-create it with [CreateDaemon](https://docs.aws.amazon.com/AmazonECS/latest/APIReference/API_CreateDaemon.html).

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `message` | string | no |  | Message that describes the cause of the exception. |

### DaemonNotFoundException

- Kind: structure (error, client)
- The specified daemon wasn't found. You can view your available daemons with [ListDaemons](https://docs.aws.amazon.com/AmazonECS/latest/APIReference/API_ListDaemons.html). Amazon ECS daemons are cluster specific and Region specific.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `message` | string | no |  | Message that describes the cause of the exception. |

### DaemonPidMode

- Kind: enum

| Value | Description |
|---|---|
| `none` | The daemon gets its own isolated PID namespace. |
| `shared` | The daemon shares the PID namespace with co-located tasks on the same container instance. |

### DaemonPropagateTags

- Kind: enum

| Value | Description |
|---|---|
| `DAEMON` |  |
| `NONE` |  |

### DaemonRevision

- Kind: structure
- Information about a daemon revision. A daemon revision is a snapshot of the daemon's configuration at the time a deployment was initiated.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `daemonRevisionArn` | string | no |  | The Amazon Resource Name (ARN) of the daemon revision. |
| `clusterArn` | string | no |  | The Amazon Resource Name (ARN) of the cluster that hosts the daemon. |
| `daemonArn` | string | no |  | The Amazon Resource Name (ARN) of the daemon for this revision. |
| `daemonTaskDefinitionArn` | string | no |  | The Amazon Resource Name (ARN) of the daemon task definition used by this revision. |
| `createdAt` | timestamp | no |  | The Unix timestamp for the time when the daemon revision was created. |
| `containerImages` | list<[DaemonContainerImage](shapes-1.md#daemoncontainerimage)> | no |  | The container images used by the daemon revision. |
| `propagateTags` | [DaemonPropagateTags](shapes-1.md#daemonpropagatetags) | no |  | Specifies whether tags are propagated from the daemon to the daemon tasks. |
| `enableECSManagedTags` | boolean | no |  | Specifies whether Amazon ECS managed tags are turned on for the daemon tasks. |
| `enableExecuteCommand` | boolean | no |  | Specifies whether the execute command functionality is turned on for the daemon tasks. |
| `critical` | boolean | no |  | If the `critical` parameter of this daemon revision is `true`, and the daemon task fails, stops, or becomes unhealthy, Amazon ECS drains the container instance and stops the other tasks running on it. If the parameter is `false`, the daemon task failure doesn't affect the other tasks on the instance, and doesn't block instance registration. The default value is `true`. |

### DaemonRevisionDetail

- Kind: structure
- Details about a daemon revision, including the running task counts per capacity provider.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `arn` | string | no |  | The Amazon Resource Name (ARN) of the daemon revision. |
| `capacityProviders` | list<[DaemonCapacityProvider](shapes-1.md#daemoncapacityprovider)> | no |  | The capacity providers associated with this daemon revision. |
| `totalRunningCount` | integer | no | model default `0` | The total number of daemon tasks running for this revision. |
| `totalWithoutDaemonCount` | integer | no | model default `0` | The total number of instances running without the daemon task for this revision, across all capacity providers. These instances aren't included in `totalRunningCount`. |

### DaemonRollback

- Kind: structure
- Information about a daemon deployment rollback.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `reason` | string | no |  | The reason the rollback happened. For example, the circuit breaker initiated the rollback operation. |
| `startedAt` | timestamp | no |  | The time that the rollback started. The format is yyyy-MM-dd HH:mm:ss.SSSSSS. |
| `rollbackTargetDaemonRevisionArn` | string | no |  | The ARN of the daemon revision deployed as part of the rollback. |
| `rollbackCapacityProviders` | list<string> | no |  | The capacity providers involved in the rollback. |

### DaemonStatus

- Kind: enum

| Value | Description |
|---|---|
| `ACTIVE` |  |
| `DELETE_IN_PROGRESS` |  |

### DaemonSummary

- Kind: structure
- A summary of a daemon.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `daemonArn` | string | no |  | The Amazon Resource Name (ARN) of the daemon. |
| `status` | [DaemonStatus](shapes-1.md#daemonstatus) | no |  | The status of the daemon. |
| `createdAt` | timestamp | no |  | The Unix timestamp for the time when the daemon was created. |
| `updatedAt` | timestamp | no |  | The Unix timestamp for the time when the daemon was last updated. |

### DaemonTaskDefinitionRevisionFilter

- Kind: enum

| Value | Description |
|---|---|
| `LAST_REGISTERED` |  |

### DaemonTaskDefinitionStatus

- Kind: enum

| Value | Description |
|---|---|
| `ACTIVE` |  |
| `DELETE_IN_PROGRESS` |  |
| `DELETED` |  |

### DaemonTaskDefinitionStatusFilter

- Kind: enum

| Value | Description |
|---|---|
| `ACTIVE` |  |
| `DELETE_IN_PROGRESS` |  |
| `ALL` |  |

### DaemonTaskDefinitionSummary

- Kind: structure
- A summary of a daemon task definition.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `arn` | string | no |  | The Amazon Resource Name (ARN) of the daemon task definition. |
| `registeredAt` | timestamp | no |  | The Unix timestamp for the time when the daemon task definition was registered. |
| `registeredBy` | string | no |  | The principal that registered the daemon task definition. |
| `deleteRequestedAt` | timestamp | no |  | The Unix timestamp for the time when the daemon task definition delete was requested. |
| `status` | [DaemonTaskDefinitionStatus](shapes-1.md#daemontaskdefinitionstatus) | no |  | The status of the daemon task definition. |

### DeploymentAlarms

- Kind: structure
- One of the methods which provide a way for you to quickly identify when a deployment has failed, and then to optionally roll back the failure to the last working deployment.<br>When the alarms are generated, Amazon ECS sets the service deployment to failed. Set the rollback parameter to have Amazon ECS to roll back your service to the last completed deployment after a failure.<br>You can only use the `DeploymentAlarms` method to detect failures when the `DeploymentController` is set to `ECS`.<br>For more information, see [Rolling update](https://docs.aws.amazon.com/AmazonECS/latest/developerguide/deployment-type-ecs.html) in the Amazon Elastic Container Service Developer Guide .

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `alarmNames` | list<string> | yes |  | One or more CloudWatch alarm names. Use a "," to separate the alarms. |
| `rollback` | boolean | yes | model default `false` | Determines whether to configure Amazon ECS to roll back the service if a service deployment fails. If rollback is used, when a service deployment fails, the service is rolled back to the last deployment that completed successfully. |
| `enable` | boolean | yes | model default `false` | Determines whether to use the CloudWatch alarm option in the service deployment process. |

### DeploymentController

- Kind: structure
- The deployment controller to use for the service.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `type` | [DeploymentControllerType](shapes-1.md#deploymentcontrollertype) | yes |  | The deployment controller type to use.<br>The deployment controller is the mechanism that determines how tasks are deployed for your service. The valid options are:<br>- ECS<br>When you create a service which uses the `ECS` deployment controller, you can choose between the following deployment strategies:<br>- `ROLLING`: When you create a service which uses the rolling update (`ROLLING`) deployment strategy, the Amazon ECS service scheduler replaces the currently running tasks with new tasks. The number of tasks that Amazon ECS adds or removes from the service during a rolling update is controlled by the service deployment configuration.<br>Rolling update deployments are best suited for the following scenarios:<br>- Gradual service updates: You need to update your service incrementally without taking the entire service offline at once.<br>- Limited resource requirements: You want to avoid the additional resource costs of running two complete environments simultaneously (as required by blue/green deployments).<br>- Acceptable deployment time: Your application can tolerate a longer deployment process, as rolling updates replace tasks one by one.<br>- No need for instant roll back: Your service can tolerate a rollback process that takes minutes rather than seconds.<br>- Simple deployment process: You prefer a straightforward deployment approach without the complexity of managing multiple environments, target groups, and listeners.<br>- No load balancer requirement: Your service doesn't use or require a load balancer, Application Load Balancer, Network Load Balancer, or Service Connect (which are required for blue/green deployments).<br>- Stateful applications: Your application maintains state that makes it difficult to run two parallel environments.<br>- Cost sensitivity: You want to minimize deployment costs by not running duplicate environments during deployment.<br>Rolling updates are the default deployment strategy for services and provide a balance between deployment safety and resource efficiency for many common application scenarios.<br>- `BLUE_GREEN`: A blue/green deployment strategy (`BLUE_GREEN`) is a release methodology that reduces downtime and risk by running two identical production environments called blue and green. With Amazon ECS blue/green deployments, you can validate new service revisions before directing production traffic to them. This approach provides a safer way to deploy changes with the ability to quickly roll back if needed.<br>Amazon ECS blue/green deployments are best suited for the following scenarios:<br>- Service validation: When you need to validate new service revisions before directing production traffic to them<br>- Zero downtime: When your service requires zero-downtime deployments<br>- Instant roll back: When you need the ability to quickly roll back if issues are detected<br>- Load balancer requirement: When your service uses Application Load Balancer, Network Load Balancer, or Service Connect<br>- External<br>Use a third-party deployment controller.<br>- Blue/green deployment (powered by CodeDeploy)<br>CodeDeploy installs an updated version of the application as a new replacement task set and reroutes production traffic from the original application task set to the replacement task set. The original task set is terminated after a successful deployment. Use this deployment controller to verify a new deployment of a service before sending production traffic to it. |

### DeploymentControllerType

- Kind: enum

| Value | Description |
|---|---|
| `ECS` |  |
| `CODE_DEPLOY` |  |
| `EXTERNAL` |  |

### DeploymentEphemeralStorage

- Kind: structure
- The amount of ephemeral storage to allocate for the deployment.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `kmsKeyId` | string | no |  | Specify an Key Management Service key ID to encrypt the ephemeral storage for deployment. |

### DeploymentLifecycleHook

- Kind: structure
- A deployment lifecycle hook runs custom logic or pauses the deployment at specific stages of the deployment process. You can use Lambda functions or pause hooks as hook targets.<br>For more information, see [Lifecycle hooks for Amazon ECS service deployments](https://docs.aws.amazon.com/AmazonECS/latest/developerguide/deployment-lifecycle-hooks.html) in the Amazon Elastic Container Service Developer Guide.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `targetType` | [DeploymentLifecycleHookTargetType](shapes-1.md#deploymentlifecyclehooktargettype) | no |  | The type of action the lifecycle hook performs. Valid values are:<br>- `AWS_LAMBDA` - Invokes a Lambda function at the specified lifecycle stage. This is the default value.<br>- `PAUSE` - Pauses the deployment at the specified lifecycle stage until you call `ContinueServiceDeployment` to continue or roll back.<br>This field is optional. If not specified, the default value is `AWS_LAMBDA`. |
| `hookTargetArn` | string | no |  | The Amazon Resource Name (ARN) of the hook target. For `AWS_LAMBDA` hooks, this is the Lambda function ARN. This field is not applicable for `PAUSE` hooks.<br>You must provide this parameter when configuring an `AWS_LAMBDA` lifecycle hook. |
| `roleArn` | string | no |  | The Amazon Resource Name (ARN) of the IAM role that grants Amazon ECS permission to call Lambda functions on your behalf.<br>For more information, see [Permissions required for Lambda functions in Amazon ECS blue/green deployments](https://docs.aws.amazon.com/AmazonECS/latest/developerguide/blue-green-permissions.html) in the Amazon Elastic Container Service Developer Guide. |
| `lifecycleStages` | list<[DeploymentLifecycleHookStage](shapes-1.md#deploymentlifecyclehookstage)> | no |  | The lifecycle stages at which to run the hook. Choose from these valid values:<br>- RECONCILE_SERVICE<br>The reconciliation stage that only happens when you start a new service deployment with more than 1 service revision in an ACTIVE state.<br>You can use a lifecycle hook for this stage.<br>- PRE_SCALE_UP<br>The green service revision has not started. The blue service revision is handling 100% of the production traffic. There is no test traffic.<br>You can use a lifecycle hook for this stage.<br>- POST_SCALE_UP<br>The green service revision has started. The blue service revision is handling 100% of the production traffic. There is no test traffic.<br>You can use a lifecycle hook for this stage.<br>- TEST_TRAFFIC_SHIFT<br>The blue and green service revisions are running. The blue service revision handles 100% of the production traffic. The green service revision is migrating from 0% to 100% of test traffic.<br>You can use a lifecycle hook for this stage.<br>- POST_TEST_TRAFFIC_SHIFT<br>The test traffic shift is complete. The green service revision handles 100% of the test traffic.<br>You can use a lifecycle hook for this stage.<br>- PRE_PRODUCTION_TRAFFIC_SHIFT<br>Occurs before production traffic shift. For linear and canary deployments, this stage is invoked before every traffic shift step.<br>You can use a lifecycle hook for this stage.<br>- PRODUCTION_TRAFFIC_SHIFT<br>Production traffic is shifting to the green service revision. The green service revision is migrating from 0% to 100% of production traffic. For linear and canary deployments, this stage is invoked at every traffic shift step.<br>You can use a lifecycle hook for this stage.<br>- POST_PRODUCTION_TRAFFIC_SHIFT<br>The production traffic shift is complete.<br>You can use a lifecycle hook for this stage.<br>Note:<br>`PAUSE` hooks cannot be configured at `TEST_TRAFFIC_SHIFT` or `PRODUCTION_TRAFFIC_SHIFT` stages. These stages are only valid for `AWS_LAMBDA` hooks.<br>You must provide this parameter when configuring a deployment lifecycle hook. |
| `hookDetails` | document | no |  | Use this field to specify custom parameters that Amazon ECS passes to your Lambda function on each invocation. This field is not used for `PAUSE` hooks. |
| `timeoutConfiguration` | [DeploymentLifecycleHookTimeoutConfiguration](shapes-1.md#deploymentlifecyclehooktimeoutconfiguration) | no |  | The timeout configuration for the lifecycle hook. This specifies how long Amazon ECS waits before taking the timeout action if the hook is not resolved. |

### DeploymentLifecycleHookAction

- Kind: enum

| Value | Description |
|---|---|
| `ROLLBACK` |  |
| `CONTINUE` |  |

### DeploymentLifecycleHookDetail

- Kind: structure
- The details of a deployment lifecycle hook that is active during a service deployment.<br>You can view lifecycle hook details by calling [DescribeServiceDeployments](https://docs.aws.amazon.com/AmazonECS/latest/APIReference/API_DescribeServiceDeployments.html).

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `hookId` | string | no |  | The ID of the lifecycle hook. Use this value when calling `ContinueServiceDeployment` to continue or roll back a paused deployment. |
| `targetType` | [DeploymentLifecycleHookTargetType](shapes-1.md#deploymentlifecyclehooktargettype) | no |  | The type of action the lifecycle hook performs, such as `AWS_LAMBDA` or `PAUSE`. |
| `targetArn` | string | no |  | The Amazon Resource Name (ARN) of the hook target. For `AWS_LAMBDA` hooks, this is the Lambda function ARN. For `PAUSE` hooks, this field is not set. |
| `status` | [DeploymentLifecycleHookStatus](shapes-1.md#deploymentlifecyclehookstatus) | no |  | The status of the lifecycle hook. Valid values include `AWAITING_ACTION`, `IN_PROGRESS`, `SUCCEEDED`, `FAILED`, and `TIMED_OUT`. |
| `expiresAt` | timestamp | no |  | The time when the lifecycle hook times out. If the hook has not been completed by this time, Amazon ECS takes the timeout action. |
| `timeoutAction` | [DeploymentLifecycleHookAction](shapes-1.md#deploymentlifecyclehookaction) | no |  | The action Amazon ECS takes when the lifecycle hook times out. Valid values are `CONTINUE` and `ROLLBACK`. |

### DeploymentLifecycleHookStage

- Kind: enum

| Value | Description |
|---|---|
| `RECONCILE_SERVICE` |  |
| `PRE_SCALE_UP` |  |
| `POST_SCALE_UP` |  |
| `TEST_TRAFFIC_SHIFT` |  |
| `POST_TEST_TRAFFIC_SHIFT` |  |
| `PRE_PRODUCTION_TRAFFIC_SHIFT` |  |
| `PRODUCTION_TRAFFIC_SHIFT` |  |
| `POST_PRODUCTION_TRAFFIC_SHIFT` |  |

### DeploymentLifecycleHookStatus

- Kind: enum

| Value | Description |
|---|---|
| `AWAITING_ACTION` |  |
| `IN_PROGRESS` |  |
| `SUCCEEDED` |  |
| `FAILED` |  |
| `TIMED_OUT` |  |

### DeploymentLifecycleHookTargetType

- Kind: enum

| Value | Description |
|---|---|
| `AWS_LAMBDA` |  |
| `PAUSE` |  |

### DeploymentLifecycleHookTimeoutConfiguration

- Kind: structure
- The timeout configuration for a deployment lifecycle hook. This determines how long Amazon ECS waits for the hook to complete before taking the specified timeout action.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `timeoutInMinutes` | integer | no | range 1..20160 | The number of minutes Amazon ECS waits for the lifecycle hook to complete before taking the timeout action.<br>Default: 1440 (24 hours) |
| `action` | [DeploymentLifecycleHookAction](shapes-1.md#deploymentlifecyclehookaction) | no |  | The action Amazon ECS takes when the lifecycle hook times out. Valid values are:<br>- `CONTINUE` - Proceeds the deployment to the next lifecycle stage.<br>- `ROLLBACK` - Rolls back the deployment to the previous service revision.<br>Default: `ROLLBACK` |

### DeploymentRolloutState

- Kind: enum

| Value | Description |
|---|---|
| `COMPLETED` |  |
| `FAILED` |  |
| `IN_PROGRESS` |  |

### DeploymentStrategy

- Kind: enum

| Value | Description |
|---|---|
| `ROLLING` |  |
| `BLUE_GREEN` |  |
| `LINEAR` |  |
| `CANARY` |  |

### DesiredStatus

- Kind: enum

| Value | Description |
|---|---|
| `RUNNING` |  |
| `PENDING` |  |
| `STOPPED` |  |

### Device

- Kind: structure
- An object representing a container instance host device.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `hostPath` | string | yes |  | The path for the device on the host container instance. |
| `containerPath` | string | no |  | The path inside the container at which to expose the host device. |
| `permissions` | list<[DeviceCgroupPermission](shapes-1.md#devicecgrouppermission)> | no |  | The explicit permissions to provide to the container for the device. By default, the container has permissions for `read`, `write`, and `mknod` for the device. |

### DeviceCgroupPermission

- Kind: enum

| Value | Description |
|---|---|
| `read` |  |
| `write` |  |
| `mknod` |  |

### EBSResourceType

- Kind: enum

| Value | Description |
|---|---|
| `volume` |  |

### EFSAuthorizationConfig

- Kind: structure
- The authorization configuration details for the Amazon EFS file system.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `accessPointId` | string | no |  | The Amazon EFS access point ID to use. If an access point is specified, the root directory value specified in the `EFSVolumeConfiguration` must either be omitted or set to `/` which will enforce the path set on the EFS access point. If an access point is used, transit encryption must be on in the `EFSVolumeConfiguration`. For more information, see [Working with Amazon EFS access points](https://docs.aws.amazon.com/efs/latest/ug/efs-access-points.html) in the Amazon Elastic File System User Guide. |
| `iam` | [EFSAuthorizationConfigIAM](shapes-1.md#efsauthorizationconfigiam) | no |  | Determines whether to use the Amazon ECS task role defined in a task definition when mounting the Amazon EFS file system. If it is turned on, transit encryption must be turned on in the `EFSVolumeConfiguration`. If this parameter is omitted, the default value of `DISABLED` is used. For more information, see [Using Amazon EFS access points](https://docs.aws.amazon.com/AmazonECS/latest/developerguide/efs-volumes.html#efs-volume-accesspoints) in the Amazon Elastic Container Service Developer Guide. |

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
- This parameter is specified when you're using an Amazon Elastic File System file system for task storage. For more information, see [Amazon EFS volumes](https://docs.aws.amazon.com/AmazonECS/latest/developerguide/efs-volumes.html) in the Amazon Elastic Container Service Developer Guide.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `fileSystemId` | string | yes |  | The Amazon EFS file system ID to use. |
| `rootDirectory` | string | no |  | The directory within the Amazon EFS file system to mount as the root directory inside the host. If this parameter is omitted, the root of the Amazon EFS volume will be used. Specifying `/` will have the same effect as omitting this parameter.<br>Important:<br>If an EFS access point is specified in the `authorizationConfig`, the root directory parameter must either be omitted or set to `/` which will enforce the path set on the EFS access point. |
| `transitEncryption` | [EFSTransitEncryption](shapes-1.md#efstransitencryption) | no |  | Determines whether to use encryption for Amazon EFS data in transit between the Amazon ECS host and the Amazon EFS server. Transit encryption must be turned on if Amazon EFS IAM authorization is used. If this parameter is omitted, the default value of `DISABLED` is used. For more information, see [Encrypting data in transit](https://docs.aws.amazon.com/efs/latest/ug/encryption-in-transit.html) in the Amazon Elastic File System User Guide. |
| `transitEncryptionPort` | integer | no |  | The port to use when sending encrypted data between the Amazon ECS host and the Amazon EFS server. If you do not specify a transit encryption port, it will use the port selection strategy that the Amazon EFS mount helper uses. For more information, see [EFS mount helper](https://docs.aws.amazon.com/efs/latest/ug/efs-mount-helper.html) in the Amazon Elastic File System User Guide. |
| `authorizationConfig` | [EFSAuthorizationConfig](shapes-1.md#efsauthorizationconfig) | no |  | The authorization configuration details for the Amazon EFS file system. |

### ElbGatewayResources

- Kind: structure
- An Application Load Balancer and its associated resources that a gateway manages.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `loadBalancerArn` | string | no |  | The Amazon Resource Name (ARN) of the load balancer. |
| `listenerArn` | string | no |  | The Amazon Resource Name (ARN) of the listener on the load balancer. |
| `securityGroup` | string | no |  | The ID of the security group attached to the load balancer. |
| `gatewayRouteArns` | list<string> | no |  | The Amazon Resource Names (ARNs) of the gateway routes that use this load balancer for ingress. |

### EnvironmentFile

- Kind: structure
- A list of files containing the environment variables to pass to a container. You can specify up to ten environment files. The file must have a `.env` file extension. Each line in an environment file should contain an environment variable in `VARIABLE=VALUE` format. Lines beginning with `#` are treated as comments and are ignored.<br>If there are environment variables specified using the `environment` parameter in a container definition, they take precedence over the variables contained within an environment file. If multiple environment files are specified that contain the same variable, they're processed from the top down. We recommend that you use unique variable names. For more information, see [Use a file to pass environment variables to a container](https://docs.aws.amazon.com/AmazonECS/latest/developerguide/use-environment-file.html) in the Amazon Elastic Container Service Developer Guide.<br>Environment variable files are objects in Amazon S3 and all Amazon S3 security considerations apply.<br>You must use the following platforms for the Fargate launch type:<br>- Linux platform version `1.4.0` or later.<br>Consider the following when using the Fargate launch type:<br>- The file is handled like a native Docker env-file.<br>- There is no support for shell escape handling.<br>- The container entry point interperts the `VARIABLE` values.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `value` | string | yes |  | The Amazon Resource Name (ARN) of the Amazon S3 object containing the environment variable file. |
| `type` | [EnvironmentFileType](shapes-1.md#environmentfiletype) | yes |  | The file type to use. Environment files are objects in Amazon S3. The only supported value is `s3`. |

### EnvironmentFileType

- Kind: enum

| Value | Description |
|---|---|
| `s3` |  |

### EphemeralStorage

- Kind: structure
- The amount of ephemeral storage to allocate for the task. This parameter is used to expand the total amount of ephemeral storage available, beyond the default amount, for tasks hosted on Fargate. For more information, see [Using data volumes in tasks](https://docs.aws.amazon.com/AmazonECS/latest/developerguide/using_data_volumes.html) in the Amazon ECS Developer Guide;.<br>Note:<br>For tasks using the Fargate launch type, the task requires the following platforms:<br>- Linux platform version `1.4.0` or later.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `sizeInGiB` | integer | yes | model default `0` | The total amount, in GiB, of ephemeral storage to set for the task. The minimum supported value is `21` GiB and the maximum supported value is `200` GiB. |

### ExecuteCommandConfiguration

- Kind: structure
- The details of the execute command configuration.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `kmsKeyId` | string | no |  | Specify an Key Management Service key ID to encrypt the data between the local client and the container. |
| `logging` | [ExecuteCommandLogging](shapes-1.md#executecommandlogging) | no |  | The log setting to use for redirecting logs for your execute command results. The following log settings are available.<br>- `NONE`: The execute command session is not logged.<br>- `DEFAULT`: The `awslogs` configuration in the task definition is used. If no logging parameter is specified, it defaults to this value. If no `awslogs` log driver is configured in the task definition, the output won't be logged.<br>- `OVERRIDE`: Specify the logging details as a part of `logConfiguration`. If the `OVERRIDE` logging option is specified, the `logConfiguration` is required. |
| `logConfiguration` | [ExecuteCommandLogConfiguration](shapes-1.md#executecommandlogconfiguration) | no |  | The log configuration for the results of the execute command actions. The logs can be sent to CloudWatch Logs or an Amazon S3 bucket. When `logging=OVERRIDE` is specified, a `logConfiguration` must be provided. |

### ExecuteCommandLogConfiguration

- Kind: structure
- The log configuration for the results of the execute command actions. The logs can be sent to CloudWatch Logs or an Amazon S3 bucket.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `cloudWatchLogGroupName` | string | no |  | The name of the CloudWatch log group to send logs to.<br>Note:<br>The CloudWatch log group must already be created. |
| `cloudWatchEncryptionEnabled` | boolean | no | model default `false` | Determines whether to use encryption on the CloudWatch logs. If not specified, encryption will be off. |
| `s3BucketName` | string | no |  | The name of the S3 bucket to send logs to.<br>Note:<br>The S3 bucket must already be created. |
| `s3EncryptionEnabled` | boolean | no | model default `false` | Determines whether to use encryption on the S3 logs. If not specified, encryption is not used. |
| `s3KeyPrefix` | string | no |  | An optional folder in the S3 bucket to place logs in. |

### ExecuteCommandLogging

- Kind: enum

| Value | Description |
|---|---|
| `NONE` |  |
| `DEFAULT` |  |
| `OVERRIDE` |  |

### ExpressCpuArchitecture

- Kind: enum

| Value | Description |
|---|---|
| `X86_64` |  |
| `ARM64` |  |

### ExpressGatewayRepositoryCredentials

- Kind: structure
- The repository credentials for private registry authentication to pass to the container.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `credentialsParameter` | string | no |  | The Amazon Resource Name (ARN) of the secret containing the private repository credentials. |

### ExpressGatewayScalingTarget

- Kind: structure
- Defines the auto-scaling configuration for an Express service. This determines how the service automatically adjusts the number of running tasks based on demand metrics such as CPU utilization, memory utilization, or request count per target.<br>Auto-scaling helps ensure your application can handle varying levels of traffic while optimizing costs by scaling down during low-demand periods. You can specify the minimum and maximum number of tasks, the scaling metric, and the target value for that metric.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `minTaskCount` | integer | no |  | The minimum number of tasks to run in the Express service. |
| `maxTaskCount` | integer | no |  | The maximum number of tasks to run in the Express service. |
| `autoScalingMetric` | [ExpressGatewayServiceScalingMetric](shapes-1.md#expressgatewayservicescalingmetric) | no |  | The metric used for auto-scaling decisions. The default metric used for an Express service is `CPUUtilization`. |
| `autoScalingTargetValue` | integer | no |  | The target value for the auto-scaling metric. The default value for an Express service is 60. |

### ExpressGatewayServiceAwsLogsConfiguration

- Kind: structure
- Specifies the Amazon CloudWatch Logs configuration for the Express service container.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `logGroup` | string | yes |  | The name of the CloudWatch Logs log group to send container logs to. |
| `logStreamPrefix` | string | yes |  | The prefix for the CloudWatch Logs log stream names. The default for an Express service is `ecs`. |

### ExpressGatewayServiceInclude

- Kind: enum

| Value | Description |
|---|---|
| `TAGS` |  |

### ExpressGatewayServiceNetworkConfiguration

- Kind: structure
- The network configuration for an Express service. By default, an Express service utilizes subnets and security groups associated with the default VPC.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `securityGroups` | list<string> | no |  | The IDs of the security groups associated with the Express service. |
| `subnets` | list<string> | no |  | The IDs of the subnets associated with the Express service. |

### ExpressGatewayServiceScalingMetric

- Kind: enum

| Value | Description |
|---|---|
| `AVERAGE_CPU` |  |
| `AVERAGE_MEMORY` |  |
| `REQUEST_COUNT_PER_TARGET` |  |

### ExpressGatewayServiceStatus

- Kind: structure
- An object that defines the status of Express service creation and information about the status of the service.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `statusCode` | [ExpressGatewayServiceStatusCode](shapes-1.md#expressgatewayservicestatuscode) | no |  | The status of the Express service. |
| `statusReason` | string | no |  | Information about why the Express service is in the current status. |

### ExpressGatewayServiceStatusCode

- Kind: enum

| Value | Description |
|---|---|
| `ACTIVE` |  |
| `DRAINING` |  |
| `INACTIVE` |  |

### FSxWindowsFileServerAuthorizationConfig

- Kind: structure
- The authorization configuration details for Amazon FSx for Windows File Server file system. See [FSxWindowsFileServerVolumeConfiguration](https://docs.aws.amazon.com/AmazonECS/latest/APIReference/API_FSxWindowsFileServerVolumeConfiguration.html) in the Amazon ECS API Reference.<br>For more information and the input format, see [Amazon FSx for Windows File Server Volumes](https://docs.aws.amazon.com/AmazonECS/latest/developerguide/wfsx-volumes.html) in the Amazon Elastic Container Service Developer Guide.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `credentialsParameter` | string | yes |  | The authorization credential option to use. The authorization credential options can be provided using either the Amazon Resource Name (ARN) of an Secrets Manager secret or SSM Parameter Store parameter. The ARN refers to the stored credentials. |
| `domain` | string | yes |  | A fully qualified domain name hosted by an [Directory Service](https://docs.aws.amazon.com/directoryservice/latest/admin-guide/directory_microsoft_ad.html) Managed Microsoft AD (Active Directory) or self-hosted AD on Amazon EC2. |

### FSxWindowsFileServerVolumeConfiguration

- Kind: structure
- This parameter is specified when you're using [Amazon FSx for Windows File Server](https://docs.aws.amazon.com/fsx/latest/WindowsGuide/what-is.html) file system for task storage.<br>For more information and the input format, see [Amazon FSx for Windows File Server volumes](https://docs.aws.amazon.com/AmazonECS/latest/developerguide/wfsx-volumes.html) in the Amazon Elastic Container Service Developer Guide.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `fileSystemId` | string | yes |  | The Amazon FSx for Windows File Server file system ID to use. |
| `rootDirectory` | string | yes |  | The directory within the Amazon FSx for Windows File Server file system to mount as the root directory inside the host. |
| `authorizationConfig` | [FSxWindowsFileServerAuthorizationConfig](shapes-1.md#fsxwindowsfileserverauthorizationconfig) | yes |  | The authorization configuration details for the Amazon FSx for Windows File Server file system. |

### Failure

- Kind: structure
- A failed resource. For a list of common causes, see [API failure reasons](https://docs.aws.amazon.com/AmazonECS/latest/developerguide/api_failures_messages.html) in the Amazon Elastic Container Service Developer Guide.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `arn` | string | no |  | The Amazon Resource Name (ARN) of the failed resource. |
| `reason` | string | no |  | The reason for the failure. |
| `detail` | string | no |  | The details of the failure. |

### FirelensConfiguration

- Kind: structure
- The FireLens configuration for the container. This is used to specify and configure a log router for container logs. For more information, see [Custom log routing](https://docs.aws.amazon.com/AmazonECS/latest/developerguide/using_firelens.html) in the Amazon Elastic Container Service Developer Guide.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `type` | [FirelensConfigurationType](shapes-1.md#firelensconfigurationtype) | yes |  | The log router to use. The valid values are `fluentd` or `fluentbit`. |
| `options` | map<string, string> | no |  | The options to use when configuring the log router. This field is optional and can be used to specify a custom configuration file or to add additional metadata, such as the task, task definition, cluster, and container instance details to the log event. If specified, the syntax to use is `"options":{"enable-ecs-log-metadata":"true\|false","config-file-type:"s3\|file","config-file-value":"arn:aws:s3:::mybucket/fluent.conf\|filepath"}`. For more information, see [Creating a task definition that uses a FireLens configuration](https://docs.aws.amazon.com/AmazonECS/latest/developerguide/using_firelens.html#firelens-taskdef) in the Amazon Elastic Container Service Developer Guide.<br>Note:<br>Tasks hosted on Fargate only support the `file` configuration file type. |

### FirelensConfigurationType

- Kind: enum

| Value | Description |
|---|---|
| `fluentd` |  |
| `fluentbit` |  |

### GatewayAlbDesyncMitigationMode

- Kind: enum
- The desync mitigation mode for a gateway's load balancers, which determines how the load balancers handle requests that might pose a security risk.

| Value | Description |
|---|---|
| `monitor` | The load balancers forward requests that are considered ambiguous but allow them to be monitored. |
| `defensive` | The load balancers allow through most requests but drop those that pose a significant security risk. |
| `strictest` | The load balancers allow through only requests that comply with HTTP/1.1. |

### GatewayAlbProtocol

- Kind: enum
- The protocol for a gateway's load balancer listener.

| Value | Description |
|---|---|
| `HTTP` | The listener uses HTTP. |
| `HTTPS` | The listener uses HTTPS. |

### GatewayClusterAssociationStatus

- Kind: enum
- The status of an association between a gateway and a cluster.

| Value | Description |
|---|---|
| `ACTIVE` | The association is active. |
| `DISASSOCIATING` | The association is being removed and remains in this state until all gateway routes for the cluster are removed. |
| `INACTIVE` |  |

### GatewayClusterAssociationSummary

- Kind: structure
- A summary of an association between a gateway and a cluster.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `gatewayArn` | string | no |  | The Amazon Resource Name (ARN) of the gateway. |
| `clusterArn` | string | no |  | The Amazon Resource Name (ARN) of the cluster. |
| `status` | [GatewayClusterAssociationStatus](shapes-1.md#gatewayclusterassociationstatus) | no |  | The status of the association. |

### GatewayConnectionAlbResources

- Kind: structure
- The Application Load Balancer resources that a gateway created and manages for a connection.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `acmCertificateArn` | string | no |  | The Amazon Resource Name (ARN) of the Amazon Web Services Certificate Manager certificate that is attached to the load balancer listener. |
| `loadBalancerArn` | string | no |  | The Amazon Resource Name (ARN) of the load balancer. |
| `loadBalancerSecurityGroupArns` | list<string> | no |  | The Amazon Resource Names (ARNs) of the security groups that the gateway attaches to the load balancer. |
| `listenerArn` | string | no |  | The Amazon Resource Name (ARN) of the listener on the load balancer. |
| `listenerRuleArn` | string | no |  | The Amazon Resource Name (ARN) of the listener rule that routes production traffic to the service. |
| `testListenerRuleArn` | string | no |  | The Amazon Resource Name (ARN) of the listener rule that routes test traffic to the service during progressive deployments. |
| `targetGroupArn` | string | no |  | The Amazon Resource Name (ARN) of the target group that receives production traffic. |
| `alternateTargetGroupArn` | string | no |  | The Amazon Resource Name (ARN) of the alternate target group that the gateway uses during progressive deployments. |

### GatewayConnectionResources

- Kind: union
- The gateway-managed infrastructure resources for a connection, as a union keyed by gateway type.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `hostSharedAlb` | list<[GatewayConnectionAlbResources](shapes-1.md#gatewayconnectionalbresources)> | no | length ..1 | The Application Load Balancer resources for a host-based, shared ALB gateway. |

### GatewayConnectorDeregistrationDelay

- Kind: structure
- The amount of time to allow in-flight requests to complete before a deregistering target is removed.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `timeoutSeconds` | integer | no | range 0..3600 | The amount of time, in seconds, to wait before a deregistering target is removed. A value of `0` removes the target immediately. The valid range is 0-3600 seconds. The default value is 300 seconds. |

### GatewayConnectorFilters

- Kind: structure
- The filters that determine which gateway ingress paths a connector applies to.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `accessTypes` | list<[AccessType](shapes-1.md#accesstype)> | no | length ..2 | The access types of the gateway ingress paths that the connector applies to.<br>The access type can be one of the following values:<br>- `PUBLIC` - The ingress path is publicly accessible.<br>- `PRIVATE` - The ingress path is only accessible privately. |

### GatewayConnectorHealthCheck

- Kind: structure
- The health check configuration that a gateway uses to evaluate the targets associated with a gateway connector.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `healthCheckProtocol` | [GatewayConnectorHealthCheckProtocol](shapes-1.md#gatewayconnectorhealthcheckprotocol) | no |  | The protocol that the gateway uses to perform health checks.<br>Valid values:<br>- `HTTP` - Health checks are performed over HTTP.<br>- `HTTPS` - Health checks are performed over HTTPS. |
| `healthCheckPort` | integer | no |  | The port that the gateway uses to perform health checks on the targets. |
| `healthCheckPath` | string | no |  | The destination path for health check requests. |
| `healthCheckTimeoutSeconds` | integer | no |  | The amount of time, in seconds, during which no response from a target means a failed health check. |
| `healthCheckIntervalSeconds` | integer | no |  | The approximate amount of time, in seconds, between health checks of an individual target. |
| `healthyThresholdCount` | integer | no |  | The number of consecutive successful health checks that a target must pass before the gateway considers it healthy. |
| `unhealthyThresholdCount` | integer | no |  | The number of consecutive failed health checks that a target must fail before the gateway considers it unhealthy. |
| `matcher` | [GatewayConnectorHealthCheckMatcher](shapes-1.md#gatewayconnectorhealthcheckmatcher) | no |  | The HTTP or gRPC codes that indicate a successful health check response from a target. |

### GatewayConnectorHealthCheckMatcher

- Kind: structure
- The codes that indicate a successful health check response from a target.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `httpCode` | string | no |  | The HTTP codes that indicate a successful response from a target. |
| `grpcCode` | string | no |  | The gRPC codes that indicate a successful response from a target. |

### GatewayConnectorHealthCheckProtocol

- Kind: enum
- The protocol that a gateway uses to perform health checks on connector targets.

| Value | Description |
|---|---|
| `HTTP` | The gateway performs health checks over HTTP. |
| `HTTPS` | The gateway performs health checks over HTTPS. |

## Notes

- Source: https://github.com/aws/api-models-aws/blob/b62fee37db08daa9e8155b8217b59c755bf40ea0/models/ecs/service/2014-11-13/ecs-2014-11-13.json (api-models-aws commit `b62fee37db08daa9e8155b8217b59c755bf40ea0`, 2026-12-22).

## Related

- [README](README.md)
