---
source: https://github.com/aws/api-models-aws/blob/5f67801665323ce243c208079783ed895324e99a/models/ecs/service/2014-11-13/ecs-2014-11-13.json
---

# Amazon EC2 Container Service operations (ecs) (part 4/5)

## Signature / Usage

Operations of `ecs` (sdkId `ECS`, protocol `awsJson1_1`), from the Smithy model. Nested types link to `shapes-N.md`.

## Options / Props

### `PutClusterCapacityProviders`

- Modifies the available capacity providers and the default capacity provider strategy for a cluster.<br>You must specify both the available capacity providers and a default capacity provider strategy for the cluster. If the specified cluster has existing capacity providers associated with it, you must specify all existing capacity providers in addition to any new ones you want to add. Any existing capacity providers that are associated with a cluster that are omitted from a [PutClusterCapacityProviders](https://docs.aws.amazon.com/AmazonECS/latest/APIReference/API_PutClusterCapacityProviders.html) API call will be disassociated with the cluster. You can only disassociate an existing capacity provider from a cluster if it's not being used by any existing tasks.<br>When creating a service or running a task on a cluster, if no capacity provider or launch type is specified, then the cluster's default capacity provider strategy is used. We recommend that you define a default capacity provider strategy for your cluster. However, you must specify an empty array (`[]`) to bypass defining a default strategy.<br>Amazon ECS Managed Instances doesn't support this, because when you create a capacity provider with Amazon ECS Managed Instances, it becomes available only within the specified cluster.
- HTTP: `POST /` with `X-Amz-Target: AmazonEC2ContainerServiceV20141113.PutClusterCapacityProviders`
- CLI: `aws ecs put-cluster-capacity-providers`
- boto3: `put_cluster_capacity_providers` (client `ecs`)
- IAM actions: `ecs:PutClusterCapacityProviders`

Request (`PutClusterCapacityProvidersRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `cluster` | string | yes |  | The short name or full Amazon Resource Name (ARN) of the cluster to modify the capacity provider settings for. If you don't specify a cluster, the default cluster is assumed. |
| `capacityProviders` | list<string> | yes |  | The name of one or more capacity providers to associate with the cluster.<br>If specifying a capacity provider that uses an Auto Scaling group, the capacity provider must already be created. New capacity providers can be created with the [CreateCapacityProvider](https://docs.aws.amazon.com/AmazonECS/latest/APIReference/API_CreateCapacityProvider.html) API operation.<br>To use a Fargate capacity provider, specify either the `FARGATE` or `FARGATE_SPOT` capacity providers. The Fargate capacity providers are available to all accounts and only need to be associated with a cluster to be used. |
| `defaultCapacityProviderStrategy` | list<[CapacityProviderStrategyItem](shapes-1.md#capacityproviderstrategyitem)> | yes |  | The capacity provider strategy to use by default for the cluster.<br>When creating a service or running a task on a cluster, if no capacity provider or launch type is specified then the default capacity provider strategy for the cluster is used.<br>A capacity provider strategy consists of one or more capacity providers along with the `base` and `weight` to assign to them. A capacity provider must be associated with the cluster to be used in a capacity provider strategy. The [PutClusterCapacityProviders](https://docs.aws.amazon.com/AmazonECS/latest/APIReference/API_PutClusterCapacityProviders.html) API is used to associate a capacity provider with a cluster. Only capacity providers with an `ACTIVE` or `UPDATING` status can be used.<br>If specifying a capacity provider that uses an Auto Scaling group, the capacity provider must already be created. New capacity providers can be created with the [CreateCapacityProvider](https://docs.aws.amazon.com/AmazonECS/latest/APIReference/API_CreateCapacityProvider.html) API operation.<br>To use a Fargate capacity provider, specify either the `FARGATE` or `FARGATE_SPOT` capacity providers. The Fargate capacity providers are available to all accounts and only need to be associated with a cluster to be used. |

Response (`PutClusterCapacityProvidersResponse`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `cluster` | [Cluster](shapes-3.md#cluster) |  | Details about the cluster. |

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`ClientException`](shapes-1.md#clientexception), [`ClusterNotFoundException`](shapes-1.md#clusternotfoundexception), [`InvalidParameterException`](shapes-2.md#invalidparameterexception), [`ResourceInUseException`](shapes-2.md#resourceinuseexception), [`ServerException`](shapes-3.md#serverexception), [`UpdateInProgressException`](shapes-3.md#updateinprogressexception)

Example from the model (`smithy.api#examples` of `PutClusterCapacityProviders`, lines 20525-20613 of the model file, verbatim): To add an existing capacity provider to a cluuster

```json
          {
            "title": "To add an existing capacity provider to a cluuster",
            "documentation": "This example adds an existing capacity provider \"MyCapacityProvider2\" to a cluster that already has the capacity provider \"MyCapacityProvider1\" associated with it. Both \"MyCapacityProvider2\" and \"MyCapacityProvider1\" need to be specified. ",
            "input": {
              "cluster": "MyCluster",
              "capacityProviders": [
                "MyCapacityProvider1",
                "MyCapacityProvider2"
              ],
              "defaultCapacityProviderStrategy": [
                {
                  "capacityProvider": "MyCapacityProvider1",
                  "weight": 1
                },
                {
                  "capacityProvider": "MyCapacityProvider2",
                  "weight": 1
                }
              ]
            },
            "output": {
              "cluster": {
                "clusterArn": "arn:aws:ecs:us-west-2:123456789012:cluster/MyCluster",
                "clusterName": "MyCluster",
                "status": "ACTIVE",
                "registeredContainerInstancesCount": 0,
                "runningTasksCount": 0,
                "pendingTasksCount": 0,
                "activeServicesCount": 0,
                "statistics": [],
                "tags": [],
                "settings": [
                  {
                    "name": "containerInsights",
                    "value": "enabled"
                  }
                ],
                "capacityProviders": [
                  "MyCapacityProvider1",
                  "MyCapacityProvider2"
                ],
                "defaultCapacityProviderStrategy": [
                  {
                    "capacityProvider": "MyCapacityProvider1",
                    "weight": 1,
                    "base": 0
                  },
                  {
                    "capacityProvider": "MyCapacityProvider2",
                    "weight": 1,
                    "base": 0
                  }
                ],
                "attachments": [
                  {
                    "id": "0fb0c8f4-6edd-4de1-9b09-17e470ee1918",
                    "type": "as_policy",
                    "status": "ACTIVE",
                    "details": [
                      {
                        "name": "capacityProviderName",
                        "value": "MyCapacityProvider1"
                      },
                      {
                        "name": "scalingPolicyName",
                        "value": "ECSManagedAutoScalingPolicy-a1b2c3d4-5678-90ab-cdef-EXAMPLE11111"
                      }
                    ]
                  },
                  {
                    "id": "ae592060-2382-4663-9476-b015c685593c",
                    "type": "as_policy",
                    "status": "ACTIVE",
                    "details": [
                      {
                        "name": "capacityProviderName",
                        "value": "MyCapacityProvider2"
                      },
                      {
                        "name": "scalingPolicyName",
                        "value": "ECSManagedAutoScalingPolicy-a1b2c3d4-5678-90ab-cdef-EXAMPLE22222"
                      }
                    ]
                  }
                ],
                "attachmentsStatus": "UPDATE_IN_PROGRESS"
              }
            }
          },
```

Example from the model (`smithy.api#examples` of `PutClusterCapacityProviders`, lines 20614-20692 of the model file, verbatim): To remove a capacity provider from a cluster

```json
          {
            "title": "To remove a capacity provider from a cluster",
            "documentation": "This example removes a capacity provider \"MyCapacityProvider2\" from a cluster that has both \"MyCapacityProvider2\" and \"MyCapacityProvider1\" associated with it. Only \"MyCapacityProvider1\" needs to be specified in this scenario. ",
            "input": {
              "cluster": "MyCluster",
              "capacityProviders": [
                "MyCapacityProvider1"
              ],
              "defaultCapacityProviderStrategy": [
                {
                  "capacityProvider": "MyCapacityProvider1",
                  "weight": 1,
                  "base": 0
                }
              ]
            },
            "output": {
              "cluster": {
                "clusterArn": "arn:aws:ecs:us-west-2:123456789012:cluster/MyCluster",
                "clusterName": "MyCluster",
                "status": "ACTIVE",
                "registeredContainerInstancesCount": 0,
                "runningTasksCount": 0,
                "pendingTasksCount": 0,
                "activeServicesCount": 0,
                "statistics": [],
                "tags": [],
                "settings": [
                  {
                    "name": "containerInsights",
                    "value": "enabled"
                  }
                ],
                "capacityProviders": [
                  "MyCapacityProvider1"
                ],
                "defaultCapacityProviderStrategy": [
                  {
                    "capacityProvider": "MyCapacityProvider1",
                    "weight": 1,
                    "base": 0
                  }
                ],
                "attachments": [
                  {
                    "id": "0fb0c8f4-6edd-4de1-9b09-17e470ee1918",
                    "type": "as_policy",
                    "status": "ACTIVE",
                    "details": [
                      {
                        "name": "capacityProviderName",
                        "value": "MyCapacityProvider1"
                      },
                      {
                        "name": "scalingPolicyName",
                        "value": "ECSManagedAutoScalingPolicy-a1b2c3d4-5678-90ab-cdef-EXAMPLE11111"
                      }
                    ]
                  },
                  {
                    "id": "ae592060-2382-4663-9476-b015c685593c",
                    "type": "as_policy",
                    "status": "DELETING",
                    "details": [
                      {
                        "name": "capacityProviderName",
                        "value": "MyCapacityProvider2"
                      },
                      {
                        "name": "scalingPolicyName",
                        "value": "ECSManagedAutoScalingPolicy-a1b2c3d4-5678-90ab-cdef-EXAMPLE22222"
                      }
                    ]
                  }
                ],
                "attachmentsStatus": "UPDATE_IN_PROGRESS"
              }
            }
          },
```

Example from the model (`smithy.api#examples` of `PutClusterCapacityProviders`, lines 20693-20755 of the model file, verbatim): To remove all capacity providers from a cluster

```json
          {
            "title": "To remove all capacity providers from a cluster",
            "documentation": "This example removes all capacity providers associated with a cluster. ",
            "input": {
              "cluster": "MyCluster",
              "capacityProviders": [],
              "defaultCapacityProviderStrategy": []
            },
            "output": {
              "cluster": {
                "clusterArn": "arn:aws:ecs:us-west-2:123456789012:cluster/MyCluster",
                "clusterName": "MyCluster",
                "status": "ACTIVE",
                "registeredContainerInstancesCount": 0,
                "runningTasksCount": 0,
                "pendingTasksCount": 0,
                "activeServicesCount": 0,
                "statistics": [],
                "tags": [],
                "settings": [
                  {
                    "name": "containerInsights",
                    "value": "enabled"
                  }
                ],
                "capacityProviders": [],
                "defaultCapacityProviderStrategy": [],
                "attachments": [
                  {
                    "id": "0fb0c8f4-6edd-4de1-9b09-17e470ee1918",
                    "type": "as_policy",
                    "status": "DELETING",
                    "details": [
                      {
                        "name": "capacityProviderName",
                        "value": "MyCapacityProvider1"
                      },
                      {
                        "name": "scalingPolicyName",
                        "value": "ECSManagedAutoScalingPolicy-a1b2c3d4-5678-90ab-cdef-EXAMPLE11111"
                      }
                    ]
                  },
                  {
                    "id": "ae592060-2382-4663-9476-b015c685593c",
                    "type": "as_policy",
                    "status": "DELETING",
                    "details": [
                      {
                        "name": "capacityProviderName",
                        "value": "MyCapacityProvider2"
                      },
                      {
                        "name": "scalingPolicyName",
                        "value": "ECSManagedAutoScalingPolicy-a1b2c3d4-5678-90ab-cdef-EXAMPLE22222"
                      }
                    ]
                  }
                ],
                "attachmentsStatus": "UPDATE_IN_PROGRESS"
              }
            }
          }
```

### `RegisterContainerInstance`

- Note:<br>This action is only used by the Amazon ECS agent, and it is not intended for use outside of the agent.<br>Registers an EC2 instance into the specified cluster. This instance becomes available to place containers on.
- HTTP: `POST /` with `X-Amz-Target: AmazonEC2ContainerServiceV20141113.RegisterContainerInstance`
- CLI: `aws ecs register-container-instance`
- boto3: `register_container_instance` (client `ecs`)
- IAM actions: `ecs:RegisterContainerInstance`, `ecs:TagResource`

Request (`RegisterContainerInstanceRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `cluster` | string | no |  | The short name or full Amazon Resource Name (ARN) of the cluster to register your container instance with. If you do not specify a cluster, the default cluster is assumed. |
| `instanceIdentityDocument` | string | no |  | The instance identity document for the EC2 instance to register. This document can be found by running the following command from the instance: `curl http://169.254.169.254/latest/dynamic/instance-identity/document/` |
| `instanceIdentityDocumentSignature` | string | no |  | The instance identity document signature for the EC2 instance to register. This signature can be found by running the following command from the instance: `curl http://169.254.169.254/latest/dynamic/instance-identity/signature/` |
| `totalResources` | list<[Resource](shapes-2.md#resource)> | no |  | The resources available on the instance. |
| `versionInfo` | [VersionInfo](shapes-4.md#versioninfo) | no |  | The version information for the Amazon ECS container agent and Docker daemon that runs on the container instance. |
| `containerInstanceArn` | string | no |  | The ARN of the container instance (if it was previously registered). |
| `attributes` | list<[Attribute](shapes-3.md#attribute)> | no |  | The container instance attributes that this container instance supports. |
| `platformDevices` | list<[PlatformDevice](shapes-2.md#platformdevice)> | no |  | The devices that are available on the container instance. The supported device types are GPUs and Neuron devices. |
| `tags` | list<[Tag](shapes-3.md#tag)> | no | length 0..50 | The metadata that you apply to the container instance to help you categorize and organize them. Each tag consists of a key and an optional value. You define both.<br>The following basic restrictions apply to tags:<br>- Maximum number of tags per resource - 50<br>- For each resource, each tag key must be unique, and each tag key can have only one value.<br>- Maximum key length - 128 Unicode characters in UTF-8<br>- Maximum value length - 256 Unicode characters in UTF-8<br>- If your tagging schema is used across multiple services and resources, remember that other services may have restrictions on allowed characters. Generally allowed characters are: letters, numbers, and spaces representable in UTF-8, and the following characters: + - = . \_ : / @.<br>- Tag keys and values are case-sensitive.<br>- Do not use `aws:`, `AWS:`, or any upper or lowercase combination of such as a prefix for either keys or values as it is reserved for Amazon Web Services use. You cannot edit or delete tag keys or values with this prefix. Tags with this prefix do not count against your tags per resource limit. |

Response (`RegisterContainerInstanceResponse`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `containerInstance` | [ContainerInstance](shapes-4.md#containerinstance) |  | The container instance that was registered. |

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`ClientException`](shapes-1.md#clientexception), [`ClusterNotFoundException`](shapes-1.md#clusternotfoundexception), [`InvalidParameterException`](shapes-2.md#invalidparameterexception), [`ServerException`](shapes-3.md#serverexception)

### `RegisterDaemonTaskDefinition`

- Registers a new daemon task definition from the supplied `family` and `containerDefinitions`. Optionally, you can add data volumes to your containers with the `volumes` parameter. For more information, see [Daemon task definitions](https://docs.aws.amazon.com/AmazonECS/latest/developerguide/daemon-task-definitions.html) in the Amazon Elastic Container Service Developer Guide.<br>A daemon task definition is a template that describes the containers that form a daemon. Daemons deploy cross-cutting software agents such as security monitoring, telemetry, and logging across your Amazon ECS infrastructure.<br>Each time you call `RegisterDaemonTaskDefinition`, a new revision of the daemon task definition is created. You can't modify a revision after you register it.
- HTTP: `POST /` with `X-Amz-Target: AmazonEC2ContainerServiceV20141113.RegisterDaemonTaskDefinition`
- CLI: `aws ecs register-daemon-task-definition`
- boto3: `register_daemon_task_definition` (client `ecs`)
- IAM actions: `ecs:RegisterDaemonTaskDefinition`, `ecs:TagResource`, `iam:PassRole`

Request (`RegisterDaemonTaskDefinitionRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `family` | string | yes |  | You must specify a `family` for a daemon task definition. This family is used as a name for your daemon task definition. Up to 255 letters (uppercase and lowercase), numbers, underscores, and hyphens are allowed. |
| `taskRoleArn` | string | no |  | The short name or full Amazon Resource Name (ARN) of the IAM role that containers in this daemon task can assume. All containers in this daemon task are granted the permissions that are specified in this role. |
| `executionRoleArn` | string | no |  | The Amazon Resource Name (ARN) of the task execution role that grants the Amazon ECS container agent permission to make Amazon Web Services API calls on your behalf. The task execution role is required for daemon tasks that pull container images from Amazon ECR or send container logs to CloudWatch. |
| `containerDefinitions` | list<[DaemonContainerDefinition](shapes-3.md#daemoncontainerdefinition)> | yes |  | A list of container definitions in JSON format that describe the containers that make up your daemon task. |
| `cpu` | string | no |  | The number of CPU units used by the daemon task. It can be expressed as an integer using CPU units (for example, `1024`). |
| `memory` | string | no |  | The amount of memory (in MiB) used by the daemon task. It can be expressed as an integer using MiB (for example, `1024`). |
| `volumes` | list<[DaemonVolume](shapes-2.md#daemonvolume)> | no |  | A list of volume definitions in JSON format that containers in your daemon task can use. |
| `tags` | list<[Tag](shapes-3.md#tag)> | no | length 0..50 | The metadata that you apply to the daemon task definition to help you categorize and organize them. Each tag consists of a key and an optional value. You define both of them.<br>The following basic restrictions apply to tags:<br>- Maximum number of tags per resource - 50<br>- For each resource, each tag key must be unique, and each tag key can have only one value.<br>- Maximum key length - 128 Unicode characters in UTF-8<br>- Maximum value length - 256 Unicode characters in UTF-8<br>- If your tagging schema is used across multiple services and resources, remember that other services may have restrictions on allowed characters. Generally allowed characters are: letters, numbers, and spaces representable in UTF-8, and the following characters: + - = . \_ : / @.<br>- Tag keys and values are case-sensitive.<br>- Do not use `aws:`, `AWS:`, or any upper or lowercase combination of such as a prefix for either keys or values as it is reserved for Amazon Web Services use. You cannot edit or delete tag keys or values with this prefix. Tags with this prefix do not count against your tags per resource limit. |
| `pidMode` | [DaemonPidMode](shapes-1.md#daemonpidmode) | no |  | The PID namespace mode for the daemon. The valid values are `none` and `shared`. The default is `none`.<br>If `none` is specified or no value is provided, the daemon runs with its own PID namespace, isolated from other tasks. If `shared` is specified, the daemon joins the host PID namespace, making it accessible to non-daemon tasks that use `pidMode: "host"` or other daemons that use `pidMode: "shared"`. |
| `ipcMode` | [DaemonIpcMode](shapes-1.md#daemonipcmode) | no |  | The IPC namespace mode for the daemon. The valid values are `none` and `shared`. The default is `none`.<br>If `none` is specified or no value is provided, the daemon runs with its own IPC namespace, isolated from other tasks. If `shared` is specified, the daemon joins the host IPC namespace, making it accessible to non-daemon tasks that use `ipcMode: "host"` or other daemons that use `ipcMode: "shared"`. |

Response (`RegisterDaemonTaskDefinitionResponse`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `daemonTaskDefinitionArn` | string |  | The full Amazon Resource Name (ARN) of the registered daemon task definition. |

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`ClientException`](shapes-1.md#clientexception), [`InvalidParameterException`](shapes-2.md#invalidparameterexception), [`LimitExceededException`](shapes-2.md#limitexceededexception), [`ServerException`](shapes-3.md#serverexception)

Example from the model (`smithy.api#examples` of `RegisterDaemonTaskDefinition`, lines 20982-21018 of the model file, verbatim): To register a daemon task definition

```json
          {
            "title": "To register a daemon task definition",
            "documentation": "This example registers a daemon task definition in the monitoring-agent family with a single container that runs a CloudWatch agent.",
            "input": {
              "family": "monitoring-agent",
              "containerDefinitions": [
                {
                  "name": "cloudwatch-agent",
                  "image": "public.ecr.aws/cloudwatch-agent/cloudwatch-agent:latest",
                  "memory": 256,
                  "cpu": 128,
                  "essential": true,
                  "logConfiguration": {
                    "logDriver": "awslogs",
                    "options": {
                      "awslogs-group": "/ecs/daemon/monitoring-agent",
                      "awslogs-region": "us-east-1",
                      "awslogs-stream-prefix": "ecs"
                    }
                  },
                  "environment": [
                    {
                      "name": "USE_DEFAULT_CONFIG",
                      "value": "true"
                    }
                  ]
                }
              ],
              "cpu": "128",
              "memory": "256",
              "executionRoleArn": "arn:aws:iam::123456789012:role/ecsTaskExecutionRole",
              "taskRoleArn": "arn:aws:iam::123456789012:role/ecsDaemonTaskRole"
            },
            "output": {
              "daemonTaskDefinitionArn": "arn:aws:ecs:us-east-1:123456789012:daemon-task-definition/monitoring-agent:1"
            }
          }
```

### `RegisterTaskDefinition`

- Registers a new task definition from the supplied `family` and `containerDefinitions`. Optionally, you can add data volumes to your containers with the `volumes` parameter. For more information about task definition parameters and defaults, see [Amazon ECS Task Definitions](https://docs.aws.amazon.com/AmazonECS/latest/developerguide/task_defintions.html) in the Amazon Elastic Container Service Developer Guide.<br>You can specify a role for your task with the `taskRoleArn` parameter. When you specify a role for a task, its containers can then use the latest versions of the CLI or SDKs to make API requests to the Amazon Web Services services that are specified in the policy that's associated with the role. For more information, see [IAM Roles for Tasks](https://docs.aws.amazon.com/AmazonECS/latest/developerguide/task-iam-roles.html) in the Amazon Elastic Container Service Developer Guide.<br>You can specify a Docker networking mode for the containers in your task definition with the `networkMode` parameter. If you specify the `awsvpc` network mode, the task is allocated an elastic network interface, and you must specify a [NetworkConfiguration](https://docs.aws.amazon.com/AmazonECS/latest/APIReference/API_NetworkConfiguration.html) when you create a service or run a task with the task definition. For more information, see [Task Networking](https://docs.aws.amazon.com/AmazonECS/latest/developerguide/task-networking.html) in the Amazon Elastic Container Service Developer Guide.
- HTTP: `POST /` with `X-Amz-Target: AmazonEC2ContainerServiceV20141113.RegisterTaskDefinition`
- CLI: `aws ecs register-task-definition`
- boto3: `register_task_definition` (client `ecs`)
- IAM actions: `ecs:RegisterTaskDefinition`, `ecs:TagResource`, `iam:PassRole`

Request (`RegisterTaskDefinitionRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `family` | string | yes |  | You must specify a `family` for a task definition. You can use it track multiple versions of the same task definition. The `family` is used as a name for your task definition. Up to 255 letters (uppercase and lowercase), numbers, underscores, and hyphens are allowed. |
| `taskRoleArn` | string | no |  | The short name or full Amazon Resource Name (ARN) of the IAM role that containers in this task can assume. All containers in this task are granted the permissions that are specified in this role. For more information, see [IAM Roles for Tasks](https://docs.aws.amazon.com/AmazonECS/latest/developerguide/task-iam-roles.html) in the Amazon Elastic Container Service Developer Guide. |
| `executionRoleArn` | string | no |  | The Amazon Resource Name (ARN) of the task execution role that grants the Amazon ECS container agent permission to make Amazon Web Services API calls on your behalf. For informationabout the required IAM roles for Amazon ECS, see [IAM roles for Amazon ECS](https://docs.aws.amazon.com/AmazonECS/latest/developerguide/security-ecs-iam-role-overview.html) in the Amazon Elastic Container Service Developer Guide. |
| `networkMode` | [NetworkMode](shapes-2.md#networkmode) | no |  | The Docker networking mode to use for the containers in the task. The valid values are `none`, `bridge`, `awsvpc`, and `host`. If no network mode is specified, the default is `bridge`.<br>For Amazon ECS tasks on Fargate, the `awsvpc` network mode is required. For Amazon ECS tasks on Amazon EC2 Linux instances, any network mode can be used. For Amazon ECS tasks on Amazon EC2 Windows instances, `<default>` or `awsvpc` can be used. If the network mode is set to `none`, you cannot specify port mappings in your container definitions, and the tasks containers do not have external connectivity. The `host` and `awsvpc` network modes offer the highest networking performance for containers because they use the EC2 network stack instead of the virtualized network stack provided by the `bridge` mode.<br>With the `host` and `awsvpc` network modes, exposed container ports are mapped directly to the corresponding host port (for the `host` network mode) or the attached elastic network interface port (for the `awsvpc` network mode), so you cannot take advantage of dynamic host port mappings.<br>Important:<br>When using the `host` network mode, you should not run containers using the root user (UID 0). It is considered best practice to use a non-root user.<br>If the network mode is `awsvpc`, the task is allocated an elastic network interface, and you must specify a [NetworkConfiguration](https://docs.aws.amazon.com/AmazonECS/latest/APIReference/API_NetworkConfiguration.html) value when you create a service or run a task with the task definition. For more information, see [Task Networking](https://docs.aws.amazon.com/AmazonECS/latest/developerguide/task-networking.html) in the Amazon Elastic Container Service Developer Guide.<br>If the network mode is `host`, you cannot run multiple instantiations of the same task on a single container instance when port mappings are used. |
| `containerDefinitions` | list<[ContainerDefinition](shapes-4.md#containerdefinition)> | yes |  | A list of container definitions in JSON format that describe the different containers that make up your task. |
| `volumes` | list<[Volume](shapes-4.md#volume)> | no |  | A list of volume definitions in JSON format that containers in your task might use. |
| `placementConstraints` | list<[TaskDefinitionPlacementConstraint](shapes-3.md#taskdefinitionplacementconstraint)> | no |  | An array of placement constraint objects to use for the task. You can specify a maximum of 10 constraints for each task. This limit includes constraints in the task definition and those specified at runtime. |
| `requiresCompatibilities` | list<[Compatibility](shapes-1.md#compatibility)> | no |  | The task launch type that Amazon ECS validates the task definition against. A client exception is returned if the task definition doesn't validate against the compatibilities specified. If no value is specified, the parameter is omitted from the response. |
| `cpu` | string | no |  | The number of CPU units used by the task. It can be expressed as an integer using CPU units (for example, `1024`) or as a string using vCPUs (for example, `1 vCPU` or `1 vcpu`) in a task definition. String values are converted to an integer indicating the CPU units when the task definition is registered.<br>Note:<br>Task-level CPU and memory parameters are ignored for Windows containers. We recommend specifying container-level resources for Windows containers.<br>If you're using the EC2 launch type or external launch type, this field is optional. Supported values are between `128` CPU units (`0.125` vCPUs) and `196608` CPU units (`192` vCPUs). If you do not specify a value, the parameter is ignored.<br>This field is required for Fargate. For information about the valid values, see [Task size](https://docs.aws.amazon.com/AmazonECS/latest/developerguide/task_definition_parameters.html#task_size) in the Amazon Elastic Container Service Developer Guide. |
| `memory` | string | no |  | The amount of memory (in MiB) used by the task. It can be expressed as an integer using MiB (for example ,`1024`) or as a string using GB (for example, `1GB` or `1 GB`) in a task definition. String values are converted to an integer indicating the MiB when the task definition is registered.<br>Note:<br>Task-level CPU and memory parameters are ignored for Windows containers. We recommend specifying container-level resources for Windows containers.<br>If using the EC2 launch type, this field is optional.<br>If using the Fargate launch type, this field is required and you must use one of the following values. This determines your range of supported values for the `cpu` parameter.<br>The CPU units cannot be less than 1 vCPU when you use Windows containers on Fargate.<br>- 512 (0.5 GB), 1024 (1 GB), 2048 (2 GB) - Available `cpu` values: 256 (.25 vCPU)<br>- 1024 (1 GB), 2048 (2 GB), 3072 (3 GB), 4096 (4 GB) - Available `cpu` values: 512 (.5 vCPU)<br>- 2048 (2 GB), 3072 (3 GB), 4096 (4 GB), 5120 (5 GB), 6144 (6 GB), 7168 (7 GB), 8192 (8 GB) - Available `cpu` values: 1024 (1 vCPU)<br>- Between 4096 (4 GB) and 16384 (16 GB) in increments of 1024 (1 GB) - Available `cpu` values: 2048 (2 vCPU)<br>- Between 8192 (8 GB) and 30720 (30 GB) in increments of 1024 (1 GB) - Available `cpu` values: 4096 (4 vCPU)<br>- Between 16 GB and 60 GB in 4 GB increments - Available `cpu` values: 8192 (8 vCPU)<br>This option requires Linux platform `1.4.0` or later.<br>- Between 32GB and 120 GB in 8 GB increments - Available `cpu` values: 16384 (16 vCPU)<br>This option requires Linux platform `1.4.0` or later. |
| `tags` | list<[Tag](shapes-3.md#tag)> | no | length 0..50 | The metadata that you apply to the task definition to help you categorize and organize them. Each tag consists of a key and an optional value. You define both of them.<br>The following basic restrictions apply to tags:<br>- Maximum number of tags per resource - 50<br>- For each resource, each tag key must be unique, and each tag key can have only one value.<br>- Maximum key length - 128 Unicode characters in UTF-8<br>- Maximum value length - 256 Unicode characters in UTF-8<br>- If your tagging schema is used across multiple services and resources, remember that other services may have restrictions on allowed characters. Generally allowed characters are: letters, numbers, and spaces representable in UTF-8, and the following characters: + - = . \_ : / @.<br>- Tag keys and values are case-sensitive.<br>- Do not use `aws:`, `AWS:`, or any upper or lowercase combination of such as a prefix for either keys or values as it is reserved for Amazon Web Services use. You cannot edit or delete tag keys or values with this prefix. Tags with this prefix do not count against your tags per resource limit. |
| `pidMode` | [PidMode](shapes-2.md#pidmode) | no |  | The process namespace to use for the containers in the task. The valid values are `host` or `task`. On Fargate for Linux containers, the only valid value is `task`. For example, monitoring sidecars might need `pidMode` to access information about other containers running in the same task.<br>If `host` is specified, all containers within the tasks that specified the `host` PID mode on the same container instance share the same process namespace with the host Amazon EC2 instance.<br>If `task` is specified, all containers within the specified task share the same process namespace.<br>If no value is specified, the The default is a private namespace for each container.<br>If the `host` PID mode is used, there's a heightened risk of undesired process namespace exposure.<br>Note:<br>This parameter is not supported for Windows containers.<br>Note:<br>This parameter is only supported for tasks that are hosted on Fargate if the tasks are using platform version `1.4.0` or later (Linux). This isn't supported for Windows containers on Fargate. |
| `ipcMode` | [IpcMode](shapes-2.md#ipcmode) | no |  | The IPC resource namespace to use for the containers in the task. The valid values are `host`, `task`, or `none`. If `host` is specified, then all containers within the tasks that specified the `host` IPC mode on the same container instance share the same IPC resources with the host Amazon EC2 instance. If `task` is specified, all containers within the specified task share the same IPC resources. If `none` is specified, then IPC resources within the containers of a task are private and not shared with other containers in a task or on the container instance. If no value is specified, then the IPC resource namespace sharing depends on the Docker daemon setting on the container instance.<br>If the `host` IPC mode is used, be aware that there is a heightened risk of undesired IPC namespace expose.<br>If you are setting namespaced kernel parameters using `systemControls` for the containers in the task, the following will apply to your IPC resource namespace. For more information, see [System Controls](https://docs.aws.amazon.com/AmazonECS/latest/developerguide/task_definition_parameters.html) in the Amazon Elastic Container Service Developer Guide.<br>- For tasks that use the `host` IPC mode, IPC namespace related `systemControls` are not supported.<br>- For tasks that use the `task` IPC mode, IPC namespace related `systemControls` will apply to all containers within a task.<br>Note:<br>This parameter is not supported for Windows containers or tasks run on Fargate. |
| `proxyConfiguration` | [ProxyConfiguration](shapes-2.md#proxyconfiguration) | no |  | The configuration details for the App Mesh proxy.<br>For tasks hosted on Amazon EC2 instances, the container instances require at least version `1.26.0` of the container agent and at least version `1.26.0-1` of the `ecs-init` package to use a proxy configuration. If your container instances are launched from the Amazon ECS-optimized AMI version `20190301` or later, then they contain the required versions of the container agent and `ecs-init`. For more information, see [Amazon ECS-optimized AMI versions](https://docs.aws.amazon.com/AmazonECS/latest/developerguide/ecs-ami-versions.html) in the Amazon Elastic Container Service Developer Guide. |
| `inferenceAccelerators` | list<[InferenceAccelerator](shapes-2.md#inferenceaccelerator)> | no | deprecated: This feature is no longer available. | The Elastic Inference accelerators to use for the containers in the task. |
| `ephemeralStorage` | [EphemeralStorage](shapes-1.md#ephemeralstorage) | no |  | The amount of ephemeral storage to allocate for the task. This parameter is used to expand the total amount of ephemeral storage available, beyond the default amount, for tasks hosted on Fargate. For more information, see [Using data volumes in tasks](https://docs.aws.amazon.com/AmazonECS/latest/developerguide/using_data_volumes.html) in the Amazon ECS Developer Guide.<br>Note:<br>For tasks using the Fargate launch type, the task requires the following platforms:<br>- Linux platform version `1.4.0` or later. |
| `runtimePlatform` | [RuntimePlatform](shapes-2.md#runtimeplatform) | no |  | The operating system that your tasks definitions run on. |
| `enableFaultInjection` | boolean | no |  | Enables fault injection when you register your task definition and allows for fault injection requests to be accepted from the task's containers. The default value is `false`. |
| `trustedExecutionConfiguration` | [TrustedExecutionConfiguration](shapes-3.md#trustedexecutionconfiguration) | no |  | The trusted execution configuration for tasks that use this task definition, including the isolation mode and, if configured, an attestation policy.<br>Note:<br>Trusted execution is supported only for Amazon ECS Managed Instances. |

Response (`RegisterTaskDefinitionResponse`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `taskDefinition` | [TaskDefinition](shapes-4.md#taskdefinition) |  | The full description of the registered task definition. |
| `tags` | list<[Tag](shapes-3.md#tag)> | length 0..50 | The list of tags associated with the task definition. |

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`ClientException`](shapes-1.md#clientexception), [`InvalidParameterException`](shapes-2.md#invalidparameterexception), [`LimitExceededException`](shapes-2.md#limitexceededexception), [`ServerException`](shapes-3.md#serverexception)

Example from the model (`smithy.api#examples` of `RegisterTaskDefinition`, lines 21159-21205 of the model file, verbatim): To register a task definition

```json
          {
            "title": "To register a task definition",
            "documentation": "This example registers a task definition to the specified family.",
            "input": {
              "family": "sleep360",
              "taskRoleArn": "",
              "containerDefinitions": [
                {
                  "name": "sleep",
                  "image": "public.ecr.aws/docker/library/busybox:latest",
                  "cpu": 10,
                  "command": [
                    "sleep",
                    "360"
                  ],
                  "memory": 10,
                  "essential": true
                }
              ],
              "volumes": []
            },
            "output": {
              "taskDefinition": {
                "volumes": [],
                "taskDefinitionArn": "arn:aws:ecs:us-east-1:<aws_account_id>:task-definition/sleep360:19",
                "containerDefinitions": [
                  {
                    "environment": [],
                    "name": "sleep",
                    "mountPoints": [],
                    "image": "public.ecr.aws/docker/library/busybox:latest",
                    "cpu": 10,
                    "portMappings": [],
                    "command": [
                      "sleep",
                      "360"
                    ],
                    "memory": 10,
                    "essential": true,
                    "volumesFrom": []
                  }
                ],
                "family": "sleep360",
                "revision": 1
              }
            }
          }
```

### `RunTask`

- Starts a new task using the specified task definition.<br>Note:<br>On March 21, 2024, a change was made to resolve the task definition revision before authorization. When a task definition revision is not specified, authorization will occur using the latest revision of a task definition.<br>Note:<br>Amazon Elastic Inference (EI) is no longer available to customers.<br>You can allow Amazon ECS to place tasks for you, or you can customize how Amazon ECS places tasks using placement constraints and placement strategies. For more information, see [Scheduling Tasks](https://docs.aws.amazon.com/AmazonECS/latest/developerguide/scheduling_tasks.html) in the Amazon Elastic Container Service Developer Guide.<br>Alternatively, you can use `StartTask` to use your own scheduler or place tasks manually on specific container instances.<br>You can attach Amazon EBS volumes to Amazon ECS tasks by configuring the volume when creating or updating a service. For more information, see [Amazon EBS volumes](https://docs.aws.amazon.com/AmazonECS/latest/developerguide/ebs-volumes.html#ebs-volume-types) in the Amazon Elastic Container Service Developer Guide.<br>The Amazon ECS API follows an eventual consistency model. This is because of the distributed nature of the system supporting the API. This means that the result of an API command you run that affects your Amazon ECS resources might not be immediately visible to all subsequent commands you run. Keep this in mind when you carry out an API command that immediately follows a previous API command.<br>To manage eventual consistency, you can do the following:<br>- Confirm the state of the resource before you run a command to modify it. Run the DescribeTasks command using an exponential backoff algorithm to ensure that you allow enough time for the previous command to propagate through the system. To do this, run the DescribeTasks command repeatedly, starting with a couple of seconds of wait time and increasing gradually up to five minutes of wait time.<br>- Add wait time between subsequent commands, even if the DescribeTasks command returns an accurate response. Apply an exponential backoff algorithm starting with a couple of seconds of wait time, and increase gradually up to about five minutes of wait time.<br>If you get a `ConflictException` error, the `RunTask` request could not be processed due to conflicts. The provided `clientToken` is already in use with a different `RunTask` request. The `resourceIds` are the existing task ARNs which are already associated with the `clientToken`.<br>To fix this issue:<br>- Run `RunTask` with a unique `clientToken`.<br>- Run `RunTask` with the `clientToken` and the original set of parameters<br>If you get a `ClientException`error, the `RunTask` could not be processed because you use managed scaling and there is a capacity error because the quota of tasks in the `PROVISIONING` per cluster has been reached. For information about the service quotas, see [Amazon ECS service quotas](https://docs.aws.amazon.com/AmazonECS/latest/developerguide/service-quotas.html).
- HTTP: `POST /` with `X-Amz-Target: AmazonEC2ContainerServiceV20141113.RunTask`
- CLI: `aws ecs run-task`
- boto3: `run_task` (client `ecs`)
- IAM actions: `ecs:RunTask`, `ecs:TagResource`, `iam:PassRole`

Request (`RunTaskRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `capacityProviderStrategy` | list<[CapacityProviderStrategyItem](shapes-1.md#capacityproviderstrategyitem)> | no |  | The capacity provider strategy to use for the task.<br>Note:<br>If you want to use Amazon ECS Managed Instances, you must use the `capacityProviderStrategy` request parameter and omit the `launchType` request parameter.<br>If a `capacityProviderStrategy` is specified, the `launchType` parameter must be omitted. If no `capacityProviderStrategy` or `launchType` is specified, the `defaultCapacityProviderStrategy` for the cluster is used.<br>When you use cluster auto scaling, you must specify `capacityProviderStrategy` and not `launchType`.<br>A capacity provider strategy can contain a maximum of 20 capacity providers. |
| `cluster` | string | no |  | The short name or full Amazon Resource Name (ARN) of the cluster to run your task on. If you do not specify a cluster, the default cluster is assumed.<br>Each account receives a default cluster the first time you use the service, but you may also create other clusters. |
| `count` | integer | no |  | The number of instantiations of the specified task to place on your cluster. You can specify up to 10 tasks for each call. |
| `enableECSManagedTags` | boolean | no | model default `false` | Specifies whether to use Amazon ECS managed tags for the task. For more information, see [Tagging Your Amazon ECS Resources](https://docs.aws.amazon.com/AmazonECS/latest/developerguide/ecs-using-tags.html) in the Amazon Elastic Container Service Developer Guide. |
| `enableExecuteCommand` | boolean | no | model default `false` | Determines whether to use the execute command functionality for the containers in this task. If `true`, this enables execute command functionality on all containers in the task.<br>If `true`, then the task definition must have a task role, or you must provide one as an override. |
| `group` | string | no |  | The name of the task group to associate with the task. The default value is the family name of the task definition (for example, `family:my-family-name`). |
| `launchType` | [LaunchType](shapes-2.md#launchtype) | no |  | The infrastructure to run your standalone task on. For more information, see [Amazon ECS launch types](https://docs.aws.amazon.com/AmazonECS/latest/developerguide/launch_types.html) in the Amazon Elastic Container Service Developer Guide.<br>Note:<br>If you want to use Amazon ECS Managed Instances, you must use the `capacityProviderStrategy` request parameter and omit the `launchType` request parameter.<br>The `FARGATE` launch type runs your tasks on Fargate On-Demand infrastructure.<br>Note:<br>Fargate Spot infrastructure is available for use but a capacity provider strategy must be used. For more information, see [Fargate capacity providers](https://docs.aws.amazon.com/AmazonECS/latest/developerguide/fargate-capacity-providers.html) in the Amazon ECS Developer Guide.<br>The `EC2` launch type runs your tasks on Amazon EC2 instances registered to your cluster.<br>The `EXTERNAL` launch type runs your tasks on your on-premises server or virtual machine (VM) capacity registered to your cluster.<br>A task can use either a launch type or a capacity provider strategy. If a `launchType` is specified, the `capacityProviderStrategy` parameter must be omitted.<br>When you use cluster auto scaling, you must specify `capacityProviderStrategy` and not `launchType`. |
| `networkConfiguration` | [NetworkConfiguration](shapes-2.md#networkconfiguration) | no |  | The network configuration for the task. This parameter is required for task definitions that use the `awsvpc` network mode to receive their own elastic network interface, and it isn't supported for other network modes. For more information, see [Task networking](https://docs.aws.amazon.com/AmazonECS/latest/developerguide/task-networking.html) in the Amazon Elastic Container Service Developer Guide. |
| `overrides` | [TaskOverride](shapes-3.md#taskoverride) | no |  | A list of container overrides in JSON format that specify the name of a container in the specified task definition and the overrides it should receive. You can override the default command for a container (that's specified in the task definition or Docker image) with a `command` override. You can also override existing environment variables (that are specified in the task definition or Docker image) on a container or add new environment variables to it with an `environment` override.<br>A total of 8192 characters are allowed for overrides. This limit includes the JSON formatting characters of the override structure. |
| `placementConstraints` | list<[PlacementConstraint](shapes-2.md#placementconstraint)> | no |  | An array of placement constraint objects to use for the task. You can specify up to 10 constraints for each task (including constraints in the task definition and those specified at runtime). |
| `placementStrategy` | list<[PlacementStrategy](shapes-2.md#placementstrategy)> | no |  | The placement strategy objects to use for the task. You can specify a maximum of 5 strategy rules for each task. |
| `platformVersion` | string | no |  | The platform version the task uses. A platform version is only specified for tasks hosted on Fargate. If one isn't specified, the `LATEST` platform version is used. For more information, see [Fargate platform versions](https://docs.aws.amazon.com/AmazonECS/latest/developerguide/platform_versions.html) in the Amazon Elastic Container Service Developer Guide. |
| `propagateTags` | [PropagateTags](shapes-2.md#propagatetags) | no |  | Specifies whether to propagate the tags from the task definition to the task. If no value is specified, the tags aren't propagated. Tags can only be propagated to the task during task creation. To add tags to a task after task creation, use the[TagResource](https://docs.aws.amazon.com/AmazonECS/latest/APIReference/API_TagResource.html) API action.<br>Note:<br>An error will be received if you specify the `SERVICE` option when running a task. |
| `referenceId` | string | no |  | This parameter is only used by Amazon ECS. It is not intended for use by customers. |
| `startedBy` | string | no |  | An optional tag specified when a task is started. For example, if you automatically trigger a task to run a batch process job, you could apply a unique identifier for that job to your task with the `startedBy` parameter. You can then identify which tasks belong to that job by filtering the results of a [ListTasks](https://docs.aws.amazon.com/AmazonECS/latest/APIReference/API_ListTasks.html) call with the `startedBy` value. Up to 128 letters (uppercase and lowercase), numbers, hyphens (-), forward slash (/), and underscores (\_) are allowed.<br>If a task is started by an Amazon ECS service, then the `startedBy` parameter contains the deployment ID of the service that starts it. |
| `tags` | list<[Tag](shapes-3.md#tag)> | no | length 0..50 | The metadata that you apply to the task to help you categorize and organize them. Each tag consists of a key and an optional value, both of which you define.<br>The following basic restrictions apply to tags:<br>- Maximum number of tags per resource - 50<br>- For each resource, each tag key must be unique, and each tag key can have only one value.<br>- Maximum key length - 128 Unicode characters in UTF-8<br>- Maximum value length - 256 Unicode characters in UTF-8<br>- If your tagging schema is used across multiple services and resources, remember that other services may have restrictions on allowed characters. Generally allowed characters are: letters, numbers, and spaces representable in UTF-8, and the following characters: + - = . \_ : / @.<br>- Tag keys and values are case-sensitive.<br>- Do not use `aws:`, `AWS:`, or any upper or lowercase combination of such as a prefix for either keys or values as it is reserved for Amazon Web Services use. You cannot edit or delete tag keys or values with this prefix. Tags with this prefix do not count against your tags per resource limit. |
| `taskDefinition` | string | yes |  | The `family` and `revision` (`family:revision`) or full ARN of the task definition to run. If a `revision` isn't specified, the latest `ACTIVE` revision is used.<br>The full ARN value must match the value that you specified as the `Resource` of the principal's permissions policy.<br>When you specify a task definition, you must either specify a specific revision, or all revisions in the ARN.<br>To specify a specific revision, include the revision number in the ARN. For example, to specify revision 2, use `arn:aws:ecs:us-east-1:111122223333:task-definition/TaskFamilyName:2`.<br>To specify all revisions, use the wildcard (\*) in the ARN. For example, to specify all revisions, use `arn:aws:ecs:us-east-1:111122223333:task-definition/TaskFamilyName:*`.<br>For more information, see [Policy Resources for Amazon ECS](https://docs.aws.amazon.com/AmazonECS/latest/developerguide/security_iam_service-with-iam.html#security_iam_service-with-iam-id-based-policies-resources) in the Amazon Elastic Container Service Developer Guide. |
| `clientToken` | string | no |  | An identifier that you provide to ensure the idempotency of the request. It must be unique and is case sensitive. Up to 64 characters are allowed. The valid characters are characters in the range of 33-126, inclusive. For more information, see [Ensuring idempotency](https://docs.aws.amazon.com/AmazonECS/latest/APIReference/ECS_Idempotency.html). |
| `volumeConfigurations` | list<[TaskVolumeConfiguration](shapes-3.md#taskvolumeconfiguration)> | no |  | The details of the volume that was `configuredAtLaunch`. You can configure the size, volumeType, IOPS, throughput, snapshot and encryption in [TaskManagedEBSVolumeConfiguration](https://docs.aws.amazon.com/AmazonECS/latest/APIReference/API_TaskManagedEBSVolumeConfiguration.html). The `name` of the volume must match the `name` from the task definition. |

Response (`RunTaskResponse`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `tasks` | list<[Task](shapes-3.md#task)> |  | A full description of the tasks that were run. The tasks that were successfully placed on your cluster are described here. |
| `failures` | list<[Failure](shapes-1.md#failure)> |  | Any failures associated with the call.<br>For information about how to address failures, see [Service event messages](https://docs.aws.amazon.com/AmazonECS/latest/developerguide/service-event-messages.html#service-event-messages-list) and [API failure reasons](https://docs.aws.amazon.com/AmazonECS/latest/developerguide/api_failures_messages.html) in the Amazon Elastic Container Service Developer Guide. |

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`BlockedException`](shapes-1.md#blockedexception), [`ClientException`](shapes-1.md#clientexception), [`ClusterNotFoundException`](shapes-1.md#clusternotfoundexception), [`ConflictException`](shapes-1.md#conflictexception), [`InvalidParameterException`](shapes-2.md#invalidparameterexception), [`PlatformTaskDefinitionIncompatibilityException`](shapes-2.md#platformtaskdefinitionincompatibilityexception), [`PlatformUnknownException`](shapes-2.md#platformunknownexception), [`ServerException`](shapes-3.md#serverexception), [`UnsupportedFeatureException`](shapes-3.md#unsupportedfeatureexception)

Example from the model (`smithy.api#examples` of `RunTask`, lines 21660-21693 of the model file, verbatim): To run a task on your default cluster

```json
          {
            "title": "To run a task on your default cluster",
            "documentation": "This example runs the specified task definition on your default cluster.",
            "input": {
              "cluster": "default",
              "taskDefinition": "sleep360:1"
            },
            "output": {
              "tasks": [
                {
                  "taskArn": "arn:aws:ecs:us-east-1:<aws_account_id>:task/default/a9f21ea7-c9f5-44b1-b8e6-b31f50ed33c0",
                  "overrides": {
                    "containerOverrides": [
                      {
                        "name": "sleep"
                      }
                    ]
                  },
                  "lastStatus": "PENDING",
                  "containerInstanceArn": "arn:aws:ecs:us-east-1:<aws_account_id>:container-instance/default/ffe3d344-77e2-476c-a4d0-bf560ad50acb",
                  "desiredStatus": "RUNNING",
                  "taskDefinitionArn": "arn:aws:ecs:us-east-1:<aws_account_id>:task-definition/sleep360:1",
                  "containers": [
                    {
                      "containerArn": "arn:aws:ecs:us-east-1:<aws_account_id>:container/default/58591c8e-be29-4ddf-95aa-ee459d4c59fd",
                      "taskArn": "arn:aws:ecs:us-east-1:<aws_account_id>:task/default/a9f21ea7-c9f5-44b1-b8e6-b31f50ed33c0",
                      "lastStatus": "PENDING",
                      "name": "sleep"
                    }
                  ]
                }
              ]
            }
          }
```

### `StartTask`

- Starts a new task from the specified task definition on the specified container instance or instances.<br>Note:<br>On March 21, 2024, a change was made to resolve the task definition revision before authorization. When a task definition revision is not specified, authorization will occur using the latest revision of a task definition.<br>Note:<br>Amazon Elastic Inference (EI) is no longer available to customers.<br>Alternatively, you can use`RunTask` to place tasks for you. For more information, see [Scheduling Tasks](https://docs.aws.amazon.com/AmazonECS/latest/developerguide/scheduling_tasks.html) in the Amazon Elastic Container Service Developer Guide.<br>You can attach Amazon EBS volumes to Amazon ECS tasks by configuring the volume when creating or updating a service. For more information, see [Amazon EBS volumes](https://docs.aws.amazon.com/AmazonECS/latest/developerguide/ebs-volumes.html#ebs-volume-types) in the Amazon Elastic Container Service Developer Guide.
- HTTP: `POST /` with `X-Amz-Target: AmazonEC2ContainerServiceV20141113.StartTask`
- CLI: `aws ecs start-task`
- boto3: `start_task` (client `ecs`)
- IAM actions: `ecs:StartTask`, `ecs:TagResource`, `iam:PassRole`

Request (`StartTaskRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `cluster` | string | no |  | The short name or full Amazon Resource Name (ARN) of the cluster where to start your task. If you do not specify a cluster, the default cluster is assumed. |
| `containerInstances` | list<string> | yes |  | The container instance IDs or full ARN entries for the container instances where you would like to place your task. You can specify up to 10 container instances. |
| `enableECSManagedTags` | boolean | no | model default `false` | Specifies whether to use Amazon ECS managed tags for the task. For more information, see [Tagging Your Amazon ECS Resources](https://docs.aws.amazon.com/AmazonECS/latest/developerguide/ecs-using-tags.html) in the Amazon Elastic Container Service Developer Guide. |
| `enableExecuteCommand` | boolean | no | model default `false` | Whether or not the execute command functionality is turned on for the task. If `true`, this turns on the execute command functionality on all containers in the task. |
| `group` | string | no |  | The name of the task group to associate with the task. The default value is the family name of the task definition (for example, family:my-family-name). |
| `networkConfiguration` | [NetworkConfiguration](shapes-2.md#networkconfiguration) | no |  | The VPC subnet and security group configuration for tasks that receive their own elastic network interface by using the `awsvpc` networking mode. |
| `overrides` | [TaskOverride](shapes-3.md#taskoverride) | no |  | A list of container overrides in JSON format that specify the name of a container in the specified task definition and the overrides it receives. You can override the default command for a container (that's specified in the task definition or Docker image) with a `command` override. You can also override existing environment variables (that are specified in the task definition or Docker image) on a container or add new environment variables to it with an `environment` override.<br>Note:<br>A total of 8192 characters are allowed for overrides. This limit includes the JSON formatting characters of the override structure. |
| `propagateTags` | [PropagateTags](shapes-2.md#propagatetags) | no |  | Specifies whether to propagate the tags from the task definition or the service to the task. If no value is specified, the tags aren't propagated. |
| `referenceId` | string | no |  | This parameter is only used by Amazon ECS. It is not intended for use by customers. |
| `startedBy` | string | no |  | An optional tag specified when a task is started. For example, if you automatically trigger a task to run a batch process job, you could apply a unique identifier for that job to your task with the `startedBy` parameter. You can then identify which tasks belong to that job by filtering the results of a [ListTasks](https://docs.aws.amazon.com/AmazonECS/latest/APIReference/API_ListTasks.html) call with the `startedBy` value. Up to 36 letters (uppercase and lowercase), numbers, hyphens (-), forward slash (/), and underscores (\_) are allowed.<br>If a task is started by an Amazon ECS service, the `startedBy` parameter contains the deployment ID of the service that starts it. |
| `tags` | list<[Tag](shapes-3.md#tag)> | no | length 0..50 | The metadata that you apply to the task to help you categorize and organize them. Each tag consists of a key and an optional value, both of which you define.<br>The following basic restrictions apply to tags:<br>- Maximum number of tags per resource - 50<br>- For each resource, each tag key must be unique, and each tag key can have only one value.<br>- Maximum key length - 128 Unicode characters in UTF-8<br>- Maximum value length - 256 Unicode characters in UTF-8<br>- If your tagging schema is used across multiple services and resources, remember that other services may have restrictions on allowed characters. Generally allowed characters are: letters, numbers, and spaces representable in UTF-8, and the following characters: + - = . \_ : / @.<br>- Tag keys and values are case-sensitive.<br>- Do not use `aws:`, `AWS:`, or any upper or lowercase combination of such as a prefix for either keys or values as it is reserved for Amazon Web Services use. You cannot edit or delete tag keys or values with this prefix. Tags with this prefix do not count against your tags per resource limit. |
| `taskDefinition` | string | yes |  | The `family` and `revision` (`family:revision`) or full ARN of the task definition to start. If a `revision` isn't specified, the latest `ACTIVE` revision is used. |
| `volumeConfigurations` | list<[TaskVolumeConfiguration](shapes-3.md#taskvolumeconfiguration)> | no |  | The details of the volume that was `configuredAtLaunch`. You can configure the size, volumeType, IOPS, throughput, snapshot and encryption in [TaskManagedEBSVolumeConfiguration](https://docs.aws.amazon.com/AmazonECS/latest/APIReference/API_TaskManagedEBSVolumeConfiguration.html). The `name` of the volume must match the `name` from the task definition. |

Response (`StartTaskResponse`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `tasks` | list<[Task](shapes-3.md#task)> |  | A full description of the tasks that were started. Each task that was successfully placed on your container instances is described. |
| `failures` | list<[Failure](shapes-1.md#failure)> |  | Any failures associated with the call. |

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`ClientException`](shapes-1.md#clientexception), [`ClusterNotFoundException`](shapes-1.md#clusternotfoundexception), [`InvalidParameterException`](shapes-2.md#invalidparameterexception), [`NamespaceNotFoundException`](shapes-2.md#namespacenotfoundexception), [`ServerException`](shapes-3.md#serverexception), [`UnsupportedFeatureException`](shapes-3.md#unsupportedfeatureexception)

Example from the model (`smithy.api#examples` of `StartTask`, lines 23967-24016 of the model file, verbatim): To start a new task

```json
          {
            "title": "To start a new task",
            "documentation": "This example starts a new task in the cluster \"MyCluster\" on the specified container instance using the latest revision of the \"hello-world\" task definition.",
            "input": {
              "cluster": "MyCluster",
              "containerInstances": [
                "4c543eed-f83f-47da-b1d8-3d23f1da4c64"
              ],
              "taskDefinition": "hello-world"
            },
            "output": {
              "tasks": [
                {
                  "clusterArn": "arn:aws:ecs:us-east-1:012345678910:cluster/default",
                  "containerInstanceArn": "arn:aws:ecs:us-east-1:012345678910:container-instance/default/4c543eed-f83f-47da-b1d8-3d23f1da4c64",
                  "containers": [
                    {
                      "containerArn": "arn:aws:ecs:us-east-1:012345678910:container/e76594d4-27e1-4c74-98b5-46a6435eb769",
                      "lastStatus": "PENDING",
                      "name": "wordpress",
                      "taskArn": "arn:aws:ecs:us-east-1:012345678910:task/default/fdf2c302-468c-4e55-b884-5331d816e7fb"
                    },
                    {
                      "containerArn": "arn:aws:ecs:us-east-1:012345678910:container/default/b19106ea-4fa8-4f1d-9767-96922c82b070",
                      "lastStatus": "PENDING",
                      "name": "mysql",
                      "taskArn": "arn:aws:ecs:us-east-1:012345678910:task/default/fdf2c302-468c-4e55-b884-5331d816e7fb"
                    }
                  ],
                  "createdAt": 1479765460.842,
                  "desiredStatus": "RUNNING",
                  "lastStatus": "PENDING",
                  "overrides": {
                    "containerOverrides": [
                      {
                        "name": "wordpress"
                      },
                      {
                        "name": "mysql"
                      }
                    ]
                  },
                  "taskArn": "arn:aws:ecs:us-east-1:012345678910:task/default/fdf2c302-468c-4e55-b884-5331d816e7fb",
                  "taskDefinitionArn": "arn:aws:ecs:us-east-1:012345678910:task-definition/hello_world:6",
                  "version": 1
                }
              ],
              "failures": []
            }
          }
```

### `StopServiceDeployment`

- Stops an ongoing service deployment.<br>The following stop types are avaiable:<br>- ROLLBACK - This option rolls back the service deployment to the previous service revision.<br>You can use this option even if you didn't configure the service deployment for the rollback option.<br>For more information, see [Stopping Amazon ECS service deployments](https://docs.aws.amazon.com/AmazonECS/latest/developerguide/stop-service-deployment.html) in the Amazon Elastic Container Service Developer Guide.
- HTTP: `POST /` with `X-Amz-Target: AmazonEC2ContainerServiceV20141113.StopServiceDeployment`
- CLI: `aws ecs stop-service-deployment`
- boto3: `stop_service_deployment` (client `ecs`)
- IAM actions: `ecs:StopServiceDeployment`

Request (`StopServiceDeploymentRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `serviceDeploymentArn` | string | yes |  | The ARN of the service deployment that you want to stop. |
| `stopType` | [StopServiceDeploymentStopType](shapes-3.md#stopservicedeploymentstoptype) | no |  | How you want Amazon ECS to stop the service.<br>The valid values are `ROLLBACK`. |

Response (`StopServiceDeploymentResponse`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `serviceDeploymentArn` | string |  | The ARN of the stopped service deployment. |

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`ClientException`](shapes-1.md#clientexception), [`ConflictException`](shapes-1.md#conflictexception), [`InvalidParameterException`](shapes-2.md#invalidparameterexception), [`ServerException`](shapes-3.md#serverexception), [`ServiceDeploymentNotFoundException`](shapes-3.md#servicedeploymentnotfoundexception), [`UnsupportedFeatureException`](shapes-3.md#unsupportedfeatureexception)

Example from the model (`smithy.api#examples` of `StopServiceDeployment`, lines 24195-24205 of the model file, verbatim): To stop a service deployment

```json
          {
            "title": "To stop a service deployment",
            "documentation": "This example stops the service deployment using the ROLLBACK option.",
            "input": {
              "serviceDeploymentArn": "arn:aws:ecs:us-east-1:123456789012:service-deployment/MyCluster/MyService/r9i43YFjvgF_xlg7m2eJ1r",
              "stopType": "ROLLBACK"
            },
            "output": {
              "serviceDeploymentArn": "arn:aws:ecs:us-east-1:123456789012:service-deployment/MyCluster/MyService/r9i43YFjvgF_xlg7m2eJ1r"
            }
          }
```

### `StopTask`

- Stops a running task. Any tags associated with the task will be deleted.<br>When you call `StopTask` on a task, the equivalent of `docker stop` is issued to the containers running in the task. This results in a stop signal value and a default 30-second timeout, after which the `SIGKILL` value is sent and the containers are forcibly stopped. This signal can be defined in your container image with the `STOPSIGNAL` instruction and will default to `SIGTERM`. If the container handles the `SIGTERM` value gracefully and exits within 30 seconds from receiving it, no `SIGKILL` value is sent.<br>For Windows containers, POSIX signals do not work and runtime stops the container by sending a `CTRL_SHUTDOWN_EVENT`. For more information, see [Unable to react to graceful shutdown of (Windows) container #25982](https://github.com/moby/moby/issues/25982) on GitHub.<br>Note:<br>The default 30-second timeout can be configured on the Amazon ECS container agent with the `ECS_CONTAINER_STOP_TIMEOUT` variable. For more information, see [Amazon ECS Container Agent Configuration](https://docs.aws.amazon.com/AmazonECS/latest/developerguide/ecs-agent-config.html) in the Amazon Elastic Container Service Developer Guide.
- HTTP: `POST /` with `X-Amz-Target: AmazonEC2ContainerServiceV20141113.StopTask`
- CLI: `aws ecs stop-task`
- boto3: `stop_task` (client `ecs`)
- IAM actions: `ecs:StopTask`

Request (`StopTaskRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `cluster` | string | no |  | The short name or full Amazon Resource Name (ARN) of the cluster that hosts the task to stop. If you do not specify a cluster, the default cluster is assumed. |
| `task` | string | yes |  | Thefull Amazon Resource Name (ARN) of the task. |
| `reason` | string | no |  | An optional message specified when a task is stopped. For example, if you're using a custom scheduler, you can use this parameter to specify the reason for stopping the task here, and the message appears in subsequent [DescribeTasks](https://docs.aws.amazon.com/AmazonECS/latest/APIReference/API_DescribeTasks.html)> API operations on this task. |

Response (`StopTaskResponse`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `task` | [Task](shapes-3.md#task) |  | The task that was stopped. |

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`ClientException`](shapes-1.md#clientexception), [`ClusterNotFoundException`](shapes-1.md#clusternotfoundexception), [`InvalidParameterException`](shapes-2.md#invalidparameterexception), [`ServerException`](shapes-3.md#serverexception)

Example from the model (`smithy.api#examples` of `StopTask`, lines 24303-24359 of the model file, verbatim): To stop a task

```json
          {
            "title": "To stop a task",
            "documentation": "This example stops a task with ID \"1dc5c17a-422b-4dc4-b493-371970c6c4d6\" in cluster \"MyCluster\".",
            "input": {
              "cluster": "MyCluster",
              "task": "1dc5c17a-422b-4dc4-b493-371970c6c4d6",
              "reason": "testing stop task."
            },
            "output": {
              "task": {
                "clusterArn": "arn:aws:ecs:us-east-1:012345678910:cluster/MyCluster",
                "containerInstanceArn": "arn:aws:ecs:us-east-1:012345678910:container-instance/MyCluster/5991d8da-1d59-49d2-a31f-4230f9e73140",
                "containers": [
                  {
                    "containerArn": "arn:aws:ecs:us-east-1:012345678910:container/4df26bb4-f057-467b-a079-961675296e64",
                    "lastStatus": "RUNNING",
                    "name": "simple-app",
                    "networkBindings": [
                      {
                        "bindIP": "0.0.0.0",
                        "containerPort": 80,
                        "hostPort": 32774,
                        "protocol": "tcp"
                      }
                    ],
                    "taskArn": "arn:aws:ecs:us-east-1:012345678910:task/MyCluster/1dc5c17a-422b-4dc4-b493-371970c6c4d6"
                  },
                  {
                    "containerArn": "arn:aws:ecs:us-east-1:012345678910:container/e09064f7-7361-4c87-8ab9-8d073bbdbcb9",
                    "lastStatus": "RUNNING",
                    "name": "busybox",
                    "networkBindings": [],
                    "taskArn": "arn:aws:ecs:us-east-1:012345678910:task/MyCluster/1dc5c17a-422b-4dc4-b493-371970c6c4d6"
                  }
                ],
                "createdAt": 1476822811.295,
                "desiredStatus": "STOPPED",
                "lastStatus": "RUNNING",
                "overrides": {
                  "containerOverrides": [
                    {
                      "name": "simple-app"
                    },
                    {
                      "name": "busybox"
                    }
                  ]
                },
                "startedAt": 1476822833.998,
                "startedBy": "ecs-svc/9223370560032507596",
                "stoppedReason": "testing stop task.",
                "taskArn": "arn:aws:ecs:us-east-1:012345678910:task/1dc5c17a-422b-4dc4-b493-371970c6c4d6",
                "taskDefinitionArn": "arn:aws:ecs:us-east-1:012345678910:task-definition/console-sample-app-dynamic-ports:1",
                "version": 0
              }
            }
          }
```

### `SubmitAttachmentStateChanges`

- Note:<br>This action is only used by the Amazon ECS agent, and it is not intended for use outside of the agent.<br>Sent to acknowledge that an attachment changed states.
- HTTP: `POST /` with `X-Amz-Target: AmazonEC2ContainerServiceV20141113.SubmitAttachmentStateChanges`
- CLI: `aws ecs submit-attachment-state-changes`
- boto3: `submit_attachment_state_changes` (client `ecs`)
- IAM actions: `ecs:SubmitAttachmentStateChanges`

Request (`SubmitAttachmentStateChangesRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `cluster` | string | no |  | The short name or full ARN of the cluster that hosts the container instance the attachment belongs to. |
| `attachments` | list<[AttachmentStateChange](shapes-1.md#attachmentstatechange)> | yes |  | Any attachments associated with the state change request. |

Response (`SubmitAttachmentStateChangesResponse`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `acknowledgment` | string |  | Acknowledgement of the state change. |

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`ClientException`](shapes-1.md#clientexception), [`ClusterNotFoundException`](shapes-1.md#clusternotfoundexception), [`InvalidParameterException`](shapes-2.md#invalidparameterexception), [`ServerException`](shapes-3.md#serverexception)

### `SubmitContainerStateChange`

- Note:<br>This action is only used by the Amazon ECS agent, and it is not intended for use outside of the agent.<br>Sent to acknowledge that a container changed states.
- HTTP: `POST /` with `X-Amz-Target: AmazonEC2ContainerServiceV20141113.SubmitContainerStateChange`
- CLI: `aws ecs submit-container-state-change`
- boto3: `submit_container_state_change` (client `ecs`)
- IAM actions: `ecs:SubmitContainerStateChange`

Request (`SubmitContainerStateChangeRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `cluster` | string | no |  | The short name or full ARN of the cluster that hosts the container. |
| `task` | string | no |  | The task ID or full Amazon Resource Name (ARN) of the task that hosts the container. |
| `containerName` | string | no |  | The name of the container. |
| `runtimeId` | string | no |  | The ID of the Docker container. |
| `status` | string | no |  | The status of the state change request. |
| `exitCode` | integer | no |  | The exit code that's returned for the state change request. |
| `reason` | string | no |  | The reason for the state change request. |
| `networkBindings` | list<[NetworkBinding](shapes-3.md#networkbinding)> | no |  | The network bindings of the container. |

Response (`SubmitContainerStateChangeResponse`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `acknowledgment` | string |  | Acknowledgement of the state change. |

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`ClientException`](shapes-1.md#clientexception), [`ClusterNotFoundException`](shapes-1.md#clusternotfoundexception), [`InvalidParameterException`](shapes-2.md#invalidparameterexception), [`ServerException`](shapes-3.md#serverexception)

### `SubmitTaskStateChange`

- Note:<br>This action is only used by the Amazon ECS agent, and it is not intended for use outside of the agent.<br>Sent to acknowledge that a task changed states.
- HTTP: `POST /` with `X-Amz-Target: AmazonEC2ContainerServiceV20141113.SubmitTaskStateChange`
- CLI: `aws ecs submit-task-state-change`
- boto3: `submit_task_state_change` (client `ecs`)
- IAM actions: `ecs:SubmitTaskStateChange`

Request (`SubmitTaskStateChangeRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `cluster` | string | no |  | The short name or full Amazon Resource Name (ARN) of the cluster that hosts the task. |
| `task` | string | no |  | The task ID or full ARN of the task in the state change request. |
| `status` | string | no |  | The status of the state change request. |
| `reason` | string | no |  | The reason for the state change request. |
| `containers` | list<[ContainerStateChange](shapes-3.md#containerstatechange)> | no |  | Any containers that's associated with the state change request. |
| `attachments` | list<[AttachmentStateChange](shapes-1.md#attachmentstatechange)> | no |  | Any attachments associated with the state change request. |
| `managedAgents` | list<[ManagedAgentStateChange](shapes-2.md#managedagentstatechange)> | no |  | The details for the managed agent that's associated with the task. |
| `pullStartedAt` | timestamp | no |  | The Unix timestamp for the time when the container image pull started. |
| `pullStoppedAt` | timestamp | no |  | The Unix timestamp for the time when the container image pull completed. |
| `executionStoppedAt` | timestamp | no |  | The Unix timestamp for the time when the task execution stopped. |

Response (`SubmitTaskStateChangeResponse`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `acknowledgment` | string |  | Acknowledgement of the state change. |

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`ClientException`](shapes-1.md#clientexception), [`ClusterNotFoundException`](shapes-1.md#clusternotfoundexception), [`InvalidParameterException`](shapes-2.md#invalidparameterexception), [`ServerException`](shapes-3.md#serverexception)

### `TagResource`

- Associates the specified tags to a resource with the specified `resourceArn`. If existing tags on a resource aren't specified in the request parameters, they aren't changed. When a resource is deleted, the tags that are associated with that resource are deleted as well.
- HTTP: `POST /` with `X-Amz-Target: AmazonEC2ContainerServiceV20141113.TagResource`
- CLI: `aws ecs tag-resource`
- boto3: `tag_resource` (client `ecs`)
- IAM actions: `ecs:TagResource`

Request (`TagResourceRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `resourceArn` | string | yes |  | The Amazon Resource Name (ARN) of the resource to add tags to. Currently, the supported resources are Amazon ECS capacity providers, tasks, services, task definitions, clusters, and container instances.<br>In order to tag a service that has the following ARN format, you need to migrate the service to the long ARN. For more information, see [Migrate an Amazon ECS short service ARN to a long ARN](https://docs.aws.amazon.com/AmazonECS/latest/developerguide/service-arn-migration.html) in the Amazon Elastic Container Service Developer Guide.<br>`arn:aws:ecs:region:aws_account_id:service/service-name`<br>After the migration is complete, the service has the long ARN format, as shown below. Use this ARN to tag the service.<br>`arn:aws:ecs:region:aws_account_id:service/cluster-name/service-name`<br>If you try to tag a service with a short ARN, you receive an `InvalidParameterException` error. |
| `tags` | list<[Tag](shapes-3.md#tag)> | yes | length 0..50 | The tags to add to the resource. A tag is an array of key-value pairs.<br>The following basic restrictions apply to tags:<br>- Maximum number of tags per resource - 50<br>- For each resource, each tag key must be unique, and each tag key can have only one value.<br>- Maximum key length - 128 Unicode characters in UTF-8<br>- Maximum value length - 256 Unicode characters in UTF-8<br>- If your tagging schema is used across multiple services and resources, remember that other services may have restrictions on allowed characters. Generally allowed characters are: letters, numbers, and spaces representable in UTF-8, and the following characters: + - = . \_ : / @.<br>- Tag keys and values are case-sensitive.<br>- Do not use `aws:`, `AWS:`, or any upper or lowercase combination of such as a prefix for either keys or values as it is reserved for Amazon Web Services use. You cannot edit or delete tag keys or values with this prefix. Tags with this prefix do not count against your tags per resource limit. |

Response (`TagResourceResponse`):

(no members)

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`ClientException`](shapes-1.md#clientexception), [`ClusterNotFoundException`](shapes-1.md#clusternotfoundexception), [`InvalidParameterException`](shapes-2.md#invalidparameterexception), [`LimitExceededException`](shapes-2.md#limitexceededexception), [`ResourceNotFoundException`](shapes-2.md#resourcenotfoundexception), [`ServerException`](shapes-3.md#serverexception)

Example from the model (`smithy.api#examples` of `TagResource`, lines 24865-24878 of the model file, verbatim): To tag a cluster.

```json
          {
            "title": "To tag a cluster.",
            "documentation": "This example tags the 'dev' cluster with key 'team' and value 'dev'.",
            "input": {
              "resourceArn": "arn:aws:ecs:region:aws_account_id:cluster/dev",
              "tags": [
                {
                  "key": "team",
                  "value": "dev"
                }
              ]
            },
            "output": {}
          }
```

### `UntagResource`

- Deletes specified tags from a resource.
- HTTP: `POST /` with `X-Amz-Target: AmazonEC2ContainerServiceV20141113.UntagResource`
- CLI: `aws ecs untag-resource`
- boto3: `untag_resource` (client `ecs`)
- IAM actions: `ecs:UntagResource`

Request (`UntagResourceRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `resourceArn` | string | yes |  | The Amazon Resource Name (ARN) of the resource to delete tags from. Currently, the supported resources are Amazon ECS capacity providers, tasks, services, task definitions, clusters, and container instances. |
| `tagKeys` | list<string> | yes |  | The keys of the tags to be removed. |

Response (`UntagResourceResponse`):

(no members)

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`ClientException`](shapes-1.md#clientexception), [`ClusterNotFoundException`](shapes-1.md#clusternotfoundexception), [`InvalidParameterException`](shapes-2.md#invalidparameterexception), [`ResourceNotFoundException`](shapes-2.md#resourcenotfoundexception), [`ServerException`](shapes-3.md#serverexception)

Example from the model (`smithy.api#examples` of `UntagResource`, lines 26507-26517 of the model file, verbatim): To untag a cluster.

```json
          {
            "title": "To untag a cluster.",
            "documentation": "This example deletes the 'team' tag from the 'dev' cluster.",
            "input": {
              "resourceArn": "arn:aws:ecs:region:aws_account_id:cluster/dev",
              "tagKeys": [
                "team"
              ]
            },
            "output": {}
          }
```

### `UpdateCapacityProvider`

- Modifies the parameters for a capacity provider.<br>These changes only apply to new Amazon ECS Managed Instances, or EC2 instances, not existing ones.
- HTTP: `POST /` with `X-Amz-Target: AmazonEC2ContainerServiceV20141113.UpdateCapacityProvider`
- CLI: `aws ecs update-capacity-provider`
- boto3: `update_capacity_provider` (client `ecs`)
- IAM actions: `ecs:PutClusterCapacityProviders`, `ecs:UpdateCapacityProvider`, `iam:PassRole`

Request (`UpdateCapacityProviderRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `name` | string | yes |  | The name of the capacity provider to update. |
| `cluster` | string | no |  | The name of the cluster that contains the capacity provider to update. Managed instances capacity providers are cluster-scoped and can only be updated within their associated cluster. |
| `autoScalingGroupProvider` | [AutoScalingGroupProviderUpdate](shapes-2.md#autoscalinggroupproviderupdate) | no |  | An object that represent the parameters to update for the Auto Scaling group capacity provider. |
| `managedInstancesProvider` | [UpdateManagedInstancesProviderConfiguration](shapes-4.md#updatemanagedinstancesproviderconfiguration) | no |  | The updated configuration for the Amazon ECS Managed Instances provider. You can modify the infrastructure role, instance launch template, and tag propagation settings. Changes take effect for new instances launched after the update. |

Response (`UpdateCapacityProviderResponse`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `capacityProvider` | [CapacityProvider](shapes-4.md#capacityprovider) |  | Details about the capacity provider. |

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`ClientException`](shapes-1.md#clientexception), [`ClusterNotFoundException`](shapes-1.md#clusternotfoundexception), [`InvalidParameterException`](shapes-2.md#invalidparameterexception), [`ServerException`](shapes-3.md#serverexception), [`UnsupportedFeatureException`](shapes-3.md#unsupportedfeatureexception)

Example from the model (`smithy.api#examples` of `UpdateCapacityProvider`, lines 26595-26628 of the model file, verbatim): To update a capacity provider's parameters

```json
          {
            "title": "To update a capacity provider's parameters",
            "documentation": "This example updates the targetCapacity and instanceWarmupPeriod parameters for the capacity provider MyCapacityProvider to 90 and 150 respectively.",
            "input": {
              "name": "MyCapacityProvider",
              "autoScalingGroupProvider": {
                "managedScaling": {
                  "status": "ENABLED",
                  "targetCapacity": 90,
                  "instanceWarmupPeriod": 150
                }
              }
            },
            "output": {
              "capacityProvider": {
                "capacityProviderArn": "arn:aws:ecs:us-east-1:123456789012:capacity-provider/MyCapacityProvider",
                "name": "MyCapacityProvider",
                "status": "ACTIVE",
                "autoScalingGroupProvider": {
                  "autoScalingGroupArn": "arn:aws:autoscaling:us-east-1:132456789012:autoScalingGroup:57ffcb94-11f0-4d6d-bf60-3bac5EXAMPLE:autoScalingGroupName/MyASG",
                  "managedScaling": {
                    "status": "ENABLED",
                    "targetCapacity": 90,
                    "minimumScalingStepSize": 1,
                    "maximumScalingStepSize": 10000,
                    "instanceWarmupPeriod": 150
                  },
                  "managedTerminationProtection": "ENABLED"
                },
                "updateStatus": "UPDATE_COMPLETE",
                "tags": []
              }
            }
          }
```

### `UpdateCluster`

- Updates the cluster.
- HTTP: `POST /` with `X-Amz-Target: AmazonEC2ContainerServiceV20141113.UpdateCluster`
- CLI: `aws ecs update-cluster`
- boto3: `update_cluster` (client `ecs`)
- IAM actions: `ecs:UpdateCluster`

Request (`UpdateClusterRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `cluster` | string | yes |  | The name of the cluster to modify the settings for. |
| `settings` | list<[ClusterSetting](shapes-1.md#clustersetting)> | no |  | The cluster settings for your cluster. |
| `configuration` | [ClusterConfiguration](shapes-2.md#clusterconfiguration) | no |  | The execute command configuration for the cluster. |
| `serviceConnectDefaults` | [ClusterServiceConnectDefaultsRequest](shapes-1.md#clusterserviceconnectdefaultsrequest) | no |  | Use this parameter to set a default Service Connect namespace. After you set a default Service Connect namespace, any new services with Service Connect turned on that are created in the cluster are added as client services in the namespace. This setting only applies to new services that set the `enabled` parameter to `true` in the `ServiceConnectConfiguration`. You can set the namespace of each service individually in the `ServiceConnectConfiguration` to override this default parameter.<br>Tasks that run in a namespace can use short names to connect to services in the namespace. Tasks can connect to services across all of the clusters in the namespace. Tasks connect through a managed proxy container that collects logs and metrics for increased visibility. Only the tasks that Amazon ECS services create are supported with Service Connect. For more information, see [Service Connect](https://docs.aws.amazon.com/AmazonECS/latest/developerguide/service-connect.html) in the Amazon Elastic Container Service Developer Guide. |

Response (`UpdateClusterResponse`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `cluster` | [Cluster](shapes-3.md#cluster) |  | Details about the cluster. |

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`ClientException`](shapes-1.md#clientexception), [`ClusterNotFoundException`](shapes-1.md#clusternotfoundexception), [`InvalidParameterException`](shapes-2.md#invalidparameterexception), [`NamespaceNotFoundException`](shapes-2.md#namespacenotfoundexception), [`ServerException`](shapes-3.md#serverexception)

Example from the model (`smithy.api#examples` of `UpdateCluster`, lines 26728-26811 of the model file, verbatim): To update a cluster's observability settings.

```json
          {
            "title": "To update a cluster's observability settings.",
            "documentation": "This example turns on enhanced containerInsights in an existing cluster. ",
            "input": {
              "cluster": "ECS-project-update-cluster",
              "settings": [
                {
                  "name": "containerInsights",
                  "value": "enhanced"
                }
              ]
            },
            "output": {
              "cluster": {
                "clusterArn": "arn:aws:ecs:us-west-2:123456789012:cluster/ECS-project-update-cluster",
                "clusterName": "ECS-project-update-cluster",
                "status": "ACTIVE",
                "registeredContainerInstancesCount": 0,
                "runningTasksCount": 0,
                "pendingTasksCount": 0,
                "activeServicesCount": 0,
                "statistics": [],
                "tags": [],
                "settings": [
                  {
                    "name": "containerInsights",
                    "value": "enhanced"
                  }
                ],
                "capacityProviders": [
                  "Infra-ECS-Cluster-ECS-project-update-cluster-d6bb6d5b-EC2CapacityProvider-3fIpdkLywwFt"
                ],
                "defaultCapacityProviderStrategy": [
                  {
                    "capacityProvider": "Infra-ECS-Cluster-ECS-project-update-cluster-d6bb6d5b-EC2CapacityProvider-3fIpdkLywwFt",
                    "weight": 1,
                    "base": 0
                  }
                ],
                "attachments": [
                  {
                    "id": "069d002b-7634-42e4-b1d4-544f4c8f6380",
                    "type": "as_policy",
                    "status": "CREATED",
                    "details": [
                      {
                        "name": "capacityProviderName",
                        "value": "Infra-ECS-Cluster-ECS-project-update-cluster-d6bb6d5b-EC2CapacityProvider-3fIpdkLywwFt"
                      },
                      {
                        "name": "scalingPolicyName",
                        "value": "ECSManagedAutoScalingPolicy-152363a6-8c65-484c-b721-42c3e070ae93"
                      }
                    ]
                  },
                  {
                    "id": "08b5b6ca-45e9-4209-a65d-e962a27c490a",
                    "type": "managed_draining",
                    "status": "CREATED",
                    "details": [
                      {
                        "name": "capacityProviderName",
                        "value": "Infra-ECS-Cluster-ECS-project-update-cluster-d6bb6d5b-EC2CapacityProvider-3fIpdkLywwFt"
                      },
                      {
                        "name": "autoScalingLifecycleHookName",
                        "value": "ecs-managed-draining-termination-hook"
                      }
                    ]
                  },
                  {
                    "id": "45d0b36f-8cff-46b6-9380-1288744802ab",
                    "type": "sc",
                    "status": "ATTACHED",
                    "details": []
                  }
                ],
                "attachmentsStatus": "UPDATE_COMPLETE",
                "serviceConnectDefaults": {
                  "namespace": "arn:aws:servicediscovery:us-west-2:123456789012:namespace/ns-igwrsylmy3kwvcdx"
                }
              }
            }
          },
```

Example from the model (`smithy.api#examples` of `UpdateCluster`, lines 26812-26904 of the model file, verbatim): To update a cluster's Service Connect defaults.

```json
          {
            "title": "To update a cluster's Service Connect defaults.",
            "documentation": "This example sets a default Service Connect namespace. ",
            "input": {
              "cluster": "ECS-project-update-cluster",
              "serviceConnectDefaults": {
                "namespace": "test"
              }
            },
            "output": {
              "cluster": {
                "clusterArn": "arn:aws:ecs:us-west-2:123456789012:cluster/ECS-project-update-cluster",
                "clusterName": "ECS-project-update-cluster",
                "status": "ACTIVE",
                "registeredContainerInstancesCount": 0,
                "runningTasksCount": 0,
                "pendingTasksCount": 0,
                "activeServicesCount": 0,
                "statistics": [],
                "tags": [],
                "settings": [
                  {
                    "name": "containerInsights",
                    "value": "enhanced"
                  }
                ],
                "capacityProviders": [
                  "Infra-ECS-Cluster-ECS-project-update-cluster-d6bb6d5b-EC2CapacityProvider-3fIpdkLywwFt"
                ],
                "defaultCapacityProviderStrategy": [
                  {
                    "capacityProvider": "Infra-ECS-Cluster-ECS-project-update-cluster-d6bb6d5b-EC2CapacityProvider-3fIpdkLywwFt",
                    "weight": 1,
                    "base": 0
                  }
                ],
                "attachments": [
                  {
                    "id": "069d002b-7634-42e4-b1d4-544f4c8f6380",
                    "type": "as_policy",
                    "status": "CREATED",
                    "details": [
                      {
                        "name": "capacityProviderName",
                        "value": "Infra-ECS-Cluster-ECS-project-update-cluster-d6bb6d5b-EC2CapacityProvider-3fIpdkLywwFt"
                      },
                      {
                        "name": "scalingPolicyName",
                        "value": "ECSManagedAutoScalingPolicy-152363a6-8c65-484c-b721-42c3e070ae93"
                      }
                    ]
                  },
                  {
                    "id": "08b5b6ca-45e9-4209-a65d-e962a27c490a",
                    "type": "managed_draining",
                    "status": "CREATED",
                    "details": [
                      {
                        "name": "capacityProviderName",
                        "value": "Infra-ECS-Cluster-ECS-project-update-cluster-d6bb6d5b-EC2CapacityProvider-3fIpdkLywwFt"
                      },
                      {
                        "name": "autoScalingLifecycleHookName",
                        "value": "ecs-managed-draining-termination-hook"
                      }
                    ]
                  },
                  {
                    "id": "45d0b36f-8cff-46b6-9380-1288744802ab",
                    "type": "sc",
                    "status": "DELETED",
                    "details": []
                  },
                  {
                    "id": "3e6890c3-609c-4832-91de-d6ca891b3ef1",
                    "type": "sc",
                    "status": "ATTACHED",
                    "details": []
                  },
                  {
                    "id": "961b8ec1-c2f1-4070-8495-e669b7668e90",
                    "type": "sc",
                    "status": "DELETED",
                    "details": []
                  }
                ],
                "attachmentsStatus": "UPDATE_COMPLETE",
                "serviceConnectDefaults": {
                  "namespace": "arn:aws:servicediscovery:us-west-2:123456789012:namespace/ns-dtjmxqpfi46ht7dr"
                }
              }
            }
          }
```

### `UpdateClusterSettings`

- Modifies the settings to use for a cluster.
- HTTP: `POST /` with `X-Amz-Target: AmazonEC2ContainerServiceV20141113.UpdateClusterSettings`
- CLI: `aws ecs update-cluster-settings`
- boto3: `update_cluster_settings` (client `ecs`)
- IAM actions: `ecs:UpdateClusterSettings`

Request (`UpdateClusterSettingsRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `cluster` | string | yes |  | The name of the cluster to modify the settings for. |
| `settings` | list<[ClusterSetting](shapes-1.md#clustersetting)> | yes |  | The setting to use by default for a cluster. This parameter is used to turn on CloudWatch Container Insights for a cluster. If this value is specified, it overrides the `containerInsights` value set with [PutAccountSetting](https://docs.aws.amazon.com/AmazonECS/latest/APIReference/API_PutAccountSetting.html) or [PutAccountSettingDefault](https://docs.aws.amazon.com/AmazonECS/latest/APIReference/API_PutAccountSettingDefault.html).<br>Important:<br>Currently, if you delete an existing cluster that does not have Container Insights turned on, and then create a new cluster with the same name with Container Insights tuned on, Container Insights will not actually be turned on. If you want to preserve the same name for your existing cluster and turn on Container Insights, you must wait 7 days before you can re-create it. |

Response (`UpdateClusterSettingsResponse`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `cluster` | [Cluster](shapes-3.md#cluster) |  | Details about the cluster |

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`ClientException`](shapes-1.md#clientexception), [`ClusterNotFoundException`](shapes-1.md#clusternotfoundexception), [`InvalidParameterException`](shapes-2.md#invalidparameterexception), [`ServerException`](shapes-3.md#serverexception), [`UpdateInProgressException`](shapes-3.md#updateinprogressexception)

Example from the model (`smithy.api#examples` of `UpdateClusterSettings`, lines 27001-27032 of the model file, verbatim): To update a cluster's settings

```json
          {
            "title": "To update a cluster's settings",
            "documentation": "This example enables CloudWatch Container Insights for the default cluster.",
            "input": {
              "cluster": "default",
              "settings": [
                {
                  "name": "containerInsights",
                  "value": "enabled"
                }
              ]
            },
            "output": {
              "cluster": {
                "clusterArn": "arn:aws:ecs:us-west-2:123456789012:cluster/MyCluster",
                "clusterName": "default",
                "status": "ACTIVE",
                "registeredContainerInstancesCount": 0,
                "runningTasksCount": 0,
                "pendingTasksCount": 0,
                "activeServicesCount": 0,
                "statistics": [],
                "tags": [],
                "settings": [
                  {
                    "name": "containerInsights",
                    "value": "enabled"
                  }
                ]
              }
            }
          }
```

### `UpdateContainerAgent`

- Updates the Amazon ECS container agent on a specified container instance. Updating the Amazon ECS container agent doesn't interrupt running tasks or services on the container instance. The process for updating the agent differs depending on whether your container instance was launched with the Amazon ECS-optimized AMI or another operating system.<br>Note:<br>The `UpdateContainerAgent` API isn't supported for container instances using the Amazon ECS-optimized Amazon Linux 2 (arm64) AMI. To update the container agent, you can update the `ecs-init` package. This updates the agent. For more information, see [Updating the Amazon ECS container agent](https://docs.aws.amazon.com/AmazonECS/latest/developerguide/agent-update-ecs-ami.html) in the Amazon Elastic Container Service Developer Guide.<br>Note:<br>Agent updates with the `UpdateContainerAgent` API operation do not apply to Windows container instances. We recommend that you launch new container instances to update the agent version in your Windows clusters.<br>The `UpdateContainerAgent` API requires an Amazon ECS-optimized AMI or Amazon Linux AMI with the `ecs-init` service installed and running. For help updating the Amazon ECS container agent on other operating systems, see [Manually updating the Amazon ECS container agent](https://docs.aws.amazon.com/AmazonECS/latest/developerguide/ecs-agent-update.html#manually_update_agent) in the Amazon Elastic Container Service Developer Guide.
- HTTP: `POST /` with `X-Amz-Target: AmazonEC2ContainerServiceV20141113.UpdateContainerAgent`
- CLI: `aws ecs update-container-agent`
- boto3: `update_container_agent` (client `ecs`)
- IAM actions: `ecs:UpdateContainerAgent`

Request (`UpdateContainerAgentRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `cluster` | string | no |  | The short name or full Amazon Resource Name (ARN) of the cluster that your container instance is running on. If you do not specify a cluster, the default cluster is assumed. |
| `containerInstance` | string | yes |  | The container instance ID or full ARN entries for the container instance where you would like to update the Amazon ECS container agent. |

Response (`UpdateContainerAgentResponse`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `containerInstance` | [ContainerInstance](shapes-4.md#containerinstance) |  | The container instance that the container agent was updated for. |

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`ClientException`](shapes-1.md#clientexception), [`ClusterNotFoundException`](shapes-1.md#clusternotfoundexception), [`InvalidParameterException`](shapes-2.md#invalidparameterexception), [`MissingVersionException`](shapes-2.md#missingversionexception), [`NoUpdateAvailableException`](shapes-2.md#noupdateavailableexception), [`ServerException`](shapes-3.md#serverexception), [`UpdateInProgressException`](shapes-3.md#updateinprogressexception)

Example from the model (`smithy.api#examples` of `UpdateContainerAgent`, lines 27124-27142 of the model file, verbatim): To update the container agent version on a container instance

```json
          {
            "title": "To update the container agent version on a container instance",
            "documentation": "This example updates the container agent version on the specified container instance in cluster MyCluster.",
            "input": {
              "cluster": "MyCluster",
              "containerInstance": "53ac7152-dcd1-4102-81f5-208962864132"
            },
            "output": {
              "containerInstance": {
                "agentConnected": true,
                "agentUpdateStatus": "PENDING",
                "versionInfo": {
                  "agentHash": "4023248",
                  "agentVersion": "1.0.0",
                  "dockerVersion": "DockerVersion: 1.5.0"
                }
              }
            }
          }
```

## Notes

- Source: https://github.com/aws/api-models-aws/blob/5f67801665323ce243c208079783ed895324e99a/models/ecs/service/2014-11-13/ecs-2014-11-13.json (api-models-aws commit `5f67801665323ce243c208079783ed895324e99a`, 2026-11-30). Generated from the Smithy JSON AST; descriptions are the model's `smithy.api#documentation` converted from HTML (paragraphs and list items joined with `<br>`).
- Deprecated: input members of the operation `RegisterTaskDefinition`: `inferenceAccelerators` is marked deprecated in the Smithy model (`smithy.api#deprecated`, message "This feature is no longer available.", since "2023-04-15").
- Source: https://docs.aws.amazon.com/service-authorization/latest/reference/list_ecs.html (Service Authorization Reference, retrieved 2026-12-01 as the Markdown twin https://docs.aws.amazon.com/service-authorization/latest/reference/full.md; CC BY-SA 4.0). IAM actions are the "IAM action" entries of the operation in the section "API operations defined by ..."; "not listed" means the documentation does not map the operation.
- Source: https://github.com/boto/botocore/blob/ba3471b9469e977642d72aea8df476b4dd26b2d1/botocore/data/ecs/2014-11-13/service-2.json (botocore 1.44.15: tag object `5fcd9d76a0711fdd02f93b0a402971921fdc2d9d`, commit `ba3471b9469e977642d72aea8df476b4dd26b2d1`; Apache-2.0). boto3 method names are botocore's `xform_name(operation, "_")` for operations present in that file.
- Not published: none for this service. The Service Authorization Reference JSON is used only for a local cross-check (it states no license); it maps no operation that the documentation leaves unmapped.
- Source: https://docs.aws.amazon.com/cli/latest/reference/ecs/index.html (AWS CLI v2 command reference 2.42.7, retrieved 2026-12-01). CLI commands are shown only when the reference lists them.

## Related

- [README](README.md)
