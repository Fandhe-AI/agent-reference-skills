---
source: https://github.com/aws/api-models-aws/blob/5f67801665323ce243c208079783ed895324e99a/models/ecs/service/2014-11-13/ecs-2014-11-13.json
---

# Amazon EC2 Container Service operations (ecs) (part 2/5)

## Signature / Usage

Operations of `ecs` (sdkId `ECS`, protocol `awsJson1_1`), from the Smithy model. Nested types link to `shapes-N.md`.

## Options / Props

### `DescribeCapacityProviders`

- Describes one or more of your capacity providers.
- HTTP: `POST /` with `X-Amz-Target: AmazonEC2ContainerServiceV20141113.DescribeCapacityProviders`
- CLI: `aws ecs describe-capacity-providers`
- boto3: `describe_capacity_providers` (client `ecs`)
- IAM actions: `ecs:DescribeCapacityProviders`
- Read-only

Request (`DescribeCapacityProvidersRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `capacityProviders` | list<string> | no |  | The short name or full Amazon Resource Name (ARN) of one or more capacity providers. Up to `100` capacity providers can be described in an action. |
| `cluster` | string | no |  | The name of the cluster to describe capacity providers for. When specified, only capacity providers associated with this cluster are returned, including Amazon ECS Managed Instances capacity providers. |
| `include` | list<[CapacityProviderField](shapes-1.md#capacityproviderfield)> | no |  | Specifies whether or not you want to see the resource tags for the capacity provider. If `TAGS` is specified, the tags are included in the response. If this field is omitted, tags aren't included in the response. |
| `maxResults` | integer | no |  | The maximum number of account setting results returned by `DescribeCapacityProviders` in paginated output. When this parameter is used, `DescribeCapacityProviders` only returns `maxResults` results in a single page along with a `nextToken` response element. The remaining results of the initial request can be seen by sending another `DescribeCapacityProviders` request with the returned `nextToken` value. This value can be between 1 and 10. If this parameter is not used, then `DescribeCapacityProviders` returns up to 10 results and a `nextToken` value if applicable. |
| `nextToken` | string | no |  | The `nextToken` value returned from a previous paginated `DescribeCapacityProviders` request where `maxResults` was used and the results exceeded the value of that parameter. Pagination continues from the end of the previous results that returned the `nextToken` value.<br>Note:<br>This token should be treated as an opaque identifier that is only used to retrieve the next items in a list and not for other programmatic purposes. |

Response (`DescribeCapacityProvidersResponse`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `capacityProviders` | list<[CapacityProvider](shapes-3.md#capacityprovider)> |  | The list of capacity providers. |
| `failures` | list<[Failure](shapes-1.md#failure)> |  | Any failures associated with the call. |
| `nextToken` | string |  | The `nextToken` value to include in a future `DescribeCapacityProviders` request. When the results of a `DescribeCapacityProviders` request exceed `maxResults`, this value can be used to retrieve the next page of results. This value is `null` when there are no more results to return. |

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`ClientException`](shapes-1.md#clientexception), [`ClusterNotFoundException`](shapes-1.md#clusternotfoundexception), [`InvalidParameterException`](shapes-2.md#invalidparameterexception), [`ServerException`](shapes-3.md#serverexception), [`UnsupportedFeatureException`](shapes-3.md#unsupportedfeatureexception)

Example from the model (`smithy.api#examples` of `DescribeCapacityProviders`, lines 9397-9432 of the model file, verbatim): To describe all capacity providers

```json
          {
            "title": "To describe all capacity providers",
            "documentation": "This example retrieves details about all capacity providers. ",
            "output": {
              "capacityProviders": [
                {
                  "capacityProviderArn": "arn:aws:ecs:us-west-2:123456789012:capacity-provider/MyCapacityProvider",
                  "name": "MyCapacityProvider",
                  "status": "ACTIVE",
                  "autoScalingGroupProvider": {
                    "autoScalingGroupArn": "arn:aws:autoscaling:us-west-2:123456789012:autoScalingGroup:a1b2c3d4-5678-90ab-cdef-EXAMPLE11111:autoScalingGroupName/MyAutoScalingGroup",
                    "managedScaling": {
                      "status": "ENABLED",
                      "targetCapacity": 100,
                      "minimumScalingStepSize": 1,
                      "maximumScalingStepSize": 1000
                    },
                    "managedTerminationProtection": "ENABLED"
                  },
                  "tags": []
                },
                {
                  "capacityProviderArn": "arn:aws:ecs:us-west-2:123456789012:capacity-provider/FARGATE",
                  "name": "FARGATE",
                  "status": "ACTIVE",
                  "tags": []
                },
                {
                  "capacityProviderArn": "arn:aws:ecs:us-west-2:123456789012:capacity-provider/FARGATE_SPOT",
                  "name": "FARGATE_SPOT",
                  "status": "ACTIVE",
                  "tags": []
                }
              ]
            }
          }
```

Example from the model (`smithy.api#examples` of `DescribeCapacityProviders`, lines 9433-9469 of the model file, verbatim): To describe a specific capacity provider

```json
          {
            "title": "To describe a specific capacity provider",
            "documentation": "This example retrieves details about the capacity provider MyCapacityProvider",
            "input": {
              "capacityProviders": [
                "MyCapacityProvider"
              ],
              "include": [
                "TAGS"
              ]
            },
            "output": {
              "capacityProviders": [
                {
                  "capacityProviderArn": "arn:aws:ecs:us-west-2:123456789012:capacity-provider/MyCapacityProvider",
                  "name": "MyCapacityProvider",
                  "status": "ACTIVE",
                  "autoScalingGroupProvider": {
                    "autoScalingGroupArn": "arn:aws:autoscaling:us-west-2:123456789012:autoScalingGroup:a1b2c3d4-5678-90ab-cdef-EXAMPLE11111:autoScalingGroupName/MyAutoScalingGroup",
                    "managedScaling": {
                      "status": "ENABLED",
                      "targetCapacity": 100,
                      "minimumScalingStepSize": 1,
                      "maximumScalingStepSize": 1000
                    },
                    "managedTerminationProtection": "ENABLED"
                  },
                  "tags": [
                    {
                      "key": "environment",
                      "value": "production"
                    }
                  ]
                }
              ]
            }
          }
```

### `DescribeClusters`

- Describes one or more of your clusters.<br>For CLI examples, see [describe-clusters.rst](https://github.com/aws/aws-cli/blob/develop/awscli/examples/ecs/describe-clusters.rst) on GitHub.
- HTTP: `POST /` with `X-Amz-Target: AmazonEC2ContainerServiceV20141113.DescribeClusters`
- CLI: `aws ecs describe-clusters`
- boto3: `describe_clusters` (client `ecs`)
- IAM actions: `ecs:DescribeClusters`
- Read-only

Request (`DescribeClustersRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `clusters` | list<string> | no |  | A list of up to 100 cluster names or full cluster Amazon Resource Name (ARN) entries. If you do not specify a cluster, the default cluster is assumed. |
| `include` | list<[ClusterField](shapes-1.md#clusterfield)> | no |  | Determines whether to include additional information about the clusters in the response. If this field is omitted, this information isn't included.<br>If `ATTACHMENTS` is specified, the attachments for the container instances or tasks within the cluster are included, for example the capacity providers.<br>If `SETTINGS` is specified, the settings for the cluster are included.<br>If `CONFIGURATIONS` is specified, the configuration for the cluster is included.<br>If `STATISTICS` is specified, the task and service count is included, separated by launch type.<br>If `TAGS` is specified, the metadata tags associated with the cluster are included. |

Response (`DescribeClustersResponse`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `clusters` | list<[Cluster](shapes-3.md#cluster)> |  | The list of clusters. |
| `failures` | list<[Failure](shapes-1.md#failure)> |  | Any failures associated with the call. |

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`ClientException`](shapes-1.md#clientexception), [`InvalidParameterException`](shapes-2.md#invalidparameterexception), [`ServerException`](shapes-3.md#serverexception)

Example from the model (`smithy.api#examples` of `DescribeClusters`, lines 9579-9597 of the model file, verbatim): To describe a cluster

```json
          {
            "title": "To describe a cluster",
            "documentation": "This example provides a description of the specified cluster in your default region.",
            "input": {
              "clusters": [
                "default"
              ]
            },
            "output": {
              "clusters": [
                {
                  "clusterName": "default",
                  "status": "ACTIVE",
                  "clusterArn": "arn:aws:ecs:us-east-1:aws_account_id:cluster/default"
                }
              ],
              "failures": []
            }
          }
```

### `DescribeContainerInstances`

- Describes one or more container instances. Returns metadata about each container instance requested.
- HTTP: `POST /` with `X-Amz-Target: AmazonEC2ContainerServiceV20141113.DescribeContainerInstances`
- CLI: `aws ecs describe-container-instances`
- boto3: `describe_container_instances` (client `ecs`)
- IAM actions: `ecs:DescribeContainerInstances`
- Read-only

Request (`DescribeContainerInstancesRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `cluster` | string | no |  | The short name or full Amazon Resource Name (ARN) of the cluster that hosts the container instances to describe. If you do not specify a cluster, the default cluster is assumed. This parameter is required if the container instance or container instances you are describing were launched in any cluster other than the default cluster. |
| `containerInstances` | list<string> | yes |  | A list of up to 100 container instance IDs or full Amazon Resource Name (ARN) entries. |
| `include` | list<[ContainerInstanceField](shapes-1.md#containerinstancefield)> | no |  | Specifies whether you want to see the resource tags for the container instance. If `TAGS` is specified, the tags are included in the response. If `CONTAINER_INSTANCE_HEALTH` is specified, the container instance health is included in the response. If this field is omitted, tags and container instance health status aren't included in the response. |

Response (`DescribeContainerInstancesResponse`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `containerInstances` | list<[ContainerInstance](shapes-4.md#containerinstance)> |  | The list of container instances. |
| `failures` | list<[Failure](shapes-1.md#failure)> |  | Any failures associated with the call. |

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`ClientException`](shapes-1.md#clientexception), [`ClusterNotFoundException`](shapes-1.md#clusternotfoundexception), [`InvalidParameterException`](shapes-2.md#invalidparameterexception), [`ServerException`](shapes-3.md#serverexception)

Example from the model (`smithy.api#examples` of `DescribeContainerInstances`, lines 9687-9768 of the model file, verbatim): To describe container instance

```json
          {
            "title": "To describe container instance",
            "documentation": "This example provides a description of the specified container instance in your default region, using the container instance UUID as an identifier.",
            "input": {
              "cluster": "default",
              "containerInstances": [
                "f2756532-8f13-4d53-87c9-aed50dc94cd7"
              ]
            },
            "output": {
              "failures": [],
              "containerInstances": [
                {
                  "status": "ACTIVE",
                  "registeredResources": [
                    {
                      "doubleValue": 0.0,
                      "type": "INTEGER",
                      "longValue": 0,
                      "integerValue": 2048,
                      "name": "CPU"
                    },
                    {
                      "doubleValue": 0.0,
                      "type": "INTEGER",
                      "longValue": 0,
                      "integerValue": 3768,
                      "name": "MEMORY"
                    },
                    {
                      "name": "PORTS",
                      "longValue": 0,
                      "doubleValue": 0.0,
                      "stringSetValue": [
                        "2376",
                        "22",
                        "51678",
                        "2375"
                      ],
                      "type": "STRINGSET",
                      "integerValue": 0
                    }
                  ],
                  "ec2InstanceId": "i-807f3249",
                  "agentConnected": true,
                  "containerInstanceArn": "arn:aws:ecs:us-east-1:012345678910:container-instance/default/f2756532-8f13-4d53-87c9-aed50dc94cd7",
                  "pendingTasksCount": 0,
                  "remainingResources": [
                    {
                      "doubleValue": 0.0,
                      "type": "INTEGER",
                      "longValue": 0,
                      "integerValue": 1948,
                      "name": "CPU"
                    },
                    {
                      "doubleValue": 0.0,
                      "type": "INTEGER",
                      "longValue": 0,
                      "integerValue": 3668,
                      "name": "MEMORY"
                    },
                    {
                      "name": "PORTS",
                      "longValue": 0,
                      "doubleValue": 0.0,
                      "stringSetValue": [
                        "2376",
                        "22",
                        "80",
                        "51678",
                        "2375"
                      ],
                      "type": "STRINGSET",
                      "integerValue": 0
                    }
                  ],
                  "runningTasksCount": 1
                }
              ]
            }
          }
```

### `DescribeDaemon`

- Describes the specified daemon.
- HTTP: `POST /` with `X-Amz-Target: AmazonEC2ContainerServiceV20141113.DescribeDaemon`
- CLI: `aws ecs describe-daemon`
- boto3: `describe_daemon` (client `ecs`)
- IAM actions: `ecs:DescribeDaemon`
- Read-only

Request (`DescribeDaemonRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `daemonArn` | string | yes |  | The Amazon Resource Name (ARN) of the daemon to describe. |

Response (`DescribeDaemonResponse`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `daemon` | [DaemonDetail](shapes-1.md#daemondetail) |  | The full description of the daemon, including the current revisions, deployment ARN, cluster, and status information. |

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`ClientException`](shapes-1.md#clientexception), [`ClusterNotFoundException`](shapes-1.md#clusternotfoundexception), [`DaemonNotFoundException`](shapes-1.md#daemonnotfoundexception), [`InvalidParameterException`](shapes-2.md#invalidparameterexception), [`ServerException`](shapes-3.md#serverexception), [`UnsupportedFeatureException`](shapes-3.md#unsupportedfeatureexception)

Example from the model (`smithy.api#examples` of `DescribeDaemon`, lines 9871-9899 of the model file, verbatim): To describe a daemon

```json
          {
            "title": "To describe a daemon",
            "documentation": "This example describes the my-monitoring-daemon daemon.",
            "input": {
              "daemonArn": "arn:aws:ecs:us-east-1:123456789012:daemon/my-cluster/my-monitoring-daemon"
            },
            "output": {
              "daemon": {
                "daemonArn": "arn:aws:ecs:us-east-1:123456789012:daemon/my-cluster/my-monitoring-daemon",
                "clusterArn": "arn:aws:ecs:us-east-1:123456789012:cluster/my-cluster",
                "status": "ACTIVE",
                "currentRevisions": [
                  {
                    "arn": "arn:aws:ecs:us-east-1:123456789012:daemon-revision/my-cluster/my-monitoring-daemon/4980306466373577095",
                    "capacityProviders": [
                      {
                        "arn": "arn:aws:ecs:us-east-1:123456789012:capacity-provider/my-capacity-provider",
                        "runningCount": 3
                      }
                    ],
                    "totalRunningCount": 3
                  }
                ],
                "deploymentArn": "arn:aws:ecs:us-east-1:123456789012:daemon-deployment/my-cluster/my-monitoring-daemon/aB1cD2eF3gH4iJ5k",
                "createdAt": "2025-03-15T12:00:00.000Z",
                "updatedAt": "2025-03-20T15:30:00.000Z"
              }
            }
          }
```

### `DescribeDaemonDeployments`

- Describes one or more of your daemon deployments.<br>A daemon deployment orchestrates the progressive rollout of daemon task updates across container instances managed by the daemon's capacity providers. Each deployment includes circuit breaker and alarm-based rollback capabilities.
- HTTP: `POST /` with `X-Amz-Target: AmazonEC2ContainerServiceV20141113.DescribeDaemonDeployments`
- CLI: `aws ecs describe-daemon-deployments`
- boto3: `describe_daemon_deployments` (client `ecs`)
- IAM actions: `ecs:DescribeDaemonDeployments`
- Read-only

Request (`DescribeDaemonDeploymentsRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `daemonDeploymentArns` | list<string> | yes |  | The ARN of the daemon deployments to describe. You can specify up to 20 ARNs. |

Response (`DescribeDaemonDeploymentsResponse`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `failures` | list<[Failure](shapes-1.md#failure)> |  | Any failures associated with the call. |
| `daemonDeployments` | list<[DaemonDeployment](shapes-1.md#daemondeployment)> |  | The list of daemon deployments. |

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`ClientException`](shapes-1.md#clientexception), [`ClusterNotFoundException`](shapes-1.md#clusternotfoundexception), [`InvalidParameterException`](shapes-2.md#invalidparameterexception), [`ServerException`](shapes-3.md#serverexception), [`UnsupportedFeatureException`](shapes-3.md#unsupportedfeatureexception)

Example from the model (`smithy.api#examples` of `DescribeDaemonDeployments`, lines 9982-10035 of the model file, verbatim): To describe daemon deployments

```json
          {
            "title": "To describe daemon deployments",
            "documentation": "This example describes a daemon deployment for the my-monitoring-daemon daemon.",
            "input": {
              "daemonDeploymentArns": [
                "arn:aws:ecs:us-east-1:123456789012:daemon-deployment/my-cluster/my-monitoring-daemon/aB1cD2eF3gH4iJ5k"
              ]
            },
            "output": {
              "daemonDeployments": [
                {
                  "daemonDeploymentArn": "arn:aws:ecs:us-east-1:123456789012:daemon-deployment/my-cluster/my-monitoring-daemon/aB1cD2eF3gH4iJ5k",
                  "clusterArn": "arn:aws:ecs:us-east-1:123456789012:cluster/my-cluster",
                  "status": "SUCCESSFUL",
                  "statusReason": "Deployment completed successfully.",
                  "targetDaemonRevision": {
                    "arn": "arn:aws:ecs:us-east-1:123456789012:daemon-revision/my-cluster/my-monitoring-daemon/4980306466373577095",
                    "capacityProviders": [
                      {
                        "arn": "arn:aws:ecs:us-east-1:123456789012:capacity-provider/my-capacity-provider",
                        "runningInstanceCount": 3,
                        "drainingInstanceCount": 0
                      }
                    ],
                    "totalRunningInstanceCount": 3,
                    "totalDrainingInstanceCount": 0
                  },
                  "sourceDaemonRevisions": [],
                  "circuitBreaker": {
                    "failureCount": 0,
                    "status": "MONITORING_COMPLETE",
                    "threshold": 10
                  },
                  "alarms": {
                    "status": "DISABLED",
                    "alarmNames": [],
                    "triggeredAlarmNames": []
                  },
                  "deploymentConfiguration": {
                    "drainPercent": 10.0,
                    "bakeTimeInMinutes": 5,
                    "alarms": {
                      "alarmNames": [],
                      "enable": false
                    }
                  },
                  "createdAt": "2025-03-15T12:00:00.000Z",
                  "startedAt": "2025-03-15T12:00:05.000Z",
                  "finishedAt": "2025-03-15T12:15:00.000Z"
                }
              ],
              "failures": []
            }
          }
```

### `DescribeDaemonRevisions`

- Describes one or more of your daemon revisions.<br>A daemon revision is a snapshot of a daemon's configuration at the time a deployment was initiated. It captures the daemon task definition, container images, tag propagation, and execute command settings. Daemon revisions are immutable.
- HTTP: `POST /` with `X-Amz-Target: AmazonEC2ContainerServiceV20141113.DescribeDaemonRevisions`
- CLI: `aws ecs describe-daemon-revisions`
- boto3: `describe_daemon_revisions` (client `ecs`)
- IAM actions: `ecs:DescribeDaemonRevisions`
- Read-only

Request (`DescribeDaemonRevisionsRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `daemonRevisionArns` | list<string> | yes |  | The ARN of the daemon revisions to describe. You can specify up to 20 ARNs. |

Response (`DescribeDaemonRevisionsResponse`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `daemonRevisions` | list<[DaemonRevision](shapes-1.md#daemonrevision)> |  | The list of daemon revisions. |
| `failures` | list<[Failure](shapes-1.md#failure)> |  | Any failures associated with the call. |

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`ClientException`](shapes-1.md#clientexception), [`ClusterNotFoundException`](shapes-1.md#clusternotfoundexception), [`InvalidParameterException`](shapes-2.md#invalidparameterexception), [`ServerException`](shapes-3.md#serverexception), [`UnsupportedFeatureException`](shapes-3.md#unsupportedfeatureexception)

Example from the model (`smithy.api#examples` of `DescribeDaemonRevisions`, lines 10240-10270 of the model file, verbatim): To describe daemon revisions

```json
          {
            "title": "To describe daemon revisions",
            "documentation": "This example describes a daemon revision for the my-monitoring-daemon daemon.",
            "input": {
              "daemonRevisionArns": [
                "arn:aws:ecs:us-east-1:123456789012:daemon-revision/my-cluster/my-monitoring-daemon/4980306466373577095"
              ]
            },
            "output": {
              "daemonRevisions": [
                {
                  "daemonRevisionArn": "arn:aws:ecs:us-east-1:123456789012:daemon-revision/my-cluster/my-monitoring-daemon/4980306466373577095",
                  "clusterArn": "arn:aws:ecs:us-east-1:123456789012:cluster/my-cluster",
                  "daemonArn": "arn:aws:ecs:us-east-1:123456789012:daemon/my-cluster/my-monitoring-daemon",
                  "daemonTaskDefinitionArn": "arn:aws:ecs:us-east-1:123456789012:daemon-task-definition/monitoring-agent:1",
                  "createdAt": "2025-03-15T12:00:00.000Z",
                  "containerImages": [
                    {
                      "containerName": "cloudwatch-agent",
                      "imageDigest": "sha256:a1b2c3d4e5f6a7b8c9d0e1f2a3b4c5d6e7f8a9b0c1d2e3f4a5b6c7d8e9f0a1b2",
                      "image": "public.ecr.aws/cloudwatch-agent/cloudwatch-agent:latest"
                    }
                  ],
                  "propagateTags": "NONE",
                  "enableECSManagedTags": false,
                  "enableExecuteCommand": false
                }
              ],
              "failures": []
            }
          }
```

### `DescribeDaemonTaskDefinition`

- Describes a daemon task definition. You can specify a `family` and `revision` to find information about a specific daemon task definition, or you can simply specify the family to find the latest `ACTIVE` revision in that family.
- HTTP: `POST /` with `X-Amz-Target: AmazonEC2ContainerServiceV20141113.DescribeDaemonTaskDefinition`
- CLI: `aws ecs describe-daemon-task-definition`
- boto3: `describe_daemon_task_definition` (client `ecs`)
- IAM actions: `ecs:DescribeDaemonTaskDefinition`
- Read-only

Request (`DescribeDaemonTaskDefinitionRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `daemonTaskDefinition` | string | yes |  | The `family` for the latest `ACTIVE` revision, `family` and `revision` (`family:revision`) for a specific revision in the family, or full Amazon Resource Name (ARN) of the daemon task definition to describe. |

Response (`DescribeDaemonTaskDefinitionResponse`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `daemonTaskDefinition` | [DaemonTaskDefinition](shapes-3.md#daemontaskdefinition) |  | The full daemon task definition description. |

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`ClientException`](shapes-1.md#clientexception), [`InvalidParameterException`](shapes-2.md#invalidparameterexception), [`ServerException`](shapes-3.md#serverexception)

Example from the model (`smithy.api#examples` of `DescribeDaemonTaskDefinition`, lines 10349-10395 of the model file, verbatim): To describe a daemon task definition

```json
          {
            "title": "To describe a daemon task definition",
            "documentation": "This example describes the first revision of the monitoring-agent daemon task definition.",
            "input": {
              "daemonTaskDefinition": "monitoring-agent:1"
            },
            "output": {
              "daemonTaskDefinition": {
                "daemonTaskDefinitionArn": "arn:aws:ecs:us-east-1:123456789012:daemon-task-definition/monitoring-agent:1",
                "family": "monitoring-agent",
                "revision": 1,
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
                    ],
                    "mountPoints": [],
                    "secrets": []
                  }
                ],
                "cpu": "128",
                "memory": "256",
                "executionRoleArn": "arn:aws:iam::123456789012:role/ecsTaskExecutionRole",
                "taskRoleArn": "arn:aws:iam::123456789012:role/ecsDaemonTaskRole",
                "volumes": [],
                "status": "ACTIVE",
                "registeredAt": "2025-03-15T10:30:00.000Z",
                "registeredBy": "arn:aws:iam::123456789012:user/admin"
              }
            }
          }
```

### `DescribeExpressGatewayService`

- Retrieves detailed information about an Express service, including current status, configuration, managed infrastructure, and service revisions.<br>Returns comprehensive service details, active service revisions, ingress paths with endpoints, and managed Amazon Web Services resource status including load balancers and auto-scaling policies.<br>Use the `include` parameter to retrieve additional information such as resource tags.
- HTTP: `POST /` with `X-Amz-Target: AmazonEC2ContainerServiceV20141113.DescribeExpressGatewayService`
- CLI: `aws ecs describe-express-gateway-service`
- boto3: `describe_express_gateway_service` (client `ecs`)
- IAM actions: `ecs:DescribeExpressGatewayService`
- Read-only

Request (`DescribeExpressGatewayServiceRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `serviceArn` | string | yes |  | The Amazon Resource Name (ARN) of the Express service to describe. The ARN uniquely identifies the service within your Amazon Web Services account and region. |
| `include` | list<[ExpressGatewayServiceInclude](shapes-1.md#expressgatewayserviceinclude)> | no |  | Specifies additional information to include in the response. Valid values are `TAGS` to include resource tags associated with the Express service. |

Response (`DescribeExpressGatewayServiceResponse`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `service` | [ECSExpressGatewayService](shapes-3.md#ecsexpressgatewayservice) |  | The full description of the described express service. |

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`ClientException`](shapes-1.md#clientexception), [`ClusterNotFoundException`](shapes-1.md#clusternotfoundexception), [`InvalidParameterException`](shapes-2.md#invalidparameterexception), [`ResourceNotFoundException`](shapes-2.md#resourcenotfoundexception), [`ServerException`](shapes-3.md#serverexception), [`UnsupportedFeatureException`](shapes-3.md#unsupportedfeatureexception)

### `DescribeGateway`

- Describes a gateway, including its configuration, status, and the type-specific infrastructure settings that it uses.
- HTTP: `POST /` with `X-Amz-Target: AmazonEC2ContainerServiceV20141113.DescribeGateway`
- CLI: `aws ecs describe-gateway`
- boto3: `describe_gateway` (client `ecs`)
- IAM actions: `ecs:DescribeGateway`
- Read-only

Request (`DescribeGatewayRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `gateway` | string | yes |  | The name or Amazon Resource Name (ARN) of the gateway to describe. |

Response (`DescribeGatewayResponse`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `gateway` | [Gateway](shapes-3.md#gateway) |  | The details of the gateway. |

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`ClientException`](shapes-1.md#clientexception), [`GatewayNotFoundException`](shapes-2.md#gatewaynotfoundexception), [`InvalidParameterException`](shapes-2.md#invalidparameterexception), [`ServerException`](shapes-3.md#serverexception), [`UnsupportedFeatureException`](shapes-3.md#unsupportedfeatureexception)

Example from the model (`smithy.api#examples` of `DescribeGateway`, lines 10612-10654 of the model file, verbatim): To describe a gateway

```json
          {
            "title": "To describe a gateway",
            "documentation": "This example describes the gateway named my-gateway.",
            "input": {
              "gateway": "my-gateway"
            },
            "output": {
              "gateway": {
                "gatewayArn": "arn:aws:ecs:us-east-1:123456789012:gateway/my-gateway/a1b2c3d4e5f6478890abcdef12345678",
                "name": "my-gateway",
                "status": "ACTIVE",
                "infrastructureRoleArn": "arn:aws:iam::123456789012:role/ecsInfrastructureRole",
                "deletionProtection": true,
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
                    "httpDesync": "defensive",
                    "maxAlbCount": 10,
                    "currentAlbCount": 1
                  }
                },
                "accessType": "PUBLIC",
                "propagateTags": "GATEWAY",
                "tags": [
                  {
                    "key": "team",
                    "value": "web"
                  }
                ],
                "createdAt": "2026-10-20T12:00:00.000Z",
                "updatedAt": "2026-10-20T12:00:00.000Z"
              }
            }
          }
```

### `DescribeGatewayResources`

- Returns the infrastructure that a gateway has created and manages, so that you can follow the traffic path from top-level shared resources, such as load balancers, to the service-specific resources represented as gateway routes. Responses include only the Amazon Resource Names (ARNs) of gateway-managed infrastructure. For the current state of a resource, describe it with the corresponding Amazon Web Services service (Elastic Load Balancing, Amazon EC2, or Amazon Web Services Certificate Manager). The results are paginated.
- HTTP: `POST /` with `X-Amz-Target: AmazonEC2ContainerServiceV20141113.DescribeGatewayResources`
- CLI: `aws ecs describe-gateway-resources`
- boto3: `describe_gateway_resources` (client `ecs`)
- IAM actions: `ecs:DescribeGatewayResources`
- Read-only

Request (`DescribeGatewayResourcesRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `gateway` | string | yes |  | The name or Amazon Resource Name (ARN) of the gateway. |
| `maxResults` | integer | no |  | The maximum number of results that the operation returns in a single page. The maximum value is 20 and the default is 10. |
| `nextToken` | string | no |  | The `nextToken` value returned from a previous paginated request. |

Response (`DescribeGatewayResourcesResponse`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `gatewayResources` | [GatewayResources](shapes-2.md#gatewayresources) |  | The infrastructure resources that the gateway manages, grouped by gateway type. |
| `nextToken` | string |  | The `nextToken` value to include in a future request to retrieve the next page of results. This value is `null` when there are no more results to return. |

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`ClientException`](shapes-1.md#clientexception), [`GatewayNotFoundException`](shapes-2.md#gatewaynotfoundexception), [`InvalidParameterException`](shapes-2.md#invalidparameterexception), [`ServerException`](shapes-3.md#serverexception), [`UnsupportedFeatureException`](shapes-3.md#unsupportedfeatureexception)

Example from the model (`smithy.api#examples` of `DescribeGatewayResources`, lines 10800-10823 of the model file, verbatim): To describe the infrastructure that a gateway manages

```json
          {
            "title": "To describe the infrastructure that a gateway manages",
            "documentation": "This example returns the load balancers, listeners, and gateway routes that the gateway named my-gateway manages.",
            "input": {
              "gateway": "my-gateway"
            },
            "output": {
              "gatewayResources": {
                "gatewayArn": "arn:aws:ecs:us-east-1:123456789012:gateway/my-gateway/a1b2c3d4e5f6478890abcdef12345678",
                "resources": {
                  "hostSharedAlb": [
                    {
                      "loadBalancerArn": "arn:aws:elasticloadbalancing:us-east-1:123456789012:loadbalancer/app/ecs-gateway-alb-1/50dc6c495c0c9188",
                      "listenerArn": "arn:aws:elasticloadbalancing:us-east-1:123456789012:listener/app/ecs-gateway-alb-1/50dc6c495c0c9188/f2f7dc8efc522ab2",
                      "securityGroup": "sg-0123456789abcdef0",
                      "gatewayRouteArns": [
                        "arn:aws:ecs:us-east-1:123456789012:gateway-route/my-gateway/a1b2c3d4e5f6478890abcdef12345678/f0e1d2c3b4a5968778695a4b3c2d1e0f"
                      ]
                    }
                  ]
                }
              }
            }
          }
```

### `DescribeGatewayRoute`

- Describes a gateway route, including its status, the service it routes traffic to, and the service-specific infrastructure, such as target groups and listener rules, that the gateway manages for it.
- HTTP: `POST /` with `X-Amz-Target: AmazonEC2ContainerServiceV20141113.DescribeGatewayRoute`
- CLI: `aws ecs describe-gateway-route`
- boto3: `describe_gateway_route` (client `ecs`)
- IAM actions: `ecs:DescribeGatewayRoute`
- Read-only

Request (`DescribeGatewayRouteRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `gatewayRouteArn` | string | yes |  | The Amazon Resource Name (ARN) of the gateway route to describe. |

Response (`DescribeGatewayRouteResponse`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `gatewayRoute` | [GatewayRoute](shapes-2.md#gatewayroute) |  | The details of the gateway route. |

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`ClientException`](shapes-1.md#clientexception), [`InvalidParameterException`](shapes-2.md#invalidparameterexception), [`ResourceNotFoundException`](shapes-2.md#resourcenotfoundexception), [`ServerException`](shapes-3.md#serverexception), [`UnsupportedFeatureException`](shapes-3.md#unsupportedfeatureexception)

Example from the model (`smithy.api#examples` of `DescribeGatewayRoute`, lines 10939-10976 of the model file, verbatim): To describe a gateway route

```json
          {
            "title": "To describe a gateway route",
            "documentation": "This example describes the specified gateway route, including the service URL and the load balancer resources that the gateway manages for the route.",
            "input": {
              "gatewayRouteArn": "arn:aws:ecs:us-east-1:123456789012:gateway-route/my-gateway/a1b2c3d4e5f6478890abcdef12345678/f0e1d2c3b4a5968778695a4b3c2d1e0f"
            },
            "output": {
              "gatewayRoute": {
                "gatewayRouteArn": "arn:aws:ecs:us-east-1:123456789012:gateway-route/my-gateway/a1b2c3d4e5f6478890abcdef12345678/f0e1d2c3b4a5968778695a4b3c2d1e0f",
                "serviceArn": "arn:aws:ecs:us-east-1:123456789012:service/my-cluster/my-web-service",
                "serviceContainerPortName": "web",
                "status": "ACTIVE",
                "serviceUrl": "https://my-web-service.example.com",
                "resources": {
                  "hostSharedAlb": [
                    {
                      "acmCertificateArn": "arn:aws:acm:us-east-1:123456789012:certificate/12345678-90ab-cdef-1234-567890abcdef",
                      "loadBalancerArn": "arn:aws:elasticloadbalancing:us-east-1:123456789012:loadbalancer/app/ecs-gateway-alb-1/50dc6c495c0c9188",
                      "listenerArn": "arn:aws:elasticloadbalancing:us-east-1:123456789012:listener/app/ecs-gateway-alb-1/50dc6c495c0c9188/f2f7dc8efc522ab2",
                      "listenerRuleArn": "arn:aws:elasticloadbalancing:us-east-1:123456789012:listener-rule/app/ecs-gateway-alb-1/50dc6c495c0c9188/f2f7dc8efc522ab2/9683b2d02a6cabee",
                      "testListenerRuleArns": [
                        "arn:aws:elasticloadbalancing:us-east-1:123456789012:listener-rule/app/ecs-gateway-alb-1/50dc6c495c0c9188/f2f7dc8efc522ab2/9683b2d02a6cc1d2"
                      ],
                      "loadBalancerSecurityGroups": [
                        {
                          "arn": "arn:aws:ec2:us-east-1:123456789012:security-group/sg-0123456789abcdef0",
                          "ruleArns": [
                            "arn:aws:ec2:us-east-1:123456789012:security-group-rule/sgr-0123456789abcdef0"
                          ]
                        }
                      ],
                      "serviceSecurityGroupArn": "arn:aws:ec2:us-east-1:123456789012:security-group/sg-0fedcba9876543210"
                    }
                  ]
                }
              }
            }
          }
```

### `DescribeServiceDeployments`

- Describes one or more of your service deployments.<br>A service deployment happens when you release a software update for the service. For more information, see [View service history using Amazon ECS service deployments](https://docs.aws.amazon.com/AmazonECS/latest/developerguide/service-deployment.html).
- HTTP: `POST /` with `X-Amz-Target: AmazonEC2ContainerServiceV20141113.DescribeServiceDeployments`
- CLI: `aws ecs describe-service-deployments`
- boto3: `describe_service_deployments` (client `ecs`)
- IAM actions: `ecs:DescribeServiceDeployments`
- Read-only

Request (`DescribeServiceDeploymentsRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `serviceDeploymentArns` | list<string> | yes |  | The ARN of the service deployment.<br>You can specify a maximum of 20 ARNs. |

Response (`DescribeServiceDeploymentsResponse`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `serviceDeployments` | list<[ServiceDeployment](shapes-3.md#servicedeployment)> |  | The list of service deployments described. |
| `failures` | list<[Failure](shapes-1.md#failure)> |  | Any failures associated with the call.<br>If you decsribe a deployment with a service revision created before October 25, 2024, the call fails. The failure includes the service revision ARN and the reason set to `MISSING`. |

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`ClientException`](shapes-1.md#clientexception), [`ClusterNotFoundException`](shapes-1.md#clusternotfoundexception), [`InvalidParameterException`](shapes-2.md#invalidparameterexception), [`ServerException`](shapes-3.md#serverexception), [`ServiceNotFoundException`](shapes-3.md#servicenotfoundexception), [`UnsupportedFeatureException`](shapes-3.md#unsupportedfeatureexception)

Example from the model (`smithy.api#examples` of `DescribeServiceDeployments`, lines 11065-11104 of the model file, verbatim): To describe a service deployment 

```json
          {
            "title": "To describe a service deployment ",
            "documentation": "This example describes a service deployment for the service sd-example in the example cluster. ",
            "input": {
              "serviceDeploymentArns": [
                "arn:aws:ecs:us-west-2:123456789012:service-deployment/example/sd-example/NCWGC2ZR-taawPAYrIaU5"
              ]
            },
            "output": {
              "serviceDeployments": [
                {
                  "serviceDeploymentArn": "arn:aws:ecs:us-west-2:123456789012:service-deployment/example/sd-example/NCWGC2ZR-taawPAYrIaU5",
                  "serviceArn": "arn:aws:ecs:us-west-2:123456789012:service/example/sd-example",
                  "clusterArn": "arn:aws:ecs:us-west-2:123456789012:cluster/example",
                  "updatedAt": "2024-09-10T16:49:35.57Z",
                  "targetServiceRevision": {
                    "arn": "arn:aws:ecs:us-west-2:123456789012:service-revision/example/sd-example/4980306466373577095",
                    "requestedTaskCount": 0,
                    "runningTaskCount": 0,
                    "pendingTaskCount": 0
                  },
                  "status": "PENDING",
                  "deploymentConfiguration": {
                    "deploymentCircuitBreaker": {
                      "enable": true,
                      "rollback": true,
                      "resetOnHealthyTask": true,
                      "thresholdConfiguration": {
                        "type": "BOUNDED_PERCENT",
                        "value": 50
                      }
                    },
                    "maximumPercent": 200,
                    "minimumHealthyPercent": 100
                  }
                }
              ],
              "failures": []
            }
          }
```

Example from the model (`smithy.api#examples` of `DescribeServiceDeployments`, lines 11105-11167 of the model file, verbatim): To describe a service deployment with a paused lifecycle hook

```json
          {
            "title": "To describe a service deployment with a paused lifecycle hook",
            "documentation": "This example describes a service deployment that is currently paused at a lifecycle hook. The lifecycleHookDetails field shows the status of the pause hook, including when it will expire and what action will be taken if the timeout is reached.",
            "input": {
              "serviceDeploymentArns": [
                "arn:aws:ecs:us-east-1:123456789012:service-deployment/MyCluster/MyService/r9i43YFjvgF_xlg7m2eJ1r"
              ]
            },
            "output": {
              "serviceDeployments": [
                {
                  "serviceDeploymentArn": "arn:aws:ecs:us-east-1:123456789012:service-deployment/MyCluster/MyService/r9i43YFjvgF_xlg7m2eJ1r",
                  "serviceArn": "arn:aws:ecs:us-east-1:123456789012:service/MyCluster/MyService",
                  "clusterArn": "arn:aws:ecs:us-east-1:123456789012:cluster/MyCluster",
                  "updatedAt": "2026-05-06T16:00:00.000Z",
                  "targetServiceRevision": {
                    "arn": "arn:aws:ecs:us-east-1:123456789012:service-revision/MyCluster/MyService/1234567890123456789",
                    "requestedTaskCount": 2,
                    "runningTaskCount": 1,
                    "pendingTaskCount": 1
                  },
                  "status": "IN_PROGRESS",
                  "lifecycleStage": "POST_PRODUCTION_TRAFFIC_SHIFT",
                  "lifecycleHookDetails": [
                    {
                      "hookId": "ecs-pause-Xk7rT2mP9sLwQn4vB8fYd3hJ6gA1cE5iO0uR_ZpWq",
                      "targetType": "PAUSE",
                      "status": "AWAITING_ACTION",
                      "expiresAt": "2026-05-06T17:00:00.000Z",
                      "timeoutAction": "ROLLBACK"
                    }
                  ],
                  "deploymentConfiguration": {
                    "deploymentCircuitBreaker": {
                      "enable": true,
                      "rollback": true,
                      "resetOnHealthyTask": true,
                      "thresholdConfiguration": {
                        "type": "BOUNDED_PERCENT",
                        "value": 50
                      }
                    },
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
                  }
                }
              ],
              "failures": []
            }
          }
```

### `DescribeServiceRevisions`

- Describes one or more service revisions.<br>A service revision is a version of the service that includes the values for the Amazon ECS resources (for example, task definition) and the environment resources (for example, load balancers, subnets, and security groups). For more information, see [Amazon ECS service revisions](https://docs.aws.amazon.com/AmazonECS/latest/developerguide/service-revision.html).<br>You can't describe a service revision that was created before October 25, 2024.
- HTTP: `POST /` with `X-Amz-Target: AmazonEC2ContainerServiceV20141113.DescribeServiceRevisions`
- CLI: `aws ecs describe-service-revisions`
- boto3: `describe_service_revisions` (client `ecs`)
- IAM actions: `ecs:DescribeServiceRevisions`
- Read-only

Request (`DescribeServiceRevisionsRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `serviceRevisionArns` | list<string> | yes |  | The ARN of the service revision.<br>You can specify a maximum of 20 ARNs.<br>You can call [ListServiceDeployments](https://docs.aws.amazon.com/AmazonECS/latest/APIReference/API_ListServiceDeployments.html) to get the ARNs. |

Response (`DescribeServiceRevisionsResponse`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `serviceRevisions` | list<[ServiceRevision](shapes-4.md#servicerevision)> |  | The list of service revisions described. |
| `failures` | list<[Failure](shapes-1.md#failure)> |  | Any failures associated with the call. |

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`ClientException`](shapes-1.md#clientexception), [`ClusterNotFoundException`](shapes-1.md#clusternotfoundexception), [`InvalidParameterException`](shapes-2.md#invalidparameterexception), [`ServerException`](shapes-3.md#serverexception), [`ServiceNotFoundException`](shapes-3.md#servicenotfoundexception), [`UnsupportedFeatureException`](shapes-3.md#unsupportedfeatureexception)

Example from the model (`smithy.api#examples` of `DescribeServiceRevisions`, lines 11264-11298 of the model file, verbatim): To describe a service revision 

```json
          {
            "title": "To describe a service revision ",
            "documentation": "This example describes a service revision with the specified ARN",
            "input": {
              "serviceRevisionArns": [
                "arn:aws:ecs:us-west-2:123456789012:service-revision/testc/sd1/4980306466373577095"
              ]
            },
            "output": {
              "serviceRevisions": [
                {
                  "serviceRevisionArn": "arn:aws:ecs:us-west-2:123456789012:service-revision/example/sd-example/4980306466373577095",
                  "serviceArn": "arn:aws:ecs:us-west-2:123456789012:service/example/sd-example",
                  "clusterArn": "arn:aws:ecs:us-west-2:123456789012:cluster/example",
                  "taskDefinition": "arn:aws:ecs:us-west-2:123456789012:task-definition/large-ngingx:1",
                  "launchType": "FARGATE",
                  "platformVersion": "1.4.0",
                  "platformFamily": "DockerLinux",
                  "networkConfiguration": {
                    "awsvpcConfiguration": {
                      "subnets": [
                        "subnet-0a4040e73895f04e1"
                      ],
                      "securityGroups": [
                        "sg-09605d60a6bc1b296"
                      ],
                      "assignPublicIp": "ENABLED"
                    }
                  },
                  "createdAt": "2024-09-10T16:49:26.39Z"
                }
              ],
              "failures": []
            }
          }
```

Example from the model (`smithy.api#examples` of `DescribeServiceRevisions`, lines 11299-11333 of the model file, verbatim): To describe a service revision with a monitoring configuration

```json
          {
            "title": "To describe a service revision with a monitoring configuration",
            "documentation": "This example describes a service revision that has a monitoring configuration with 20-second resolution for CPUUtilization and MemoryUtilization CloudWatch metrics.",
            "input": {
              "serviceRevisionArns": [
                "arn:aws:ecs:us-east-1:012345678910:service-revision/default/ecs-monitored-service/8675309012345678901"
              ]
            },
            "output": {
              "serviceRevisions": [
                {
                  "serviceRevisionArn": "arn:aws:ecs:us-east-1:012345678910:service-revision/default/ecs-monitored-service/8675309012345678901",
                  "serviceArn": "arn:aws:ecs:us-east-1:012345678910:service/default/ecs-monitored-service",
                  "clusterArn": "arn:aws:ecs:us-east-1:012345678910:cluster/default",
                  "taskDefinition": "arn:aws:ecs:us-east-1:012345678910:task-definition/my-app:1",
                  "launchType": "FARGATE",
                  "platformVersion": "1.4.0",
                  "platformFamily": "DockerLinux",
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
                  },
                  "createdAt": "2026-06-10T12:00:00.00Z"
                }
              ],
              "failures": []
            }
          }
```

### `DescribeServices`

- Describes the specified services running in your cluster.
- HTTP: `POST /` with `X-Amz-Target: AmazonEC2ContainerServiceV20141113.DescribeServices`
- CLI: `aws ecs describe-services`
- boto3: `describe_services` (client `ecs`)
- IAM actions: `ecs:DescribeServices`
- Read-only

Request (`DescribeServicesRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `cluster` | string | no |  | The short name or full Amazon Resource Name (ARN)the cluster that hosts the service to describe. If you do not specify a cluster, the default cluster is assumed. This parameter is required if the service or services you are describing were launched in any cluster other than the default cluster. |
| `services` | list<string> | yes |  | A list of services to describe. You may specify up to 10 services to describe in a single operation. |
| `include` | list<[ServiceField](shapes-3.md#servicefield)> | no |  | Determines whether you want to see the resource tags for the service. If `TAGS` is specified, the tags are included in the response. If this field is omitted, tags aren't included in the response. |

Response (`DescribeServicesResponse`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `services` | list<[Service](shapes-4.md#service)> |  | The list of services described. |
| `failures` | list<[Failure](shapes-1.md#failure)> |  | Any failures associated with the call. |

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`ClientException`](shapes-1.md#clientexception), [`ClusterNotFoundException`](shapes-1.md#clusternotfoundexception), [`InvalidParameterException`](shapes-2.md#invalidparameterexception), [`ServerException`](shapes-3.md#serverexception)

Example from the model (`smithy.api#examples` of `DescribeServices`, lines 11416-11464 of the model file, verbatim): To describe a service

```json
          {
            "title": "To describe a service",
            "documentation": "This example provides descriptive information about the service named ``ecs-simple-service``.",
            "input": {
              "services": [
                "ecs-simple-service"
              ]
            },
            "output": {
              "failures": [],
              "services": [
                {
                  "clusterArn": "arn:aws:ecs:us-east-1:012345678910:cluster/default",
                  "createdAt": "2016-08-29T16:25:52.130Z",
                  "deploymentConfiguration": {
                    "maximumPercent": 200,
                    "minimumHealthyPercent": 100
                  },
                  "deployments": [
                    {
                      "createdAt": "2016-08-29T16:25:52.130Z",
                      "desiredCount": 1,
                      "id": "ecs-svc/9223370564341623665",
                      "pendingCount": 0,
                      "runningCount": 0,
                      "status": "PRIMARY",
                      "taskDefinition": "arn:aws:ecs:us-east-1:012345678910:task-definition/hello_world:6",
                      "updatedAt": "2016-08-29T16:25:52.130Z"
                    }
                  ],
                  "desiredCount": 1,
                  "events": [
                    {
                      "createdAt": "2016-08-29T16:25:58.520Z",
                      "id": "38c285e5-d335-4b68-8b15-e46dedc8e88d",
                      "message": "(service ecs-simple-service) was unable to place a task because no container instance met all of its requirements. The closest matching (container-instance 3f4de1c5-ffdd-4954-af7e-75b4be0c8841) is already using a port required by your task. For more information, see the Troubleshooting section of the Amazon ECS Developer Guide."
                    }
                  ],
                  "loadBalancers": [],
                  "pendingCount": 0,
                  "runningCount": 0,
                  "serviceArn": "arn:aws:ecs:us-east-1:012345678910:service/default/ecs-simple-service",
                  "serviceName": "ecs-simple-service",
                  "status": "ACTIVE",
                  "taskDefinition": "arn:aws:ecs:us-east-1:012345678910:task-definition/default/hello_world:6"
                }
              ]
            }
          }
```

Example from the model (`smithy.api#examples` of `DescribeServices`, lines 11465-11520 of the model file, verbatim): To describe a service with a pause lifecycle hook

```json
          {
            "title": "To describe a service with a pause lifecycle hook",
            "documentation": "This example provides descriptive information about the service ``ecs-service-with-pause-hook``, which is configured with a pause lifecycle hook in its deployment configuration.",
            "input": {
              "services": [
                "ecs-service-with-pause-hook"
              ]
            },
            "output": {
              "failures": [],
              "services": [
                {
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
                      "id": "ecs-svc/9223370564341623665",
                      "pendingCount": 0,
                      "runningCount": 2,
                      "status": "PRIMARY",
                      "taskDefinition": "arn:aws:ecs:us-east-1:012345678910:task-definition/ecs-demo:1",
                      "updatedAt": "2026-05-06T16:00:00.000Z"
                    }
                  ],
                  "desiredCount": 2,
                  "events": [],
                  "loadBalancers": [],
                  "pendingCount": 0,
                  "runningCount": 2,
                  "serviceArn": "arn:aws:ecs:us-east-1:012345678910:service/default/ecs-service-with-pause-hook",
                  "serviceName": "ecs-service-with-pause-hook",
                  "status": "ACTIVE",
                  "taskDefinition": "arn:aws:ecs:us-east-1:012345678910:task-definition/ecs-demo:1"
                }
              ]
            }
          }
```

### `DescribeTaskDefinition`

- Describes a task definition. You can specify a `family` and `revision` to find information about a specific task definition, or you can simply specify the family to find the latest `ACTIVE` revision in that family.<br>Note:<br>You can only describe `INACTIVE` task definitions while an active task or service references them.
- HTTP: `POST /` with `X-Amz-Target: AmazonEC2ContainerServiceV20141113.DescribeTaskDefinition`
- CLI: `aws ecs describe-task-definition`
- boto3: `describe_task_definition` (client `ecs`)
- IAM actions: `ecs:DescribeTaskDefinition`
- Read-only

Request (`DescribeTaskDefinitionRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `taskDefinition` | string | yes |  | The `family` for the latest `ACTIVE` revision, `family` and `revision` (`family:revision`) for a specific revision in the family, or full Amazon Resource Name (ARN) of the task definition to describe. |
| `include` | list<[TaskDefinitionField](shapes-3.md#taskdefinitionfield)> | no |  | Determines whether to see the resource tags for the task definition. If `TAGS` is specified, the tags are included in the response. If this field is omitted, tags aren't included in the response. |

Response (`DescribeTaskDefinitionResponse`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `taskDefinition` | [TaskDefinition](shapes-4.md#taskdefinition) |  | The full task definition description. |
| `tags` | list<[Tag](shapes-3.md#tag)> | length 0..50 | The metadata that's applied to the task definition to help you categorize and organize them. Each tag consists of a key and an optional value. You define both.<br>The following basic restrictions apply to tags:<br>- Maximum number of tags per resource - 50<br>- For each resource, each tag key must be unique, and each tag key can have only one value.<br>- Maximum key length - 128 Unicode characters in UTF-8<br>- Maximum value length - 256 Unicode characters in UTF-8<br>- If your tagging schema is used across multiple services and resources, remember that other services may have restrictions on allowed characters. Generally allowed characters are: letters, numbers, and spaces representable in UTF-8, and the following characters: + - = . \_ : / @.<br>- Tag keys and values are case-sensitive.<br>- Do not use `aws:`, `AWS:`, or any upper or lowercase combination of such as a prefix for either keys or values as it is reserved for Amazon Web Services use. You cannot edit or delete tag keys or values with this prefix. Tags with this prefix do not count against your tags per resource limit. |

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`ClientException`](shapes-1.md#clientexception), [`InvalidParameterException`](shapes-2.md#invalidparameterexception), [`ServerException`](shapes-3.md#serverexception)

Example from the model (`smithy.api#examples` of `DescribeTaskDefinition`, lines 11679-11730 of the model file, verbatim): To describe a task definition

```json
          {
            "title": "To describe a task definition",
            "documentation": "This example provides a description of the specified task definition.",
            "input": {
              "taskDefinition": "hello_world:8"
            },
            "output": {
              "taskDefinition": {
                "family": "hello_world",
                "taskDefinitionArn": "arn:aws:ecs:us-east-1:<aws_account_id>:task-definition/hello_world:8",
                "containerDefinitions": [
                  {
                    "mountPoints": [],
                    "name": "wordpress",
                    "links": [
                      "mysql"
                    ],
                    "image": "wordpress",
                    "cpu": 10,
                    "environment": [],
                    "memory": 500,
                    "portMappings": [
                      {
                        "containerPort": 80,
                        "hostPort": 80
                      }
                    ],
                    "essential": true,
                    "volumesFrom": []
                  },
                  {
                    "mountPoints": [],
                    "name": "mysql",
                    "image": "mysql",
                    "cpu": 10,
                    "environment": [
                      {
                        "name": "MYSQL_ROOT_PASSWORD",
                        "value": "password"
                      }
                    ],
                    "memory": 500,
                    "portMappings": [],
                    "volumesFrom": [],
                    "essential": true
                  }
                ],
                "volumes": [],
                "revision": 8
              }
            }
          }
```

### `DescribeTaskSets`

- Describes the task sets in the specified cluster and service. This is used when a service uses the `EXTERNAL` deployment controller type. For more information, see [Amazon ECS Deployment Types](https://docs.aws.amazon.com/AmazonECS/latest/developerguide/deployment-types.html) in the Amazon Elastic Container Service Developer Guide.
- HTTP: `POST /` with `X-Amz-Target: AmazonEC2ContainerServiceV20141113.DescribeTaskSets`
- CLI: `aws ecs describe-task-sets`
- boto3: `describe_task_sets` (client `ecs`)
- IAM actions: `ecs:DescribeTaskSets`
- Read-only

Request (`DescribeTaskSetsRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `cluster` | string | yes |  | The short name or full Amazon Resource Name (ARN) of the cluster that hosts the service that the task sets exist in. |
| `service` | string | yes |  | The short name or full Amazon Resource Name (ARN) of the service that the task sets exist in. |
| `taskSets` | list<string> | no |  | The ID or full Amazon Resource Name (ARN) of task sets to describe. |
| `include` | list<[TaskSetField](shapes-3.md#tasksetfield)> | no |  | Specifies whether to see the resource tags for the task set. If `TAGS` is specified, the tags are included in the response. If this field is omitted, tags aren't included in the response. |

Response (`DescribeTaskSetsResponse`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `taskSets` | list<[TaskSet](shapes-3.md#taskset)> |  | The list of task sets described. |
| `failures` | list<[Failure](shapes-1.md#failure)> |  | Any failures associated with the call. |

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`ClientException`](shapes-1.md#clientexception), [`ClusterNotFoundException`](shapes-1.md#clusternotfoundexception), [`InvalidParameterException`](shapes-2.md#invalidparameterexception), [`ServerException`](shapes-3.md#serverexception), [`ServiceNotActiveException`](shapes-3.md#servicenotactiveexception), [`ServiceNotFoundException`](shapes-3.md#servicenotfoundexception), [`UnsupportedFeatureException`](shapes-3.md#unsupportedfeatureexception)

Example from the model (`smithy.api#examples` of `DescribeTaskSets`, lines 11829-11875 of the model file, verbatim): To describe a task set 

```json
          {
            "title": "To describe a task set ",
            "documentation": "This example describes a task set in service MyService that uses an EXTERNAL deployment controller. ",
            "input": {
              "cluster": "MyCluster",
              "service": "MyService",
              "taskSets": [
                "arn:aws:ecs:us-west-2:123456789012:task-set/MyCluster/MyService/ecs-svc/1234567890123456789"
              ]
            },
            "output": {
              "taskSets": [
                {
                  "id": "ecs-svc/1234567890123456789",
                  "taskSetArn": "arn:aws:ecs:us-west-2:123456789012:task-set/MyCluster/MyService/ecs-svc/1234567890123456789",
                  "status": "ACTIVE",
                  "taskDefinition": "arn:aws:ecs:us-west-2:123456789012:task-definition/sample-fargate:2",
                  "computedDesiredCount": 0,
                  "pendingCount": 0,
                  "runningCount": 0,
                  "createdAt": 1557207715.195,
                  "updatedAt": 1557207740.014,
                  "launchType": "EC2",
                  "networkConfiguration": {
                    "awsvpcConfiguration": {
                      "subnets": [
                        "subnet-12344321"
                      ],
                      "securityGroups": [
                        "sg-1234431"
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
                  "stabilityStatus": "STEADY_STATE",
                  "stabilityStatusAt": 1557207740.014
                }
              ],
              "failures": []
            }
          }
```

### `DescribeTasks`

- Describes a specified task or tasks.<br>Currently, stopped tasks appear in the returned results for at least one hour.<br>If you have tasks with tags, and then delete the cluster, the tagged tasks are returned in the response. If you create a new cluster with the same name as the deleted cluster, the tagged tasks are not included in the response.
- HTTP: `POST /` with `X-Amz-Target: AmazonEC2ContainerServiceV20141113.DescribeTasks`
- CLI: `aws ecs describe-tasks`
- boto3: `describe_tasks` (client `ecs`)
- IAM actions: `ecs:DescribeTasks`
- Read-only

Request (`DescribeTasksRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `cluster` | string | no |  | The short name or full Amazon Resource Name (ARN) of the cluster that hosts the task or tasks to describe. If you do not specify a cluster, the default cluster is assumed. |
| `tasks` | list<string> | yes |  | A list of up to 100 task IDs or full ARN entries. |
| `include` | list<[TaskField](shapes-3.md#taskfield)> | no |  | Specifies whether you want to see the resource tags for the task. If `TAGS` is specified, the tags are included in the response. If this field is omitted, tags aren't included in the response. |

Response (`DescribeTasksResponse`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `tasks` | list<[Task](shapes-3.md#task)> |  | The list of tasks. |
| `failures` | list<[Failure](shapes-1.md#failure)> |  | Any failures associated with the call. |

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`ClientException`](shapes-1.md#clientexception), [`ClusterNotFoundException`](shapes-1.md#clusternotfoundexception), [`InvalidParameterException`](shapes-2.md#invalidparameterexception), [`ServerException`](shapes-3.md#serverexception)

Example from the model (`smithy.api#examples` of `DescribeTasks`, lines 11977-12021 of the model file, verbatim): To describe a task

```json
          {
            "title": "To describe a task",
            "documentation": "This example provides a description of the specified task, using the task UUID as an identifier.",
            "input": {
              "tasks": [
                "c5cba4eb-5dad-405e-96db-71ef8eefe6a8"
              ]
            },
            "output": {
              "failures": [],
              "tasks": [
                {
                  "taskArn": "arn:aws:ecs:<region>:<aws_account_id>:task/default/c5cba4eb-5dad-405e-96db-71ef8eefe6a8",
                  "overrides": {
                    "containerOverrides": [
                      {
                        "name": "ecs-demo"
                      }
                    ]
                  },
                  "lastStatus": "RUNNING",
                  "containerInstanceArn": "arn:aws:ecs:<region>:<aws_account_id>:container-instance/default/18f9eda5-27d7-4c19-b133-45adc516e8fb",
                  "clusterArn": "arn:aws:ecs:<region>:<aws_account_id>:cluster/default",
                  "desiredStatus": "RUNNING",
                  "taskDefinitionArn": "arn:aws:ecs:<region>:<aws_account_id>:task-definition/amazon-ecs-sample:1",
                  "startedBy": "ecs-svc/9223370608528463088",
                  "containers": [
                    {
                      "containerArn": "arn:aws:ecs:<region>:<aws_account_id>:container/7c01765b-c588-45b3-8290-4ba38bd6c5a6",
                      "taskArn": "arn:aws:ecs:<region>:<aws_account_id>:task/default/c5cba4eb-5dad-405e-96db-71ef8eefe6a8",
                      "lastStatus": "RUNNING",
                      "name": "ecs-demo",
                      "networkBindings": [
                        {
                          "bindIP": "0.0.0.0",
                          "containerPort": 80,
                          "hostPort": 80
                        }
                      ]
                    }
                  ]
                }
              ]
            }
          }
```

### `DisassociateGatewayFromCluster`

- Removes the association between a gateway and an Amazon ECS cluster. The association remains in the `DISASSOCIATING` state until you remove all of the gateway routes for the cluster by updating the associated services. You can use `ListGatewayRoutes` with a cluster filter to determine which routes are preventing disassociation. No infrastructure changes are made until the affected services are updated.
- HTTP: `POST /` with `X-Amz-Target: AmazonEC2ContainerServiceV20141113.DisassociateGatewayFromCluster`
- CLI: `aws ecs disassociate-gateway-from-cluster`
- boto3: `disassociate_gateway_from_cluster` (client `ecs`)
- IAM actions: `ecs:DisassociateGatewayFromCluster`

Request (`DisassociateGatewayFromClusterRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `gateway` | string | yes |  | The name or Amazon Resource Name (ARN) of the gateway to disassociate. |
| `cluster` | string | yes |  | The name or Amazon Resource Name (ARN) of the cluster to disassociate the gateway from. |

Response (`DisassociateGatewayFromClusterResponse`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `gatewayArn` | string |  | The Amazon Resource Name (ARN) of the gateway. |
| `clusterArn` | string |  | The Amazon Resource Name (ARN) of the cluster. |
| `status` | [GatewayClusterAssociationStatus](shapes-1.md#gatewayclusterassociationstatus) |  | The status of the association. After a successful request, the status is `DISASSOCIATING` until all routes are removed, after which the association is deleted. |

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`ClientException`](shapes-1.md#clientexception), [`ClusterNotFoundException`](shapes-1.md#clusternotfoundexception), [`GatewayNotFoundException`](shapes-2.md#gatewaynotfoundexception), [`InvalidParameterException`](shapes-2.md#invalidparameterexception), [`ResourceNotFoundException`](shapes-2.md#resourcenotfoundexception), [`ServerException`](shapes-3.md#serverexception), [`UnsupportedFeatureException`](shapes-3.md#unsupportedfeatureexception)

Example from the model (`smithy.api#examples` of `DisassociateGatewayFromCluster`, lines 12267-12279 of the model file, verbatim): To disassociate a gateway from a cluster

```json
          {
            "title": "To disassociate a gateway from a cluster",
            "documentation": "This example removes the association between the gateway named my-gateway and the cluster named my-cluster. The association remains in the DISASSOCIATING state until all gateway routes for the cluster are removed.",
            "input": {
              "gateway": "my-gateway",
              "cluster": "my-cluster"
            },
            "output": {
              "gatewayArn": "arn:aws:ecs:us-east-1:123456789012:gateway/my-gateway/a1b2c3d4e5f6478890abcdef12345678",
              "clusterArn": "arn:aws:ecs:us-east-1:123456789012:cluster/my-cluster",
              "status": "DISASSOCIATING"
            }
          }
```

### `DiscoverPollEndpoint`

- Note:<br>This action is only used by the Amazon ECS agent, and it is not intended for use outside of the agent.<br>Returns an endpoint for the Amazon ECS agent to poll for updates.
- HTTP: `POST /` with `X-Amz-Target: AmazonEC2ContainerServiceV20141113.DiscoverPollEndpoint`
- CLI: `aws ecs discover-poll-endpoint`
- boto3: `discover_poll_endpoint` (client `ecs`)
- IAM actions: `ecs:DiscoverPollEndpoint`

Request (`DiscoverPollEndpointRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `containerInstance` | string | no |  | The container instance ID or full ARN of the container instance. For more information about the ARN format, see [Amazon Resource Name (ARN)](https://docs.aws.amazon.com/AmazonECS/latest/developerguide/ecs-account-settings.html#ecs-resource-ids) in the Amazon ECS Developer Guide. |
| `cluster` | string | no |  | The short name or full Amazon Resource Name (ARN) of the cluster that the container instance belongs to. |

Response (`DiscoverPollEndpointResponse`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `endpoint` | string |  | The endpoint for the Amazon ECS agent to poll. |
| `telemetryEndpoint` | string |  | The telemetry endpoint for the Amazon ECS agent. |
| `serviceConnectEndpoint` | string |  | The endpoint for the Amazon ECS agent to poll for Service Connect configuration. For more information, see [Service Connect](https://docs.aws.amazon.com/AmazonECS/latest/developerguide/service-connect.html) in the Amazon Elastic Container Service Developer Guide. |

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`ClientException`](shapes-1.md#clientexception), [`InvalidParameterException`](shapes-2.md#invalidparameterexception), [`ServerException`](shapes-3.md#serverexception)

## Notes

- Source: https://github.com/aws/api-models-aws/blob/5f67801665323ce243c208079783ed895324e99a/models/ecs/service/2014-11-13/ecs-2014-11-13.json (api-models-aws commit `5f67801665323ce243c208079783ed895324e99a`, 2026-11-30). Generated from the Smithy JSON AST; descriptions are the model's `smithy.api#documentation` converted from HTML (paragraphs and list items joined with `<br>`).
- Source: https://docs.aws.amazon.com/service-authorization/latest/reference/list_ecs.html (Service Authorization Reference, retrieved 2026-12-01 as the Markdown twin https://docs.aws.amazon.com/service-authorization/latest/reference/full.md; CC BY-SA 4.0). IAM actions are the "IAM action" entries of the operation in the section "API operations defined by ..."; "not listed" means the documentation does not map the operation.
- Source: https://github.com/boto/botocore/blob/ba3471b9469e977642d72aea8df476b4dd26b2d1/botocore/data/ecs/2014-11-13/service-2.json (botocore 1.44.15: tag object `5fcd9d76a0711fdd02f93b0a402971921fdc2d9d`, commit `ba3471b9469e977642d72aea8df476b4dd26b2d1`; Apache-2.0). boto3 method names are botocore's `xform_name(operation, "_")` for operations present in that file.
- Not published: none for this service. The Service Authorization Reference JSON is used only for a local cross-check (it states no license); it maps no operation that the documentation leaves unmapped.
- Source: https://docs.aws.amazon.com/cli/latest/reference/ecs/index.html (AWS CLI v2 command reference 2.42.7, retrieved 2026-12-01). CLI commands are shown only when the reference lists them.
- Adapted from the model: in the verbatim `smithy.api#examples` excerpts, the trailing comma that separates list elements in the model is dropped from the last line of each fence so that each fence parses as JSON.

## Related

- [README](README.md)
