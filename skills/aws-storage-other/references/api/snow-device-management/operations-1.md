---
source: https://github.com/aws/api-models-aws/blob/5f67801665323ce243c208079783ed895324e99a/models/snow-device-management/service/2021-08-04/snow-device-management-2021-08-04.json
---

# AWS Snow Device Management operations (snow-device-management)

## Signature / Usage

Operations of `snow-device-management` (sdkId `Snow Device Management`, protocol `restJson1`), from the Smithy model. Nested types link to `shapes-N.md`.

Generated example (not in the official docs): the request line of `CancelTask`, built from the `smithy.api#http` trait; no values or body.

```http
POST /task/{taskId}/cancel HTTP/1.1
```

## Options / Props

### `CancelTask`

- Sends a cancel request for a specified task. You can cancel a task only if it's still in a `QUEUED` state. Tasks that are already running can't be cancelled.<br>Note:<br>A task might still run if it's processed from the queue before the `CancelTask` operation changes the task's state.
- HTTP: `POST /task/{taskId}/cancel` (success 200)
- CLI: `aws snow-device-management cancel-task`
- boto3: `cancel_task` (client `snow-device-management`)
- IAM actions: `snow-device-management:CancelTask`

Request (`CancelTaskInput`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `taskId` | string | uri | yes | length 1..64 | The ID of the task that you are attempting to cancel. You can retrieve a task ID by using the `ListTasks` operation. |

Response (`CancelTaskOutput`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `taskId` | string | body |  | The ID of the task that you are attempting to cancel. |

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`InternalServerException`](shapes-1.md#internalserverexception), [`ResourceNotFoundException`](shapes-1.md#resourcenotfoundexception), [`ThrottlingException`](shapes-1.md#throttlingexception), [`ValidationException`](shapes-1.md#validationexception)

### `CreateTask`

- Instructs one or more devices to start a task, such as unlocking or rebooting.
- HTTP: `POST /task` (success 200)
- CLI: `aws snow-device-management create-task`
- boto3: `create_task` (client `snow-device-management`)
- IAM actions: `snow-device-management:CreateTask`, `snow-device-management:TagResource`

Request (`CreateTaskInput`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `targets` | list<string> | body | yes | length 1..10 | A list of managed device IDs. |
| `command` | [Command](shapes-1.md#command) | body | yes |  | The task to be performed. Only one task is executed on a device at a time. |
| `description` | string | body | no | length 1..128; pattern `[A-Za-z0-9 _.,!#]*` | A description of the task and its targets. |
| `tags` | map<string, string> | body | no |  | Optional metadata that you assign to a resource. You can use tags to categorize a resource in different ways, such as by purpose, owner, or environment. |
| `clientToken` | string | body | no | length 1..64; pattern `[!-~]+` | A token ensuring that the action is called only once with the specified details. |

Response (`CreateTaskOutput`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `taskId` | string | body |  | The ID of the task that you created. |
| `taskArn` | string | body |  | The Amazon Resource Name (ARN) of the task that you created. |

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`InternalServerException`](shapes-1.md#internalserverexception), [`ResourceNotFoundException`](shapes-1.md#resourcenotfoundexception), [`ServiceQuotaExceededException`](shapes-1.md#servicequotaexceededexception), [`ThrottlingException`](shapes-1.md#throttlingexception), [`ValidationException`](shapes-1.md#validationexception)

### `DescribeDevice`

- Checks device-specific information, such as the device type, software version, IP addresses, and lock status.
- HTTP: `POST /managed-device/{managedDeviceId}/describe` (success 200)
- CLI: `aws snow-device-management describe-device`
- boto3: `describe_device` (client `snow-device-management`)
- IAM actions: `snow-device-management:DescribeDevice`
- Read-only

Request (`DescribeDeviceInput`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `managedDeviceId` | string | uri | yes | length 1..64 | The ID of the device that you are checking the information of. |

Response (`DescribeDeviceOutput`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `lastReachedOutAt` | timestamp | body |  | When the device last contacted the Amazon Web Services Cloud. Indicates that the device is online. |
| `lastUpdatedAt` | timestamp | body |  | When the device last pushed an update to the Amazon Web Services Cloud. Indicates when the device cache was refreshed. |
| `tags` | map<string, string> | body |  | Optional metadata that you assign to a resource. You can use tags to categorize a resource in different ways, such as by purpose, owner, or environment. |
| `managedDeviceId` | string | body | length 1..64 | The ID of the device that you checked the information for. |
| `managedDeviceArn` | string | body |  | The Amazon Resource Name (ARN) of the device. |
| `deviceType` | string | body |  | The type of Amazon Web Services Snow Family device. |
| `associatedWithJob` | string | body |  | The ID of the job used when ordering the device. |
| `deviceState` | string | body |  | The current state of the device. |
| `physicalNetworkInterfaces` | list<[PhysicalNetworkInterface](shapes-1.md#physicalnetworkinterface)> | body |  | The network interfaces available on the device. |
| `deviceCapacities` | list<[Capacity](shapes-1.md#capacity)> | body | length 0..100 | The hardware specifications of the device. |
| `software` | [SoftwareInformation](shapes-1.md#softwareinformation) | body |  | The software installed on the device. |

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`InternalServerException`](shapes-1.md#internalserverexception), [`ResourceNotFoundException`](shapes-1.md#resourcenotfoundexception), [`ThrottlingException`](shapes-1.md#throttlingexception), [`ValidationException`](shapes-1.md#validationexception)

### `DescribeDeviceEc2Instances`

- Checks the current state of the Amazon EC2 instances. The output is similar to `describeDevice`, but the results are sourced from the device cache in the Amazon Web Services Cloud and include a subset of the available fields.
- HTTP: `POST /managed-device/{managedDeviceId}/resources/ec2/describe` (success 200)
- CLI: `aws snow-device-management describe-device-ec2-instances`
- boto3: `describe_device_ec2_instances` (client `snow-device-management`)
- IAM actions: `snow-device-management:DescribeDeviceEc2Instances`
- Read-only

Request (`DescribeDeviceEc2Input`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `managedDeviceId` | string | uri | yes | length 1..64 | The ID of the managed device. |
| `instanceIds` | list<string> | body | yes |  | A list of instance IDs associated with the managed device. |

Response (`DescribeDeviceEc2Output`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `instances` | list<[InstanceSummary](shapes-1.md#instancesummary)> | body |  | A list of structures containing information about each instance. |

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`InternalServerException`](shapes-1.md#internalserverexception), [`ResourceNotFoundException`](shapes-1.md#resourcenotfoundexception), [`ThrottlingException`](shapes-1.md#throttlingexception), [`ValidationException`](shapes-1.md#validationexception)

### `DescribeExecution`

- Checks the status of a remote task running on one or more target devices.
- HTTP: `POST /task/{taskId}/execution/{managedDeviceId}` (success 200)
- CLI: `aws snow-device-management describe-execution`
- boto3: `describe_execution` (client `snow-device-management`)
- IAM actions: `snow-device-management:DescribeExecution`
- Read-only

Request (`DescribeExecutionInput`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `taskId` | string | uri | yes | length 1..64 | The ID of the task that the action is describing. |
| `managedDeviceId` | string | uri | yes | length 1..64 | The ID of the managed device. |

Response (`DescribeExecutionOutput`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `taskId` | string | body | length 1..64 | The ID of the task being executed on the device. |
| `executionId` | string | body | length 1..64 | The ID of the execution. |
| `managedDeviceId` | string | body | length 1..64 | The ID of the managed device that the task is being executed on. |
| `state` | string | body |  | The current state of the execution. |
| `startedAt` | timestamp | body |  | When the execution began. |
| `lastUpdatedAt` | timestamp | body |  | When the status of the execution was last updated. |

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`InternalServerException`](shapes-1.md#internalserverexception), [`ResourceNotFoundException`](shapes-1.md#resourcenotfoundexception), [`ThrottlingException`](shapes-1.md#throttlingexception), [`ValidationException`](shapes-1.md#validationexception)

### `DescribeTask`

- Checks the metadata for a given task on a device.
- HTTP: `POST /task/{taskId}` (success 200)
- CLI: `aws snow-device-management describe-task`
- boto3: `describe_task` (client `snow-device-management`)
- IAM actions: `snow-device-management:DescribeTask`
- Read-only

Request (`DescribeTaskInput`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `taskId` | string | uri | yes | length 1..64 | The ID of the task to be described. |

Response (`DescribeTaskOutput`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `taskId` | string | body |  | The ID of the task. |
| `taskArn` | string | body |  | The Amazon Resource Name (ARN) of the task. |
| `targets` | list<string> | body | length 1..10 | The managed devices that the task was sent to. |
| `state` | string | body |  | The current state of the task. |
| `createdAt` | timestamp | body |  | When the `CreateTask` operation was called. |
| `lastUpdatedAt` | timestamp | body |  | When the state of the task was last updated. |
| `completedAt` | timestamp | body |  | When the task was completed. |
| `description` | string | body | length 1..128; pattern `[A-Za-z0-9 _.,!#]*` | The description provided of the task and managed devices. |
| `tags` | map<string, string> | body |  | Optional metadata that you assign to a resource. You can use tags to categorize a resource in different ways, such as by purpose, owner, or environment. |

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`InternalServerException`](shapes-1.md#internalserverexception), [`ResourceNotFoundException`](shapes-1.md#resourcenotfoundexception), [`ThrottlingException`](shapes-1.md#throttlingexception), [`ValidationException`](shapes-1.md#validationexception)

### `ListDeviceResources`

- Returns a list of the Amazon Web Services resources available for a device. Currently, Amazon EC2 instances are the only supported resource type.
- HTTP: `GET /managed-device/{managedDeviceId}/resources` (success 200)
- CLI: `aws snow-device-management list-device-resources`
- boto3: `list_device_resources` (client `snow-device-management`)
- IAM actions: `snow-device-management:ListDeviceResources`
- Paginated: inputToken `nextToken`, outputToken `nextToken`, pageSize `maxResults`, items `resources`
- Read-only

Request (`ListDeviceResourcesInput`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `managedDeviceId` | string | uri | yes | length 1..64 | The ID of the managed device that you are listing the resources of. |
| `type` | string | query `type` | no | length 1..50 | A structure used to filter the results by type of resource. |
| `maxResults` | integer | query `maxResults` | no | range 1..100 | The maximum number of resources per page. |
| `nextToken` | string | query `nextToken` | no | length 1..1024; pattern `[a-zA-Z0-9+/=]*` | A pagination token to continue to the next page of results. |

Response (`ListDeviceResourcesOutput`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `resources` | list<[ResourceSummary](shapes-1.md#resourcesummary)> | body |  | A structure defining the resource's type, Amazon Resource Name (ARN), and ID. |
| `nextToken` | string | body | length 1..1024; pattern `[a-zA-Z0-9+/=]*` | A pagination token to continue to the next page of results. |

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`InternalServerException`](shapes-1.md#internalserverexception), [`ResourceNotFoundException`](shapes-1.md#resourcenotfoundexception), [`ThrottlingException`](shapes-1.md#throttlingexception), [`ValidationException`](shapes-1.md#validationexception)

### `ListDevices`

- Returns a list of all devices on your Amazon Web Services account that have Amazon Web Services Snow Device Management enabled in the Amazon Web Services Region where the command is run.
- HTTP: `GET /managed-devices` (success 200)
- CLI: `aws snow-device-management list-devices`
- boto3: `list_devices` (client `snow-device-management`)
- IAM actions: `snow-device-management:ListDevices`
- Paginated: inputToken `nextToken`, outputToken `nextToken`, pageSize `maxResults`, items `devices`
- Read-only

Request (`ListDevicesInput`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `jobId` | string | query `jobId` | no | length 1..64 | The ID of the job used to order the device. |
| `maxResults` | integer | query `maxResults` | no | range 1..100 | The maximum number of devices to list per page. |
| `nextToken` | string | query `nextToken` | no | length 1..1024; pattern `[a-zA-Z0-9+/=]*` | A pagination token to continue to the next page of results. |

Response (`ListDevicesOutput`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `devices` | list<[DeviceSummary](shapes-1.md#devicesummary)> | body |  | A list of device structures that contain information about the device. |
| `nextToken` | string | body | length 1..1024; pattern `[a-zA-Z0-9+/=]*` | A pagination token to continue to the next page of devices. |

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`InternalServerException`](shapes-1.md#internalserverexception), [`ThrottlingException`](shapes-1.md#throttlingexception), [`ValidationException`](shapes-1.md#validationexception)

### `ListExecutions`

- Returns the status of tasks for one or more target devices.
- HTTP: `GET /executions` (success 200)
- CLI: `aws snow-device-management list-executions`
- boto3: `list_executions` (client `snow-device-management`)
- IAM actions: `snow-device-management:ListExecutions`
- Paginated: inputToken `nextToken`, outputToken `nextToken`, pageSize `maxResults`, items `executions`
- Read-only

Request (`ListExecutionsInput`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `taskId` | string | query `taskId` | yes | length 1..64 | The ID of the task. |
| `state` | string | query `state` | no |  | A structure used to filter the tasks by their current state. |
| `maxResults` | integer | query `maxResults` | no | range 1..100 | The maximum number of tasks to list per page. |
| `nextToken` | string | query `nextToken` | no | length 1..1024; pattern `[a-zA-Z0-9+/=]*` | A pagination token to continue to the next page of tasks. |

Response (`ListExecutionsOutput`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `executions` | list<[ExecutionSummary](shapes-1.md#executionsummary)> | body |  | A list of executions. Each execution contains the task ID, the device that the task is executing on, the execution ID, and the status of the execution. |
| `nextToken` | string | body | length 1..1024; pattern `[a-zA-Z0-9+/=]*` | A pagination token to continue to the next page of executions. |

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`InternalServerException`](shapes-1.md#internalserverexception), [`ResourceNotFoundException`](shapes-1.md#resourcenotfoundexception), [`ThrottlingException`](shapes-1.md#throttlingexception), [`ValidationException`](shapes-1.md#validationexception)

### `ListTagsForResource`

- Returns a list of tags for a managed device or task.
- HTTP: `GET /tags/{resourceArn}`
- CLI: `aws snow-device-management list-tags-for-resource`
- boto3: `list_tags_for_resource` (client `snow-device-management`)
- IAM actions: `snow-device-management:ListTagsForResource`
- Read-only

Request (`ListTagsForResourceInput`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `resourceArn` | string | uri | yes |  | The Amazon Resource Name (ARN) of the device or task. |

Response (`ListTagsForResourceOutput`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `tags` | map<string, string> | body |  | The list of tags for the device or task. |

Errors: [`InternalServerException`](shapes-1.md#internalserverexception), [`ResourceNotFoundException`](shapes-1.md#resourcenotfoundexception), [`ValidationException`](shapes-1.md#validationexception)

### `ListTasks`

- Returns a list of tasks that can be filtered by state.
- HTTP: `GET /tasks` (success 200)
- CLI: `aws snow-device-management list-tasks`
- boto3: `list_tasks` (client `snow-device-management`)
- IAM actions: `snow-device-management:ListTasks`
- Paginated: inputToken `nextToken`, outputToken `nextToken`, pageSize `maxResults`, items `tasks`
- Read-only

Request (`ListTasksInput`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `state` | string | query `state` | no |  | A structure used to filter the list of tasks. |
| `maxResults` | integer | query `maxResults` | no | range 1..100 | The maximum number of tasks per page. |
| `nextToken` | string | query `nextToken` | no | length 1..1024; pattern `[a-zA-Z0-9+/=]*` | A pagination token to continue to the next page of tasks. |

Response (`ListTasksOutput`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `tasks` | list<[TaskSummary](shapes-1.md#tasksummary)> | body |  | A list of task structures containing details about each task. |
| `nextToken` | string | body | length 1..1024; pattern `[a-zA-Z0-9+/=]*` | A pagination token to continue to the next page of tasks. |

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`InternalServerException`](shapes-1.md#internalserverexception), [`ThrottlingException`](shapes-1.md#throttlingexception), [`ValidationException`](shapes-1.md#validationexception)

### `TagResource`

- Adds or replaces tags on a device or task.
- HTTP: `POST /tags/{resourceArn}`
- CLI: `aws snow-device-management tag-resource`
- boto3: `tag_resource` (client `snow-device-management`)
- IAM actions: `snow-device-management:TagResource`

Request (`TagResourceInput`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `resourceArn` | string | uri | yes |  | The Amazon Resource Name (ARN) of the device or task. |
| `tags` | map<string, string> | body | yes |  | Optional metadata that you assign to a resource. You can use tags to categorize a resource in different ways, such as by purpose, owner, or environment. |

Response: none

Errors: [`InternalServerException`](shapes-1.md#internalserverexception), [`ResourceNotFoundException`](shapes-1.md#resourcenotfoundexception), [`ValidationException`](shapes-1.md#validationexception)

### `UntagResource`

- Removes a tag from a device or task.
- HTTP: `DELETE /tags/{resourceArn}`
- CLI: `aws snow-device-management untag-resource`
- boto3: `untag_resource` (client `snow-device-management`)
- IAM actions: `snow-device-management:UntagResource`
- Idempotent

Request (`UntagResourceInput`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `resourceArn` | string | uri | yes |  | The Amazon Resource Name (ARN) of the device or task. |
| `tagKeys` | list<string> | query `tagKeys` | yes |  | Optional metadata that you assign to a resource. You can use tags to categorize a resource in different ways, such as by purpose, owner, or environment. |

Response: none

Errors: [`InternalServerException`](shapes-1.md#internalserverexception), [`ResourceNotFoundException`](shapes-1.md#resourcenotfoundexception), [`ValidationException`](shapes-1.md#validationexception)

## Notes

- Source: https://github.com/aws/api-models-aws/blob/5f67801665323ce243c208079783ed895324e99a/models/snow-device-management/service/2021-08-04/snow-device-management-2021-08-04.json (api-models-aws commit `5f67801665323ce243c208079783ed895324e99a`, 2026-11-30). Generated from the Smithy JSON AST; descriptions are the model's `smithy.api#documentation` converted from HTML (paragraphs and list items joined with `<br>`).
- Source: https://docs.aws.amazon.com/service-authorization/latest/reference/list_snow-device-management.html (Service Authorization Reference, retrieved 2026-12-01 as the Markdown twin https://docs.aws.amazon.com/service-authorization/latest/reference/full.md; CC BY-SA 4.0). IAM actions are the "IAM action" entries of the operation in the section "API operations defined by ..."; "not listed" means the documentation does not map the operation.
- Source: https://github.com/boto/botocore/blob/ba3471b9469e977642d72aea8df476b4dd26b2d1/botocore/data/snow-device-management/2021-08-04/service-2.json (botocore 1.44.15: tag object `5fcd9d76a0711fdd02f93b0a402971921fdc2d9d`, commit `ba3471b9469e977642d72aea8df476b4dd26b2d1`; Apache-2.0). boto3 method names are botocore's `xform_name(operation, "_")` for operations present in that file.
- Not published: none for this service. The Service Authorization Reference JSON is used only for a local cross-check (it states no license); it maps no operation that the documentation leaves unmapped.
- Source: https://docs.aws.amazon.com/cli/latest/reference/snow-device-management/index.html (AWS CLI v2 command reference 2.42.7, retrieved 2026-12-01). CLI commands are shown only when the reference lists them.

## Related

- [README](README.md)
