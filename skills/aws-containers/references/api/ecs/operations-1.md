---
source: https://github.com/aws/api-models-aws/blob/5f67801665323ce243c208079783ed895324e99a/models/ecs/service/2014-11-13/ecs-2014-11-13.json
---

# Amazon EC2 Container Service operations (ecs) (part 1/5)

## Signature / Usage

Operations of `ecs` (sdkId `ECS`, protocol `awsJson1_1`), from the Smithy model. Nested types link to `shapes-N.md`.

## Options / Props

### `AssociateGatewayWithCluster`

- Associates a gateway with an Amazon ECS cluster. After a cluster is associated with a gateway, services in that cluster can use the gateway for ingress. No changes take effect until you update a service in the cluster to use the gateway. A single cluster can be associated with up to 5 gateways.
- HTTP: `POST /` with `X-Amz-Target: AmazonEC2ContainerServiceV20141113.AssociateGatewayWithCluster`
- CLI: `aws ecs associate-gateway-with-cluster`
- boto3: `associate_gateway_with_cluster` (client `ecs`)
- IAM actions: `ecs:AssociateGatewayWithCluster`

Request (`AssociateGatewayWithClusterRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `gateway` | string | yes |  | The name or Amazon Resource Name (ARN) of the gateway to associate. |
| `cluster` | string | yes |  | The name or Amazon Resource Name (ARN) of the cluster to associate the gateway with. |

Response (`AssociateGatewayWithClusterResponse`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `gatewayArn` | string |  | The Amazon Resource Name (ARN) of the gateway. |
| `clusterArn` | string |  | The Amazon Resource Name (ARN) of the cluster. |
| `status` | [GatewayClusterAssociationStatus](shapes-1.md#gatewayclusterassociationstatus) |  | The status of the association. A new association is `ACTIVE`. |

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`ClientException`](shapes-1.md#clientexception), [`ClusterNotFoundException`](shapes-1.md#clusternotfoundexception), [`GatewayNotFoundException`](shapes-2.md#gatewaynotfoundexception), [`InvalidParameterException`](shapes-2.md#invalidparameterexception), [`ServerException`](shapes-3.md#serverexception), [`UnsupportedFeatureException`](shapes-3.md#unsupportedfeatureexception)

Example from the model (`smithy.api#examples` of `AssociateGatewayWithCluster`, lines 1867-1879 of the model file, verbatim): To associate a gateway with a cluster

```json
          {
            "title": "To associate a gateway with a cluster",
            "documentation": "This example associates the gateway named my-gateway with the cluster named my-cluster so that services in the cluster can use the gateway for ingress.",
            "input": {
              "gateway": "my-gateway",
              "cluster": "my-cluster"
            },
            "output": {
              "gatewayArn": "arn:aws:ecs:us-east-1:123456789012:gateway/my-gateway/a1b2c3d4e5f6478890abcdef12345678",
              "clusterArn": "arn:aws:ecs:us-east-1:123456789012:cluster/my-cluster",
              "status": "ACTIVE"
            }
          }
```

### `ContinueServiceDeployment`

- Continues or rolls back an Amazon ECS service deployment that is paused at a lifecycle hook.<br>When a service deployment reaches a lifecycle stage that has a `PAUSE` hook configured, the deployment pauses and waits for an explicit action. Use this API to either continue the deployment to the next stage or roll back to the previous service revision.<br>To find the `hookId` of the paused hook, call [DescribeServiceDeployments](https://docs.aws.amazon.com/AmazonECS/latest/APIReference/API_DescribeServiceDeployments.html) and inspect the `lifecycleHookDetails` field.<br>For more information, see [Continuing Amazon ECS service deployments](https://docs.aws.amazon.com/AmazonECS/latest/developerguide/continue-service-deployment.html) in the Amazon Elastic Container Service Developer Guide.
- HTTP: `POST /` with `X-Amz-Target: AmazonEC2ContainerServiceV20141113.ContinueServiceDeployment`
- CLI: `aws ecs continue-service-deployment`
- boto3: `continue_service_deployment` (client `ecs`)
- IAM actions: `ecs:ContinueServiceDeployment`

Request (`ContinueServiceDeploymentRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `serviceDeploymentArn` | string | yes |  | The ARN of the service deployment to continue or roll back. |
| `hookId` | string | yes |  | The ID of the paused lifecycle hook to act on. You can find the `hookId` by calling [DescribeServiceDeployments](https://docs.aws.amazon.com/AmazonECS/latest/APIReference/API_DescribeServiceDeployments.html) and inspecting the `lifecycleHookDetails` field of the service deployment. |
| `action` | [DeploymentLifecycleHookAction](shapes-1.md#deploymentlifecyclehookaction) | no |  | The action to take on the paused lifecycle hook. Valid values are:<br>- `CONTINUE` - Proceeds the deployment to the next lifecycle stage.<br>- `ROLLBACK` - Rolls back the deployment to the previous service revision.<br>If no value is specified, the default action is `CONTINUE`. |

Response (`ContinueServiceDeploymentResponse`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `serviceDeploymentArn` | string |  | The ARN of the service deployment that was continued or rolled back. |

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`ClientException`](shapes-1.md#clientexception), [`InvalidParameterException`](shapes-2.md#invalidparameterexception), [`ServerException`](shapes-3.md#serverexception), [`ServiceDeploymentNotFoundException`](shapes-3.md#servicedeploymentnotfoundexception), [`UnsupportedFeatureException`](shapes-3.md#unsupportedfeatureexception)

Example from the model (`smithy.api#examples` of `ContinueServiceDeployment`, lines 4123-4134 of the model file, verbatim): To continue a paused service deployment

```json
          {
            "title": "To continue a paused service deployment",
            "documentation": "This example continues a service deployment that is paused at a lifecycle hook, using the CONTINUE action to proceed to the next deployment stage.",
            "input": {
              "serviceDeploymentArn": "arn:aws:ecs:us-east-1:123456789012:service-deployment/MyCluster/MyService/r9i43YFjvgF_xlg7m2eJ1r",
              "hookId": "ecs-pause-Xk7rT2mP9sLwQn4vB8fYd3hJ6gA1cE5iO0uR_ZpWq",
              "action": "CONTINUE"
            },
            "output": {
              "serviceDeploymentArn": "arn:aws:ecs:us-east-1:123456789012:service-deployment/MyCluster/MyService/r9i43YFjvgF_xlg7m2eJ1r"
            }
          },
```

Example from the model (`smithy.api#examples` of `ContinueServiceDeployment`, lines 4135-4146 of the model file, verbatim): To roll back a paused service deployment

```json
          {
            "title": "To roll back a paused service deployment",
            "documentation": "This example rolls back a service deployment that is paused at a lifecycle hook, using the ROLLBACK action to revert to the previous service revision.",
            "input": {
              "serviceDeploymentArn": "arn:aws:ecs:us-east-1:123456789012:service-deployment/MyCluster/MyService/r9i43YFjvgF_xlg7m2eJ1r",
              "hookId": "ecs-pause-Xk7rT2mP9sLwQn4vB8fYd3hJ6gA1cE5iO0uR_ZpWq",
              "action": "ROLLBACK"
            },
            "output": {
              "serviceDeploymentArn": "arn:aws:ecs:us-east-1:123456789012:service-deployment/MyCluster/MyService/r9i43YFjvgF_xlg7m2eJ1r"
            }
          }
```

### `CreateCapacityProvider`

- Creates a capacity provider. Capacity providers are associated with a cluster and are used in capacity provider strategies to facilitate cluster auto scaling. You can create capacity providers for Amazon ECS Managed Instances and EC2 instances. Fargate has the predefined `FARGATE` and `FARGATE_SPOT` capacity providers.
- HTTP: `POST /` with `X-Amz-Target: AmazonEC2ContainerServiceV20141113.CreateCapacityProvider`
- CLI: `aws ecs create-capacity-provider`
- boto3: `create_capacity_provider` (client `ecs`)
- IAM actions: `ecs:CreateCapacityProvider`, `ecs:PutClusterCapacityProviders`, `ecs:TagResource`, `iam:PassRole`
- Idempotent

Request (`CreateCapacityProviderRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `name` | string | yes |  | The name of the capacity provider. Up to 255 characters are allowed. They include letters (both upper and lowercase letters), numbers, underscores (\_), and hyphens (-). The name can't be prefixed with "`aws`", "`ecs`", or "`fargate`". |
| `cluster` | string | no |  | The name of the cluster to associate with the capacity provider. When you create a capacity provider with Amazon ECS Managed Instances, it becomes available only within the specified cluster. |
| `autoScalingGroupProvider` | [AutoScalingGroupProvider](shapes-2.md#autoscalinggroupprovider) | no |  | The details of the Auto Scaling group for the capacity provider. |
| `managedInstancesProvider` | [CreateManagedInstancesProviderConfiguration](shapes-3.md#createmanagedinstancesproviderconfiguration) | no |  | The configuration for the Amazon ECS Managed Instances provider. This configuration specifies how Amazon ECS manages Amazon EC2 instances on your behalf, including the infrastructure role, instance launch template, and tag propagation settings. |
| `tags` | list<[Tag](shapes-3.md#tag)> | no | length 0..50 | The metadata that you apply to the capacity provider to categorize and organize them more conveniently. Each tag consists of a key and an optional value. You define both of them.<br>The following basic restrictions apply to tags:<br>- Maximum number of tags per resource - 50<br>- For each resource, each tag key must be unique, and each tag key can have only one value.<br>- Maximum key length - 128 Unicode characters in UTF-8<br>- Maximum value length - 256 Unicode characters in UTF-8<br>- If your tagging schema is used across multiple services and resources, remember that other services may have restrictions on allowed characters. Generally allowed characters are: letters, numbers, and spaces representable in UTF-8, and the following characters: + - = . \_ : / @.<br>- Tag keys and values are case-sensitive.<br>- Do not use `aws:`, `AWS:`, or any upper or lowercase combination of such as a prefix for either keys or values as it is reserved for Amazon Web Services use. You cannot edit or delete tag keys or values with this prefix. Tags with this prefix do not count against your tags per resource limit. |

Response (`CreateCapacityProviderResponse`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `capacityProvider` | [CapacityProvider](shapes-4.md#capacityprovider) |  | The full description of the new capacity provider. |

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`ClientException`](shapes-1.md#clientexception), [`ClusterNotFoundException`](shapes-1.md#clusternotfoundexception), [`InvalidParameterException`](shapes-2.md#invalidparameterexception), [`LimitExceededException`](shapes-2.md#limitexceededexception), [`ServerException`](shapes-3.md#serverexception), [`UnsupportedFeatureException`](shapes-3.md#unsupportedfeatureexception), [`UpdateInProgressException`](shapes-3.md#updateinprogressexception)

Example from the model (`smithy.api#examples` of `CreateCapacityProvider`, lines 4283-4316 of the model file, verbatim): To create a capacity provider 

```json
          {
            "title": "To create a capacity provider ",
            "documentation": "This example creates a capacity provider that uses the specified Auto Scaling group MyASG and has managed scaling and manager termination protection enabled. ",
            "input": {
              "name": "MyCapacityProvider",
              "autoScalingGroupProvider": {
                "autoScalingGroupArn": "arn:aws:autoscaling:us-east-1:123456789012:autoScalingGroup:57ffcb94-11f0-4d6d-bf60-3bac5EXAMPLE:autoScalingGroupName/MyASG",
                "managedScaling": {
                  "status": "ENABLED",
                  "targetCapacity": 100
                },
                "managedTerminationProtection": "ENABLED"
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
                    "targetCapacity": 100,
                    "minimumScalingStepSize": 1,
                    "maximumScalingStepSize": 10000,
                    "instanceWarmupPeriod": 300
                  },
                  "managedTerminationProtection": "ENABLED"
                },
                "tags": []
              }
            }
          }
```

### `CreateCluster`

- Creates a new Amazon ECS cluster. By default, your account receives a `default` cluster when you launch your first container instance. However, you can create your own cluster with a unique name.<br>Note:<br>When you call the [CreateCluster](https://docs.aws.amazon.com/AmazonECS/latest/APIReference/API_CreateCluster.html) API operation, Amazon ECS attempts to create the Amazon ECS service-linked role for your account. This is so that it can manage required resources in other Amazon Web Services services on your behalf. However, if the user that makes the call doesn't have permissions to create the service-linked role, it isn't created. For more information, see [Using service-linked roles for Amazon ECS](https://docs.aws.amazon.com/AmazonECS/latest/developerguide/using-service-linked-roles.html) in the Amazon Elastic Container Service Developer Guide.
- HTTP: `POST /` with `X-Amz-Target: AmazonEC2ContainerServiceV20141113.CreateCluster`
- CLI: `aws ecs create-cluster`
- boto3: `create_cluster` (client `ecs`)
- IAM actions: `ecs:CreateCluster`, `ecs:TagResource`

Request (`CreateClusterRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `clusterName` | string | no |  | The name of your cluster. If you don't specify a name for your cluster, you create a cluster that's named `default`. Up to 255 letters (uppercase and lowercase), numbers, underscores, and hyphens are allowed. |
| `tags` | list<[Tag](shapes-3.md#tag)> | no | length 0..50 | The metadata that you apply to the cluster to help you categorize and organize them. Each tag consists of a key and an optional value. You define both.<br>The following basic restrictions apply to tags:<br>- Maximum number of tags per resource - 50<br>- For each resource, each tag key must be unique, and each tag key can have only one value.<br>- Maximum key length - 128 Unicode characters in UTF-8<br>- Maximum value length - 256 Unicode characters in UTF-8<br>- If your tagging schema is used across multiple services and resources, remember that other services may have restrictions on allowed characters. Generally allowed characters are: letters, numbers, and spaces representable in UTF-8, and the following characters: + - = . \_ : / @.<br>- Tag keys and values are case-sensitive.<br>- Do not use `aws:`, `AWS:`, or any upper or lowercase combination of such as a prefix for either keys or values as it is reserved for Amazon Web Services use. You cannot edit or delete tag keys or values with this prefix. Tags with this prefix do not count against your tags per resource limit. |
| `settings` | list<[ClusterSetting](shapes-1.md#clustersetting)> | no |  | The setting to use when creating a cluster. This parameter is used to turn on CloudWatch Container Insights for a cluster. If this value is specified, it overrides the `containerInsights` value set with [PutAccountSetting](https://docs.aws.amazon.com/AmazonECS/latest/APIReference/API_PutAccountSetting.html) or [PutAccountSettingDefault](https://docs.aws.amazon.com/AmazonECS/latest/APIReference/API_PutAccountSettingDefault.html). |
| `configuration` | [ClusterConfiguration](shapes-2.md#clusterconfiguration) | no |  | The `execute` command configuration for the cluster. |
| `capacityProviders` | list<string> | no |  | The short name of one or more capacity providers to associate with the cluster. A capacity provider must be associated with a cluster before it can be included as part of the default capacity provider strategy of the cluster or used in a capacity provider strategy when calling the [CreateService](https://docs.aws.amazon.com/AmazonECS/latest/APIReference/API_CreateService.html) or [RunTask](https://docs.aws.amazon.com/AmazonECS/latest/APIReference/API_RunTask.html) actions.<br>If specifying a capacity provider that uses an Auto Scaling group, the capacity provider must be created but not associated with another cluster. New Auto Scaling group capacity providers can be created with the [CreateCapacityProvider](https://docs.aws.amazon.com/AmazonECS/latest/APIReference/API_CreateCapacityProvider.html) API operation.<br>To use a Fargate capacity provider, specify either the `FARGATE` or `FARGATE_SPOT` capacity providers. The Fargate capacity providers are available to all accounts and only need to be associated with a cluster to be used.<br>The [PutClusterCapacityProviders](https://docs.aws.amazon.com/AmazonECS/latest/APIReference/API_PutClusterCapacityProviders.html) API operation is used to update the list of available capacity providers for a cluster after the cluster is created. |
| `defaultCapacityProviderStrategy` | list<[CapacityProviderStrategyItem](shapes-1.md#capacityproviderstrategyitem)> | no |  | The capacity provider strategy to set as the default for the cluster. After a default capacity provider strategy is set for a cluster, when you call the [CreateService](https://docs.aws.amazon.com/AmazonECS/latest/APIReference/API_CreateService.html) or [RunTask](https://docs.aws.amazon.com/AmazonECS/latest/APIReference/API_RunTask.html) APIs with no capacity provider strategy or launch type specified, the default capacity provider strategy for the cluster is used.<br>If a default capacity provider strategy isn't defined for a cluster when it was created, it can be defined later with the [PutClusterCapacityProviders](https://docs.aws.amazon.com/AmazonECS/latest/APIReference/API_PutClusterCapacityProviders.html) API operation. |
| `serviceConnectDefaults` | [ClusterServiceConnectDefaultsRequest](shapes-1.md#clusterserviceconnectdefaultsrequest) | no |  | Use this parameter to set a default Service Connect namespace. After you set a default Service Connect namespace, any new services with Service Connect turned on that are created in the cluster are added as client services in the namespace. This setting only applies to new services that set the `enabled` parameter to `true` in the `ServiceConnectConfiguration`. You can set the namespace of each service individually in the `ServiceConnectConfiguration` to override this default parameter.<br>Tasks that run in a namespace can use short names to connect to services in the namespace. Tasks can connect to services across all of the clusters in the namespace. Tasks connect through a managed proxy container that collects logs and metrics for increased visibility. Only the tasks that Amazon ECS services create are supported with Service Connect. For more information, see [Service Connect](https://docs.aws.amazon.com/AmazonECS/latest/developerguide/service-connect.html) in the Amazon Elastic Container Service Developer Guide. |

Response (`CreateClusterResponse`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `cluster` | [Cluster](shapes-3.md#cluster) |  | The full description of your new cluster. |

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`ClientException`](shapes-1.md#clientexception), [`InvalidParameterException`](shapes-2.md#invalidparameterexception), [`NamespaceNotFoundException`](shapes-2.md#namespacenotfoundexception), [`ServerException`](shapes-3.md#serverexception)

Example from the model (`smithy.api#examples` of `CreateCluster`, lines 4426-4443 of the model file, verbatim): To create a new cluster

```json
          {
            "title": "To create a new cluster",
            "documentation": "This example creates a cluster in your default region.",
            "input": {
              "clusterName": "my_cluster"
            },
            "output": {
              "cluster": {
                "status": "ACTIVE",
                "clusterName": "my_cluster",
                "registeredContainerInstancesCount": 0,
                "pendingTasksCount": 0,
                "runningTasksCount": 0,
                "activeServicesCount": 0,
                "clusterArn": "arn:aws:ecs:us-east-1:012345678910:cluster/my_cluster"
              }
            }
          }
```

### `CreateDaemon`

- Creates a new daemon in the specified cluster and capacity providers. A daemon deploys cross-cutting software agents such as security monitoring, telemetry, and logging independently across your Amazon ECS infrastructure.<br>Amazon ECS deploys exactly one daemon task on each container instance of the specified capacity providers. When a container instance registers with the cluster, Amazon ECS automatically starts daemon tasks. Amazon ECS starts a daemon task before scheduling other tasks.<br>Daemons are essential for instance health - if a daemon task stops, Amazon ECS automatically drains and replaces that container instance.<br>Note:<br>ECS Managed Daemons is only supported for Amazon ECS Managed Instances Capacity Providers.
- HTTP: `POST /` with `X-Amz-Target: AmazonEC2ContainerServiceV20141113.CreateDaemon`
- CLI: `aws ecs create-daemon`
- boto3: `create_daemon` (client `ecs`)
- IAM actions: `ecs:CreateDaemon`, `ecs:TagResource`, `iam:PassRole`

Request (`CreateDaemonRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `daemonName` | string | yes |  | The name of the daemon. Up to 255 letters (uppercase and lowercase), numbers, underscores, and hyphens are allowed. |
| `clusterArn` | string | no |  | The Amazon Resource Name (ARN) of the cluster to create the daemon in. |
| `daemonTaskDefinitionArn` | string | yes |  | The Amazon Resource Name (ARN) of the daemon task definition to use for the daemon. |
| `capacityProviderArns` | list<string> | yes |  | The Amazon Resource Names (ARNs) of the capacity providers to associate with the daemon. The daemon deploys tasks on container instances managed by these capacity providers. |
| `deploymentConfiguration` | [DaemonDeploymentConfiguration](shapes-1.md#daemondeploymentconfiguration) | no |  | Optional deployment parameters that control how the daemon rolls out updates, including the drain percentage, alarm-based rollback, and bake time. |
| `tags` | list<[Tag](shapes-3.md#tag)> | no | length 0..50 | The metadata that you apply to the daemon to help you categorize and organize them. Each tag consists of a key and an optional value. You define both of them.<br>The following basic restrictions apply to tags:<br>- Maximum number of tags per resource - 50<br>- For each resource, each tag key must be unique, and each tag key can have only one value.<br>- Maximum key length - 128 Unicode characters in UTF-8<br>- Maximum value length - 256 Unicode characters in UTF-8<br>- If your tagging schema is used across multiple services and resources, remember that other services may have restrictions on allowed characters. Generally allowed characters are: letters, numbers, and spaces representable in UTF-8, and the following characters: + - = . \_ : / @.<br>- Tag keys and values are case-sensitive.<br>- Do not use `aws:`, `AWS:`, or any upper or lowercase combination of such as a prefix for either keys or values as it is reserved for Amazon Web Services use. You cannot edit or delete tag keys or values with this prefix. Tags with this prefix do not count against your tags per resource limit. |
| `propagateTags` | [DaemonPropagateTags](shapes-1.md#daemonpropagatetags) | no |  | Specifies whether to propagate the tags from the daemon to the daemon tasks. If you don't specify a value, the tags aren't propagated. You can only propagate tags to daemon tasks during task creation. To add tags to a task after task creation, use the [TagResource](https://docs.aws.amazon.com/AmazonECS/latest/APIReference/API_TagResource.html) API action. |
| `enableECSManagedTags` | boolean | no | model default `false` | Specifies whether to turn on Amazon ECS managed tags for the tasks in the daemon. For more information, see [Tagging your Amazon ECS resources](https://docs.aws.amazon.com/AmazonECS/latest/developerguide/ecs-using-tags.html) in the Amazon Elastic Container Service Developer Guide. |
| `enableExecuteCommand` | boolean | no | model default `false` | Determines whether the execute command functionality is turned on for the daemon. If `true`, the execute command functionality is turned on for all tasks in the daemon. |
| `clientToken` | string | no |  | An identifier that you provide to ensure the idempotency of the request. It must be unique and is case sensitive. Up to 36 ASCII characters in the range of 33-126 (inclusive) are allowed. |
| `critical` | boolean | no |  | If the `critical` parameter of a daemon is `true`, and the daemon task fails, stops, or becomes unhealthy, Amazon ECS drains the container instance and stops the other tasks running on it. If the `critical` parameter is `false`, the daemon task failure doesn't affect the other tasks on the instance. The default value is `true`.<br>A non-critical daemon doesn't block instance registration. The container instance becomes active and continues to run your other tasks, whether the daemon task fails during scale-out or during a deployment.<br>Amazon ECS emits an EventBridge event when a daemon task fails to start, for both critical and non-critical daemons.<br>Daemon task launch failures during a deployment are still counted by the deployment circuit breaker. The circuit breaker can roll back an unstable target revision. |

Response (`CreateDaemonResponse`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `daemonArn` | string |  | The Amazon Resource Name (ARN) of the daemon. |
| `status` | [DaemonStatus](shapes-1.md#daemonstatus) |  | The status of the daemon. |
| `createdAt` | timestamp |  | The Unix timestamp for the time when the daemon was created. |
| `deploymentArn` | string |  | The Amazon Resource Name (ARN) of the initial daemon deployment. This deployment places daemon tasks on each container instance of the specified capacity providers. |

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`ClientException`](shapes-1.md#clientexception), [`ClusterNotFoundException`](shapes-1.md#clusternotfoundexception), [`InvalidParameterException`](shapes-2.md#invalidparameterexception), [`PlatformUnknownException`](shapes-2.md#platformunknownexception), [`ServerException`](shapes-3.md#serverexception), [`UnsupportedFeatureException`](shapes-3.md#unsupportedfeatureexception)

Example from the model (`smithy.api#examples` of `CreateDaemon`, lines 4575-4596 of the model file, verbatim): To create a daemon

```json
          {
            "title": "To create a daemon",
            "documentation": "This example creates a daemon named my-monitoring-daemon in the specified cluster that uses the monitoring-agent daemon task definition and deploys to the specified capacity provider.",
            "input": {
              "daemonName": "my-monitoring-daemon",
              "clusterArn": "arn:aws:ecs:us-east-1:123456789012:cluster/my-cluster",
              "daemonTaskDefinitionArn": "arn:aws:ecs:us-east-1:123456789012:daemon-task-definition/monitoring-agent:1",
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
              "deploymentArn": "arn:aws:ecs:us-east-1:123456789012:daemon-deployment/my-cluster/my-monitoring-daemon/aB1cD2eF3gH4iJ5k"
            }
          }
```

### `CreateExpressGatewayService`

- Creates an Express service that simplifies deploying containerized web applications on Amazon ECS with managed Amazon Web Services infrastructure. This operation provisions and configures Application Load Balancers, target groups, security groups, and auto-scaling policies automatically.<br>Specify a primary container configuration with your application image and basic settings. Amazon ECS creates the necessary Amazon Web Services resources for traffic distribution, health monitoring, network access control, and capacity management.<br>Provide an execution role for task operations and an infrastructure role for managing Amazon Web Services resources on your behalf.
- HTTP: `POST /` with `X-Amz-Target: AmazonEC2ContainerServiceV20141113.CreateExpressGatewayService`
- CLI: `aws ecs create-express-gateway-service`
- boto3: `create_express_gateway_service` (client `ecs`)
- IAM actions: `ecs:AssociateGatewayWithCluster`, `ecs:CreateCluster`, `ecs:CreateExpressGatewayService`, `ecs:CreateGateway`, `ecs:RegisterTaskDefinition`, `ecs:TagResource`, `iam:PassRole`

Request (`CreateExpressGatewayServiceRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `executionRoleArn` | string | no |  | The Amazon Resource Name (ARN) of the task execution role that grants the Amazon ECS container agent permission to make Amazon Web Services API calls on your behalf. This role is required for Amazon ECS to pull container images from Amazon ECR, send container logs to Amazon CloudWatch Logs, and retrieve sensitive data from Amazon Web Services Systems Manager Parameter Store or Amazon Web Services Secrets Manager.<br>The execution role must include the `AmazonECSTaskExecutionRolePolicy` managed policy or equivalent permissions. For Express services, this role is used during task startup and runtime for container management operations. |
| `infrastructureRoleArn` | string | yes |  | The Amazon Resource Name (ARN) of the infrastructure role that grants Amazon ECS permission to create and manage Amazon Web Services resources on your behalf for the Express service. This role is used to provision and manage Application Load Balancers, target groups, security groups, auto-scaling policies, and other Amazon Web Services infrastructure components.<br>The infrastructure role must include permissions for Elastic Load Balancing, Application Auto Scaling, Amazon EC2 (for security groups), and other services required for managed infrastructure. This role is only used during Express service creation, updates, and deletion operations. |
| `serviceName` | string | no |  | The name of the Express service. This name must be unique within the specified cluster and can contain up to 255 letters (uppercase and lowercase), numbers, underscores, and hyphens. The name is used to identify the service in the Amazon ECS console and API operations.<br>If you don't specify a service name, Amazon ECS generates a unique name for the service. The service name becomes part of the service ARN and cannot be changed after the service is created. |
| `cluster` | string | no |  | The short name or full Amazon Resource Name (ARN) of the cluster on which to create the Express service. If you do not specify a cluster, the `default` cluster is assumed. |
| `healthCheckPath` | string | no |  | The path on the container that the Application Load Balancer uses for health checks. This should be a valid HTTP endpoint that returns a successful response (HTTP 200) when the application is healthy.<br>If not specified, the default health check path is `/ping`. The health check path must start with a forward slash and can include query parameters. Examples: `/health`, `/api/status`, `/ping?format=json`. |
| `primaryContainer` | [ExpressGatewayContainer](shapes-3.md#expressgatewaycontainer) | no |  | The primary container configuration for the Express service. This defines the main application container that will receive traffic from the Application Load Balancer.<br>The primary container must specify at minimum a container image. You can also configure the container port (defaults to 80), logging configuration, environment variables, secrets, and startup commands. The container image can be from Amazon ECR, Docker Hub, or any other container registry accessible to your execution role. |
| `taskRoleArn` | string | no |  | The Amazon Resource Name (ARN) of the IAM role that containers in this task can assume. This role allows your application code to access other Amazon Web Services services securely.<br>The task role is different from the execution role. While the execution role is used by the Amazon ECS agent to set up the task, the task role is used by your application code running inside the container to make Amazon Web Services API calls. If your application doesn't need to access Amazon Web Services services, you can omit this parameter. |
| `networkConfiguration` | [ExpressGatewayServiceNetworkConfiguration](shapes-1.md#expressgatewayservicenetworkconfiguration) | no |  | The network configuration for the Express service tasks. This specifies the VPC subnets and security groups for the tasks.<br>For Express services, you can specify custom security groups and subnets. If not provided, Amazon ECS will use the default VPC configuration and create appropriate security groups automatically. The network configuration determines how your service integrates with your VPC and what network access it has. |
| `cpu` | string | no |  | The number of CPU units used by the task. This parameter determines the CPU allocation for each task in the Express service. The default value for an Express service is 256 (.25 vCPU). |
| `memory` | string | no |  | The amount of memory (in MiB) used by the task. This parameter determines the memory allocation for each task in the Express service. The default value for an express service is 512 MiB. |
| `cpuArchitecture` | [ExpressCpuArchitecture](shapes-1.md#expresscpuarchitecture) | no |  | The CPU architecture that the task runs on. If you don't specify a value, the default is `X86_64`.<br>Valid values:<br>- `X86_64` - The x86 64-bit architecture.<br>- `ARM64` - The 64-bit ARM architecture.<br>Ensure that the container image you specify supports the architecture you choose. The operating system family for an Express service is always `LINUX`.<br>You can't specify `cpuArchitecture` together with `taskDefinitionArn`. |
| `scalingTarget` | [ExpressGatewayScalingTarget](shapes-1.md#expressgatewayscalingtarget) | no |  | The auto-scaling configuration for the Express service. This defines how the service automatically adjusts the number of running tasks based on demand.<br>You can specify the minimum and maximum number of tasks, the scaling metric (CPU utilization, memory utilization, or request count per target), and the target value for the metric. If not specified, the default target value for an Express service is 60. |
| `tags` | list<[Tag](shapes-3.md#tag)> | no | length 0..50 | The metadata that you apply to the Express service to help categorize and organize it. Each tag consists of a key and an optional value. You can apply up to 50 tags to a service. |
| `taskDefinitionArn` | string | no |  | The Amazon Resource Name (ARN) of a task definition to use to create the Express Gateway service. This allows you to manage your own task definition, giving you more control over the service configuration such as adding sidecar containers.<br>The task definition must have a container named `Main` with a single TCP port mapping that includes a container port and port name. The task definition must also have `FARGATE` compatibility.<br>If you provide a task definition ARN, you cannot also specify `primaryContainer`, `executionRoleArn`, `taskRoleArn`, `cpu`, `memory`, or `cpuArchitecture`. |

Response (`CreateExpressGatewayServiceResponse`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `service` | [ECSExpressGatewayService](shapes-3.md#ecsexpressgatewayservice) |  | The full description of your Express service following the create operation. |

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`ClientException`](shapes-1.md#clientexception), [`ClusterNotFoundException`](shapes-1.md#clusternotfoundexception), [`InvalidParameterException`](shapes-2.md#invalidparameterexception), [`PlatformTaskDefinitionIncompatibilityException`](shapes-2.md#platformtaskdefinitionincompatibilityexception), [`PlatformUnknownException`](shapes-2.md#platformunknownexception), [`ServerException`](shapes-3.md#serverexception), [`UnsupportedFeatureException`](shapes-3.md#unsupportedfeatureexception)

### `CreateGateway`

- Creates a gateway. A gateway defines and dynamically manages ingress paths for your Amazon ECS services, handling traffic routing and infrastructure across multiple services while optimizing infrastructure usage. `CreateGateway` is a synchronous operation and the gateway is returned with a status of `ACTIVE`. The load balancers and other infrastructure that a gateway manages aren't created until a service in an associated cluster begins using the gateway.<br>To use this operation, you must have the `iam:PassRole` permission for the infrastructure role that you specify in `infrastructureRoleArn`.
- HTTP: `POST /` with `X-Amz-Target: AmazonEC2ContainerServiceV20141113.CreateGateway`
- CLI: `aws ecs create-gateway`
- boto3: `create_gateway` (client `ecs`)
- IAM actions: `ecs:CreateGateway`, `ecs:TagResource`, `iam:PassRole`

Request (`CreateGatewayRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `name` | string | yes |  | The name for the gateway. The name must be unique within your account and can be up to 255 characters. |
| `infrastructureRoleArn` | string | yes |  | The Amazon Resource Name (ARN) of the IAM role that the gateway assumes to create and manage infrastructure on your behalf. |
| `clientToken` | string | no |  | A unique, case-sensitive identifier that you provide to ensure that the operation completes no more than one time. If this token matches a previous request, the service ignores the request, but does not return an error. |
| `deletionProtection` | boolean | no |  | Specifies whether to enable deletion protection for the gateway. When enabled, the gateway can't be deleted, and the gateway propagates this setting to the load balancers it manages. The default is `true`. |
| `configuration` | [GatewayConfiguration](shapes-2.md#gatewayconfiguration) | yes |  | The type-specific configuration for the gateway. Exactly one configuration variant must be set, and it determines the gateway type. For example, `hostSharedAlb` configures a gateway that uses Application Load Balancers with host-based routing. |
| `tags` | list<[Tag](shapes-3.md#tag)> | no | length 0..50 | The metadata that you apply to the gateway to help you categorize and organize it. Each tag consists of a key and an optional value. Depending on `propagateTags`, these tags can be applied to the infrastructure the gateway manages. |
| `propagateTags` | [PropagateGatewayTags](shapes-2.md#propagategatewaytags) | no |  | Specifies whether to propagate the tags from the gateway to the infrastructure that the gateway manages. The default is `GATEWAY`. |

Response (`CreateGatewayResponse`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `gatewayArn` | string |  | The Amazon Resource Name (ARN) of the gateway. |
| `name` | string |  | The name of the gateway. |
| `status` | [GatewayStatus](shapes-2.md#gatewaystatus) |  | The status of the gateway. A newly created gateway is always `ACTIVE`. |

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`ClientException`](shapes-1.md#clientexception), [`InvalidParameterException`](shapes-2.md#invalidparameterexception), [`ServerException`](shapes-3.md#serverexception), [`UnsupportedFeatureException`](shapes-3.md#unsupportedfeatureexception)

Example from the model (`smithy.api#examples` of `CreateGateway`, lines 4945-4980 of the model file, verbatim): To create a gateway

```json
          {
            "title": "To create a gateway",
            "documentation": "This example creates a gateway named my-gateway that uses internet-facing Application Load Balancers with host-based routing in the specified subnets.",
            "input": {
              "name": "my-gateway",
              "infrastructureRoleArn": "arn:aws:iam::123456789012:role/ecsInfrastructureRole",
              "configuration": {
                "hostSharedAlb": {
                  "networkConfiguration": {
                    "subnets": [
                      "subnet-0123456789abcdef0",
                      "subnet-0fedcba9876543210"
                    ],
                    "ipAddressType": "ipv4"
                  },
                  "scheme": "internet-facing",
                  "protocol": "HTTPS",
                  "port": 443,
                  "maxAlbCount": 10,
                  "httpDesync": "defensive"
                }
              },
              "tags": [
                {
                  "key": "team",
                  "value": "web"
                }
              ],
              "propagateTags": "GATEWAY"
            },
            "output": {
              "gatewayArn": "arn:aws:ecs:us-east-1:123456789012:gateway/my-gateway/a1b2c3d4e5f6478890abcdef12345678",
              "name": "my-gateway",
              "status": "ACTIVE"
            }
          }
```

### `CreateService`

- Runs and maintains your desired number of tasks from a specified task definition. If the number of tasks running in a service drops below the `desiredCount`, Amazon ECS runs another copy of the task in the specified cluster. To update an existing service, use [UpdateService](https://docs.aws.amazon.com/AmazonECS/latest/APIReference/API_UpdateService.html).<br>Note:<br>On March 21, 2024, a change was made to resolve the task definition revision before authorization. When a task definition revision is not specified, authorization will occur using the latest revision of a task definition.<br>Note:<br>Amazon Elastic Inference (EI) is no longer available to customers.<br>In addition to maintaining the desired count of tasks in your service, you can optionally run your service behind one or more load balancers. The load balancers distribute traffic across the tasks that are associated with the service. For more information, see [Service load balancing](https://docs.aws.amazon.com/AmazonECS/latest/developerguide/service-load-balancing.html) in the Amazon Elastic Container Service Developer Guide.<br>You can attach Amazon EBS volumes to Amazon ECS tasks by configuring the volume when creating or updating a service. `volumeConfigurations` is only supported for REPLICA service and not DAEMON service. For more information, see [Amazon EBS volumes](https://docs.aws.amazon.com/AmazonECS/latest/developerguide/ebs-volumes.html#ebs-volume-types) in the Amazon Elastic Container Service Developer Guide.<br>Tasks for services that don't use a load balancer are considered healthy if they're in the `RUNNING` state. Tasks for services that use a load balancer are considered healthy if they're in the `RUNNING` state and are reported as healthy by the load balancer.<br>There are two service scheduler strategies available:<br>- `REPLICA` - The replica scheduling strategy places and maintains your desired number of tasks across your cluster. By default, the service scheduler spreads tasks across Availability Zones. You can use task placement strategies and constraints to customize task placement decisions. For more information, see [Service scheduler concepts](https://docs.aws.amazon.com/AmazonECS/latest/developerguide/ecs_services.html) in the Amazon Elastic Container Service Developer Guide.<br>- `DAEMON` - The daemon scheduling strategy deploys exactly one task on each active container instance that meets all of the task placement constraints that you specify in your cluster. The service scheduler also evaluates the task placement constraints for running tasks. It also stops tasks that don't meet the placement constraints. When using this strategy, you don't need to specify a desired number of tasks, a task placement strategy, or use Service Auto Scaling policies. For more information, see [Amazon ECS services](https://docs.aws.amazon.com/AmazonECS/latest/developerguide/ecs_services.html) in the Amazon Elastic Container Service Developer Guide.<br>The deployment controller is the mechanism that determines how tasks are deployed for your service. The valid options are:<br>- ECS<br>When you create a service which uses the `ECS` deployment controller, you can choose between the following deployment strategies (which you can set in the “`strategy`” field in “`deploymentConfiguration`”): :<br>- `ROLLING`: When you create a service which uses the rolling update (`ROLLING`) deployment strategy, the Amazon ECS service scheduler replaces the currently running tasks with new tasks. The number of tasks that Amazon ECS adds or removes from the service during a rolling update is controlled by the service deployment configuration. For more information, see [Deploy Amazon ECS services by replacing tasks](https://docs.aws.amazon.com/AmazonECS/latest/developerguide/deployment-type-ecs.html) in the Amazon Elastic Container Service Developer Guide.<br>Rolling update deployments are best suited for the following scenarios:<br>- Gradual service updates: You need to update your service incrementally without taking the entire service offline at once.<br>- Limited resource requirements: You want to avoid the additional resource costs of running two complete environments simultaneously (as required by blue/green deployments).<br>- Acceptable deployment time: Your application can tolerate a longer deployment process, as rolling updates replace tasks one by one.<br>- No need for instant roll back: Your service can tolerate a rollback process that takes minutes rather than seconds.<br>- Simple deployment process: You prefer a straightforward deployment approach without the complexity of managing multiple environments, target groups, and listeners.<br>- No load balancer requirement: Your service doesn't use or require a load balancer, Application Load Balancer, Network Load Balancer, or Service Connect (which are required for blue/green deployments).<br>- Stateful applications: Your application maintains state that makes it difficult to run two parallel environments.<br>- Cost sensitivity: You want to minimize deployment costs by not running duplicate environments during deployment.<br>Rolling updates are the default deployment strategy for services and provide a balance between deployment safety and resource efficiency for many common application scenarios.<br>- `BLUE_GREEN`: A blue/green deployment strategy (`BLUE_GREEN`) is a release methodology that reduces downtime and risk by running two identical production environments called blue and green. With Amazon ECS blue/green deployments, you can validate new service revisions before directing production traffic to them. This approach provides a safer way to deploy changes with the ability to quickly roll back if needed. For more information, see [Amazon ECS blue/green deployments](https://docs.aws.amazon.com/AmazonECS/latest/developerguide/deployment-type-blue-green.html) in the Amazon Elastic Container Service Developer Guide.<br>Amazon ECS blue/green deployments are best suited for the following scenarios:<br>- Service validation: When you need to validate new service revisions before directing production traffic to them<br>- Zero downtime: When your service requires zero-downtime deployments<br>- Instant roll back: When you need the ability to quickly roll back if issues are detected<br>- Load balancer requirement: When your service uses Application Load Balancer, Network Load Balancer, or Service Connect<br>- `LINEAR`: A linear deployment strategy (`LINEAR`) gradually shifts traffic from the current production environment to a new environment in equal percentage increments. With Amazon ECS linear deployments, you can control the pace of traffic shifting and validate new service revisions with increasing amounts of production traffic.<br>Linear deployments are best suited for the following scenarios:<br>- Gradual validation: When you want to gradually validate your new service version with increasing traffic<br>- Performance monitoring: When you need time to monitor metrics and performance during the deployment<br>- Risk minimization: When you want to minimize risk by exposing the new version to production traffic incrementally<br>- Load balancer requirement: When your service uses Application Load Balancer or Service Connect<br>- `CANARY`: A canary deployment strategy (`CANARY`) shifts a small percentage of traffic to the new service revision first, then shifts the remaining traffic all at once after a specified time period. This allows you to test the new version with a subset of users before full deployment.<br>Canary deployments are best suited for the following scenarios:<br>- Feature testing: When you want to test new features with a small subset of users before full rollout<br>- Production validation: When you need to validate performance and functionality with real production traffic<br>- Blast radius control: When you want to minimize blast radius if issues are discovered in the new version<br>- Load balancer requirement: When your service uses Application Load Balancer or Service Connect<br>- External<br>Use a third-party deployment controller.<br>- Blue/green deployment (powered by CodeDeploy)<br>CodeDeploy installs an updated version of the application as a new replacement task set and reroutes production traffic from the original application task set to the replacement task set. The original task set is terminated after a successful deployment. Use this deployment controller to verify a new deployment of a service before sending production traffic to it.<br>When creating a service that uses the `EXTERNAL` deployment controller, you can specify only parameters that aren't controlled at the task set level. The only required parameter is the service name. You control your services using the [CreateTaskSet](https://docs.aws.amazon.com/AmazonECS/latest/APIReference/API_CreateTaskSet.html). For more information, see [Amazon ECS deployment types](https://docs.aws.amazon.com/AmazonECS/latest/developerguide/deployment-types.html) in the Amazon Elastic Container Service Developer Guide.<br>When the service scheduler launches new tasks, it determines task placement. For information about task placement and task placement strategies, see [Amazon ECS task placement](https://docs.aws.amazon.com/AmazonECS/latest/developerguide/task-placement.html) in the Amazon Elastic Container Service Developer Guide
- HTTP: `POST /` with `X-Amz-Target: AmazonEC2ContainerServiceV20141113.CreateService`
- CLI: `aws ecs create-service`
- boto3: `create_service` (client `ecs`)
- IAM actions: `ecs:CreateService`, `ecs:TagResource`, `iam:PassRole`

Request (`CreateServiceRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `cluster` | string | no |  | The short name or full Amazon Resource Name (ARN) of the cluster that you run your service on. If you do not specify a cluster, the default cluster is assumed. |
| `serviceName` | string | yes |  | The name of your service. Up to 255 letters (uppercase and lowercase), numbers, underscores, and hyphens are allowed. Service names must be unique within a cluster, but you can have similarly named services in multiple clusters within a Region or across multiple Regions. |
| `taskDefinition` | string | no |  | The `family` and `revision` (`family:revision`) or full ARN of the task definition to run in your service. If a `revision` isn't specified, the latest `ACTIVE` revision is used.<br>A task definition must be specified if the service uses either the `ECS` or `CODE_DEPLOY` deployment controllers.<br>For more information about deployment types, see [Amazon ECS deployment types](https://docs.aws.amazon.com/AmazonECS/latest/developerguide/deployment-types.html). |
| `availabilityZoneRebalancing` | [AvailabilityZoneRebalancing](shapes-1.md#availabilityzonerebalancing) | no |  | Indicates whether to use Availability Zone rebalancing for the service.<br>For more information, see [Balancing an Amazon ECS service across Availability Zones](https://docs.aws.amazon.com/AmazonECS/latest/developerguide/service-rebalancing.html) in the Amazon Elastic Container Service Developer Guide .<br>The default behavior of `AvailabilityZoneRebalancing` differs between create and update requests:<br>- For create service requests, when no value is specified for `AvailabilityZoneRebalancing`, Amazon ECS defaults the value to `ENABLED`.<br>- For update service requests, when no value is specified for `AvailabilityZoneRebalancing`, Amazon ECS defaults to the existing service’s `AvailabilityZoneRebalancing` value. If the service never had an `AvailabilityZoneRebalancing` value set, Amazon ECS treats this as `DISABLED`. |
| `loadBalancers` | list<[LoadBalancer](shapes-2.md#loadbalancer)> | no |  | A load balancer object representing the load balancers to use with your service. For more information, see [Service load balancing](https://docs.aws.amazon.com/AmazonECS/latest/developerguide/service-load-balancing.html) in the Amazon Elastic Container Service Developer Guide.<br>If the service uses the `ECS` deployment controller and using either an Application Load Balancer or Network Load Balancer, you must specify one or more target group ARNs to attach to the service. The service-linked role is required for services that use multiple target groups. For more information, see [Using service-linked roles for Amazon ECS](https://docs.aws.amazon.com/AmazonECS/latest/developerguide/using-service-linked-roles.html) in the Amazon Elastic Container Service Developer Guide.<br>If the service uses the `CODE_DEPLOY` deployment controller, the service is required to use either an Application Load Balancer or Network Load Balancer. When creating an CodeDeploy deployment group, you specify two target groups (referred to as a `targetGroupPair`). During a deployment, CodeDeploy determines which task set in your service has the status `PRIMARY`, and it associates one target group with it. Then, it also associates the other target group with the replacement task set. The load balancer can also have up to two listeners: a required listener for production traffic and an optional listener that you can use to perform validation tests with Lambda functions before routing production traffic to it.<br>If you use the `CODE_DEPLOY` deployment controller, these values can be changed when updating the service.<br>For Application Load Balancers and Network Load Balancers, this object must contain the load balancer target group ARN, the container name, and the container port to access from the load balancer. The container name must be as it appears in a container definition. The load balancer name parameter must be omitted. When a task from this service is placed on a container instance, the container instance and port combination is registered as a target in the target group that's specified here.<br>For Classic Load Balancers, this object must contain the load balancer name, the container name , and the container port to access from the load balancer. The container name must be as it appears in a container definition. The target group ARN parameter must be omitted. When a task from this service is placed on a container instance, the container instance is registered with the load balancer that's specified here.<br>Services with tasks that use the `awsvpc` network mode (for example, those with the Fargate launch type) only support Application Load Balancers and Network Load Balancers. Classic Load Balancers aren't supported. Also, when you create any target groups for these services, you must choose `ip` as the target type, not `instance`. This is because tasks that use the `awsvpc` network mode are associated with an elastic network interface, not an Amazon EC2 instance. |
| `serviceRegistries` | list<[ServiceRegistry](shapes-3.md#serviceregistry)> | no |  | The details of the service discovery registry to associate with this service. For more information, see [Service discovery](https://docs.aws.amazon.com/AmazonECS/latest/developerguide/service-discovery.html).<br>Note:<br>Each service may be associated with one service registry. Multiple service registries for each service isn't supported. |
| `desiredCount` | integer | no |  | The number of instantiations of the specified task definition to place and keep running in your service.<br>This is required if `schedulingStrategy` is `REPLICA` or isn't specified. If `schedulingStrategy` is `DAEMON` then this isn't required. |
| `clientToken` | string | no |  | An identifier that you provide to ensure the idempotency of the request. It must be unique and is case sensitive. Up to 36 ASCII characters in the range of 33-126 (inclusive) are allowed. |
| `launchType` | [LaunchType](shapes-2.md#launchtype) | no |  | The infrastructure that you run your service on. For more information, see [Amazon ECS launch types](https://docs.aws.amazon.com/AmazonECS/latest/developerguide/launch_types.html) in the Amazon Elastic Container Service Developer Guide.<br>Note:<br>If you want to use Amazon ECS Managed Instances, you must use the `capacityProviderStrategy` request parameter and omit the `launchType` request parameter.<br>The `FARGATE` launch type runs your tasks on Fargate On-Demand infrastructure.<br>Note:<br>Fargate Spot infrastructure is available for use but a capacity provider strategy must be used. For more information, see [Fargate capacity providers](https://docs.aws.amazon.com/AmazonECS/latest/developerguide/fargate-capacity-providers.html) in the Amazon ECS Developer Guide.<br>The `EC2` launch type runs your tasks on Amazon EC2 instances registered to your cluster.<br>The `EXTERNAL` launch type runs your tasks on your on-premises server or virtual machine (VM) capacity registered to your cluster.<br>A service can use either a launch type or a capacity provider strategy. If a `launchType` is specified, the `capacityProviderStrategy` parameter must be omitted. |
| `capacityProviderStrategy` | list<[CapacityProviderStrategyItem](shapes-1.md#capacityproviderstrategyitem)> | no |  | The capacity provider strategy to use for the service.<br>Note:<br>If you want to use Amazon ECS Managed Instances, you must use the `capacityProviderStrategy` request parameter and omit the `launchType` request parameter.<br>If a `capacityProviderStrategy` is specified, the `launchType` parameter must be omitted. If no `capacityProviderStrategy` or `launchType` is specified, the `defaultCapacityProviderStrategy` for the cluster is used.<br>A capacity provider strategy can contain a maximum of 20 capacity providers. |
| `platformVersion` | string | no |  | The platform version that your tasks in the service are running on. A platform version is specified only for tasks using the Fargate launch type. If one isn't specified, the `LATEST` platform version is used. For more information, see [Fargate platform versions](https://docs.aws.amazon.com/AmazonECS/latest/developerguide/platform_versions.html) in the Amazon Elastic Container Service Developer Guide. |
| `role` | string | no |  | The name or full Amazon Resource Name (ARN) of the IAM role that allows Amazon ECS to make calls to your load balancer on your behalf. This parameter is only permitted if you are using a load balancer with your service and your task definition doesn't use the `awsvpc` network mode. If you specify the `role` parameter, you must also specify a load balancer object with the `loadBalancers` parameter.<br>Important:<br>If your account has already created the Amazon ECS service-linked role, that role is used for your service unless you specify a role here. The service-linked role is required if your task definition uses the `awsvpc` network mode or if the service is configured to use service discovery, an external deployment controller, multiple target groups, or Elastic Inference accelerators in which case you don't specify a role here. For more information, see [Using service-linked roles for Amazon ECS](https://docs.aws.amazon.com/AmazonECS/latest/developerguide/using-service-linked-roles.html) in the Amazon Elastic Container Service Developer Guide.<br>If your specified role has a path other than `/`, then you must either specify the full role ARN (this is recommended) or prefix the role name with the path. For example, if a role with the name `bar` has a path of `/foo/` then you would specify `/foo/bar` as the role name. For more information, see [Friendly names and paths](https://docs.aws.amazon.com/IAM/latest/UserGuide/reference_identifiers.html#identifiers-friendly-names) in the IAM User Guide. |
| `deploymentConfiguration` | [DeploymentConfiguration](shapes-3.md#deploymentconfiguration) | no |  | Optional deployment parameters that control how many tasks run during the deployment and the ordering of stopping and starting tasks. |
| `placementConstraints` | list<[PlacementConstraint](shapes-2.md#placementconstraint)> | no |  | An array of placement constraint objects to use for tasks in your service. You can specify a maximum of 10 constraints for each task. This limit includes constraints in the task definition and those specified at runtime. |
| `placementStrategy` | list<[PlacementStrategy](shapes-2.md#placementstrategy)> | no |  | The placement strategy objects to use for tasks in your service. You can specify a maximum of 5 strategy rules for each service. |
| `networkConfiguration` | [NetworkConfiguration](shapes-2.md#networkconfiguration) | no |  | The network configuration for the service. This parameter is required for task definitions that use the `awsvpc` network mode to receive their own elastic network interface, and it isn't supported for other network modes. For more information, see [Task networking](https://docs.aws.amazon.com/AmazonECS/latest/developerguide/task-networking.html) in the Amazon Elastic Container Service Developer Guide. |
| `healthCheckGracePeriodSeconds` | integer | no |  | The period of time, in seconds, that the Amazon ECS service scheduler ignores unhealthy Elastic Load Balancing, VPC Lattice, and container health checks after a task has first started. If you do not specify a health check grace period value, the default value of 0 is used. If you do not use any of the health checks, then `healthCheckGracePeriodSeconds` is unused.<br>If your service has more running tasks than desired, unhealthy tasks in the grace period might be stopped to reach the desired count. |
| `schedulingStrategy` | [SchedulingStrategy](shapes-2.md#schedulingstrategy) | no |  | The scheduling strategy to use for the service. For more information, see [Services](https://docs.aws.amazon.com/AmazonECS/latest/developerguide/ecs_services.html).<br>There are two service scheduler strategies available:<br>- `REPLICA`-The replica scheduling strategy places and maintains the desired number of tasks across your cluster. By default, the service scheduler spreads tasks across Availability Zones. You can use task placement strategies and constraints to customize task placement decisions. This scheduler strategy is required if the service uses the `CODE_DEPLOY` or `EXTERNAL` deployment controller types.<br>- `DAEMON`-The daemon scheduling strategy deploys exactly one task on each active container instance that meets all of the task placement constraints that you specify in your cluster. The service scheduler also evaluates the task placement constraints for running tasks and will stop tasks that don't meet the placement constraints. When you're using this strategy, you don't need to specify a desired number of tasks, a task placement strategy, or use Service Auto Scaling policies.<br>Note:<br>Tasks using the Fargate launch type or the `CODE_DEPLOY` or `EXTERNAL` deployment controller types don't support the `DAEMON` scheduling strategy. |
| `deploymentController` | [DeploymentController](shapes-1.md#deploymentcontroller) | no |  | The deployment controller to use for the service. If no deployment controller is specified, the default value of `ECS` is used. |
| `tags` | list<[Tag](shapes-3.md#tag)> | no | length 0..50 | The metadata that you apply to the service to help you categorize and organize them. Each tag consists of a key and an optional value, both of which you define. When a service is deleted, the tags are deleted as well.<br>The following basic restrictions apply to tags:<br>- Maximum number of tags per resource - 50<br>- For each resource, each tag key must be unique, and each tag key can have only one value.<br>- Maximum key length - 128 Unicode characters in UTF-8<br>- Maximum value length - 256 Unicode characters in UTF-8<br>- If your tagging schema is used across multiple services and resources, remember that other services may have restrictions on allowed characters. Generally allowed characters are: letters, numbers, and spaces representable in UTF-8, and the following characters: + - = . \_ : / @.<br>- Tag keys and values are case-sensitive.<br>- Do not use `aws:`, `AWS:`, or any upper or lowercase combination of such as a prefix for either keys or values as it is reserved for Amazon Web Services use. You cannot edit or delete tag keys or values with this prefix. Tags with this prefix do not count against your tags per resource limit. |
| `enableECSManagedTags` | boolean | no | model default `false` | Specifies whether to turn on Amazon ECS managed tags for the tasks within the service. For more information, see [Tagging your Amazon ECS resources](https://docs.aws.amazon.com/AmazonECS/latest/developerguide/ecs-using-tags.html) in the Amazon Elastic Container Service Developer Guide.<br>When you use Amazon ECS managed tags, you must set the `propagateTags` request parameter. |
| `propagateTags` | [PropagateTags](shapes-2.md#propagatetags) | no |  | Specifies whether to propagate the tags from the task definition to the task. If no value is specified, the tags aren't propagated. Tags can only be propagated to the task during task creation. To add tags to a task after task creation, use the [TagResource](https://docs.aws.amazon.com/AmazonECS/latest/APIReference/API_TagResource.html) API action.<br>You must set this to a value other than `NONE` when you use Cost Explorer. For more information, see [Amazon ECS usage reports](https://docs.aws.amazon.com/AmazonECS/latest/developerguide/usage-reports.html) in the Amazon Elastic Container Service Developer Guide.<br>The default is `NONE`. |
| `enableExecuteCommand` | boolean | no | model default `false` | Determines whether the execute command functionality is turned on for the service. If `true`, this enables execute command functionality on all containers in the service tasks. |
| `serviceConnectConfiguration` | [ServiceConnectConfiguration](shapes-3.md#serviceconnectconfiguration) | no |  | The configuration for this service to discover and connect to services, and be discovered by, and connected from, other services within a namespace.<br>Tasks that run in a namespace can use short names to connect to services in the namespace. Tasks can connect to services across all of the clusters in the namespace. Tasks connect through a managed proxy container that collects logs and metrics for increased visibility. Only the tasks that Amazon ECS services create are supported with Service Connect. For more information, see [Service Connect](https://docs.aws.amazon.com/AmazonECS/latest/developerguide/service-connect.html) in the Amazon Elastic Container Service Developer Guide. |
| `volumeConfigurations` | list<[ServiceVolumeConfiguration](shapes-3.md#servicevolumeconfiguration)> | no |  | The configuration for a volume specified in the task definition as a volume that is configured at launch time. Currently, the only supported volume type is an Amazon EBS volume. |
| `vpcLatticeConfigurations` | list<[VpcLatticeConfiguration](shapes-4.md#vpclatticeconfiguration)> | no |  | The VPC Lattice configuration for the service being created. |
| `gatewayConnectors` | list<[GatewayConnector](shapes-2.md#gatewayconnector)> | no | length ..1 | The gateway connectors that attach the service to a gateway ingress path. You can specify at most one gateway connector. |
| `monitoring` | [MonitoringConfiguration](shapes-2.md#monitoringconfiguration) | no |  | The optional monitoring configuration for the service, which defines the resolution for the service-level `CPUUtilization` and `MemoryUtilization` Amazon CloudWatch metrics. When not specified, Amazon ECS uses the default resolution of `60` seconds. |

Response (`CreateServiceResponse`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `service` | [Service](shapes-4.md#service) |  | The full description of your service following the create call.<br>A service will return either a `capacityProviderStrategy` or `launchType` parameter, but not both, depending where one was specified when it was created.<br>If a service is using the `ECS` deployment controller, the `deploymentController` and `taskSets` parameters will not be returned.<br>if the service uses the `CODE_DEPLOY` deployment controller, the `deploymentController`, `taskSets` and `deployments` parameters will be returned, however the `deployments` parameter will be an empty list.<br>The response includes a `lifecycleHookDetails` field, which is an empty array when the service is created or updated. The values are populated when a lifecycle hook executes and are available as part of the service deployment details ([DescribeServiceDeployments](https://docs.aws.amazon.com/AmazonECS/latest/APIReference/API_DescribeServiceDeployments.html)). |

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`ClientException`](shapes-1.md#clientexception), [`ClusterNotFoundException`](shapes-1.md#clusternotfoundexception), [`InvalidParameterException`](shapes-2.md#invalidparameterexception), [`NamespaceNotFoundException`](shapes-2.md#namespacenotfoundexception), [`PlatformTaskDefinitionIncompatibilityException`](shapes-2.md#platformtaskdefinitionincompatibilityexception), [`PlatformUnknownException`](shapes-2.md#platformunknownexception), [`ServerException`](shapes-3.md#serverexception), [`UnsupportedFeatureException`](shapes-3.md#unsupportedfeatureexception)

Example from the model (`smithy.api#examples` of `CreateService`, lines 5178-5227 of the model file, verbatim): To create a new service

```json
          {
            "title": "To create a new service",
            "documentation": "This example creates a service in your default region called ``ecs-simple-service``. The service uses the ``hello_world`` task definition and it maintains 10 copies of that task.",
            "input": {
              "serviceName": "ecs-simple-service",
              "taskDefinition": "hello_world",
              "desiredCount": 10
            },
            "output": {
              "service": {
                "clusterArn": "arn:aws:ecs:us-east-1:012345678910:cluster/default",
                "createdAt": "2016-08-29T16:13:47.298Z",
                "deploymentConfiguration": {
                  "maximumPercent": 200,
                  "minimumHealthyPercent": 100
                },
                "deployments": [
                  {
                    "createdAt": "2016-08-29T16:13:47.298Z",
                    "desiredCount": 10,
                    "id": "ecs-svc/9223370564342348388",
                    "pendingCount": 0,
                    "runningCount": 0,
                    "status": "PRIMARY",
                    "taskDefinition": "arn:aws:ecs:us-east-1:012345678910:task-definition/hello_world:6",
                    "updatedAt": "2016-08-29T16:13:47.298Z"
                  },
                  {
                    "createdAt": "2016-08-29T15:52:44.481Z",
                    "desiredCount": 0,
                    "id": "ecs-svc/9223370564343611322",
                    "pendingCount": 0,
                    "runningCount": 0,
                    "status": "ACTIVE",
                    "taskDefinition": "arn:aws:ecs:us-east-1:012345678910:task-definition/hello_world:6",
                    "updatedAt": "2016-08-29T16:11:38.941Z"
                  }
                ],
                "desiredCount": 10,
                "events": [],
                "loadBalancers": [],
                "pendingCount": 0,
                "runningCount": 0,
                "serviceArn": "arn:aws:ecs:us-east-1:012345678910:service/default/ecs-simple-service",
                "serviceName": "ecs-simple-service",
                "status": "ACTIVE",
                "taskDefinition": "arn:aws:ecs:us-east-1:012345678910:task-definition/default/hello_world:6"
              }
            }
          },
```

Example from the model (`smithy.api#examples` of `CreateService`, lines 5228-5282 of the model file, verbatim): To create a new service behind a load balancer

```json
          {
            "title": "To create a new service behind a load balancer",
            "documentation": "This example creates a service in your default region called ``ecs-simple-service-elb``. The service uses the ``ecs-demo`` task definition and it maintains 10 copies of that task. You must reference an existing load balancer in the same region by its name.",
            "input": {
              "loadBalancers": [
                {
                  "containerName": "simple-app",
                  "containerPort": 80,
                  "loadBalancerName": "EC2Contai-EcsElast-15DCDAURT3ZO2"
                }
              ],
              "serviceName": "ecs-simple-service-elb",
              "role": "ecsServiceRole",
              "taskDefinition": "console-sample-app-static",
              "desiredCount": 10
            },
            "output": {
              "service": {
                "clusterArn": "arn:aws:ecs:us-east-1:012345678910:cluster/default",
                "createdAt": "2016-08-29T16:02:54.884Z",
                "deploymentConfiguration": {
                  "maximumPercent": 200,
                  "minimumHealthyPercent": 100
                },
                "deployments": [
                  {
                    "createdAt": "2016-08-29T16:02:54.884Z",
                    "desiredCount": 10,
                    "id": "ecs-svc/9223370564343000923",
                    "pendingCount": 0,
                    "runningCount": 0,
                    "status": "PRIMARY",
                    "taskDefinition": "arn:aws:ecs:us-east-1:012345678910:task-definition/console-sample-app-static:6",
                    "updatedAt": "2016-08-29T16:02:54.884Z"
                  }
                ],
                "desiredCount": 10,
                "events": [],
                "loadBalancers": [
                  {
                    "containerName": "simple-app",
                    "containerPort": 80,
                    "loadBalancerName": "EC2Contai-EcsElast-15DCDAURT3ZO2"
                  }
                ],
                "pendingCount": 0,
                "roleArn": "arn:aws:iam::012345678910:role/ecsServiceRole",
                "runningCount": 0,
                "serviceArn": "arn:aws:ecs:us-east-1:012345678910:service/default/ecs-simple-service-elb",
                "serviceName": "ecs-simple-service-elb",
                "status": "ACTIVE",
                "taskDefinition": "arn:aws:ecs:us-east-1:012345678910:task-definition/default/console-sample-app-static:6"
              }
            }
          },
```

Example from the model (`smithy.api#examples` of `CreateService`, lines 5283-5350 of the model file, verbatim): To create a service with a pause lifecycle hook

```json
          {
            "title": "To create a service with a pause lifecycle hook",
            "documentation": "This example creates a service with a blue/green deployment strategy that includes a pause lifecycle hook at the POST_PRODUCTION_TRAFFIC_SHIFT stage. The deployment will pause at that stage until you explicitly continue or roll back using the ContinueServiceDeployment API, or until the 60-minute timeout expires and triggers a rollback.",
            "input": {
              "serviceName": "ecs-service-with-pause-hook",
              "taskDefinition": "ecs-demo",
              "desiredCount": 2,
              "deploymentConfiguration": {
                "strategy": "BLUE_GREEN",
                "lifecycleHooks": [
                  {
                    "targetType": "PAUSE",
                    "lifecycleStages": [
                      "POST_PRODUCTION_TRAFFIC_SHIFT"
                    ],
                    "timeoutConfiguration": {
                      "timeoutInMinutes": 60,
                      "action": "ROLLBACK"
                    }
                  }
                ]
              }
            },
            "output": {
              "service": {
                "clusterArn": "arn:aws:ecs:us-east-1:012345678910:cluster/default",
                "createdAt": "2026-05-06T16:00:00.000Z",
                "deploymentConfiguration": {
                  "maximumPercent": 200,
                  "minimumHealthyPercent": 100,
                  "strategy": "BLUE_GREEN",
                  "lifecycleHooks": [
                    {
                      "targetType": "PAUSE",
                      "lifecycleStages": [
                        "POST_PRODUCTION_TRAFFIC_SHIFT"
                      ],
                      "timeoutConfiguration": {
                        "timeoutInMinutes": 60,
                        "action": "ROLLBACK"
                      }
                    }
                  ]
                },
                "deployments": [
                  {
                    "createdAt": "2026-05-06T16:00:00.000Z",
                    "desiredCount": 2,
                    "id": "ecs-svc/9223370564342348388",
                    "pendingCount": 0,
                    "runningCount": 0,
                    "status": "PRIMARY",
                    "taskDefinition": "arn:aws:ecs:us-east-1:012345678910:task-definition/ecs-demo:1",
                    "updatedAt": "2026-05-06T16:00:00.000Z"
                  }
                ],
                "desiredCount": 2,
                "events": [],
                "loadBalancers": [],
                "pendingCount": 0,
                "runningCount": 0,
                "serviceArn": "arn:aws:ecs:us-east-1:012345678910:service/default/ecs-service-with-pause-hook",
                "serviceName": "ecs-service-with-pause-hook",
                "status": "ACTIVE",
                "taskDefinition": "arn:aws:ecs:us-east-1:012345678910:task-definition/ecs-demo:1"
              }
            }
          },
```

Example from the model (`smithy.api#examples` of `CreateService`, lines 5351-5386 of the model file, verbatim): To create a service with a monitoring configuration

```json
          {
            "title": "To create a service with a monitoring configuration",
            "documentation": "This example creates a service with a monitoring configuration that sets 20-second resolution for CPUUtilization and MemoryUtilization CloudWatch metrics. The monitoring configuration is not returned in the CreateService response. Use DescribeServiceRevisions to view the monitoring configuration.",
            "input": {
              "serviceName": "ecs-monitored-service",
              "taskDefinition": "my-app:1",
              "desiredCount": 2,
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
            "output": {
              "service": {
                "clusterArn": "arn:aws:ecs:us-east-1:012345678910:cluster/default",
                "serviceName": "ecs-monitored-service",
                "serviceArn": "arn:aws:ecs:us-east-1:012345678910:service/default/ecs-monitored-service",
                "status": "ACTIVE",
                "desiredCount": 2,
                "runningCount": 0,
                "pendingCount": 0,
                "taskDefinition": "arn:aws:ecs:us-east-1:012345678910:task-definition/my-app:1",
                "deploymentConfiguration": {
                  "maximumPercent": 200,
                  "minimumHealthyPercent": 100
                }
              }
            }
          }
```

### `CreateTaskSet`

- Create a task set in the specified cluster and service. This is used when a service uses the `EXTERNAL` deployment controller type. For more information, see [Amazon ECS deployment types](https://docs.aws.amazon.com/AmazonECS/latest/developerguide/deployment-types.html) in the Amazon Elastic Container Service Developer Guide.<br>Note:<br>On March 21, 2024, a change was made to resolve the task definition revision before authorization. When a task definition revision is not specified, authorization will occur using the latest revision of a task definition.<br>For information about the maximum number of task sets and other quotas, see [Amazon ECS service quotas](https://docs.aws.amazon.com/AmazonECS/latest/developerguide/service-quotas.html) in the Amazon Elastic Container Service Developer Guide.
- HTTP: `POST /` with `X-Amz-Target: AmazonEC2ContainerServiceV20141113.CreateTaskSet`
- CLI: `aws ecs create-task-set`
- boto3: `create_task_set` (client `ecs`)
- IAM actions: `ecs:CreateTaskSet`, `ecs:TagResource`, `iam:PassRole`

Request (`CreateTaskSetRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `service` | string | yes |  | The short name or full Amazon Resource Name (ARN) of the service to create the task set in. |
| `cluster` | string | yes |  | The short name or full Amazon Resource Name (ARN) of the cluster that hosts the service to create the task set in. |
| `externalId` | string | no |  | An optional non-unique tag that identifies this task set in external systems. If the task set is associated with a service discovery registry, the tasks in this task set will have the `ECS_TASK_SET_EXTERNAL_ID` Cloud Map attribute set to the provided value. |
| `taskDefinition` | string | yes |  | The task definition for the tasks in the task set to use. If a revision isn't specified, the latest `ACTIVE` revision is used. |
| `networkConfiguration` | [NetworkConfiguration](shapes-2.md#networkconfiguration) | no |  | An object representing the network configuration for a task set. |
| `loadBalancers` | list<[LoadBalancer](shapes-2.md#loadbalancer)> | no |  | A load balancer object representing the load balancer to use with the task set. The supported load balancer types are either an Application Load Balancer or a Network Load Balancer. |
| `serviceRegistries` | list<[ServiceRegistry](shapes-3.md#serviceregistry)> | no |  | The details of the service discovery registries to assign to this task set. For more information, see [Service discovery](https://docs.aws.amazon.com/AmazonECS/latest/developerguide/service-discovery.html). |
| `launchType` | [LaunchType](shapes-2.md#launchtype) | no |  | The launch type that new tasks in the task set uses. For more information, see [Amazon ECS launch types](https://docs.aws.amazon.com/AmazonECS/latest/developerguide/launch_types.html) in the Amazon Elastic Container Service Developer Guide.<br>If a `launchType` is specified, the `capacityProviderStrategy` parameter must be omitted. |
| `capacityProviderStrategy` | list<[CapacityProviderStrategyItem](shapes-1.md#capacityproviderstrategyitem)> | no |  | The capacity provider strategy to use for the task set.<br>A capacity provider strategy consists of one or more capacity providers along with the `base` and `weight` to assign to them. A capacity provider must be associated with the cluster to be used in a capacity provider strategy. The [PutClusterCapacityProviders](https://docs.aws.amazon.com/AmazonECS/latest/APIReference/API_PutClusterCapacityProviders.html) API is used to associate a capacity provider with a cluster. Only capacity providers with an `ACTIVE` or `UPDATING` status can be used.<br>If a `capacityProviderStrategy` is specified, the `launchType` parameter must be omitted. If no `capacityProviderStrategy` or `launchType` is specified, the `defaultCapacityProviderStrategy` for the cluster is used.<br>If specifying a capacity provider that uses an Auto Scaling group, the capacity provider must already be created. New capacity providers can be created with the [CreateCapacityProvider](https://docs.aws.amazon.com/AmazonECS/latest/APIReference/API_CreateCapacityProvider.html) API operation.<br>To use a Fargate capacity provider, specify either the `FARGATE` or `FARGATE_SPOT` capacity providers. The Fargate capacity providers are available to all accounts and only need to be associated with a cluster to be used.<br>The [PutClusterCapacityProviders](https://docs.aws.amazon.com/AmazonECS/latest/APIReference/API_PutClusterCapacityProviders.html) API operation is used to update the list of available capacity providers for a cluster after the cluster is created. |
| `platformVersion` | string | no |  | The platform version that the tasks in the task set uses. A platform version is specified only for tasks using the Fargate launch type. If one isn't specified, the `LATEST` platform version is used. |
| `scale` | [Scale](shapes-2.md#scale) | no |  | A floating-point percentage of the desired number of tasks to place and keep running in the task set. |
| `clientToken` | string | no |  | An identifier that you provide to ensure the idempotency of the request. It must be unique and is case sensitive. Up to 36 ASCII characters in the range of 33-126 (inclusive) are allowed. |
| `tags` | list<[Tag](shapes-3.md#tag)> | no | length 0..50 | The metadata that you apply to the task set to help you categorize and organize them. Each tag consists of a key and an optional value. You define both. When a service is deleted, the tags are deleted.<br>The following basic restrictions apply to tags:<br>- Maximum number of tags per resource - 50<br>- For each resource, each tag key must be unique, and each tag key can have only one value.<br>- Maximum key length - 128 Unicode characters in UTF-8<br>- Maximum value length - 256 Unicode characters in UTF-8<br>- If your tagging schema is used across multiple services and resources, remember that other services may have restrictions on allowed characters. Generally allowed characters are: letters, numbers, and spaces representable in UTF-8, and the following characters: + - = . \_ : / @.<br>- Tag keys and values are case-sensitive.<br>- Do not use `aws:`, `AWS:`, or any upper or lowercase combination of such as a prefix for either keys or values as it is reserved for Amazon Web Services use. You cannot edit or delete tag keys or values with this prefix. Tags with this prefix do not count against your tags per resource limit. |

Response (`CreateTaskSetResponse`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `taskSet` | [TaskSet](shapes-3.md#taskset) |  | Information about a set of Amazon ECS tasks in either an CodeDeploy or an `EXTERNAL` deployment. A task set includes details such as the desired number of tasks, how many tasks are running, and whether the task set serves production traffic. |

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`ClientException`](shapes-1.md#clientexception), [`ClusterNotFoundException`](shapes-1.md#clusternotfoundexception), [`InvalidParameterException`](shapes-2.md#invalidparameterexception), [`LimitExceededException`](shapes-2.md#limitexceededexception), [`NamespaceNotFoundException`](shapes-2.md#namespacenotfoundexception), [`PlatformTaskDefinitionIncompatibilityException`](shapes-2.md#platformtaskdefinitionincompatibilityexception), [`PlatformUnknownException`](shapes-2.md#platformunknownexception), [`ServerException`](shapes-3.md#serverexception), [`ServiceNotActiveException`](shapes-3.md#servicenotactiveexception), [`ServiceNotFoundException`](shapes-3.md#servicenotfoundexception), [`UnsupportedFeatureException`](shapes-3.md#unsupportedfeatureexception)

Example from the model (`smithy.api#examples` of `CreateTaskSet`, lines 5655-5706 of the model file, verbatim): To create a task set

```json
          {
            "title": "To create a task set",
            "documentation": "This example creates a task set in a service that uses the EXTERNAL deployment controller.",
            "input": {
              "service": "MyService",
              "cluster": "MyCluster",
              "taskDefinition": "MyTaskDefinition:2",
              "networkConfiguration": {
                "awsvpcConfiguration": {
                  "subnets": [
                    "subnet-12344321"
                  ],
                  "securityGroups": [
                    "sg-12344321"
                  ]
                }
              }
            },
            "output": {
              "taskSet": {
                "id": "ecs-svc/1234567890123456789",
                "taskSetArn": "arn:aws:ecs:us-west-2:123456789012:task-set/MyCluster/MyService/ecs-svc/1234567890123456789",
                "status": "ACTIVE",
                "taskDefinition": "arn:aws:ecs:us-west-2:123456789012:task-definition/MyTaskDefinition:2",
                "computedDesiredCount": 0,
                "pendingCount": 0,
                "runningCount": 0,
                "createdAt": 1557128360.711,
                "updatedAt": 1557128360.711,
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
                  "value": 0,
                  "unit": "PERCENT"
                },
                "stabilityStatus": "STABILIZING",
                "stabilityStatusAt": 1557128360.711
              }
            }
          }
```

### `DeleteAccountSetting`

- Disables an account setting for a specified user, role, or the root user for an account.
- HTTP: `POST /` with `X-Amz-Target: AmazonEC2ContainerServiceV20141113.DeleteAccountSetting`
- CLI: `aws ecs delete-account-setting`
- boto3: `delete_account_setting` (client `ecs`)
- IAM actions: `ecs:DeleteAccountSetting`

Request (`DeleteAccountSettingRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `name` | [SettingName](shapes-3.md#settingname) | yes |  | The resource name to disable the account setting for. If `serviceLongArnFormat` is specified, the ARN for your Amazon ECS services is affected. If `taskLongArnFormat` is specified, the ARN and resource ID for your Amazon ECS tasks is affected. If `containerInstanceLongArnFormat` is specified, the ARN and resource ID for your Amazon ECS container instances is affected. If `awsvpcTrunking` is specified, the ENI limit for your Amazon ECS container instances is affected. |
| `principalArn` | string | no |  | The Amazon Resource Name (ARN) of the principal. It can be a user, role, or the root user. If you specify the root user, it disables the account setting for all users, roles, and the root user of the account unless a user or role explicitly overrides these settings. If this field is omitted, the setting is changed only for the authenticated user.<br>In order to use this parameter, you must be the root user, or the principal. |

Response (`DeleteAccountSettingResponse`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `setting` | [Setting](shapes-3.md#setting) |  | The account setting for the specified principal ARN. |

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`ClientException`](shapes-1.md#clientexception), [`InvalidParameterException`](shapes-2.md#invalidparameterexception), [`ServerException`](shapes-3.md#serverexception)

Example from the model (`smithy.api#examples` of `DeleteAccountSetting`, lines 7334-7347 of the model file, verbatim): To delete your account setting

```json
          {
            "title": "To delete your account setting",
            "documentation": "This example deletes the account setting for your user for the specified resource type.",
            "input": {
              "name": "serviceLongArnFormat"
            },
            "output": {
              "setting": {
                "name": "serviceLongArnFormat",
                "value": "enabled",
                "principalArn": "arn:aws:iam::<aws_account_id>:user/principalName"
              }
            }
          },
```

Example from the model (`smithy.api#examples` of `DeleteAccountSetting`, lines 7348-7362 of the model file, verbatim): To delete the account settings for a specific IAM user or IAM role

```json
          {
            "title": "To delete the account settings for a specific IAM user or IAM role",
            "documentation": "This example deletes the account setting for a specific IAM user or IAM role for the specified resource type. Only the root user can view or modify the account settings for another user.",
            "input": {
              "name": "containerInstanceLongArnFormat",
              "principalArn": "arn:aws:iam::<aws_account_id>:user/principalName"
            },
            "output": {
              "setting": {
                "name": "containerInstanceLongArnFormat",
                "value": "enabled",
                "principalArn": "arn:aws:iam::<aws_account_id>:user/principalName"
              }
            }
          }
```

### `DeleteAttributes`

- Deletes one or more custom attributes from an Amazon ECS resource.
- HTTP: `POST /` with `X-Amz-Target: AmazonEC2ContainerServiceV20141113.DeleteAttributes`
- CLI: `aws ecs delete-attributes`
- boto3: `delete_attributes` (client `ecs`)
- IAM actions: `ecs:DeleteAttributes`

Request (`DeleteAttributesRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `cluster` | string | no |  | The short name or full Amazon Resource Name (ARN) of the cluster that contains the resource to delete attributes. If you do not specify a cluster, the default cluster is assumed. |
| `attributes` | list<[Attribute](shapes-3.md#attribute)> | yes |  | The attributes to delete from your resource. You can specify up to 10 attributes for each request. For custom attributes, specify the attribute name and target ID, but don't specify the value. If you specify the target ID using the short form, you must also specify the target type. |

Response (`DeleteAttributesResponse`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `attributes` | list<[Attribute](shapes-3.md#attribute)> |  | A list of attribute objects that were successfully deleted from your resource. |

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`ClientException`](shapes-1.md#clientexception), [`ClusterNotFoundException`](shapes-1.md#clusternotfoundexception), [`InvalidParameterException`](shapes-2.md#invalidparameterexception), [`ServerException`](shapes-3.md#serverexception), [`TargetNotFoundException`](shapes-3.md#targetnotfoundexception)

Example from the model (`smithy.api#examples` of `DeleteAttributes`, lines 7445-7465 of the model file, verbatim): To delete a custom attribute from an Amazon ECS instance

```json
          {
            "title": "To delete a custom attribute from an Amazon ECS instance",
            "documentation": "This example deletes an attribute named stack from a container instance. ",
            "input": {
              "attributes": [
                {
                  "name": "stack",
                  "targetId": "aws:ecs:us-west-2:130757420319:container-instance/1c3be8ed-df30-47b4-8f1e-6e68ebd01f34"
                }
              ]
            },
            "output": {
              "attributes": [
                {
                  "name": "stack",
                  "targetId": "aws:ecs:us-west-2:130757420319:container-instance/1c3be8ed-df30-47b4-8f1e-6e68ebd01f34",
                  "value": "production"
                }
              ]
            }
          }
```

### `DeleteCapacityProvider`

- Deletes the specified capacity provider.<br>Note:<br>The `FARGATE` and `FARGATE_SPOT` capacity providers are reserved and can't be deleted. You can disassociate them from a cluster using either [PutClusterCapacityProviders](https://docs.aws.amazon.com/AmazonECS/latest/APIReference/API_PutClusterCapacityProviders.html) or by deleting the cluster.<br>Prior to a capacity provider being deleted, the capacity provider must be removed from the capacity provider strategy from all services. The [UpdateService](https://docs.aws.amazon.com/AmazonECS/latest/APIReference/API_UpdateService.html) API can be used to remove a capacity provider from a service's capacity provider strategy. When updating a service, the `forceNewDeployment` option can be used to ensure that any tasks using the Amazon EC2 instance capacity provided by the capacity provider are transitioned to use the capacity from the remaining capacity providers. Only capacity providers that aren't associated with a cluster can be deleted. To remove a capacity provider from a cluster, you can either use [PutClusterCapacityProviders](https://docs.aws.amazon.com/AmazonECS/latest/APIReference/API_PutClusterCapacityProviders.html) or delete the cluster.
- HTTP: `POST /` with `X-Amz-Target: AmazonEC2ContainerServiceV20141113.DeleteCapacityProvider`
- CLI: `aws ecs delete-capacity-provider`
- boto3: `delete_capacity_provider` (client `ecs`)
- IAM actions: `ecs:DeleteCapacityProvider`, `ecs:PutClusterCapacityProviders`
- Idempotent

Request (`DeleteCapacityProviderRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `capacityProvider` | string | yes |  | The short name or full Amazon Resource Name (ARN) of the capacity provider to delete. |
| `cluster` | string | no |  | The name of the cluster that contains the capacity provider to delete. Managed instances capacity providers are cluster-scoped and can only be deleted from their associated cluster. |

Response (`DeleteCapacityProviderResponse`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `capacityProvider` | [CapacityProvider](shapes-4.md#capacityprovider) |  | The details of the capacity provider. |

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`ClientException`](shapes-1.md#clientexception), [`ClusterNotFoundException`](shapes-1.md#clusternotfoundexception), [`InvalidParameterException`](shapes-2.md#invalidparameterexception), [`ServerException`](shapes-3.md#serverexception), [`UnsupportedFeatureException`](shapes-3.md#unsupportedfeatureexception), [`UpdateInProgressException`](shapes-3.md#updateinprogressexception)

Example from the model (`smithy.api#examples` of `DeleteCapacityProvider`, lines 7553-7578 of the model file, verbatim): To delete a specified capacity provider

```json
          {
            "title": "To delete a specified capacity provider",
            "documentation": "This example deletes a specified capacity provider. ",
            "input": {
              "capacityProvider": "arn:aws:ecs:us-west-2:123456789012:capacity-provider/ExampleCapacityProvider"
            },
            "output": {
              "capacityProvider": {
                "capacityProviderArn": "arn:aws:ecs:us-west-2:123456789012:capacity-provider/ExampleCapacityProvider",
                "name": "ExampleCapacityProvider",
                "status": "ACTIVE",
                "autoScalingGroupProvider": {
                  "autoScalingGroupArn": "arn:aws:autoscaling:us-west-2:123456789012:autoScalingGroup:a1b2c3d4-5678-90ab-cdef-EXAMPLE11111:autoScalingGroupName/MyAutoScalingGroup",
                  "managedScaling": {
                    "status": "ENABLED",
                    "targetCapacity": 100,
                    "minimumScalingStepSize": 1,
                    "maximumScalingStepSize": 10000
                  },
                  "managedTerminationProtection": "DISABLED"
                },
                "updateStatus": "DELETE_IN_PROGRESS",
                "tags": []
              }
            }
          }
```

### `DeleteCluster`

- Deletes the specified cluster. The cluster transitions to the `INACTIVE` state. Clusters with an `INACTIVE` status might remain discoverable in your account for a period of time. However, this behavior is subject to change in the future. We don't recommend that you rely on `INACTIVE` clusters persisting.<br>You must deregister all container instances from this cluster before you may delete it. You can list the container instances in a cluster with [ListContainerInstances](https://docs.aws.amazon.com/AmazonECS/latest/APIReference/API_ListContainerInstances.html) and deregister them with [DeregisterContainerInstance](https://docs.aws.amazon.com/AmazonECS/latest/APIReference/API_DeregisterContainerInstance.html).
- HTTP: `POST /` with `X-Amz-Target: AmazonEC2ContainerServiceV20141113.DeleteCluster`
- CLI: `aws ecs delete-cluster`
- boto3: `delete_cluster` (client `ecs`)
- IAM actions: `ecs:DeleteCluster`
- Idempotent

Request (`DeleteClusterRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `cluster` | string | yes |  | The short name or full Amazon Resource Name (ARN) of the cluster to delete. |

Response (`DeleteClusterResponse`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `cluster` | [Cluster](shapes-3.md#cluster) |  | The full description of the deleted cluster. |

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`ClientException`](shapes-1.md#clientexception), [`ClusterContainsCapacityProviderException`](shapes-1.md#clustercontainscapacityproviderexception), [`ClusterContainsContainerInstancesException`](shapes-1.md#clustercontainscontainerinstancesexception), [`ClusterContainsServicesException`](shapes-1.md#clustercontainsservicesexception), [`ClusterContainsTasksException`](shapes-1.md#clustercontainstasksexception), [`ClusterNotFoundException`](shapes-1.md#clusternotfoundexception), [`InvalidParameterException`](shapes-2.md#invalidparameterexception), [`ServerException`](shapes-3.md#serverexception), [`UpdateInProgressException`](shapes-3.md#updateinprogressexception)

Example from the model (`smithy.api#examples` of `DeleteCluster`, lines 7676-7693 of the model file, verbatim): To delete an empty cluster

```json
          {
            "title": "To delete an empty cluster",
            "documentation": "This example deletes an empty cluster in your default region.",
            "input": {
              "cluster": "my_cluster"
            },
            "output": {
              "cluster": {
                "activeServicesCount": 0,
                "clusterArn": "arn:aws:ecs:us-east-1:012345678910:cluster/my_cluster",
                "clusterName": "my_cluster",
                "pendingTasksCount": 0,
                "registeredContainerInstancesCount": 0,
                "runningTasksCount": 0,
                "status": "INACTIVE"
              }
            }
          }
```

### `DeleteDaemon`

- Deletes the specified daemon. The daemon must be in an `ACTIVE` state to be deleted. Deleting a daemon stops all running daemon tasks on the associated container instances. Amazon ECS drains existing container instances and provisions new instances without the deleted daemon. Amazon ECS automatically launches replacement tasks for your Amazon ECS services.<br>Note:<br>ECS Managed Daemons is only supported for Amazon ECS Managed Instances Capacity Providers.
- HTTP: `POST /` with `X-Amz-Target: AmazonEC2ContainerServiceV20141113.DeleteDaemon`
- CLI: `aws ecs delete-daemon`
- boto3: `delete_daemon` (client `ecs`)
- IAM actions: `ecs:DeleteDaemon`
- Idempotent

Request (`DeleteDaemonRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `daemonArn` | string | yes |  | The Amazon Resource Name (ARN) of the daemon to delete. |

Response (`DeleteDaemonResponse`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `daemonArn` | string |  | The Amazon Resource Name (ARN) of the daemon. |
| `status` | [DaemonStatus](shapes-1.md#daemonstatus) |  | The status of the daemon. After you call `DeleteDaemon`, the status changes to `DELETE_IN_PROGRESS`. |
| `createdAt` | timestamp |  | The Unix timestamp for the time when the daemon was created. |
| `updatedAt` | timestamp |  | The Unix timestamp for the time when the daemon was last updated. |
| `deploymentArn` | string |  | The Amazon Resource Name (ARN) of the daemon deployment that was triggered by the delete operation. This deployment drains existing daemon tasks from the container instances. |

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`ClientException`](shapes-1.md#clientexception), [`ClusterNotFoundException`](shapes-1.md#clusternotfoundexception), [`DaemonNotActiveException`](shapes-1.md#daemonnotactiveexception), [`DaemonNotFoundException`](shapes-1.md#daemonnotfoundexception), [`InvalidParameterException`](shapes-2.md#invalidparameterexception), [`ServerException`](shapes-3.md#serverexception), [`UnsupportedFeatureException`](shapes-3.md#unsupportedfeatureexception)

Example from the model (`smithy.api#examples` of `DeleteDaemon`, lines 7781-7794 of the model file, verbatim): To delete a daemon

```json
          {
            "title": "To delete a daemon",
            "documentation": "This example deletes the my-monitoring-daemon daemon.",
            "input": {
              "daemonArn": "arn:aws:ecs:us-east-1:123456789012:daemon/my-cluster/my-monitoring-daemon"
            },
            "output": {
              "daemonArn": "arn:aws:ecs:us-east-1:123456789012:daemon/my-cluster/my-monitoring-daemon",
              "status": "DELETE_IN_PROGRESS",
              "createdAt": "2025-03-15T12:00:00.000Z",
              "updatedAt": "2025-03-25T09:00:00.000Z",
              "deploymentArn": "arn:aws:ecs:us-east-1:123456789012:daemon-deployment/my-cluster/my-monitoring-daemon/mN3oP4qR5sT6uV7w"
            }
          }
```

### `DeleteDaemonTaskDefinition`

- Deletes the specified daemon task definition. After a daemon task definition is deleted, no new daemons can be created using this definition. Existing daemons that reference the deleted daemon task definition continue to run.<br>A daemon task definition must be in an `ACTIVE` state to be deleted.
- HTTP: `POST /` with `X-Amz-Target: AmazonEC2ContainerServiceV20141113.DeleteDaemonTaskDefinition`
- CLI: `aws ecs delete-daemon-task-definition`
- boto3: `delete_daemon_task_definition` (client `ecs`)
- IAM actions: `ecs:DeleteDaemonTaskDefinition`

Request (`DeleteDaemonTaskDefinitionRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `daemonTaskDefinition` | string | yes |  | The `family` and `revision` (`family:revision`) or full Amazon Resource Name (ARN) of the daemon task definition to delete. |

Response (`DeleteDaemonTaskDefinitionResponse`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `daemonTaskDefinitionArn` | string |  | The full Amazon Resource Name (ARN) of the deleted daemon task definition. |

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`ClientException`](shapes-1.md#clientexception), [`InvalidParameterException`](shapes-2.md#invalidparameterexception), [`ServerException`](shapes-3.md#serverexception)

Example from the model (`smithy.api#examples` of `DeleteDaemonTaskDefinition`, lines 7894-7903 of the model file, verbatim): To delete a daemon task definition

```json
          {
            "title": "To delete a daemon task definition",
            "documentation": "This example deletes the first revision of the monitoring-agent daemon task definition.",
            "input": {
              "daemonTaskDefinition": "monitoring-agent:1"
            },
            "output": {
              "daemonTaskDefinitionArn": "arn:aws:ecs:us-east-1:123456789012:daemon-task-definition/monitoring-agent:1"
            }
          }
```

### `DeleteExpressGatewayService`

- Deletes an Express service and removes all associated Amazon Web Services resources. This operation stops service tasks, removes the Application Load Balancer, target groups, security groups, auto-scaling policies, and other managed infrastructure components.<br>The service enters a `DRAINING` state where existing tasks complete current requests without starting new tasks. After all tasks stop, the service and infrastructure are permanently removed.<br>This operation cannot be reversed. Back up important data and verify the service is no longer needed before deletion.
- HTTP: `POST /` with `X-Amz-Target: AmazonEC2ContainerServiceV20141113.DeleteExpressGatewayService`
- CLI: `aws ecs delete-express-gateway-service`
- boto3: `delete_express_gateway_service` (client `ecs`)
- IAM actions: `ecs:DeleteExpressGatewayService`

Request (`DeleteExpressGatewayServiceRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `serviceArn` | string | yes |  | The Amazon Resource Name (ARN) of the Express service to delete. The ARN uniquely identifies the service within your Amazon Web Services account and region. |

Response (`DeleteExpressGatewayServiceResponse`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `service` | [ECSExpressGatewayService](shapes-3.md#ecsexpressgatewayservice) |  | The full description of the deleted express service. |

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`ClientException`](shapes-1.md#clientexception), [`ClusterNotFoundException`](shapes-1.md#clusternotfoundexception), [`InvalidParameterException`](shapes-2.md#invalidparameterexception), [`ServerException`](shapes-3.md#serverexception), [`ServiceNotActiveException`](shapes-3.md#servicenotactiveexception), [`ServiceNotFoundException`](shapes-3.md#servicenotfoundexception), [`UnsupportedFeatureException`](shapes-3.md#unsupportedfeatureexception)

### `DeleteGateway`

- Deletes a gateway. Before you can delete a gateway, deletion protection must be disabled and the gateway must not have any cluster associations that are in the `ACTIVE` or `DISASSOCIATING` state. If associations exist, the operation fails; disassociate all clusters first. `DeleteGateway` is a synchronous operation. After you delete a gateway, subsequent requests for it return a `GatewayNotFoundException`.
- HTTP: `POST /` with `X-Amz-Target: AmazonEC2ContainerServiceV20141113.DeleteGateway`
- CLI: `aws ecs delete-gateway`
- boto3: `delete_gateway` (client `ecs`)
- IAM actions: `ecs:DeleteGateway`

Request (`DeleteGatewayRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `gateway` | string | yes |  | The name or Amazon Resource Name (ARN) of the gateway to delete. |

Response (`DeleteGatewayResponse`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `gatewayArn` | string |  | The Amazon Resource Name (ARN) of the deleted gateway. |
| `name` | string |  | The name of the deleted gateway. |
| `status` | [GatewayStatus](shapes-2.md#gatewaystatus) |  | The status of the gateway. After a successful delete, the status is `DELETED`. |

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`ClientException`](shapes-1.md#clientexception), [`GatewayNotFoundException`](shapes-2.md#gatewaynotfoundexception), [`InvalidParameterException`](shapes-2.md#invalidparameterexception), [`ServerException`](shapes-3.md#serverexception), [`UnsupportedFeatureException`](shapes-3.md#unsupportedfeatureexception)

Example from the model (`smithy.api#examples` of `DeleteGateway`, lines 8063-8074 of the model file, verbatim): To delete a gateway

```json
          {
            "title": "To delete a gateway",
            "documentation": "This example deletes the gateway named my-gateway. Deletion protection must be disabled and the gateway must not be associated with any clusters.",
            "input": {
              "gateway": "my-gateway"
            },
            "output": {
              "gatewayArn": "arn:aws:ecs:us-east-1:123456789012:gateway/my-gateway/a1b2c3d4e5f6478890abcdef12345678",
              "name": "my-gateway",
              "status": "DELETED"
            }
          }
```

### `DeleteService`

- Deletes a specified service within a cluster. You can delete a service if you have no running tasks in it and the desired task count is zero. If the service is actively maintaining tasks, you can't delete it, and you must update the service to a desired task count of zero. For more information, see [UpdateService](https://docs.aws.amazon.com/AmazonECS/latest/APIReference/API_UpdateService.html).<br>Note:<br>When you delete a service, if there are still running tasks that require cleanup, the service status moves from `ACTIVE` to `DRAINING`, and the service is no longer visible in the console or in the [ListServices](https://docs.aws.amazon.com/AmazonECS/latest/APIReference/API_ListServices.html) API operation. After all tasks have transitioned to either `STOPPING` or `STOPPED` status, the service status moves from `DRAINING` to `INACTIVE`. Services in the `DRAINING` or `INACTIVE` status can still be viewed with the [DescribeServices](https://docs.aws.amazon.com/AmazonECS/latest/APIReference/API_DescribeServices.html) API operation. However, in the future, `INACTIVE` services may be cleaned up and purged from Amazon ECS record keeping, and [DescribeServices](https://docs.aws.amazon.com/AmazonECS/latest/APIReference/API_DescribeServices.html) calls on those services return a `ServiceNotFoundException` error.<br>Important:<br>If you attempt to create a new service with the same name as an existing service in either `ACTIVE` or `DRAINING` status, you receive an error.
- HTTP: `POST /` with `X-Amz-Target: AmazonEC2ContainerServiceV20141113.DeleteService`
- CLI: `aws ecs delete-service`
- boto3: `delete_service` (client `ecs`)
- IAM actions: `ecs:DeleteService`
- Idempotent

Request (`DeleteServiceRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `cluster` | string | no |  | The short name or full Amazon Resource Name (ARN) of the cluster that hosts the service to delete. If you do not specify a cluster, the default cluster is assumed. |
| `service` | string | yes |  | The name of the service to delete. |
| `force` | boolean | no |  | If `true`, allows you to delete a service even if it wasn't scaled down to zero tasks. It's only necessary to use this if the service uses the `REPLICA` scheduling strategy. |

Response (`DeleteServiceResponse`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `service` | [Service](shapes-4.md#service) |  | The full description of the deleted service. |

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`ClientException`](shapes-1.md#clientexception), [`ClusterNotFoundException`](shapes-1.md#clusternotfoundexception), [`InvalidParameterException`](shapes-2.md#invalidparameterexception), [`ServerException`](shapes-3.md#serverexception), [`ServiceNotFoundException`](shapes-3.md#servicenotfoundexception)

Example from the model (`smithy.api#examples` of `DeleteService`, lines 8163-8170 of the model file, verbatim): To delete a service

```json
          {
            "title": "To delete a service",
            "documentation": "This example deletes the my-http-service service. The service must have a desired count and running count of 0 before you can delete it.",
            "input": {
              "service": "my-http-service"
            },
            "output": {}
          }
```

### `DeleteTaskDefinitions`

- Deletes one or more task definitions.<br>You must deregister a task definition revision before you delete it. For more information, see [DeregisterTaskDefinition](https://docs.aws.amazon.com/AmazonECS/latest/APIReference/API_DeregisterTaskDefinition.html).<br>When you delete a task definition revision, it is immediately transitions from the `INACTIVE` to `DELETE_IN_PROGRESS`. Existing tasks and services that reference a `DELETE_IN_PROGRESS` task definition revision continue to run without disruption. Existing services that reference a `DELETE_IN_PROGRESS` task definition revision can still scale up or down by modifying the service's desired count.<br>You can't use a `DELETE_IN_PROGRESS` task definition revision to run new tasks or create new services. You also can't update an existing service to reference a `DELETE_IN_PROGRESS` task definition revision.<br>A task definition revision will stay in `DELETE_IN_PROGRESS` status until all the associated tasks and services have been terminated.<br>When you delete all `INACTIVE` task definition revisions, the task definition name is not displayed in the console and not returned in the API. If a task definition revisions are in the `DELETE_IN_PROGRESS` state, the task definition name is displayed in the console and returned in the API. The task definition name is retained by Amazon ECS and the revision is incremented the next time you create a task definition with that name.
- HTTP: `POST /` with `X-Amz-Target: AmazonEC2ContainerServiceV20141113.DeleteTaskDefinitions`
- CLI: `aws ecs delete-task-definitions`
- boto3: `delete_task_definitions` (client `ecs`)
- IAM actions: `ecs:DeleteTaskDefinitions`

Request (`DeleteTaskDefinitionsRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `taskDefinitions` | list<string> | yes |  | The `family` and `revision` (`family:revision`) or full Amazon Resource Name (ARN) of the task definition to delete. You must specify a `revision`.<br>You can specify up to 10 task definitions as a comma separated list. |

Response (`DeleteTaskDefinitionsResponse`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `taskDefinitions` | list<[TaskDefinition](shapes-4.md#taskdefinition)> |  | The list of deleted task definitions. |
| `failures` | list<[Failure](shapes-1.md#failure)> |  | Any failures associated with the call. |

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`ClientException`](shapes-1.md#clientexception), [`InvalidParameterException`](shapes-2.md#invalidparameterexception), [`ServerException`](shapes-3.md#serverexception)

Example from the model (`smithy.api#examples` of `DeleteTaskDefinitions`, lines 8256-8296 of the model file, verbatim): To delete a task definition that has been deregistered

```json
          {
            "title": "To delete a task definition that has been deregistered",
            "documentation": "This example deletes a specified deregistered task definition. ",
            "input": {
              "taskDefinitions": [
                "Example-task-definition:1"
              ]
            },
            "output": {
              "failures": [],
              "taskDefinitions": [
                {
                  "containerDefinitions": [
                    {
                      "command": [
                        "apt-get update; apt-get install stress; while true; do stress --cpu $(( RANDOM % 4 )) -t $(( RANDOM % 10 )); done"
                      ],
                      "cpu": 50,
                      "entryPoint": [
                        "bash",
                        "-c"
                      ],
                      "environment": [],
                      "essential": true,
                      "image": "public.ecr.aws/docker/library/ubuntu:latest",
                      "memory": 100,
                      "mountPoints": [],
                      "name": "wave",
                      "portMappings": [],
                      "volumesFrom": []
                    }
                  ],
                  "family": "cpu-wave",
                  "revision": 1,
                  "status": "DELETE_IN_PROGRESS",
                  "taskDefinitionArn": "arn:aws:ecs:us-east-1:012345678910:task-definition/Example-task-definition:1",
                  "volumes": []
                }
              ]
            }
          }
```

### `DeleteTaskSet`

- Deletes a specified task set within a service. This is used when a service uses the `EXTERNAL` deployment controller type. For more information, see [Amazon ECS deployment types](https://docs.aws.amazon.com/AmazonECS/latest/developerguide/deployment-types.html) in the Amazon Elastic Container Service Developer Guide.
- HTTP: `POST /` with `X-Amz-Target: AmazonEC2ContainerServiceV20141113.DeleteTaskSet`
- CLI: `aws ecs delete-task-set`
- boto3: `delete_task_set` (client `ecs`)
- IAM actions: `ecs:DeleteTaskSet`
- Idempotent

Request (`DeleteTaskSetRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `cluster` | string | yes |  | The short name or full Amazon Resource Name (ARN) of the cluster that hosts the service that the task set found in to delete. |
| `service` | string | yes |  | The short name or full Amazon Resource Name (ARN) of the service that hosts the task set to delete. |
| `taskSet` | string | yes |  | The task set ID or full Amazon Resource Name (ARN) of the task set to delete. |
| `force` | boolean | no |  | If `true`, you can delete a task set even if it hasn't been scaled down to zero. |

Response (`DeleteTaskSetResponse`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `taskSet` | [TaskSet](shapes-3.md#taskset) |  | Details about the task set. |

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`ClientException`](shapes-1.md#clientexception), [`ClusterNotFoundException`](shapes-1.md#clusternotfoundexception), [`InvalidParameterException`](shapes-2.md#invalidparameterexception), [`LimitExceededException`](shapes-2.md#limitexceededexception), [`ServerException`](shapes-3.md#serverexception), [`ServiceNotActiveException`](shapes-3.md#servicenotactiveexception), [`ServiceNotFoundException`](shapes-3.md#servicenotfoundexception), [`TaskSetNotFoundException`](shapes-3.md#tasksetnotfoundexception), [`UnsupportedFeatureException`](shapes-3.md#unsupportedfeatureexception)

Example from the model (`smithy.api#examples` of `DeleteTaskSet`, lines 8394-8436 of the model file, verbatim): To delete a task set within a service that uses the EXTERNAL deployment controller type

```json
          {
            "title": "To delete a task set within a service that uses the EXTERNAL deployment controller type",
            "documentation": "This example deletes a task set and uses the force flag to force deletion if it hasn't scaled to zero.",
            "input": {
              "cluster": "MyCluster",
              "service": "MyService",
              "taskSet": "arn:aws:ecs:us-west-2:123456789012:task-set/MyCluster/MyService/ecs-svc/1234567890123456789",
              "force": true
            },
            "output": {
              "taskSet": {
                "id": "ecs-svc/1234567890123456789",
                "taskSetArn": "arn:aws:ecs:us-west-2:123456789012:task-set/MyCluster/MyService/ecs-svc/1234567890123456789",
                "status": "DRAINING",
                "taskDefinition": "arn:aws:ecs:us-west-2:123456789012:task-definition/sample-fargate:2",
                "computedDesiredCount": 0,
                "pendingCount": 0,
                "runningCount": 0,
                "createdAt": 1557130260.276,
                "updatedAt": 1557130290.707,
                "launchType": "EC2",
                "networkConfiguration": {
                  "awsvpcConfiguration": {
                    "subnets": [
                      "subnet-12345678"
                    ],
                    "securityGroups": [
                      "sg-12345678"
                    ],
                    "assignPublicIp": "DISABLED"
                  }
                },
                "loadBalancers": [],
                "serviceRegistries": [],
                "scale": {
                  "value": 0,
                  "unit": "PERCENT"
                },
                "stabilityStatus": "STABILIZING",
                "stabilityStatusAt": 1557130290.707
              }
            }
          }
```

### `DeregisterContainerInstance`

- Deregisters an Amazon ECS container instance from the specified cluster. This instance is no longer available to run tasks.<br>If you intend to use the container instance for some other purpose after deregistration, we recommend that you stop all of the tasks running on the container instance before deregistration. That prevents any orphaned tasks from consuming resources.<br>Deregistering a container instance removes the instance from a cluster, but it doesn't terminate the EC2 instance. If you are finished using the instance, be sure to terminate it in the Amazon EC2 console to stop billing.<br>Note:<br>If you terminate a running container instance, Amazon ECS automatically deregisters the instance from your cluster (stopped container instances or instances with disconnected agents aren't automatically deregistered when terminated).
- HTTP: `POST /` with `X-Amz-Target: AmazonEC2ContainerServiceV20141113.DeregisterContainerInstance`
- CLI: `aws ecs deregister-container-instance`
- boto3: `deregister_container_instance` (client `ecs`)
- IAM actions: `ecs:DeregisterContainerInstance`

Request (`DeregisterContainerInstanceRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `cluster` | string | no |  | The short name or full Amazon Resource Name (ARN) of the cluster that hosts the container instance to deregister. If you do not specify a cluster, the default cluster is assumed. |
| `containerInstance` | string | yes |  | The container instance ID or full ARN of the container instance to deregister. For more information about the ARN format, see [Amazon Resource Name (ARN)](https://docs.aws.amazon.com/AmazonECS/latest/developerguide/ecs-account-settings.html#ecs-resource-ids) in the Amazon ECS Developer Guide. |
| `force` | boolean | no |  | Forces the container instance to be deregistered. If you have tasks running on the container instance when you deregister it with the `force` option, these tasks remain running until you terminate the instance or the tasks stop through some other means, but they're orphaned (no longer monitored or accounted for by Amazon ECS). If an orphaned task on your container instance is part of an Amazon ECS service, then the service scheduler starts another copy of that task, on a different container instance if possible.<br>Any containers in orphaned service tasks that are registered with a Classic Load Balancer or an Application Load Balancer target group are deregistered. They begin connection draining according to the settings on the load balancer or target group. |

Response (`DeregisterContainerInstanceResponse`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `containerInstance` | [ContainerInstance](shapes-4.md#containerinstance) |  | The container instance that was deregistered. |

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`ClientException`](shapes-1.md#clientexception), [`ClusterNotFoundException`](shapes-1.md#clusternotfoundexception), [`InvalidParameterException`](shapes-2.md#invalidparameterexception), [`ServerException`](shapes-3.md#serverexception)

Example from the model (`smithy.api#examples` of `DeregisterContainerInstance`, lines 9203-9212 of the model file, verbatim): To deregister a container instance from a cluster

```json
          {
            "title": "To deregister a container instance from a cluster",
            "documentation": "This example deregisters a container instance from the specified cluster in your default region. If there are still tasks running on the container instance, you must either stop those tasks before deregistering, or use the force option.",
            "input": {
              "cluster": "default",
              "force": true,
              "containerInstance": "container_instance_UUID"
            },
            "output": {}
          }
```

### `DeregisterTaskDefinition`

- Deregisters the specified task definition by family and revision. Upon deregistration, the task definition is marked as `INACTIVE`. Existing tasks and services that reference an `INACTIVE` task definition continue to run without disruption. Existing services that reference an `INACTIVE` task definition can still scale up or down by modifying the service's desired count. If you want to delete a task definition revision, you must first deregister the task definition revision.<br>You can't use an `INACTIVE` task definition to run new tasks or create new services, and you can't update an existing service to reference an `INACTIVE` task definition. However, there may be up to a 10-minute window following deregistration where these restrictions have not yet taken effect.<br>Note:<br>At this time, `INACTIVE` task definitions remain discoverable in your account indefinitely. However, this behavior is subject to change in the future. We don't recommend that you rely on `INACTIVE` task definitions persisting beyond the lifecycle of any associated tasks and services.<br>You must deregister a task definition revision before you delete it. For more information, see [DeleteTaskDefinitions](https://docs.aws.amazon.com/AmazonECS/latest/APIReference/API_DeleteTaskDefinitions.html).
- HTTP: `POST /` with `X-Amz-Target: AmazonEC2ContainerServiceV20141113.DeregisterTaskDefinition`
- CLI: `aws ecs deregister-task-definition`
- boto3: `deregister_task_definition` (client `ecs`)
- IAM actions: `ecs:DeregisterTaskDefinition`

Request (`DeregisterTaskDefinitionRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `taskDefinition` | string | yes |  | The `family` and `revision` (`family:revision`) or full Amazon Resource Name (ARN) of the task definition to deregister. You must specify a `revision`. |

Response (`DeregisterTaskDefinitionResponse`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `taskDefinition` | [TaskDefinition](shapes-4.md#taskdefinition) |  | The full description of the deregistered task. |

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`ClientException`](shapes-1.md#clientexception), [`InvalidParameterException`](shapes-2.md#invalidparameterexception), [`ServerException`](shapes-3.md#serverexception)

Example from the model (`smithy.api#examples` of `DeregisterTaskDefinition`, lines 9289-9319 of the model file, verbatim): To deregister a revision of a task definition

```json
          {
            "title": "To deregister a revision of a task definition",
            "documentation": "This example deregisters the first revision of the fargate-task task definition",
            "input": {
              "taskDefinition": "fargate-task:1"
            },
            "output": {
              "taskDefinition": {
                "status": "INACTIVE",
                "family": "fargate-task",
                "volumes": [],
                "taskDefinitionArn": "arn:aws:ecs:us-west-2:123456789012:task-definition/fargate-task:1",
                "containerDefinitions": [
                  {
                    "memory": 128,
                    "cpu": 256,
                    "portMappings": [
                      {
                        "hostPort": 80,
                        "containerPort": 80,
                        "protocol": "tcp"
                      }
                    ],
                    "essential": true,
                    "name": "nginx",
                    "image": "public.ecr.aws/docker/library/nginx:latest"
                  }
                ]
              }
            }
          }
```

## Notes

- Source: https://github.com/aws/api-models-aws/blob/5f67801665323ce243c208079783ed895324e99a/models/ecs/service/2014-11-13/ecs-2014-11-13.json (api-models-aws commit `5f67801665323ce243c208079783ed895324e99a`, 2026-11-30). Generated from the Smithy JSON AST; descriptions are the model's `smithy.api#documentation` converted from HTML (paragraphs and list items joined with `<br>`).
- Source: https://docs.aws.amazon.com/service-authorization/latest/reference/list_ecs.html (Service Authorization Reference, retrieved 2026-12-01 as the Markdown twin https://docs.aws.amazon.com/service-authorization/latest/reference/full.md; CC BY-SA 4.0). IAM actions are the "IAM action" entries of the operation in the section "API operations defined by ..."; "not listed" means the documentation does not map the operation.
- Source: https://github.com/boto/botocore/blob/ba3471b9469e977642d72aea8df476b4dd26b2d1/botocore/data/ecs/2014-11-13/service-2.json (botocore 1.44.15: tag object `5fcd9d76a0711fdd02f93b0a402971921fdc2d9d`, commit `ba3471b9469e977642d72aea8df476b4dd26b2d1`; Apache-2.0). boto3 method names are botocore's `xform_name(operation, "_")` for operations present in that file.
- Not published: none for this service. The Service Authorization Reference JSON is used only for a local cross-check (it states no license); it maps no operation that the documentation leaves unmapped.
- Corrected from the official docs: the model documentation of `CreateClusterRequest.capacityProviders` says "The PutCapacityProvider API operation is used to update the list of available capacity providers for a cluster after the cluster is created."; the model has no operation `PutCapacityProvider`, and the linked page https://docs.aws.amazon.com/AmazonECS/latest/APIReference/API_PutCapacityProvider.html returns 404 (checked 2026-12-14); the operation that updates the capacity providers of an existing cluster is `PutClusterCapacityProviders`. The API Reference page of CreateCluster repeats the model text. The Amazon ECS API Reference (PutClusterCapacityProviders) (https://docs.aws.amazon.com/AmazonECS/latest/APIReference/API_PutClusterCapacityProviders.html, retrieved 2026-12-14) states "Modifies the available capacity providers and the default capacity provider strategy for a cluster.". The table shows the corrected text "The short name of one or more capacity providers to associate with the cluster. A capacity provider must be associated with a cluster before it can be included as part of the default capacity provider strategy of the cluster or used in a capacity provider strategy when calling the [CreateService](https://docs.aws.amazon.com/AmazonECS/latest/APIReference/API_CreateService.html) or [RunTask](https://docs.aws.amazon.com/AmazonECS/latest/APIReference/API_RunTask.html) actions.<br>If specifying a capacity provider that uses an Auto Scaling group, the capacity provider must be created but not associated with another cluster. New Auto Scaling group capacity providers can be created with the [CreateCapacityProvider](https://docs.aws.amazon.com/AmazonECS/latest/APIReference/API_CreateCapacityProvider.html) API operation.<br>To use a Fargate capacity provider, specify either the `FARGATE` or `FARGATE_SPOT` capacity providers. The Fargate capacity providers are available to all accounts and only need to be associated with a cluster to be used.<br>The [PutClusterCapacityProviders](https://docs.aws.amazon.com/AmazonECS/latest/APIReference/API_PutClusterCapacityProviders.html) API operation is used to update the list of available capacity providers for a cluster after the cluster is created." instead of the model text.
- Corrected from the official docs: the model documentation of `CreateTaskSetRequest.capacityProviderStrategy` says "New capacity providers can be created with the CreateCapacityProviderProviderAPI operation."; the model has no operation `CreateCapacityProviderProvider`, and the linked page https://docs.aws.amazon.com/AmazonECS/latest/APIReference/API_CreateCapacityProviderProvider.html returns 404 (checked 2026-12-14); the operation that creates a capacity provider is `CreateCapacityProvider`. The API Reference page of CreateTaskSet repeats the model text; the model text also runs the link and "API operation" together, so a space is added there. The Amazon ECS API Reference (CreateCapacityProvider) (https://docs.aws.amazon.com/AmazonECS/latest/APIReference/API_CreateCapacityProvider.html, retrieved 2026-12-14) states "Creates a capacity provider.". The table shows the corrected text "The capacity provider strategy to use for the task set.<br>A capacity provider strategy consists of one or more capacity providers along with the `base` and `weight` to assign to them. A capacity provider must be associated with the cluster to be used in a capacity provider strategy. The [PutClusterCapacityProviders](https://docs.aws.amazon.com/AmazonECS/latest/APIReference/API_PutClusterCapacityProviders.html) API is used to associate a capacity provider with a cluster. Only capacity providers with an `ACTIVE` or `UPDATING` status can be used.<br>If a `capacityProviderStrategy` is specified, the `launchType` parameter must be omitted. If no `capacityProviderStrategy` or `launchType` is specified, the `defaultCapacityProviderStrategy` for the cluster is used.<br>If specifying a capacity provider that uses an Auto Scaling group, the capacity provider must already be created. New capacity providers can be created with the [CreateCapacityProvider](https://docs.aws.amazon.com/AmazonECS/latest/APIReference/API_CreateCapacityProvider.html) API operation.<br>To use a Fargate capacity provider, specify either the `FARGATE` or `FARGATE_SPOT` capacity providers. The Fargate capacity providers are available to all accounts and only need to be associated with a cluster to be used.<br>The [PutClusterCapacityProviders](https://docs.aws.amazon.com/AmazonECS/latest/APIReference/API_PutClusterCapacityProviders.html) API operation is used to update the list of available capacity providers for a cluster after the cluster is created." instead of the model text.
- Source: https://docs.aws.amazon.com/cli/latest/reference/ecs/index.html (AWS CLI v2 command reference 2.42.7, retrieved 2026-12-01). CLI commands are shown only when the reference lists them.

## Related

- [README](README.md)
