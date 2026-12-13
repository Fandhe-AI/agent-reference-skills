---
source: https://github.com/aws/api-models-aws/blob/5f67801665323ce243c208079783ed895324e99a/models/ecs/service/2014-11-13/ecs-2014-11-13.json
---

# Amazon EC2 Container Service data types (ecs) (part 3/4)

## Signature / Usage

Structures, unions, enums and errors referenced by the operations of `ecs`.

Snippet taken from https://github.com/aws/api-models-aws/blob/5f67801665323ce243c208079783ed895324e99a/models/ecs/service/2014-11-13/ecs-2014-11-13.json#L23128-L23138 (shape `ServiceField`, lines 23128-23138 of the model file, verbatim):

```json
    "com.amazonaws.ecs#ServiceField": {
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

### Attribute

- Kind: structure
- An attribute is a name-value pair that's associated with an Amazon ECS object. Use attributes to extend the Amazon ECS data model by adding custom metadata to your resources. For more information, see [Attributes](https://docs.aws.amazon.com/AmazonECS/latest/developerguide/task-placement-constraints.html#attributes) in the Amazon Elastic Container Service Developer Guide.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `name` | string | yes |  | The name of the attribute. The `name` must contain between 1 and 128 characters. The name may contain letters (uppercase and lowercase), numbers, hyphens (-), underscores (\_), forward slashes (/), back slashes (\), or periods (.). |
| `value` | string | no |  | The value of the attribute. The `value` must contain between 1 and 128 characters. It can contain letters (uppercase and lowercase), numbers, hyphens (-), underscores (\_), periods (.), at signs (@), forward slashes (/), back slashes (\), colons (:), or spaces. The value can't start or end with a space. |
| `targetType` | [TargetType](shapes-3.md#targettype) | no |  | The type of the target to attach the attribute with. This parameter is required if you use the short form ID for a resource instead of the full ARN. |
| `targetId` | string | no |  | The ID of the target. You can specify the short form ID for a resource or the full Amazon Resource Name (ARN). |

### CapacityProvider

- Kind: structure
- The details for a capacity provider.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `capacityProviderArn` | string | no |  | The Amazon Resource Name (ARN) that identifies the capacity provider. |
| `name` | string | no |  | The name of the capacity provider. |
| `cluster` | string | no |  | The cluster that this capacity provider is associated with. Managed instances capacity providers are cluster-scoped, meaning they can only be used within their associated cluster.<br>This is required for Managed instances. |
| `status` | [CapacityProviderStatus](shapes-1.md#capacityproviderstatus) | no |  | The current status of the capacity provider. Only capacity providers in an `ACTIVE` state can be used in a cluster. When a capacity provider is successfully deleted, it has an `INACTIVE` status. |
| `autoScalingGroupProvider` | [AutoScalingGroupProvider](shapes-2.md#autoscalinggroupprovider) | no |  | The Auto Scaling group settings for the capacity provider. |
| `managedInstancesProvider` | [ManagedInstancesProvider](shapes-3.md#managedinstancesprovider) | no |  | The configuration for the Amazon ECS Managed Instances provider. This includes the infrastructure role, the launch template configuration, and tag propagation settings. |
| `updateStatus` | [CapacityProviderUpdateStatus](shapes-1.md#capacityproviderupdatestatus) | no |  | The update status of the capacity provider. The following are the possible states that is returned.<br>DELETE_IN_PROGRESS<br>The capacity provider is in the process of being deleted.<br>DELETE_COMPLETE<br>The capacity provider was successfully deleted and has an `INACTIVE` status.<br>DELETE_FAILED<br>The capacity provider can't be deleted. The update status reason provides further details about why the delete failed. |
| `updateStatusReason` | string | no |  | The update status reason. This provides further details about the update status for the capacity provider. |
| `tags` | list<[Tag](shapes-3.md#tag)> | no | length 0..50 | The metadata that you apply to the capacity provider to help you categorize and organize it. Each tag consists of a key and an optional value. You define both.<br>The following basic restrictions apply to tags:<br>- Maximum number of tags per resource - 50<br>- For each resource, each tag key must be unique, and each tag key can have only one value.<br>- Maximum key length - 128 Unicode characters in UTF-8<br>- Maximum value length - 256 Unicode characters in UTF-8<br>- If your tagging schema is used across multiple services and resources, remember that other services may have restrictions on allowed characters. Generally allowed characters are: letters, numbers, and spaces representable in UTF-8, and the following characters: + - = . \_ : / @.<br>- Tag keys and values are case-sensitive.<br>- Do not use `aws:`, `AWS:`, or any upper or lowercase combination of such as a prefix for either keys or values as it is reserved for Amazon Web Services use. You cannot edit or delete tag keys or values with this prefix. Tags with this prefix do not count against your tags per resource limit. |
| `type` | [CapacityProviderType](shapes-1.md#capacityprovidertype) | no |  | The type of capacity provider. For Amazon ECS Managed Instances, this value is `MANAGED_INSTANCES`, indicating that Amazon ECS manages the underlying Amazon EC2 instances on your behalf. |

### Cluster

- Kind: structure
- A regional grouping of one or more container instances where you can run task requests. Each account receives a default cluster the first time you use the Amazon ECS service, but you may also create other clusters. Clusters may contain more than one instance type simultaneously.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `clusterArn` | string | no |  | The Amazon Resource Name (ARN) that identifies the cluster. For more information about the ARN format, see [Amazon Resource Name (ARN)](https://docs.aws.amazon.com/AmazonECS/latest/developerguide/ecs-account-settings.html#ecs-resource-ids) in the Amazon ECS Developer Guide. |
| `clusterName` | string | no |  | A user-generated string that you use to identify your cluster. |
| `configuration` | [ClusterConfiguration](shapes-2.md#clusterconfiguration) | no |  | The execute command and managed storage configuration for the cluster. |
| `status` | string | no |  | The status of the cluster. The following are the possible states that are returned.<br>ACTIVE<br>The cluster is ready to accept tasks and if applicable you can register container instances with the cluster.<br>PROVISIONING<br>The cluster has capacity providers that are associated with it and the resources needed for the capacity provider are being created.<br>DEPROVISIONING<br>The cluster has capacity providers that are associated with it and the resources needed for the capacity provider are being deleted.<br>FAILED<br>The cluster has capacity providers that are associated with it and the resources needed for the capacity provider have failed to create.<br>INACTIVE<br>The cluster has been deleted. Clusters with an `INACTIVE` status may remain discoverable in your account for a period of time. However, this behavior is subject to change in the future. We don't recommend that you rely on `INACTIVE` clusters persisting. |
| `registeredContainerInstancesCount` | integer | no | model default `0` | The number of container instances registered into the cluster. This includes container instances in both `ACTIVE` and `DRAINING` status. |
| `runningTasksCount` | integer | no | model default `0` | The number of tasks in the cluster that are in the `RUNNING` state. |
| `pendingTasksCount` | integer | no | model default `0` | The number of tasks in the cluster that are in the `PENDING` state. |
| `activeServicesCount` | integer | no | model default `0` | The number of services that are running on the cluster in an `ACTIVE` state. You can view these services with [ListServices](https://docs.aws.amazon.com/AmazonECS/latest/APIReference/API_ListServices.html). |
| `statistics` | list<[KeyValuePair](shapes-2.md#keyvaluepair)> | no |  | Additional information about your clusters that are separated by launch type. They include the following:<br>- runningEC2TasksCount<br>- RunningFargateTasksCount<br>- pendingEC2TasksCount<br>- pendingFargateTasksCount<br>- activeEC2ServiceCount<br>- activeFargateServiceCount<br>- drainingEC2ServiceCount<br>- drainingFargateServiceCount |
| `tags` | list<[Tag](shapes-3.md#tag)> | no | length 0..50 | The metadata that you apply to the cluster to help you categorize and organize them. Each tag consists of a key and an optional value. You define both.<br>The following basic restrictions apply to tags:<br>- Maximum number of tags per resource - 50<br>- For each resource, each tag key must be unique, and each tag key can have only one value.<br>- Maximum key length - 128 Unicode characters in UTF-8<br>- Maximum value length - 256 Unicode characters in UTF-8<br>- If your tagging schema is used across multiple services and resources, remember that other services may have restrictions on allowed characters. Generally allowed characters are: letters, numbers, and spaces representable in UTF-8, and the following characters: + - = . \_ : / @.<br>- Tag keys and values are case-sensitive.<br>- Do not use `aws:`, `AWS:`, or any upper or lowercase combination of such as a prefix for either keys or values as it is reserved for Amazon Web Services use. You cannot edit or delete tag keys or values with this prefix. Tags with this prefix do not count against your tags per resource limit. |
| `settings` | list<[ClusterSetting](shapes-1.md#clustersetting)> | no |  | The settings for the cluster. This parameter indicates whether CloudWatch Container Insights is on or off for a cluster. |
| `capacityProviders` | list<string> | no |  | The capacity providers associated with the cluster. |
| `defaultCapacityProviderStrategy` | list<[CapacityProviderStrategyItem](shapes-1.md#capacityproviderstrategyitem)> | no |  | The default capacity provider strategy for the cluster. When services or tasks are run in the cluster with no launch type or capacity provider strategy specified, the default capacity provider strategy is used. |
| `attachments` | list<[Attachment](shapes-2.md#attachment)> | no |  | The resources attached to a cluster. When using a capacity provider with a cluster, the capacity provider and associated resources are returned as cluster attachments. |
| `attachmentsStatus` | string | no |  | The status of the capacity providers associated with the cluster. The following are the states that are returned.<br>UPDATE_IN_PROGRESS<br>The available capacity providers for the cluster are updating.<br>UPDATE_COMPLETE<br>The capacity providers have successfully updated.<br>UPDATE_FAILED<br>The capacity provider updates failed. |
| `serviceConnectDefaults` | [ClusterServiceConnectDefaults](shapes-1.md#clusterserviceconnectdefaults) | no |  | Use this parameter to set a default Service Connect namespace. After you set a default Service Connect namespace, any new services with Service Connect turned on that are created in the cluster are added as client services in the namespace. This setting only applies to new services that set the `enabled` parameter to `true` in the `ServiceConnectConfiguration`. You can set the namespace of each service individually in the `ServiceConnectConfiguration` to override this default parameter.<br>Tasks that run in a namespace can use short names to connect to services in the namespace. Tasks can connect to services across all of the clusters in the namespace. Tasks connect through a managed proxy container that collects logs and metrics for increased visibility. Only the tasks that Amazon ECS services create are supported with Service Connect. For more information, see [Service Connect](https://docs.aws.amazon.com/AmazonECS/latest/developerguide/service-connect.html) in the Amazon Elastic Container Service Developer Guide. |

### Container

- Kind: structure
- A Docker container that's part of a task.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `containerArn` | string | no |  | The Amazon Resource Name (ARN) of the container. |
| `taskArn` | string | no |  | The ARN of the task. |
| `name` | string | no |  | The name of the container. |
| `image` | string | no |  | The image used for the container. |
| `imageDigest` | string | no |  | The container image manifest digest. |
| `runtimeId` | string | no |  | The ID of the Docker container. |
| `lastStatus` | string | no |  | The last known status of the container. |
| `exitCode` | integer | no |  | The exit code returned from the container. |
| `reason` | string | no |  | A short (1024 max characters) human-readable string to provide additional details about a running or stopped container. |
| `networkBindings` | list<[NetworkBinding](shapes-3.md#networkbinding)> | no |  | The network bindings associated with the container. |
| `networkInterfaces` | list<[NetworkInterface](shapes-2.md#networkinterface)> | no |  | The network interfaces associated with the container. |
| `healthStatus` | [HealthStatus](shapes-2.md#healthstatus) | no |  | The health status of the container. If health checks aren't configured for this container in its task definition, then it reports the health status as `UNKNOWN`. |
| `managedAgents` | list<[ManagedAgent](shapes-2.md#managedagent)> | no |  | The details of any Amazon ECS managed agents associated with the container. |
| `cpu` | string | no |  | The number of CPU units set for the container. The value is `0` if no value was specified in the container definition when the task definition was registered. |
| `memory` | string | no |  | The hard limit (in MiB) of memory set for the container. |
| `memoryReservation` | string | no |  | The soft limit (in MiB) of memory set for the container. |
| `gpuIds` | list<string> | no |  | The IDs of each GPU assigned to the container. |
| `neuronDeviceIds` | list<string> | no |  | The IDs of each Neuron device assigned to the container. |
| `gpuSharingStrategy` | [SharingStrategy](shapes-3.md#sharingstrategy) | no |  | The GPU sharing strategy that the task definition specifies for the container. This field is present only for containers whose resource requirements include `sharingStrategy`. |

### ContainerOverride

- Kind: structure
- The overrides that are sent to a container. An empty container override can be passed in. An example of an empty container override is `{"containerOverrides": [ ] }`. If a non-empty container override is specified, the `name` parameter must be included.<br>You can use Secrets Manager or Amazon Web Services Systems Manager Parameter Store to store the sensitive data. For more information, see [Retrieve secrets through environment variables](https://docs.aws.amazon.com/AmazonECS/latest/developerguide/secrets-envvar.html) in the Amazon ECS Developer Guide.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `name` | string | no |  | The name of the container that receives the override. This parameter is required if any override is specified. |
| `command` | list<string> | no |  | The command to send to the container that overrides the default command from the Docker image or the task definition. You must also specify a container name. |
| `environment` | list<[KeyValuePair](shapes-2.md#keyvaluepair)> | no | sensitive | The environment variables to send to the container. You can add new environment variables, which are added to the container at launch, or you can override the existing environment variables from the Docker image or the task definition. You must also specify a container name. |
| `environmentFiles` | list<[EnvironmentFile](shapes-1.md#environmentfile)> | no |  | A list of files containing the environment variables to pass to a container, instead of the value from the container definition. |
| `cpu` | integer | no |  | The number of `cpu` units reserved for the container, instead of the default value from the task definition. You must also specify a container name. |
| `memory` | integer | no |  | The hard limit (in MiB) of memory to present to the container, instead of the default value from the task definition. If your container attempts to exceed the memory specified here, the container is killed. You must also specify a container name. |
| `memoryReservation` | integer | no |  | The soft limit (in MiB) of memory to reserve for the container, instead of the default value from the task definition. You must also specify a container name. |
| `resourceRequirements` | list<[ResourceRequirement](shapes-3.md#resourcerequirement)> | no |  | The type and amount of a resource to assign to a container, instead of the default value from the task definition. The supported resources are GPUs and Neuron devices. |

### ContainerStateChange

- Kind: structure
- An object that represents a change in state for a container.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `containerName` | string | no |  | The name of the container. |
| `imageDigest` | string | no |  | The container image SHA 256 digest. |
| `runtimeId` | string | no |  | The ID of the Docker container. |
| `exitCode` | integer | no |  | The exit code for the container, if the state change is a result of the container exiting. |
| `networkBindings` | list<[NetworkBinding](shapes-3.md#networkbinding)> | no |  | Any network bindings that are associated with the container. |
| `reason` | string | no |  | The reason for the state change. |
| `status` | string | no |  | The status of the container. |

### CreateManagedInstancesProviderConfiguration

- Kind: structure
- The configuration for creating a Amazon ECS Managed Instances provider. This specifies how Amazon ECS should manage Amazon EC2 instances, including the infrastructure role, instance launch template, and whether to propagate tags from the capacity provider to the instances.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `infrastructureRoleArn` | string | yes |  | The Amazon Resource Name (ARN) of the infrastructure role that Amazon ECS uses to manage instances on your behalf. This role must have permissions to launch, terminate, and manage Amazon EC2 instances, as well as access to other Amazon Web Services services required for Amazon ECS Managed Instances functionality.<br>For more information, see [Amazon ECS infrastructure IAM role](https://docs.aws.amazon.com/AmazonECS/latest/developerguide/infrastructure_IAM_role.html) in the Amazon ECS Developer Guide. |
| `instanceLaunchTemplate` | [InstanceLaunchTemplate](shapes-3.md#instancelaunchtemplate) | yes |  | The launch template configuration that specifies how Amazon ECS should launch Amazon EC2 instances. This includes the instance profile, network configuration, storage settings, and instance requirements for attribute-based instance type selection.<br>For more information, see [Store instance launch parameters in Amazon EC2 launch templates](https://docs.aws.amazon.com/AWSEC2/latest/UserGuide/ec2-launch-templates.html) in the Amazon EC2 User Guide. |
| `propagateTags` | [PropagateMITags](shapes-2.md#propagatemitags) | no |  | Specifies whether to propagate tags from the capacity provider to the Amazon ECS Managed Instances. When enabled, tags applied to the capacity provider are automatically applied to all instances launched by this provider. |
| `infrastructureOptimization` | [InfrastructureOptimization](shapes-2.md#infrastructureoptimization) | no |  | Defines how Amazon ECS Managed Instances optimizes the infrastastructure in your capacity provider. Provides control over the delay between when EC2 instances become idle or underutilized and when Amazon ECS optimizes them. |
| `autoRepairConfiguration` | [AutoRepairConfiguration](shapes-1.md#autorepairconfiguration) | no |  | The auto repair configuration for the Amazon ECS Managed Instances capacity provider. Use this to enable or disable automatic replacement of container instances that are detected as unhealthy. |

### DaemonContainerDefinition

- Kind: structure
- A container definition for a daemon task. Daemon container definitions describe the containers that run as part of a daemon task on container instances managed by capacity providers.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `name` | string | no |  | The name of the container. Up to 255 letters (uppercase and lowercase), numbers, underscores, and hyphens are allowed. |
| `image` | string | yes |  | The image used to start the container. This string is passed directly to the Docker daemon. Images in the Docker Hub registry are available by default. Other repositories are specified with either `repository-url/image:tag` or `repository-url/image@digest`. |
| `memory` | integer | no |  | The amount (in MiB) of memory to present to the container. If the container attempts to exceed the memory specified here, the container is killed. |
| `memoryReservation` | integer | no |  | The soft limit (in MiB) of memory to reserve for the container. |
| `repositoryCredentials` | [RepositoryCredentials](shapes-2.md#repositorycredentials) | no | sensitive | The private repository authentication credentials to use. |
| `healthCheck` | [HealthCheck](shapes-2.md#healthcheck) | no |  | The container health check command and associated configuration parameters for the container. |
| `cpu` | integer | no | model default `0` | The number of `cpu` units reserved for the container. |
| `essential` | boolean | no |  | If the `essential` parameter of a container is marked as `true`, and that container fails or stops for any reason, all other containers that are part of the task are stopped. |
| `entryPoint` | list<string> | no |  | The entry point that's passed to the container. |
| `command` | list<string> | no |  | The command that's passed to the container. |
| `workingDirectory` | string | no |  | The working directory to run commands inside the container in. |
| `environmentFiles` | list<[EnvironmentFile](shapes-1.md#environmentfile)> | no |  | A list of files containing the environment variables to pass to a container. |
| `environment` | list<[KeyValuePair](shapes-2.md#keyvaluepair)> | no | sensitive | The environment variables to pass to a container. |
| `secrets` | list<[Secret](shapes-2.md#secret)> | no |  | The secrets to pass to the container. |
| `readonlyRootFilesystem` | boolean | no |  | When this parameter is true, the container is given read-only access to its root file system. |
| `mountPoints` | list<[MountPoint](shapes-2.md#mountpoint)> | no |  | The mount points for data volumes in your container. |
| `logConfiguration` | [LogConfiguration](shapes-3.md#logconfiguration) | no |  | The log configuration specification for the container. |
| `firelensConfiguration` | [FirelensConfiguration](shapes-1.md#firelensconfiguration) | no |  | The FireLens configuration for the container. This is used to specify and configure a log router for container logs. |
| `privileged` | boolean | no |  | When this parameter is true, the container is given elevated privileges on the host container instance (similar to the `root` user). |
| `user` | string | no |  | The user to use inside the container. |
| `ulimits` | list<[Ulimit](shapes-3.md#ulimit)> | no |  | A list of `ulimits` to set in the container. |
| `linuxParameters` | [DaemonLinuxParameters](shapes-3.md#daemonlinuxparameters) | no |  | Linux-specific modifications that are applied to the container configuration, such as Linux kernel capabilities. |
| `dependsOn` | list<[ContainerDependency](shapes-1.md#containerdependency)> | no |  | The dependencies defined for container startup and shutdown. A container can contain multiple dependencies on other containers in a task definition. |
| `startTimeout` | integer | no |  | Time duration (in seconds) to wait before giving up on resolving dependencies for a container. |
| `stopTimeout` | integer | no |  | Time duration (in seconds) to wait before the container is forcefully killed if it doesn't exit normally on its own. |
| `systemControls` | list<[SystemControl](shapes-3.md#systemcontrol)> | no |  | A list of namespaced kernel parameters to set in the container. |
| `interactive` | boolean | no |  | When this parameter is `true`, you can deploy containerized applications that require `stdin` or a `tty` to be allocated. |
| `pseudoTerminal` | boolean | no |  | When this parameter is `true`, a TTY is allocated. |
| `restartPolicy` | [ContainerRestartPolicy](shapes-1.md#containerrestartpolicy) | no |  | The restart policy for the container. When you set up a restart policy, Amazon ECS can restart the container without needing to replace the task. |

### DaemonLinuxParameters

- Kind: structure
- The Linux-specific options that are applied to the daemon container, such as Linux kernel capabilities.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `capabilities` | [KernelCapabilities](shapes-2.md#kernelcapabilities) | no |  | The Linux capabilities for the container that are added to or dropped from the default configuration provided by Docker. |
| `devices` | list<[Device](shapes-1.md#device)> | no |  | Any host devices to expose to the container. |
| `initProcessEnabled` | boolean | no |  | Run an `init` process inside the container that forwards signals and reaps processes. |
| `tmpfs` | list<[Tmpfs](shapes-3.md#tmpfs)> | no |  | The container path, mount options, and size (in MiB) of the tmpfs mount. |

### DaemonTaskDefinition

- Kind: structure
- The details of a daemon task definition. A daemon task definition is a template that describes the containers that form a daemon. Daemons deploy cross-cutting software agents independently across your Amazon ECS infrastructure.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `daemonTaskDefinitionArn` | string | no |  | The full Amazon Resource Name (ARN) of the daemon task definition. |
| `family` | string | no |  | The name of a family that this daemon task definition is registered to. |
| `revision` | integer | no | model default `0` | The revision of the daemon task in a particular family. The revision is a version number of a daemon task definition in a family. When you register a daemon task definition for the first time, the revision is `1`. Each time that you register a new revision of a daemon task definition in the same family, the revision value always increases by one. |
| `taskRoleArn` | string | no |  | The short name or full Amazon Resource Name (ARN) of the IAM role that grants containers in the daemon task permission to call Amazon Web Services APIs on your behalf. |
| `executionRoleArn` | string | no |  | The Amazon Resource Name (ARN) of the task execution role that grants the Amazon ECS container agent permission to make Amazon Web Services API calls on your behalf. |
| `containerDefinitions` | list<[DaemonContainerDefinition](shapes-3.md#daemoncontainerdefinition)> | no |  | A list of container definitions in JSON format that describe the containers that make up the daemon task. |
| `volumes` | list<[DaemonVolume](shapes-2.md#daemonvolume)> | no |  | The list of data volume definitions for the daemon task. |
| `cpu` | string | no |  | The number of CPU units used by the daemon task. |
| `memory` | string | no |  | The amount of memory (in MiB) used by the daemon task. |
| `status` | [DaemonTaskDefinitionStatus](shapes-1.md#daemontaskdefinitionstatus) | no |  | The status of the daemon task definition. The valid values are `ACTIVE`, `DELETE_IN_PROGRESS`, and `DELETED`. |
| `registeredAt` | timestamp | no |  | The Unix timestamp for the time when the daemon task definition was registered. |
| `deleteRequestedAt` | timestamp | no |  | The Unix timestamp for the time when the daemon task definition delete was requested. |
| `registeredBy` | string | no |  | The principal that registered the daemon task definition. |
| `pidMode` | [DaemonPidMode](shapes-1.md#daemonpidmode) | no |  | The PID namespace mode for the daemon. The valid values are `none` and `shared`. The default is `none`.<br>If `none` is specified or no value is provided, the daemon runs with its own PID namespace, isolated from other tasks. If `shared` is specified, the daemon joins the host PID namespace, making it accessible to non-daemon tasks that use `pidMode: "host"` or other daemons that use `pidMode: "shared"`. |
| `ipcMode` | [DaemonIpcMode](shapes-1.md#daemonipcmode) | no |  | The IPC namespace mode for the daemon. The valid values are `none` and `shared`. The default is `none`.<br>If `none` is specified or no value is provided, the daemon runs with its own IPC namespace, isolated from other tasks. If `shared` is specified, the daemon joins the host IPC namespace, making it accessible to non-daemon tasks that use `ipcMode: "host"` or other daemons that use `ipcMode: "shared"`. |

### DeploymentCircuitBreaker

- Kind: structure
- Note:<br>The deployment circuit breaker can only be used for services using the rolling update (`ECS`) deployment type.<br>The deployment circuit breaker determines whether a service deployment will fail if the service can't reach a steady state. If it is turned on, a service deployment will transition to a failed state and stop launching new tasks. You can also configure Amazon ECS to roll back your service to the last completed deployment after a failure. For more information, see [Rolling update](https://docs.aws.amazon.com/AmazonECS/latest/developerguide/deployment-type-ecs.html) in the Amazon Elastic Container Service Developer Guide.<br>For more information about API failure reasons, see [API failure reasons](https://docs.aws.amazon.com/AmazonECS/latest/developerguide/api_failures_messages.html) in the Amazon Elastic Container Service Developer Guide.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `enable` | boolean | yes | model default `false` | Determines whether to use the deployment circuit breaker logic for the service. |
| `rollback` | boolean | yes | model default `false` | Determines whether to configure Amazon ECS to roll back the service if a service deployment fails. If rollback is on, when a service deployment fails, the service is rolled back to the last deployment that completed successfully. |
| `resetOnHealthyTask` | boolean | no |  | Specifies whether the deployment circuit breaker resets its failure count when a task reaches a healthy state. When set to `true`, a task that reaches a healthy state resets the failure count to `0`. When set to `false`, Amazon ECS does not reset the failure count. The default is `true`. |
| `thresholdConfiguration` | [ThresholdConfiguration](shapes-3.md#thresholdconfiguration) | no |  | The threshold configuration that controls when the deployment circuit breaker triggers. The `type` and `value` together determine how many task failures are tolerated before the circuit breaker activates. |

### DeploymentConfiguration

- Kind: structure
- Optional deployment parameters that control how many tasks run during a deployment and the ordering of stopping and starting tasks.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `deploymentCircuitBreaker` | [DeploymentCircuitBreaker](shapes-3.md#deploymentcircuitbreaker) | no |  | Note:<br>The deployment circuit breaker can only be used for services using the rolling update (`ECS`) deployment type.<br>The deployment circuit breaker determines whether a service deployment will fail if the service can't reach a steady state. If you use the deployment circuit breaker, a service deployment will transition to a failed state and stop launching new tasks. If you use the rollback option, when a service deployment fails, the service is rolled back to the last deployment that completed successfully. For more information, see [Rolling update](https://docs.aws.amazon.com/AmazonECS/latest/developerguide/deployment-type-ecs.html) in the Amazon Elastic Container Service Developer Guide |
| `maximumPercent` | integer | no |  | If a service is using the rolling update (`ECS`) deployment type, the `maximumPercent` parameter represents an upper limit on the number of your service's tasks that are allowed in the `RUNNING` or `PENDING` state during a deployment, as a percentage of the `desiredCount` (rounded down to the nearest integer). This parameter enables you to define the deployment batch size. For example, if your service is using the `REPLICA` service scheduler and has a `desiredCount` of four tasks and a `maximumPercent` value of 200%, the scheduler may start four new tasks before stopping the four older tasks (provided that the cluster resources required to do this are available). The default `maximumPercent` value for a service using the `REPLICA` service scheduler is 200%.<br>The Amazon ECS scheduler uses this parameter to replace unhealthy tasks by starting replacement tasks first and then stopping the unhealthy tasks, as long as cluster resources for starting replacement tasks are available. For more information about how the scheduler replaces unhealthy tasks, see [Amazon ECS services](https://docs.aws.amazon.com/AmazonECS/latest/developerguide/ecs_services.html).<br>If a service is using either the blue/green (`CODE_DEPLOY`) or `EXTERNAL` deployment types, and tasks in the service use the EC2 launch type, the maximum percent value is set to the default value. The maximum percent value is used to define the upper limit on the number of the tasks in the service that remain in the `RUNNING` state while the container instances are in the `DRAINING` state.<br>Note:<br>You can't specify a custom `maximumPercent` value for a service that uses either the blue/green (`CODE_DEPLOY`) or `EXTERNAL` deployment types and has tasks that use the EC2 launch type.<br>If the service uses either the blue/green (`CODE_DEPLOY`) or `EXTERNAL` deployment types, and the tasks in the service use the Fargate launch type, the maximum percent value is not used. The value is still returned when describing your service. |
| `minimumHealthyPercent` | integer | no |  | If a service is using the rolling update (`ECS`) deployment type, the `minimumHealthyPercent` represents a lower limit on the number of your service's tasks that must remain in the `RUNNING` state during a deployment, as a percentage of the `desiredCount` (rounded up to the nearest integer). This parameter enables you to deploy without using additional cluster capacity. For example, if your service has a `desiredCount` of four tasks and a `minimumHealthyPercent` of 50%, the service scheduler may stop two existing tasks to free up cluster capacity before starting two new tasks.<br>If any tasks are unhealthy and if `maximumPercent` doesn't allow the Amazon ECS scheduler to start replacement tasks, the scheduler stops the unhealthy tasks one-by-one — using the `minimumHealthyPercent` as a constraint — to clear up capacity to launch replacement tasks. For more information about how the scheduler replaces unhealthy tasks, see [Amazon ECS services](https://docs.aws.amazon.com/AmazonECS/latest/developerguide/ecs_services.html).<br>For services that do not use a load balancer, the following should be noted:<br>- A service is considered healthy if all essential containers within the tasks in the service pass their health checks.<br>- If a task has no essential containers with a health check defined, the service scheduler will wait for 40 seconds after a task reaches a `RUNNING` state before the task is counted towards the minimum healthy percent total.<br>- If a task has one or more essential containers with a health check defined, the service scheduler will wait for the task to reach a healthy status before counting it towards the minimum healthy percent total. A task is considered healthy when all essential containers within the task have passed their health checks. The amount of time the service scheduler can wait for is determined by the container health check settings.<br>For services that do use a load balancer, the following should be noted:<br>- If a task has no essential containers with a health check defined, the service scheduler will wait for the load balancer target group health check to return a healthy status before counting the task towards the minimum healthy percent total.<br>- If a task has an essential container with a health check defined, the service scheduler will wait for both the task to reach a healthy status and the load balancer target group health check to return a healthy status before counting the task towards the minimum healthy percent total.<br>The default value for a replica service for `minimumHealthyPercent` is 100%. The default `minimumHealthyPercent` value for a service using the `DAEMON` service schedule is 0% for the CLI, the Amazon Web Services SDKs, and the APIs and 50% for the Amazon Web Services Management Console.<br>The minimum number of healthy tasks during a deployment is the `desiredCount` multiplied by the `minimumHealthyPercent`/100, rounded up to the nearest integer value.<br>If a service is using either the blue/green (`CODE_DEPLOY`) or `EXTERNAL` deployment types and is running tasks that use the EC2 launch type, the minimum healthy percent value is set to the default value. The minimum healthy percent value is used to define the lower limit on the number of the tasks in the service that remain in the `RUNNING` state while the container instances are in the `DRAINING` state.<br>Note:<br>You can't specify a custom `minimumHealthyPercent` value for a service that uses either the blue/green (`CODE_DEPLOY`) or `EXTERNAL` deployment types and has tasks that use the EC2 launch type.<br>If a service is using either the blue/green (`CODE_DEPLOY`) or `EXTERNAL` deployment types and is running tasks that use the Fargate launch type, the minimum healthy percent value is not used, although it is returned when describing your service. |
| `alarms` | [DeploymentAlarms](shapes-1.md#deploymentalarms) | no |  | Information about the CloudWatch alarms. |
| `strategy` | [DeploymentStrategy](shapes-1.md#deploymentstrategy) | no |  | The deployment strategy for the service. Choose from these valid values:<br>- `ROLLING` - When you create a service which uses the rolling update (`ROLLING`) deployment strategy, the Amazon ECS service scheduler replaces the currently running tasks with new tasks. The number of tasks that Amazon ECS adds or removes from the service during a rolling update is controlled by the service deployment configuration.<br>- `BLUE_GREEN` - A blue/green deployment strategy (`BLUE_GREEN`) is a release methodology that reduces downtime and risk by running two identical production environments called blue and green. With Amazon ECS blue/green deployments, you can validate new service revisions before directing production traffic to them. This approach provides a safer way to deploy changes with the ability to quickly roll back if needed.<br>- `LINEAR` - A linear deployment strategy (`LINEAR`) gradually shifts traffic from the current production environment to a new environment in equal percentages over time. With Amazon ECS linear deployments, you can control the pace of traffic shifting and validate new service revisions with increasing amounts of production traffic.<br>- `CANARY` - A canary deployment strategy (`CANARY`) shifts a small percentage of traffic to the new service revision first, then shifts the remaining traffic all at once after a specified time period. This allows you to test the new version with a subset of users before full deployment. |
| `bakeTimeInMinutes` | integer | no |  | The time period when both blue and green service revisions are running simultaneously after the production traffic has shifted.<br>You must provide this parameter when you use the `BLUE_GREEN` deployment strategy. |
| `lifecycleHooks` | list<[DeploymentLifecycleHook](shapes-1.md#deploymentlifecyclehook)> | no |  | An array of deployment lifecycle hook objects to run custom logic or pause the deployment at specific stages of the deployment lifecycle. |
| `linearConfiguration` | [LinearConfiguration](shapes-2.md#linearconfiguration) | no |  | Configuration for linear deployment strategy. Only valid when the deployment strategy is `LINEAR`. This configuration enables progressive traffic shifting in equal percentage increments with configurable bake times between each step. |
| `canaryConfiguration` | [CanaryConfiguration](shapes-1.md#canaryconfiguration) | no |  | Configuration for canary deployment strategy. Only valid when the deployment strategy is `CANARY`. This configuration enables shifting a fixed percentage of traffic for testing, followed by shifting the remaining traffic after a bake period. |
| `earlySuccessCriteria` | [DeploymentEarlySuccessCriteria](shapes-3.md#deploymentearlysuccesscriteria) | no |  | The early success criteria configuration for a rolling deployment. With early success criteria, you can configure an Amazon ECS deployment to complete faster. Amazon ECS declares a deployment successful once a target percentage of tasks are healthy, instead of waiting for the service to fully stabilize. |

### DeploymentEarlySuccessCriteria

- Kind: structure
- Note:<br>You can use early success criteria only with rolling deployment strategy.<br>The configuration that determines when a rolling update deployment is considered successful. Early success criteria defines the percentage of tasks that must be healthy before a deployment completes. It also controls whether Amazon ECS must remove the previous tasks before a deployment completes.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `enable` | boolean | yes | model default `false` | Specifies whether to use the early success criteria for the service deployment. When set to `false`, the deployment uses the default behavior, where Amazon ECS considers the deployment successful when the target service revision fully stabilizes and the previous tasks are removed. The default value is `false`.<br>When set to `true`, Amazon ECS monitors the deployment to meet early success criteria. You must also specify `healthyPercent` and `sourceServiceRevisionCleanup`. |
| `healthyPercent` | integer | no | range 0..100 | The percentage of healthy tasks that the target service revision must reach before Amazon ECS considers the deployment successful. This percentage is relative to the service's `desiredCount` and must be an integer between `0` and `100`. This value must be greater than or equal to the `minimumHealthyPercent` value.<br>After this percentage of tasks is healthy and the bake time elapses, Amazon ECS completes the deployment. Amazon ECS continues to scale the target service revision to 100 percent in the background. |
| `sourceServiceRevisionCleanup` | [ServiceRevisionCleanup](shapes-3.md#servicerevisioncleanup) | no |  | The time when Amazon ECS removes the source revisions' tasks relative to deployment completion. The valid values are:<br>- `BLOCKING`—Amazon ECS removes the previous tasks before it marks the deployment as successful.<br>- `DEFERRED`—Amazon ECS marks the deployment successful, and then removes the previous tasks in the background. |

### EBSTagSpecification

- Kind: structure
- The tag specifications of an Amazon EBS volume.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `resourceType` | [EBSResourceType](shapes-1.md#ebsresourcetype) | yes |  | The type of volume resource. |
| `tags` | list<[Tag](shapes-3.md#tag)> | no | length 0..50 | The tags applied to this Amazon EBS volume. `AmazonECSCreated` and `AmazonECSManaged` are reserved tags that can't be used. |
| `propagateTags` | [PropagateTags](shapes-2.md#propagatetags) | no |  | Determines whether to propagate the tags from the task definition to the Amazon EBS volume. Tags can only propagate to a `SERVICE` specified in `ServiceVolumeConfiguration`. If no value is specified, the tags aren't propagated. |

### ECSExpressGatewayService

- Kind: structure
- Represents an Express service, which provides a simplified way to deploy containerized web applications on Amazon ECS with managed Amazon Web Services infrastructure. An Express service automatically provisions and manages Application Load Balancers, target groups, security groups, and auto-scaling policies.<br>Express services use a service revision architecture where each service can have multiple active configurations, enabling blue-green deployments and gradual rollouts. The service maintains a list of active configurations and manages the lifecycle of the underlying Amazon Web Services resources.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `cluster` | string | no |  | The short name or full ARN of the cluster that hosts the Express service. |
| `serviceName` | string | no |  | The name of the Express service. |
| `serviceArn` | string | no |  | The ARN that identifies the Express service. |
| `infrastructureRoleArn` | string | no |  | The ARN of the infrastructure role that manages Amazon Web Services resources for the Express service. |
| `status` | [ExpressGatewayServiceStatus](shapes-1.md#expressgatewayservicestatus) | no |  | The current status of the Express service. |
| `currentDeployment` | string | no |  | The current deployment configuration for the Express service. |
| `activeConfigurations` | list<[ExpressGatewayServiceConfiguration](shapes-3.md#expressgatewayserviceconfiguration)> | no |  | The list of active service configurations for the Express service. |
| `tags` | list<[Tag](shapes-3.md#tag)> | no | length 0..50 | The metadata applied to the Express service. |
| `createdAt` | timestamp | no |  | The Unix timestamp for when the Express service was created. |
| `updatedAt` | timestamp | no |  | The Unix timestamp for when the Express service was last updated. |

### ExpressGatewayServiceConfiguration

- Kind: structure
- Represents a specific configuration revision of an Express service, containing all the settings and parameters for that revision.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `serviceRevisionArn` | string | no |  | The ARN of the service revision. |
| `executionRoleArn` | string | no |  | The ARN of the task execution role for the service revision. |
| `taskRoleArn` | string | no |  | The ARN of the task role for the service revision. |
| `taskDefinitionArn` | string | no |  | The ARN of the task definition used by this service revision. This is present for all Express services and reflects the task definition in use, whether managed by Amazon ECS or provided by the customer. |
| `cpu` | string | no |  | The CPU allocation for tasks in this service revision. |
| `memory` | string | no |  | The memory allocation for tasks in this service revision. |
| `cpuArchitecture` | [ExpressCpuArchitecture](shapes-1.md#expresscpuarchitecture) | no |  | The CPU architecture that the task runs on.<br>Valid values:<br>- `X86_64` - The x86 64-bit architecture.<br>- `ARM64` - The 64-bit ARM architecture.<br>Different service revisions can report different architectures. This value isn't returned when the service uses a customer-provided task definition that doesn't specify a CPU architecture. |
| `networkConfiguration` | [ExpressGatewayServiceNetworkConfiguration](shapes-1.md#expressgatewayservicenetworkconfiguration) | no |  | The network configuration for tasks in this service revision. |
| `healthCheckPath` | string | no |  | The health check path for this service revision. |
| `primaryContainer` | [ExpressGatewayContainer](shapes-2.md#expressgatewaycontainer) | no |  | The primary container configuration for this service revision. |
| `scalingTarget` | [ExpressGatewayScalingTarget](shapes-1.md#expressgatewayscalingtarget) | no |  | The auto-scaling configuration for this service revision. |
| `ingressPaths` | list<[IngressPathSummary](shapes-2.md#ingresspathsummary)> | no |  | The entry point into this service revision. |
| `createdAt` | timestamp | no |  | The Unix timestamp for when this service revision was created. |

### Gateway

- Kind: structure
- The details of a gateway, including its configuration, status, and the infrastructure settings for its type.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `gatewayArn` | string | no |  | The Amazon Resource Name (ARN) of the gateway. |
| `name` | string | no |  | The name of the gateway. |
| `status` | [GatewayStatus](shapes-2.md#gatewaystatus) | no |  | The status of the gateway. |
| `statusReason` | string | no |  | A human-readable explanation of the current status. This value is populated when the gateway is in a failure state, such as `UPDATE_FAILED`. |
| `failures` | list<[GatewayResourceFailure](shapes-2.md#gatewayresourcefailure)> | no | length ..200 | The per-resource failure details for asynchronous gateway processes, such as an `UpdateGateway` operation that couldn't update every load balancer. |
| `infrastructureRoleArn` | string | no |  | The Amazon Resource Name (ARN) of the IAM role that the gateway uses to manage infrastructure on your behalf. |
| `deletionProtection` | boolean | no |  | Specifies whether deletion protection is enabled for the gateway. |
| `configuration` | [DescribeGatewayConfiguration](shapes-2.md#describegatewayconfiguration) | no |  | The type-specific configuration for the gateway. |
| `accessType` | [AccessType](shapes-1.md#accesstype) | no |  | Specifies whether the gateway is publicly accessible (`PUBLIC`) or private (`PRIVATE`). The gateway derives this value from its scheme when you create the gateway, and the value is immutable. |
| `propagateTags` | [PropagateGatewayTags](shapes-2.md#propagategatewaytags) | no |  | Specifies whether the gateway propagates its tags to the infrastructure it manages. |
| `tags` | list<[Tag](shapes-3.md#tag)> | no | length 0..50 | The metadata applied to the gateway. Each tag consists of a key and an optional value. |
| `createdAt` | timestamp | no |  | The Unix timestamp for the time when the gateway was created. |
| `updatedAt` | timestamp | no |  | The Unix timestamp for the time when the gateway was last updated. |

### InstanceLaunchTemplate

- Kind: structure
- The launch template configuration for Amazon ECS Managed Instances. This defines how Amazon ECS launches Amazon EC2 instances, including the instance profile for your tasks, network and storage configuration, capacity options, and instance requirements for flexible instance type selection.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `ec2InstanceProfileArn` | string | yes |  | The Amazon Resource Name (ARN) of the instance profile that Amazon ECS applies to Amazon ECS Managed Instances. This instance profile must include the necessary permissions for your tasks to access Amazon Web Services services and resources.<br>For more information, see [Amazon ECS instance profile for Managed Instances](https://docs.aws.amazon.com/AmazonECS/latest/developerguide/managed-instances-instance-profile.html) in the Amazon ECS Developer Guide. |
| `networkConfiguration` | [ManagedInstancesNetworkConfiguration](shapes-2.md#managedinstancesnetworkconfiguration) | yes |  | The network configuration for Amazon ECS Managed Instances. This specifies the subnets and security groups that instances use for network connectivity. |
| `storageConfiguration` | [ManagedInstancesStorageConfiguration](shapes-2.md#managedinstancesstorageconfiguration) | no |  | The storage configuration for Amazon ECS Managed Instances. This defines the data volume properties for the instances. |
| `localStorageConfiguration` | [ManagedInstancesLocalStorageConfiguration](shapes-2.md#managedinstanceslocalstorageconfiguration) | no |  | The local storage configuration for Amazon ECS Managed Instances. This defines how ECS uses instance store volumes available on the container instance. |
| `monitoring` | [ManagedInstancesMonitoringOptions](shapes-2.md#managedinstancesmonitoringoptions) | no |  | CloudWatch provides two categories of monitoring: basic monitoring and detailed monitoring. By default, your managed instance is configured for basic monitoring. You can optionally enable detailed monitoring to help you more quickly identify and act on operational issues. You can enable or turn off detailed monitoring at launch or when the managed instance is running or stopped. For more information, see [Detailed monitoring for Amazon ECS Managed Instances](https://docs.aws.amazon.com/AmazonECS/latest/developerguide/detailed-monitoring-managed-instances.html) in the Amazon ECS Developer Guide. |
| `capacityOptionType` | [CapacityOptionType](shapes-1.md#capacityoptiontype) | no |  | The capacity option type. This determines whether Amazon ECS launches On-Demand, Spot or Capacity Reservation Instances for your managed instance capacity provider.<br>Valid values are:<br>- `ON_DEMAND` - Launches standard On-Demand Instances. On-Demand Instances provide predictable pricing and availability.<br>- `SPOT` - Launches Spot Instances that use spare Amazon EC2 capacity at reduced cost. Spot Instances can be interrupted by Amazon EC2 with a two-minute notification when the capacity is needed back.<br>- `RESERVED` - Launches Instances using Amazon EC2 Capacity Reservations. Capacity Reservations allow you to reserve compute capacity for Amazon EC2 instances in a specific Availability Zone.<br>The default is On-Demand<br>For more information about Amazon EC2 capacity options, see [Instance purchasing options](https://docs.aws.amazon.com/AWSEC2/latest/UserGuide/instance-purchasing-options.html) in the Amazon EC2 User Guide. |
| `instanceMetadataTagsPropagation` | boolean | no |  | Determines whether tags are propagated to the instance metadata service (IMDS) for Amazon EC2 instances launched by the Managed Instances capacity provider. When enabled, all tags associated with the instance are available through the instance metadata service. When disabled, tags are not propagated to IMDS.<br>Disable this setting if your tags contain characters that are not compatible with IMDS, such as `/`. IMDS requires tag keys to match the pattern `[0-9a-zA-Z\-_+=,.@:]{1,255}`.<br>The default value is `true`.<br>For more information, see [Work with instance tags in instance metadata](https://docs.aws.amazon.com/AWSEC2/latest/UserGuide/Using_Tags.html#work-with-tags-in-IMDS) in the Amazon EC2 User Guide. |
| `instanceRequirements` | [InstanceRequirementsRequest](shapes-3.md#instancerequirementsrequest) | no |  | The instance requirements. You can specify:<br>- The instance types<br>- Instance requirements such as vCPU count, memory, network performance, and accelerator specifications<br>Amazon ECS automatically selects the instances that match the specified criteria. |
| `fipsEnabled` | boolean | no |  | Determines whether to enable FIPS 140-2 validated cryptographic modules on EC2 instances launched by the capacity provider. If `true`, instances use FIPS-compliant cryptographic algorithms and modules for enhanced security compliance. If `false`, instances use standard cryptographic implementations.<br>If not specified, instances are launched with FIPS enabled in Amazon Web Services GovCloud (US) regions and FIPS disabled in other regions. |
| `capacityReservations` | [CapacityReservationRequest](shapes-1.md#capacityreservationrequest) | no |  | Capacity reservation specifications. You can specify:<br>- Capacity reservation preference<br>- Reservation resource group to be used for targeted capacity reservations<br>Amazon ECS will launch instances according to the specified criteria. |
| `nitroEnclavesEnabled` | boolean | no |  | Specifies whether instances that this capacity provider launches have [Nitro Sandbox](https://docs.aws.amazon.com/AWSEC2/latest/UserGuide/amazon-ec2-nitro-sandboxes.html) enabled. Enable this setting to run tasks that use the `ISOLATED_SANDBOX` or `CONFIDENTIAL_SANDBOX` isolation mode.<br>When you enable this setting, the capacity provider must include at least one instance type that supports Nitro Sandbox. You can't enable this setting together with local storage (the `useLocalStorage` setting in `localStorageConfiguration`).<br>The default value is `false`.<br>For more information, see [Isolated and confidential tasks](https://docs.aws.amazon.com/AmazonECS/latest/developerguide/isolated-confidential-tasks.html) in Amazon Elastic Container Service Developer Guide. |

### InstanceLaunchTemplateUpdate

- Kind: structure
- The updated launch template configuration for Amazon ECS Managed Instances. You can modify the instance profile, network configuration, storage settings, and instance requirements. Changes apply to new instances launched after the update.<br>For more information, see [Store instance launch parameters in Amazon EC2 launch templates](https://docs.aws.amazon.com/AWSEC2/latest/UserGuide/ec2-launch-templates.html) in the Amazon EC2 User Guide.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `ec2InstanceProfileArn` | string | no |  | The updated Amazon Resource Name (ARN) of the instance profile. The new instance profile must have the necessary permissions for your tasks.<br>For more information, see [Amazon ECS instance profile for Managed Instances](https://docs.aws.amazon.com/AmazonECS/latest/developerguide/managed-instances-instance-profile.html) in the Amazon ECS Developer Guide. |
| `networkConfiguration` | [ManagedInstancesNetworkConfiguration](shapes-2.md#managedinstancesnetworkconfiguration) | no |  | The updated network configuration for Amazon ECS Managed Instances. Changes to subnets and security groups affect new instances launched after the update. |
| `storageConfiguration` | [ManagedInstancesStorageConfiguration](shapes-2.md#managedinstancesstorageconfiguration) | no |  | The updated storage configuration for Amazon ECS Managed Instances. Changes to storage settings apply to new instances launched after the update. |
| `instanceMetadataTagsPropagation` | boolean | no |  | Determines whether tags are propagated to the instance metadata service (IMDS) for Amazon EC2 instances launched by the Managed Instances capacity provider. When enabled, all tags associated with the instance are available through the instance metadata service. When disabled, tags are not propagated to IMDS.<br>Disable this setting if your tags contain characters that are not compatible with IMDS, such as `/`. IMDS requires tag keys to match the pattern `[0-9a-zA-Z\-_+=,.@:]{1,255}`.<br>The default value is `true`.<br>For more information, see [Work with instance tags in instance metadata](https://docs.aws.amazon.com/AWSEC2/latest/UserGuide/Using_Tags.html#work-with-tags-in-IMDS) in the Amazon EC2 User Guide. |
| `localStorageConfiguration` | [ManagedInstancesLocalStorageConfiguration](shapes-2.md#managedinstanceslocalstorageconfiguration) | no |  | The updated local storage configuration for Amazon ECS Managed Instances. Changes to local storage settings apply to new instances launched after the update. |
| `monitoring` | [ManagedInstancesMonitoringOptions](shapes-2.md#managedinstancesmonitoringoptions) | no |  | CloudWatch provides two categories of monitoring: basic monitoring and detailed monitoring. By default, your managed instance is configured for basic monitoring. You can optionally enable detailed monitoring to help you more quickly identify and act on operational issues. You can enable or turn off detailed monitoring at launch or when the managed instance is running or stopped. For more information, see [Detailed monitoring for Amazon ECS Managed Instances](https://docs.aws.amazon.com/AmazonECS/latest/developerguide/detailed-monitoring-managed-instances.html) in the Amazon ECS Developer Guide. |
| `instanceRequirements` | [InstanceRequirementsRequest](shapes-3.md#instancerequirementsrequest) | no |  | The updated instance requirements for attribute-based instance type selection. Changes to instance requirements affect which instance types Amazon ECS selects for new instances. |
| `capacityReservations` | [CapacityReservationRequest](shapes-1.md#capacityreservationrequest) | no |  | The updated capacity reservations specifications for Amazon ECS Managed Instances. Changes to capacity reservations settings apply to new instances launched after the update. |

### InstanceRequirementsRequest

- Kind: structure
- The instance requirements for attribute-based instance type selection. Instead of specifying exact instance types, you define requirements such as vCPU count, memory size, network performance, and accelerator specifications. Amazon ECS automatically selects Amazon EC2 instance types that match these requirements, providing flexibility and helping to mitigate capacity constraints.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `vCpuCount` | [VCpuCountRangeRequest](shapes-3.md#vcpucountrangerequest) | yes |  | The minimum and maximum number of vCPUs for the instance types. Amazon ECS selects instance types that have vCPU counts within this range. |
| `memoryMiB` | [MemoryMiBRequest](shapes-2.md#memorymibrequest) | yes |  | The minimum and maximum amount of memory in mebibytes (MiB) for the instance types. Amazon ECS selects instance types that have memory within this range. |
| `cpuManufacturers` | list<[CpuManufacturer](shapes-1.md#cpumanufacturer)> | no |  | The CPU manufacturers to include or exclude. You can specify `intel`, `amd`, or `amazon-web-services` to control which CPU types are used for your workloads. |
| `memoryGiBPerVCpu` | [MemoryGiBPerVCpuRequest](shapes-2.md#memorygibpervcpurequest) | no |  | The minimum and maximum amount of memory per vCPU in gibibytes (GiB). This helps ensure that instance types have the appropriate memory-to-CPU ratio for your workloads. |
| `excludedInstanceTypes` | list<string> | no | length 0..400 | The instance types to exclude from selection. Use this to prevent Amazon ECS from selecting specific instance types that may not be suitable for your workloads. |
| `instanceGenerations` | list<[InstanceGeneration](shapes-2.md#instancegeneration)> | no |  | The instance generations to include. You can specify `current` to use the latest generation instances, or `previous` to include previous generation instances for cost optimization. |
| `spotMaxPricePercentageOverLowestPrice` | integer | no |  | The maximum price for Spot instances as a percentage over the lowest priced On-Demand instance. This helps control Spot instance costs while maintaining access to capacity. |
| `onDemandMaxPricePercentageOverLowestPrice` | integer | no |  | The price protection threshold for On-Demand Instances, as a percentage higher than an identified On-Demand price. The identified On-Demand price is the price of the lowest priced current generation C, M, or R instance type with your specified attributes. If no current generation C, M, or R instance type matches your attributes, then the identified price is from either the lowest priced current generation instance types or, failing that, the lowest priced previous generation instance types that match your attributes. When Amazon ECS selects instance types with your attributes, we will exclude instance types whose price exceeds your specified threshold. |
| `bareMetal` | [BareMetal](shapes-1.md#baremetal) | no |  | Indicates whether to include bare metal instance types. Set to `included` to allow bare metal instances, `excluded` to exclude them, or `required` to use only bare metal instances. |
| `burstablePerformance` | [BurstablePerformance](shapes-1.md#burstableperformance) | no |  | Indicates whether to include burstable performance instance types (T2, T3, T3a, T4g). Set to `included` to allow burstable instances, `excluded` to exclude them, or `required` to use only burstable instances. |
| `requireHibernateSupport` | boolean | no |  | Indicates whether the instance types must support hibernation. When set to `true`, only instance types that support hibernation are selected. |
| `networkInterfaceCount` | [NetworkInterfaceCountRequest](shapes-2.md#networkinterfacecountrequest) | no |  | The minimum and maximum number of network interfaces for the instance types. This is useful for workloads that require multiple network interfaces. |
| `localStorage` | [LocalStorage](shapes-2.md#localstorage) | no |  | Indicates whether to include instance types with local storage. Set to `included` to allow local storage, `excluded` to exclude it, or `required` to use only instances with local storage. |
| `localStorageTypes` | list<[LocalStorageType](shapes-2.md#localstoragetype)> | no |  | The local storage types to include. You can specify `hdd` for hard disk drives, `ssd` for solid state drives, or both. |
| `totalLocalStorageGB` | [TotalLocalStorageGBRequest](shapes-3.md#totallocalstoragegbrequest) | no |  | The minimum and maximum total local storage in gigabytes (GB) for instance types with local storage. |
| `baselineEbsBandwidthMbps` | [BaselineEbsBandwidthMbpsRequest](shapes-1.md#baselineebsbandwidthmbpsrequest) | no |  | The minimum and maximum baseline Amazon EBS bandwidth in megabits per second (Mbps). This is important for workloads with high storage I/O requirements. |
| `acceleratorTypes` | list<[AcceleratorType](shapes-1.md#acceleratortype)> | no |  | The accelerator types to include. You can specify `gpu` for graphics processing units, `fpga` for field programmable gate arrays, or `inference` for machine learning inference accelerators. |
| `acceleratorCount` | [AcceleratorCountRequest](shapes-1.md#acceleratorcountrequest) | no |  | The minimum and maximum number of accelerators for the instance types. This is used when you need instances with specific numbers of GPUs or other accelerators. |
| `acceleratorManufacturers` | list<[AcceleratorManufacturer](shapes-1.md#acceleratormanufacturer)> | no |  | The accelerator manufacturers to include. You can specify `nvidia`, `amd`, `amazon-web-services`, or `xilinx` depending on your accelerator requirements. |
| `acceleratorNames` | list<[AcceleratorName](shapes-1.md#acceleratorname)> | no |  | The specific accelerator names to include. For example, you can specify `a100`, `v100`, `k80`, or other specific accelerator models. |
| `acceleratorTotalMemoryMiB` | [AcceleratorTotalMemoryMiBRequest](shapes-1.md#acceleratortotalmemorymibrequest) | no |  | The minimum and maximum total accelerator memory in mebibytes (MiB). This is important for GPU workloads that require specific amounts of video memory. |
| `networkBandwidthGbps` | [NetworkBandwidthGbpsRequest](shapes-2.md#networkbandwidthgbpsrequest) | no |  | The minimum and maximum network bandwidth in gigabits per second (Gbps). This is crucial for network-intensive workloads that require high throughput. |
| `allowedInstanceTypes` | list<string> | no | length 0..400 | The instance types to include in the selection. When specified, Amazon ECS only considers these instance types, subject to the other requirements specified. |
| `maxSpotPriceAsPercentageOfOptimalOnDemandPrice` | integer | no |  | The maximum price for Spot instances as a percentage of the optimal On-Demand price. This provides more precise cost control for Spot instance selection. |

### LinuxParameters

- Kind: structure
- The Linux-specific options that are applied to the container, such as Linux [KernelCapabilities](https://docs.aws.amazon.com/AmazonECS/latest/APIReference/API_KernelCapabilities.html).

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `capabilities` | [KernelCapabilities](shapes-2.md#kernelcapabilities) | no |  | The Linux capabilities for the container that are added to or dropped from the default configuration provided by Docker.<br>Note:<br>For tasks that use the Fargate launch type, `capabilities` is supported for all platform versions but the `add` parameter is only supported if using platform version 1.4.0 or later. |
| `devices` | list<[Device](shapes-1.md#device)> | no |  | Any host devices to expose to the container. This parameter maps to `Devices` in the docker container create command and the `--device` option to docker run.<br>Note:<br>If you're using tasks that use the Fargate launch type, the `devices` parameter isn't supported. |
| `initProcessEnabled` | boolean | no |  | Run an `init` process inside the container that forwards signals and reaps processes. This parameter maps to the `--init` option to docker run. This parameter requires version 1.25 of the Docker Remote API or greater on your container instance. To check the Docker Remote API version on your container instance, log in to your container instance and run the following command: `sudo docker version --format '{{.Server.APIVersion}}'` |
| `sharedMemorySize` | integer | no |  | The value for the size (in MiB) of the `/dev/shm` volume. This parameter maps to the `--shm-size` option to docker run.<br>Note:<br>If you are using tasks that use the Fargate launch type, the `sharedMemorySize` parameter is not supported. |
| `tmpfs` | list<[Tmpfs](shapes-3.md#tmpfs)> | no |  | The container path, mount options, and size (in MiB) of the tmpfs mount. This parameter maps to the `--tmpfs` option to docker run. |
| `maxSwap` | integer | no |  | The total amount of swap memory (in MiB) a container can use. This parameter will be translated to the `--memory-swap` option to docker run where the value would be the sum of the container memory plus the `maxSwap` value.<br>If a `maxSwap` value of `0` is specified, the container will not use swap. Accepted values are `0` or any positive integer. If the `maxSwap` parameter is omitted, the container will use the swap configuration for the container instance it is running on. A `maxSwap` value must be set for the `swappiness` parameter to be used.<br>Note:<br>If you're using tasks that use the Fargate launch type, the `maxSwap` parameter isn't supported.<br>If you're using tasks on Amazon Linux 2023 the `swappiness` parameter isn't supported. |
| `swappiness` | integer | no |  | This allows you to tune a container's memory swappiness behavior. A `swappiness` value of `0` will cause swapping to not happen unless absolutely necessary. A `swappiness` value of `100` will cause pages to be swapped very aggressively. Accepted values are whole numbers between `0` and `100`. If the `swappiness` parameter is not specified, a default value of `60` is used. If a value is not specified for `maxSwap` then this parameter is ignored. This parameter maps to the `--memory-swappiness` option to docker run.<br>Note:<br>If you're using tasks that use the Fargate launch type, the `swappiness` parameter isn't supported.<br>If you're using tasks on Amazon Linux 2023 the `swappiness` parameter isn't supported. |

### LogConfiguration

- Kind: structure
- The log configuration for the container. This parameter maps to `LogConfig` in the docker container create command and the `--log-driver` option to docker run.<br>By default, containers use the same logging driver that the Docker daemon uses. However, the container might use a different logging driver than the Docker daemon by specifying a log driver configuration in the container definition.<br>Understand the following when specifying a log configuration for your containers.<br>- Amazon ECS currently supports a subset of the logging drivers available to the Docker daemon. Additional log drivers may be available in future releases of the Amazon ECS container agent.<br>For tasks on Fargate, the supported log drivers are `awslogs`, `splunk`, and `awsfirelens`.<br>For tasks hosted on Amazon EC2 instances, the supported log drivers are `awslogs`, `fluentd`, `gelf`, `json-file`, `journald`,`syslog`, `splunk`, and `awsfirelens`.<br>For tasks on Amazon ECS Managed Instances, the supported log drivers are `awslogs`, `splunk`, `awsfirelens`, and `json-file`.<br>- This parameter requires version 1.18 of the Docker Remote API or greater on your container instance.<br>- For tasks that are hosted on Amazon EC2 instances, the Amazon ECS container agent must register the available logging drivers with the `ECS_AVAILABLE_LOGGING_DRIVERS` environment variable before containers placed on that instance can use these log configuration options. For more information, see [Amazon ECS container agent configuration](https://docs.aws.amazon.com/AmazonECS/latest/developerguide/ecs-agent-config.html) in the Amazon Elastic Container Service Developer Guide.<br>- For tasks that are on Fargate, because you don't have access to the underlying infrastructure your tasks are hosted on, any additional software needed must be installed outside of the task. For example, the Fluentd output aggregators or a remote host running Logstash to send Gelf logs to.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `logDriver` | [LogDriver](shapes-2.md#logdriver) | yes |  | The log driver to use for the container.<br>For tasks on Fargate, the supported log drivers are `awslogs`, `splunk`, and `awsfirelens`.<br>For tasks hosted on Amazon EC2 instances, the supported log drivers are `awslogs`, `fluentd`, `gelf`, `json-file`, `journald`, `syslog`, `splunk`, and `awsfirelens`.<br>For tasks on Amazon ECS Managed Instances, the supported log drivers are `awslogs`, `splunk`, `awsfirelens`, and `json-file`.<br>For more information about using the `awslogs` log driver, see [Send Amazon ECS logs to CloudWatch](https://docs.aws.amazon.com/AmazonECS/latest/developerguide/using_awslogs.html) in the Amazon Elastic Container Service Developer Guide.<br>For more information about using the `awsfirelens` log driver, see [Send Amazon ECS logs to an Amazon Web Services service or Amazon Web Services Partner](https://docs.aws.amazon.com/AmazonECS/latest/developerguide/using_firelens.html).<br>Note:<br>If you have a custom driver that isn't listed, you can fork the Amazon ECS container agent project that's [available on GitHub](https://github.com/aws/amazon-ecs-agent) and customize it to work with that driver. We encourage you to submit pull requests for changes that you would like to have included. However, we don't currently provide support for running modified copies of this software. |
| `options` | map<string, string> | no |  | The configuration options to send to the log driver.<br>The options you can specify depend on the log driver. Some of the options you can specify when you use the `awslogs` log driver to route logs to Amazon CloudWatch include the following:<br>awslogs-create-group<br>Required: No<br>Specify whether you want the log group to be created automatically. If this option isn't specified, it defaults to `false`.<br>Note:<br>Your IAM policy must include the `logs:CreateLogGroup` permission before you attempt to use `awslogs-create-group`.<br>awslogs-region<br>Required: Yes<br>Specify the Amazon Web Services Region that the `awslogs` log driver is to send your Docker logs to. You can choose to send all of your logs from clusters in different Regions to a single region in CloudWatch Logs. This is so that they're all visible in one location. Otherwise, you can separate them by Region for more granularity. Make sure that the specified log group exists in the Region that you specify with this option.<br>awslogs-group<br>Required: Yes<br>Make sure to specify a log group that the `awslogs` log driver sends its log streams to.<br>awslogs-stream-prefix<br>Required: Yes, when using Fargate.Optional when using EC2.<br>Use the `awslogs-stream-prefix` option to associate a log stream with the specified prefix, the container name, and the ID of the Amazon ECS task that the container belongs to. If you specify a prefix with this option, then the log stream takes the format `prefix-name/container-name/ecs-task-id`.<br>If you don't specify a prefix with this option, then the log stream is named after the container ID that's assigned by the Docker daemon on the container instance. Because it's difficult to trace logs back to the container that sent them with just the Docker container ID (which is only available on the container instance), we recommend that you specify a prefix with this option.<br>For Amazon ECS services, you can use the service name as the prefix. Doing so, you can trace log streams to the service that the container belongs to, the name of the container that sent them, and the ID of the task that the container belongs to.<br>You must specify a stream-prefix for your logs to have your logs appear in the Log pane when using the Amazon ECS console.<br>awslogs-datetime-format<br>Required: No<br>This option defines a multiline start pattern in Python `strftime` format. A log message consists of a line that matches the pattern and any following lines that don’t match the pattern. The matched line is the delimiter between log messages.<br>One example of a use case for using this format is for parsing output such as a stack dump, which might otherwise be logged in multiple entries. The correct pattern allows it to be captured in a single entry.<br>For more information, see [awslogs-datetime-format](https://docs.docker.com/config/containers/logging/awslogs/#awslogs-datetime-format).<br>You cannot configure both the `awslogs-datetime-format` and `awslogs-multiline-pattern` options.<br>Note:<br>Multiline logging performs regular expression parsing and matching of all log messages. This might have a negative impact on logging performance.<br>awslogs-multiline-pattern<br>Required: No<br>This option defines a multiline start pattern that uses a regular expression. A log message consists of a line that matches the pattern and any following lines that don’t match the pattern. The matched line is the delimiter between log messages.<br>For more information, see [awslogs-multiline-pattern](https://docs.docker.com/config/containers/logging/awslogs/#awslogs-multiline-pattern).<br>This option is ignored if `awslogs-datetime-format` is also configured.<br>You cannot configure both the `awslogs-datetime-format` and `awslogs-multiline-pattern` options.<br>Note:<br>Multiline logging performs regular expression parsing and matching of all log messages. This might have a negative impact on logging performance.<br>The following options apply to all supported log drivers.<br>mode<br>Required: No<br>Valid values: `non-blocking` \| `blocking`<br>This option defines the delivery mode of log messages from the container to the log driver specified using `logDriver`. The delivery mode you choose affects application availability when the flow of logs from container is interrupted.<br>If you use the `blocking` mode and the flow of logs is interrupted, calls from container code to write to the `stdout` and `stderr` streams will block. The logging thread of the application will block as a result. This may cause the application to become unresponsive and lead to container healthcheck failure.<br>If you use the `non-blocking` mode, the container's logs are instead stored in an in-memory intermediate buffer configured with the `max-buffer-size` option. This prevents the application from becoming unresponsive when logs cannot be sent. We recommend using this mode if you want to ensure service availability and are okay with some log loss. For more information, see [Preventing log loss with non-blocking mode in the `awslogs` container log driver](http://aws.amazon.com/blogs/containers/preventing-log-loss-with-non-blocking-mode-in-the-awslogs-container-log-driver/).<br>You can set a default `mode` for all containers in a specific Amazon Web Services Region by using the `defaultLogDriverMode` account setting. If you don't specify the `mode` option or configure the account setting, Amazon ECS will default to the `non-blocking` mode. For more information about the account setting, see [Default log driver mode](https://docs.aws.amazon.com/AmazonECS/latest/developerguide/ecs-account-settings.html#default-log-driver-mode) in the Amazon Elastic Container Service Developer Guide.<br>Note:<br>On June 25, 2025, Amazon ECS changed the default log driver mode from `blocking` to `non-blocking` to prioritize task availability over logging. To continue using the `blocking` mode after this change, do one of the following:<br>- Set the `mode` option in your container definition's `logConfiguration` as `blocking`.<br>- Set the `defaultLogDriverMode` account setting to `blocking`.<br>max-buffer-size<br>Required: No<br>Default value: `10m`<br>When `non-blocking` mode is used, the `max-buffer-size` log option controls the size of the buffer that's used for intermediate message storage. Make sure to specify an adequate buffer size based on your application. When the buffer fills up, further logs cannot be stored. Logs that cannot be stored are lost.<br>To route logs using the `splunk` log router, you need to specify a `splunk-token` and a `splunk-url`.<br>When you use the `awsfirelens` log router to route logs to an Amazon Web Services Service or Amazon Web Services Partner Network destination for log storage and analytics, you can set the `log-driver-buffer-limit` option to limit the number of events that are buffered in memory, before being sent to the log router container. It can help to resolve potential log loss issue because high throughput might result in memory running out for the buffer inside of Docker.<br>Other options you can specify when using `awsfirelens` to route logs depend on the destination. When you export logs to Amazon Data Firehose, you can specify the Amazon Web Services Region with `region` and a name for the log stream with `delivery_stream`.<br>When you export logs to Amazon Kinesis Data Streams, you can specify an Amazon Web Services Region with `region` and a data stream name with `stream`.<br>When you export logs to Amazon OpenSearch Service, you can specify options like `Name`, `Host` (OpenSearch Service endpoint without protocol), `Port`, `Index`, `Type`, `Aws_auth`, `Aws_region`, `Suppress_Type_Name`, and `tls`. For more information, see [Under the hood: FireLens for Amazon ECS Tasks](http://aws.amazon.com/blogs/containers/under-the-hood-firelens-for-amazon-ecs-tasks/).<br>When you export logs to Amazon S3, you can specify the bucket using the `bucket` option. You can also specify `region`, `total_file_size`, `upload_timeout`, and `use_put_object` as options.<br>This parameter requires version 1.19 of the Docker Remote API or greater on your container instance. To check the Docker Remote API version on your container instance, log in to your container instance and run the following command: `sudo docker version --format '{{.Server.APIVersion}}'` |
| `secretOptions` | list<[Secret](shapes-2.md#secret)> | no |  | The secrets to pass to the log configuration. For more information, see [Specifying sensitive data](https://docs.aws.amazon.com/AmazonECS/latest/developerguide/specifying-sensitive-data.html) in the Amazon Elastic Container Service Developer Guide. |

### ManagedInstancesProvider

- Kind: structure
- The configuration for a Amazon ECS Managed Instances provider. Amazon ECS uses this configuration to automatically launch, manage, and terminate Amazon EC2 instances on your behalf. Managed instances provide access to the full range of Amazon EC2 instance types and features while offloading infrastructure management to Amazon Web Services.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `infrastructureRoleArn` | string | no |  | The Amazon Resource Name (ARN) of the infrastructure role that Amazon ECS assumes to manage instances. This role must include permissions for Amazon EC2 instance lifecycle management, networking, and any additional Amazon Web Services services required for your workloads.<br>For more information, see [Amazon ECS infrastructure IAM role](https://docs.aws.amazon.com/AmazonECS/latest/developerguide/infrastructure_IAM_role.html) in the Amazon ECS Developer Guide. |
| `instanceLaunchTemplate` | [InstanceLaunchTemplate](shapes-3.md#instancelaunchtemplate) | no |  | The launch template that defines how Amazon ECS launches Amazon ECS Managed Instances. This includes the instance profile for your tasks, network and storage configuration, and instance requirements that determine which Amazon EC2 instance types can be used.<br>For more information, see [Store instance launch parameters in Amazon EC2 launch templates](https://docs.aws.amazon.com/AWSEC2/latest/UserGuide/ec2-launch-templates.html) in the Amazon EC2 User Guide. |
| `propagateTags` | [PropagateMITags](shapes-2.md#propagatemitags) | no |  | Determines whether tags from the capacity provider are automatically applied to Amazon ECS Managed Instances. This helps with cost allocation and resource management by ensuring consistent tagging across your infrastructure. |
| `infrastructureOptimization` | [InfrastructureOptimization](shapes-2.md#infrastructureoptimization) | no |  | Defines how Amazon ECS Managed Instances optimizes the infrastastructure in your capacity provider. Configure it to turn on or off the infrastructure optimization in your capacity provider, and to control the idle or underutilized EC2 instances optimization delay. |
| `autoRepairConfiguration` | [AutoRepairConfiguration](shapes-1.md#autorepairconfiguration) | no |  | The auto repair configuration for the Amazon ECS Managed Instances capacity provider. Indicates whether Amazon ECS automatically replaces container instances that are detected as unhealthy. |

### NetworkBinding

- Kind: structure
- Details on the network bindings between a container and its host container instance. After a task reaches the `RUNNING` status, manual and automatic host and container port assignments are visible in the `networkBindings` section of [DescribeTasks](https://docs.aws.amazon.com/AmazonECS/latest/APIReference/API_DescribeTasks.html) API responses.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `bindIP` | string | no |  | The IP address that the container is bound to on the container instance. |
| `containerPort` | integer | no |  | The port number on the container that's used with the network binding. |
| `hostPort` | integer | no |  | The port number on the host that's used with the network binding. |
| `protocol` | [TransportProtocol](shapes-3.md#transportprotocol) | no |  | The protocol used for the network binding. |
| `containerPortRange` | string | no |  | The port number range on the container that's bound to the dynamically mapped host port range.<br>The following rules apply when you specify a `containerPortRange`:<br>- You must use either the `bridge` network mode or the `awsvpc` network mode.<br>- This parameter is available for both the EC2 and Fargate launch types.<br>- This parameter is available for both the Linux and Windows operating systems.<br>- The container instance must have at least version 1.67.0 of the container agent and at least version 1.67.0-1 of the `ecs-init` package<br>- You can specify a maximum of 100 port ranges per container.<br>- You do not specify a `hostPortRange`. The value of the `hostPortRange` is set as follows:<br>- For containers in a task with the `awsvpc` network mode, the `hostPortRange` is set to the same value as the `containerPortRange`. This is a static mapping strategy.<br>- For containers in a task with the `bridge` network mode, the Amazon ECS agent finds open host ports from the default ephemeral range and passes it to docker to bind them to the container ports.<br>- The `containerPortRange` valid values are between 1 and 65535.<br>- A port can only be included in one port mapping per container.<br>- You cannot specify overlapping port ranges.<br>- The first port in the range must be less than last port in the range.<br>- Docker recommends that you turn off the docker-proxy in the Docker daemon config file when you have a large number of ports.<br>For more information, see [Issue #11185](https://github.com/moby/moby/issues/11185) on the Github website.<br>For information about how to turn off the docker-proxy in the Docker daemon config file, see [Docker daemon](https://docs.aws.amazon.com/AmazonECS/latest/developerguide/bootstrap_container_instance.html#bootstrap_docker_daemon) in the Amazon ECS Developer Guide.<br>You can call [`DescribeTasks`](https://docs.aws.amazon.com/AmazonECS/latest/APIReference/API_DescribeTasks.html) to view the `hostPortRange` which are the host ports that are bound to the container ports. |
| `hostPortRange` | string | no |  | The port number range on the host that's used with the network binding. This is assigned is assigned by Docker and delivered by the Amazon ECS agent. |

### PortMapping

- Kind: structure
- Port mappings allow containers to access ports on the host container instance to send or receive traffic. Port mappings are specified as part of the container definition.<br>If you use containers in a task with the `awsvpc` or `host` network mode, specify the exposed ports using `containerPort`. The `hostPort` can be left blank or it must be the same value as the `containerPort`.<br>Most fields of this parameter (`containerPort`, `hostPort`, `protocol`) maps to `PortBindings` in the docker container create command and the `--publish` option to `docker run`. If the network mode of a task definition is set to `host`, host ports must either be undefined or match the container port in the port mapping.<br>Note:<br>You can't expose the same container port for multiple protocols. If you attempt this, an error is returned.<br>After a task reaches the `RUNNING` status, manual and automatic host and container port assignments are visible in the `networkBindings` section of [DescribeTasks](https://docs.aws.amazon.com/AmazonECS/latest/APIReference/API_DescribeTasks.html) API responses.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `containerPort` | integer | no |  | The port number on the container that's bound to the user-specified or automatically assigned host port.<br>If you use containers in a task with the `awsvpc` or `host` network mode, specify the exposed ports using `containerPort`.<br>If you use containers in a task with the `bridge` network mode and you specify a container port and not a host port, your container automatically receives a host port in the ephemeral port range. For more information, see `hostPort`. Port mappings that are automatically assigned in this way do not count toward the 100 reserved ports limit of a container instance. |
| `hostPort` | integer | no |  | The port number on the container instance to reserve for your container.<br>If you specify a `containerPortRange`, leave this field empty and the value of the `hostPort` is set as follows:<br>- For containers in a task with the `awsvpc` network mode, the `hostPort` is set to the same value as the `containerPort`. This is a static mapping strategy.<br>- For containers in a task with the `bridge` network mode, the Amazon ECS agent finds open ports on the host and automatically binds them to the container ports. This is a dynamic mapping strategy.<br>If you use containers in a task with the `awsvpc` or `host` network mode, the `hostPort` can either be left blank or set to the same value as the `containerPort`.<br>If you use containers in a task with the `bridge` network mode, you can specify a non-reserved host port for your container port mapping, or you can omit the `hostPort` (or set it to `0`) while specifying a `containerPort` and your container automatically receives a port in the ephemeral port range for your container instance operating system and Docker version.<br>The default ephemeral port range for Docker version 1.6.0 and later is listed on the instance under `/proc/sys/net/ipv4/ip_local_port_range`. If this kernel parameter is unavailable, the default ephemeral port range from 49153 through 65535 (Linux) or 49152 through 65535 (Windows) is used. Do not attempt to specify a host port in the ephemeral port range as these are reserved for automatic assignment. In general, ports below 32768 are outside of the ephemeral port range.<br>The default reserved ports are 22 for SSH, the Docker ports 2375 and 2376, and the Amazon ECS container agent ports 51678-51680. Any host port that was previously specified in a running task is also reserved while the task is running. That is, after a task stops, the host port is released. The current reserved ports are displayed in the `remainingResources` of [DescribeContainerInstances](https://docs.aws.amazon.com/AmazonECS/latest/APIReference/API_DescribeContainerInstances.html) output. A container instance can have up to 100 reserved ports at a time. This number includes the default reserved ports. Automatically assigned ports aren't included in the 100 reserved ports quota. |
| `protocol` | [TransportProtocol](shapes-3.md#transportprotocol) | no |  | The protocol that's used for the port mapping. Valid values are `tcp` and `udp` (case-sensitive). The default is `tcp`. Amazon ECS treats any other specified value as `tcp`. `protocol` is immutable in a Service Connect service. To update this field, you must delete and redeploy the service. |
| `name` | string | no |  | The name that's used for the port mapping. This parameter is the name that you use in the `serviceConnectConfiguration` and the `vpcLatticeConfigurations` of a service. The name can include up to 64 characters. The characters can include lowercase letters, numbers, underscores (\_), and hyphens (-). The name can't start with a hyphen. |
| `appProtocol` | [ApplicationProtocol](shapes-1.md#applicationprotocol) | no |  | The application protocol that's used for the port mapping. This parameter only applies to Service Connect. We recommend that you set this parameter to be consistent with the protocol that your application uses. If you set this parameter, Amazon ECS adds protocol-specific connection handling to the Service Connect proxy. If you set this parameter, Amazon ECS adds protocol-specific telemetry in the Amazon ECS console and CloudWatch.<br>If you don't set a value for this parameter, then TCP is used. However, Amazon ECS doesn't add protocol-specific telemetry for TCP.<br>`appProtocol` is immutable in a Service Connect service. Updating this field requires a service deletion and redeployment.<br>Tasks that run in a namespace can use short names to connect to services in the namespace. Tasks can connect to services across all of the clusters in the namespace. Tasks connect through a managed proxy container that collects logs and metrics for increased visibility. Only the tasks that Amazon ECS services create are supported with Service Connect. For more information, see [Service Connect](https://docs.aws.amazon.com/AmazonECS/latest/developerguide/service-connect.html) in the Amazon Elastic Container Service Developer Guide. |
| `containerPortRange` | string | no |  | The port number range on the container that's bound to the dynamically mapped host port range.<br>The following rules apply when you specify a `containerPortRange`:<br>- You must use either the `bridge` network mode or the `awsvpc` network mode.<br>- This parameter is available for both the EC2 and Fargate launch types.<br>- This parameter is available for both the Linux and Windows operating systems.<br>- The container instance must have at least version 1.67.0 of the container agent and at least version 1.67.0-1 of the `ecs-init` package<br>- You can specify a maximum of 100 port ranges per container.<br>- You do not specify a `hostPortRange`. The value of the `hostPortRange` is set as follows:<br>- For containers in a task with the `awsvpc` network mode, the `hostPortRange` is set to the same value as the `containerPortRange`. This is a static mapping strategy.<br>- For containers in a task with the `bridge` network mode, the Amazon ECS agent finds open host ports from the default ephemeral range and passes it to docker to bind them to the container ports.<br>- The `containerPortRange` valid values are between 1 and 65535.<br>- A port can only be included in one port mapping per container.<br>- You cannot specify overlapping port ranges.<br>- The first port in the range must be less than last port in the range.<br>- Docker recommends that you turn off the docker-proxy in the Docker daemon config file when you have a large number of ports.<br>For more information, see [Issue #11185](https://github.com/moby/moby/issues/11185) on the Github website.<br>For information about how to turn off the docker-proxy in the Docker daemon config file, see [Docker daemon](https://docs.aws.amazon.com/AmazonECS/latest/developerguide/bootstrap_container_instance.html#bootstrap_docker_daemon) in the Amazon ECS Developer Guide.<br>You can call [`DescribeTasks`](https://docs.aws.amazon.com/AmazonECS/latest/APIReference/API_DescribeTasks.html) to view the `hostPortRange` which are the host ports that are bound to the container ports. |

### ResolvedConfiguration

- Kind: structure
- The resolved configuration for a service revision, which contains the actual resources your service revision uses, such as which target groups serve traffic.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `loadBalancers` | list<[ServiceRevisionLoadBalancer](shapes-3.md#servicerevisionloadbalancer)> | no |  | The resolved load balancer configuration for the service revision. This includes information about which target groups serve traffic and which listener rules direct traffic to them. |
| `vpcLatticeConfigurations` | list<[ServiceRevisionVpcLatticeConfiguration](shapes-3.md#servicerevisionvpclatticeconfiguration)> | no |  | The resolved VPC Lattice configuration for the service revision. This includes information about which target groups serve traffic and which listener rules direct traffic to them. |

### ResourceRequirement

- Kind: structure
- The type and amount of a resource to assign to a container. The supported resource types are GPUs, Neuron devices, and Elastic Inference accelerators. For more information, see [Working with GPUs on Amazon ECS](https://docs.aws.amazon.com/AmazonECS/latest/developerguide/ecs-gpu.html) or [Working with Amazon Elastic Inference on Amazon ECS](https://docs.aws.amazon.com/AmazonECS/latest/developerguide/ecs-inference.html) in the Amazon Elastic Container Service Developer Guide

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `value` | string | no | model default `""` | The value for the specified resource type.<br>You must specify this parameter unless the type is `GPU` and you specify `sharingStrategy`.<br>When the type is `GPU`, the value is the number of physical `GPUs` the Amazon ECS container agent reserves for the container. The number of GPUs that's reserved for all containers in a task can't exceed the number of available GPUs on the container instance that the task is launched on. You can also specify `ALL` to allocate all available GPUs on the instance to the container.<br>When the type is `NeuronDevice`, the value must be `ALL`. This allocates all available Neuron devices on the instance to the container. Only one container in a task can specify `NeuronDevice` resources. This resource type is only supported on Managed Instances.<br>When the type is `InferenceAccelerator`, the `value` matches the `deviceName` for an [InferenceAccelerator](https://docs.aws.amazon.com/AmazonECS/latest/APIReference/API_InferenceAccelerator.html) specified in a task definition. |
| `type` | [ResourceType](shapes-2.md#resourcetype) | yes |  | The type of resource to assign to a container. |
| `sharingStrategy` | [SharingStrategy](shapes-3.md#sharingstrategy) | no |  | The strategy that the container uses to share a GPU with other containers. Specify a sharing strategy only when the type is `GPU`. For a GPU resource requirement, specify either `value` or `sharingStrategy`, but not both. If you don't specify a sharing strategy, the container has exclusive use of each GPU that Amazon ECS assigns to it. The containers in a task that request GPUs must all use the same option.<br>You can use GPU sharing with tasks that run on Amazon EC2 instances or Amazon ECS Managed Instances. Task definitions that require `EXTERNAL` compatibility don't support GPU sharing. |

### ServerException

- Kind: structure (error, server)
- These errors are usually caused by a server issue.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `message` | string | no |  | Message that describes the cause of the exception. |

### ServiceConnectAccessLogConfiguration

- Kind: structure
- Configuration for Service Connect access logging. Access logs provide detailed information about requests made to your service, including request patterns, response codes, and timing data for debugging and monitoring purposes.<br>Note:<br>To enable access logs, you must also specify a `logConfiguration` in the `serviceConnectConfiguration`.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `format` | [ServiceConnectAccessLoggingFormat](shapes-3.md#serviceconnectaccessloggingformat) | yes |  | The format for Service Connect access log output. Choose TEXT for human-readable logs or JSON for structured data that integrates well with log analysis tools. |
| `includeQueryParameters` | [ServiceConnectIncludeQueryParameters](shapes-3.md#serviceconnectincludequeryparameters) | no |  | Specifies whether to include query parameters in Service Connect access logs.<br>When enabled, query parameters from HTTP requests are included in the access logs. Consider security and privacy implications when enabling this feature, as query parameters may contain sensitive information such as request IDs and tokens. By default, this parameter is `DISABLED`. |

### ServiceConnectAccessLoggingFormat

- Kind: enum
- The format for Service Connect access log output. Choose TEXT for human-readable logs or JSON for structured data that integrates well with log analysis tools.

| Value | Description |
|---|---|
| `TEXT` |  |
| `JSON` |  |

### ServiceConnectClientAlias

- Kind: structure
- Each alias ("endpoint") is a fully-qualified name and port number that other tasks ("clients") can use to connect to this service.<br>Each name and port mapping must be unique within the namespace.<br>Tasks that run in a namespace can use short names to connect to services in the namespace. Tasks can connect to services across all of the clusters in the namespace. Tasks connect through a managed proxy container that collects logs and metrics for increased visibility. Only the tasks that Amazon ECS services create are supported with Service Connect. For more information, see [Service Connect](https://docs.aws.amazon.com/AmazonECS/latest/developerguide/service-connect.html) in the Amazon Elastic Container Service Developer Guide.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `port` | integer | yes | range 0..65535 | The listening port number for the Service Connect proxy. This port is available inside of all of the tasks within the same namespace.<br>To avoid changing your applications in client Amazon ECS services, set this to the same port that the client application uses by default. For more information, see [Service Connect](https://docs.aws.amazon.com/AmazonECS/latest/developerguide/service-connect.html) in the Amazon Elastic Container Service Developer Guide. |
| `dnsName` | string | no |  | The `dnsName` is the name that you use in the applications of client tasks to connect to this service. The name must be a valid DNS name but doesn't need to be fully-qualified. The name can include up to 127 characters. The name can include lowercase letters, numbers, underscores (\_), hyphens (-), and periods (.). The name can't start with a hyphen.<br>If this parameter isn't specified, the default value of `discoveryName.namespace` is used. If the `discoveryName` isn't specified, the port mapping name from the task definition is used in `portName.namespace`.<br>To avoid changing your applications in client Amazon ECS services, set this to the same name that the client application uses by default. For example, a few common names are `database`, `db`, or the lowercase name of a database, such as `mysql` or `redis`. For more information, see [Service Connect](https://docs.aws.amazon.com/AmazonECS/latest/developerguide/service-connect.html) in the Amazon Elastic Container Service Developer Guide. |
| `testTrafficRules` | [ServiceConnectTestTrafficRules](shapes-3.md#serviceconnecttesttrafficrules) | no |  | The configuration for test traffic routing rules used during blue/green deployments with Amazon ECS Service Connect. This allows you to route a portion of traffic to the new service revision of your service for testing before shifting all production traffic. |

### ServiceConnectConfiguration

- Kind: structure
- The Service Connect configuration of your Amazon ECS service. The configuration for this service to discover and connect to services, and be discovered by, and connected from, other services within a namespace.<br>Tasks that run in a namespace can use short names to connect to services in the namespace. Tasks can connect to services across all of the clusters in the namespace. Tasks connect through a managed proxy container that collects logs and metrics for increased visibility. Only the tasks that Amazon ECS services create are supported with Service Connect. For more information, see [Service Connect](https://docs.aws.amazon.com/AmazonECS/latest/developerguide/service-connect.html) in the Amazon Elastic Container Service Developer Guide.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `enabled` | boolean | yes | model default `false` | Specifies whether to use Service Connect with this service. |
| `namespace` | string | no |  | The namespace name or full Amazon Resource Name (ARN) of the Cloud Map namespace for use with Service Connect. The namespace must be in the same Amazon Web Services Region as the Amazon ECS service and cluster. The type of namespace doesn't affect Service Connect. For more information about Cloud Map, see [Working with Services](https://docs.aws.amazon.com/cloud-map/latest/dg/working-with-services.html) in the Cloud Map Developer Guide. |
| `services` | list<[ServiceConnectService](shapes-3.md#serviceconnectservice)> | no |  | The list of Service Connect service objects. These are names and aliases (also known as endpoints) that are used by other Amazon ECS services to connect to this service.<br>This field is not required for a "client" Amazon ECS service that's a member of a namespace only to connect to other services within the namespace. An example of this would be a frontend application that accepts incoming requests from either a load balancer that's attached to the service or by other means.<br>An object selects a port from the task definition, assigns a name for the Cloud Map service, and a list of aliases (endpoints) and ports for client applications to refer to this service. |
| `logConfiguration` | [LogConfiguration](shapes-3.md#logconfiguration) | no |  |  |
| `accessLogConfiguration` | [ServiceConnectAccessLogConfiguration](shapes-3.md#serviceconnectaccesslogconfiguration) | no |  | The configuration for Service Connect access logging. Access logs capture detailed information about requests made to your service, including request patterns, response codes, and timing data. They can be useful for debugging connectivity issues, monitoring service performance, and auditing service-to-service communication for security and compliance purposes.<br>Note:<br>To enable access logs, you must also specify a `logConfiguration` in the `serviceConnectConfiguration`. |
| `containerConfigurations` | list<[ServiceConnectContainerConfiguration](shapes-3.md#serviceconnectcontainerconfiguration)> | no | length 0..10 | The settings for the Service Connect proxy container that Amazon ECS adds to each task in this service. Each object in the list sets exactly one setting, and each setting can appear only once in the list.<br>Your changes to these settings apply only to tasks that Amazon ECS launches after you update the service. Your running tasks keep their existing settings until Amazon ECS replaces them. If you update the `serviceConnectConfiguration` of your service and don't include `containerConfigurations`, the proxy container settings return to their defaults. |

### ServiceConnectContainerConfiguration

- Kind: union
- Contains a configuration setting for the Service Connect proxy container, such as the log level. Specify exactly one member in each object.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `logLevel` | [ServiceConnectContainerLogLevel](shapes-3.md#serviceconnectcontainerloglevel) | no |  | The log level of the Service Connect proxy container. Set the log level to `debug` to collect more detailed proxy logs when you troubleshoot connectivity issues between services, and set it back to `info` when you finish. Debug logging increases the volume of logs that the proxy container writes. If you don't specify a log level, the default is `info`. |

### ServiceConnectContainerLogLevel

- Kind: enum
- The log level of the Service Connect proxy container.<br>Valid values:<br>- `debug` - Collects more detailed proxy logs for troubleshooting connectivity issues between services.<br>- `info` - The default log level.

| Value | Description |
|---|---|
| `debug` |  |
| `info` |  |

### ServiceConnectIncludeQueryParameters

- Kind: enum
- Controls whether query parameters are included in Service Connect access logs. Consider security and privacy implications when enabling this feature. By default, this parameter is `DISABLED`.

| Value | Description |
|---|---|
| `DISABLED` |  |
| `ENABLED` |  |

### ServiceConnectService

- Kind: structure
- The Service Connect service object configuration. For more information, see [Service Connect](https://docs.aws.amazon.com/AmazonECS/latest/developerguide/service-connect.html) in the Amazon Elastic Container Service Developer Guide.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `portName` | string | yes |  | The `portName` must match the name of one of the `portMappings` from all the containers in the task definition of this Amazon ECS service. |
| `discoveryName` | string | no |  | The `discoveryName` is the name of the new Cloud Map service that Amazon ECS creates for this Amazon ECS service. This must be unique within the Cloud Map namespace. The name can contain up to 64 characters. The name can include lowercase letters, numbers, underscores (\_), and hyphens (-). The name can't start with a hyphen.<br>If the `discoveryName` isn't specified, the port mapping name from the task definition is used in `portName.namespace`. |
| `clientAliases` | list<[ServiceConnectClientAlias](shapes-3.md#serviceconnectclientalias)> | no |  | The list of client aliases for this Service Connect service. You use these to assign names that can be used by client applications. The maximum number of client aliases that you can have in this list is 1.<br>Each alias ("endpoint") is a fully-qualified name and port number that other Amazon ECS tasks ("clients") can use to connect to this service.<br>Each name and port mapping must be unique within the namespace.<br>For each `ServiceConnectService`, you must provide at least one `clientAlias` with one `port`. |
| `ingressPortOverride` | integer | no | range 0..65535 | The port number for the Service Connect proxy to listen on.<br>Use the value of this field to bypass the proxy for traffic on the port number specified in the named `portMapping` in the task definition of this application, and then use it in your VPC security groups to allow traffic into the proxy for this Amazon ECS service.<br>In `awsvpc` mode and Fargate, the default value is the container port number. The container port number is in the `portMapping` in the task definition. In bridge mode, the default value is the ephemeral port of the Service Connect proxy. |
| `timeout` | [TimeoutConfiguration](shapes-3.md#timeoutconfiguration) | no |  | A reference to an object that represents the configured timeouts for Service Connect. |
| `tls` | [ServiceConnectTlsConfiguration](shapes-3.md#serviceconnecttlsconfiguration) | no |  | A reference to an object that represents a Transport Layer Security (TLS) configuration. |

### ServiceConnectServiceResource

- Kind: structure
- The Service Connect resource. Each configuration maps a discovery name to a Cloud Map service name. The data is stored in Cloud Map as part of the Service Connect configuration for each discovery name of this Amazon ECS service.<br>A task can resolve the `dnsName` for each of the `clientAliases` of a service. However a task can't resolve the discovery names. If you want to connect to a service, refer to the `ServiceConnectConfiguration` of that service for the list of `clientAliases` that you can use.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `discoveryName` | string | no |  | The discovery name of this Service Connect resource.<br>The `discoveryName` is the name of the new Cloud Map service that Amazon ECS creates for this Amazon ECS service. This must be unique within the Cloud Map namespace. The name can contain up to 64 characters. The name can include lowercase letters, numbers, underscores (\_), and hyphens (-). The name can't start with a hyphen.<br>If the `discoveryName` isn't specified, the port mapping name from the task definition is used in `portName.namespace`. |
| `discoveryArn` | string | no |  | The Amazon Resource Name (ARN) for the service in Cloud Map that matches the discovery name for this Service Connect resource. You can use this ARN in other integrations with Cloud Map. However, Service Connect can't ensure connectivity outside of Amazon ECS. |

### ServiceConnectTestTrafficHeaderMatchRules

- Kind: structure
- The header matching rules for test traffic routing in Amazon ECS blue/green deployments. These rules determine how incoming requests are matched based on HTTP headers to route test traffic to the new service revision.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `exact` | string | yes |  | The exact value that the HTTP header must match for the test traffic routing rule to apply. This provides precise control over which requests are routed to the new service revision during blue/green deployments. |

### ServiceConnectTestTrafficHeaderRules

- Kind: structure
- The HTTP header rules used to identify and route test traffic during Amazon ECS blue/green deployments. These rules specify which HTTP headers to examine and what values to match for routing decisions.<br>For more information, see [Service Connect for Amazon ECS blue/green deployments](https://docs.aws.amazon.com/AmazonECS/latest/developerguide/service-connect-blue-green.html) in the Amazon Elastic Container Service Developer Guide.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `name` | string | yes |  | The name of the HTTP header to examine for test traffic routing. Common examples include custom headers like `X-Test-Version` or `X-Canary-Request` that can be used to identify test traffic. |
| `value` | [ServiceConnectTestTrafficHeaderMatchRules](shapes-3.md#serviceconnecttesttrafficheadermatchrules) | no |  | The header value matching configuration that determines how the HTTP header value is evaluated for test traffic routing decisions. |

### ServiceConnectTestTrafficRules

- Kind: structure
- The test traffic routing configuration for Amazon ECS blue/green deployments. This configuration allows you to define rules for routing specific traffic to the new service revision during the deployment process, allowing for safe testing before full production traffic shift.<br>For more information, see [Service Connect for Amazon ECS blue/green deployments](https://docs.aws.amazon.com/AmazonECS/latest/developerguide/service-connect-blue-green.html) in the Amazon Elastic Container Service Developer Guide.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `header` | [ServiceConnectTestTrafficHeaderRules](shapes-3.md#serviceconnecttesttrafficheaderrules) | yes |  | The HTTP header-based routing rules that determine which requests should be routed to the new service version during blue/green deployment testing. These rules provide fine-grained control over test traffic routing based on request headers. |

### ServiceConnectTlsCertificateAuthority

- Kind: structure
- The certificate root authority that secures your service.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `awsPcaAuthorityArn` | string | no |  | The ARN of the Amazon Web Services Private Certificate Authority certificate. |

### ServiceConnectTlsConfiguration

- Kind: structure
- The key that encrypts and decrypts your resources for Service Connect TLS.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `issuerCertificateAuthority` | [ServiceConnectTlsCertificateAuthority](shapes-3.md#serviceconnecttlscertificateauthority) | yes |  | The signer certificate authority. |
| `kmsKey` | string | no |  | The Amazon Web Services Key Management Service key. |
| `roleArn` | string | no |  | The Amazon Resource Name (ARN) of the IAM role that's associated with the Service Connect TLS. |

### ServiceCurrentRevisionSummary

- Kind: structure
- The summary of the current service revision configuration

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `arn` | string | no |  | The ARN of the current service revision. |
| `requestedTaskCount` | integer | no | model default `0` | The number of requested tasks in the current service revision |
| `runningTaskCount` | integer | no | model default `0` | The number of running tasks of the current service revision |
| `pendingTaskCount` | integer | no | model default `0` | The number of pending tasks in the current service revision |

### ServiceDeployment

- Kind: structure
- Information about the service deployment.<br>Service deployments provide a comprehensive view of your deployments. For information about service deployments, see [View service history using Amazon ECS service deployments](https://docs.aws.amazon.com/AmazonECS/latest/developerguide/service-deployment.html) in the Amazon Elastic Container Service Developer Guide .

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `serviceDeploymentArn` | string | no |  | The ARN of the service deployment. |
| `serviceArn` | string | no |  | The ARN of the service for this service deployment. |
| `clusterArn` | string | no |  | The ARN of the cluster that hosts the service. |
| `createdAt` | timestamp | no |  | The time the service deployment was created. The format is yyyy-MM-dd HH:mm:ss.SSSSSS. |
| `startedAt` | timestamp | no |  | The time the service deployment statred. The format is yyyy-MM-dd HH:mm:ss.SSSSSS. |
| `finishedAt` | timestamp | no |  | The time the service deployment finished. The format is yyyy-MM-dd HH:mm:ss.SSSSSS. |
| `stoppedAt` | timestamp | no |  | The time the service deployment stopped. The format is yyyy-MM-dd HH:mm:ss.SSSSSS.<br>The service deployment stops when any of the following actions happen:<br>- A user manually stops the deployment<br>- The rollback option is not in use for the failure detection mechanism (the circuit breaker or alarm-based) and the service fails. |
| `updatedAt` | timestamp | no |  | The time that the service deployment was last updated. The format is yyyy-MM-dd HH:mm:ss.SSSSSS. |
| `sourceServiceRevisions` | list<[ServiceRevisionSummary](shapes-3.md#servicerevisionsummary)> | no |  | The currently deployed workload configuration. |
| `targetServiceRevision` | [ServiceRevisionSummary](shapes-3.md#servicerevisionsummary) | no |  | The workload configuration being deployed. |
| `status` | [ServiceDeploymentStatus](shapes-3.md#servicedeploymentstatus) | no |  | The service deployment state. |
| `statusReason` | string | no |  | Information about why the service deployment is in the current status. For example, the circuit breaker detected a failure. |
| `lifecycleStage` | [ServiceDeploymentLifecycleStage](shapes-3.md#servicedeploymentlifecyclestage) | no |  | The current lifecycle stage of the deployment. Possible values include:<br>- RECONCILE_SERVICE<br>The reconciliation stage that only happens when you start a new service deployment with more than 1 service revision in an ACTIVE state.<br>- PRE_SCALE_UP<br>The green service revision has not started. The blue service revision is handling 100% of the production traffic. There is no test traffic.<br>- SCALE_UP<br>The stage when the green service revision scales up to 100% and launches new tasks. The green service revision is not serving any traffic at this point.<br>- POST_SCALE_UP<br>The green service revision has started. The blue service revision is handling 100% of the production traffic. There is no test traffic.<br>- TEST_TRAFFIC_SHIFT<br>The blue and green service revisions are running. The blue service revision handles 100% of the production traffic. The green service revision is migrating from 0% to 100% of test traffic.<br>- POST_TEST_TRAFFIC_SHIFT<br>The test traffic shift is complete. The green service revision handles 100% of the test traffic.<br>- PRE_PRODUCTION_TRAFFIC_SHIFT<br>Occurs before production traffic shift. For linear and canary deployments, this stage is invoked before every traffic shift step.<br>- PRODUCTION_TRAFFIC_SHIFT<br>Production traffic is shifting to the green service revision. The green service revision is migrating from 0% to 100% of production traffic. For linear and canary deployments, this stage is invoked at every traffic shift step.<br>- POST_PRODUCTION_TRAFFIC_SHIFT<br>The production traffic shift is complete.<br>- BAKE_TIME<br>The stage when both blue and green service revisions are running simultaneously after the production traffic has shifted.<br>- CLEAN_UP<br>The stage when the blue service revision has completely scaled down to 0 running tasks. The green service revision is now the production service revision after this stage. |
| `lifecycleHookDetails` | list<[DeploymentLifecycleHookDetail](shapes-1.md#deploymentlifecyclehookdetail)> | no |  | The details of the lifecycle hooks for the current service deployment. |
| `deploymentConfiguration` | [DeploymentConfiguration](shapes-3.md#deploymentconfiguration) | no |  |  |
| `rollback` | [Rollback](shapes-2.md#rollback) | no |  | The rollback options the service deployment uses when the deployment fails. |
| `deploymentCircuitBreaker` | [ServiceDeploymentCircuitBreaker](shapes-3.md#servicedeploymentcircuitbreaker) | no |  | The circuit breaker configuration that determines a service deployment failed. |
| `alarms` | [ServiceDeploymentAlarms](shapes-3.md#servicedeploymentalarms) | no |  | The CloudWatch alarms that determine when a service deployment fails. |

### ServiceDeploymentAlarms

- Kind: structure
- The CloudWatch alarms used to determine a service deployment failed.<br>Amazon ECS considers the service deployment as failed when any of the alarms move to the `ALARM` state. For more information, see [How CloudWatch alarms detect Amazon ECS deployment failures](https://docs.aws.amazon.com/AmazonECS/latest/developerguide/deployment-alarm-failure.html) in the Amazon ECS Developer Guide.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `status` | [ServiceDeploymentRollbackMonitorsStatus](shapes-3.md#servicedeploymentrollbackmonitorsstatus) | no |  | The status of the alarms check. Amazon ECS is not using alarms for service deployment failures when the status is `DISABLED`. |
| `alarmNames` | list<string> | no |  | The name of the CloudWatch alarms that determine when a service deployment failed. A "," separates the alarms. |
| `triggeredAlarmNames` | list<string> | no |  | One or more CloudWatch alarm names that have been triggered during the service deployment. A "," separates the alarm names. |

### ServiceDeploymentBrief

- Kind: structure
- The service deployment properties that are retured when you call `ListServiceDeployments`.<br>This provides a high-level overview of the service deployment.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `serviceDeploymentArn` | string | no |  | The ARN of the service deployment. |
| `serviceArn` | string | no |  | The ARN of the service for this service deployment. |
| `clusterArn` | string | no |  | The ARN of the cluster that hosts the service. |
| `startedAt` | timestamp | no |  | The time that the service deployment statred. The format is yyyy-MM-dd HH:mm:ss.SSSSSS. |
| `createdAt` | timestamp | no |  | The time that the service deployment was created. The format is yyyy-MM-dd HH:mm:ss.SSSSSS. |
| `finishedAt` | timestamp | no |  | The time that the service deployment completed. The format is yyyy-MM-dd HH:mm:ss.SSSSSS. |
| `targetServiceRevisionArn` | string | no |  | The ARN of the service revision being deplyed. |
| `status` | [ServiceDeploymentStatus](shapes-3.md#servicedeploymentstatus) | no |  | The status of the service deployment |
| `statusReason` | string | no |  | Information about why the service deployment is in the current status. For example, the circuit breaker detected a deployment failure. |

### ServiceDeploymentCircuitBreaker

- Kind: structure
- Information about the circuit breaker used to determine when a service deployment has failed.<br>The deployment circuit breaker is the rolling update mechanism that determines if the tasks reach a steady state. The deployment circuit breaker has an option that will automatically roll back a failed deployment to the last cpompleted service revision. For more information, see [How the Amazon ECS deployment circuit breaker detects failures](https://docs.aws.amazon.com/AmazonECS/latest/developerguide/deployment-circuit-breaker.html) in the Amazon ECS Developer Guide.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `status` | [ServiceDeploymentRollbackMonitorsStatus](shapes-3.md#servicedeploymentrollbackmonitorsstatus) | no |  | The circuit breaker status. Amazon ECS is not using the circuit breaker for service deployment failures when the status is `DISABLED`. |
| `failureCount` | integer | no | model default `0` | The number of times the circuit breaker detected a service deploymeny failure. |
| `threshold` | integer | no | model default `0` | The threshhold which determines that the service deployment failed.<br>The deployment circuit breaker calculates the threshold value, and then uses the value to determine when to move the deployment to a FAILED state. The deployment circuit breaker has a minimum threshold of 3 and a maximum threshold of 200. and uses the values in the following formula to determine the deployment failure.<br>`0.5 * desired task count` |

### ServiceDeploymentLifecycleStage

- Kind: enum

| Value | Description |
|---|---|
| `RECONCILE_SERVICE` |  |
| `PRE_SCALE_UP` |  |
| `SCALE_UP` |  |
| `POST_SCALE_UP` |  |
| `TEST_TRAFFIC_SHIFT` |  |
| `POST_TEST_TRAFFIC_SHIFT` |  |
| `PRODUCTION_TRAFFIC_SHIFT` |  |
| `POST_PRODUCTION_TRAFFIC_SHIFT` |  |
| `BAKE_TIME` |  |
| `CLEAN_UP` |  |

### ServiceDeploymentNotFoundException

- Kind: structure (error, client)
- The service deploy ARN that you specified in the `ContinueServiceDeployment` doesn't exist. You can use `ListServiceDeployments` to retrieve the service deployment ARNs.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `message` | string | no |  | Message that describes the cause of the exception. |

### ServiceDeploymentRollbackMonitorsStatus

- Kind: enum

| Value | Description |
|---|---|
| `TRIGGERED` |  |
| `MONITORING` |  |
| `MONITORING_COMPLETE` |  |
| `DISABLED` |  |

### ServiceDeploymentStatus

- Kind: enum

| Value | Description |
|---|---|
| `PENDING` |  |
| `SUCCESSFUL` |  |
| `STOPPED` |  |
| `STOP_REQUESTED` |  |
| `IN_PROGRESS` |  |
| `ROLLBACK_REQUESTED` |  |
| `ROLLBACK_IN_PROGRESS` |  |
| `ROLLBACK_SUCCESSFUL` |  |
| `ROLLBACK_FAILED` |  |

### ServiceEvent

- Kind: structure
- The details for an event that's associated with a service.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `id` | string | no |  | The ID string for the event. |
| `createdAt` | timestamp | no |  | The Unix timestamp for the time when the event was triggered. |
| `message` | string | no |  | The event message. |

### ServiceField

- Kind: enum

| Value | Description |
|---|---|
| `TAGS` |  |

### ServiceManagedEBSVolumeConfiguration

- Kind: structure
- The configuration for the Amazon EBS volume that Amazon ECS creates and manages on your behalf. These settings are used to create each Amazon EBS volume, with one volume created for each task in the service. For information about the supported launch types and operating systems, see [Supported operating systems and launch types](https://docs.aws.amazon.com/AmazonECS/latest/developerguide/ebs-volumes.html#ebs-volumes-configuration) in the Amazon Elastic Container Service Developer Guide.<br>Many of these parameters map 1:1 with the Amazon EBS `CreateVolume` API request parameters.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `encrypted` | boolean | no |  | Indicates whether the volume should be encrypted. If you turn on Region-level Amazon EBS encryption by default but set this value as `false`, the setting is overridden and the volume is encrypted with the KMS key specified for Amazon EBS encryption by default. This parameter maps 1:1 with the `Encrypted` parameter of the [CreateVolume API](https://docs.aws.amazon.com/AWSEC2/latest/APIReference/API_CreateVolume.html) in the Amazon EC2 API Reference. |
| `kmsKeyId` | string | no |  | The Amazon Resource Name (ARN) identifier of the Amazon Web Services Key Management Service key to use for Amazon EBS encryption. When a key is specified using this parameter, it overrides Amazon EBS default encryption or any KMS key that you specified for cluster-level managed storage encryption. This parameter maps 1:1 with the `KmsKeyId` parameter of the [CreateVolume API](https://docs.aws.amazon.com/AWSEC2/latest/APIReference/API_CreateVolume.html) in the Amazon EC2 API Reference. For more information about encrypting Amazon EBS volumes attached to tasks, see [Encrypt data stored in Amazon EBS volumes attached to Amazon ECS tasks](https://docs.aws.amazon.com/AmazonECS/latest/developerguide/ebs-kms-encryption.html).<br>Important:<br>Amazon Web Services authenticates the Amazon Web Services Key Management Service key asynchronously. Therefore, if you specify an ID, alias, or ARN that is invalid, the action can appear to complete, but eventually fails. |
| `volumeType` | string | no |  | The volume type. This parameter maps 1:1 with the `VolumeType` parameter of the [CreateVolume API](https://docs.aws.amazon.com/AWSEC2/latest/APIReference/API_CreateVolume.html) in the Amazon EC2 API Reference. For more information, see [Amazon EBS volume types](https://docs.aws.amazon.com/AWSEC2/latest/UserGuide/ebs-volume-types.html) in the Amazon EC2 User Guide.<br>The following are the supported volume types.<br>- General Purpose SSD: `gp2`\|`gp3`<br>- Provisioned IOPS SSD: `io1`\|`io2`<br>- Throughput Optimized HDD: `st1`<br>- Cold HDD: `sc1`<br>- Magnetic: `standard`<br>Note:<br>The magnetic volume type is not supported on Fargate. |
| `sizeInGiB` | integer | no |  | The size of the volume in GiB. You must specify either a volume size or a snapshot ID. If you specify a snapshot ID, the snapshot size is used for the volume size by default. You can optionally specify a volume size greater than or equal to the snapshot size. This parameter maps 1:1 with the `Size` parameter of the [CreateVolume API](https://docs.aws.amazon.com/AWSEC2/latest/APIReference/API_CreateVolume.html) in the Amazon EC2 API Reference.<br>The following are the supported volume size values for each volume type.<br>- `gp2` and `gp3`: 1-16,384<br>- `io1` and `io2`: 4-16,384<br>- `st1` and `sc1`: 125-16,384<br>- `standard`: 1-1,024 |
| `snapshotId` | string | no |  | The snapshot that Amazon ECS uses to create volumes for attachment to tasks maintained by the service. You must specify either `snapshotId` or `sizeInGiB` in your volume configuration. This parameter maps 1:1 with the `SnapshotId` parameter of the [CreateVolume API](https://docs.aws.amazon.com/AWSEC2/latest/APIReference/API_CreateVolume.html) in the Amazon EC2 API Reference. |
| `volumeInitializationRate` | integer | no |  | The rate, in MiB/s, at which data is fetched from a snapshot of an existing EBS volume to create new volumes for attachment to the tasks maintained by the service. This property can be specified only if you specify a `snapshotId`. For more information, see [Initialize Amazon EBS volumes](https://docs.aws.amazon.com/ebs/latest/userguide/initalize-volume.html) in the Amazon EBS User Guide. |
| `iops` | integer | no |  | The number of I/O operations per second (IOPS). For `gp3`, `io1`, and `io2` volumes, this represents the number of IOPS that are provisioned for the volume. For `gp2` volumes, this represents the baseline performance of the volume and the rate at which the volume accumulates I/O credits for bursting.<br>The following are the supported values for each volume type.<br>- `gp3`: 3,000 - 16,000 IOPS<br>- `io1`: 100 - 64,000 IOPS<br>- `io2`: 100 - 256,000 IOPS<br>This parameter is required for `io1` and `io2` volume types. The default for `gp3` volumes is `3,000 IOPS`. This parameter is not supported for `st1`, `sc1`, or `standard` volume types.<br>This parameter maps 1:1 with the `Iops` parameter of the [CreateVolume API](https://docs.aws.amazon.com/AWSEC2/latest/APIReference/API_CreateVolume.html) in the Amazon EC2 API Reference. |
| `throughput` | integer | no |  | The throughput to provision for a volume, in MiB/s, with a maximum of 1,000 MiB/s. This parameter maps 1:1 with the `Throughput` parameter of the [CreateVolume API](https://docs.aws.amazon.com/AWSEC2/latest/APIReference/API_CreateVolume.html) in the Amazon EC2 API Reference.<br>Important:<br>This parameter is only supported for the `gp3` volume type. |
| `tagSpecifications` | list<[EBSTagSpecification](shapes-3.md#ebstagspecification)> | no |  | The tags to apply to the volume. Amazon ECS applies service-managed tags by default. This parameter maps 1:1 with the `TagSpecifications.N` parameter of the [CreateVolume API](https://docs.aws.amazon.com/AWSEC2/latest/APIReference/API_CreateVolume.html) in the Amazon EC2 API Reference. |
| `roleArn` | string | yes |  | The ARN of the IAM role to associate with this volume. This is the Amazon ECS infrastructure IAM role that is used to manage your Amazon Web Services infrastructure. We recommend using the Amazon ECS-managed `AmazonECSInfrastructureRolePolicyForVolumes` IAM policy with this role. For more information, see [Amazon ECS infrastructure IAM role](https://docs.aws.amazon.com/AmazonECS/latest/developerguide/infrastructure_IAM_role.html) in the Amazon ECS Developer Guide. |
| `filesystemType` | [TaskFilesystemType](shapes-3.md#taskfilesystemtype) | no |  | The filesystem type for the volume. For volumes created from a snapshot, you must specify the same filesystem type that the volume was using when the snapshot was created. If there is a filesystem type mismatch, the tasks will fail to start.<br>The available Linux filesystem types are `ext3`, `ext4`, and `xfs`. If no value is specified, the `xfs` filesystem type is used by default.<br>The available Windows filesystem types are `NTFS`. |

### ServiceNotActiveException

- Kind: structure (error, client)
- The specified service isn't active. You can't update a service that's inactive. If you have previously deleted a service, you can re-create it with [CreateService](https://docs.aws.amazon.com/AmazonECS/latest/APIReference/API_CreateService.html).

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `message` | string | no |  | Message that describes the cause of the exception. |

### ServiceNotFoundException

- Kind: structure (error, client)
- The specified service wasn't found. You can view your available services with [ListServices](https://docs.aws.amazon.com/AmazonECS/latest/APIReference/API_ListServices.html). Amazon ECS services are cluster specific and Region specific.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `message` | string | no |  | Message that describes the cause of the exception. |

### ServiceRegistry

- Kind: structure
- The details for the service registry.<br>Each service may be associated with one service registry. Multiple service registries for each service are not supported.<br>When you add, update, or remove the service registries configuration, Amazon ECS starts a new deployment. New tasks are registered and deregistered to the updated service registry configuration.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `registryArn` | string | no |  | The Amazon Resource Name (ARN) of the service registry. The currently supported service registry is Cloud Map. For more information, see [CreateService](https://docs.aws.amazon.com/cloud-map/latest/api/API_CreateService.html). |
| `port` | integer | no |  | The port value used if your service discovery service specified an SRV record. This field might be used if both the `awsvpc` network mode and SRV records are used. |
| `containerName` | string | no |  | The container name value to be used for your service discovery service. It's already specified in the task definition. If the task definition that your service task specifies uses the `bridge` or `host` network mode, you must specify a `containerName` and `containerPort` combination from the task definition. If the task definition that your service task specifies uses the `awsvpc` network mode and a type SRV DNS record is used, you must specify either a `containerName` and `containerPort` combination or a `port` value. However, you can't specify both. |
| `containerPort` | integer | no |  | The port value to be used for your service discovery service. It's already specified in the task definition. If the task definition your service task specifies uses the `bridge` or `host` network mode, you must specify a `containerName` and `containerPort` combination from the task definition. If the task definition your service task specifies uses the `awsvpc` network mode and a type SRV DNS record is used, you must specify either a `containerName` and `containerPort` combination or a `port` value. However, you can't specify both. |

### ServiceRevisionCleanup

- Kind: enum
- The time when Amazon ECS removes the source revisions' tasks relative to deployment completion. When set to `BLOCKING`, Amazon ECS removes the previous tasks before completing the deployment. When set to `DEFERRED`, Amazon ECS completes the deployment first and removes the previous tasks in the background.

| Value | Description |
|---|---|
| `BLOCKING` |  |
| `DEFERRED` |  |

### ServiceRevisionLoadBalancer

- Kind: structure
- The resolved load balancer configuration for a service revision. This includes information about which target groups serve traffic and which listener rules direct traffic to them.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `targetGroupArn` | string | no |  | The Amazon Resource Name (ARN) of the target group associated with the service revision. |
| `productionListenerRule` | string | no |  | The Amazon Resource Name (ARN) of the production listener rule or listener that directs traffic to the target group associated with the service revision. |

### ServiceRevisionOverrides

- Kind: structure
- Contains the runtime overrides that Amazon ECS automatically applies to a service revision when the effective runtime configuration differs from the task definition. This value is read-only.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `runtimePlatform` | [RuntimePlatformOverride](shapes-2.md#runtimeplatformoverride) | no |  | The runtime platform override that Amazon ECS automatically applies to the service revision. You can't set this value. |

### ServiceRevisionSummary

- Kind: structure
- The information about the number of requested, pending, and running tasks for a service revision.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `arn` | string | no |  | The ARN of the service revision. |
| `requestedTaskCount` | integer | no | model default `0` | The number of requested tasks for the service revision. |
| `runningTaskCount` | integer | no | model default `0` | The number of running tasks for the service revision. |
| `pendingTaskCount` | integer | no | model default `0` | The number of pending tasks for the service revision. |
| `requestedTestTrafficWeight` | double | no |  | The percentage of test traffic that is directed to this service revision. This value represents a snapshot of the traffic distribution and may not reflect real-time changes during active deployments. Valid values are 0.0 to 100.0. |
| `requestedProductionTrafficWeight` | double | no |  | The percentage of production traffic that is directed to this service revision. This value represents a snapshot of the traffic distribution and may not reflect real-time changes during active deployments. Valid values are 0.0 to 100.0. |

### ServiceRevisionVpcLatticeConfiguration

- Kind: structure
- The resolved VPC Lattice configuration for a service revision. This includes information about which target groups serve traffic and which listener rules direct traffic to them.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `targetGroupArn` | string | no |  | The Amazon Resource Name (ARN) of the target group associated with the service revision. |
| `productionListenerRule` | string | no |  | The Amazon Resource Name (ARN) of the production listener rule or listener that directs traffic to the target group associated with the service revision. |

### ServiceVolumeConfiguration

- Kind: structure
- The configuration for a volume specified in the task definition as a volume that is configured at launch time. Currently, the only supported volume type is an Amazon EBS volume.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `name` | string | yes |  | The name of the volume. This value must match the volume name from the `Volume` object in the task definition. |
| `managedEBSVolume` | [ServiceManagedEBSVolumeConfiguration](shapes-3.md#servicemanagedebsvolumeconfiguration) | no |  | The configuration for the Amazon EBS volume that Amazon ECS creates and manages on your behalf. These settings are used to create each Amazon EBS volume, with one volume created for each task in the service. The Amazon EBS volumes are visible in your account in the Amazon EC2 console once they are created. |

### Session

- Kind: structure
- The details for the execute command session.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `sessionId` | string | no |  | The ID of the execute command session. |
| `streamUrl` | string | no |  | A URL to the managed agent on the container that the SSM Session Manager client uses to send commands and receive output from the container. |
| `tokenValue` | string | no | sensitive | An encrypted token value containing session and caller information. It's used to authenticate the connection to the container. |

### Setting

- Kind: structure
- The current account setting for a resource.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `name` | [SettingName](shapes-3.md#settingname) | no |  | The Amazon ECS resource name. |
| `value` | string | no |  | Determines whether the account setting is on or off for the specified resource. |
| `principalArn` | string | no |  | The ARN of the principal. It can be a user, role, or the root user. If this field is omitted, the authenticated user is assumed. |
| `type` | [SettingType](shapes-3.md#settingtype) | no |  | Indicates whether Amazon Web Services manages the account setting, or if the user manages it.<br>`aws_managed` account settings are read-only, as Amazon Web Services manages such on the customer's behalf. Currently, the `guardDutyActivate` account setting is the only one Amazon Web Services manages. |

### SettingName

- Kind: enum

| Value | Description |
|---|---|
| `serviceLongArnFormat` |  |
| `taskLongArnFormat` |  |
| `containerInstanceLongArnFormat` |  |
| `awsvpcTrunking` |  |
| `containerInsights` |  |
| `fargateFIPSMode` |  |
| `tagResourceAuthorization` |  |
| `fargateTaskRetirementWaitPeriod` |  |
| `guardDutyActivate` |  |
| `defaultLogDriverMode` |  |
| `fargateEventWindows` |  |

### SettingType

- Kind: enum

| Value | Description |
|---|---|
| `user` |  |
| `aws_managed` |  |

### SharingStrategy

- Kind: union
- The strategy that a container uses to share a GPU with other containers. Specify exactly one member.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `nvidiaMps` | [NvidiaMpsAllocation](shapes-2.md#nvidiampsallocation) | no |  | Shares a GPU between containers by using NVIDIA Multi-Process Service (MPS). You specify the GPU memory to allocate to the container and, optionally, the maximum percentage of the GPU's compute capacity that the container can use. |

### SortOrder

- Kind: enum

| Value | Description |
|---|---|
| `ASC` |  |
| `DESC` |  |

### StabilityStatus

- Kind: enum

| Value | Description |
|---|---|
| `STEADY_STATE` |  |
| `STABILIZING` |  |

### StopServiceDeploymentStopType

- Kind: enum

| Value | Description |
|---|---|
| `ABORT` |  |
| `ROLLBACK` |  |

### SystemControl

- Kind: structure
- A list of namespaced kernel parameters to set in the container. This parameter maps to `Sysctls` in the docker container create command and the `--sysctl` option to docker run. For example, you can configure `net.ipv4.tcp_keepalive_time` setting to maintain longer lived connections.<br>We don't recommend that you specify network-related `systemControls` parameters for multiple containers in a single task that also uses either the `awsvpc` or `host` network mode. Doing this has the following disadvantages:<br>- For tasks that use the `awsvpc` network mode including Fargate, if you set `systemControls` for any container, it applies to all containers in the task. If you set different `systemControls` for multiple containers in a single task, the container that's started last determines which `systemControls` take effect.<br>- For tasks that use the `host` network mode, the network namespace `systemControls` aren't supported.<br>If you're setting an IPC resource namespace to use for the containers in the task, the following conditions apply to your system controls. For more information, see [IPC mode](https://docs.aws.amazon.com/AmazonECS/latest/developerguide/task_definition_parameters.html#task_definition_ipcmode).<br>- For tasks that use the `host` IPC mode, IPC namespace `systemControls` aren't supported.<br>- For tasks that use the `task` IPC mode, IPC namespace `systemControls` values apply to all containers within a task.<br>Note:<br>This parameter is not supported for Windows containers.<br>Note:<br>This parameter is only supported for tasks that are hosted on Fargate if the tasks are using platform version `1.4.0` or later (Linux). This isn't supported for Windows containers on Fargate.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `namespace` | string | no |  | The namespaced kernel parameter to set a `value` for. |
| `value` | string | no |  | The namespaced kernel parameter to set a `value` for.<br>Valid IPC namespace values: `"kernel.msgmax" \| "kernel.msgmnb" \| "kernel.msgmni" \| "kernel.sem" \| "kernel.shmall" \| "kernel.shmmax" \| "kernel.shmmni" \| "kernel.shm_rmid_forced"`, and `Sysctls` that start with `"fs.mqueue.*"`<br>Valid network namespace values: `Sysctls` that start with `"net.*"`. Only namespaced `Sysctls` that exist within the container starting with "net.\* are accepted.<br>All of these values are supported by Fargate. |

### Tag

- Kind: structure
- The metadata that you apply to a resource to help you categorize and organize them. Each tag consists of a key and an optional value. You define them.<br>The following basic restrictions apply to tags:<br>- Maximum number of tags per resource - 50<br>- For each resource, each tag key must be unique, and each tag key can have only one value.<br>- Maximum key length - 128 Unicode characters in UTF-8<br>- Maximum value length - 256 Unicode characters in UTF-8<br>- If your tagging schema is used across multiple services and resources, remember that other services may have restrictions on allowed characters. Generally allowed characters are: letters, numbers, and spaces representable in UTF-8, and the following characters: + - = . \_ : / @.<br>- Tag keys and values are case-sensitive.<br>- Do not use `aws:`, `AWS:`, or any upper or lowercase combination of such as a prefix for either keys or values as it is reserved for Amazon Web Services use. You cannot edit or delete tag keys or values with this prefix. Tags with this prefix do not count against your tags per resource limit.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `key` | string | no | length 1..128; pattern `^([\p{L}\p{Z}\p{N}_.:/=+\-@]*)$` | One part of a key-value pair that make up a tag. A `key` is a general label that acts like a category for more specific tag values. |
| `value` | string | no | length 0..256; pattern `^([\p{L}\p{Z}\p{N}_.:/=+\-@]*)$` | The optional part of a key-value pair that make up a tag. A `value` acts as a descriptor within a tag category (key). |

### TargetNotConnectedException

- Kind: structure (error, client)
- The execute command cannot run. This error can be caused by any of the following configuration issues:<br>- Incorrect IAM permissions<br>- The SSM agent is not installed or is not running<br>- There is an interface Amazon VPC endpoint for Amazon ECS, but there is not one for Systems Manager Session Manager<br>For information about how to troubleshoot the issues, see [Troubleshooting issues with ECS Exec](https://docs.aws.amazon.com/AmazonECS/latest/developerguide/ecs-exec.html) in the Amazon Elastic Container Service Developer Guide.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `message` | string | no |  | Message that describes the cause of the exception. |

### TargetNotFoundException

- Kind: structure (error, client)
- The specified target wasn't found. You can view your available container instances with [ListContainerInstances](https://docs.aws.amazon.com/AmazonECS/latest/APIReference/API_ListContainerInstances.html). Amazon ECS container instances are cluster-specific and Region-specific.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `message` | string | no |  | Message that describes the cause of the exception. |

### TargetType

- Kind: enum

| Value | Description |
|---|---|
| `container-instance` |  |

### Task

- Kind: structure
- Details on a task in a cluster.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `attachments` | list<[Attachment](shapes-2.md#attachment)> | no |  | The Elastic Network Adapter that's associated with the task if the task uses the `awsvpc` network mode. |
| `attributes` | list<[Attribute](shapes-3.md#attribute)> | no |  | The attributes of the task |
| `availabilityZone` | string | no |  | The Availability Zone for the task. |
| `capacityProviderName` | string | no |  | The capacity provider that's associated with the task. |
| `clusterArn` | string | no |  | The ARN of the cluster that hosts the task. |
| `connectivity` | [Connectivity](shapes-1.md#connectivity) | no |  | The connectivity status of a task. |
| `connectivityAt` | timestamp | no |  | The Unix timestamp for the time when the task last went into `CONNECTED` status. |
| `containerInstanceArn` | string | no |  | The ARN of the container instances that host the task. |
| `containers` | list<[Container](shapes-3.md#container)> | no |  | The containers that's associated with the task. |
| `cpu` | string | no |  | The number of CPU units used by the task as expressed in a task definition. It can be expressed as an integer using CPU units (for example, `1024`). It can also be expressed as a string using vCPUs (for example, `1 vCPU` or `1 vcpu`). String values are converted to an integer that indicates the CPU units when the task definition is registered.<br>If you're using the EC2 launch type or the external launch type, this field is optional. Supported values are between `128` CPU units (`0.125` vCPUs) and `196608` CPU units (`192` vCPUs). If you do not specify a value, the parameter is ignored.<br>This field is required for Fargate. For information about the valid values, see [Task size](https://docs.aws.amazon.com/AmazonECS/latest/developerguide/task_definition_parameters.html#task_size) in the Amazon Elastic Container Service Developer Guide. |
| `createdAt` | timestamp | no |  | The Unix timestamp for the time when the task was created. More specifically, it's for the time when the task entered the `PENDING` state. |
| `desiredStatus` | string | no |  | The desired status of the task. For more information, see [Task Lifecycle](https://docs.aws.amazon.com/AmazonECS/latest/developerguide/task-lifecycle.html). |
| `enableExecuteCommand` | boolean | no | model default `false` | Determines whether execute command functionality is turned on for this task. If `true`, execute command functionality is turned on all the containers in the task. |
| `executionStoppedAt` | timestamp | no |  | The Unix timestamp for the time when the task execution stopped. |
| `group` | string | no |  | The name of the task group that's associated with the task. |
| `healthStatus` | [HealthStatus](shapes-2.md#healthstatus) | no |  | The health status for the task. It's determined by the health of the essential containers in the task. If all essential containers in the task are reporting as `HEALTHY`, the task status also reports as `HEALTHY`. If any essential containers in the task are reporting as `UNHEALTHY` or `UNKNOWN`, the task status also reports as `UNHEALTHY` or `UNKNOWN`.<br>Note:<br>The Amazon ECS container agent doesn't monitor or report on Docker health checks that are embedded in a container image and not specified in the container definition. For example, this includes those specified in a parent image or from the image's Dockerfile. Health check parameters that are specified in a container definition override any Docker health checks that are found in the container image. |
| `inferenceAccelerators` | list<[InferenceAccelerator](shapes-2.md#inferenceaccelerator)> | no |  | The Elastic Inference accelerator that's associated with the task. |
| `lastStatus` | string | no |  | The last known status for the task. For more information, see [Task Lifecycle](https://docs.aws.amazon.com/AmazonECS/latest/developerguide/task-lifecycle.html). |
| `launchType` | [LaunchType](shapes-2.md#launchtype) | no |  | The infrastructure where your task runs on. For more information, see [Amazon ECS launch types](https://docs.aws.amazon.com/AmazonECS/latest/developerguide/launch_types.html) in the Amazon Elastic Container Service Developer Guide. |
| `memory` | string | no |  | The amount of memory (in MiB) that the task uses as expressed in a task definition. It can be expressed as an integer using MiB (for example, `1024`). If it's expressed as a string using GB (for example, `1GB` or `1 GB`), it's converted to an integer indicating the MiB when the task definition is registered.<br>If you use the EC2 launch type, this field is optional.<br>If you use the Fargate launch type, this field is required. You must use one of the following values. The value that you choose determines the range of supported values for the `cpu` parameter.<br>- 512 (0.5 GB), 1024 (1 GB), 2048 (2 GB) - Available `cpu` values: 256 (.25 vCPU)<br>- 1024 (1 GB), 2048 (2 GB), 3072 (3 GB), 4096 (4 GB) - Available `cpu` values: 512 (.5 vCPU)<br>- 2048 (2 GB), 3072 (3 GB), 4096 (4 GB), 5120 (5 GB), 6144 (6 GB), 7168 (7 GB), 8192 (8 GB) - Available `cpu` values: 1024 (1 vCPU)<br>- Between 4096 (4 GB) and 16384 (16 GB) in increments of 1024 (1 GB) - Available `cpu` values: 2048 (2 vCPU)<br>- Between 8192 (8 GB) and 30720 (30 GB) in increments of 1024 (1 GB) - Available `cpu` values: 4096 (4 vCPU)<br>- Between 16 GB and 60 GB in 4 GB increments - Available `cpu` values: 8192 (8 vCPU)<br>This option requires Linux platform `1.4.0` or later.<br>- Between 32GB and 120 GB in 8 GB increments - Available `cpu` values: 16384 (16 vCPU)<br>This option requires Linux platform `1.4.0` or later. |
| `overrides` | [TaskOverride](shapes-3.md#taskoverride) | no |  | One or more container overrides. |
| `platformVersion` | string | no |  | The platform version where your task runs on. A platform version is only specified for tasks that use the Fargate launch type. If you didn't specify one, the `LATEST` platform version is used. For more information, see [Fargate Platform Versions](https://docs.aws.amazon.com/AmazonECS/latest/developerguide/platform_versions.html) in the Amazon Elastic Container Service Developer Guide. |
| `platformFamily` | string | no |  | The operating system that your tasks are running on. A platform family is specified only for tasks that use the Fargate launch type.<br>All tasks that run as part of this service must use the same `platformFamily` value as the service (for example, `LINUX.`). |
| `pullStartedAt` | timestamp | no |  | The Unix timestamp for the time when the container image pull began. |
| `pullStoppedAt` | timestamp | no |  | The Unix timestamp for the time when the container image pull completed. |
| `startedAt` | timestamp | no |  | The Unix timestamp for the time when the task started. More specifically, it's for the time when the task transitioned from the `PENDING` state to the `RUNNING` state. |
| `startedBy` | string | no |  | The tag specified when a task is started. If an Amazon ECS service started the task, the `startedBy` parameter contains the deployment ID of that service. |
| `stopCode` | [TaskStopCode](shapes-3.md#taskstopcode) | no |  | The stop code indicating why a task was stopped. The `stoppedReason` might contain additional details.<br>For more information about stop code, see [Stopped tasks error codes](https://docs.aws.amazon.com/AmazonECS/latest/developerguide/stopped-task-error-codes.html) in the Amazon ECS Developer Guide. |
| `stoppedAt` | timestamp | no |  | The Unix timestamp for the time when the task was stopped. More specifically, it's for the time when the task transitioned from the `RUNNING` state to the `STOPPED` state. |
| `stoppedReason` | string | no |  | The reason that the task was stopped. |
| `stoppingAt` | timestamp | no |  | The Unix timestamp for the time when the task stops. More specifically, it's for the time when the task transitions from the `RUNNING` state to `STOPPING`. |
| `tags` | list<[Tag](shapes-3.md#tag)> | no | length 0..50 | The metadata that you apply to the task to help you categorize and organize the task. Each tag consists of a key and an optional value. You define both the key and value.<br>The following basic restrictions apply to tags:<br>- Maximum number of tags per resource - 50<br>- For each resource, each tag key must be unique, and each tag key can have only one value.<br>- Maximum key length - 128 Unicode characters in UTF-8<br>- Maximum value length - 256 Unicode characters in UTF-8<br>- If your tagging schema is used across multiple services and resources, remember that other services may have restrictions on allowed characters. Generally allowed characters are: letters, numbers, and spaces representable in UTF-8, and the following characters: + - = . \_ : / @.<br>- Tag keys and values are case-sensitive.<br>- Do not use `aws:`, `AWS:`, or any upper or lowercase combination of such as a prefix for either keys or values as it is reserved for Amazon Web Services use. You cannot edit or delete tag keys or values with this prefix. Tags with this prefix do not count against your tags per resource limit. |
| `taskArn` | string | no |  | The Amazon Resource Name (ARN) of the task. |
| `taskDefinitionArn` | string | no |  | The ARN of the task definition that creates the task. |
| `version` | long | no | model default `0` | The version counter for the task. Every time a task experiences a change that starts a CloudWatch event, the version counter is incremented. If you replicate your Amazon ECS task state with CloudWatch Events, you can compare the version of a task reported by the Amazon ECS API actions with the version reported in CloudWatch Events for the task (inside the `detail` object) to verify that the version in your event stream is current. |
| `ephemeralStorage` | [EphemeralStorage](shapes-1.md#ephemeralstorage) | no |  | The ephemeral storage settings for the task. |
| `fargateEphemeralStorage` | [TaskEphemeralStorage](shapes-3.md#taskephemeralstorage) | no |  | The Fargate ephemeral storage settings for the task. |
| `trustedExecutionSummary` | [TrustedExecutionSummary](shapes-3.md#trustedexecutionsummary) | no |  | A summary of the trusted execution configuration for the task, including the isolation mode. This is a read-only view of the configuration that was set on the task definition.<br>Note:<br>Trusted execution is supported only for Amazon ECS Managed Instances. |

### TaskDefinitionFamilyStatus

- Kind: enum

| Value | Description |
|---|---|
| `ACTIVE` |  |
| `INACTIVE` |  |
| `ALL` |  |

### TaskDefinitionField

- Kind: enum

| Value | Description |
|---|---|
| `TAGS` |  |

### TaskDefinitionPlacementConstraint

- Kind: structure
- The constraint on task placement in the task definition. For more information, see [Task placement constraints](https://docs.aws.amazon.com/AmazonECS/latest/developerguide/task-placement-constraints.html) in the Amazon Elastic Container Service Developer Guide.<br>Note:<br>Task placement constraints aren't supported for tasks run on Fargate.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `type` | [TaskDefinitionPlacementConstraintType](shapes-3.md#taskdefinitionplacementconstrainttype) | no |  | The type of constraint. The `MemberOf` constraint restricts selection to be from a group of valid candidates. |
| `expression` | string | no |  | A cluster query language expression to apply to the constraint. For more information, see [Cluster query language](https://docs.aws.amazon.com/AmazonECS/latest/developerguide/cluster-query-language.html) in the Amazon Elastic Container Service Developer Guide. |

### TaskDefinitionPlacementConstraintType

- Kind: enum

| Value | Description |
|---|---|
| `memberOf` |  |

### TaskDefinitionStatus

- Kind: enum

| Value | Description |
|---|---|
| `ACTIVE` |  |
| `INACTIVE` |  |
| `DELETE_IN_PROGRESS` |  |

### TaskEphemeralStorage

- Kind: structure
- The amount of ephemeral storage to allocate for the task.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `sizeInGiB` | integer | no | model default `0` | The total amount, in GiB, of the ephemeral storage to set for the task. The minimum supported value is `20` GiB and the maximum supported value is `200` GiB. |
| `kmsKeyId` | string | no |  | Specify an Key Management Service key ID to encrypt the ephemeral storage for the task. |

### TaskField

- Kind: enum

| Value | Description |
|---|---|
| `TAGS` |  |

### TaskFilesystemType

- Kind: enum

| Value | Description |
|---|---|
| `ext3` |  |
| `ext4` |  |
| `xfs` |  |
| `ntfs` |  |

### TaskManagedEBSVolumeConfiguration

- Kind: structure
- The configuration for the Amazon EBS volume that Amazon ECS creates and manages on your behalf. These settings are used to create each Amazon EBS volume, with one volume created for each task.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `encrypted` | boolean | no |  | Indicates whether the volume should be encrypted. If you turn on Region-level Amazon EBS encryption by default but set this value as `false`, the setting is overridden and the volume is encrypted with the KMS key specified for Amazon EBS encryption by default. This parameter maps 1:1 with the `Encrypted` parameter of the [CreateVolume API](https://docs.aws.amazon.com/AWSEC2/latest/APIReference/API_CreateVolume.html) in the Amazon EC2 API Reference. |
| `kmsKeyId` | string | no |  | The Amazon Resource Name (ARN) identifier of the Amazon Web Services Key Management Service key to use for Amazon EBS encryption. When a key is specified using this parameter, it overrides Amazon EBS default encryption or any KMS key that you specified for cluster-level managed storage encryption. This parameter maps 1:1 with the `KmsKeyId` parameter of the [CreateVolume API](https://docs.aws.amazon.com/AWSEC2/latest/APIReference/API_CreateVolume.html) in the Amazon EC2 API Reference. For more information about encrypting Amazon EBS volumes attached to a task, see [Encrypt data stored in Amazon EBS volumes attached to Amazon ECS tasks](https://docs.aws.amazon.com/AmazonECS/latest/developerguide/ebs-kms-encryption.html).<br>Important:<br>Amazon Web Services authenticates the Amazon Web Services Key Management Service key asynchronously. Therefore, if you specify an ID, alias, or ARN that is invalid, the action can appear to complete, but eventually fails. |
| `volumeType` | string | no |  | The volume type. This parameter maps 1:1 with the `VolumeType` parameter of the [CreateVolume API](https://docs.aws.amazon.com/AWSEC2/latest/APIReference/API_CreateVolume.html) in the Amazon EC2 API Reference. For more information, see [Amazon EBS volume types](https://docs.aws.amazon.com/AWSEC2/latest/UserGuide/ebs-volume-types.html) in the Amazon EC2 User Guide.<br>The following are the supported volume types.<br>- General Purpose SSD: `gp2`\|`gp3`<br>- Provisioned IOPS SSD: `io1`\|`io2`<br>- Throughput Optimized HDD: `st1`<br>- Cold HDD: `sc1`<br>- Magnetic: `standard`<br>Note:<br>The magnetic volume type is not supported on Fargate. |
| `sizeInGiB` | integer | no |  | The size of the volume in GiB. You must specify either a volume size or a snapshot ID. If you specify a snapshot ID, the snapshot size is used for the volume size by default. You can optionally specify a volume size greater than or equal to the snapshot size. This parameter maps 1:1 with the `Size` parameter of the [CreateVolume API](https://docs.aws.amazon.com/AWSEC2/latest/APIReference/API_CreateVolume.html) in the Amazon EC2 API Reference.<br>The following are the supported volume size values for each volume type.<br>- `gp2` and `gp3`: 1-16,384<br>- `io1` and `io2`: 4-16,384<br>- `st1` and `sc1`: 125-16,384<br>- `standard`: 1-1,024 |
| `snapshotId` | string | no |  | The snapshot that Amazon ECS uses to create the volume. You must specify either a snapshot ID or a volume size. This parameter maps 1:1 with the `SnapshotId` parameter of the [CreateVolume API](https://docs.aws.amazon.com/AWSEC2/latest/APIReference/API_CreateVolume.html) in the Amazon EC2 API Reference. |
| `volumeInitializationRate` | integer | no |  | The rate, in MiB/s, at which data is fetched from a snapshot of an existing Amazon EBS volume to create a new volume for attachment to the task. This property can be specified only if you specify a `snapshotId`. For more information, see [Initialize Amazon EBS volumes](https://docs.aws.amazon.com/ebs/latest/userguide/initalize-volume.html) in the Amazon EBS User Guide. |
| `iops` | integer | no |  | The number of I/O operations per second (IOPS). For `gp3`, `io1`, and `io2` volumes, this represents the number of IOPS that are provisioned for the volume. For `gp2` volumes, this represents the baseline performance of the volume and the rate at which the volume accumulates I/O credits for bursting.<br>The following are the supported values for each volume type.<br>- `gp3`: 3,000 - 16,000 IOPS<br>- `io1`: 100 - 64,000 IOPS<br>- `io2`: 100 - 256,000 IOPS<br>This parameter is required for `io1` and `io2` volume types. The default for `gp3` volumes is `3,000 IOPS`. This parameter is not supported for `st1`, `sc1`, or `standard` volume types.<br>This parameter maps 1:1 with the `Iops` parameter of the [CreateVolume API](https://docs.aws.amazon.com/AWSEC2/latest/APIReference/API_CreateVolume.html) in the Amazon EC2 API Reference. |
| `throughput` | integer | no |  | The throughput to provision for a volume, in MiB/s, with a maximum of 1,000 MiB/s. This parameter maps 1:1 with the `Throughput` parameter of the [CreateVolume API](https://docs.aws.amazon.com/AWSEC2/latest/APIReference/API_CreateVolume.html) in the Amazon EC2 API Reference.<br>Important:<br>This parameter is only supported for the `gp3` volume type. |
| `tagSpecifications` | list<[EBSTagSpecification](shapes-3.md#ebstagspecification)> | no |  | The tags to apply to the volume. Amazon ECS applies service-managed tags by default. This parameter maps 1:1 with the `TagSpecifications.N` parameter of the [CreateVolume API](https://docs.aws.amazon.com/AWSEC2/latest/APIReference/API_CreateVolume.html) in the Amazon EC2 API Reference. |
| `roleArn` | string | yes |  | The ARN of the IAM role to associate with this volume. This is the Amazon ECS infrastructure IAM role that is used to manage your Amazon Web Services infrastructure. We recommend using the Amazon ECS-managed `AmazonECSInfrastructureRolePolicyForVolumes` IAM policy with this role. For more information, see [Amazon ECS infrastructure IAM role](https://docs.aws.amazon.com/AmazonECS/latest/developerguide/infrastructure_IAM_role.html) in the Amazon ECS Developer Guide. |
| `terminationPolicy` | [TaskManagedEBSVolumeTerminationPolicy](shapes-3.md#taskmanagedebsvolumeterminationpolicy) | no |  | The termination policy for the volume when the task exits. This provides a way to control whether Amazon ECS terminates the Amazon EBS volume when the task stops. |
| `filesystemType` | [TaskFilesystemType](shapes-3.md#taskfilesystemtype) | no |  | The Linux filesystem type for the volume. For volumes created from a snapshot, you must specify the same filesystem type that the volume was using when the snapshot was created. If there is a filesystem type mismatch, the task will fail to start.<br>The available filesystem types are `ext3`, `ext4`, and `xfs`. If no value is specified, the `xfs` filesystem type is used by default. |

### TaskManagedEBSVolumeTerminationPolicy

- Kind: structure
- The termination policy for the Amazon EBS volume when the task exits. For more information, see [Amazon ECS volume termination policy](https://docs.aws.amazon.com/AmazonECS/latest/developerguide/ebs-volumes.html#ebs-volume-types).

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `deleteOnTermination` | boolean | yes |  | Indicates whether the volume should be deleted on when the task stops. If a value of `true` is specified, Amazon ECS deletes the Amazon EBS volume on your behalf when the task goes into the `STOPPED` state. If no value is specified, the default value is `true` is used. When set to `false`, Amazon ECS leaves the volume in your account. |

### TaskOverride

- Kind: structure
- The overrides that are associated with a task.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `containerOverrides` | list<[ContainerOverride](shapes-3.md#containeroverride)> | no |  | One or more container overrides that are sent to a task. |
| `cpu` | string | no |  | The CPU override for the task. |
| `inferenceAcceleratorOverrides` | list<[InferenceAcceleratorOverride](shapes-2.md#inferenceacceleratoroverride)> | no |  | The Elastic Inference accelerator override for the task. |
| `executionRoleArn` | string | no |  | The Amazon Resource Name (ARN) of the task execution role override for the task. For more information, see [Amazon ECS task execution IAM role](https://docs.aws.amazon.com/AmazonECS/latest/developerguide/task_execution_IAM_role.html) in the Amazon Elastic Container Service Developer Guide. |
| `memory` | string | no |  | The memory override for the task. |
| `taskRoleArn` | string | no |  | The Amazon Resource Name (ARN) of the role that containers in this task can assume. All containers in this task are granted the permissions that are specified in this role. For more information, see [IAM Role for Tasks](https://docs.aws.amazon.com/AmazonECS/latest/developerguide/task-iam-roles.html) in the Amazon Elastic Container Service Developer Guide. |
| `ephemeralStorage` | [EphemeralStorage](shapes-1.md#ephemeralstorage) | no |  | The ephemeral storage setting override for the task.<br>Note:<br>This parameter is only supported for tasks hosted on Fargate that use the following platform versions:<br>- Linux platform version `1.4.0` or later. |

### TaskSet

- Kind: structure
- Information about a set of Amazon ECS tasks in either an CodeDeploy or an `EXTERNAL` deployment. An Amazon ECS task set includes details such as the desired number of tasks, how many tasks are running, and whether the task set serves production traffic.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `id` | string | no |  | The ID of the task set. |
| `taskSetArn` | string | no |  | The Amazon Resource Name (ARN) of the task set. |
| `serviceArn` | string | no |  | The Amazon Resource Name (ARN) of the service the task set exists in. |
| `clusterArn` | string | no |  | The Amazon Resource Name (ARN) of the cluster that the service that hosts the task set exists in. |
| `startedBy` | string | no |  | The tag specified when a task set is started. If an CodeDeploy deployment created the task set, the `startedBy` parameter is `CODE_DEPLOY`. If an external deployment created the task set, the `startedBy` field isn't used. |
| `externalId` | string | no |  | The external ID associated with the task set.<br>If an CodeDeploy deployment created a task set, the `externalId` parameter contains the CodeDeploy deployment ID.<br>If a task set is created for an external deployment and is associated with a service discovery registry, the `externalId` parameter contains the `ECS_TASK_SET_EXTERNAL_ID` Cloud Map attribute. |
| `status` | string | no |  | The status of the task set. The following describes each state.<br>PRIMARY<br>The task set is serving production traffic.<br>ACTIVE<br>The task set isn't serving production traffic.<br>DRAINING<br>The tasks in the task set are being stopped, and their corresponding targets are being deregistered from their target group. |
| `taskDefinition` | string | no |  | The task definition that the task set is using. |
| `computedDesiredCount` | integer | no | model default `0` | The computed desired count for the task set. This is calculated by multiplying the service's `desiredCount` by the task set's `scale` percentage. The result is always rounded up. For example, if the computed desired count is 1.2, it rounds up to 2 tasks. |
| `pendingCount` | integer | no | model default `0` | The number of tasks in the task set that are in the `PENDING` status during a deployment. A task in the `PENDING` state is preparing to enter the `RUNNING` state. A task set enters the `PENDING` status when it launches for the first time or when it's restarted after being in the `STOPPED` state. |
| `runningCount` | integer | no | model default `0` | The number of tasks in the task set that are in the `RUNNING` status during a deployment. A task in the `RUNNING` state is running and ready for use. |
| `createdAt` | timestamp | no |  | The Unix timestamp for the time when the task set was created. |
| `updatedAt` | timestamp | no |  | The Unix timestamp for the time when the task set was last updated. |
| `launchType` | [LaunchType](shapes-2.md#launchtype) | no |  | The launch type the tasks in the task set are using. For more information, see [Amazon ECS launch types](https://docs.aws.amazon.com/AmazonECS/latest/developerguide/launch_types.html) in the Amazon Elastic Container Service Developer Guide. |
| `capacityProviderStrategy` | list<[CapacityProviderStrategyItem](shapes-1.md#capacityproviderstrategyitem)> | no |  | The capacity provider strategy that are associated with the task set. |
| `platformVersion` | string | no |  | The Fargate platform version where the tasks in the task set are running. A platform version is only specified for tasks run on Fargate. For more information, see [Fargate platform versions](https://docs.aws.amazon.com/AmazonECS/latest/developerguide/platform_versions.html) in the Amazon Elastic Container Service Developer Guide. |
| `platformFamily` | string | no |  | The operating system that your tasks in the set are running on. A platform family is specified only for tasks that use the Fargate launch type.<br>All tasks in the set must have the same value. |
| `networkConfiguration` | [NetworkConfiguration](shapes-2.md#networkconfiguration) | no |  | The network configuration for the task set. |
| `loadBalancers` | list<[LoadBalancer](shapes-2.md#loadbalancer)> | no |  | Details on a load balancer that are used with a task set. |
| `serviceRegistries` | list<[ServiceRegistry](shapes-3.md#serviceregistry)> | no |  | The details for the service discovery registries to assign to this task set. For more information, see [Service discovery](https://docs.aws.amazon.com/AmazonECS/latest/developerguide/service-discovery.html). |
| `scale` | [Scale](shapes-2.md#scale) | no |  | A floating-point percentage of your desired number of tasks to place and keep running in the task set. |
| `stabilityStatus` | [StabilityStatus](shapes-3.md#stabilitystatus) | no |  | The stability status. This indicates whether the task set has reached a steady state. If the following conditions are met, the task set are in `STEADY_STATE`:<br>- The task `runningCount` is equal to the `computedDesiredCount`.<br>- The `pendingCount` is `0`.<br>- There are no tasks that are running on container instances in the `DRAINING` status.<br>- All tasks are reporting a healthy status from the load balancers, service discovery, and container health checks.<br>If any of those conditions aren't met, the stability status returns `STABILIZING`. |
| `stabilityStatusAt` | timestamp | no |  | The Unix timestamp for the time when the task set stability status was retrieved. |
| `tags` | list<[Tag](shapes-3.md#tag)> | no | length 0..50 | The metadata that you apply to the task set to help you categorize and organize them. Each tag consists of a key and an optional value. You define both.<br>The following basic restrictions apply to tags:<br>- Maximum number of tags per resource - 50<br>- For each resource, each tag key must be unique, and each tag key can have only one value.<br>- Maximum key length - 128 Unicode characters in UTF-8<br>- Maximum value length - 256 Unicode characters in UTF-8<br>- If your tagging schema is used across multiple services and resources, remember that other services may have restrictions on allowed characters. Generally allowed characters are: letters, numbers, and spaces representable in UTF-8, and the following characters: + - = . \_ : / @.<br>- Tag keys and values are case-sensitive.<br>- Do not use `aws:`, `AWS:`, or any upper or lowercase combination of such as a prefix for either keys or values as it is reserved for Amazon Web Services use. You cannot edit or delete tag keys or values with this prefix. Tags with this prefix do not count against your tags per resource limit. |
| `fargateEphemeralStorage` | [DeploymentEphemeralStorage](shapes-1.md#deploymentephemeralstorage) | no |  | The Fargate ephemeral storage settings for the task set. |

### TaskSetField

- Kind: enum

| Value | Description |
|---|---|
| `TAGS` |  |

### TaskSetNotFoundException

- Kind: structure (error, client)
- The specified task set wasn't found. You can view your available task sets with [DescribeTaskSets](https://docs.aws.amazon.com/AmazonECS/latest/APIReference/API_DescribeTaskSets.html). Task sets are specific to each cluster, service and Region.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `message` | string | no |  | Message that describes the cause of the exception. |

### TaskStopCode

- Kind: enum

| Value | Description |
|---|---|
| `TaskFailedToStart` |  |
| `EssentialContainerExited` |  |
| `UserInitiated` |  |
| `ServiceSchedulerInitiated` |  |
| `SpotInterruption` |  |
| `TerminationNotice` |  |
| `InfrastructureHealth` |  |

### TaskVolumeConfiguration

- Kind: structure
- Configuration settings for the task volume that was `configuredAtLaunch` that weren't set during `RegisterTaskDef`.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `name` | string | yes |  | The name of the volume. This value must match the volume name from the `Volume` object in the task definition. |
| `managedEBSVolume` | [TaskManagedEBSVolumeConfiguration](shapes-3.md#taskmanagedebsvolumeconfiguration) | no |  | The configuration for the Amazon EBS volume that Amazon ECS creates and manages on your behalf. These settings are used to create each Amazon EBS volume, with one volume created for each task. The Amazon EBS volumes are visible in your account in the Amazon EC2 console once they are created. |

### ThresholdConfiguration

- Kind: structure
- Defines the failure threshold that the deployment circuit breaker uses to monitor a deployment. The `type` and `value` together determine the number of task failures that are tolerated before the circuit breaker triggers.<br>By default, the threshold configuration uses a `type` of `BOUNDED_PERCENT` with a `value` of `50`.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `type` | [ThresholdType](shapes-3.md#thresholdtype) | yes |  | Determines how Amazon ECS uses `value` to calculate the failure threshold. For the percentage types (`BOUNDED_PERCENT` and `UNBOUNDED_PERCENT`), Amazon ECS multiplies `value` by the latest service desired count. For `COUNT`, Amazon ECS uses `value` directly as the threshold. The default is `BOUNDED_PERCENT`. |
| `value` | integer | yes | model default `0` | Specifies the integer that Amazon ECS uses to calculate the failure threshold. When `type` is `COUNT`, this value is the failure threshold itself. When `type` is a percentage type, Amazon ECS multiplies this value by the latest service desired count to produce the failure threshold. The default is `50`. |

### ThresholdType

- Kind: enum
- Determines how the deployment circuit breaker calculates the number of task failures tolerated before it triggers, based on the configured `value`.

| Value | Description |
|---|---|
| `COUNT` | Amazon ECS uses the integer provided in `value` directly as the failure threshold. |
| `BOUNDED_PERCENT` | Amazon ECS calculates the failure threshold by multiplying `value` by the latest service desired count, then clamping the result to a minimum of `3` and a maximum of `200`. This is the default threshold type, with a default `value` of `50`. |
| `UNBOUNDED_PERCENT` | Amazon ECS calculates the failure threshold by multiplying `value` by the latest service desired count, without applying the `3`-to-`200` bounds. Use this when the desired count is large enough that the calculated threshold should be allowed to exceed `200`. |

### TimeoutConfiguration

- Kind: structure
- An object that represents the timeout configurations for Service Connect.<br>Note:<br>If `idleTimeout` is set to a time that is less than `perRequestTimeout`, the connection will close when the `idleTimeout` is reached and not the `perRequestTimeout`.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `idleTimeoutSeconds` | integer | no | range 0..2147483647 | The amount of time in seconds a connection will stay active while idle. A value of `0` can be set to disable `idleTimeout`.<br>The `idleTimeout` default for `HTTP`/`HTTP2`/`GRPC` is 5 minutes.<br>The `idleTimeout` default for `TCP` is 1 hour. |
| `perRequestTimeoutSeconds` | integer | no | range 0..2147483647 | The amount of time waiting for the upstream to respond with a complete response per request. A value of `0` can be set to disable `perRequestTimeout`. `perRequestTimeout` can only be set if Service Connect `appProtocol` isn't `TCP`. Only `idleTimeout` is allowed for `TCP` `appProtocol`. |

### Tmpfs

- Kind: structure
- The container path, mount options, and size of the tmpfs mount.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `containerPath` | string | yes |  | The absolute file path where the tmpfs volume is to be mounted. |
| `size` | integer | yes | model default `0` | The maximum size (in MiB) of the tmpfs volume. |
| `mountOptions` | list<string> | no |  | The list of tmpfs volume mount options.<br>Valid values: `"defaults" \| "ro" \| "rw" \| "suid" \| "nosuid" \| "dev" \| "nodev" \| "exec" \| "noexec" \| "sync" \| "async" \| "dirsync" \| "remount" \| "mand" \| "nomand" \| "atime" \| "noatime" \| "diratime" \| "nodiratime" \| "bind" \| "rbind" \| "unbindable" \| "runbindable" \| "private" \| "rprivate" \| "shared" \| "rshared" \| "slave" \| "rslave" \| "relatime" \| "norelatime" \| "strictatime" \| "nostrictatime" \| "mode" \| "uid" \| "gid" \| "nr_inodes" \| "nr_blocks" \| "mpol"` |

### TotalLocalStorageGBRequest

- Kind: structure
- The minimum and maximum total local storage in gigabytes (GB) for instance types with local storage. This is useful for workloads that require local storage for temporary data or caching.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `min` | double | no |  | The minimum total local storage in GB. Instance types with less local storage are excluded from selection. |
| `max` | double | no |  | The maximum total local storage in GB. Instance types with more local storage are excluded from selection. |

### TransportProtocol

- Kind: enum

| Value | Description |
|---|---|
| `tcp` |  |
| `udp` |  |

### TrustedExecutionConfiguration

- Kind: structure
- The trusted execution configuration for a task. This configuration controls the isolation mode and attestation policy. You set this configuration when you register a task definition.<br>Note:<br>Trusted execution is supported only for Amazon ECS Managed Instances.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `isolationMode` | [IsolationMode](shapes-2.md#isolationmode) | yes |  | The isolation mode for tasks that use this task definition. The isolation mode determines how a task is isolated from other tasks on the same Amazon EC2 instance.<br>- `SHARED`: The task shares the underlying Amazon EC2 instance with other tasks. This is the default isolation mode.<br>- `ISOLATED_SANDBOX`: The task runs in its own [Nitro Sandbox](https://docs.aws.amazon.com/AWSEC2/latest/UserGuide/amazon-ec2-nitro-sandboxes.html), which is a lightweight virtual machine that is isolated by the Amazon Web Services Nitro System. Each task's sandbox is isolated from every other task's sandbox on the same Amazon EC2 instance, so one task can't access another task's memory or storage. For more information, see [Isolated and confidential tasks](https://docs.aws.amazon.com/AmazonECS/latest/developerguide/isolated-confidential-tasks.html) in Amazon Elastic Container Service Developer Guide.<br>- `CONFIDENTIAL_SANDBOX`: The task runs in its own [Nitro Sandbox](https://docs.aws.amazon.com/AWSEC2/latest/UserGuide/amazon-ec2-nitro-sandboxes.html), which is a lightweight virtual machine that is isolated by the Amazon Web Services Nitro System, with cryptographic attestation. The host can't access the sandbox's memory or storage, and only the approved workload can decrypt data that you encrypt with your Key Management Service key. For more information, see [Isolated and confidential tasks](https://docs.aws.amazon.com/AmazonECS/latest/developerguide/isolated-confidential-tasks.html) in Amazon Elastic Container Service Developer Guide. |
| `attestationPolicy` | string | no |  | The base64-encoded attestation policy envelope for the task. The policy specifies which containers are allowed to run and the runtime configuration that is cryptographically attested. This parameter is required when `isolationMode` is `CONFIDENTIAL_SANDBOX`. |

### TrustedExecutionSummary

- Kind: structure
- A summary of the trusted execution configuration for a task. This is a read-only view of the isolation configuration that was set on the task definition. Use it to see a task's isolation configuration in the response to `DescribeTasks`, `RunTask`, or `StopTask` without calling `DescribeTaskDefinition`. This summary never includes the attestation policy itself.<br>Note:<br>Trusted execution is supported only for Amazon ECS Managed Instances.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `isolationMode` | [IsolationMode](shapes-2.md#isolationmode) | yes |  | The isolation mode that the task runs in. This value mirrors the `isolationMode` that was set in the task definition's `TrustedExecutionConfiguration`.<br>- `SHARED`: The task shares the underlying Amazon EC2 instance with other tasks. This is the default isolation mode.<br>- `ISOLATED_SANDBOX`: The task runs in its own [Nitro Sandbox](https://docs.aws.amazon.com/AWSEC2/latest/UserGuide/amazon-ec2-nitro-sandboxes.html), which is a lightweight virtual machine that is isolated by the Amazon Web Services Nitro System. Each task's sandbox is isolated from every other task's sandbox on the same Amazon EC2 instance, so one task can't access another task's memory or storage. For more information, see [Isolated and confidential tasks](https://docs.aws.amazon.com/AmazonECS/latest/developerguide/isolated-confidential-tasks.html) in Amazon Elastic Container Service Developer Guide.<br>- `CONFIDENTIAL_SANDBOX`: The task runs in its own [Nitro Sandbox](https://docs.aws.amazon.com/AWSEC2/latest/UserGuide/amazon-ec2-nitro-sandboxes.html), which is a lightweight virtual machine that is isolated by the Amazon Web Services Nitro System, with cryptographic attestation. The host can't access the sandbox's memory or storage, and only the approved workload can decrypt data that you encrypt with your Key Management Service key. For more information, see [Isolated and confidential tasks](https://docs.aws.amazon.com/AmazonECS/latest/developerguide/isolated-confidential-tasks.html) in Amazon Elastic Container Service Developer Guide. |
| `attestationPolicyStatus` | [AttestationPolicyStatus](shapes-1.md#attestationpolicystatus) | no |  | The status of the attestation policy for the task. This value is present only for tasks that use the `CONFIDENTIAL_SANDBOX` isolation mode. |

### Ulimit

- Kind: structure
- The `ulimit` settings to pass to the container.<br>Amazon ECS tasks hosted on Fargate use the default resource limit values set by the operating system with the exception of the `nofile` resource limit parameter which Fargate overrides. The `nofile` resource limit sets a restriction on the number of open files that a container can use. The default `nofile` soft limit is `65535` and the default hard limit is `65535`.<br>You can specify the `ulimit` settings for a container in a task definition.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `name` | [UlimitName](shapes-3.md#ulimitname) | yes |  | The `type` of the `ulimit`. |
| `softLimit` | integer | yes | model default `0` | The soft limit for the `ulimit` type. The value can be specified in bytes, seconds, or as a count, depending on the `type` of the `ulimit`. |
| `hardLimit` | integer | yes | model default `0` | The hard limit for the `ulimit` type. The value can be specified in bytes, seconds, or as a count, depending on the `type` of the `ulimit`. |

### UlimitName

- Kind: enum

| Value | Description |
|---|---|
| `core` |  |
| `cpu` |  |
| `data` |  |
| `fsize` |  |
| `locks` |  |
| `memlock` |  |
| `msgqueue` |  |
| `nice` |  |
| `nofile` |  |
| `nproc` |  |
| `rss` |  |
| `rtprio` |  |
| `rttime` |  |
| `sigpending` |  |
| `stack` |  |

### UnsupportedFeatureException

- Kind: structure (error, client)
- The specified task isn't supported in this Region.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `message` | string | no |  | Message that describes the cause of the exception. |

### UpdateGatewayAlbConfiguration

- Kind: structure
- The mutable configuration fields for a gateway that uses shared Application Load Balancers. Only fields that can be changed without interrupting traffic are included.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `networkConfiguration` | [UpdateGatewayNetworkConfiguration](shapes-3.md#updategatewaynetworkconfiguration) | no |  | The mutable network configuration for the load balancers that the gateway manages. |
| `maxAlbCount` | integer | no |  | The maximum number of Application Load Balancers that the gateway manages. |
| `webACLArn` | string | no |  | The Amazon Resource Name (ARN) of the WAF web ACL to associate with the load balancers that the gateway manages. |
| `accessLogs` | [GatewayElbAccessLogConfiguration](shapes-2.md#gatewayelbaccesslogconfiguration) | no |  | The access log configuration for the load balancers that the gateway manages. |
| `httpDesync` | [GatewayAlbDesyncMitigationMode](shapes-1.md#gatewayalbdesyncmitigationmode) | no |  | The desync mitigation mode for the load balancers that the gateway manages. |
| `testTrafficRules` | [GatewayAlbTestTrafficRules](shapes-2.md#gatewayalbtesttrafficrules) | no |  | The rules that route test traffic for progressive deployments. |

### UpdateGatewayConfiguration

- Kind: union
- The type-specific configuration to change on a gateway. The variant must match the gateway's existing type.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `hostSharedAlb` | [UpdateGatewayAlbConfiguration](shapes-3.md#updategatewayalbconfiguration) | no |  | The mutable configuration for a host-based, shared Application Load Balancer gateway. |

### UpdateGatewayNetworkConfiguration

- Kind: structure
- The mutable network configuration for the load balancers that a gateway manages.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `inboundSecurityGroup` | string | no |  | The ID of a security group that you provide to control inbound traffic to the load balancers that the gateway manages. When you specify a security group, the gateway doesn't create inbound rules on the security group it manages. |

### UpdateInProgressException

- Kind: structure (error, client)
- There's already a current Amazon ECS container agent update in progress on the container instance that's specified. If the container agent becomes disconnected while it's in a transitional stage, such as `PENDING` or `STAGING`, the update process can get stuck in that state. However, when the agent reconnects, it resumes where it stopped previously.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `message` | string | no |  | Message that describes the cause of the exception. |

### UpdatedExpressGatewayService

- Kind: structure
- An object that describes an Express service to be updated.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `serviceArn` | string | no |  | The ARN of the Express service that is being updated. |
| `cluster` | string | no |  | The cluster associated with the Express service that is being updated. |
| `serviceName` | string | no |  | The name of the Express service that is being updated. |
| `status` | [ExpressGatewayServiceStatus](shapes-1.md#expressgatewayservicestatus) | no |  | The status of the Express service that is being updated. |
| `targetConfiguration` | [ExpressGatewayServiceConfiguration](shapes-3.md#expressgatewayserviceconfiguration) | no |  | The configuration to which the current Express service is being updated to. |
| `createdAt` | timestamp | no |  | The Unix timestamp for when the Express service that is being updated was created. |
| `updatedAt` | timestamp | no |  | The Unix timestamp for when the Express service that is being updated was most recently updated. |

### VCpuCountRangeRequest

- Kind: structure
- The minimum and maximum number of vCPUs for instance type selection. This allows you to specify a range of vCPU counts that meet your workload requirements.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `min` | integer | yes |  | The minimum number of vCPUs. Instance types with fewer vCPUs than this value are excluded from selection. |
| `max` | integer | no |  | The maximum number of vCPUs. Instance types with more vCPUs than this value are excluded from selection. |

## Notes

- Source: https://github.com/aws/api-models-aws/blob/5f67801665323ce243c208079783ed895324e99a/models/ecs/service/2014-11-13/ecs-2014-11-13.json (api-models-aws commit `5f67801665323ce243c208079783ed895324e99a`, 2026-11-30).

## Related

- [README](README.md)
