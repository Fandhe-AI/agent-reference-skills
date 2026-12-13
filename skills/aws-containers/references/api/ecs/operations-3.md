---
source: https://github.com/aws/api-models-aws/blob/5f67801665323ce243c208079783ed895324e99a/models/ecs/service/2014-11-13/ecs-2014-11-13.json
---

# Amazon EC2 Container Service operations (ecs) (part 3/5)

## Signature / Usage

Operations of `ecs` (sdkId `ECS`, protocol `awsJson1_1`), from the Smithy model. Nested types link to `shapes-N.md`.

## Options / Props

### `ExecuteCommand`

- Runs a command remotely on a container within a task.<br>If you use a condition key in your IAM policy to refine the conditions for the policy statement, for example limit the actions to a specific cluster, you receive an `AccessDeniedException` when there is a mismatch between the condition key value and the corresponding parameter value.<br>For information about required permissions and considerations, see [Using Amazon ECS Exec for debugging](https://docs.aws.amazon.com/AmazonECS/latest/developerguide/ecs-exec.html) in the Amazon ECS Developer Guide.
- HTTP: `POST /` with `X-Amz-Target: AmazonEC2ContainerServiceV20141113.ExecuteCommand`
- CLI: `aws ecs execute-command`
- boto3: `execute_command` (client `ecs`)
- IAM actions: `ecs:ExecuteCommand`

Request (`ExecuteCommandRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `cluster` | string | no |  | The Amazon Resource Name (ARN) or short name of the cluster the task is running in. If you do not specify a cluster, the default cluster is assumed. |
| `container` | string | no |  | The name of the container to execute the command on. A container name only needs to be specified for tasks containing multiple containers. |
| `command` | string | yes |  | The command to run on the container. |
| `interactive` | boolean | yes | model default `false` | Use this flag to run your command in interactive mode. |
| `task` | string | yes |  | The Amazon Resource Name (ARN) or ID of the task the container is part of. |

Response (`ExecuteCommandResponse`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `clusterArn` | string |  | The Amazon Resource Name (ARN) of the cluster. |
| `containerArn` | string |  | The Amazon Resource Name (ARN) of the container. |
| `containerName` | string |  | The name of the container. |
| `interactive` | boolean | model default `false` | Determines whether the execute command session is running in interactive mode. Amazon ECS only supports initiating interactive sessions, so you must specify `true` for this value. |
| `session` | [Session](shapes-3.md#session) |  | The details of the SSM session that was created for this instance of execute-command. |
| `taskArn` | string |  | The Amazon Resource Name (ARN) of the task. |

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`ClientException`](shapes-1.md#clientexception), [`ClusterNotFoundException`](shapes-1.md#clusternotfoundexception), [`InvalidParameterException`](shapes-2.md#invalidparameterexception), [`ServerException`](shapes-3.md#serverexception), [`TargetNotConnectedException`](shapes-3.md#targetnotconnectedexception)

Example from the model (`smithy.api#examples` of `ExecuteCommand`, lines 12912-12934 of the model file, verbatim): To run a command remotely on a container in a task

```json
          {
            "title": "To run a command remotely on a container in a task",
            "documentation": "This example runs an interactive /bin/sh command on a container MyContainer. ",
            "input": {
              "cluster": "MyCluster",
              "container": "MyContainer",
              "command": "/bin/sh",
              "interactive": true,
              "task": "arn:aws:ecs:us-east-1:123456789012:task/MyCluster/d789e94343414c25b9f6bd59eEXAMPLE"
            },
            "output": {
              "clusterArn": "arn:aws:ecs:us-east-1:123456789012:cluster/MyCluster",
              "containerArn": "arn:aws:ecs:us-east-1:123456789012:container/MyCluster/d789e94343414c25b9f6bd59eEXAMPLE/43ba4b77-37f7-4a41-b923-69d4abEXAMPLE",
              "containerName": "MyContainer",
              "interactive": true,
              "session": {
                "sessionId": "ecs-execute-command-794nnsxobsg4p2hiur6gxu9a9e",
                "streamUrl": "wss://ssmmessages.us-east-1.amazonaws.com/v1/data-channel/ecs-execute-command-794nnsxobsg4p2hiur6gxu9a9e?role=publish_subscribe&cell-number=AAEAAfiZG4oybxqsYj3Zhm15s4J0W1k7d9nxVRenNO8Kl5nzAAAAAGdbWGl479/y/4IrTWPadUic3eBrMu3vmB7aPvI+s12lbpDc142y1KZy",
                "tokenValue": "AAEAAcVb7ww10N9aNUI5Cl7K7DbHjbD2Ed4Mw6uaGYIc+UFNAAAAAGdbWGmMDaPbGfDkzrVIhyKEsc4CPT2hcToPU6yzlddPm7rRZvYQtpaAgsvQdjbCAd9OB6ohtDYfqZI9gzMqLKegXq0E+KbDcGPnQVODFNHmQxnR1BvC6vNcHqh6HAJuKnQD7RSYx/J5bfYNHj4hCYHuN0HNcueSDOOTRB/MBt5DBDY7Djv2uzs9FD0N1kcsGljZkZWLuPTVKHHyrU3zh0awfrFFC3RXvgaUCBnloIIvZeq2CjTesxn9JJS+3N4I0DVxfkHdWWBbBY/5+wH82JVTJpqN3yOAt74u/W7TvYBd7Xu2lQbvtpuAnEszl++bFG2ZoV3dfnmBkSnfD/qV1FJcEskbxUHKgmqe0Paouv4zwrQKNfWYfcv9xkWskqcExh07IeaxZz1tp/WegZ5D76sD6xYeuH+35TMNXMoY7oudLgxIXsA7b39ElM7orGi4Jy3W2tLyuNIvDoI2JI6ww4tYdEjYZnld9rhKwV9rDHk1Z8wjHMs++3BIkHrFQRsv7BFUWlZ9lyqO9GWlXeBe7dQtOeFNahBuJUE9z/xLHJn1x13VkdROKqUVHTJrT4sXAnI5roWiGPoQPVY7aHVYJnwjSxrPRWJBsgyHiVN3dAWTmeVMjp0VbOiJaLlpBI+AUWs8OeVRzuJSZ+1alETpK7Ukag7ma9K4lxq/N7IxYo2ub0cG/bvX42zQqdJAW+9St9sQ1QMaMvkSq1tdbLoOuY0QjN7JrkuKLFQA5bhs+o1YwItzIp7bNrzQ9Z9IN51qoGL5HDXQzi1kNFfYtAryhwt6BgtQU9Z0k+RpE+V5G+V68E0MMUvb313f0nRBYj1u5VKonWb708wADPbUU+s7nvbWuD5oLp1Z6A4iqI9Om0R4RrFASj/7fVY7r3raNXcIYA="
              },
              "taskArn": "arn:aws:ecs:us-east-1:123456789012:task/MyCluster/d789e94343414c25b9f6bd59eEXAMPLE"
            }
          }
```

### `GetTaskProtection`

- Retrieves the protection status of tasks in an Amazon ECS service.
- HTTP: `POST /` with `X-Amz-Target: AmazonEC2ContainerServiceV20141113.GetTaskProtection`
- CLI: `aws ecs get-task-protection`
- boto3: `get_task_protection` (client `ecs`)
- IAM actions: `ecs:GetTaskProtection`
- Read-only

Request (`GetTaskProtectionRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `cluster` | string | yes |  | The short name or full Amazon Resource Name (ARN) of the cluster that hosts the service that the task sets exist in. |
| `tasks` | list<string> | no |  | A list of up to 100 task IDs or full ARN entries. |

Response (`GetTaskProtectionResponse`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `protectedTasks` | list<[ProtectedTask](shapes-2.md#protectedtask)> |  | A list of tasks with the following information.<br>- `taskArn`: The task ARN.<br>- `protectionEnabled`: The protection status of the task. If scale-in protection is turned on for a task, the value is `true`. Otherwise, it is `false`.<br>- `expirationDate`: The epoch time when protection for the task will expire. |
| `failures` | list<[Failure](shapes-1.md#failure)> |  | Any failures associated with the call. |

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`ClientException`](shapes-1.md#clientexception), [`ClusterNotFoundException`](shapes-1.md#clusternotfoundexception), [`InvalidParameterException`](shapes-2.md#invalidparameterexception), [`ResourceNotFoundException`](shapes-2.md#resourcenotfoundexception), [`ServerException`](shapes-3.md#serverexception), [`UnsupportedFeatureException`](shapes-3.md#unsupportedfeatureexception)

Example from the model (`smithy.api#examples` of `GetTaskProtection`, lines 14910-14929 of the model file, verbatim): To get the protection status of a task

```json
          {
            "title": "To get the protection status of a task",
            "documentation": "In this example, we get the protection status for a single task.",
            "input": {
              "cluster": "test-task-protection",
              "tasks": [
                "b8b1cf532d0e46ba8d44a40d1de16772"
              ]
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
          }
```

### `ListAccountSettings`

- Lists the account settings for a specified principal.
- HTTP: `POST /` with `X-Amz-Target: AmazonEC2ContainerServiceV20141113.ListAccountSettings`
- CLI: `aws ecs list-account-settings`
- boto3: `list_account_settings` (client `ecs`)
- IAM actions: `ecs:ListAccountSettings`
- Paginated: inputToken `nextToken`, outputToken `nextToken`, items `settings`, pageSize `maxResults`
- Read-only

Request (`ListAccountSettingsRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `name` | [SettingName](shapes-3.md#settingname) | no |  | The name of the account setting you want to list the settings for. |
| `value` | string | no |  | The value of the account settings to filter results with. You must also specify an account setting name to use this parameter. |
| `principalArn` | string | no |  | The ARN of the principal, which can be a user, role, or the root user. If this field is omitted, the account settings are listed only for the authenticated user.<br>In order to use this parameter, you must be the root user, or the principal.<br>Note:<br>Federated users assume the account setting of the root user and can't have explicit account settings set for them. |
| `effectiveSettings` | boolean | no | model default `false` | Determines whether to return the effective settings. If `true`, the account settings for the root user or the default setting for the `principalArn` are returned. If `false`, the account settings for the `principalArn` are returned if they're set. Otherwise, no account settings are returned. |
| `nextToken` | string | no |  | The `nextToken` value returned from a `ListAccountSettings` request indicating that more results are available to fulfill the request and further calls will be needed. If `maxResults` was provided, it's possible the number of results to be fewer than `maxResults`.<br>Note:<br>This token should be treated as an opaque identifier that is only used to retrieve the next items in a list and not for other programmatic purposes. |
| `maxResults` | integer | no | model default `0` | The maximum number of account setting results returned by `ListAccountSettings` in paginated output. When this parameter is used, `ListAccountSettings` only returns `maxResults` results in a single page along with a `nextToken` response element. The remaining results of the initial request can be seen by sending another `ListAccountSettings` request with the returned `nextToken` value. This value can be between 1 and 10. If this parameter isn't used, then `ListAccountSettings` returns up to 10 results and a `nextToken` value if applicable. |

Response (`ListAccountSettingsResponse`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `settings` | list<[Setting](shapes-3.md#setting)> |  | The account settings for the resource. |
| `nextToken` | string |  | The `nextToken` value to include in a future `ListAccountSettings` request. When the results of a `ListAccountSettings` request exceed `maxResults`, this value can be used to retrieve the next page of results. This value is `null` when there are no more results to return. |

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`ClientException`](shapes-1.md#clientexception), [`InvalidParameterException`](shapes-2.md#invalidparameterexception), [`ServerException`](shapes-3.md#serverexception)

Example from the model (`smithy.api#examples` of `ListAccountSettings`, lines 16039-16064 of the model file, verbatim): To view your effective account settings

```json
          {
            "title": "To view your effective account settings",
            "documentation": "This example displays the effective account settings for your account.",
            "input": {
              "effectiveSettings": true
            },
            "output": {
              "settings": [
                {
                  "name": "containerInstanceLongArnFormat",
                  "value": "disabled",
                  "principalArn": "arn:aws:iam::<aws_account_id>:user/principalName"
                },
                {
                  "name": "serviceLongArnFormat",
                  "value": "enabled",
                  "principalArn": "arn:aws:iam::<aws_account_id>:user/principalName"
                },
                {
                  "name": "taskLongArnFormat",
                  "value": "disabled",
                  "principalArn": "arn:aws:iam::<aws_account_id>:user/principalName"
                }
              ]
            }
          },
```

Example from the model (`smithy.api#examples` of `ListAccountSettings`, lines 16065-16091 of the model file, verbatim): To view the effective account settings for a specific IAM user or IAM role

```json
          {
            "title": "To view the effective account settings for a specific IAM user or IAM role",
            "documentation": "This example displays the effective account settings for the specified user or role.",
            "input": {
              "effectiveSettings": true,
              "principalArn": "arn:aws:iam::<aws_account_id>:user/principalName"
            },
            "output": {
              "settings": [
                {
                  "name": "containerInstanceLongArnFormat",
                  "value": "disabled",
                  "principalArn": "arn:aws:iam::<aws_account_id>:user/principalName"
                },
                {
                  "name": "serviceLongArnFormat",
                  "value": "enabled",
                  "principalArn": "arn:aws:iam::<aws_account_id>:user/principalName"
                },
                {
                  "name": "taskLongArnFormat",
                  "value": "disabled",
                  "principalArn": "arn:aws:iam::<aws_account_id>:user/principalName"
                }
              ]
            }
          }
```

### `ListAttributes`

- Lists the attributes for Amazon ECS resources within a specified target type and cluster. When you specify a target type and cluster, `ListAttributes` returns a list of attribute objects, one for each attribute on each resource. You can filter the list of results to a single attribute name to only return results that have that name. You can also filter the results by attribute name and value. You can do this, for example, to see which container instances in a cluster are running a Linux AMI (`ecs.os-type=linux`).
- HTTP: `POST /` with `X-Amz-Target: AmazonEC2ContainerServiceV20141113.ListAttributes`
- CLI: `aws ecs list-attributes`
- boto3: `list_attributes` (client `ecs`)
- IAM actions: `ecs:ListAttributes`
- Paginated: inputToken `nextToken`, outputToken `nextToken`, items `attributes`, pageSize `maxResults`
- Read-only

Request (`ListAttributesRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `cluster` | string | no |  | The short name or full Amazon Resource Name (ARN) of the cluster to list attributes. If you do not specify a cluster, the default cluster is assumed. |
| `targetType` | [TargetType](shapes-3.md#targettype) | yes |  | The type of the target to list attributes with. |
| `attributeName` | string | no |  | The name of the attribute to filter the results with. |
| `attributeValue` | string | no |  | The value of the attribute to filter results with. You must also specify an attribute name to use this parameter. |
| `nextToken` | string | no |  | The `nextToken` value returned from a `ListAttributes` request indicating that more results are available to fulfill the request and further calls are needed. If `maxResults` was provided, it's possible the number of results to be fewer than `maxResults`.<br>Note:<br>This token should be treated as an opaque identifier that is only used to retrieve the next items in a list and not for other programmatic purposes. |
| `maxResults` | integer | no |  | The maximum number of cluster results that `ListAttributes` returned in paginated output. When this parameter is used, `ListAttributes` only returns `maxResults` results in a single page along with a `nextToken` response element. The remaining results of the initial request can be seen by sending another `ListAttributes` request with the returned `nextToken` value. This value can be between 1 and 100. If this parameter isn't used, then `ListAttributes` returns up to 100 results and a `nextToken` value if applicable. |

Response (`ListAttributesResponse`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `attributes` | list<[Attribute](shapes-3.md#attribute)> |  | A list of attribute objects that meet the criteria of the request. |
| `nextToken` | string |  | The `nextToken` value to include in a future `ListAttributes` request. When the results of a `ListAttributes` request exceed `maxResults`, this value can be used to retrieve the next page of results. This value is `null` when there are no more results to return. |

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`ClientException`](shapes-1.md#clientexception), [`ClusterNotFoundException`](shapes-1.md#clusternotfoundexception), [`InvalidParameterException`](shapes-2.md#invalidparameterexception), [`ServerException`](shapes-3.md#serverexception)

Example from the model (`smithy.api#examples` of `ListAttributes`, lines 16209-16227 of the model file, verbatim): To list container instances that have a specific attribute

```json
          {
            "title": "To list container instances that have a specific attribute",
            "documentation": "This example lists attributes for a container instance with the attribute \"stack\" equal to the value \"production\".",
            "input": {
              "cluster": "MyCluster",
              "targetType": "container-instance",
              "attributeName": "stack",
              "attributeValue": "production"
            },
            "output": {
              "attributes": [
                {
                  "name": "stack",
                  "targetId": "arn:aws:ecs:us-west-2:123456789012:container-instance/1c3be8ed-df30-47b4-8f1e-6e68ebd01f34",
                  "value": "production"
                }
              ]
            }
          }
```

### `ListClusters`

- Returns a list of existing clusters.
- HTTP: `POST /` with `X-Amz-Target: AmazonEC2ContainerServiceV20141113.ListClusters`
- CLI: `aws ecs list-clusters`
- boto3: `list_clusters` (client `ecs`)
- IAM actions: `ecs:ListClusters`
- Paginated: inputToken `nextToken`, outputToken `nextToken`, items `clusterArns`, pageSize `maxResults`
- Read-only

Request (`ListClustersRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `nextToken` | string | no |  | The `nextToken` value returned from a `ListClusters` request indicating that more results are available to fulfill the request and further calls are needed. If `maxResults` was provided, it's possible the number of results to be fewer than `maxResults`.<br>Note:<br>This token should be treated as an opaque identifier that is only used to retrieve the next items in a list and not for other programmatic purposes. |
| `maxResults` | integer | no |  | The maximum number of cluster results that `ListClusters` returned in paginated output. When this parameter is used, `ListClusters` only returns `maxResults` results in a single page along with a `nextToken` response element. The remaining results of the initial request can be seen by sending another `ListClusters` request with the returned `nextToken` value. This value can be between 1 and 100. If this parameter isn't used, then `ListClusters` returns up to 100 results and a `nextToken` value if applicable. |

Response (`ListClustersResponse`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `clusterArns` | list<string> |  | The list of full Amazon Resource Name (ARN) entries for each cluster that's associated with your account. |
| `nextToken` | string |  | The `nextToken` value to include in a future `ListClusters` request. When the results of a `ListClusters` request exceed `maxResults`, this value can be used to retrieve the next page of results. This value is `null` when there are no more results to return. |

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`ClientException`](shapes-1.md#clientexception), [`InvalidParameterException`](shapes-2.md#invalidparameterexception), [`ServerException`](shapes-3.md#serverexception)

Example from the model (`smithy.api#examples` of `ListClusters`, lines 16335-16344 of the model file, verbatim): To list your available clusters

```json
          {
            "title": "To list your available clusters",
            "documentation": "This example lists all of your available clusters in your default region.",
            "output": {
              "clusterArns": [
                "arn:aws:ecs:us-east-1:<aws_account_id>:cluster/test",
                "arn:aws:ecs:us-east-1:<aws_account_id>:cluster/default"
              ]
            }
          }
```

### `ListContainerInstances`

- Returns a list of container instances in a specified cluster. You can filter the results of a `ListContainerInstances` operation with cluster query language statements inside the `filter` parameter. For more information, see [Cluster Query Language](https://docs.aws.amazon.com/AmazonECS/latest/developerguide/cluster-query-language.html) in the Amazon Elastic Container Service Developer Guide.
- HTTP: `POST /` with `X-Amz-Target: AmazonEC2ContainerServiceV20141113.ListContainerInstances`
- CLI: `aws ecs list-container-instances`
- boto3: `list_container_instances` (client `ecs`)
- IAM actions: `ecs:ListContainerInstances`
- Paginated: inputToken `nextToken`, outputToken `nextToken`, items `containerInstanceArns`, pageSize `maxResults`
- Read-only

Request (`ListContainerInstancesRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `cluster` | string | no |  | The short name or full Amazon Resource Name (ARN) of the cluster that hosts the container instances to list. If you do not specify a cluster, the default cluster is assumed. |
| `filter` | string | no |  | You can filter the results of a `ListContainerInstances` operation with cluster query language statements. For more information, see [Cluster Query Language](https://docs.aws.amazon.com/AmazonECS/latest/developerguide/cluster-query-language.html) in the Amazon Elastic Container Service Developer Guide. |
| `nextToken` | string | no |  | The `nextToken` value returned from a `ListContainerInstances` request indicating that more results are available to fulfill the request and further calls are needed. If `maxResults` was provided, it's possible the number of results to be fewer than `maxResults`.<br>Note:<br>This token should be treated as an opaque identifier that is only used to retrieve the next items in a list and not for other programmatic purposes. |
| `maxResults` | integer | no |  | The maximum number of container instance results that `ListContainerInstances` returned in paginated output. When this parameter is used, `ListContainerInstances` only returns `maxResults` results in a single page along with a `nextToken` response element. The remaining results of the initial request can be seen by sending another `ListContainerInstances` request with the returned `nextToken` value. This value can be between 1 and 100. If this parameter isn't used, then `ListContainerInstances` returns up to 100 results and a `nextToken` value if applicable. |
| `status` | [ContainerInstanceStatus](shapes-1.md#containerinstancestatus) | no |  | Filters the container instances by status. For example, if you specify the `DRAINING` status, the results include only container instances that have been set to `DRAINING` using [UpdateContainerInstancesState](https://docs.aws.amazon.com/AmazonECS/latest/APIReference/API_UpdateContainerInstancesState.html). If you don't specify this parameter, the The default is to include container instances set to all states other than `INACTIVE`. |

Response (`ListContainerInstancesResponse`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `containerInstanceArns` | list<string> |  | The list of container instances with full ARN entries for each container instance associated with the specified cluster. |
| `nextToken` | string |  | The `nextToken` value to include in a future `ListContainerInstances` request. When the results of a `ListContainerInstances` request exceed `maxResults`, this value can be used to retrieve the next page of results. This value is `null` when there are no more results to return. |

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`ClientException`](shapes-1.md#clientexception), [`ClusterNotFoundException`](shapes-1.md#clusternotfoundexception), [`InvalidParameterException`](shapes-2.md#invalidparameterexception), [`ServerException`](shapes-3.md#serverexception)

Example from the model (`smithy.api#examples` of `ListContainerInstances`, lines 16453-16465 of the model file, verbatim): To list your available container instances in a cluster

```json
          {
            "title": "To list your available container instances in a cluster",
            "documentation": "This example lists all of your available container instances in the specified cluster in your default region.",
            "input": {
              "cluster": "default"
            },
            "output": {
              "containerInstanceArns": [
                "arn:aws:ecs:us-east-1:<aws_account_id>:container-instance/default/f6bbb147-5370-4ace-8c73-c7181ded911f",
                "arn:aws:ecs:us-east-1:<aws_account_id>:container-instance/default/ffe3d344-77e2-476c-a4d0-bf560ad50acb"
              ]
            }
          }
```

### `ListDaemonDeployments`

- Returns a list of daemon deployments for a specified daemon. You can filter the results by status or creation time.
- HTTP: `POST /` with `X-Amz-Target: AmazonEC2ContainerServiceV20141113.ListDaemonDeployments`
- CLI: `aws ecs list-daemon-deployments`
- boto3: `list_daemon_deployments` (client `ecs`)
- IAM actions: `ecs:ListDaemonDeployments`
- Read-only

Request (`ListDaemonDeploymentsRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `daemonArn` | string | yes |  | The Amazon Resource Name (ARN) of the daemon to list deployments for. |
| `status` | list<[DaemonDeploymentStatus](shapes-1.md#daemondeploymentstatus)> | no |  | An optional filter to narrow the `ListDaemonDeployments` results by deployment status. If you don't specify a status, all deployments are returned. |
| `createdAt` | [CreatedAt](shapes-1.md#createdat) | no |  | An optional filter to narrow the `ListDaemonDeployments` results by creation time. If you don't specify a time range, all deployments are returned. |
| `maxResults` | integer | no |  | The maximum number of daemon deployment results that `ListDaemonDeployments` returned in paginated output. When this parameter is used, `ListDaemonDeployments` only returns `maxResults` results in a single page along with a `nextToken` response element. The remaining results of the initial request can be seen by sending another `ListDaemonDeployments` request with the returned `nextToken` value. This value can be between 1 and 100. If this parameter isn't used, then `ListDaemonDeployments` returns up to 20 results and a `nextToken` value if applicable. |
| `nextToken` | string | no |  | The `nextToken` value returned from a `ListDaemonDeployments` request indicating that more results are available to fulfill the request and further calls will be needed. If `maxResults` was provided, it's possible for the number of results to be fewer than `maxResults`.<br>Note:<br>This token should be treated as an opaque identifier that is only used to retrieve the next items in a list and not for other programmatic purposes. |

Response (`ListDaemonDeploymentsResponse`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `nextToken` | string |  | The `nextToken` value to include in a future `ListDaemonDeployments` request. When the results of a `ListDaemonDeployments` request exceed `maxResults`, this value can be used to retrieve the next page of results. |
| `daemonDeployments` | list<[DaemonDeploymentSummary](shapes-1.md#daemondeploymentsummary)> |  | The list of daemon deployment summaries. |

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`ClientException`](shapes-1.md#clientexception), [`ClusterNotFoundException`](shapes-1.md#clusternotfoundexception), [`InvalidParameterException`](shapes-2.md#invalidparameterexception), [`ServerException`](shapes-3.md#serverexception), [`UnsupportedFeatureException`](shapes-3.md#unsupportedfeatureexception)

Example from the model (`smithy.api#examples` of `ListDaemonDeployments`, lines 16582-16606 of the model file, verbatim): To list daemon deployments

```json
          {
            "title": "To list daemon deployments",
            "documentation": "This example lists all successful daemon deployments for the my-monitoring-daemon daemon.",
            "input": {
              "daemonArn": "arn:aws:ecs:us-east-1:123456789012:daemon/my-cluster/my-monitoring-daemon",
              "status": [
                "SUCCESSFUL"
              ]
            },
            "output": {
              "daemonDeployments": [
                {
                  "daemonDeploymentArn": "arn:aws:ecs:us-east-1:123456789012:daemon-deployment/my-cluster/my-monitoring-daemon/aB1cD2eF3gH4iJ5k",
                  "daemonArn": "arn:aws:ecs:us-east-1:123456789012:daemon/my-cluster/my-monitoring-daemon",
                  "clusterArn": "arn:aws:ecs:us-east-1:123456789012:cluster/my-cluster",
                  "status": "SUCCESSFUL",
                  "statusReason": "Deployment completed successfully.",
                  "targetDaemonRevisionArn": "arn:aws:ecs:us-east-1:123456789012:daemon-revision/my-cluster/my-monitoring-daemon/4980306466373577095",
                  "createdAt": "2025-03-15T12:00:00.000Z",
                  "startedAt": "2025-03-15T12:00:05.000Z",
                  "finishedAt": "2025-03-15T12:15:00.000Z"
                }
              ]
            }
          }
```

### `ListDaemonTaskDefinitions`

- Returns a list of daemon task definitions that are registered to your account. You can filter the results by family name, status, or both to find daemon task definitions that match your criteria.
- HTTP: `POST /` with `X-Amz-Target: AmazonEC2ContainerServiceV20141113.ListDaemonTaskDefinitions`
- CLI: `aws ecs list-daemon-task-definitions`
- boto3: `list_daemon_task_definitions` (client `ecs`)
- IAM actions: `ecs:ListDaemonTaskDefinitions`
- Read-only

Request (`ListDaemonTaskDefinitionsRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `familyPrefix` | string | no |  | The full family name to filter the `ListDaemonTaskDefinitions` results with. Specifying a `familyPrefix` limits the listed daemon task definitions to daemon task definition families that start with the `familyPrefix` string. |
| `family` | string | no |  | The exact name of the daemon task definition family to filter results with. |
| `revision` | [DaemonTaskDefinitionRevisionFilter](shapes-1.md#daemontaskdefinitionrevisionfilter) | no |  | The revision filter to apply. Specify `LAST_REGISTERED` to return only the last registered revision for each daemon task definition family. |
| `status` | [DaemonTaskDefinitionStatusFilter](shapes-1.md#daemontaskdefinitionstatusfilter) | no |  | The daemon task definition status to filter the `ListDaemonTaskDefinitions` results with. By default, only `ACTIVE` daemon task definitions are listed. If you set this parameter to `DELETE_IN_PROGRESS`, only daemon task definitions that are in the process of being deleted are listed. If you set this parameter to `ALL`, all daemon task definitions are listed regardless of status. |
| `sort` | [SortOrder](shapes-3.md#sortorder) | no |  | The order to sort the results. Valid values are `ASC` and `DESC`. By default (`ASC`), daemon task definitions are listed in ascending order by family name and revision number. |
| `nextToken` | string | no |  | The `nextToken` value returned from a `ListDaemonTaskDefinitions` request indicating that more results are available to fulfill the request and further calls will be needed. If `maxResults` was provided, it's possible for the number of results to be fewer than `maxResults`.<br>Note:<br>This token should be treated as an opaque identifier that is only used to retrieve the next items in a list and not for other programmatic purposes. |
| `maxResults` | integer | no |  | The maximum number of daemon task definition results that `ListDaemonTaskDefinitions` returned in paginated output. When this parameter is used, `ListDaemonTaskDefinitions` only returns `maxResults` results in a single page along with a `nextToken` response element. The remaining results of the initial request can be seen by sending another `ListDaemonTaskDefinitions` request with the returned `nextToken` value. This value can be between 1 and 100. If this parameter isn't used, then `ListDaemonTaskDefinitions` returns up to 100 results and a `nextToken` value if applicable. |

Response (`ListDaemonTaskDefinitionsResponse`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `daemonTaskDefinitions` | list<[DaemonTaskDefinitionSummary](shapes-1.md#daemontaskdefinitionsummary)> |  | The list of daemon task definition summaries. |
| `nextToken` | string |  | The `nextToken` value to include in a future `ListDaemonTaskDefinitions` request. When the results of a `ListDaemonTaskDefinitions` request exceed `maxResults`, this value can be used to retrieve the next page of results. |

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`ClientException`](shapes-1.md#clientexception), [`InvalidParameterException`](shapes-2.md#invalidparameterexception), [`ServerException`](shapes-3.md#serverexception)

Example from the model (`smithy.api#examples` of `ListDaemonTaskDefinitions`, lines 16700-16722 of the model file, verbatim): To list daemon task definitions

```json
          {
            "title": "To list daemon task definitions",
            "documentation": "This example lists all daemon task definitions in your account that start with the monitoring prefix.",
            "input": {
              "familyPrefix": "monitoring"
            },
            "output": {
              "daemonTaskDefinitions": [
                {
                  "arn": "arn:aws:ecs:us-east-1:123456789012:daemon-task-definition/monitoring-agent:2",
                  "registeredAt": "2025-03-20T14:00:00.000Z",
                  "registeredBy": "arn:aws:iam::123456789012:user/admin",
                  "status": "ACTIVE"
                },
                {
                  "arn": "arn:aws:ecs:us-east-1:123456789012:daemon-task-definition/monitoring-agent:1",
                  "registeredAt": "2025-03-15T10:30:00.000Z",
                  "registeredBy": "arn:aws:iam::123456789012:user/admin",
                  "status": "ACTIVE"
                }
              ]
            }
          }
```

### `ListDaemons`

- Returns a list of daemons. You can filter the results by cluster or capacity provider.
- HTTP: `POST /` with `X-Amz-Target: AmazonEC2ContainerServiceV20141113.ListDaemons`
- CLI: `aws ecs list-daemons`
- boto3: `list_daemons` (client `ecs`)
- IAM actions: `ecs:ListDaemons`
- Read-only

Request (`ListDaemonsRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `clusterArn` | string | no |  | The Amazon Resource Name (ARN) of the cluster to filter daemons by. If you do not specify a cluster, the default cluster is assumed. |
| `capacityProviderArns` | list<string> | no |  | The Amazon Resource Names (ARNs) of the capacity providers to filter daemons by. Only daemons associated with the specified capacity providers are returned. |
| `maxResults` | integer | no |  | The maximum number of daemon results that `ListDaemons` returned in paginated output. When this parameter is used, `ListDaemons` only returns `maxResults` results in a single page along with a `nextToken` response element. The remaining results of the initial request can be seen by sending another `ListDaemons` request with the returned `nextToken` value. This value can be between 1 and 100. If this parameter isn't used, then `ListDaemons` returns up to 100 results and a `nextToken` value if applicable. |
| `nextToken` | string | no |  | The `nextToken` value returned from a `ListDaemons` request indicating that more results are available to fulfill the request and further calls will be needed. If `maxResults` was provided, it's possible for the number of results to be fewer than `maxResults`.<br>Note:<br>This token should be treated as an opaque identifier that is only used to retrieve the next items in a list and not for other programmatic purposes. |

Response (`ListDaemonsResponse`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `daemonSummariesList` | list<[DaemonSummary](shapes-1.md#daemonsummary)> |  | The list of daemon summaries. |
| `nextToken` | string |  | The `nextToken` value to include in a future `ListDaemons` request. When the results of a `ListDaemons` request exceed `maxResults`, this value can be used to retrieve the next page of results. |

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`ClientException`](shapes-1.md#clientexception), [`ClusterNotFoundException`](shapes-1.md#clusternotfoundexception), [`InvalidParameterException`](shapes-2.md#invalidparameterexception), [`ServerException`](shapes-3.md#serverexception), [`UnsupportedFeatureException`](shapes-3.md#unsupportedfeatureexception)

Example from the model (`smithy.api#examples` of `ListDaemons`, lines 16836-16858 of the model file, verbatim): To list daemons in a cluster

```json
          {
            "title": "To list daemons in a cluster",
            "documentation": "This example lists all daemons in the specified cluster.",
            "input": {
              "clusterArn": "arn:aws:ecs:us-east-1:123456789012:cluster/my-cluster"
            },
            "output": {
              "daemonSummariesList": [
                {
                  "daemonArn": "arn:aws:ecs:us-east-1:123456789012:daemon/my-cluster/my-monitoring-daemon",
                  "status": "ACTIVE",
                  "createdAt": "2025-03-15T12:00:00.000Z",
                  "updatedAt": "2025-03-20T15:30:00.000Z"
                },
                {
                  "daemonArn": "arn:aws:ecs:us-east-1:123456789012:daemon/my-cluster/my-logging-daemon",
                  "status": "ACTIVE",
                  "createdAt": "2025-03-16T09:00:00.000Z",
                  "updatedAt": "2025-03-16T09:00:00.000Z"
                }
              ]
            }
          }
```

### `ListGatewayClusterAssociations`

- Returns a list of the associations between gateways and clusters. You can filter the results by gateway, cluster, and status. The results are paginated. We recommend that you use pagination to ensure that the operation returns quickly and successfully.
- HTTP: `POST /` with `X-Amz-Target: AmazonEC2ContainerServiceV20141113.ListGatewayClusterAssociations`
- CLI: `aws ecs list-gateway-cluster-associations`
- boto3: `list_gateway_cluster_associations` (client `ecs`)
- IAM actions: `ecs:ListGatewayClusterAssociations`
- Paginated: inputToken `nextToken`, outputToken `nextToken`, pageSize `maxResults`, items `gatewayClusterAssociations`
- Read-only

Request (`ListGatewayClusterAssociationsRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `gateway` | string | no |  | The name or Amazon Resource Name (ARN) of a gateway to filter the results by. |
| `cluster` | string | no |  | The name or Amazon Resource Name (ARN) of a cluster to filter the results by. |
| `status` | list<[GatewayClusterAssociationStatus](shapes-1.md#gatewayclusterassociationstatus)> | no | length ..3 | The association status to filter the results by. |
| `maxResults` | integer | no |  | The maximum number of results that the operation returns in a single page. The default is 100. |
| `nextToken` | string | no |  | The `nextToken` value returned from a previous paginated request. |

Response (`ListGatewayClusterAssociationsResponse`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `gatewayClusterAssociations` | list<[GatewayClusterAssociationSummary](shapes-1.md#gatewayclusterassociationsummary)> |  | The gateway-cluster associations that match the request. |
| `nextToken` | string |  | The `nextToken` value to include in a future request to retrieve the next page of results. This value is `null` when there are no more results to return. |

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`ClientException`](shapes-1.md#clientexception), [`InvalidParameterException`](shapes-2.md#invalidparameterexception), [`ServerException`](shapes-3.md#serverexception), [`UnsupportedFeatureException`](shapes-3.md#unsupportedfeatureexception)

Example from the model (`smithy.api#examples` of `ListGatewayClusterAssociations`, lines 16968-16988 of the model file, verbatim): To list the clusters associated with a gateway

```json
          {
            "title": "To list the clusters associated with a gateway",
            "documentation": "This example lists the clusters that are associated with the gateway named my-gateway.",
            "input": {
              "gateway": "my-gateway"
            },
            "output": {
              "gatewayClusterAssociations": [
                {
                  "gatewayArn": "arn:aws:ecs:us-east-1:123456789012:gateway/my-gateway/a1b2c3d4e5f6478890abcdef12345678",
                  "clusterArn": "arn:aws:ecs:us-east-1:123456789012:cluster/my-cluster",
                  "status": "ACTIVE"
                },
                {
                  "gatewayArn": "arn:aws:ecs:us-east-1:123456789012:gateway/my-gateway/a1b2c3d4e5f6478890abcdef12345678",
                  "clusterArn": "arn:aws:ecs:us-east-1:123456789012:cluster/my-staging-cluster",
                  "status": "ACTIVE"
                }
              ]
            }
          }
```

### `ListGatewayRoutes`

- Returns a list of gateway routes. A gateway route represents the association between a service and a gateway and the service-specific infrastructure the gateway manages for it. You can filter the results by gateway, cluster, service, container port name, and status. The results are paginated. We recommend that you use pagination to ensure that the operation returns quickly and successfully.
- HTTP: `POST /` with `X-Amz-Target: AmazonEC2ContainerServiceV20141113.ListGatewayRoutes`
- CLI: `aws ecs list-gateway-routes`
- boto3: `list_gateway_routes` (client `ecs`)
- IAM actions: `ecs:ListGatewayRoutes`
- Paginated: inputToken `nextToken`, outputToken `nextToken`, pageSize `maxResults`, items `gatewayRoutes`
- Read-only

Request (`ListGatewayRoutesRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `gateway` | string | no |  | The name or Amazon Resource Name (ARN) of a gateway to filter the results by. |
| `cluster` | string | no |  | The name or Amazon Resource Name (ARN) of a cluster to filter the results by. |
| `service` | string | no |  | The name or Amazon Resource Name (ARN) of a service to filter the results by. Because services can span clusters, a service name isn't necessarily unique and can match multiple services. |
| `serviceContainerPortName` | string | no |  | The name of a task definition container port to filter the results by. |
| `status` | list<[GatewayRouteStatus](shapes-2.md#gatewayroutestatus)> | no | length ..7 | The gateway route status to filter the results by. |
| `maxResults` | integer | no |  | The maximum number of results that the operation returns in a single page. The default is 100. |
| `nextToken` | string | no |  | The `nextToken` value returned from a previous paginated request. |

Response (`ListGatewayRoutesResponse`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `gatewayRoutes` | list<[GatewayRouteSummary](shapes-2.md#gatewayroutesummary)> |  | The gateway routes that match the request. |
| `nextToken` | string |  | The `nextToken` value to include in a future request to retrieve the next page of results. This value is `null` when there are no more results to return. |

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`ClientException`](shapes-1.md#clientexception), [`GatewayNotFoundException`](shapes-2.md#gatewaynotfoundexception), [`InvalidParameterException`](shapes-2.md#invalidparameterexception), [`ServerException`](shapes-3.md#serverexception), [`UnsupportedFeatureException`](shapes-3.md#unsupportedfeatureexception)

Example from the model (`smithy.api#examples` of `ListGatewayRoutes`, lines 17116-17135 of the model file, verbatim): To list the gateway routes for a gateway

```json
          {
            "title": "To list the gateway routes for a gateway",
            "documentation": "This example lists the gateway routes for the gateway named my-gateway in the cluster named my-cluster.",
            "input": {
              "gateway": "my-gateway",
              "cluster": "my-cluster"
            },
            "output": {
              "gatewayRoutes": [
                {
                  "gatewayRouteArn": "arn:aws:ecs:us-east-1:123456789012:gateway-route/my-gateway/a1b2c3d4e5f6478890abcdef12345678/f0e1d2c3b4a5968778695a4b3c2d1e0f",
                  "gatewayArn": "arn:aws:ecs:us-east-1:123456789012:gateway/my-gateway/a1b2c3d4e5f6478890abcdef12345678",
                  "clusterArn": "arn:aws:ecs:us-east-1:123456789012:cluster/my-cluster",
                  "serviceArn": "arn:aws:ecs:us-east-1:123456789012:service/my-cluster/my-web-service",
                  "serviceContainerPortName": "web",
                  "status": "ACTIVE"
                }
              ]
            }
          }
```

### `ListGateways`

- Returns a list of gateways in your account. You can filter the results by gateway name and status. The results are paginated. We recommend that you use pagination to ensure that the operation returns quickly and successfully.
- HTTP: `POST /` with `X-Amz-Target: AmazonEC2ContainerServiceV20141113.ListGateways`
- CLI: `aws ecs list-gateways`
- boto3: `list_gateways` (client `ecs`)
- IAM actions: `ecs:ListGateways`
- Paginated: inputToken `nextToken`, outputToken `nextToken`, pageSize `maxResults`, items `gateways`
- Read-only

Request (`ListGatewaysRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `names` | list<string> | no |  | The gateway names to filter the results by. You can specify up to 10 names. |
| `status` | list<[GatewayStatus](shapes-2.md#gatewaystatus)> | no | length ..5 | The gateway statuses to filter the results by. |
| `maxResults` | integer | no |  | The maximum number of gateway results that `ListGateways` returns in a single page. The default is 100. |
| `nextToken` | string | no |  | The `nextToken` value returned from a previous paginated `ListGateways` request where `maxResults` was used and the results exceeded the value of that parameter. Pagination continues from the end of the previous results. |

Response (`ListGatewaysResponse`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `gateways` | list<[GatewaySummary](shapes-2.md#gatewaysummary)> |  | The list of gateways that match the request. |
| `nextToken` | string |  | The `nextToken` value to include in a future `ListGateways` request. When the results of a `ListGateways` request exceed `maxResults`, this value can be used to retrieve the next page of results. This value is `null` when there are no more results to return. |

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`ClientException`](shapes-1.md#clientexception), [`InvalidParameterException`](shapes-2.md#invalidparameterexception), [`ServerException`](shapes-3.md#serverexception), [`UnsupportedFeatureException`](shapes-3.md#unsupportedfeatureexception)

Example from the model (`smithy.api#examples` of `ListGateways`, lines 17258-17282 of the model file, verbatim): To list active gateways

```json
          {
            "title": "To list active gateways",
            "documentation": "This example lists the gateways in your account that have a status of ACTIVE.",
            "input": {
              "status": [
                "ACTIVE"
              ]
            },
            "output": {
              "gateways": [
                {
                  "gatewayArn": "arn:aws:ecs:us-east-1:123456789012:gateway/my-gateway/a1b2c3d4e5f6478890abcdef12345678",
                  "name": "my-gateway",
                  "status": "ACTIVE",
                  "createdAt": "2026-10-20T12:00:00.000Z"
                },
                {
                  "gatewayArn": "arn:aws:ecs:us-east-1:123456789012:gateway/my-internal-gateway/0f1e2d3c4b5a69788796a5b4c3d2e1f0",
                  "name": "my-internal-gateway",
                  "status": "ACTIVE",
                  "createdAt": "2026-10-21T09:30:00.000Z"
                }
              ]
            }
          }
```

### `ListServiceDeployments`

- This operation lists all the service deployments that meet the specified filter criteria.<br>A service deployment happens when you release a software update for the service. You route traffic from the running service revisions to the new service revison and control the number of running tasks.<br>This API returns the values that you use for the request parameters in [DescribeServiceRevisions](https://docs.aws.amazon.com/AmazonECS/latest/APIReference/API_DescribeServiceRevisions.html).
- HTTP: `POST /` with `X-Amz-Target: AmazonEC2ContainerServiceV20141113.ListServiceDeployments`
- CLI: `aws ecs list-service-deployments`
- boto3: `list_service_deployments` (client `ecs`)
- IAM actions: `ecs:ListServiceDeployments`
- Read-only

Request (`ListServiceDeploymentsRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `service` | string | yes |  | The ARN or name of the service |
| `cluster` | string | no |  | The cluster that hosts the service. This can either be the cluster name or ARN. Starting April 15, 2023, Amazon Web Services will not onboard new customers to Amazon Elastic Inference (EI), and will help current customers migrate their workloads to options that offer better price and performance. If you don't specify a cluster, `default` is used. |
| `status` | list<[ServiceDeploymentStatus](shapes-3.md#servicedeploymentstatus)> | no |  | An optional filter you can use to narrow the results. If you do not specify a status, then all status values are included in the result. |
| `createdAt` | [CreatedAt](shapes-1.md#createdat) | no |  | An optional filter you can use to narrow the results by the service creation date. If you do not specify a value, the result includes all services created before the current time. The format is yyyy-MM-dd HH:mm:ss.SSSSSS. |
| `nextToken` | string | no |  | The `nextToken` value returned from a `ListServiceDeployments` request indicating that more results are available to fulfill the request and further calls are needed. If you provided `maxResults`, it's possible the number of results is fewer than `maxResults`. |
| `maxResults` | integer | no |  | The maximum number of service deployment results that `ListServiceDeployments` returned in paginated output. When this parameter is used, `ListServiceDeployments` only returns `maxResults` results in a single page along with a `nextToken` response element. The remaining results of the initial request can be seen by sending another `ListServiceDeployments` request with the returned `nextToken` value. This value can be between 1 and 100. If this parameter isn't used, then `ListServiceDeployments` returns up to 20 results and a `nextToken` value if applicable. |

Response (`ListServiceDeploymentsResponse`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `serviceDeployments` | list<[ServiceDeploymentBrief](shapes-3.md#servicedeploymentbrief)> |  | An overview of the service deployment, including the following properties:<br>- The ARN of the service deployment.<br>- The ARN of the service being deployed.<br>- The ARN of the cluster that hosts the service in the service deployment.<br>- The time that the service deployment started.<br>- The time that the service deployment completed.<br>- The service deployment status.<br>- Information about why the service deployment is in the current state.<br>- The ARN of the service revision that is being deployed. |
| `nextToken` | string |  | The `nextToken` value to include in a future `ListServiceDeployments` request. When the results of a `ListServiceDeployments` request exceed `maxResults`, this value can be used to retrieve the next page of results. This value is null when there are no more results to return. |

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`ClientException`](shapes-1.md#clientexception), [`ClusterNotFoundException`](shapes-1.md#clusternotfoundexception), [`InvalidParameterException`](shapes-2.md#invalidparameterexception), [`ServerException`](shapes-3.md#serverexception), [`ServiceNotFoundException`](shapes-3.md#servicenotfoundexception), [`UnsupportedFeatureException`](shapes-3.md#unsupportedfeatureexception)

Example from the model (`smithy.api#examples` of `ListServiceDeployments`, lines 17393-17414 of the model file, verbatim): To list service deployments that meet the specified criteria

```json
          {
            "title": "To list service deployments that meet the specified criteria",
            "documentation": "This example lists all successful service deployments for the service \"sd-example\" in the cluster \"example\".",
            "input": {
              "service": "sd-example",
              "cluster": "example",
              "status": [
                "SUCCESSFUL"
              ]
            },
            "output": {
              "serviceDeployments": [
                {
                  "serviceDeploymentArn": "arn:aws:ecs:us-west-2:123456789012:service-deployment/example/sd-example/NCWGC2ZR-taawPAYrIaU5",
                  "serviceArn": "arn:aws:ecs:us-west-2:123456789012:service/example/sd-example",
                  "clusterArn": "arn:aws:ecs:us-west-2:123456789012:cluster/example",
                  "targetServiceRevisionArn": "arn:aws:ecs:us-west-2:123456789012:service-revision/example/sd-example/4980306466373577095",
                  "status": "SUCCESSFUL"
                }
              ]
            }
          }
```

### `ListServices`

- Returns a list of services. You can filter the results by cluster, launch type, and scheduling strategy.
- HTTP: `POST /` with `X-Amz-Target: AmazonEC2ContainerServiceV20141113.ListServices`
- CLI: `aws ecs list-services`
- boto3: `list_services` (client `ecs`)
- IAM actions: `ecs:ListServices`
- Paginated: inputToken `nextToken`, outputToken `nextToken`, items `serviceArns`, pageSize `maxResults`
- Read-only

Request (`ListServicesRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `cluster` | string | no |  | The short name or full Amazon Resource Name (ARN) of the cluster to use when filtering the `ListServices` results. If you do not specify a cluster, the default cluster is assumed. |
| `nextToken` | string | no |  | The `nextToken` value returned from a `ListServices` request indicating that more results are available to fulfill the request and further calls will be needed. If `maxResults` was provided, it is possible the number of results to be fewer than `maxResults`.<br>Note:<br>This token should be treated as an opaque identifier that is only used to retrieve the next items in a list and not for other programmatic purposes. |
| `maxResults` | integer | no |  | The maximum number of service results that `ListServices` returned in paginated output. When this parameter is used, `ListServices` only returns `maxResults` results in a single page along with a `nextToken` response element. The remaining results of the initial request can be seen by sending another `ListServices` request with the returned `nextToken` value. This value can be between 1 and 100. If this parameter isn't used, then `ListServices` returns up to 10 results and a `nextToken` value if applicable. |
| `launchType` | [LaunchType](shapes-2.md#launchtype) | no |  | The launch type to use when filtering the `ListServices` results. |
| `schedulingStrategy` | [SchedulingStrategy](shapes-2.md#schedulingstrategy) | no |  | The scheduling strategy to use when filtering the `ListServices` results. |
| `resourceManagementType` | [ResourceManagementType](shapes-2.md#resourcemanagementtype) | no |  | The resourceManagementType type to use when filtering the `ListServices` results. |

Response (`ListServicesResponse`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `serviceArns` | list<string> |  | The list of full ARN entries for each service that's associated with the specified cluster. |
| `nextToken` | string |  | The `nextToken` value to include in a future `ListServices` request. When the results of a `ListServices` request exceed `maxResults`, this value can be used to retrieve the next page of results. This value is `null` when there are no more results to return. |

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`ClientException`](shapes-1.md#clientexception), [`ClusterNotFoundException`](shapes-1.md#clusternotfoundexception), [`InvalidParameterException`](shapes-2.md#invalidparameterexception), [`ServerException`](shapes-3.md#serverexception)

Example from the model (`smithy.api#examples` of `ListServices`, lines 17521-17529 of the model file, verbatim): To list the services in a cluster

```json
          {
            "title": "To list the services in a cluster",
            "documentation": "This example lists the services running in the default cluster for an account.",
            "output": {
              "serviceArns": [
                "arn:aws:ecs:us-east-1:012345678910:service/default/my-http-service"
              ]
            }
          }
```

### `ListServicesByNamespace`

- This operation lists all of the services that are associated with a Cloud Map namespace. This list might include services in different clusters. In contrast, `ListServices` can only list services in one cluster at a time. If you need to filter the list of services in a single cluster by various parameters, use `ListServices`. For more information, see [Service Connect](https://docs.aws.amazon.com/AmazonECS/latest/developerguide/service-connect.html) in the Amazon Elastic Container Service Developer Guide.
- HTTP: `POST /` with `X-Amz-Target: AmazonEC2ContainerServiceV20141113.ListServicesByNamespace`
- CLI: `aws ecs list-services-by-namespace`
- boto3: `list_services_by_namespace` (client `ecs`)
- IAM actions: `ecs:ListServicesByNamespace`
- Paginated: inputToken `nextToken`, outputToken `nextToken`, items `serviceArns`, pageSize `maxResults`
- Read-only

Request (`ListServicesByNamespaceRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `namespace` | string | yes |  | The namespace name or full Amazon Resource Name (ARN) of the Cloud Map namespace to list the services in.<br>Tasks that run in a namespace can use short names to connect to services in the namespace. Tasks can connect to services across all of the clusters in the namespace. Tasks connect through a managed proxy container that collects logs and metrics for increased visibility. Only the tasks that Amazon ECS services create are supported with Service Connect. For more information, see [Service Connect](https://docs.aws.amazon.com/AmazonECS/latest/developerguide/service-connect.html) in the Amazon Elastic Container Service Developer Guide. |
| `nextToken` | string | no |  | The `nextToken` value that's returned from a `ListServicesByNamespace` request. It indicates that more results are available to fulfill the request and further calls are needed. If `maxResults` is returned, it is possible the number of results is less than `maxResults`. |
| `maxResults` | integer | no |  | The maximum number of service results that `ListServicesByNamespace` returns in paginated output. When this parameter is used, `ListServicesByNamespace` only returns `maxResults` results in a single page along with a `nextToken` response element. The remaining results of the initial request can be seen by sending another `ListServicesByNamespace` request with the returned `nextToken` value. This value can be between 1 and 100. If this parameter isn't used, then `ListServicesByNamespace` returns up to 10 results and a `nextToken` value if applicable. |

Response (`ListServicesByNamespaceResponse`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `serviceArns` | list<string> |  | The list of full ARN entries for each service that's associated with the specified namespace. |
| `nextToken` | string |  | The `nextToken` value to include in a future `ListServicesByNamespace` request. When the results of a `ListServicesByNamespace` request exceed `maxResults`, this value can be used to retrieve the next page of results. When there are no more results to return, this value is `null`. |

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`ClientException`](shapes-1.md#clientexception), [`InvalidParameterException`](shapes-2.md#invalidparameterexception), [`NamespaceNotFoundException`](shapes-2.md#namespacenotfoundexception), [`ServerException`](shapes-3.md#serverexception)

### `ListTagsForResource`

- List the tags for an Amazon ECS resource.
- HTTP: `POST /` with `X-Amz-Target: AmazonEC2ContainerServiceV20141113.ListTagsForResource`
- CLI: `aws ecs list-tags-for-resource`
- boto3: `list_tags_for_resource` (client `ecs`)
- IAM actions: `ecs:ListTagsForResource`
- Read-only

Request (`ListTagsForResourceRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `resourceArn` | string | yes |  | The Amazon Resource Name (ARN) that identifies the resource to list the tags for. Currently, the supported resources are Amazon ECS tasks, services, task definitions, clusters, and container instances. |

Response (`ListTagsForResourceResponse`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `tags` | list<[Tag](shapes-3.md#tag)> | length 0..50 | The tags for the resource. |

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`ClientException`](shapes-1.md#clientexception), [`ClusterNotFoundException`](shapes-1.md#clusternotfoundexception), [`InvalidParameterException`](shapes-2.md#invalidparameterexception), [`ServerException`](shapes-3.md#serverexception)

Example from the model (`smithy.api#examples` of `ListTagsForResource`, lines 17744-17758 of the model file, verbatim): To list the tags for a cluster.

```json
          {
            "title": "To list the tags for a cluster.",
            "documentation": "This example lists the tags for the 'dev' cluster.",
            "input": {
              "resourceArn": "arn:aws:ecs:region:aws_account_id:cluster/dev"
            },
            "output": {
              "tags": [
                {
                  "key": "team",
                  "value": "dev"
                }
              ]
            }
          }
```

### `ListTaskDefinitionFamilies`

- Returns a list of task definition families that are registered to your account. This list includes task definition families that no longer have any `ACTIVE` task definition revisions.<br>You can filter out task definition families that don't contain any `ACTIVE` task definition revisions by setting the `status` parameter to `ACTIVE`. You can also filter the results with the `familyPrefix` parameter.
- HTTP: `POST /` with `X-Amz-Target: AmazonEC2ContainerServiceV20141113.ListTaskDefinitionFamilies`
- CLI: `aws ecs list-task-definition-families`
- boto3: `list_task_definition_families` (client `ecs`)
- IAM actions: `ecs:ListTaskDefinitionFamilies`
- Paginated: inputToken `nextToken`, outputToken `nextToken`, items `families`, pageSize `maxResults`
- Read-only

Request (`ListTaskDefinitionFamiliesRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `familyPrefix` | string | no |  | The `familyPrefix` is a string that's used to filter the results of `ListTaskDefinitionFamilies`. If you specify a `familyPrefix`, only task definition family names that begin with the `familyPrefix` string are returned. |
| `status` | [TaskDefinitionFamilyStatus](shapes-3.md#taskdefinitionfamilystatus) | no |  | The task definition family status to filter the `ListTaskDefinitionFamilies` results with. By default, both `ACTIVE` and `INACTIVE` task definition families are listed. If this parameter is set to `ACTIVE`, only task definition families that have an `ACTIVE` task definition revision are returned. If this parameter is set to `INACTIVE`, only task definition families that do not have any `ACTIVE` task definition revisions are returned. If you paginate the resulting output, be sure to keep the `status` value constant in each subsequent request. |
| `nextToken` | string | no |  | The `nextToken` value returned from a `ListTaskDefinitionFamilies` request indicating that more results are available to fulfill the request and further calls will be needed. If `maxResults` was provided, it is possible the number of results to be fewer than `maxResults`.<br>Note:<br>This token should be treated as an opaque identifier that is only used to retrieve the next items in a list and not for other programmatic purposes. |
| `maxResults` | integer | no |  | The maximum number of task definition family results that `ListTaskDefinitionFamilies` returned in paginated output. When this parameter is used, `ListTaskDefinitions` only returns `maxResults` results in a single page along with a `nextToken` response element. The remaining results of the initial request can be seen by sending another `ListTaskDefinitionFamilies` request with the returned `nextToken` value. This value can be between 1 and 100. If this parameter isn't used, then `ListTaskDefinitionFamilies` returns up to 100 results and a `nextToken` value if applicable. |

Response (`ListTaskDefinitionFamiliesResponse`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `families` | list<string> |  | The list of task definition family names that match the `ListTaskDefinitionFamilies` request. |
| `nextToken` | string |  | The `nextToken` value to include in a future `ListTaskDefinitionFamilies` request. When the results of a `ListTaskDefinitionFamilies` request exceed `maxResults`, this value can be used to retrieve the next page of results. This value is `null` when there are no more results to return. |

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`ClientException`](shapes-1.md#clientexception), [`InvalidParameterException`](shapes-2.md#invalidparameterexception), [`ServerException`](shapes-3.md#serverexception)

Example from the model (`smithy.api#examples` of `ListTaskDefinitionFamilies`, lines 17821-17832 of the model file, verbatim): To list your registered task definition families

```json
          {
            "title": "To list your registered task definition families",
            "documentation": "This example lists all of your registered task definition families.",
            "output": {
              "families": [
                "node-js-app",
                "web-timer",
                "hpcc",
                "hpcc-c4-8xlarge"
              ]
            }
          },
```

Example from the model (`smithy.api#examples` of `ListTaskDefinitionFamilies`, lines 17833-17845 of the model file, verbatim): To filter your registered task definition families

```json
          {
            "title": "To filter your registered task definition families",
            "documentation": "This example lists the task definition revisions that start with \"hpcc\".",
            "input": {
              "familyPrefix": "hpcc"
            },
            "output": {
              "families": [
                "hpcc",
                "hpcc-c4-8xlarge"
              ]
            }
          }
```

### `ListTaskDefinitions`

- Returns a list of task definitions that are registered to your account. You can filter the results by family name with the `familyPrefix` parameter or by status with the `status` parameter.
- HTTP: `POST /` with `X-Amz-Target: AmazonEC2ContainerServiceV20141113.ListTaskDefinitions`
- CLI: `aws ecs list-task-definitions`
- boto3: `list_task_definitions` (client `ecs`)
- IAM actions: `ecs:ListTaskDefinitions`
- Paginated: inputToken `nextToken`, outputToken `nextToken`, items `taskDefinitionArns`, pageSize `maxResults`
- Read-only

Request (`ListTaskDefinitionsRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `familyPrefix` | string | no |  | The full family name to filter the `ListTaskDefinitions` results with. Specifying a `familyPrefix` limits the listed task definitions to task definition revisions that belong to that family. |
| `status` | [TaskDefinitionStatus](shapes-3.md#taskdefinitionstatus) | no |  | The task definition status to filter the `ListTaskDefinitions` results with. By default, only `ACTIVE` task definitions are listed. By setting this parameter to `INACTIVE`, you can view task definitions that are `INACTIVE` as long as an active task or service still references them. If you paginate the resulting output, be sure to keep the `status` value constant in each subsequent request. |
| `sort` | [SortOrder](shapes-3.md#sortorder) | no |  | The order to sort the results in. Valid values are `ASC` and `DESC`. By default, (`ASC`) task definitions are listed lexicographically by family name and in ascending numerical order by revision so that the newest task definitions in a family are listed last. Setting this parameter to `DESC` reverses the sort order on family name and revision. This is so that the newest task definitions in a family are listed first. |
| `nextToken` | string | no |  | The `nextToken` value returned from a `ListTaskDefinitions` request indicating that more results are available to fulfill the request and further calls will be needed. If `maxResults` was provided, it is possible the number of results to be fewer than `maxResults`.<br>Note:<br>This token should be treated as an opaque identifier that is only used to retrieve the next items in a list and not for other programmatic purposes. |
| `maxResults` | integer | no |  | The maximum number of task definition results that `ListTaskDefinitions` returned in paginated output. When this parameter is used, `ListTaskDefinitions` only returns `maxResults` results in a single page along with a `nextToken` response element. The remaining results of the initial request can be seen by sending another `ListTaskDefinitions` request with the returned `nextToken` value. This value can be between 1 and 100. If this parameter isn't used, then `ListTaskDefinitions` returns up to 100 results and a `nextToken` value if applicable. |

Response (`ListTaskDefinitionsResponse`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `taskDefinitionArns` | list<string> |  | The list of task definition Amazon Resource Name (ARN) entries for the `ListTaskDefinitions` request. |
| `nextToken` | string |  | The `nextToken` value to include in a future `ListTaskDefinitions` request. When the results of a `ListTaskDefinitions` request exceed `maxResults`, this value can be used to retrieve the next page of results. This value is `null` when there are no more results to return. |

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`ClientException`](shapes-1.md#clientexception), [`InvalidParameterException`](shapes-2.md#invalidparameterexception), [`ServerException`](shapes-3.md#serverexception)

Example from the model (`smithy.api#examples` of `ListTaskDefinitions`, lines 17939-17952 of the model file, verbatim): To list your registered task definitions

```json
          {
            "title": "To list your registered task definitions",
            "documentation": "This example lists all of your registered task definitions.",
            "output": {
              "taskDefinitionArns": [
                "arn:aws:ecs:us-east-1:<aws_account_id>:task-definition/sleep300:2",
                "arn:aws:ecs:us-east-1:<aws_account_id>:task-definition/sleep360:1",
                "arn:aws:ecs:us-east-1:<aws_account_id>:task-definition/wordpress:3",
                "arn:aws:ecs:us-east-1:<aws_account_id>:task-definition/wordpress:4",
                "arn:aws:ecs:us-east-1:<aws_account_id>:task-definition/wordpress:5",
                "arn:aws:ecs:us-east-1:<aws_account_id>:task-definition/wordpress:6"
              ]
            }
          },
```

Example from the model (`smithy.api#examples` of `ListTaskDefinitions`, lines 17953-17967 of the model file, verbatim): To list the registered task definitions in a family

```json
          {
            "title": "To list the registered task definitions in a family",
            "documentation": "This example lists the task definition revisions of a specified family.",
            "input": {
              "familyPrefix": "wordpress"
            },
            "output": {
              "taskDefinitionArns": [
                "arn:aws:ecs:us-east-1:<aws_account_id>:task-definition/wordpress:3",
                "arn:aws:ecs:us-east-1:<aws_account_id>:task-definition/wordpress:4",
                "arn:aws:ecs:us-east-1:<aws_account_id>:task-definition/wordpress:5",
                "arn:aws:ecs:us-east-1:<aws_account_id>:task-definition/wordpress:6"
              ]
            }
          }
```

### `ListTasks`

- Returns a list of tasks. You can filter the results by cluster, task definition family, container instance, launch type, what IAM principal started the task, or by the desired status of the task.<br>Recently stopped tasks might appear in the returned results.
- HTTP: `POST /` with `X-Amz-Target: AmazonEC2ContainerServiceV20141113.ListTasks`
- CLI: `aws ecs list-tasks`
- boto3: `list_tasks` (client `ecs`)
- IAM actions: `ecs:ListTasks`
- Paginated: inputToken `nextToken`, outputToken `nextToken`, items `taskArns`, pageSize `maxResults`
- Read-only

Request (`ListTasksRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `cluster` | string | no |  | The short name or full Amazon Resource Name (ARN) of the cluster to use when filtering the `ListTasks` results. If you do not specify a cluster, the default cluster is assumed. |
| `containerInstance` | string | no |  | The container instance ID or full ARN of the container instance to use when filtering the `ListTasks` results. Specifying a `containerInstance` limits the results to tasks that belong to that container instance. |
| `family` | string | no |  | The name of the task definition family to use when filtering the `ListTasks` results. Specifying a `family` limits the results to tasks that belong to that family. |
| `nextToken` | string | no |  | The `nextToken` value returned from a `ListTasks` request indicating that more results are available to fulfill the request and further calls will be needed. If `maxResults` was provided, it's possible the number of results to be fewer than `maxResults`.<br>Note:<br>This token should be treated as an opaque identifier that is only used to retrieve the next items in a list and not for other programmatic purposes. |
| `maxResults` | integer | no |  | The maximum number of task results that `ListTasks` returned in paginated output. When this parameter is used, `ListTasks` only returns `maxResults` results in a single page along with a `nextToken` response element. The remaining results of the initial request can be seen by sending another `ListTasks` request with the returned `nextToken` value. This value can be between 1 and 100. If this parameter isn't used, then `ListTasks` returns up to 100 results and a `nextToken` value if applicable. |
| `startedBy` | string | no |  | The `startedBy` value to filter the task results with. Specifying a `startedBy` value limits the results to tasks that were started with that value.<br>When you specify `startedBy` as the filter, it must be the only filter that you use. |
| `serviceName` | string | no |  | The name of the service to use when filtering the `ListTasks` results. Specifying a `serviceName` limits the results to tasks that belong to that service. |
| `desiredStatus` | [DesiredStatus](shapes-1.md#desiredstatus) | no |  | The task desired status to use when filtering the `ListTasks` results. Specifying a `desiredStatus` of `STOPPED` limits the results to tasks that Amazon ECS has set the desired status to `STOPPED`. This can be useful for debugging tasks that aren't starting properly or have died or finished. The default status filter is `RUNNING`, which shows tasks that Amazon ECS has set the desired status to `RUNNING`.<br>Note:<br>Although you can filter results based on a desired status of `PENDING`, this doesn't return any results. Amazon ECS never sets the desired status of a task to that value (only a task's `lastStatus` may have a value of `PENDING`). |
| `launchType` | [LaunchType](shapes-2.md#launchtype) | no |  | The launch type to use when filtering the `ListTasks` results. |
| `daemonName` | string | no |  | The name of the daemon to use when filtering the `ListTasks` results. Specifying a `daemonName` limits the results to tasks that belong to that daemon. |

Response (`ListTasksResponse`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `taskArns` | list<string> |  | The list of task ARN entries for the `ListTasks` request. |
| `nextToken` | string |  | The `nextToken` value to include in a future `ListTasks` request. When the results of a `ListTasks` request exceed `maxResults`, this value can be used to retrieve the next page of results. This value is `null` when there are no more results to return. |

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`ClientException`](shapes-1.md#clientexception), [`ClusterNotFoundException`](shapes-1.md#clusternotfoundexception), [`InvalidParameterException`](shapes-2.md#invalidparameterexception), [`ServerException`](shapes-3.md#serverexception), [`ServiceNotFoundException`](shapes-3.md#servicenotfoundexception)

Example from the model (`smithy.api#examples` of `ListTasks`, lines 18084-18096 of the model file, verbatim): To list the tasks in a cluster

```json
          {
            "title": "To list the tasks in a cluster",
            "documentation": "This example lists all of the tasks in a cluster.",
            "input": {
              "cluster": "default"
            },
            "output": {
              "taskArns": [
                "arn:aws:ecs:us-east-1:012345678910:task/default/0cc43cdb-3bee-4407-9c26-c0e6ea5bee84",
                "arn:aws:ecs:us-east-1:012345678910:task/default/6b809ef6-c67e-4467-921f-ee261c15a0a1"
              ]
            }
          },
```

Example from the model (`smithy.api#examples` of `ListTasks`, lines 18097-18109 of the model file, verbatim): To list the tasks on a particular container instance

```json
          {
            "title": "To list the tasks on a particular container instance",
            "documentation": "This example lists the tasks of a specified container instance. Specifying a ``containerInstance`` value limits  the  results  to  tasks  that belong to that container instance.",
            "input": {
              "cluster": "default",
              "containerInstance": "f6bbb147-5370-4ace-8c73-c7181ded911f"
            },
            "output": {
              "taskArns": [
                "arn:aws:ecs:us-east-1:012345678910:task/default/0cc43cdb-3bee-4407-9c26-c0e6ea5bee84"
              ]
            }
          }
```

### `PutAccountSetting`

- Modifies an account setting. Account settings are set on a per-Region basis.<br>If you change the root user account setting, the default settings are reset for users and roles that do not have specified individual account settings. For more information, see [Account Settings](https://docs.aws.amazon.com/AmazonECS/latest/developerguide/ecs-account-settings.html) in the Amazon Elastic Container Service Developer Guide.
- HTTP: `POST /` with `X-Amz-Target: AmazonEC2ContainerServiceV20141113.PutAccountSetting`
- CLI: `aws ecs put-account-setting`
- boto3: `put_account_setting` (client `ecs`)
- IAM actions: `ecs:PutAccountSetting`

Request (`PutAccountSettingRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `name` | [SettingName](shapes-3.md#settingname) | yes |  | The Amazon ECS account setting name to modify.<br>The following are the valid values for the account setting name.<br>- `serviceLongArnFormat` - When modified, the Amazon Resource Name (ARN) and resource ID format of the resource type for a specified user, role, or the root user for an account is affected. The opt-in and opt-out account setting must be set for each Amazon ECS resource separately. The ARN and resource ID format of a resource is defined by the opt-in status of the user or role that created the resource. You must turn on this setting to use Amazon ECS features such as resource tagging.<br>- `taskLongArnFormat` - When modified, the Amazon Resource Name (ARN) and resource ID format of the resource type for a specified user, role, or the root user for an account is affected. The opt-in and opt-out account setting must be set for each Amazon ECS resource separately. The ARN and resource ID format of a resource is defined by the opt-in status of the user or role that created the resource. You must turn on this setting to use Amazon ECS features such as resource tagging.<br>- `containerInstanceLongArnFormat` - When modified, the Amazon Resource Name (ARN) and resource ID format of the resource type for a specified user, role, or the root user for an account is affected. The opt-in and opt-out account setting must be set for each Amazon ECS resource separately. The ARN and resource ID format of a resource is defined by the opt-in status of the user or role that created the resource. You must turn on this setting to use Amazon ECS features such as resource tagging.<br>- `awsvpcTrunking` - When modified, the elastic network interface (ENI) limit for any new container instances that support the feature is changed. If `awsvpcTrunking` is turned on, any new container instances that support the feature are launched have the increased ENI limits available to them. For more information, see [Elastic Network Interface Trunking](https://docs.aws.amazon.com/AmazonECS/latest/developerguide/container-instance-eni.html) in the Amazon Elastic Container Service Developer Guide.<br>- `containerInsights` - Container Insights with enhanced observability provides all the Container Insights metrics, plus additional task and container metrics. This version supports enhanced observability for Amazon ECS clusters using the Amazon EC2 and Fargate launch types. After you configure Container Insights with enhanced observability on Amazon ECS, Container Insights auto-collects detailed infrastructure telemetry from the cluster level down to the container level in your environment and displays these critical performance data in curated dashboards removing the heavy lifting in observability set-up.<br>To use Container Insights with enhanced observability, set the `containerInsights` account setting to `enhanced`.<br>To use Container Insights, set the `containerInsights` account setting to `enabled`.<br>For more information, see [Monitor Amazon ECS containers using Container Insights with enhanced observability](https://docs.aws.amazon.com/AmazonECS/latest/developerguide/cloudwatch-container-insights.html) in the Amazon Elastic Container Service Developer Guide.<br>- `dualStackIPv6` - When turned on, when using a VPC in dual stack mode, your tasks using the `awsvpc` network mode can have an IPv6 address assigned. For more information on using IPv6 with tasks launched on Amazon EC2 instances, see [Using a VPC in dual-stack mode](https://docs.aws.amazon.com/AmazonECS/latest/developerguide/task-networking-awsvpc.html#task-networking-vpc-dual-stack). For more information on using IPv6 with tasks launched on Fargate, see [Using a VPC in dual-stack mode](https://docs.aws.amazon.com/AmazonECS/latest/developerguide/fargate-task-networking.html#fargate-task-networking-vpc-dual-stack).<br>- `fargateTaskRetirementWaitPeriod` - When Amazon Web Services determines that a security or infrastructure update is needed for an Amazon ECS task hosted on Fargate, the tasks need to be stopped and new tasks launched to replace them. Use `fargateTaskRetirementWaitPeriod` to configure the wait time to retire a Fargate task. For information about the Fargate tasks maintenance, see [Amazon Web Services Fargate task maintenance](https://docs.aws.amazon.com/AmazonECS/latest/developerguide/task-maintenance.html) in the Amazon ECS Developer Guide.<br>- `fargateEventWindows` - When Amazon Web Services determines that a security or infrastructure update is needed for an Amazon ECS task hosted on Fargate, the tasks need to be stopped and new tasks launched to replace them. Use `fargateEventWindows` to use EC2 Event Windows associated with Fargate tasks to configure time windows for task retirement.<br>- `tagResourceAuthorization` - Amazon ECS is introducing tagging authorization for resource creation. Users must have permissions for actions that create the resource, such as `ecsCreateCluster`. If tags are specified when you create a resource, Amazon Web Services performs additional authorization to verify if users or roles have permissions to create tags. Therefore, you must grant explicit permissions to use the `ecs:TagResource` action. For more information, see [Grant permission to tag resources on creation](https://docs.aws.amazon.com/AmazonECS/latest/developerguide/supported-iam-actions-tagging.html) in the Amazon ECS Developer Guide.<br>- `defaultLogDriverMode` - Amazon ECS supports setting a default delivery mode of log messages from a container to the `logDriver` that you specify in the container's `logConfiguration`. The delivery mode affects application stability when the flow of logs from the container to the log driver is interrupted. The `defaultLogDriverMode` setting supports two values: `blocking` and `non-blocking`. If you don't specify a delivery mode in your container definition's `logConfiguration`, the mode you specify using this account setting will be used as the default. For more information about log delivery modes, see [LogConfiguration](https://docs.aws.amazon.com/AmazonECS/latest/APIReference/API_LogConfiguration.html).<br>Note:<br>On June 25, 2025, Amazon ECS changed the default log driver mode from `blocking` to `non-blocking` to prioritize task availability over logging. To continue using the `blocking` mode after this change, do one of the following:<br>- Set the `mode` option in your container definition's `logConfiguration` as `blocking`.<br>- Set the `defaultLogDriverMode` account setting to `blocking`.<br>- `guardDutyActivate` - The `guardDutyActivate` parameter is read-only in Amazon ECS and indicates whether Amazon ECS Runtime Monitoring is enabled or disabled by your security administrator in your Amazon ECS account. Amazon GuardDuty controls this account setting on your behalf. For more information, see [Protecting Amazon ECS workloads with Amazon ECS Runtime Monitoring](https://docs.aws.amazon.com/AmazonECS/latest/developerguide/ecs-guard-duty-integration.html). |
| `value` | string | yes |  | The account setting value for the specified principal ARN. Accepted values are `enabled`, `disabled`, `enhanced`, `on`, and `off`.<br>When you specify `fargateTaskRetirementWaitPeriod` for the `name`, the following are the valid values:<br>- `0` - Amazon Web Services sends the notification, and immediately retires the affected tasks.<br>- `7` - Amazon Web Services sends the notification, and waits 7 calendar days to retire the tasks.<br>- `14` - Amazon Web Services sends the notification, and waits 14 calendar days to retire the tasks. |
| `principalArn` | string | no |  | The ARN of the principal, which can be a user, role, or the root user. If you specify the root user, it modifies the account setting for all users, roles, and the root user of the account unless a user or role explicitly overrides these settings. If this field is omitted, the setting is changed only for the authenticated user.<br>In order to use this parameter, you must be the root user, or the principal.<br>Note:<br>You must use the root user when you set the Fargate wait time (`fargateTaskRetirementWaitPeriod`).<br>Federated users assume the account setting of the root user and can't have explicit account settings set for them. |

Response (`PutAccountSettingResponse`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `setting` | [Setting](shapes-3.md#setting) |  | The current account setting for a resource. |

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`ClientException`](shapes-1.md#clientexception), [`InvalidParameterException`](shapes-2.md#invalidparameterexception), [`ServerException`](shapes-3.md#serverexception)

Example from the model (`smithy.api#examples` of `PutAccountSetting`, lines 20202-20216 of the model file, verbatim): To modify your account settings

```json
          {
            "title": "To modify your account settings",
            "documentation": "This example modifies your account settings to opt in to the new ARN and resource ID format for Amazon ECS services. If you\u2019re using this command as the root user, then changes apply to the entire AWS account, unless an IAM user or role explicitly overrides these settings for themselves.",
            "input": {
              "name": "serviceLongArnFormat",
              "value": "enabled"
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

Example from the model (`smithy.api#examples` of `PutAccountSetting`, lines 20217-20232 of the model file, verbatim): To modify the account settings for a specific IAM user or IAM role

```json
          {
            "title": "To modify the account settings for a specific IAM user or IAM role",
            "documentation": "This example modifies the account setting for a specific IAM user or IAM role to opt in to the new ARN and resource ID format for Amazon ECS container instances. If you\u2019re using this command as the root user, then changes apply to the entire AWS account, unless an IAM user or role explicitly overrides these settings for themselves.",
            "input": {
              "name": "containerInstanceLongArnFormat",
              "value": "enabled",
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

### `PutAccountSettingDefault`

- Modifies an account setting for all users on an account for whom no individual account setting has been specified. Account settings are set on a per-Region basis.
- HTTP: `POST /` with `X-Amz-Target: AmazonEC2ContainerServiceV20141113.PutAccountSettingDefault`
- CLI: `aws ecs put-account-setting-default`
- boto3: `put_account_setting_default` (client `ecs`)
- IAM actions: `ecs:PutAccountSettingDefault`

Request (`PutAccountSettingDefaultRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `name` | [SettingName](shapes-3.md#settingname) | yes |  | The resource name for which to modify the account setting.<br>The following are the valid values for the account setting name.<br>- `serviceLongArnFormat` - When modified, the Amazon Resource Name (ARN) and resource ID format of the resource type for a specified user, role, or the root user for an account is affected. The opt-in and opt-out account setting must be set for each Amazon ECS resource separately. The ARN and resource ID format of a resource is defined by the opt-in status of the user or role that created the resource. You must turn on this setting to use Amazon ECS features such as resource tagging.<br>- `taskLongArnFormat` - When modified, the Amazon Resource Name (ARN) and resource ID format of the resource type for a specified user, role, or the root user for an account is affected. The opt-in and opt-out account setting must be set for each Amazon ECS resource separately. The ARN and resource ID format of a resource is defined by the opt-in status of the user or role that created the resource. You must turn on this setting to use Amazon ECS features such as resource tagging.<br>- `containerInstanceLongArnFormat` - When modified, the Amazon Resource Name (ARN) and resource ID format of the resource type for a specified user, role, or the root user for an account is affected. The opt-in and opt-out account setting must be set for each Amazon ECS resource separately. The ARN and resource ID format of a resource is defined by the opt-in status of the user or role that created the resource. You must turn on this setting to use Amazon ECS features such as resource tagging.<br>- `awsvpcTrunking` - When modified, the elastic network interface (ENI) limit for any new container instances that support the feature is changed. If `awsvpcTrunking` is turned on, any new container instances that support the feature are launched have the increased ENI limits available to them. For more information, see [Elastic Network Interface Trunking](https://docs.aws.amazon.com/AmazonECS/latest/developerguide/container-instance-eni.html) in the Amazon Elastic Container Service Developer Guide.<br>- `containerInsights` - Container Insights with enhanced observability provides all the Container Insights metrics, plus additional task and container metrics. This version supports enhanced observability for Amazon ECS clusters using the Amazon EC2 and Fargate launch types. After you configure Container Insights with enhanced observability on Amazon ECS, Container Insights auto-collects detailed infrastructure telemetry from the cluster level down to the container level in your environment and displays these critical performance data in curated dashboards removing the heavy lifting in observability set-up.<br>To use Container Insights with enhanced observability, set the `containerInsights` account setting to `enhanced`.<br>To use Container Insights, set the `containerInsights` account setting to `enabled`.<br>For more information, see [Monitor Amazon ECS containers using Container Insights with enhanced observability](https://docs.aws.amazon.com/AmazonECS/latest/developerguide/cloudwatch-container-insights.html) in the Amazon Elastic Container Service Developer Guide.<br>- `dualStackIPv6` - When turned on, when using a VPC in dual stack mode, your tasks using the `awsvpc` network mode can have an IPv6 address assigned. For more information on using IPv6 with tasks launched on Amazon EC2 instances, see [Using a VPC in dual-stack mode](https://docs.aws.amazon.com/AmazonECS/latest/developerguide/task-networking-awsvpc.html#task-networking-vpc-dual-stack). For more information on using IPv6 with tasks launched on Fargate, see [Using a VPC in dual-stack mode](https://docs.aws.amazon.com/AmazonECS/latest/developerguide/fargate-task-networking.html#fargate-task-networking-vpc-dual-stack).<br>- `fargateFIPSMode` - If you specify `fargateFIPSMode`, Fargate FIPS 140 compliance is affected.<br>- `fargateTaskRetirementWaitPeriod` - When Amazon Web Services determines that a security or infrastructure update is needed for an Amazon ECS task hosted on Fargate, the tasks need to be stopped and new tasks launched to replace them. Use `fargateTaskRetirementWaitPeriod` to configure the wait time to retire a Fargate task. For information about the Fargate tasks maintenance, see [Amazon Web Services Fargate task maintenance](https://docs.aws.amazon.com/AmazonECS/latest/developerguide/task-maintenance.html) in the Amazon ECS Developer Guide.<br>- `fargateEventWindows` - When Amazon Web Services determines that a security or infrastructure update is needed for an Amazon ECS task hosted on Fargate, the tasks need to be stopped and new tasks launched to replace them. Use `fargateEventWindows` to use EC2 Event Windows associated with Fargate tasks to configure time windows for task retirement.<br>- `tagResourceAuthorization` - Amazon ECS is introducing tagging authorization for resource creation. Users must have permissions for actions that create the resource, such as `ecsCreateCluster`. If tags are specified when you create a resource, Amazon Web Services performs additional authorization to verify if users or roles have permissions to create tags. Therefore, you must grant explicit permissions to use the `ecs:TagResource` action. For more information, see [Grant permission to tag resources on creation](https://docs.aws.amazon.com/AmazonECS/latest/developerguide/supported-iam-actions-tagging.html) in the Amazon ECS Developer Guide.<br>- `defaultLogDriverMode` -Amazon ECS supports setting a default delivery mode of log messages from a container to the `logDriver` that you specify in the container's `logConfiguration`. The delivery mode affects application stability when the flow of logs from the container to the log driver is interrupted. The `defaultLogDriverMode` setting supports two values: `blocking` and `non-blocking`. If you don't specify a delivery mode in your container definition's `logConfiguration`, the mode you specify using this account setting will be used as the default. For more information about log delivery modes, see [LogConfiguration](https://docs.aws.amazon.com/AmazonECS/latest/APIReference/API_LogConfiguration.html).<br>Note:<br>On June 25, 2025, Amazon ECS changed the default log driver mode from `blocking` to `non-blocking` to prioritize task availability over logging. To continue using the `blocking` mode after this change, do one of the following:<br>- Set the `mode` option in your container definition's `logConfiguration` as `blocking`.<br>- Set the `defaultLogDriverMode` account setting to `blocking`.<br>- `guardDutyActivate` - The `guardDutyActivate` parameter is read-only in Amazon ECS and indicates whether Amazon ECS Runtime Monitoring is enabled or disabled by your security administrator in your Amazon ECS account. Amazon GuardDuty controls this account setting on your behalf. For more information, see [Protecting Amazon ECS workloads with Amazon ECS Runtime Monitoring](https://docs.aws.amazon.com/AmazonECS/latest/developerguide/ecs-guard-duty-integration.html). |
| `value` | string | yes |  | The account setting value for the specified principal ARN. Accepted values are `enabled`, `disabled`, `on`, `enhanced`, and `off`.<br>When you specify `fargateTaskRetirementWaitPeriod` for the `name`, the following are the valid values:<br>- `0` - Amazon Web Services sends the notification, and immediately retires the affected tasks.<br>- `7` - Amazon Web Services sends the notification, and waits 7 calendar days to retire the tasks.<br>- `14` - Amazon Web Services sends the notification, and waits 14 calendar days to retire the tasks. |

Response (`PutAccountSettingDefaultResponse`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `setting` | [Setting](shapes-3.md#setting) |  | The current setting for a resource. |

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`ClientException`](shapes-1.md#clientexception), [`InvalidParameterException`](shapes-2.md#invalidparameterexception), [`ServerException`](shapes-3.md#serverexception)

Example from the model (`smithy.api#examples` of `PutAccountSettingDefault`, lines 20268-20282 of the model file, verbatim): To modify the default account settings for all IAM users or roles on an account

```json
          {
            "title": "To modify the default account settings for all IAM users or roles on an account",
            "documentation": "This example modifies the default account setting for the specified resource for all IAM users or roles on an account. These changes apply to the entire AWS account, unless an IAM user or role explicitly overrides these settings for themselves.",
            "input": {
              "name": "serviceLongArnFormat",
              "value": "enabled"
            },
            "output": {
              "setting": {
                "name": "serviceLongArnFormat",
                "value": "enabled",
                "principalArn": "arn:aws:iam::<aws_account_id>:root"
              }
            }
          }
```

### `PutAttributes`

- Create or update an attribute on an Amazon ECS resource. If the attribute doesn't exist, it's created. If the attribute exists, its value is replaced with the specified value. To delete an attribute, use [DeleteAttributes](https://docs.aws.amazon.com/AmazonECS/latest/APIReference/API_DeleteAttributes.html). For more information, see [Attributes](https://docs.aws.amazon.com/AmazonECS/latest/developerguide/task-placement-constraints.html#attributes) in the Amazon Elastic Container Service Developer Guide.
- HTTP: `POST /` with `X-Amz-Target: AmazonEC2ContainerServiceV20141113.PutAttributes`
- CLI: `aws ecs put-attributes`
- boto3: `put_attributes` (client `ecs`)
- IAM actions: `ecs:PutAttributes`

Request (`PutAttributesRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `cluster` | string | no |  | The short name or full Amazon Resource Name (ARN) of the cluster that contains the resource to apply attributes. If you do not specify a cluster, the default cluster is assumed. |
| `attributes` | list<[Attribute](shapes-3.md#attribute)> | yes |  | The attributes to apply to your resource. You can specify up to 10 custom attributes for each resource. You can specify up to 10 attributes in a single call. |

Response (`PutAttributesResponse`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `attributes` | list<[Attribute](shapes-3.md#attribute)> |  | The attributes applied to your resource. |

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`AttributeLimitExceededException`](shapes-1.md#attributelimitexceededexception), [`ClientException`](shapes-1.md#clientexception), [`ClusterNotFoundException`](shapes-1.md#clusternotfoundexception), [`InvalidParameterException`](shapes-2.md#invalidparameterexception), [`ServerException`](shapes-3.md#serverexception), [`TargetNotFoundException`](shapes-3.md#targetnotfoundexception)

Example from the model (`smithy.api#examples` of `PutAttributes`, lines 20411-20433 of the model file, verbatim): To create or update an attribute on a resource

```json
          {
            "title": "To create or update an attribute on a resource",
            "documentation": "This example adds an attribute \"stack\" with the value \"production\" to a container instance.",
            "input": {
              "cluster": "MyCluster",
              "attributes": [
                {
                  "targetId": "arn:aws:ecs:us-west-2:123456789012:container-instance/1c3be8ed-df30-47b4-8f1e-6e68ebd01f34",
                  "name": "stack",
                  "value": "production"
                }
              ]
            },
            "output": {
              "attributes": [
                {
                  "name": "stack",
                  "targetId": "arn:aws:ecs:us-west-2:123456789012:container-instance/1c3be8ed-df30-47b4-8f1e-6e68ebd01f34",
                  "value": "production"
                }
              ]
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
