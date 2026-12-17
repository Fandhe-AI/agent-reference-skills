---
source: https://github.com/aws/api-models-aws/blob/5f67801665323ce243c208079783ed895324e99a/models/ecs/service/2014-11-13/ecs-2014-11-13.json
---

# Amazon EC2 Container Service operations (ecs) (part 5/5)

## Signature / Usage

Operations of `ecs` (sdkId `ECS`, protocol `awsJson1_1`), from the Smithy model. Nested types link to `shapes-N.md`.

## Options / Props

### `UpdateContainerInstancesState`

- Modifies the status of an Amazon ECS container instance.<br>Once a container instance has reached an `ACTIVE` state, you can change the status of a container instance to `DRAINING` to manually remove an instance from a cluster, for example to perform system updates, update the Docker daemon, or scale down the cluster size.<br>Important:<br>A container instance can't be changed to `DRAINING` until it has reached an `ACTIVE` status. If the instance is in any other status, an error will be received.<br>When you set a container instance to `DRAINING`, Amazon ECS prevents new tasks from being scheduled for placement on the container instance and replacement service tasks are started on other container instances in the cluster if the resources are available. Service tasks on the container instance that are in the `PENDING` state are stopped immediately.<br>Service tasks on the container instance that are in the `RUNNING` state are stopped and replaced according to the service's deployment configuration parameters, `minimumHealthyPercent` and `maximumPercent`. You can change the deployment configuration of your service using [UpdateService](https://docs.aws.amazon.com/AmazonECS/latest/APIReference/API_UpdateService.html).<br>- If `minimumHealthyPercent` is below 100%, the scheduler can ignore `desiredCount` temporarily during task replacement. For example, `desiredCount` is four tasks, a minimum of 50% allows the scheduler to stop two existing tasks before starting two new tasks. If the minimum is 100%, the service scheduler can't remove existing tasks until the replacement tasks are considered healthy. Tasks for services that do not use a load balancer are considered healthy if they're in the `RUNNING` state. Tasks for services that use a load balancer are considered healthy if they're in the `RUNNING` state and are reported as healthy by the load balancer.<br>- The `maximumPercent` parameter represents an upper limit on the number of running tasks during task replacement. You can use this to define the replacement batch size. For example, if `desiredCount` is four tasks, a maximum of 200% starts four new tasks before stopping the four tasks to be drained, provided that the cluster resources required to do this are available. If the maximum is 100%, then replacement tasks can't start until the draining tasks have stopped.<br>Any `PENDING` or `RUNNING` tasks that do not belong to a service aren't affected. You must wait for them to finish or stop them manually.<br>A container instance has completed draining when it has no more `RUNNING` tasks. You can verify this using [ListTasks](https://docs.aws.amazon.com/AmazonECS/latest/APIReference/API_ListTasks.html).<br>When a container instance has been drained, you can set a container instance to `ACTIVE` status and once it has reached that status the Amazon ECS scheduler can begin scheduling tasks on the instance again.
- HTTP: `POST /` with `X-Amz-Target: AmazonEC2ContainerServiceV20141113.UpdateContainerInstancesState`
- CLI: `aws ecs update-container-instances-state`
- boto3: `update_container_instances_state` (client `ecs`)
- IAM actions: `ecs:UpdateContainerInstancesState`

Request (`UpdateContainerInstancesStateRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `cluster` | string | no |  | The short name or full Amazon Resource Name (ARN) of the cluster that hosts the container instance to update. If you do not specify a cluster, the default cluster is assumed. |
| `containerInstances` | list<string> | yes |  | A list of up to 10 container instance IDs or full ARN entries. |
| `status` | [ContainerInstanceStatus](shapes-1.md#containerinstancestatus) | yes |  | The container instance state to update the container instance with. The only valid values for this action are `ACTIVE` and `DRAINING`. A container instance can only be updated to `DRAINING` status once it has reached an `ACTIVE` state. If a container instance is in `REGISTERING`, `DEREGISTERING`, or `REGISTRATION_FAILED` state you can describe the container instance but can't update the container instance state. |

Response (`UpdateContainerInstancesStateResponse`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `containerInstances` | list<[ContainerInstance](shapes-4.md#containerinstance)> |  | The list of container instances. |
| `failures` | list<[Failure](shapes-1.md#failure)> |  | Any failures associated with the call. |

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`ClientException`](shapes-1.md#clientexception), [`ClusterNotFoundException`](shapes-1.md#clusternotfoundexception), [`InvalidParameterException`](shapes-2.md#invalidparameterexception), [`ServerException`](shapes-3.md#serverexception)

Example from the model (`smithy.api#examples` of `UpdateContainerInstancesState`, lines 27225-27390 of the model file, verbatim): To update the state of a container instance

```json
          {
            "title": "To update the state of a container instance",
            "documentation": "This example updates the state of the specified container instance in the default cluster to DRAINING. ",
            "input": {
              "cluster": "default",
              "containerInstances": [
                "1c3be8ed-df30-47b4-8f1e-6e68ebd01f34"
              ],
              "status": "DRAINING"
            },
            "output": {
              "containerInstances": [
                {
                  "agentConnected": true,
                  "attributes": [
                    {
                      "name": "ecs.availability-zone",
                      "value": "us-west-2b"
                    },
                    {
                      "name": "com.amazonaws.ecs.capability.logging-driver.syslog"
                    },
                    {
                      "name": "ecs.instance-type",
                      "value": "c4.xlarge"
                    },
                    {
                      "name": "ecs.ami-id",
                      "value": "ami-a2ca61c2"
                    },
                    {
                      "name": "com.amazonaws.ecs.capability.task-iam-role-network-host"
                    },
                    {
                      "name": "com.amazonaws.ecs.capability.logging-driver.awslogs"
                    },
                    {
                      "name": "com.amazonaws.ecs.capability.logging-driver.json-file"
                    },
                    {
                      "name": "com.amazonaws.ecs.capability.docker-remote-api.1.17"
                    },
                    {
                      "name": "com.amazonaws.ecs.capability.privileged-container"
                    },
                    {
                      "name": "com.amazonaws.ecs.capability.docker-remote-api.1.18"
                    },
                    {
                      "name": "com.amazonaws.ecs.capability.docker-remote-api.1.19"
                    },
                    {
                      "name": "com.amazonaws.ecs.capability.ecr-auth"
                    },
                    {
                      "name": "ecs.os-type",
                      "value": "linux"
                    },
                    {
                      "name": "com.amazonaws.ecs.capability.docker-remote-api.1.20"
                    },
                    {
                      "name": "com.amazonaws.ecs.capability.docker-remote-api.1.21"
                    },
                    {
                      "name": "com.amazonaws.ecs.capability.docker-remote-api.1.22"
                    },
                    {
                      "name": "com.amazonaws.ecs.capability.task-iam-role"
                    },
                    {
                      "name": "com.amazonaws.ecs.capability.docker-remote-api.1.23"
                    }
                  ],
                  "containerInstanceArn": "arn:aws:ecs:us-west-2:012345678910:container-instance/default/1c3be8ed-df30-47b4-8f1e-6e68ebd01f34",
                  "ec2InstanceId": "i-05d99c76955727ec6",
                  "pendingTasksCount": 0,
                  "registeredResources": [
                    {
                      "doubleValue": 0,
                      "integerValue": 4096,
                      "longValue": 0,
                      "name": "CPU",
                      "type": "INTEGER"
                    },
                    {
                      "doubleValue": 0,
                      "integerValue": 7482,
                      "longValue": 0,
                      "name": "MEMORY",
                      "type": "INTEGER"
                    },
                    {
                      "doubleValue": 0,
                      "integerValue": 0,
                      "longValue": 0,
                      "name": "PORTS",
                      "stringSetValue": [
                        "22",
                        "2376",
                        "2375",
                        "51678",
                        "51679"
                      ],
                      "type": "STRINGSET"
                    },
                    {
                      "doubleValue": 0,
                      "integerValue": 0,
                      "longValue": 0,
                      "name": "PORTS_UDP",
                      "stringSetValue": [],
                      "type": "STRINGSET"
                    }
                  ],
                  "remainingResources": [
                    {
                      "doubleValue": 0,
                      "integerValue": 4096,
                      "longValue": 0,
                      "name": "CPU",
                      "type": "INTEGER"
                    },
                    {
                      "doubleValue": 0,
                      "integerValue": 7482,
                      "longValue": 0,
                      "name": "MEMORY",
                      "type": "INTEGER"
                    },
                    {
                      "doubleValue": 0,
                      "integerValue": 0,
                      "longValue": 0,
                      "name": "PORTS",
                      "stringSetValue": [
                        "22",
                        "2376",
                        "2375",
                        "51678",
                        "51679"
                      ],
                      "type": "STRINGSET"
                    },
                    {
                      "doubleValue": 0,
                      "integerValue": 0,
                      "longValue": 0,
                      "name": "PORTS_UDP",
                      "stringSetValue": [],
                      "type": "STRINGSET"
                    }
                  ],
                  "runningTasksCount": 0,
                  "status": "DRAINING",
                  "version": 30,
                  "versionInfo": {
                    "agentHash": "efe53c6",
                    "agentVersion": "1.13.1",
                    "dockerVersion": "DockerVersion: 1.11.2"
                  }
                }
              ],
              "failures": []
            }
          }
```

### `UpdateDaemon`

- Updates the specified daemon. When you update a daemon, a new deployment is triggered that progressively rolls out the changes to the container instances associated with the daemon's capacity providers. For more information, see [Daemon deployments](https://docs.aws.amazon.com/AmazonECS/latest/developerguide/daemon-deployments.html) in the Amazon Elastic Container Service Developer Guide.<br>Amazon ECS drains existing container instances and provisions new instances with the updated daemon. Amazon ECS automatically launches replacement tasks for your services.<br>Important:<br>Updating a daemon triggers a rolling deployment that drains and replaces container instances. Plan updates during maintenance windows to minimize impact on running services.<br>Note:<br>ECS Managed Daemons is only supported for Amazon ECS Managed Instances Capacity Providers.
- HTTP: `POST /` with `X-Amz-Target: AmazonEC2ContainerServiceV20141113.UpdateDaemon`
- CLI: `aws ecs update-daemon`
- boto3: `update_daemon` (client `ecs`)
- IAM actions: `ecs:UpdateDaemon`, `iam:PassRole`

Request (`UpdateDaemonRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `daemonArn` | string | yes |  | The Amazon Resource Name (ARN) of the daemon to update. |
| `daemonTaskDefinitionArn` | string | yes |  | The Amazon Resource Name (ARN) of the daemon task definition to use for the updated daemon. |
| `capacityProviderArns` | list<string> | yes |  | The Amazon Resource Names (ARNs) of the capacity providers to associate with the daemon. |
| `deploymentConfiguration` | [DaemonDeploymentConfiguration](shapes-1.md#daemondeploymentconfiguration) | no |  | Optional deployment parameters that control how the daemon rolls out updates, including the drain percentage, alarm-based rollback, and bake time. |
| `propagateTags` | [DaemonPropagateTags](shapes-1.md#daemonpropagatetags) | no |  | Specifies whether to propagate the tags from the daemon to the daemon tasks. If you don't specify a value, the tags aren't propagated. You can only propagate tags to daemon tasks during task creation. |
| `enableECSManagedTags` | boolean | no | model default `false` | Specifies whether to turn on Amazon ECS managed tags for the tasks in the daemon. For more information, see [Tagging your Amazon ECS resources](https://docs.aws.amazon.com/AmazonECS/latest/developerguide/ecs-using-tags.html) in the Amazon Elastic Container Service Developer Guide. |
| `enableExecuteCommand` | boolean | no | model default `false` | If `true`, the execute command functionality is turned on for all tasks in the daemon. If `false`, the execute command functionality is turned off. |
| `critical` | boolean | no |  | If the `critical` parameter of a daemon is `true`, and the daemon task fails, stops, or becomes unhealthy, Amazon ECS drains the container instance and stops the other tasks running on it. If the `critical` parameter is `false`, the daemon task failure doesn't affect the other tasks on the instance. The default value is `true`.<br>A non-critical daemon doesn't block instance registration. The container instance becomes active and continues to run your other tasks, whether the daemon task fails during scale-out or during a deployment.<br>Amazon ECS emits an EventBridge event when a daemon task fails to start, for both critical and non-critical daemons.<br>Daemon task launch failures during a deployment are still counted by the deployment circuit breaker. The circuit breaker can roll back an unstable target revision. |

Response (`UpdateDaemonResponse`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `daemonArn` | string |  | The Amazon Resource Name (ARN) of the daemon. |
| `status` | [DaemonStatus](shapes-1.md#daemonstatus) |  | The status of the daemon. |
| `createdAt` | timestamp |  | The Unix timestamp for the time when the daemon was created. |
| `updatedAt` | timestamp |  | The Unix timestamp for the time when the daemon was last updated. |
| `deploymentArn` | string |  | The Amazon Resource Name (ARN) of the daemon deployment that was triggered by the update. |

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`ClientException`](shapes-1.md#clientexception), [`ClusterNotFoundException`](shapes-1.md#clusternotfoundexception), [`DaemonNotActiveException`](shapes-1.md#daemonnotactiveexception), [`DaemonNotFoundException`](shapes-1.md#daemonnotfoundexception), [`InvalidParameterException`](shapes-2.md#invalidparameterexception), [`PlatformUnknownException`](shapes-2.md#platformunknownexception), [`ServerException`](shapes-3.md#serverexception), [`UnsupportedFeatureException`](shapes-3.md#unsupportedfeatureexception)

Example from the model (`smithy.api#examples` of `UpdateDaemon`, lines 27508-27529 of the model file, verbatim): To update a daemon

```json
          {
            "title": "To update a daemon",
            "documentation": "This example updates the my-monitoring-daemon daemon to use a new daemon task definition revision.",
            "input": {
              "daemonArn": "arn:aws:ecs:us-east-1:123456789012:daemon/my-cluster/my-monitoring-daemon",
              "daemonTaskDefinitionArn": "arn:aws:ecs:us-east-1:123456789012:daemon-task-definition/monitoring-agent:2",
              "capacityProviderArns": [
                "arn:aws:ecs:us-east-1:123456789012:capacity-provider/my-capacity-provider"
              ],
              "deploymentConfiguration": {
                "drainPercent": 10.0,
                "bakeTimeInMinutes": 5
              }
            },
            "output": {
              "daemonArn": "arn:aws:ecs:us-east-1:123456789012:daemon/my-cluster/my-monitoring-daemon",
              "status": "ACTIVE",
              "createdAt": "2025-03-15T12:00:00.000Z",
              "updatedAt": "2025-03-20T15:30:00.000Z",
              "deploymentArn": "arn:aws:ecs:us-east-1:123456789012:daemon-deployment/my-cluster/my-monitoring-daemon/xY9zA8bC7dE6fG5h"
            }
          }
```

### `UpdateExpressGatewayService`

- Updates an existing Express service configuration. Modifies container settings, resource allocation, auto-scaling configuration, and other service parameters without recreating the service.<br>Amazon ECS creates a new service revision with updated configuration and performs a rolling deployment to replace existing tasks. The service remains available during updates, ensuring zero-downtime deployments.<br>Some parameters like the infrastructure role cannot be modified after service creation and require creating a new service.
- HTTP: `POST /` with `X-Amz-Target: AmazonEC2ContainerServiceV20141113.UpdateExpressGatewayService`
- CLI: `aws ecs update-express-gateway-service`
- boto3: `update_express_gateway_service` (client `ecs`)
- IAM actions: `ecs:AssociateGatewayWithCluster`, `ecs:CreateGateway`, `ecs:RegisterTaskDefinition`, `ecs:UpdateExpressGatewayService`, `iam:PassRole`

Request (`UpdateExpressGatewayServiceRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `serviceArn` | string | yes |  | The Amazon Resource Name (ARN) of the Express service to update. |
| `executionRoleArn` | string | no |  | The Amazon Resource Name (ARN) of the task execution role for the Express service. |
| `healthCheckPath` | string | no |  | The path on the container for Application Load Balancer health checks. |
| `primaryContainer` | [ExpressGatewayContainer](shapes-3.md#expressgatewaycontainer) | no |  | The primary container configuration for the Express service. |
| `taskRoleArn` | string | no |  | The Amazon Resource Name (ARN) of the IAM role for containers in this task. |
| `networkConfiguration` | [ExpressGatewayServiceNetworkConfiguration](shapes-1.md#expressgatewayservicenetworkconfiguration) | no |  | The network configuration for the Express service tasks. By default, the network configuration for an Express service uses the default VPC. |
| `cpu` | string | no |  | The number of CPU units used by the task. |
| `memory` | string | no |  | The amount of memory (in MiB) used by the task. |
| `cpuArchitecture` | [ExpressCpuArchitecture](shapes-1.md#expresscpuarchitecture) | no |  | The CPU architecture that the task runs on. If you don't specify a value, the service keeps its current architecture.<br>Valid values:<br>- `X86_64` - The x86 64-bit architecture.<br>- `ARM64` - The 64-bit ARM architecture.<br>Changing the architecture starts a new deployment that replaces the running tasks. Ensure that the container image you specify supports the architecture you choose. The operating system family for an Express service is always `LINUX`.<br>You can't specify `cpuArchitecture` together with `taskDefinitionArn`. |
| `scalingTarget` | [ExpressGatewayScalingTarget](shapes-1.md#expressgatewayscalingtarget) | no |  | The auto-scaling configuration for the Express service. |
| `taskDefinitionArn` | string | no |  | The Amazon Resource Name (ARN) of a task definition to use to update the Express Gateway service. This allows you to manage your own task definition, giving you more control over the service configuration such as adding sidecar containers.<br>The task definition must have a container named `Main` with a single TCP port mapping that includes a container port and port name. The task definition must also have `FARGATE` compatibility.<br>If you provide a task definition ARN, you cannot also specify `primaryContainer`, `executionRoleArn`, `taskRoleArn`, `cpu`, `memory`, or `cpuArchitecture`. |

Response (`UpdateExpressGatewayServiceResponse`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `service` | [UpdatedExpressGatewayService](shapes-3.md#updatedexpressgatewayservice) |  | The full description of your express gateway service following the update call. |

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`ClientException`](shapes-1.md#clientexception), [`ClusterNotFoundException`](shapes-1.md#clusternotfoundexception), [`InvalidParameterException`](shapes-2.md#invalidparameterexception), [`ServerException`](shapes-3.md#serverexception), [`ServiceNotActiveException`](shapes-3.md#servicenotactiveexception), [`ServiceNotFoundException`](shapes-3.md#servicenotfoundexception), [`UnsupportedFeatureException`](shapes-3.md#unsupportedfeatureexception)

### `UpdateGateway`

- Modifies the configuration of a gateway. You can change only the properties that can be applied without interrupting traffic, and the configuration variant that you provide must match the gateway's type. `UpdateGateway` is an asynchronous operation: the changes are applied to each load balancer the gateway manages, and the gateway reports a status of `UPDATE_IN_PROGRESS` until the update completes. If Amazon ECS can't update one or more resources, it makes a best effort to update the rest and the gateway status changes to `UPDATE_FAILED`. Use `DescribeGateway` to inspect the gateway's `statusReason` and failures list, which gives the ARN of each load balancer that was not updated and the operation, error code, and message for each failure.<br>If you specify `infrastructureRoleArn`, you must have the `iam:PassRole` permission for that role.
- HTTP: `POST /` with `X-Amz-Target: AmazonEC2ContainerServiceV20141113.UpdateGateway`
- CLI: `aws ecs update-gateway`
- boto3: `update_gateway` (client `ecs`)
- IAM actions: `ecs:UpdateGateway`, `iam:PassRole`

Request (`UpdateGatewayRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `gateway` | string | yes |  | The name or Amazon Resource Name (ARN) of the gateway to update. |
| `infrastructureRoleArn` | string | no |  | The Amazon Resource Name (ARN) of the IAM role that the gateway assumes to manage infrastructure on your behalf. |
| `deletionProtection` | boolean | no |  | Specifies whether to enable deletion protection for the gateway. When enabled, the gateway can't be deleted. |
| `configuration` | [UpdateGatewayConfiguration](shapes-3.md#updategatewayconfiguration) | no |  | The updated type-specific configuration for the gateway. The configuration variant must match the gateway's existing type, and only mutable fields can be changed. |
| `propagateTags` | [PropagateGatewayTags](shapes-2.md#propagategatewaytags) | no |  | Specifies whether to propagate the tags from the gateway to the infrastructure that the gateway manages. If you don't specify a value, the gateway's existing setting is unchanged. |

Response (`UpdateGatewayResponse`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `gatewayArn` | string |  | The Amazon Resource Name (ARN) of the gateway. |
| `name` | string |  | The name of the gateway. |
| `status` | [GatewayStatus](shapes-2.md#gatewaystatus) |  | The status of the gateway. After a successful update request, the status is `UPDATE_IN_PROGRESS`. |

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`ClientException`](shapes-1.md#clientexception), [`GatewayNotFoundException`](shapes-2.md#gatewaynotfoundexception), [`InvalidParameterException`](shapes-2.md#invalidparameterexception), [`ServerException`](shapes-3.md#serverexception), [`UnsupportedFeatureException`](shapes-3.md#unsupportedfeatureexception)

Example from the model (`smithy.api#examples` of `UpdateGateway`, lines 27838-27855 of the model file, verbatim): To update a gateway

```json
          {
            "title": "To update a gateway",
            "documentation": "This example raises the maximum number of Application Load Balancers that the gateway named my-gateway manages, and changes the desync mitigation mode to strictest.",
            "input": {
              "gateway": "my-gateway",
              "configuration": {
                "hostSharedAlb": {
                  "maxAlbCount": 20,
                  "httpDesync": "strictest"
                }
              }
            },
            "output": {
              "gatewayArn": "arn:aws:ecs:us-east-1:123456789012:gateway/my-gateway/a1b2c3d4e5f6478890abcdef12345678",
              "name": "my-gateway",
              "status": "UPDATE_IN_PROGRESS"
            }
          }
```

### `UpdateService`

- Modifies the parameters of a service.<br>Note:<br>On March 21, 2024, a change was made to resolve the task definition revision before authorization. When a task definition revision is not specified, authorization will occur using the latest revision of a task definition.<br>For services using the rolling update (`ECS`) you can update the desired count, deployment configuration, network configuration, load balancers, service registries, enable ECS managed tags option, propagate tags option, task placement constraints and strategies, and task definition. When you update any of these parameters, Amazon ECS starts new tasks with the new configuration.<br>You can attach Amazon EBS volumes to Amazon ECS tasks by configuring the volume when starting or running a task, or when creating or updating a service. For more information, see [Amazon EBS volumes](https://docs.aws.amazon.com/AmazonECS/latest/developerguide/ebs-volumes.html#ebs-volume-types) in the Amazon Elastic Container Service Developer Guide. You can update your volume configurations and trigger a new deployment. `volumeConfigurations` is only supported for REPLICA service and not DAEMON service. If you leave `volumeConfigurations` `null`, it doesn't trigger a new deployment. For more information on volumes, see [Amazon EBS volumes](https://docs.aws.amazon.com/AmazonECS/latest/developerguide/ebs-volumes.html#ebs-volume-types) in the Amazon Elastic Container Service Developer Guide.<br>For services using the blue/green (`CODE_DEPLOY`) deployment controller, only the desired count, deployment configuration, health check grace period, task placement constraints and strategies, enable ECS managed tags option, and propagate tags can be updated using this API. If the network configuration, platform version, task definition, or load balancer need to be updated, create a new CodeDeploy deployment. For more information, see [CreateDeployment](https://docs.aws.amazon.com/codedeploy/latest/APIReference/API_CreateDeployment.html) in the CodeDeploy API Reference.<br>For services using an external deployment controller, you can update only the desired count, task placement constraints and strategies, health check grace period, enable ECS managed tags option, and propagate tags option, using this API. If the launch type, load balancer, network configuration, platform version, or task definition need to be updated, create a new task set For more information, see [CreateTaskSet](https://docs.aws.amazon.com/AmazonECS/latest/APIReference/API_CreateTaskSet.html).<br>You can add to or subtract from the number of instantiations of a task definition in a service by specifying the cluster that the service is running in and a new `desiredCount` parameter.<br>You can attach Amazon EBS volumes to Amazon ECS tasks by configuring the volume when starting or running a task, or when creating or updating a service. For more information, see [Amazon EBS volumes](https://docs.aws.amazon.com/AmazonECS/latest/developerguide/ebs-volumes.html#ebs-volume-types) in the Amazon Elastic Container Service Developer Guide.<br>If you have updated the container image of your application, you can create a new task definition with that image and deploy it to your service. The service scheduler uses the minimum healthy percent and maximum percent parameters (in the service's deployment configuration) to determine the deployment strategy.<br>Note:<br>If your updated Docker image uses the same tag as what is in the existing task definition for your service (for example, `my_image:latest`), you don't need to create a new revision of your task definition. You can update the service using the `forceNewDeployment` option. The new tasks launched by the deployment pull the current image/tag combination from your repository when they start.<br>You can also update the deployment configuration of a service. When a deployment is triggered by updating the task definition of a service, the service scheduler uses the deployment configuration parameters, `minimumHealthyPercent` and `maximumPercent`, to determine the deployment strategy.<br>- If `minimumHealthyPercent` is below 100%, the scheduler can ignore `desiredCount` temporarily during a deployment. For example, if `desiredCount` is four tasks, a minimum of 50% allows the scheduler to stop two existing tasks before starting two new tasks. Tasks for services that don't use a load balancer are considered healthy if they're in the `RUNNING` state. Tasks for services that use a load balancer are considered healthy if they're in the `RUNNING` state and are reported as healthy by the load balancer.<br>- The `maximumPercent` parameter represents an upper limit on the number of running tasks during a deployment. You can use it to define the deployment batch size. For example, if `desiredCount` is four tasks, a maximum of 200% starts four new tasks before stopping the four older tasks (provided that the cluster resources required to do this are available).<br>When [UpdateService](https://docs.aws.amazon.com/AmazonECS/latest/APIReference/API_UpdateService.html) stops a task during a deployment, the equivalent of `docker stop` is issued to the containers running in the task. This results in a `SIGTERM` and a 30-second timeout. After this, `SIGKILL` is sent and the containers are forcibly stopped. If the container handles the `SIGTERM` gracefully and exits within 30 seconds from receiving it, no `SIGKILL` is sent.<br>When the service scheduler launches new tasks, it determines task placement in your cluster with the following logic.<br>- Determine which of the container instances in your cluster can support your service's task definition. For example, they have the required CPU, memory, ports, and container instance attributes.<br>- By default, the service scheduler attempts to balance tasks across Availability Zones in this manner even though you can choose a different placement strategy.<br>- Sort the valid container instances by the fewest number of running tasks for this service in the same Availability Zone as the instance. For example, if zone A has one running service task and zones B and C each have zero, valid container instances in either zone B or C are considered optimal for placement.<br>- Place the new service task on a valid container instance in an optimal Availability Zone (based on the previous steps), favoring container instances with the fewest number of running tasks for this service.<br>When the service scheduler stops running tasks, it attempts to maintain balance across the Availability Zones in your cluster using the following logic:<br>- Sort the container instances by the largest number of running tasks for this service in the same Availability Zone as the instance. For example, if zone A has one running service task and zones B and C each have two, container instances in either zone B or C are considered optimal for termination.<br>- Stop the task on a container instance in an optimal Availability Zone (based on the previous steps), favoring container instances with the largest number of running tasks for this service.
- HTTP: `POST /` with `X-Amz-Target: AmazonEC2ContainerServiceV20141113.UpdateService`
- CLI: `aws ecs update-service`
- boto3: `update_service` (client `ecs`)
- IAM actions: `ecs:UpdateService`, `iam:PassRole`

Request (`UpdateServiceRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `cluster` | string | no |  | The short name or full Amazon Resource Name (ARN) of the cluster that your service runs on. If you do not specify a cluster, the default cluster is assumed.<br>You can't change the cluster name. |
| `service` | string | yes |  | The name of the service to update. |
| `desiredCount` | integer | no |  | The number of instantiations of the task to place and keep running in your service.<br>This parameter doesn't trigger a new service deployment. |
| `taskDefinition` | string | no |  | The `family` and `revision` (`family:revision`) or full ARN of the task definition to run in your service. If a `revision` is not specified, the latest `ACTIVE` revision is used. If you modify the task definition with `UpdateService`, Amazon ECS spawns a task with the new version of the task definition and then stops an old task after the new version is running.<br>This parameter triggers a new service deployment. |
| `capacityProviderStrategy` | list<[CapacityProviderStrategyItem](shapes-1.md#capacityproviderstrategyitem)> | no |  | The details of a capacity provider strategy. You can set a capacity provider when you create a cluster, run a task, or update a service.<br>Note:<br>If you want to use Amazon ECS Managed Instances, you must use the `capacityProviderStrategy` request parameter.<br>When you use Fargate, the capacity providers are `FARGATE` or `FARGATE_SPOT`.<br>When you use Amazon EC2, the capacity providers are Auto Scaling groups.<br>You can change capacity providers for rolling deployments and blue/green deployments.<br>The following list provides the valid transitions:<br>- Update the Fargate launch type to an Auto Scaling group capacity provider.<br>- Update the Amazon EC2 launch type to a Fargate capacity provider.<br>- Update the Fargate capacity provider to an Auto Scaling group capacity provider.<br>- Update the Amazon EC2 capacity provider to a Fargate capacity provider.<br>- Update the Auto Scaling group or Fargate capacity provider back to the launch type.<br>Pass an empty list in the `capacityProviderStrategy` parameter.<br>For information about Amazon Web Services CDK considerations, see [Amazon Web Services CDK considerations](https://docs.aws.amazon.com/AmazonECS/latest/developerguide/update-service-parameters.html).<br>This parameter doesn't trigger a new service deployment. |
| `deploymentConfiguration` | [DeploymentConfiguration](shapes-3.md#deploymentconfiguration) | no |  | Optional deployment parameters that control how many tasks run during the deployment and the ordering of stopping and starting tasks.<br>This parameter doesn't trigger a new service deployment. |
| `availabilityZoneRebalancing` | [AvailabilityZoneRebalancing](shapes-1.md#availabilityzonerebalancing) | no |  | Indicates whether to use Availability Zone rebalancing for the service.<br>For more information, see [Balancing an Amazon ECS service across Availability Zones](https://docs.aws.amazon.com/AmazonECS/latest/developerguide/service-rebalancing.html) in the Amazon Elastic Container Service Developer Guide .<br>The default behavior of `AvailabilityZoneRebalancing` differs between create and update requests:<br>- For create service requests, when no value is specified for `AvailabilityZoneRebalancing`, Amazon ECS defaults the value to `ENABLED`.<br>- For update service requests, when no value is specified for `AvailabilityZoneRebalancing`, Amazon ECS defaults to the existing service’s `AvailabilityZoneRebalancing` value. If the service never had an `AvailabilityZoneRebalancing` value set, Amazon ECS treats this as `DISABLED`.<br>This parameter doesn't trigger a new service deployment. |
| `networkConfiguration` | [NetworkConfiguration](shapes-2.md#networkconfiguration) | no |  | An object representing the network configuration for the service.<br>This parameter triggers a new service deployment. |
| `placementConstraints` | list<[PlacementConstraint](shapes-2.md#placementconstraint)> | no |  | An array of task placement constraint objects to update the service to use. If no value is specified, the existing placement constraints for the service will remain unchanged. If this value is specified, it will override any existing placement constraints defined for the service. To remove all existing placement constraints, specify an empty array.<br>You can specify a maximum of 10 constraints for each task. This limit includes constraints in the task definition and those specified at runtime.<br>This parameter doesn't trigger a new service deployment. |
| `placementStrategy` | list<[PlacementStrategy](shapes-2.md#placementstrategy)> | no |  | The task placement strategy objects to update the service to use. If no value is specified, the existing placement strategy for the service will remain unchanged. If this value is specified, it will override the existing placement strategy defined for the service. To remove an existing placement strategy, specify an empty object.<br>You can specify a maximum of five strategy rules for each service.<br>This parameter doesn't trigger a new service deployment. |
| `platformVersion` | string | no |  | The platform version that your tasks in the service run on. A platform version is only specified for tasks using the Fargate launch type. If a platform version is not specified, the `LATEST` platform version is used. For more information, see [Fargate Platform Versions](https://docs.aws.amazon.com/AmazonECS/latest/developerguide/platform_versions.html) in the Amazon Elastic Container Service Developer Guide.<br>This parameter triggers a new service deployment. |
| `forceNewDeployment` | boolean | no | model default `false` | Determines whether to force a new deployment of the service. By default, deployments aren't forced. You can use this option to start a new deployment with no service definition changes. For example, you can update a service's tasks to use a newer Docker image with the same image/tag combination (`my_image:latest`) or to roll Fargate tasks onto a newer platform version. |
| `healthCheckGracePeriodSeconds` | integer | no |  | The period of time, in seconds, that the Amazon ECS service scheduler ignores unhealthy Elastic Load Balancing, VPC Lattice, and container health checks after a task has first started. If you don't specify a health check grace period value, the default value of `0` is used. If you don't use any of the health checks, then `healthCheckGracePeriodSeconds` is unused.<br>If your service's tasks take a while to start and respond to health checks, you can specify a health check grace period of up to 2,147,483,647 seconds (about 69 years). During that time, the Amazon ECS service scheduler ignores health check status. This grace period can prevent the service scheduler from marking tasks as unhealthy and stopping them before they have time to come up.<br>If your service has more running tasks than desired, unhealthy tasks in the grace period might be stopped to reach the desired count.<br>This parameter doesn't trigger a new service deployment. |
| `deploymentController` | [DeploymentController](shapes-1.md#deploymentcontroller) | no |  |  |
| `enableExecuteCommand` | boolean | no |  | If `true`, this enables execute command functionality on all task containers.<br>If you do not want to override the value that was set when the service was created, you can set this to `null` when performing this action.<br>This parameter doesn't trigger a new service deployment. |
| `enableECSManagedTags` | boolean | no |  | Determines whether to turn on Amazon ECS managed tags for the tasks in the service. For more information, see [Tagging Your Amazon ECS Resources](https://docs.aws.amazon.com/AmazonECS/latest/developerguide/ecs-using-tags.html) in the Amazon Elastic Container Service Developer Guide.<br>Only tasks launched after the update will reflect the update. To update the tags on all tasks, set `forceNewDeployment` to `true`, so that Amazon ECS starts new tasks with the updated tags.<br>This parameter doesn't trigger a new service deployment. |
| `loadBalancers` | list<[LoadBalancer](shapes-2.md#loadbalancer)> | no |  | Note:<br>You must have a service-linked role when you update this property<br>A list of Elastic Load Balancing load balancer objects. It contains the load balancer name, the container name, and the container port to access from the load balancer. The container name is as it appears in a container definition.<br>When you add, update, or remove a load balancer configuration, Amazon ECS starts new tasks with the updated Elastic Load Balancing configuration, and then stops the old tasks when the new tasks are running.<br>For services that use rolling updates, you can add, update, or remove Elastic Load Balancing target groups. You can update from a single target group to multiple target groups and from multiple target groups to a single target group.<br>For services that use blue/green deployments, you can update Elastic Load Balancing target groups by using `[CreateDeployment](https://docs.aws.amazon.com/codedeploy/latest/APIReference/API_CreateDeployment.html)` through CodeDeploy. Note that multiple target groups are not supported for blue/green deployments. For more information see [Register multiple target groups with a service](https://docs.aws.amazon.com/AmazonECS/latest/developerguide/register-multiple-targetgroups.html) in the Amazon Elastic Container Service Developer Guide.<br>For services that use the external deployment controller, you can add, update, or remove load balancers by using [CreateTaskSet](https://docs.aws.amazon.com/AmazonECS/latest/APIReference/API_CreateTaskSet.html). Note that multiple target groups are not supported for external deployments. For more information see [Register multiple target groups with a service](https://docs.aws.amazon.com/AmazonECS/latest/developerguide/register-multiple-targetgroups.html) in the Amazon Elastic Container Service Developer Guide.<br>You can remove existing `loadBalancers` by passing an empty list.<br>This parameter triggers a new service deployment. |
| `propagateTags` | [PropagateTags](shapes-2.md#propagatetags) | no |  | Determines whether to propagate the tags from the task definition or the service to the task. If no value is specified, the tags aren't propagated.<br>Only tasks launched after the update will reflect the update. To update the tags on all tasks, set `forceNewDeployment` to `true`, so that Amazon ECS starts new tasks with the updated tags.<br>This parameter doesn't trigger a new service deployment. |
| `serviceRegistries` | list<[ServiceRegistry](shapes-3.md#serviceregistry)> | no |  | Note:<br>You must have a service-linked role when you update this property.<br>For more information about the role see the `CreateService` request parameter [`role`](https://docs.aws.amazon.com/AmazonECS/latest/APIReference/API_CreateService.html#ECS-CreateService-request-role).<br>The details for the service discovery registries to assign to this service. For more information, see [Service Discovery](https://docs.aws.amazon.com/AmazonECS/latest/developerguide/service-discovery.html).<br>When you add, update, or remove the service registries configuration, Amazon ECS starts new tasks with the updated service registries configuration, and then stops the old tasks when the new tasks are running.<br>You can remove existing `serviceRegistries` by passing an empty list.<br>This parameter triggers a new service deployment. |
| `serviceConnectConfiguration` | [ServiceConnectConfiguration](shapes-3.md#serviceconnectconfiguration) | no |  | The configuration for this service to discover and connect to services, and be discovered by, and connected from, other services within a namespace.<br>Tasks that run in a namespace can use short names to connect to services in the namespace. Tasks can connect to services across all of the clusters in the namespace. Tasks connect through a managed proxy container that collects logs and metrics for increased visibility. Only the tasks that Amazon ECS services create are supported with Service Connect. For more information, see [Service Connect](https://docs.aws.amazon.com/AmazonECS/latest/developerguide/service-connect.html) in the Amazon Elastic Container Service Developer Guide.<br>This parameter triggers a new service deployment. |
| `volumeConfigurations` | list<[ServiceVolumeConfiguration](shapes-3.md#servicevolumeconfiguration)> | no |  | The details of the volume that was `configuredAtLaunch`. You can configure the size, volumeType, IOPS, throughput, snapshot and encryption in [ServiceManagedEBSVolumeConfiguration](https://docs.aws.amazon.com/AmazonECS/latest/APIReference/API_ServiceManagedEBSVolumeConfiguration.html). The `name` of the volume must match the `name` from the task definition. If set to null, no new deployment is triggered. Otherwise, if this configuration differs from the existing one, it triggers a new deployment.<br>This parameter triggers a new service deployment. |
| `vpcLatticeConfigurations` | list<[VpcLatticeConfiguration](shapes-4.md#vpclatticeconfiguration)> | no |  | An object representing the VPC Lattice configuration for the service being updated.<br>This parameter triggers a new service deployment. |
| `gatewayConnectors` | list<[GatewayConnector](shapes-2.md#gatewayconnector)> | no | length ..1 | The updated set of gateway connectors that connect the service to a gateway ingress path. A service supports no more than one gateway connector. |
| `monitoring` | [MonitoringConfiguration](shapes-2.md#monitoringconfiguration) | no |  | The optional monitoring configuration for the service, which defines the resolution for the service-level `CPUUtilization` and `MemoryUtilization` Amazon CloudWatch metrics. When not specified, Amazon ECS uses the default resolution of `60` seconds. |

Response (`UpdateServiceResponse`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `service` | [Service](shapes-4.md#service) |  | The full description of your service following the update call.<br>The response includes a `lifecycleHookDetails` field, which is an empty array when the service is created or updated. The values are populated when a lifecycle hook executes and are available as part of the service deployment details ([DescribeServiceDeployments](https://docs.aws.amazon.com/AmazonECS/latest/APIReference/API_DescribeServiceDeployments.html)). |

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`ClientException`](shapes-1.md#clientexception), [`ClusterNotFoundException`](shapes-1.md#clusternotfoundexception), [`InvalidParameterException`](shapes-2.md#invalidparameterexception), [`NamespaceNotFoundException`](shapes-2.md#namespacenotfoundexception), [`PlatformTaskDefinitionIncompatibilityException`](shapes-2.md#platformtaskdefinitionincompatibilityexception), [`PlatformUnknownException`](shapes-2.md#platformunknownexception), [`ServerException`](shapes-3.md#serverexception), [`ServiceNotActiveException`](shapes-3.md#servicenotactiveexception), [`ServiceNotFoundException`](shapes-3.md#servicenotfoundexception), [`UnsupportedFeatureException`](shapes-3.md#unsupportedfeatureexception)

Example from the model (`smithy.api#examples` of `UpdateService`, lines 28126-28134 of the model file, verbatim): To change the task definition used in a service

```json
          {
            "title": "To change the task definition used in a service",
            "documentation": "This example updates the my-http-service service to use the amazon-ecs-sample task definition.",
            "input": {
              "service": "my-http-service",
              "taskDefinition": "amazon-ecs-sample"
            },
            "output": {}
          },
```

Example from the model (`smithy.api#examples` of `UpdateService`, lines 28135-28143 of the model file, verbatim): To change the number of tasks in a service

```json
          {
            "title": "To change the number of tasks in a service",
            "documentation": "This example updates the desired count of the my-http-service service to 10.",
            "input": {
              "service": "my-http-service",
              "desiredCount": 10
            },
            "output": {}
          },
```

Example from the model (`smithy.api#examples` of `UpdateService`, lines 28144-28166 of the model file, verbatim): To update a service to add a pause lifecycle hook

```json
          {
            "title": "To update a service to add a pause lifecycle hook",
            "documentation": "This example updates the my-blue-green-service service to add a pause lifecycle hook at the POST_PRODUCTION_TRAFFIC_SHIFT stage. The deployment will pause at that stage until you explicitly continue or roll back using the ContinueServiceDeployment API, or until the 30-minute timeout expires and triggers a continue.",
            "input": {
              "service": "my-blue-green-service",
              "deploymentConfiguration": {
                "strategy": "BLUE_GREEN",
                "lifecycleHooks": [
                  {
                    "targetType": "PAUSE",
                    "lifecycleStages": [
                      "POST_PRODUCTION_TRAFFIC_SHIFT"
                    ],
                    "timeoutConfiguration": {
                      "timeoutInMinutes": 30,
                      "action": "CONTINUE"
                    }
                  }
                ]
              }
            },
            "output": {}
          },
```

Example from the model (`smithy.api#examples` of `UpdateService`, lines 28167-28185 of the model file, verbatim): To update a service with a monitoring configuration

```json
          {
            "title": "To update a service with a monitoring configuration",
            "documentation": "This example updates a service to add a monitoring configuration that sets 20-second resolution for CPUUtilization and MemoryUtilization CloudWatch metrics. The monitoring configuration is not returned in the UpdateService response. Use DescribeServiceRevisions to view the monitoring configuration.",
            "input": {
              "service": "ecs-monitored-service",
              "monitoring": {
                "metricConfigurations": [
                  {
                    "metricNames": [
                      "CPUUtilization",
                      "MemoryUtilization"
                    ],
                    "resolutionSeconds": 20
                  }
                ]
              }
            },
            "output": {}
          }
```

### `UpdateServicePrimaryTaskSet`

- Modifies which task set in a service is the primary task set. Any parameters that are updated on the primary task set in a service will transition to the service. This is used when a service uses the `EXTERNAL` deployment controller type. For more information, see [Amazon ECS Deployment Types](https://docs.aws.amazon.com/AmazonECS/latest/developerguide/deployment-types.html) in the Amazon Elastic Container Service Developer Guide.
- HTTP: `POST /` with `X-Amz-Target: AmazonEC2ContainerServiceV20141113.UpdateServicePrimaryTaskSet`
- CLI: `aws ecs update-service-primary-task-set`
- boto3: `update_service_primary_task_set` (client `ecs`)
- IAM actions: `ecs:UpdateServicePrimaryTaskSet`

Request (`UpdateServicePrimaryTaskSetRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `cluster` | string | yes |  | The short name or full Amazon Resource Name (ARN) of the cluster that hosts the service that the task set exists in. |
| `service` | string | yes |  | The short name or full Amazon Resource Name (ARN) of the service that the task set exists in. |
| `primaryTaskSet` | string | yes |  | The short name or full Amazon Resource Name (ARN) of the task set to set as the primary task set in the deployment. |

Response (`UpdateServicePrimaryTaskSetResponse`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `taskSet` | [TaskSet](shapes-3.md#taskset) |  | The details about the task set. |

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`ClientException`](shapes-1.md#clientexception), [`ClusterNotFoundException`](shapes-1.md#clusternotfoundexception), [`InvalidParameterException`](shapes-2.md#invalidparameterexception), [`ServerException`](shapes-3.md#serverexception), [`ServiceNotActiveException`](shapes-3.md#servicenotactiveexception), [`ServiceNotFoundException`](shapes-3.md#servicenotfoundexception), [`TaskSetNotFoundException`](shapes-3.md#tasksetnotfoundexception), [`UnsupportedFeatureException`](shapes-3.md#unsupportedfeatureexception)

Example from the model (`smithy.api#examples` of `UpdateServicePrimaryTaskSet`, lines 28242-28283 of the model file, verbatim): To update the primary task set for a service

```json
          {
            "title": "To update the primary task set for a service",
            "documentation": "This example updates the primary task set for a service MyService that uses the EXTERNAL deployment controller type. ",
            "input": {
              "cluster": "MyCluster",
              "service": "MyService",
              "primaryTaskSet": "arn:aws:ecs:us-west-2:123456789012:task-set/MyCluster/MyService/ecs-svc/1234567890123456789"
            },
            "output": {
              "taskSet": {
                "id": "ecs-svc/1234567890123456789",
                "taskSetArn": "arn:aws:ecs:us-west-2:123456789012:task-set/MyCluster/MyService/ecs-svc/1234567890123456789",
                "status": "PRIMARY",
                "taskDefinition": "arn:aws:ecs:us-west-2:123456789012:task-definition/sample-fargate:2",
                "computedDesiredCount": 1,
                "pendingCount": 0,
                "runningCount": 0,
                "createdAt": 1557128360.711,
                "updatedAt": 1557129412.653,
                "launchType": "EC2",
                "networkConfiguration": {
                  "awsvpcConfiguration": {
                    "subnets": [
                      "subnet-12344321"
                    ],
                    "securityGroups": [
                      "sg-12344312"
                    ],
                    "assignPublicIp": "DISABLED"
                  }
                },
                "loadBalancers": [],
                "serviceRegistries": [],
                "scale": {
                  "value": 50,
                  "unit": "PERCENT"
                },
                "stabilityStatus": "STABILIZING",
                "stabilityStatusAt": 1557129279.914
              }
            }
          }
```

### `UpdateTaskProtection`

- Updates the protection status of a task. You can set `protectionEnabled` to `true` to protect your task from termination during scale-in events from [Service Autoscaling](https://docs.aws.amazon.com/AmazonECS/latest/developerguide/service-auto-scaling.html) or [deployments](https://docs.aws.amazon.com/AmazonECS/latest/developerguide/deployment-types.html).<br>Task-protection, by default, expires after 2 hours at which point Amazon ECS clears the `protectionEnabled` property making the task eligible for termination by a subsequent scale-in event.<br>You can specify a custom expiration period for task protection from 1 minute to up to 2,880 minutes (48 hours). To specify the custom expiration period, set the `expiresInMinutes` property. The `expiresInMinutes` property is always reset when you invoke this operation for a task that already has `protectionEnabled` set to `true`. You can keep extending the protection expiration period of a task by invoking this operation repeatedly.<br>To learn more about Amazon ECS task protection, see [Task scale-in protection](https://docs.aws.amazon.com/AmazonECS/latest/developerguide/task-scale-in-protection.html) in the Amazon Elastic Container Service Developer Guide .<br>Note:<br>This operation is only supported for tasks belonging to an Amazon ECS service. Invoking this operation for a standalone task will result in an `TASK_NOT_VALID` failure. For more information, see [API failure reasons](https://docs.aws.amazon.com/AmazonECS/latest/developerguide/api_failures_messages.html).<br>Important:<br>If you prefer to set task protection from within the container, we recommend using the [Task scale-in protection endpoint](https://docs.aws.amazon.com/AmazonECS/latest/developerguide/task-scale-in-protection-endpoint.html).
- HTTP: `POST /` with `X-Amz-Target: AmazonEC2ContainerServiceV20141113.UpdateTaskProtection`
- CLI: `aws ecs update-task-protection`
- boto3: `update_task_protection` (client `ecs`)
- IAM actions: `ecs:UpdateTaskProtection`

Request (`UpdateTaskProtectionRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `cluster` | string | yes |  | The short name or full Amazon Resource Name (ARN) of the cluster that hosts the service that the task sets exist in. |
| `tasks` | list<string> | yes |  | A list of up to 10 task IDs or full ARN entries. |
| `protectionEnabled` | boolean | yes | model default `false` | Specify `true` to mark a task for protection and `false` to unset protection, making it eligible for termination. |
| `expiresInMinutes` | integer | no |  | If you set `protectionEnabled` to `true`, you can specify the duration for task protection in minutes. You can specify a value from 1 minute to up to 2,880 minutes (48 hours). During this time, your task will not be terminated by scale-in events from Service Auto Scaling or deployments. After this time period lapses, `protectionEnabled` will be reset to `false`.<br>If you don’t specify the time, then the task is automatically protected for 120 minutes (2 hours). |

Response (`UpdateTaskProtectionResponse`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `protectedTasks` | list<[ProtectedTask](shapes-2.md#protectedtask)> |  | A list of tasks with the following information.<br>- `taskArn`: The task ARN.<br>- `protectionEnabled`: The protection status of the task. If scale-in protection is turned on for a task, the value is `true`. Otherwise, it is `false`.<br>- `expirationDate`: The epoch time when protection for the task will expire. |
| `failures` | list<[Failure](shapes-1.md#failure)> |  | Any failures associated with the call. |

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`ClientException`](shapes-1.md#clientexception), [`ClusterNotFoundException`](shapes-1.md#clusternotfoundexception), [`InvalidParameterException`](shapes-2.md#invalidparameterexception), [`ResourceNotFoundException`](shapes-2.md#resourcenotfoundexception), [`ServerException`](shapes-3.md#serverexception), [`UnsupportedFeatureException`](shapes-3.md#unsupportedfeatureexception)

Example from the model (`smithy.api#examples` of `UpdateTaskProtection`, lines 28548-28569 of the model file, verbatim): To set task scale-in protection for a task for 60 minutes

```json
          {
            "title": "To set task scale-in protection for a task for 60 minutes",
            "documentation": "This example enables scale-in protection for a task for 60 minutes.",
            "input": {
              "cluster": "test-task-protection",
              "tasks": [
                "b8b1cf532d0e46ba8d44a40d1de16772"
              ],
              "protectionEnabled": true,
              "expiresInMinutes": 60
            },
            "output": {
              "protectedTasks": [
                {
                  "taskArn": "arn:aws:ecs:us-west-2:012345678910:task/default/b8b1cf532d0e46ba8d44a40d1de16772",
                  "protectionEnabled": true,
                  "expirationDate": "2022-11-02T06:56:32.553Z"
                }
              ],
              "failures": []
            }
          },
```

Example from the model (`smithy.api#examples` of `UpdateTaskProtection`, lines 28570-28590 of the model file, verbatim): To set task scale-in protection for the default time period in minutes

```json
          {
            "title": "To set task scale-in protection for the default time period in minutes",
            "documentation": "This example enables task scale-in protection for a task, without specifying the expiresInMinutes parameter, for the default protection period of 120 minutes.",
            "input": {
              "cluster": "test-task-protection",
              "tasks": [
                "b8b1cf532d0e46ba8d44a40d1de16772"
              ],
              "protectionEnabled": true
            },
            "output": {
              "protectedTasks": [
                {
                  "taskArn": "arn:aws:ecs:us-west-2:012345678910:task/default/b8b1cf532d0e46ba8d44a40d1de16772",
                  "protectionEnabled": true,
                  "expirationDate": "2022-11-02T06:56:32.553Z"
                }
              ],
              "failures": []
            }
          },
```

Example from the model (`smithy.api#examples` of `UpdateTaskProtection`, lines 28591-28610 of the model file, verbatim): To remove task scale-in protection

```json
          {
            "title": "To remove task scale-in protection",
            "documentation": "This example removes scale-in protection for a task.",
            "input": {
              "cluster": "test-task-protection",
              "tasks": [
                "b8b1cf532d0e46ba8d44a40d1de16772"
              ],
              "protectionEnabled": false
            },
            "output": {
              "protectedTasks": [
                {
                  "taskArn": "arn:aws:ecs:us-west-2:012345678910:task/default/b8b1cf532d0e46ba8d44a40d1de16772",
                  "protectionEnabled": false
                }
              ],
              "failures": []
            }
          }
```

### `UpdateTaskSet`

- Modifies a task set. This is used when a service uses the `EXTERNAL` deployment controller type. For more information, see [Amazon ECS Deployment Types](https://docs.aws.amazon.com/AmazonECS/latest/developerguide/deployment-types.html) in the Amazon Elastic Container Service Developer Guide.
- HTTP: `POST /` with `X-Amz-Target: AmazonEC2ContainerServiceV20141113.UpdateTaskSet`
- CLI: `aws ecs update-task-set`
- boto3: `update_task_set` (client `ecs`)
- IAM actions: `ecs:UpdateTaskSet`

Request (`UpdateTaskSetRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `cluster` | string | yes |  | The short name or full Amazon Resource Name (ARN) of the cluster that hosts the service that the task set is found in. |
| `service` | string | yes |  | The short name or full Amazon Resource Name (ARN) of the service that the task set is found in. |
| `taskSet` | string | yes |  | The short name or full Amazon Resource Name (ARN) of the task set to update. |
| `scale` | [Scale](shapes-2.md#scale) | yes |  | A floating-point percentage of the desired number of tasks to place and keep running in the task set. |

Response (`UpdateTaskSetResponse`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `taskSet` | [TaskSet](shapes-3.md#taskset) |  | Details about the task set. |

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`ClientException`](shapes-1.md#clientexception), [`ClusterNotFoundException`](shapes-1.md#clusternotfoundexception), [`InvalidParameterException`](shapes-2.md#invalidparameterexception), [`LimitExceededException`](shapes-2.md#limitexceededexception), [`ServerException`](shapes-3.md#serverexception), [`ServiceNotActiveException`](shapes-3.md#servicenotactiveexception), [`ServiceNotFoundException`](shapes-3.md#servicenotfoundexception), [`TaskSetNotFoundException`](shapes-3.md#tasksetnotfoundexception), [`UnsupportedFeatureException`](shapes-3.md#unsupportedfeatureexception)

Example from the model (`smithy.api#examples` of `UpdateTaskSet`, lines 28729-28774 of the model file, verbatim): To update a task set

```json
          {
            "title": "To update a task set",
            "documentation": "This example updates the task set to adjust the scale.",
            "input": {
              "cluster": "MyCluster",
              "service": "MyService",
              "taskSet": "arn:aws:ecs:us-west-2:123456789012:task-set/MyCluster/MyService/ecs-svc/1234567890123456789",
              "scale": {
                "value": 50,
                "unit": "PERCENT"
              }
            },
            "output": {
              "taskSet": {
                "id": "ecs-svc/1234567890123456789",
                "taskSetArn": "arn:aws:ecs:us-west-2:123456789012:task-set/MyCluster/MyService/ecs-svc/1234567890123456789",
                "status": "ACTIVE",
                "taskDefinition": "arn:aws:ecs:us-west-2:123456789012:task-definition/sample-fargate:2",
                "computedDesiredCount": 0,
                "pendingCount": 0,
                "runningCount": 0,
                "createdAt": 1557128360.711,
                "updatedAt": 1557129279.914,
                "launchType": "EC2",
                "networkConfiguration": {
                  "awsvpcConfiguration": {
                    "subnets": [
                      "subnet-12344321"
                    ],
                    "securityGroups": [
                      "sg-12344321"
                    ],
                    "assignPublicIp": "DISABLED"
                  }
                },
                "loadBalancers": [],
                "serviceRegistries": [],
                "scale": {
                  "value": 50,
                  "unit": "PERCENT"
                },
                "stabilityStatus": "STABILIZING",
                "stabilityStatusAt": 1557129279.914
              }
            }
          }
```

## Notes

- Source: https://github.com/aws/api-models-aws/blob/5f67801665323ce243c208079783ed895324e99a/models/ecs/service/2014-11-13/ecs-2014-11-13.json (api-models-aws commit `5f67801665323ce243c208079783ed895324e99a`, 2026-11-30). Generated from the Smithy JSON AST; descriptions are the model's `smithy.api#documentation` converted from HTML (paragraphs and list items joined with `<br>`).
- Source: https://docs.aws.amazon.com/service-authorization/latest/reference/list_ecs.html (Service Authorization Reference, retrieved 2026-12-01 as the Markdown twin https://docs.aws.amazon.com/service-authorization/latest/reference/full.md; CC BY-SA 4.0). IAM actions are the "IAM action" entries of the operation in the section "API operations defined by ..."; "not listed" means the documentation does not map the operation.
- Source: https://github.com/boto/botocore/blob/ba3471b9469e977642d72aea8df476b4dd26b2d1/botocore/data/ecs/2014-11-13/service-2.json (botocore 1.44.15: tag object `5fcd9d76a0711fdd02f93b0a402971921fdc2d9d`, commit `ba3471b9469e977642d72aea8df476b4dd26b2d1`; Apache-2.0). boto3 method names are botocore's `xform_name(operation, "_")` for operations present in that file.
- Not published: none for this service. The Service Authorization Reference JSON is used only for a local cross-check (it states no license); it maps no operation that the documentation leaves unmapped.
- Source: https://docs.aws.amazon.com/cli/latest/reference/ecs/index.html (AWS CLI v2 command reference 2.42.7, retrieved 2026-12-01). CLI commands are shown only when the reference lists them.

## Related

- [README](README.md)
