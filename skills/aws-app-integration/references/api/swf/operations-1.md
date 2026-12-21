---
source: https://github.com/aws/api-models-aws/blob/5f67801665323ce243c208079783ed895324e99a/models/swf/service/2012-01-25/swf-2012-01-25.json
---

# Amazon Simple Workflow Service operations (swf)

## Signature / Usage

Operations of `swf` (sdkId `SWF`, protocol `awsJson1_0`), from the Smithy model. Nested types link to `shapes-N.md`.

Generated example (not in the official docs): the request line of `CountClosedWorkflowExecutions`, built from the `awsJson1_0` protocol (`X-Amz-Target: <service>.<operation>`); no values or body.

```http
POST / HTTP/1.1
X-Amz-Target: SimpleWorkflowService.CountClosedWorkflowExecutions
```

## Options / Props

### `CountClosedWorkflowExecutions`

- Returns the number of closed workflow executions within the given domain that meet the specified filtering criteria.<br>Note:<br>This operation is eventually consistent. The results are best effort and may not exactly reflect recent updates and changes.<br>Access Control<br>You can use IAM policies to control this action's access to Amazon SWF resources as follows:<br>- Use a `Resource` element with the domain name to limit the action to only specified domains.<br>- Use an `Action` element to allow or deny permission to call this action.<br>- Constrain the following parameters by using a `Condition` element with the appropriate keys.<br>- `tagFilter.tag`: String constraint. The key is `swf:tagFilter.tag`.<br>- `typeFilter.name`: String constraint. The key is `swf:typeFilter.name`.<br>- `typeFilter.version`: String constraint. The key is `swf:typeFilter.version`.<br>If the caller doesn't have sufficient permissions to invoke the action, or the parameter values fall outside the specified constraints, the action fails. The associated event attribute's `cause` parameter is set to `OPERATION_NOT_PERMITTED`. For details and example IAM policies, see [Using IAM to Manage Access to Amazon SWF Workflows](https://docs.aws.amazon.com/amazonswf/latest/developerguide/swf-dev-iam.html) in the Amazon SWF Developer Guide.
- HTTP: `POST /` with `X-Amz-Target: SimpleWorkflowService.CountClosedWorkflowExecutions`
- CLI: `aws swf count-closed-workflow-executions`
- boto3: `count_closed_workflow_executions` (client `swf`)
- IAM actions: `swf:CountClosedWorkflowExecutions`

Request (`CountClosedWorkflowExecutionsInput`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `domain` | string | yes | length 1..256 | The name of the domain containing the workflow executions to count. |
| `startTimeFilter` | [ExecutionTimeFilter](shapes-1.md#executiontimefilter) | no |  | If specified, only workflow executions that meet the start time criteria of the filter are counted.<br>Note:<br>`startTimeFilter` and `closeTimeFilter` are mutually exclusive. You must specify one of these in a request but not both. |
| `closeTimeFilter` | [ExecutionTimeFilter](shapes-1.md#executiontimefilter) | no |  | If specified, only workflow executions that meet the close time criteria of the filter are counted.<br>Note:<br>`startTimeFilter` and `closeTimeFilter` are mutually exclusive. You must specify one of these in a request but not both. |
| `executionFilter` | [WorkflowExecutionFilter](shapes-1.md#workflowexecutionfilter) | no |  | If specified, only workflow executions matching the `WorkflowId` in the filter are counted.<br>Note:<br>`closeStatusFilter`, `executionFilter`, `typeFilter` and `tagFilter` are mutually exclusive. You can specify at most one of these in a request. |
| `typeFilter` | [WorkflowTypeFilter](shapes-2.md#workflowtypefilter) | no |  | If specified, indicates the type of the workflow executions to be counted.<br>Note:<br>`closeStatusFilter`, `executionFilter`, `typeFilter` and `tagFilter` are mutually exclusive. You can specify at most one of these in a request. |
| `tagFilter` | [TagFilter](shapes-1.md#tagfilter) | no |  | If specified, only executions that have a tag that matches the filter are counted.<br>Note:<br>`closeStatusFilter`, `executionFilter`, `typeFilter` and `tagFilter` are mutually exclusive. You can specify at most one of these in a request. |
| `closeStatusFilter` | [CloseStatusFilter](shapes-1.md#closestatusfilter) | no |  | If specified, only workflow executions that match this close status are counted. This filter has an affect only if `executionStatus` is specified as `CLOSED`.<br>Note:<br>`closeStatusFilter`, `executionFilter`, `typeFilter` and `tagFilter` are mutually exclusive. You can specify at most one of these in a request. |

Response (`WorkflowExecutionCount`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `count` | integer | range 0..; model default `0` | The number of workflow executions. |
| `truncated` | boolean | model default `false` | If set to true, indicates that the actual count was more than the maximum supported by this API and the count returned is the truncated value. |

Errors: [`OperationNotPermittedFault`](shapes-1.md#operationnotpermittedfault), [`UnknownResourceFault`](shapes-1.md#unknownresourcefault)

### `CountOpenWorkflowExecutions`

- Returns the number of open workflow executions within the given domain that meet the specified filtering criteria.<br>Note:<br>This operation is eventually consistent. The results are best effort and may not exactly reflect recent updates and changes.<br>Access Control<br>You can use IAM policies to control this action's access to Amazon SWF resources as follows:<br>- Use a `Resource` element with the domain name to limit the action to only specified domains.<br>- Use an `Action` element to allow or deny permission to call this action.<br>- Constrain the following parameters by using a `Condition` element with the appropriate keys.<br>- `tagFilter.tag`: String constraint. The key is `swf:tagFilter.tag`.<br>- `typeFilter.name`: String constraint. The key is `swf:typeFilter.name`.<br>- `typeFilter.version`: String constraint. The key is `swf:typeFilter.version`.<br>If the caller doesn't have sufficient permissions to invoke the action, or the parameter values fall outside the specified constraints, the action fails. The associated event attribute's `cause` parameter is set to `OPERATION_NOT_PERMITTED`. For details and example IAM policies, see [Using IAM to Manage Access to Amazon SWF Workflows](https://docs.aws.amazon.com/amazonswf/latest/developerguide/swf-dev-iam.html) in the Amazon SWF Developer Guide.
- HTTP: `POST /` with `X-Amz-Target: SimpleWorkflowService.CountOpenWorkflowExecutions`
- CLI: `aws swf count-open-workflow-executions`
- boto3: `count_open_workflow_executions` (client `swf`)
- IAM actions: `swf:CountOpenWorkflowExecutions`

Request (`CountOpenWorkflowExecutionsInput`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `domain` | string | yes | length 1..256 | The name of the domain containing the workflow executions to count. |
| `startTimeFilter` | [ExecutionTimeFilter](shapes-1.md#executiontimefilter) | yes |  | Specifies the start time criteria that workflow executions must meet in order to be counted. |
| `typeFilter` | [WorkflowTypeFilter](shapes-2.md#workflowtypefilter) | no |  | Specifies the type of the workflow executions to be counted.<br>Note:<br>`executionFilter`, `typeFilter` and `tagFilter` are mutually exclusive. You can specify at most one of these in a request. |
| `tagFilter` | [TagFilter](shapes-1.md#tagfilter) | no |  | If specified, only executions that have a tag that matches the filter are counted.<br>Note:<br>`executionFilter`, `typeFilter` and `tagFilter` are mutually exclusive. You can specify at most one of these in a request. |
| `executionFilter` | [WorkflowExecutionFilter](shapes-1.md#workflowexecutionfilter) | no |  | If specified, only workflow executions matching the `WorkflowId` in the filter are counted.<br>Note:<br>`executionFilter`, `typeFilter` and `tagFilter` are mutually exclusive. You can specify at most one of these in a request. |

Response (`WorkflowExecutionCount`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `count` | integer | range 0..; model default `0` | The number of workflow executions. |
| `truncated` | boolean | model default `false` | If set to true, indicates that the actual count was more than the maximum supported by this API and the count returned is the truncated value. |

Errors: [`OperationNotPermittedFault`](shapes-1.md#operationnotpermittedfault), [`UnknownResourceFault`](shapes-1.md#unknownresourcefault)

### `CountPendingActivityTasks`

- Returns the estimated number of activity tasks in the specified task list. The count returned is an approximation and isn't guaranteed to be exact. If you specify a task list that no activity task was ever scheduled in then `0` is returned.<br>Access Control<br>You can use IAM policies to control this action's access to Amazon SWF resources as follows:<br>- Use a `Resource` element with the domain name to limit the action to only specified domains.<br>- Use an `Action` element to allow or deny permission to call this action.<br>- Constrain the `taskList.name` parameter by using a `Condition` element with the `swf:taskList.name` key to allow the action to access only certain task lists.<br>If the caller doesn't have sufficient permissions to invoke the action, or the parameter values fall outside the specified constraints, the action fails. The associated event attribute's `cause` parameter is set to `OPERATION_NOT_PERMITTED`. For details and example IAM policies, see [Using IAM to Manage Access to Amazon SWF Workflows](https://docs.aws.amazon.com/amazonswf/latest/developerguide/swf-dev-iam.html) in the Amazon SWF Developer Guide.
- HTTP: `POST /` with `X-Amz-Target: SimpleWorkflowService.CountPendingActivityTasks`
- CLI: `aws swf count-pending-activity-tasks`
- boto3: `count_pending_activity_tasks` (client `swf`)
- IAM actions: `swf:CountPendingActivityTasks`

Request (`CountPendingActivityTasksInput`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `domain` | string | yes | length 1..256 | The name of the domain that contains the task list. |
| `taskList` | [TaskList](shapes-1.md#tasklist) | yes |  | The name of the task list. |

Response (`PendingTaskCount`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `count` | integer | range 0..; model default `0` | The number of tasks in the task list. |
| `truncated` | boolean | model default `false` | If set to true, indicates that the actual count was more than the maximum supported by this API and the count returned is the truncated value. |

Errors: [`OperationNotPermittedFault`](shapes-1.md#operationnotpermittedfault), [`UnknownResourceFault`](shapes-1.md#unknownresourcefault)

### `CountPendingDecisionTasks`

- Returns the estimated number of decision tasks in the specified task list. The count returned is an approximation and isn't guaranteed to be exact. If you specify a task list that no decision task was ever scheduled in then `0` is returned.<br>Access Control<br>You can use IAM policies to control this action's access to Amazon SWF resources as follows:<br>- Use a `Resource` element with the domain name to limit the action to only specified domains.<br>- Use an `Action` element to allow or deny permission to call this action.<br>- Constrain the `taskList.name` parameter by using a `Condition` element with the `swf:taskList.name` key to allow the action to access only certain task lists.<br>If the caller doesn't have sufficient permissions to invoke the action, or the parameter values fall outside the specified constraints, the action fails. The associated event attribute's `cause` parameter is set to `OPERATION_NOT_PERMITTED`. For details and example IAM policies, see [Using IAM to Manage Access to Amazon SWF Workflows](https://docs.aws.amazon.com/amazonswf/latest/developerguide/swf-dev-iam.html) in the Amazon SWF Developer Guide.
- HTTP: `POST /` with `X-Amz-Target: SimpleWorkflowService.CountPendingDecisionTasks`
- CLI: `aws swf count-pending-decision-tasks`
- boto3: `count_pending_decision_tasks` (client `swf`)
- IAM actions: `swf:CountPendingDecisionTasks`

Request (`CountPendingDecisionTasksInput`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `domain` | string | yes | length 1..256 | The name of the domain that contains the task list. |
| `taskList` | [TaskList](shapes-1.md#tasklist) | yes |  | The name of the task list. |

Response (`PendingTaskCount`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `count` | integer | range 0..; model default `0` | The number of tasks in the task list. |
| `truncated` | boolean | model default `false` | If set to true, indicates that the actual count was more than the maximum supported by this API and the count returned is the truncated value. |

Errors: [`OperationNotPermittedFault`](shapes-1.md#operationnotpermittedfault), [`UnknownResourceFault`](shapes-1.md#unknownresourcefault)

### `DeleteActivityType`

- Deletes the specified activity type.<br>Note: Prior to deletion, activity types must first be deprecated.<br>After an activity type has been deleted, you cannot schedule new activities of that type. Activities that started before the type was deleted will continue to run.<br>Access Control<br>You can use IAM policies to control this action's access to Amazon SWF resources as follows:<br>- Use a `Resource` element with the domain name to limit the action to only specified domains.<br>- Use an `Action` element to allow or deny permission to call this action.<br>- Constrain the following parameters by using a `Condition` element with the appropriate keys.<br>- `activityType.name`: String constraint. The key is `swf:activityType.name`.<br>- `activityType.version`: String constraint. The key is `swf:activityType.version`.<br>If the caller doesn't have sufficient permissions to invoke the action, or the parameter values fall outside the specified constraints, the action fails. The associated event attribute's `cause` parameter is set to `OPERATION_NOT_PERMITTED`. For details and example IAM policies, see [Using IAM to Manage Access to Amazon SWF Workflows](https://docs.aws.amazon.com/amazonswf/latest/developerguide/swf-dev-iam.html) in the Amazon SWF Developer Guide.
- HTTP: `POST /` with `X-Amz-Target: SimpleWorkflowService.DeleteActivityType`
- CLI: `aws swf delete-activity-type`
- boto3: `delete_activity_type` (client `swf`)
- IAM actions: `swf:DeleteActivityType`

Request (`DeleteActivityTypeInput`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `domain` | string | yes | length 1..256 | The name of the domain in which the activity type is registered. |
| `activityType` | [ActivityType](shapes-1.md#activitytype) | yes |  | The activity type to delete. |

Response: none

Errors: [`OperationNotPermittedFault`](shapes-1.md#operationnotpermittedfault), [`TypeNotDeprecatedFault`](shapes-1.md#typenotdeprecatedfault), [`UnknownResourceFault`](shapes-1.md#unknownresourcefault)

### `DeleteWorkflowType`

- Deletes the specified workflow type.<br>Note: Prior to deletion, workflow types must first be deprecated.<br>After a workflow type has been deleted, you cannot create new executions of that type. Executions that started before the type was deleted will continue to run.<br>Access Control<br>You can use IAM policies to control this action's access to Amazon SWF resources as follows:<br>- Use a `Resource` element with the domain name to limit the action to only specified domains.<br>- Use an `Action` element to allow or deny permission to call this action.<br>- Constrain the following parameters by using a `Condition` element with the appropriate keys.<br>- `workflowType.name`: String constraint. The key is `swf:workflowType.name`.<br>- `workflowType.version`: String constraint. The key is `swf:workflowType.version`.<br>If the caller doesn't have sufficient permissions to invoke the action, or the parameter values fall outside the specified constraints, the action fails. The associated event attribute's `cause` parameter is set to `OPERATION_NOT_PERMITTED`. For details and example IAM policies, see [Using IAM to Manage Access to Amazon SWF Workflows](https://docs.aws.amazon.com/amazonswf/latest/developerguide/swf-dev-iam.html) in the Amazon SWF Developer Guide.
- HTTP: `POST /` with `X-Amz-Target: SimpleWorkflowService.DeleteWorkflowType`
- CLI: `aws swf delete-workflow-type`
- boto3: `delete_workflow_type` (client `swf`)
- IAM actions: `swf:DeleteWorkflowType`

Request (`DeleteWorkflowTypeInput`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `domain` | string | yes | length 1..256 | The name of the domain in which the workflow type is registered. |
| `workflowType` | [WorkflowType](shapes-1.md#workflowtype) | yes |  | The workflow type to delete. |

Response: none

Errors: [`OperationNotPermittedFault`](shapes-1.md#operationnotpermittedfault), [`TypeNotDeprecatedFault`](shapes-1.md#typenotdeprecatedfault), [`UnknownResourceFault`](shapes-1.md#unknownresourcefault)

### `DeprecateActivityType`

- Deprecates the specified activity type. After an activity type has been deprecated, you cannot create new tasks of that activity type. Tasks of this type that were scheduled before the type was deprecated continue to run.<br>Access Control<br>You can use IAM policies to control this action's access to Amazon SWF resources as follows:<br>- Use a `Resource` element with the domain name to limit the action to only specified domains.<br>- Use an `Action` element to allow or deny permission to call this action.<br>- Constrain the following parameters by using a `Condition` element with the appropriate keys.<br>- `activityType.name`: String constraint. The key is `swf:activityType.name`.<br>- `activityType.version`: String constraint. The key is `swf:activityType.version`.<br>If the caller doesn't have sufficient permissions to invoke the action, or the parameter values fall outside the specified constraints, the action fails. The associated event attribute's `cause` parameter is set to `OPERATION_NOT_PERMITTED`. For details and example IAM policies, see [Using IAM to Manage Access to Amazon SWF Workflows](https://docs.aws.amazon.com/amazonswf/latest/developerguide/swf-dev-iam.html) in the Amazon SWF Developer Guide.
- HTTP: `POST /` with `X-Amz-Target: SimpleWorkflowService.DeprecateActivityType`
- CLI: `aws swf deprecate-activity-type`
- boto3: `deprecate_activity_type` (client `swf`)
- IAM actions: `swf:DeprecateActivityType`

Request (`DeprecateActivityTypeInput`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `domain` | string | yes | length 1..256 | The name of the domain in which the activity type is registered. |
| `activityType` | [ActivityType](shapes-1.md#activitytype) | yes |  | The activity type to deprecate. |

Response: none

Errors: [`OperationNotPermittedFault`](shapes-1.md#operationnotpermittedfault), [`TypeDeprecatedFault`](shapes-1.md#typedeprecatedfault), [`UnknownResourceFault`](shapes-1.md#unknownresourcefault)

### `DeprecateDomain`

- Deprecates the specified domain. After a domain has been deprecated it cannot be used to create new workflow executions or register new types. However, you can still use visibility actions on this domain. Deprecating a domain also deprecates all activity and workflow types registered in the domain. Executions that were started before the domain was deprecated continues to run.<br>Note:<br>This operation is eventually consistent. The results are best effort and may not exactly reflect recent updates and changes.<br>Access Control<br>You can use IAM policies to control this action's access to Amazon SWF resources as follows:<br>- Use a `Resource` element with the domain name to limit the action to only specified domains.<br>- Use an `Action` element to allow or deny permission to call this action.<br>- You cannot use an IAM policy to constrain this action's parameters.<br>If the caller doesn't have sufficient permissions to invoke the action, or the parameter values fall outside the specified constraints, the action fails. The associated event attribute's `cause` parameter is set to `OPERATION_NOT_PERMITTED`. For details and example IAM policies, see [Using IAM to Manage Access to Amazon SWF Workflows](https://docs.aws.amazon.com/amazonswf/latest/developerguide/swf-dev-iam.html) in the Amazon SWF Developer Guide.
- HTTP: `POST /` with `X-Amz-Target: SimpleWorkflowService.DeprecateDomain`
- CLI: `aws swf deprecate-domain`
- boto3: `deprecate_domain` (client `swf`)
- IAM actions: `swf:DeprecateDomain`

Request (`DeprecateDomainInput`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `name` | string | yes | length 1..256 | The name of the domain to deprecate. |

Response: none

Errors: [`DomainDeprecatedFault`](shapes-1.md#domaindeprecatedfault), [`OperationNotPermittedFault`](shapes-1.md#operationnotpermittedfault), [`UnknownResourceFault`](shapes-1.md#unknownresourcefault)

### `DeprecateWorkflowType`

- Deprecates the specified workflow type. After a workflow type has been deprecated, you cannot create new executions of that type. Executions that were started before the type was deprecated continues to run. A deprecated workflow type may still be used when calling visibility actions.<br>Note:<br>This operation is eventually consistent. The results are best effort and may not exactly reflect recent updates and changes.<br>Access Control<br>You can use IAM policies to control this action's access to Amazon SWF resources as follows:<br>- Use a `Resource` element with the domain name to limit the action to only specified domains.<br>- Use an `Action` element to allow or deny permission to call this action.<br>- Constrain the following parameters by using a `Condition` element with the appropriate keys.<br>- `workflowType.name`: String constraint. The key is `swf:workflowType.name`.<br>- `workflowType.version`: String constraint. The key is `swf:workflowType.version`.<br>If the caller doesn't have sufficient permissions to invoke the action, or the parameter values fall outside the specified constraints, the action fails. The associated event attribute's `cause` parameter is set to `OPERATION_NOT_PERMITTED`. For details and example IAM policies, see [Using IAM to Manage Access to Amazon SWF Workflows](https://docs.aws.amazon.com/amazonswf/latest/developerguide/swf-dev-iam.html) in the Amazon SWF Developer Guide.
- HTTP: `POST /` with `X-Amz-Target: SimpleWorkflowService.DeprecateWorkflowType`
- CLI: `aws swf deprecate-workflow-type`
- boto3: `deprecate_workflow_type` (client `swf`)
- IAM actions: `swf:DeprecateWorkflowType`

Request (`DeprecateWorkflowTypeInput`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `domain` | string | yes | length 1..256 | The name of the domain in which the workflow type is registered. |
| `workflowType` | [WorkflowType](shapes-1.md#workflowtype) | yes |  | The workflow type to deprecate. |

Response: none

Errors: [`OperationNotPermittedFault`](shapes-1.md#operationnotpermittedfault), [`TypeDeprecatedFault`](shapes-1.md#typedeprecatedfault), [`UnknownResourceFault`](shapes-1.md#unknownresourcefault)

### `DescribeActivityType`

- Returns information about the specified activity type. This includes configuration settings provided when the type was registered and other general information about the type.<br>Access Control<br>You can use IAM policies to control this action's access to Amazon SWF resources as follows:<br>- Use a `Resource` element with the domain name to limit the action to only specified domains.<br>- Use an `Action` element to allow or deny permission to call this action.<br>- Constrain the following parameters by using a `Condition` element with the appropriate keys.<br>- `activityType.name`: String constraint. The key is `swf:activityType.name`.<br>- `activityType.version`: String constraint. The key is `swf:activityType.version`.<br>If the caller doesn't have sufficient permissions to invoke the action, or the parameter values fall outside the specified constraints, the action fails. The associated event attribute's `cause` parameter is set to `OPERATION_NOT_PERMITTED`. For details and example IAM policies, see [Using IAM to Manage Access to Amazon SWF Workflows](https://docs.aws.amazon.com/amazonswf/latest/developerguide/swf-dev-iam.html) in the Amazon SWF Developer Guide.
- HTTP: `POST /` with `X-Amz-Target: SimpleWorkflowService.DescribeActivityType`
- CLI: `aws swf describe-activity-type`
- boto3: `describe_activity_type` (client `swf`)
- IAM actions: `swf:DescribeActivityType`

Request (`DescribeActivityTypeInput`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `domain` | string | yes | length 1..256 | The name of the domain in which the activity type is registered. |
| `activityType` | [ActivityType](shapes-1.md#activitytype) | yes |  | The activity type to get information about. Activity types are identified by the `name` and `version` that were supplied when the activity was registered. |

Response (`ActivityTypeDetail`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `typeInfo` | [ActivityTypeInfo](shapes-1.md#activitytypeinfo) |  | General information about the activity type.<br>The status of activity type (returned in the ActivityTypeInfo structure) can be one of the following.<br>- `REGISTERED` – The type is registered and available. Workers supporting this type should be running.<br>- `DEPRECATED` – The type was deprecated using DeprecateActivityType, but is still in use. You should keep workers supporting this type running. You cannot create new tasks of this type. |
| `configuration` | [ActivityTypeConfiguration](shapes-1.md#activitytypeconfiguration) |  | The configuration settings registered with the activity type. |

Errors: [`OperationNotPermittedFault`](shapes-1.md#operationnotpermittedfault), [`UnknownResourceFault`](shapes-1.md#unknownresourcefault)

### `DescribeDomain`

- Returns information about the specified domain, including description and status.<br>Access Control<br>You can use IAM policies to control this action's access to Amazon SWF resources as follows:<br>- Use a `Resource` element with the domain name to limit the action to only specified domains.<br>- Use an `Action` element to allow or deny permission to call this action.<br>- You cannot use an IAM policy to constrain this action's parameters.<br>If the caller doesn't have sufficient permissions to invoke the action, or the parameter values fall outside the specified constraints, the action fails. The associated event attribute's `cause` parameter is set to `OPERATION_NOT_PERMITTED`. For details and example IAM policies, see [Using IAM to Manage Access to Amazon SWF Workflows](https://docs.aws.amazon.com/amazonswf/latest/developerguide/swf-dev-iam.html) in the Amazon SWF Developer Guide.
- HTTP: `POST /` with `X-Amz-Target: SimpleWorkflowService.DescribeDomain`
- CLI: `aws swf describe-domain`
- boto3: `describe_domain` (client `swf`)
- IAM actions: `swf:DescribeDomain`

Request (`DescribeDomainInput`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `name` | string | yes | length 1..256 | The name of the domain to describe. |

Response (`DomainDetail`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `domainInfo` | [DomainInfo](shapes-1.md#domaininfo) |  | The basic information about a domain, such as its name, status, and description. |
| `configuration` | [DomainConfiguration](shapes-1.md#domainconfiguration) |  | The domain configuration. Currently, this includes only the domain's retention period. |

Errors: [`OperationNotPermittedFault`](shapes-1.md#operationnotpermittedfault), [`UnknownResourceFault`](shapes-1.md#unknownresourcefault)

### `DescribeWorkflowExecution`

- Returns information about the specified workflow execution including its type and some statistics.<br>Note:<br>This operation is eventually consistent. The results are best effort and may not exactly reflect recent updates and changes.<br>Access Control<br>You can use IAM policies to control this action's access to Amazon SWF resources as follows:<br>- Use a `Resource` element with the domain name to limit the action to only specified domains.<br>- Use an `Action` element to allow or deny permission to call this action.<br>- You cannot use an IAM policy to constrain this action's parameters.<br>If the caller doesn't have sufficient permissions to invoke the action, or the parameter values fall outside the specified constraints, the action fails. The associated event attribute's `cause` parameter is set to `OPERATION_NOT_PERMITTED`. For details and example IAM policies, see [Using IAM to Manage Access to Amazon SWF Workflows](https://docs.aws.amazon.com/amazonswf/latest/developerguide/swf-dev-iam.html) in the Amazon SWF Developer Guide.
- HTTP: `POST /` with `X-Amz-Target: SimpleWorkflowService.DescribeWorkflowExecution`
- CLI: `aws swf describe-workflow-execution`
- boto3: `describe_workflow_execution` (client `swf`)
- IAM actions: `swf:DescribeWorkflowExecution`

Request (`DescribeWorkflowExecutionInput`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `domain` | string | yes | length 1..256 | The name of the domain containing the workflow execution. |
| `execution` | [WorkflowExecution](shapes-1.md#workflowexecution) | yes |  | The workflow execution to describe. |

Response (`WorkflowExecutionDetail`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `executionInfo` | [WorkflowExecutionInfo](shapes-1.md#workflowexecutioninfo) |  | Information about the workflow execution. |
| `executionConfiguration` | [WorkflowExecutionConfiguration](shapes-1.md#workflowexecutionconfiguration) |  | The configuration settings for this workflow execution including timeout values, tasklist etc. |
| `openCounts` | [WorkflowExecutionOpenCounts](shapes-1.md#workflowexecutionopencounts) |  | The number of tasks for this workflow execution. This includes open and closed tasks of all types. |
| `latestActivityTaskTimestamp` | timestamp |  | The time when the last activity task was scheduled for this workflow execution. You can use this information to determine if the workflow has not made progress for an unusually long period of time and might require a corrective action. |
| `latestExecutionContext` | string | length 0..32768 | The latest executionContext provided by the decider for this workflow execution. A decider can provide an executionContext (a free-form string) when closing a decision task using RespondDecisionTaskCompleted. |

Errors: [`OperationNotPermittedFault`](shapes-1.md#operationnotpermittedfault), [`UnknownResourceFault`](shapes-1.md#unknownresourcefault)

### `DescribeWorkflowType`

- Returns information about the specified workflow type. This includes configuration settings specified when the type was registered and other information such as creation date, current status, etc.<br>Access Control<br>You can use IAM policies to control this action's access to Amazon SWF resources as follows:<br>- Use a `Resource` element with the domain name to limit the action to only specified domains.<br>- Use an `Action` element to allow or deny permission to call this action.<br>- Constrain the following parameters by using a `Condition` element with the appropriate keys.<br>- `workflowType.name`: String constraint. The key is `swf:workflowType.name`.<br>- `workflowType.version`: String constraint. The key is `swf:workflowType.version`.<br>If the caller doesn't have sufficient permissions to invoke the action, or the parameter values fall outside the specified constraints, the action fails. The associated event attribute's `cause` parameter is set to `OPERATION_NOT_PERMITTED`. For details and example IAM policies, see [Using IAM to Manage Access to Amazon SWF Workflows](https://docs.aws.amazon.com/amazonswf/latest/developerguide/swf-dev-iam.html) in the Amazon SWF Developer Guide.
- HTTP: `POST /` with `X-Amz-Target: SimpleWorkflowService.DescribeWorkflowType`
- CLI: `aws swf describe-workflow-type`
- boto3: `describe_workflow_type` (client `swf`)
- IAM actions: `swf:DescribeWorkflowType`

Request (`DescribeWorkflowTypeInput`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `domain` | string | yes | length 1..256 | The name of the domain in which this workflow type is registered. |
| `workflowType` | [WorkflowType](shapes-1.md#workflowtype) | yes |  | The workflow type to describe. |

Response (`WorkflowTypeDetail`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `typeInfo` | [WorkflowTypeInfo](shapes-2.md#workflowtypeinfo) |  | General information about the workflow type.<br>The status of the workflow type (returned in the WorkflowTypeInfo structure) can be one of the following.<br>- `REGISTERED` – The type is registered and available. Workers supporting this type should be running.<br>- `DEPRECATED` – The type was deprecated using DeprecateWorkflowType, but is still in use. You should keep workers supporting this type running. You cannot create new workflow executions of this type. |
| `configuration` | [WorkflowTypeConfiguration](shapes-2.md#workflowtypeconfiguration) |  | Configuration settings of the workflow type registered through RegisterWorkflowType |

Errors: [`OperationNotPermittedFault`](shapes-1.md#operationnotpermittedfault), [`UnknownResourceFault`](shapes-1.md#unknownresourcefault)

### `GetWorkflowExecutionHistory`

- Returns the history of the specified workflow execution. The results may be split into multiple pages. To retrieve subsequent pages, make the call again using the `nextPageToken` returned by the initial call.<br>Note:<br>This operation is eventually consistent. The results are best effort and may not exactly reflect recent updates and changes.<br>Access Control<br>You can use IAM policies to control this action's access to Amazon SWF resources as follows:<br>- Use a `Resource` element with the domain name to limit the action to only specified domains.<br>- Use an `Action` element to allow or deny permission to call this action.<br>- You cannot use an IAM policy to constrain this action's parameters.<br>If the caller doesn't have sufficient permissions to invoke the action, or the parameter values fall outside the specified constraints, the action fails. The associated event attribute's `cause` parameter is set to `OPERATION_NOT_PERMITTED`. For details and example IAM policies, see [Using IAM to Manage Access to Amazon SWF Workflows](https://docs.aws.amazon.com/amazonswf/latest/developerguide/swf-dev-iam.html) in the Amazon SWF Developer Guide.
- HTTP: `POST /` with `X-Amz-Target: SimpleWorkflowService.GetWorkflowExecutionHistory`
- CLI: `aws swf get-workflow-execution-history`
- boto3: `get_workflow_execution_history` (client `swf`)
- IAM actions: `swf:GetWorkflowExecutionHistory`
- Paginated: inputToken `nextPageToken`, outputToken `nextPageToken`, items `events`, pageSize `maximumPageSize`

Request (`GetWorkflowExecutionHistoryInput`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `domain` | string | yes | length 1..256 | The name of the domain containing the workflow execution. |
| `execution` | [WorkflowExecution](shapes-1.md#workflowexecution) | yes |  | Specifies the workflow execution for which to return the history. |
| `nextPageToken` | string | no | length 0..2048 | If `NextPageToken` is returned there are more results available. The value of `NextPageToken` is a unique pagination token for each page. Make the call again using the returned token to retrieve the next page. Keep all other arguments unchanged. Each pagination token expires after 24 hours. Using an expired pagination token will return a `400` error: "`Specified token has exceeded its maximum lifetime`".<br>The configured `maximumPageSize` determines how many results can be returned in a single call. |
| `maximumPageSize` | integer | no | range 0..1000; model default `0` | The maximum number of results that are returned per call. Use `nextPageToken` to obtain further pages of results. |
| `reverseOrder` | boolean | no | model default `false` | When set to `true`, returns the events in reverse order. By default the results are returned in ascending order of the `eventTimeStamp` of the events. |

Response (`History`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `events` | list<[HistoryEvent](shapes-2.md#historyevent)> |  | The list of history events. |
| `nextPageToken` | string | length 0..2048 | If a `NextPageToken` was returned by a previous call, there are more results available. To retrieve the next page of results, make the call again using the returned token in `nextPageToken`. Keep all other arguments unchanged.<br>The configured `maximumPageSize` determines how many results can be returned in a single call. |

Errors: [`OperationNotPermittedFault`](shapes-1.md#operationnotpermittedfault), [`UnknownResourceFault`](shapes-1.md#unknownresourcefault)

### `ListActivityTypes`

- Returns information about all activities registered in the specified domain that match the specified name and registration status. The result includes information like creation date, current status of the activity, etc. The results may be split into multiple pages. To retrieve subsequent pages, make the call again using the `nextPageToken` returned by the initial call.<br>Access Control<br>You can use IAM policies to control this action's access to Amazon SWF resources as follows:<br>- Use a `Resource` element with the domain name to limit the action to only specified domains.<br>- Use an `Action` element to allow or deny permission to call this action.<br>- You cannot use an IAM policy to constrain this action's parameters.<br>If the caller doesn't have sufficient permissions to invoke the action, or the parameter values fall outside the specified constraints, the action fails. The associated event attribute's `cause` parameter is set to `OPERATION_NOT_PERMITTED`. For details and example IAM policies, see [Using IAM to Manage Access to Amazon SWF Workflows](https://docs.aws.amazon.com/amazonswf/latest/developerguide/swf-dev-iam.html) in the Amazon SWF Developer Guide.
- HTTP: `POST /` with `X-Amz-Target: SimpleWorkflowService.ListActivityTypes`
- CLI: `aws swf list-activity-types`
- boto3: `list_activity_types` (client `swf`)
- IAM actions: `swf:ListActivityTypes`
- Paginated: inputToken `nextPageToken`, outputToken `nextPageToken`, items `typeInfos`, pageSize `maximumPageSize`

Request (`ListActivityTypesInput`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `domain` | string | yes | length 1..256 | The name of the domain in which the activity types have been registered. |
| `name` | string | no | length 1..256 | If specified, only lists the activity types that have this name. |
| `registrationStatus` | [RegistrationStatus](shapes-1.md#registrationstatus) | yes |  | Specifies the registration status of the activity types to list. |
| `nextPageToken` | string | no | length 0..2048 | If `NextPageToken` is returned there are more results available. The value of `NextPageToken` is a unique pagination token for each page. Make the call again using the returned token to retrieve the next page. Keep all other arguments unchanged. Each pagination token expires after 24 hours. Using an expired pagination token will return a `400` error: "`Specified token has exceeded its maximum lifetime`".<br>The configured `maximumPageSize` determines how many results can be returned in a single call. |
| `maximumPageSize` | integer | no | range 0..1000; model default `0` | The maximum number of results that are returned per call. Use `nextPageToken` to obtain further pages of results. |
| `reverseOrder` | boolean | no | model default `false` | When set to `true`, returns the results in reverse order. By default, the results are returned in ascending alphabetical order by `name` of the activity types. |

Response (`ActivityTypeInfos`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `typeInfos` | list<[ActivityTypeInfo](shapes-1.md#activitytypeinfo)> |  | List of activity type information. |
| `nextPageToken` | string | length 0..2048 | If a `NextPageToken` was returned by a previous call, there are more results available. To retrieve the next page of results, make the call again using the returned token in `nextPageToken`. Keep all other arguments unchanged.<br>The configured `maximumPageSize` determines how many results can be returned in a single call. |

Errors: [`OperationNotPermittedFault`](shapes-1.md#operationnotpermittedfault), [`UnknownResourceFault`](shapes-1.md#unknownresourcefault)

### `ListClosedWorkflowExecutions`

- Returns a list of closed workflow executions in the specified domain that meet the filtering criteria. The results may be split into multiple pages. To retrieve subsequent pages, make the call again using the nextPageToken returned by the initial call.<br>Note:<br>This operation is eventually consistent. The results are best effort and may not exactly reflect recent updates and changes.<br>Access Control<br>You can use IAM policies to control this action's access to Amazon SWF resources as follows:<br>- Use a `Resource` element with the domain name to limit the action to only specified domains.<br>- Use an `Action` element to allow or deny permission to call this action.<br>- Constrain the following parameters by using a `Condition` element with the appropriate keys.<br>- `tagFilter.tag`: String constraint. The key is `swf:tagFilter.tag`.<br>- `typeFilter.name`: String constraint. The key is `swf:typeFilter.name`.<br>- `typeFilter.version`: String constraint. The key is `swf:typeFilter.version`.<br>If the caller doesn't have sufficient permissions to invoke the action, or the parameter values fall outside the specified constraints, the action fails. The associated event attribute's `cause` parameter is set to `OPERATION_NOT_PERMITTED`. For details and example IAM policies, see [Using IAM to Manage Access to Amazon SWF Workflows](https://docs.aws.amazon.com/amazonswf/latest/developerguide/swf-dev-iam.html) in the Amazon SWF Developer Guide.
- HTTP: `POST /` with `X-Amz-Target: SimpleWorkflowService.ListClosedWorkflowExecutions`
- CLI: `aws swf list-closed-workflow-executions`
- boto3: `list_closed_workflow_executions` (client `swf`)
- IAM actions: `swf:ListClosedWorkflowExecutions`
- Paginated: inputToken `nextPageToken`, outputToken `nextPageToken`, items `executionInfos`, pageSize `maximumPageSize`

Request (`ListClosedWorkflowExecutionsInput`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `domain` | string | yes | length 1..256 | The name of the domain that contains the workflow executions to list. |
| `startTimeFilter` | [ExecutionTimeFilter](shapes-1.md#executiontimefilter) | no |  | If specified, the workflow executions are included in the returned results based on whether their start times are within the range specified by this filter. Also, if this parameter is specified, the returned results are ordered by their start times.<br>Note:<br>`startTimeFilter` and `closeTimeFilter` are mutually exclusive. You must specify one of these in a request but not both. |
| `closeTimeFilter` | [ExecutionTimeFilter](shapes-1.md#executiontimefilter) | no |  | If specified, the workflow executions are included in the returned results based on whether their close times are within the range specified by this filter. Also, if this parameter is specified, the returned results are ordered by their close times.<br>Note:<br>`startTimeFilter` and `closeTimeFilter` are mutually exclusive. You must specify one of these in a request but not both. |
| `executionFilter` | [WorkflowExecutionFilter](shapes-1.md#workflowexecutionfilter) | no |  | If specified, only workflow executions matching the workflow ID specified in the filter are returned.<br>Note:<br>`closeStatusFilter`, `executionFilter`, `typeFilter` and `tagFilter` are mutually exclusive. You can specify at most one of these in a request. |
| `closeStatusFilter` | [CloseStatusFilter](shapes-1.md#closestatusfilter) | no |  | If specified, only workflow executions that match this close status are listed. For example, if TERMINATED is specified, then only TERMINATED workflow executions are listed.<br>Note:<br>`closeStatusFilter`, `executionFilter`, `typeFilter` and `tagFilter` are mutually exclusive. You can specify at most one of these in a request. |
| `typeFilter` | [WorkflowTypeFilter](shapes-2.md#workflowtypefilter) | no |  | If specified, only executions of the type specified in the filter are returned.<br>Note:<br>`closeStatusFilter`, `executionFilter`, `typeFilter` and `tagFilter` are mutually exclusive. You can specify at most one of these in a request. |
| `tagFilter` | [TagFilter](shapes-1.md#tagfilter) | no |  | If specified, only executions that have the matching tag are listed.<br>Note:<br>`closeStatusFilter`, `executionFilter`, `typeFilter` and `tagFilter` are mutually exclusive. You can specify at most one of these in a request. |
| `nextPageToken` | string | no | length 0..2048 | If `NextPageToken` is returned there are more results available. The value of `NextPageToken` is a unique pagination token for each page. Make the call again using the returned token to retrieve the next page. Keep all other arguments unchanged. Each pagination token expires after 24 hours. Using an expired pagination token will return a `400` error: "`Specified token has exceeded its maximum lifetime`".<br>The configured `maximumPageSize` determines how many results can be returned in a single call. |
| `maximumPageSize` | integer | no | range 0..1000; model default `0` | The maximum number of results that are returned per call. Use `nextPageToken` to obtain further pages of results. |
| `reverseOrder` | boolean | no | model default `false` | When set to `true`, returns the results in reverse order. By default the results are returned in descending order of the start or the close time of the executions. |

Response (`WorkflowExecutionInfos`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `executionInfos` | list<[WorkflowExecutionInfo](shapes-1.md#workflowexecutioninfo)> |  | The list of workflow information structures. |
| `nextPageToken` | string | length 0..2048 | If a `NextPageToken` was returned by a previous call, there are more results available. To retrieve the next page of results, make the call again using the returned token in `nextPageToken`. Keep all other arguments unchanged.<br>The configured `maximumPageSize` determines how many results can be returned in a single call. |

Errors: [`OperationNotPermittedFault`](shapes-1.md#operationnotpermittedfault), [`UnknownResourceFault`](shapes-1.md#unknownresourcefault)

### `ListDomains`

- Returns the list of domains registered in the account. The results may be split into multiple pages. To retrieve subsequent pages, make the call again using the nextPageToken returned by the initial call.<br>Note:<br>This operation is eventually consistent. The results are best effort and may not exactly reflect recent updates and changes.<br>Access Control<br>You can use IAM policies to control this action's access to Amazon SWF resources as follows:<br>- Use a `Resource` element with the domain name to limit the action to only specified domains. The element must be set to `arn:aws:swf::AccountID:domain/*`, where AccountID is the account ID, with no dashes.<br>- Use an `Action` element to allow or deny permission to call this action.<br>- You cannot use an IAM policy to constrain this action's parameters.<br>If the caller doesn't have sufficient permissions to invoke the action, or the parameter values fall outside the specified constraints, the action fails. The associated event attribute's `cause` parameter is set to `OPERATION_NOT_PERMITTED`. For details and example IAM policies, see [Using IAM to Manage Access to Amazon SWF Workflows](https://docs.aws.amazon.com/amazonswf/latest/developerguide/swf-dev-iam.html) in the Amazon SWF Developer Guide.
- HTTP: `POST /` with `X-Amz-Target: SimpleWorkflowService.ListDomains`
- CLI: `aws swf list-domains`
- boto3: `list_domains` (client `swf`)
- IAM actions: `swf:ListDomains`
- Paginated: inputToken `nextPageToken`, outputToken `nextPageToken`, items `domainInfos`, pageSize `maximumPageSize`

Request (`ListDomainsInput`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `nextPageToken` | string | no | length 0..2048 | If `NextPageToken` is returned there are more results available. The value of `NextPageToken` is a unique pagination token for each page. Make the call again using the returned token to retrieve the next page. Keep all other arguments unchanged. Each pagination token expires after 24 hours. Using an expired pagination token will return a `400` error: "`Specified token has exceeded its maximum lifetime`".<br>The configured `maximumPageSize` determines how many results can be returned in a single call. |
| `registrationStatus` | [RegistrationStatus](shapes-1.md#registrationstatus) | yes |  | Specifies the registration status of the domains to list. |
| `maximumPageSize` | integer | no | range 0..1000; model default `0` | The maximum number of results that are returned per call. Use `nextPageToken` to obtain further pages of results. |
| `reverseOrder` | boolean | no | model default `false` | When set to `true`, returns the results in reverse order. By default, the results are returned in ascending alphabetical order by `name` of the domains. |

Response (`DomainInfos`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `domainInfos` | list<[DomainInfo](shapes-1.md#domaininfo)> |  | A list of DomainInfo structures. |
| `nextPageToken` | string | length 0..2048 | If a `NextPageToken` was returned by a previous call, there are more results available. To retrieve the next page of results, make the call again using the returned token in `nextPageToken`. Keep all other arguments unchanged.<br>The configured `maximumPageSize` determines how many results can be returned in a single call. |

Errors: [`OperationNotPermittedFault`](shapes-1.md#operationnotpermittedfault)

### `ListOpenWorkflowExecutions`

- Returns a list of open workflow executions in the specified domain that meet the filtering criteria. The results may be split into multiple pages. To retrieve subsequent pages, make the call again using the nextPageToken returned by the initial call.<br>Note:<br>This operation is eventually consistent. The results are best effort and may not exactly reflect recent updates and changes.<br>Access Control<br>You can use IAM policies to control this action's access to Amazon SWF resources as follows:<br>- Use a `Resource` element with the domain name to limit the action to only specified domains.<br>- Use an `Action` element to allow or deny permission to call this action.<br>- Constrain the following parameters by using a `Condition` element with the appropriate keys.<br>- `tagFilter.tag`: String constraint. The key is `swf:tagFilter.tag`.<br>- `typeFilter.name`: String constraint. The key is `swf:typeFilter.name`.<br>- `typeFilter.version`: String constraint. The key is `swf:typeFilter.version`.<br>If the caller doesn't have sufficient permissions to invoke the action, or the parameter values fall outside the specified constraints, the action fails. The associated event attribute's `cause` parameter is set to `OPERATION_NOT_PERMITTED`. For details and example IAM policies, see [Using IAM to Manage Access to Amazon SWF Workflows](https://docs.aws.amazon.com/amazonswf/latest/developerguide/swf-dev-iam.html) in the Amazon SWF Developer Guide.
- HTTP: `POST /` with `X-Amz-Target: SimpleWorkflowService.ListOpenWorkflowExecutions`
- CLI: `aws swf list-open-workflow-executions`
- boto3: `list_open_workflow_executions` (client `swf`)
- IAM actions: `swf:ListOpenWorkflowExecutions`
- Paginated: inputToken `nextPageToken`, outputToken `nextPageToken`, items `executionInfos`, pageSize `maximumPageSize`

Request (`ListOpenWorkflowExecutionsInput`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `domain` | string | yes | length 1..256 | The name of the domain that contains the workflow executions to list. |
| `startTimeFilter` | [ExecutionTimeFilter](shapes-1.md#executiontimefilter) | yes |  | Workflow executions are included in the returned results based on whether their start times are within the range specified by this filter. |
| `typeFilter` | [WorkflowTypeFilter](shapes-2.md#workflowtypefilter) | no |  | If specified, only executions of the type specified in the filter are returned.<br>Note:<br>`executionFilter`, `typeFilter` and `tagFilter` are mutually exclusive. You can specify at most one of these in a request. |
| `tagFilter` | [TagFilter](shapes-1.md#tagfilter) | no |  | If specified, only executions that have the matching tag are listed.<br>Note:<br>`executionFilter`, `typeFilter` and `tagFilter` are mutually exclusive. You can specify at most one of these in a request. |
| `nextPageToken` | string | no | length 0..2048 | If `NextPageToken` is returned there are more results available. The value of `NextPageToken` is a unique pagination token for each page. Make the call again using the returned token to retrieve the next page. Keep all other arguments unchanged. Each pagination token expires after 24 hours. Using an expired pagination token will return a `400` error: "`Specified token has exceeded its maximum lifetime`".<br>The configured `maximumPageSize` determines how many results can be returned in a single call. |
| `maximumPageSize` | integer | no | range 0..1000; model default `0` | The maximum number of results that are returned per call. Use `nextPageToken` to obtain further pages of results. |
| `reverseOrder` | boolean | no | model default `false` | When set to `true`, returns the results in reverse order. By default the results are returned in descending order of the start time of the executions. |
| `executionFilter` | [WorkflowExecutionFilter](shapes-1.md#workflowexecutionfilter) | no |  | If specified, only workflow executions matching the workflow ID specified in the filter are returned.<br>Note:<br>`executionFilter`, `typeFilter` and `tagFilter` are mutually exclusive. You can specify at most one of these in a request. |

Response (`WorkflowExecutionInfos`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `executionInfos` | list<[WorkflowExecutionInfo](shapes-1.md#workflowexecutioninfo)> |  | The list of workflow information structures. |
| `nextPageToken` | string | length 0..2048 | If a `NextPageToken` was returned by a previous call, there are more results available. To retrieve the next page of results, make the call again using the returned token in `nextPageToken`. Keep all other arguments unchanged.<br>The configured `maximumPageSize` determines how many results can be returned in a single call. |

Errors: [`OperationNotPermittedFault`](shapes-1.md#operationnotpermittedfault), [`UnknownResourceFault`](shapes-1.md#unknownresourcefault)

### `ListTagsForResource`

- List tags for a given domain.
- HTTP: `POST /` with `X-Amz-Target: SimpleWorkflowService.ListTagsForResource`
- CLI: `aws swf list-tags-for-resource`
- boto3: `list_tags_for_resource` (client `swf`)
- IAM actions: `swf:ListTagsForResource`

Request (`ListTagsForResourceInput`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `resourceArn` | string | yes | length 1..1600 | The Amazon Resource Name (ARN) for the Amazon SWF domain. |

Response (`ListTagsForResourceOutput`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `tags` | list<[ResourceTag](shapes-1.md#resourcetag)> |  | An array of tags associated with the domain. |

Errors: [`LimitExceededFault`](shapes-1.md#limitexceededfault), [`OperationNotPermittedFault`](shapes-1.md#operationnotpermittedfault), [`UnknownResourceFault`](shapes-1.md#unknownresourcefault)

### `ListWorkflowTypes`

- Returns information about workflow types in the specified domain. The results may be split into multiple pages that can be retrieved by making the call repeatedly.<br>Access Control<br>You can use IAM policies to control this action's access to Amazon SWF resources as follows:<br>- Use a `Resource` element with the domain name to limit the action to only specified domains.<br>- Use an `Action` element to allow or deny permission to call this action.<br>- You cannot use an IAM policy to constrain this action's parameters.<br>If the caller doesn't have sufficient permissions to invoke the action, or the parameter values fall outside the specified constraints, the action fails. The associated event attribute's `cause` parameter is set to `OPERATION_NOT_PERMITTED`. For details and example IAM policies, see [Using IAM to Manage Access to Amazon SWF Workflows](https://docs.aws.amazon.com/amazonswf/latest/developerguide/swf-dev-iam.html) in the Amazon SWF Developer Guide.
- HTTP: `POST /` with `X-Amz-Target: SimpleWorkflowService.ListWorkflowTypes`
- CLI: `aws swf list-workflow-types`
- boto3: `list_workflow_types` (client `swf`)
- IAM actions: `swf:ListWorkflowTypes`
- Paginated: inputToken `nextPageToken`, outputToken `nextPageToken`, items `typeInfos`, pageSize `maximumPageSize`

Request (`ListWorkflowTypesInput`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `domain` | string | yes | length 1..256 | The name of the domain in which the workflow types have been registered. |
| `name` | string | no | length 1..256 | If specified, lists the workflow type with this name. |
| `registrationStatus` | [RegistrationStatus](shapes-1.md#registrationstatus) | yes |  | Specifies the registration status of the workflow types to list. |
| `nextPageToken` | string | no | length 0..2048 | If `NextPageToken` is returned there are more results available. The value of `NextPageToken` is a unique pagination token for each page. Make the call again using the returned token to retrieve the next page. Keep all other arguments unchanged. Each pagination token expires after 24 hours. Using an expired pagination token will return a `400` error: "`Specified token has exceeded its maximum lifetime`".<br>The configured `maximumPageSize` determines how many results can be returned in a single call. |
| `maximumPageSize` | integer | no | range 0..1000; model default `0` | The maximum number of results that are returned per call. Use `nextPageToken` to obtain further pages of results. |
| `reverseOrder` | boolean | no | model default `false` | When set to `true`, returns the results in reverse order. By default the results are returned in ascending alphabetical order of the `name` of the workflow types. |

Response (`WorkflowTypeInfos`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `typeInfos` | list<[WorkflowTypeInfo](shapes-2.md#workflowtypeinfo)> |  | The list of workflow type information. |
| `nextPageToken` | string | length 0..2048 | If a `NextPageToken` was returned by a previous call, there are more results available. To retrieve the next page of results, make the call again using the returned token in `nextPageToken`. Keep all other arguments unchanged.<br>The configured `maximumPageSize` determines how many results can be returned in a single call. |

Errors: [`OperationNotPermittedFault`](shapes-1.md#operationnotpermittedfault), [`UnknownResourceFault`](shapes-1.md#unknownresourcefault)

### `PollForActivityTask`

- Used by workers to get an ActivityTask from the specified activity `taskList`. This initiates a long poll, where the service holds the HTTP connection open and responds as soon as a task becomes available. The maximum time the service holds on to the request before responding is 60 seconds. If no task is available within 60 seconds, the poll returns an empty result. An empty result, in this context, means that an ActivityTask is returned, but that the value of taskToken is an empty string. If a task is returned, the worker should use its type to identify and process it correctly.<br>Important:<br>Workers should set their client side socket timeout to at least 70 seconds (10 seconds higher than the maximum time service may hold the poll request).<br>Access Control<br>You can use IAM policies to control this action's access to Amazon SWF resources as follows:<br>- Use a `Resource` element with the domain name to limit the action to only specified domains.<br>- Use an `Action` element to allow or deny permission to call this action.<br>- Constrain the `taskList.name` parameter by using a `Condition` element with the `swf:taskList.name` key to allow the action to access only certain task lists.<br>If the caller doesn't have sufficient permissions to invoke the action, or the parameter values fall outside the specified constraints, the action fails. The associated event attribute's `cause` parameter is set to `OPERATION_NOT_PERMITTED`. For details and example IAM policies, see [Using IAM to Manage Access to Amazon SWF Workflows](https://docs.aws.amazon.com/amazonswf/latest/developerguide/swf-dev-iam.html) in the Amazon SWF Developer Guide.
- HTTP: `POST /` with `X-Amz-Target: SimpleWorkflowService.PollForActivityTask`
- CLI: `aws swf poll-for-activity-task`
- boto3: `poll_for_activity_task` (client `swf`)
- IAM actions: `swf:PollForActivityTask`

Request (`PollForActivityTaskInput`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `domain` | string | yes | length 1..256 | The name of the domain that contains the task lists being polled. |
| `taskList` | [TaskList](shapes-1.md#tasklist) | yes |  | Specifies the task list to poll for activity tasks.<br>The specified string must not start or end with whitespace. It must not contain a `:` (colon), `/` (slash), `\|` (vertical bar), or any control characters (`\u0000-\u001f` \| `\u007f-\u009f`). Also, it must not be the literal string `arn`. |
| `identity` | string | no | length 0..256 | Identity of the worker making the request, recorded in the `ActivityTaskStarted` event in the workflow history. This enables diagnostic tracing when problems arise. The form of this identity is user defined. |

Response (`ActivityTask`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `taskToken` | string | length 1..1024 | The opaque string used as a handle on the task. This token is used by workers to communicate progress and response information back to the system about the task. |
| `activityId` | string | length 1..256 | The unique ID of the task. |
| `startedEventId` | long | model default `0` | The ID of the `ActivityTaskStarted` event recorded in the history. |
| `workflowExecution` | [WorkflowExecution](shapes-1.md#workflowexecution) |  | The workflow execution that started this activity task. |
| `activityType` | [ActivityType](shapes-1.md#activitytype) |  | The type of this activity task. |
| `input` | string | length 0..32768 | The inputs provided when the activity task was scheduled. The form of the input is user defined and should be meaningful to the activity implementation. |

Errors: [`LimitExceededFault`](shapes-1.md#limitexceededfault), [`OperationNotPermittedFault`](shapes-1.md#operationnotpermittedfault), [`UnknownResourceFault`](shapes-1.md#unknownresourcefault)

### `PollForDecisionTask`

- Used by deciders to get a DecisionTask from the specified decision `taskList`. A decision task may be returned for any open workflow execution that is using the specified task list. The task includes a paginated view of the history of the workflow execution. The decider should use the workflow type and the history to determine how to properly handle the task.<br>This action initiates a long poll, where the service holds the HTTP connection open and responds as soon a task becomes available. If no decision task is available in the specified task list before the timeout of 60 seconds expires, an empty result is returned. An empty result, in this context, means that a DecisionTask is returned, but that the value of taskToken is an empty string.<br>Important:<br>Deciders should set their client side socket timeout to at least 70 seconds (10 seconds higher than the timeout).<br>Important:<br>Because the number of workflow history events for a single workflow execution might be very large, the result returned might be split up across a number of pages. To retrieve subsequent pages, make additional calls to `PollForDecisionTask` using the `nextPageToken` returned by the initial call. Note that you do not call `GetWorkflowExecutionHistory` with this `nextPageToken`. Instead, call `PollForDecisionTask` again.<br>Access Control<br>You can use IAM policies to control this action's access to Amazon SWF resources as follows:<br>- Use a `Resource` element with the domain name to limit the action to only specified domains.<br>- Use an `Action` element to allow or deny permission to call this action.<br>- Constrain the `taskList.name` parameter by using a `Condition` element with the `swf:taskList.name` key to allow the action to access only certain task lists.<br>If the caller doesn't have sufficient permissions to invoke the action, or the parameter values fall outside the specified constraints, the action fails. The associated event attribute's `cause` parameter is set to `OPERATION_NOT_PERMITTED`. For details and example IAM policies, see [Using IAM to Manage Access to Amazon SWF Workflows](https://docs.aws.amazon.com/amazonswf/latest/developerguide/swf-dev-iam.html) in the Amazon SWF Developer Guide.
- HTTP: `POST /` with `X-Amz-Target: SimpleWorkflowService.PollForDecisionTask`
- CLI: `aws swf poll-for-decision-task`
- boto3: `poll_for_decision_task` (client `swf`)
- IAM actions: `swf:PollForDecisionTask`
- Paginated: inputToken `nextPageToken`, outputToken `nextPageToken`, items `events`, pageSize `maximumPageSize`

Request (`PollForDecisionTaskInput`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `domain` | string | yes | length 1..256 | The name of the domain containing the task lists to poll. |
| `taskList` | [TaskList](shapes-1.md#tasklist) | yes |  | Specifies the task list to poll for decision tasks.<br>The specified string must not contain a `:` (colon), `/` (slash), `\|` (vertical bar), or any control characters (`\u0000-\u001f` \| `\u007f-\u009f`). Also, it must not be the literal string `arn`. |
| `identity` | string | no | length 0..256 | Identity of the decider making the request, which is recorded in the DecisionTaskStarted event in the workflow history. This enables diagnostic tracing when problems arise. The form of this identity is user defined. |
| `nextPageToken` | string | no | length 0..2048 | If `NextPageToken` is returned there are more results available. The value of `NextPageToken` is a unique pagination token for each page. Make the call again using the returned token to retrieve the next page. Keep all other arguments unchanged. Each pagination token expires after 24 hours. Using an expired pagination token will return a `400` error: "`Specified token has exceeded its maximum lifetime`".<br>The configured `maximumPageSize` determines how many results can be returned in a single call.<br>Note:<br>The `nextPageToken` returned by this action cannot be used with GetWorkflowExecutionHistory to get the next page. You must call PollForDecisionTask again (with the `nextPageToken`) to retrieve the next page of history records. Calling PollForDecisionTask with a `nextPageToken` doesn't return a new decision task. |
| `maximumPageSize` | integer | no | range 0..1000; model default `0` | The maximum number of results that are returned per call. Use `nextPageToken` to obtain further pages of results.<br>This is an upper limit only; the actual number of results returned per call may be fewer than the specified maximum. |
| `reverseOrder` | boolean | no | model default `false` | When set to `true`, returns the events in reverse order. By default the results are returned in ascending order of the `eventTimestamp` of the events. |
| `startAtPreviousStartedEvent` | boolean | no | model default `false` | When set to `true`, returns the events with `eventTimestamp` greater than or equal to `eventTimestamp` of the most recent `DecisionTaskStarted` event. By default, this parameter is set to `false`. |

Response (`DecisionTask`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `taskToken` | string | length 1..1024 | The opaque string used as a handle on the task. This token is used by workers to communicate progress and response information back to the system about the task. |
| `startedEventId` | long | model default `0` | The ID of the `DecisionTaskStarted` event recorded in the history. |
| `workflowExecution` | [WorkflowExecution](shapes-1.md#workflowexecution) |  | The workflow execution for which this decision task was created. |
| `workflowType` | [WorkflowType](shapes-1.md#workflowtype) |  | The type of the workflow execution for which this decision task was created. |
| `events` | list<[HistoryEvent](shapes-2.md#historyevent)> |  | A paginated list of history events of the workflow execution. The decider uses this during the processing of the decision task. |
| `nextPageToken` | string | length 0..2048 | If a `NextPageToken` was returned by a previous call, there are more results available. To retrieve the next page of results, make the call again using the returned token in `nextPageToken`. Keep all other arguments unchanged.<br>The configured `maximumPageSize` determines how many results can be returned in a single call. |
| `previousStartedEventId` | long | model default `0` | The ID of the DecisionTaskStarted event of the previous decision task of this workflow execution that was processed by the decider. This can be used to determine the events in the history new since the last decision task received by the decider. |

Errors: [`LimitExceededFault`](shapes-1.md#limitexceededfault), [`OperationNotPermittedFault`](shapes-1.md#operationnotpermittedfault), [`UnknownResourceFault`](shapes-1.md#unknownresourcefault)

### `RecordActivityTaskHeartbeat`

- Used by activity workers to report to the service that the ActivityTask represented by the specified `taskToken` is still making progress. The worker can also specify details of the progress, for example percent complete, using the `details` parameter. This action can also be used by the worker as a mechanism to check if cancellation is being requested for the activity task. If a cancellation is being attempted for the specified task, then the boolean `cancelRequested` flag returned by the service is set to `true`.<br>This action resets the `taskHeartbeatTimeout` clock. The `taskHeartbeatTimeout` is specified in RegisterActivityType.<br>This action doesn't in itself create an event in the workflow execution history. However, if the task times out, the workflow execution history contains a `ActivityTaskTimedOut` event that contains the information from the last heartbeat generated by the activity worker.<br>Note:<br>The `taskStartToCloseTimeout` of an activity type is the maximum duration of an activity task, regardless of the number of RecordActivityTaskHeartbeat requests received. The `taskStartToCloseTimeout` is also specified in RegisterActivityType.<br>Note:<br>This operation is only useful for long-lived activities to report liveliness of the task and to determine if a cancellation is being attempted.<br>Important:<br>If the `cancelRequested` flag returns `true`, a cancellation is being attempted. If the worker can cancel the activity, it should respond with RespondActivityTaskCanceled. Otherwise, it should ignore the cancellation request.<br>Access Control<br>You can use IAM policies to control this action's access to Amazon SWF resources as follows:<br>- Use a `Resource` element with the domain name to limit the action to only specified domains.<br>- Use an `Action` element to allow or deny permission to call this action.<br>- You cannot use an IAM policy to constrain this action's parameters.<br>If the caller doesn't have sufficient permissions to invoke the action, or the parameter values fall outside the specified constraints, the action fails. The associated event attribute's `cause` parameter is set to `OPERATION_NOT_PERMITTED`. For details and example IAM policies, see [Using IAM to Manage Access to Amazon SWF Workflows](https://docs.aws.amazon.com/amazonswf/latest/developerguide/swf-dev-iam.html) in the Amazon SWF Developer Guide.
- HTTP: `POST /` with `X-Amz-Target: SimpleWorkflowService.RecordActivityTaskHeartbeat`
- CLI: `aws swf record-activity-task-heartbeat`
- boto3: `record_activity_task_heartbeat` (client `swf`)
- IAM actions: `swf:RecordActivityTaskHeartbeat`

Request (`RecordActivityTaskHeartbeatInput`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `taskToken` | string | yes | length 1..1024 | The `taskToken` of the ActivityTask.<br>Important:<br>`taskToken` is generated by the service and should be treated as an opaque value. If the task is passed to another process, its `taskToken` must also be passed. This enables it to provide its progress and respond with results. |
| `details` | string | no | length 0..2048 | If specified, contains details about the progress of the task. |

Response (`ActivityTaskStatus`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `cancelRequested` | boolean | model default `false` | Set to `true` if cancellation of the task is requested. |

Errors: [`OperationNotPermittedFault`](shapes-1.md#operationnotpermittedfault), [`UnknownResourceFault`](shapes-1.md#unknownresourcefault)

### `RegisterActivityType`

- Registers a new activity type along with its configuration settings in the specified domain.<br>Important:<br>A `TypeAlreadyExists` fault is returned if the type already exists in the domain. You cannot change any configuration settings of the type after its registration, and it must be registered as a new version.<br>Access Control<br>You can use IAM policies to control this action's access to Amazon SWF resources as follows:<br>- Use a `Resource` element with the domain name to limit the action to only specified domains.<br>- Use an `Action` element to allow or deny permission to call this action.<br>- Constrain the following parameters by using a `Condition` element with the appropriate keys.<br>- `defaultTaskList.name`: String constraint. The key is `swf:defaultTaskList.name`.<br>- `name`: String constraint. The key is `swf:name`.<br>- `version`: String constraint. The key is `swf:version`.<br>If the caller doesn't have sufficient permissions to invoke the action, or the parameter values fall outside the specified constraints, the action fails. The associated event attribute's `cause` parameter is set to `OPERATION_NOT_PERMITTED`. For details and example IAM policies, see [Using IAM to Manage Access to Amazon SWF Workflows](https://docs.aws.amazon.com/amazonswf/latest/developerguide/swf-dev-iam.html) in the Amazon SWF Developer Guide.
- HTTP: `POST /` with `X-Amz-Target: SimpleWorkflowService.RegisterActivityType`
- CLI: `aws swf register-activity-type`
- boto3: `register_activity_type` (client `swf`)
- IAM actions: `swf:RegisterActivityType`

Request (`RegisterActivityTypeInput`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `domain` | string | yes | length 1..256 | The name of the domain in which this activity is to be registered. |
| `name` | string | yes | length 1..256 | The name of the activity type within the domain.<br>The specified string must not contain a `:` (colon), `/` (slash), `\|` (vertical bar), or any control characters (`\u0000-\u001f` \| `\u007f-\u009f`). Also, it must not be the literal string `arn`. |
| `version` | string | yes | length 1..64 | The version of the activity type.<br>Note:<br>The activity type consists of the name and version, the combination of which must be unique within the domain.<br>The specified string must not contain a `:` (colon), `/` (slash), `\|` (vertical bar), or any control characters (`\u0000-\u001f` \| `\u007f-\u009f`). Also, it must not be the literal string `arn`. |
| `description` | string | no | length 0..1024 | A textual description of the activity type. |
| `defaultTaskStartToCloseTimeout` | string | no | length 0..8 | If set, specifies the default maximum duration that a worker can take to process tasks of this activity type. This default can be overridden when scheduling an activity task using the `ScheduleActivityTask` Decision.<br>The duration is specified in seconds, an integer greater than or equal to `0`. You can use `NONE` to specify unlimited duration. |
| `defaultTaskHeartbeatTimeout` | string | no | length 0..8 | If set, specifies the default maximum time before which a worker processing a task of this type must report progress by calling RecordActivityTaskHeartbeat. If the timeout is exceeded, the activity task is automatically timed out. This default can be overridden when scheduling an activity task using the `ScheduleActivityTask` Decision. If the activity worker subsequently attempts to record a heartbeat or returns a result, the activity worker receives an `UnknownResource` fault. In this case, Amazon SWF no longer considers the activity task to be valid; the activity worker should clean up the activity task.<br>The duration is specified in seconds, an integer greater than or equal to `0`. You can use `NONE` to specify unlimited duration. |
| `defaultTaskList` | [TaskList](shapes-1.md#tasklist) | no |  | If set, specifies the default task list to use for scheduling tasks of this activity type. This default task list is used if a task list isn't provided when a task is scheduled through the `ScheduleActivityTask` Decision. |
| `defaultTaskPriority` | string | no |  | The default task priority to assign to the activity type. If not assigned, then `0` is used. Valid values are integers that range from Java's `Integer.MIN_VALUE` (-2147483648) to `Integer.MAX_VALUE` (2147483647). Higher numbers indicate higher priority.<br>For more information about setting task priority, see [Setting Task Priority](https://docs.aws.amazon.com/amazonswf/latest/developerguide/programming-priority.html) in the in the Amazon SWF Developer Guide.. |
| `defaultTaskScheduleToStartTimeout` | string | no | length 0..8 | If set, specifies the default maximum duration that a task of this activity type can wait before being assigned to a worker. This default can be overridden when scheduling an activity task using the `ScheduleActivityTask` Decision.<br>The duration is specified in seconds, an integer greater than or equal to `0`. You can use `NONE` to specify unlimited duration. |
| `defaultTaskScheduleToCloseTimeout` | string | no | length 0..8 | If set, specifies the default maximum duration for a task of this activity type. This default can be overridden when scheduling an activity task using the `ScheduleActivityTask` Decision.<br>The duration is specified in seconds, an integer greater than or equal to `0`. You can use `NONE` to specify unlimited duration. |

Response: none

Errors: [`LimitExceededFault`](shapes-1.md#limitexceededfault), [`OperationNotPermittedFault`](shapes-1.md#operationnotpermittedfault), [`TypeAlreadyExistsFault`](shapes-1.md#typealreadyexistsfault), [`UnknownResourceFault`](shapes-1.md#unknownresourcefault)

### `RegisterDomain`

- Registers a new domain.<br>Access Control<br>You can use IAM policies to control this action's access to Amazon SWF resources as follows:<br>- You cannot use an IAM policy to control domain access for this action. The name of the domain being registered is available as the resource of this action.<br>- Use an `Action` element to allow or deny permission to call this action.<br>- You cannot use an IAM policy to constrain this action's parameters.<br>If the caller doesn't have sufficient permissions to invoke the action, or the parameter values fall outside the specified constraints, the action fails. The associated event attribute's `cause` parameter is set to `OPERATION_NOT_PERMITTED`. For details and example IAM policies, see [Using IAM to Manage Access to Amazon SWF Workflows](https://docs.aws.amazon.com/amazonswf/latest/developerguide/swf-dev-iam.html) in the Amazon SWF Developer Guide.
- HTTP: `POST /` with `X-Amz-Target: SimpleWorkflowService.RegisterDomain`
- CLI: `aws swf register-domain`
- boto3: `register_domain` (client `swf`)
- IAM actions: `swf:RegisterDomain`, `swf:TagResource`

Request (`RegisterDomainInput`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `name` | string | yes | length 1..256 | Name of the domain to register. The name must be unique in the region that the domain is registered in.<br>The specified string must not start or end with whitespace. It must not contain a `:` (colon), `/` (slash), `\|` (vertical bar), or any control characters (`\u0000-\u001f` \| `\u007f-\u009f`). Also, it must not be the literal string `arn`. |
| `description` | string | no | length 0..1024 | A text description of the domain. |
| `workflowExecutionRetentionPeriodInDays` | string | yes | length 1..8 | The duration (in days) that records and histories of workflow executions on the domain should be kept by the service. After the retention period, the workflow execution isn't available in the results of visibility calls.<br>If you pass the value `NONE` or `0` (zero), then the workflow execution history isn't retained. As soon as the workflow execution completes, the execution record and its history are deleted.<br>The maximum workflow execution retention period is 90 days. For more information about Amazon SWF service limits, see: [Amazon SWF Service Limits](https://docs.aws.amazon.com/amazonswf/latest/developerguide/swf-dg-limits.html) in the Amazon SWF Developer Guide. |
| `tags` | list<[ResourceTag](shapes-1.md#resourcetag)> | no |  | Tags to be added when registering a domain.<br>Tags may only contain unicode letters, digits, whitespace, or these symbols: `_ . : / = + - @`. |

Response: none

Errors: [`DomainAlreadyExistsFault`](shapes-1.md#domainalreadyexistsfault), [`LimitExceededFault`](shapes-1.md#limitexceededfault), [`OperationNotPermittedFault`](shapes-1.md#operationnotpermittedfault), [`TooManyTagsFault`](shapes-1.md#toomanytagsfault)

### `RegisterWorkflowType`

- Registers a new workflow type and its configuration settings in the specified domain.<br>The retention period for the workflow history is set by the RegisterDomain action.<br>Important:<br>If the type already exists, then a `TypeAlreadyExists` fault is returned. You cannot change the configuration settings of a workflow type once it is registered and it must be registered as a new version.<br>Access Control<br>You can use IAM policies to control this action's access to Amazon SWF resources as follows:<br>- Use a `Resource` element with the domain name to limit the action to only specified domains.<br>- Use an `Action` element to allow or deny permission to call this action.<br>- Constrain the following parameters by using a `Condition` element with the appropriate keys.<br>- `defaultTaskList.name`: String constraint. The key is `swf:defaultTaskList.name`.<br>- `name`: String constraint. The key is `swf:name`.<br>- `version`: String constraint. The key is `swf:version`.<br>If the caller doesn't have sufficient permissions to invoke the action, or the parameter values fall outside the specified constraints, the action fails. The associated event attribute's `cause` parameter is set to `OPERATION_NOT_PERMITTED`. For details and example IAM policies, see [Using IAM to Manage Access to Amazon SWF Workflows](https://docs.aws.amazon.com/amazonswf/latest/developerguide/swf-dev-iam.html) in the Amazon SWF Developer Guide.
- HTTP: `POST /` with `X-Amz-Target: SimpleWorkflowService.RegisterWorkflowType`
- CLI: `aws swf register-workflow-type`
- boto3: `register_workflow_type` (client `swf`)
- IAM actions: `swf:RegisterWorkflowType`, `iam:PassRole`

Request (`RegisterWorkflowTypeInput`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `domain` | string | yes | length 1..256 | The name of the domain in which to register the workflow type. |
| `name` | string | yes | length 1..256 | The name of the workflow type.<br>The specified string must not contain a `:` (colon), `/` (slash), `\|` (vertical bar), or any control characters (`\u0000-\u001f` \| `\u007f-\u009f`). Also, it must not be the literal string `arn`. |
| `version` | string | yes | length 1..64 | The version of the workflow type.<br>Note:<br>The workflow type consists of the name and version, the combination of which must be unique within the domain. To get a list of all currently registered workflow types, use the ListWorkflowTypes action.<br>The specified string must not contain a `:` (colon), `/` (slash), `\|` (vertical bar), or any control characters (`\u0000-\u001f` \| `\u007f-\u009f`). Also, it must not be the literal string `arn`. |
| `description` | string | no | length 0..1024 | Textual description of the workflow type. |
| `defaultTaskStartToCloseTimeout` | string | no | length 0..8 | If set, specifies the default maximum duration of decision tasks for this workflow type. This default can be overridden when starting a workflow execution using the StartWorkflowExecution action or the `StartChildWorkflowExecution` Decision.<br>The duration is specified in seconds, an integer greater than or equal to `0`. You can use `NONE` to specify unlimited duration. |
| `defaultExecutionStartToCloseTimeout` | string | no | length 0..8 | If set, specifies the default maximum duration for executions of this workflow type. You can override this default when starting an execution through the StartWorkflowExecution Action or `StartChildWorkflowExecution` Decision.<br>The duration is specified in seconds; an integer greater than or equal to 0. Unlike some of the other timeout parameters in Amazon SWF, you cannot specify a value of "NONE" for `defaultExecutionStartToCloseTimeout`; there is a one-year max limit on the time that a workflow execution can run. Exceeding this limit always causes the workflow execution to time out. |
| `defaultTaskList` | [TaskList](shapes-1.md#tasklist) | no |  | If set, specifies the default task list to use for scheduling decision tasks for executions of this workflow type. This default is used only if a task list isn't provided when starting the execution through the StartWorkflowExecution Action or `StartChildWorkflowExecution` Decision. |
| `defaultTaskPriority` | string | no |  | The default task priority to assign to the workflow type. If not assigned, then `0` is used. Valid values are integers that range from Java's `Integer.MIN_VALUE` (-2147483648) to `Integer.MAX_VALUE` (2147483647). Higher numbers indicate higher priority.<br>For more information about setting task priority, see [Setting Task Priority](https://docs.aws.amazon.com/amazonswf/latest/developerguide/programming-priority.html) in the Amazon SWF Developer Guide. |
| `defaultChildPolicy` | [ChildPolicy](shapes-1.md#childpolicy) | no |  | If set, specifies the default policy to use for the child workflow executions when a workflow execution of this type is terminated, by calling the TerminateWorkflowExecution action explicitly or due to an expired timeout. This default can be overridden when starting a workflow execution using the StartWorkflowExecution action or the `StartChildWorkflowExecution` Decision.<br>The supported child policies are:<br>- `TERMINATE` – The child executions are terminated.<br>- `REQUEST_CANCEL` – A request to cancel is attempted for each child execution by recording a `WorkflowExecutionCancelRequested` event in its history. It is up to the decider to take appropriate actions when it receives an execution history with this event.<br>- `ABANDON` – No action is taken. The child executions continue to run. |
| `defaultLambdaRole` | string | no | length 1..1600 | The default IAM role attached to this workflow type.<br>Note:<br>Executions of this workflow type need IAM roles to invoke Lambda functions. If you don't specify an IAM role when you start this workflow type, the default Lambda role is attached to the execution. For more information, see [https://docs.aws.amazon.com/amazonswf/latest/developerguide/lambda-task.html](https://docs.aws.amazon.com/amazonswf/latest/developerguide/lambda-task.html) in the Amazon SWF Developer Guide. |

Response: none

Errors: [`LimitExceededFault`](shapes-1.md#limitexceededfault), [`OperationNotPermittedFault`](shapes-1.md#operationnotpermittedfault), [`TypeAlreadyExistsFault`](shapes-1.md#typealreadyexistsfault), [`UnknownResourceFault`](shapes-1.md#unknownresourcefault)

### `RequestCancelWorkflowExecution`

- Records a `WorkflowExecutionCancelRequested` event in the currently running workflow execution identified by the given domain, workflowId, and runId. This logically requests the cancellation of the workflow execution as a whole. It is up to the decider to take appropriate actions when it receives an execution history with this event.<br>Note:<br>If the runId isn't specified, the `WorkflowExecutionCancelRequested` event is recorded in the history of the current open workflow execution with the specified workflowId in the domain.<br>Note:<br>Because this action allows the workflow to properly clean up and gracefully close, it should be used instead of TerminateWorkflowExecution when possible.<br>Access Control<br>You can use IAM policies to control this action's access to Amazon SWF resources as follows:<br>- Use a `Resource` element with the domain name to limit the action to only specified domains.<br>- Use an `Action` element to allow or deny permission to call this action.<br>- You cannot use an IAM policy to constrain this action's parameters.<br>If the caller doesn't have sufficient permissions to invoke the action, or the parameter values fall outside the specified constraints, the action fails. The associated event attribute's `cause` parameter is set to `OPERATION_NOT_PERMITTED`. For details and example IAM policies, see [Using IAM to Manage Access to Amazon SWF Workflows](https://docs.aws.amazon.com/amazonswf/latest/developerguide/swf-dev-iam.html) in the Amazon SWF Developer Guide.
- HTTP: `POST /` with `X-Amz-Target: SimpleWorkflowService.RequestCancelWorkflowExecution`
- CLI: `aws swf request-cancel-workflow-execution`
- boto3: `request_cancel_workflow_execution` (client `swf`)
- IAM actions: `swf:RequestCancelWorkflowExecution`

Request (`RequestCancelWorkflowExecutionInput`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `domain` | string | yes | length 1..256 | The name of the domain containing the workflow execution to cancel. |
| `workflowId` | string | yes | length 1..256 | The workflowId of the workflow execution to cancel. |
| `runId` | string | no | length 0..64 | The runId of the workflow execution to cancel. |

Response: none

Errors: [`OperationNotPermittedFault`](shapes-1.md#operationnotpermittedfault), [`UnknownResourceFault`](shapes-1.md#unknownresourcefault)

### `RespondActivityTaskCanceled`

- Used by workers to tell the service that the ActivityTask identified by the `taskToken` was successfully canceled. Additional `details` can be provided using the `details` argument.<br>These `details` (if provided) appear in the `ActivityTaskCanceled` event added to the workflow history.<br>Important:<br>Only use this operation if the `canceled` flag of a RecordActivityTaskHeartbeat request returns `true` and if the activity can be safely undone or abandoned.<br>A task is considered open from the time that it is scheduled until it is closed. Therefore a task is reported as open while a worker is processing it. A task is closed after it has been specified in a call to RespondActivityTaskCompleted, RespondActivityTaskCanceled, RespondActivityTaskFailed, or the task has [timed out](https://docs.aws.amazon.com/amazonswf/latest/developerguide/swf-dg-basic.html#swf-dev-timeout-types).<br>Access Control<br>You can use IAM policies to control this action's access to Amazon SWF resources as follows:<br>- Use a `Resource` element with the domain name to limit the action to only specified domains.<br>- Use an `Action` element to allow or deny permission to call this action.<br>- You cannot use an IAM policy to constrain this action's parameters.<br>If the caller doesn't have sufficient permissions to invoke the action, or the parameter values fall outside the specified constraints, the action fails. The associated event attribute's `cause` parameter is set to `OPERATION_NOT_PERMITTED`. For details and example IAM policies, see [Using IAM to Manage Access to Amazon SWF Workflows](https://docs.aws.amazon.com/amazonswf/latest/developerguide/swf-dev-iam.html) in the Amazon SWF Developer Guide.
- HTTP: `POST /` with `X-Amz-Target: SimpleWorkflowService.RespondActivityTaskCanceled`
- CLI: `aws swf respond-activity-task-canceled`
- boto3: `respond_activity_task_canceled` (client `swf`)
- IAM actions: `swf:RespondActivityTaskCanceled`

Request (`RespondActivityTaskCanceledInput`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `taskToken` | string | yes | length 1..1024 | The `taskToken` of the ActivityTask.<br>Important:<br>`taskToken` is generated by the service and should be treated as an opaque value. If the task is passed to another process, its `taskToken` must also be passed. This enables it to provide its progress and respond with results. |
| `details` | string | no | length 0..32768 | Information about the cancellation. |

Response: none

Errors: [`OperationNotPermittedFault`](shapes-1.md#operationnotpermittedfault), [`UnknownResourceFault`](shapes-1.md#unknownresourcefault)

### `RespondActivityTaskCompleted`

- Used by workers to tell the service that the ActivityTask identified by the `taskToken` completed successfully with a `result` (if provided). The `result` appears in the `ActivityTaskCompleted` event in the workflow history.<br>Important:<br>If the requested task doesn't complete successfully, use RespondActivityTaskFailed instead. If the worker finds that the task is canceled through the `canceled` flag returned by RecordActivityTaskHeartbeat, it should cancel the task, clean up and then call RespondActivityTaskCanceled.<br>A task is considered open from the time that it is scheduled until it is closed. Therefore a task is reported as open while a worker is processing it. A task is closed after it has been specified in a call to RespondActivityTaskCompleted, RespondActivityTaskCanceled, RespondActivityTaskFailed, or the task has [timed out](https://docs.aws.amazon.com/amazonswf/latest/developerguide/swf-dg-basic.html#swf-dev-timeout-types).<br>Access Control<br>You can use IAM policies to control this action's access to Amazon SWF resources as follows:<br>- Use a `Resource` element with the domain name to limit the action to only specified domains.<br>- Use an `Action` element to allow or deny permission to call this action.<br>- You cannot use an IAM policy to constrain this action's parameters.<br>If the caller doesn't have sufficient permissions to invoke the action, or the parameter values fall outside the specified constraints, the action fails. The associated event attribute's `cause` parameter is set to `OPERATION_NOT_PERMITTED`. For details and example IAM policies, see [Using IAM to Manage Access to Amazon SWF Workflows](https://docs.aws.amazon.com/amazonswf/latest/developerguide/swf-dev-iam.html) in the Amazon SWF Developer Guide.
- HTTP: `POST /` with `X-Amz-Target: SimpleWorkflowService.RespondActivityTaskCompleted`
- CLI: `aws swf respond-activity-task-completed`
- boto3: `respond_activity_task_completed` (client `swf`)
- IAM actions: `swf:RespondActivityTaskCompleted`

Request (`RespondActivityTaskCompletedInput`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `taskToken` | string | yes | length 1..1024 | The `taskToken` of the ActivityTask.<br>Important:<br>`taskToken` is generated by the service and should be treated as an opaque value. If the task is passed to another process, its `taskToken` must also be passed. This enables it to provide its progress and respond with results. |
| `result` | string | no | length 0..32768 | The result of the activity task. It is a free form string that is implementation specific. |

Response: none

Errors: [`OperationNotPermittedFault`](shapes-1.md#operationnotpermittedfault), [`UnknownResourceFault`](shapes-1.md#unknownresourcefault)

### `RespondActivityTaskFailed`

- Used by workers to tell the service that the ActivityTask identified by the `taskToken` has failed with `reason` (if specified). The `reason` and `details` appear in the `ActivityTaskFailed` event added to the workflow history.<br>A task is considered open from the time that it is scheduled until it is closed. Therefore a task is reported as open while a worker is processing it. A task is closed after it has been specified in a call to RespondActivityTaskCompleted, RespondActivityTaskCanceled, RespondActivityTaskFailed, or the task has [timed out](https://docs.aws.amazon.com/amazonswf/latest/developerguide/swf-dg-basic.html#swf-dev-timeout-types).<br>Access Control<br>You can use IAM policies to control this action's access to Amazon SWF resources as follows:<br>- Use a `Resource` element with the domain name to limit the action to only specified domains.<br>- Use an `Action` element to allow or deny permission to call this action.<br>- You cannot use an IAM policy to constrain this action's parameters.<br>If the caller doesn't have sufficient permissions to invoke the action, or the parameter values fall outside the specified constraints, the action fails. The associated event attribute's `cause` parameter is set to `OPERATION_NOT_PERMITTED`. For details and example IAM policies, see [Using IAM to Manage Access to Amazon SWF Workflows](https://docs.aws.amazon.com/amazonswf/latest/developerguide/swf-dev-iam.html) in the Amazon SWF Developer Guide.
- HTTP: `POST /` with `X-Amz-Target: SimpleWorkflowService.RespondActivityTaskFailed`
- CLI: `aws swf respond-activity-task-failed`
- boto3: `respond_activity_task_failed` (client `swf`)
- IAM actions: `swf:RespondActivityTaskFailed`

Request (`RespondActivityTaskFailedInput`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `taskToken` | string | yes | length 1..1024 | The `taskToken` of the ActivityTask.<br>Important:<br>`taskToken` is generated by the service and should be treated as an opaque value. If the task is passed to another process, its `taskToken` must also be passed. This enables it to provide its progress and respond with results. |
| `reason` | string | no | length 0..256 | Description of the error that may assist in diagnostics. |
| `details` | string | no | length 0..32768 | Detailed information about the failure. |

Response: none

Errors: [`OperationNotPermittedFault`](shapes-1.md#operationnotpermittedfault), [`UnknownResourceFault`](shapes-1.md#unknownresourcefault)

### `RespondDecisionTaskCompleted`

- Used by deciders to tell the service that the DecisionTask identified by the `taskToken` has successfully completed. The `decisions` argument specifies the list of decisions made while processing the task.<br>A `DecisionTaskCompleted` event is added to the workflow history. The `executionContext` specified is attached to the event in the workflow execution history.<br>Access Control<br>If an IAM policy grants permission to use `RespondDecisionTaskCompleted`, it can express permissions for the list of decisions in the `decisions` parameter. Each of the decisions has one or more parameters, much like a regular API call. To allow for policies to be as readable as possible, you can express permissions on decisions as if they were actual API calls, including applying conditions to some parameters. For more information, see [Using IAM to Manage Access to Amazon SWF Workflows](https://docs.aws.amazon.com/amazonswf/latest/developerguide/swf-dev-iam.html) in the Amazon SWF Developer Guide.
- HTTP: `POST /` with `X-Amz-Target: SimpleWorkflowService.RespondDecisionTaskCompleted`
- CLI: `aws swf respond-decision-task-completed`
- boto3: `respond_decision_task_completed` (client `swf`)
- IAM actions: `swf:RespondDecisionTaskCompleted`, `iam:PassRole`

Request (`RespondDecisionTaskCompletedInput`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `taskToken` | string | yes | length 1..1024 | The `taskToken` from the DecisionTask.<br>Important:<br>`taskToken` is generated by the service and should be treated as an opaque value. If the task is passed to another process, its `taskToken` must also be passed. This enables it to provide its progress and respond with results. |
| `decisions` | list<[Decision](shapes-1.md#decision)> | no |  | The list of decisions (possibly empty) made by the decider while processing this decision task. See the docs for the Decision structure for details. |
| `executionContext` | string | no | length 0..32768 | User defined context to add to workflow execution. |
| `taskList` | [TaskList](shapes-1.md#tasklist) | no |  | The task list to use for the future decision tasks of this workflow execution. This list overrides the original task list you specified while starting the workflow execution. |
| `taskListScheduleToStartTimeout` | string | no | length 0..8 | Specifies a timeout (in seconds) for the task list override. When this parameter is missing, the task list override is permanent. This parameter makes it possible to temporarily override the task list. If a decision task scheduled on the override task list is not started within the timeout, the decision task will time out. Amazon SWF will revert the override and schedule a new decision task to the original task list.<br>If a decision task scheduled on the override task list is started within the timeout, but not completed within the start-to-close timeout, Amazon SWF will also revert the override and schedule a new decision task to the original task list. |

Response: none

Errors: [`OperationNotPermittedFault`](shapes-1.md#operationnotpermittedfault), [`UnknownResourceFault`](shapes-1.md#unknownresourcefault)

### `SignalWorkflowExecution`

- Records a `WorkflowExecutionSignaled` event in the workflow execution history and creates a decision task for the workflow execution identified by the given domain, workflowId and runId. The event is recorded with the specified user defined signalName and input (if provided).<br>Note:<br>If a runId isn't specified, then the `WorkflowExecutionSignaled` event is recorded in the history of the current open workflow with the matching workflowId in the domain.<br>Note:<br>If the specified workflow execution isn't open, this method fails with `UnknownResource`.<br>Access Control<br>You can use IAM policies to control this action's access to Amazon SWF resources as follows:<br>- Use a `Resource` element with the domain name to limit the action to only specified domains.<br>- Use an `Action` element to allow or deny permission to call this action.<br>- You cannot use an IAM policy to constrain this action's parameters.<br>If the caller doesn't have sufficient permissions to invoke the action, or the parameter values fall outside the specified constraints, the action fails. The associated event attribute's `cause` parameter is set to `OPERATION_NOT_PERMITTED`. For details and example IAM policies, see [Using IAM to Manage Access to Amazon SWF Workflows](https://docs.aws.amazon.com/amazonswf/latest/developerguide/swf-dev-iam.html) in the Amazon SWF Developer Guide.
- HTTP: `POST /` with `X-Amz-Target: SimpleWorkflowService.SignalWorkflowExecution`
- CLI: `aws swf signal-workflow-execution`
- boto3: `signal_workflow_execution` (client `swf`)
- IAM actions: `swf:SignalWorkflowExecution`

Request (`SignalWorkflowExecutionInput`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `domain` | string | yes | length 1..256 | The name of the domain containing the workflow execution to signal. |
| `workflowId` | string | yes | length 1..256 | The workflowId of the workflow execution to signal. |
| `runId` | string | no | length 0..64 | The runId of the workflow execution to signal. |
| `signalName` | string | yes | length 1..256 | The name of the signal. This name must be meaningful to the target workflow. |
| `input` | string | no | length 0..32768 | Data to attach to the `WorkflowExecutionSignaled` event in the target workflow execution's history. |

Response: none

Errors: [`OperationNotPermittedFault`](shapes-1.md#operationnotpermittedfault), [`UnknownResourceFault`](shapes-1.md#unknownresourcefault)

### `StartWorkflowExecution`

- Starts an execution of the workflow type in the specified domain using the provided `workflowId` and input data.<br>This action returns the newly started workflow execution.<br>Access Control<br>You can use IAM policies to control this action's access to Amazon SWF resources as follows:<br>- Use a `Resource` element with the domain name to limit the action to only specified domains.<br>- Use an `Action` element to allow or deny permission to call this action.<br>- Constrain the following parameters by using a `Condition` element with the appropriate keys.<br>- `tagList.member.0`: The key is `swf:tagList.member.0`.<br>- `tagList.member.1`: The key is `swf:tagList.member.1`.<br>- `tagList.member.2`: The key is `swf:tagList.member.2`.<br>- `tagList.member.3`: The key is `swf:tagList.member.3`.<br>- `tagList.member.4`: The key is `swf:tagList.member.4`.<br>- `taskList`: String constraint. The key is `swf:taskList.name`.<br>- `workflowType.name`: String constraint. The key is `swf:workflowType.name`.<br>- `workflowType.version`: String constraint. The key is `swf:workflowType.version`.<br>If the caller doesn't have sufficient permissions to invoke the action, or the parameter values fall outside the specified constraints, the action fails. The associated event attribute's `cause` parameter is set to `OPERATION_NOT_PERMITTED`. For details and example IAM policies, see [Using IAM to Manage Access to Amazon SWF Workflows](https://docs.aws.amazon.com/amazonswf/latest/developerguide/swf-dev-iam.html) in the Amazon SWF Developer Guide.
- HTTP: `POST /` with `X-Amz-Target: SimpleWorkflowService.StartWorkflowExecution`
- CLI: `aws swf start-workflow-execution`
- boto3: `start_workflow_execution` (client `swf`)
- IAM actions: `swf:StartWorkflowExecution`, `iam:PassRole`

Request (`StartWorkflowExecutionInput`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `domain` | string | yes | length 1..256 | The name of the domain in which the workflow execution is created.<br>The specified string must not contain a `:` (colon), `/` (slash), `\|` (vertical bar), or any control characters (`\u0000-\u001f` \| `\u007f-\u009f`). Also, it must not be the literal string `arn`. |
| `workflowId` | string | yes | length 1..256 | The user defined identifier associated with the workflow execution. You can use this to associate a custom identifier with the workflow execution. You may specify the same identifier if a workflow execution is logically a restart of a previous execution. You cannot have two open workflow executions with the same `workflowId` at the same time within the same domain.<br>The specified string must not contain a `:` (colon), `/` (slash), `\|` (vertical bar), or any control characters (`\u0000-\u001f` \| `\u007f-\u009f`). Also, it must not be the literal string `arn`. |
| `workflowType` | [WorkflowType](shapes-1.md#workflowtype) | yes |  | The type of the workflow to start. |
| `taskList` | [TaskList](shapes-1.md#tasklist) | no |  | The task list to use for the decision tasks generated for this workflow execution. This overrides the `defaultTaskList` specified when registering the workflow type.<br>Note:<br>A task list for this workflow execution must be specified either as a default for the workflow type or through this parameter. If neither this parameter is set nor a default task list was specified at registration time then a fault is returned.<br>The specified string must not contain a `:` (colon), `/` (slash), `\|` (vertical bar), or any control characters (`\u0000-\u001f` \| `\u007f-\u009f`). Also, it must not be the literal string `arn`. |
| `taskPriority` | string | no |  | The task priority to use for this workflow execution. This overrides any default priority that was assigned when the workflow type was registered. If not set, then the default task priority for the workflow type is used. Valid values are integers that range from Java's `Integer.MIN_VALUE` (-2147483648) to `Integer.MAX_VALUE` (2147483647). Higher numbers indicate higher priority.<br>For more information about setting task priority, see [Setting Task Priority](https://docs.aws.amazon.com/amazonswf/latest/developerguide/programming-priority.html) in the Amazon SWF Developer Guide. |
| `input` | string | no | length 0..32768 | The input for the workflow execution. This is a free form string which should be meaningful to the workflow you are starting. This `input` is made available to the new workflow execution in the `WorkflowExecutionStarted` history event. |
| `executionStartToCloseTimeout` | string | no | length 0..8 | The total duration for this workflow execution. This overrides the defaultExecutionStartToCloseTimeout specified when registering the workflow type.<br>The duration is specified in seconds; an integer greater than or equal to `0`. Exceeding this limit causes the workflow execution to time out. Unlike some of the other timeout parameters in Amazon SWF, you cannot specify a value of "NONE" for this timeout; there is a one-year max limit on the time that a workflow execution can run.<br>Note:<br>An execution start-to-close timeout must be specified either through this parameter or as a default when the workflow type is registered. If neither this parameter nor a default execution start-to-close timeout is specified, a fault is returned. |
| `tagList` | list<string> | no | length 0..5 | The list of tags to associate with the workflow execution. You can specify a maximum of 5 tags. You can list workflow executions with a specific tag by calling ListOpenWorkflowExecutions or ListClosedWorkflowExecutions and specifying a TagFilter. |
| `taskStartToCloseTimeout` | string | no | length 0..8 | Specifies the maximum duration of decision tasks for this workflow execution. This parameter overrides the `defaultTaskStartToCloseTimout` specified when registering the workflow type using RegisterWorkflowType.<br>The duration is specified in seconds, an integer greater than or equal to `0`. You can use `NONE` to specify unlimited duration.<br>Note:<br>A task start-to-close timeout for this workflow execution must be specified either as a default for the workflow type or through this parameter. If neither this parameter is set nor a default task start-to-close timeout was specified at registration time then a fault is returned. |
| `childPolicy` | [ChildPolicy](shapes-1.md#childpolicy) | no |  | If set, specifies the policy to use for the child workflow executions of this workflow execution if it is terminated, by calling the TerminateWorkflowExecution action explicitly or due to an expired timeout. This policy overrides the default child policy specified when registering the workflow type using RegisterWorkflowType.<br>The supported child policies are:<br>- `TERMINATE` – The child executions are terminated.<br>- `REQUEST_CANCEL` – A request to cancel is attempted for each child execution by recording a `WorkflowExecutionCancelRequested` event in its history. It is up to the decider to take appropriate actions when it receives an execution history with this event.<br>- `ABANDON` – No action is taken. The child executions continue to run.<br>Note:<br>A child policy for this workflow execution must be specified either as a default for the workflow type or through this parameter. If neither this parameter is set nor a default child policy was specified at registration time then a fault is returned. |
| `lambdaRole` | string | no | length 1..1600 | The IAM role to attach to this workflow execution.<br>Note:<br>Executions of this workflow type need IAM roles to invoke Lambda functions. If you don't attach an IAM role, any attempt to schedule a Lambda task fails. This results in a `ScheduleLambdaFunctionFailed` history event. For more information, see [https://docs.aws.amazon.com/amazonswf/latest/developerguide/lambda-task.html](https://docs.aws.amazon.com/amazonswf/latest/developerguide/lambda-task.html) in the Amazon SWF Developer Guide. |

Response (`Run`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `runId` | string | length 1..64 | The `runId` of a workflow execution. This ID is generated by the service and can be used to uniquely identify the workflow execution within a domain. |

Errors: [`DefaultUndefinedFault`](shapes-1.md#defaultundefinedfault), [`LimitExceededFault`](shapes-1.md#limitexceededfault), [`OperationNotPermittedFault`](shapes-1.md#operationnotpermittedfault), [`TypeDeprecatedFault`](shapes-1.md#typedeprecatedfault), [`UnknownResourceFault`](shapes-1.md#unknownresourcefault), [`WorkflowExecutionAlreadyStartedFault`](shapes-1.md#workflowexecutionalreadystartedfault)

### `TagResource`

- Add a tag to a Amazon SWF domain.<br>Note:<br>Amazon SWF supports a maximum of 50 tags per resource.
- HTTP: `POST /` with `X-Amz-Target: SimpleWorkflowService.TagResource`
- CLI: `aws swf tag-resource`
- boto3: `tag_resource` (client `swf`)
- IAM actions: `swf:TagResource`

Request (`TagResourceInput`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `resourceArn` | string | yes | length 1..1600 | The Amazon Resource Name (ARN) for the Amazon SWF domain. |
| `tags` | list<[ResourceTag](shapes-1.md#resourcetag)> | yes |  | The list of tags to add to a domain.<br>Tags may only contain unicode letters, digits, whitespace, or these symbols: `_ . : / = + - @`. |

Response: none

Errors: [`LimitExceededFault`](shapes-1.md#limitexceededfault), [`OperationNotPermittedFault`](shapes-1.md#operationnotpermittedfault), [`TooManyTagsFault`](shapes-1.md#toomanytagsfault), [`UnknownResourceFault`](shapes-1.md#unknownresourcefault)

### `TerminateWorkflowExecution`

- Records a `WorkflowExecutionTerminated` event and forces closure of the workflow execution identified by the given domain, runId, and workflowId. The child policy, registered with the workflow type or specified when starting this execution, is applied to any open child workflow executions of this workflow execution.<br>Important:<br>If the identified workflow execution was in progress, it is terminated immediately.<br>Note:<br>If a runId isn't specified, then the `WorkflowExecutionTerminated` event is recorded in the history of the current open workflow with the matching workflowId in the domain.<br>Note:<br>You should consider using RequestCancelWorkflowExecution action instead because it allows the workflow to gracefully close while TerminateWorkflowExecution doesn't.<br>Access Control<br>You can use IAM policies to control this action's access to Amazon SWF resources as follows:<br>- Use a `Resource` element with the domain name to limit the action to only specified domains.<br>- Use an `Action` element to allow or deny permission to call this action.<br>- You cannot use an IAM policy to constrain this action's parameters.<br>If the caller doesn't have sufficient permissions to invoke the action, or the parameter values fall outside the specified constraints, the action fails. The associated event attribute's `cause` parameter is set to `OPERATION_NOT_PERMITTED`. For details and example IAM policies, see [Using IAM to Manage Access to Amazon SWF Workflows](https://docs.aws.amazon.com/amazonswf/latest/developerguide/swf-dev-iam.html) in the Amazon SWF Developer Guide.
- HTTP: `POST /` with `X-Amz-Target: SimpleWorkflowService.TerminateWorkflowExecution`
- CLI: `aws swf terminate-workflow-execution`
- boto3: `terminate_workflow_execution` (client `swf`)
- IAM actions: `swf:TerminateWorkflowExecution`

Request (`TerminateWorkflowExecutionInput`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `domain` | string | yes | length 1..256 | The domain of the workflow execution to terminate. |
| `workflowId` | string | yes | length 1..256 | The workflowId of the workflow execution to terminate. |
| `runId` | string | no | length 0..64 | The runId of the workflow execution to terminate. |
| `reason` | string | no | length 0..256 | A descriptive reason for terminating the workflow execution. |
| `details` | string | no | length 0..32768 | Details for terminating the workflow execution. |
| `childPolicy` | [ChildPolicy](shapes-1.md#childpolicy) | no |  | If set, specifies the policy to use for the child workflow executions of the workflow execution being terminated. This policy overrides the child policy specified for the workflow execution at registration time or when starting the execution.<br>The supported child policies are:<br>- `TERMINATE` – The child executions are terminated.<br>- `REQUEST_CANCEL` – A request to cancel is attempted for each child execution by recording a `WorkflowExecutionCancelRequested` event in its history. It is up to the decider to take appropriate actions when it receives an execution history with this event.<br>- `ABANDON` – No action is taken. The child executions continue to run.<br>Note:<br>A child policy for this workflow execution must be specified either as a default for the workflow type or through this parameter. If neither this parameter is set nor a default child policy was specified at registration time then a fault is returned. |

Response: none

Errors: [`OperationNotPermittedFault`](shapes-1.md#operationnotpermittedfault), [`UnknownResourceFault`](shapes-1.md#unknownresourcefault)

### `UndeprecateActivityType`

- Undeprecates a previously deprecated activity type. After an activity type has been undeprecated, you can create new tasks of that activity type.<br>Note:<br>This operation is eventually consistent. The results are best effort and may not exactly reflect recent updates and changes.<br>Access Control<br>You can use IAM policies to control this action's access to Amazon SWF resources as follows:<br>- Use a `Resource` element with the domain name to limit the action to only specified domains.<br>- Use an `Action` element to allow or deny permission to call this action.<br>- Constrain the following parameters by using a `Condition` element with the appropriate keys.<br>- `activityType.name`: String constraint. The key is `swf:activityType.name`.<br>- `activityType.version`: String constraint. The key is `swf:activityType.version`.<br>If the caller doesn't have sufficient permissions to invoke the action, or the parameter values fall outside the specified constraints, the action fails. The associated event attribute's `cause` parameter is set to `OPERATION_NOT_PERMITTED`. For details and example IAM policies, see [Using IAM to Manage Access to Amazon SWF Workflows](https://docs.aws.amazon.com/amazonswf/latest/developerguide/swf-dev-iam.html) in the Amazon SWF Developer Guide.
- HTTP: `POST /` with `X-Amz-Target: SimpleWorkflowService.UndeprecateActivityType`
- CLI: `aws swf undeprecate-activity-type`
- boto3: `undeprecate_activity_type` (client `swf`)
- IAM actions: `swf:UndeprecateActivityType`

Request (`UndeprecateActivityTypeInput`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `domain` | string | yes | length 1..256 | The name of the domain of the deprecated activity type. |
| `activityType` | [ActivityType](shapes-1.md#activitytype) | yes |  | The activity type to undeprecate. |

Response: none

Errors: [`OperationNotPermittedFault`](shapes-1.md#operationnotpermittedfault), [`TypeAlreadyExistsFault`](shapes-1.md#typealreadyexistsfault), [`UnknownResourceFault`](shapes-1.md#unknownresourcefault)

### `UndeprecateDomain`

- Undeprecates a previously deprecated domain. After a domain has been undeprecated it can be used to create new workflow executions or register new types.<br>Note:<br>This operation is eventually consistent. The results are best effort and may not exactly reflect recent updates and changes.<br>Access Control<br>You can use IAM policies to control this action's access to Amazon SWF resources as follows:<br>- Use a `Resource` element with the domain name to limit the action to only specified domains.<br>- Use an `Action` element to allow or deny permission to call this action.<br>- You cannot use an IAM policy to constrain this action's parameters.<br>If the caller doesn't have sufficient permissions to invoke the action, or the parameter values fall outside the specified constraints, the action fails. The associated event attribute's `cause` parameter is set to `OPERATION_NOT_PERMITTED`. For details and example IAM policies, see [Using IAM to Manage Access to Amazon SWF Workflows](https://docs.aws.amazon.com/amazonswf/latest/developerguide/swf-dev-iam.html) in the Amazon SWF Developer Guide.
- HTTP: `POST /` with `X-Amz-Target: SimpleWorkflowService.UndeprecateDomain`
- CLI: `aws swf undeprecate-domain`
- boto3: `undeprecate_domain` (client `swf`)
- IAM actions: `swf:UndeprecateDomain`

Request (`UndeprecateDomainInput`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `name` | string | yes | length 1..256 | The name of the domain of the deprecated workflow type. |

Response: none

Errors: [`DomainAlreadyExistsFault`](shapes-1.md#domainalreadyexistsfault), [`OperationNotPermittedFault`](shapes-1.md#operationnotpermittedfault), [`UnknownResourceFault`](shapes-1.md#unknownresourcefault)

### `UndeprecateWorkflowType`

- Undeprecates a previously deprecated workflow type. After a workflow type has been undeprecated, you can create new executions of that type.<br>Note:<br>This operation is eventually consistent. The results are best effort and may not exactly reflect recent updates and changes.<br>Access Control<br>You can use IAM policies to control this action's access to Amazon SWF resources as follows:<br>- Use a `Resource` element with the domain name to limit the action to only specified domains.<br>- Use an `Action` element to allow or deny permission to call this action.<br>- Constrain the following parameters by using a `Condition` element with the appropriate keys.<br>- `workflowType.name`: String constraint. The key is `swf:workflowType.name`.<br>- `workflowType.version`: String constraint. The key is `swf:workflowType.version`.<br>If the caller doesn't have sufficient permissions to invoke the action, or the parameter values fall outside the specified constraints, the action fails. The associated event attribute's `cause` parameter is set to `OPERATION_NOT_PERMITTED`. For details and example IAM policies, see [Using IAM to Manage Access to Amazon SWF Workflows](https://docs.aws.amazon.com/amazonswf/latest/developerguide/swf-dev-iam.html) in the Amazon SWF Developer Guide.
- HTTP: `POST /` with `X-Amz-Target: SimpleWorkflowService.UndeprecateWorkflowType`
- CLI: `aws swf undeprecate-workflow-type`
- boto3: `undeprecate_workflow_type` (client `swf`)
- IAM actions: `swf:UndeprecateWorkflowType`

Request (`UndeprecateWorkflowTypeInput`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `domain` | string | yes | length 1..256 | The name of the domain of the deprecated workflow type. |
| `workflowType` | [WorkflowType](shapes-1.md#workflowtype) | yes |  | The name of the domain of the deprecated workflow type. |

Response: none

Errors: [`OperationNotPermittedFault`](shapes-1.md#operationnotpermittedfault), [`TypeAlreadyExistsFault`](shapes-1.md#typealreadyexistsfault), [`UnknownResourceFault`](shapes-1.md#unknownresourcefault)

### `UntagResource`

- Remove a tag from a Amazon SWF domain.
- HTTP: `POST /` with `X-Amz-Target: SimpleWorkflowService.UntagResource`
- CLI: `aws swf untag-resource`
- boto3: `untag_resource` (client `swf`)
- IAM actions: `swf:UntagResource`

Request (`UntagResourceInput`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `resourceArn` | string | yes | length 1..1600 | The Amazon Resource Name (ARN) for the Amazon SWF domain. |
| `tagKeys` | list<string> | yes |  | The list of tags to remove from the Amazon SWF domain. |

Response: none

Errors: [`LimitExceededFault`](shapes-1.md#limitexceededfault), [`OperationNotPermittedFault`](shapes-1.md#operationnotpermittedfault), [`UnknownResourceFault`](shapes-1.md#unknownresourcefault)

## Notes

- Source: https://github.com/aws/api-models-aws/blob/5f67801665323ce243c208079783ed895324e99a/models/swf/service/2012-01-25/swf-2012-01-25.json (api-models-aws commit `5f67801665323ce243c208079783ed895324e99a`, 2026-11-30). Generated from the Smithy JSON AST; descriptions are the model's `smithy.api#documentation` converted from HTML (paragraphs and list items joined with `<br>`).
- Mentions deprecation: the model description of the operation `DeleteActivityType` says "Note: Prior to deletion, activity types must first be deprecated." (no `smithy.api#deprecated` trait; the text may refer to another item or to a status value, so read it for what is deprecated).
- Mentions deprecation: the model description of the operation `DeleteWorkflowType` says "Note: Prior to deletion, workflow types must first be deprecated." (no `smithy.api#deprecated` trait; the text may refer to another item or to a status value, so read it for what is deprecated).
- Mentions deprecation: output members of the operation `DescribeActivityType`: the model description of `typeInfo` says "DEPRECATED – The type was deprecated using DeprecateActivityType, but is still in use. You should keep workers supporting this type running. You cannot create new tasks of this type." (no `smithy.api#deprecated` trait on these members; each text may refer to another item or to a status value, so read it for what is deprecated).
- Mentions deprecation: output members of the operation `DescribeWorkflowType`: the model description of `typeInfo` says "DEPRECATED – The type was deprecated using DeprecateWorkflowType, but is still in use. You should keep workers supporting this type running. You cannot create new workflow executions of this type." (no `smithy.api#deprecated` trait on these members; each text may refer to another item or to a status value, so read it for what is deprecated).
- Mentions deprecation: input members of the operation `UndeprecateActivityType`: the model description of `domain` says "The name of the domain of the deprecated activity type." (no `smithy.api#deprecated` trait on these members; each text may refer to another item or to a status value, so read it for what is deprecated).
- Mentions deprecation: input members of the operation `UndeprecateDomain`: the model description of `name` says "The name of the domain of the deprecated workflow type." (no `smithy.api#deprecated` trait on these members; each text may refer to another item or to a status value, so read it for what is deprecated).
- Mentions deprecation: input members of the operation `UndeprecateWorkflowType`: the model description of `domain` says "The name of the domain of the deprecated workflow type."; the model description of `workflowType` says "The name of the domain of the deprecated workflow type." (no `smithy.api#deprecated` trait on these members; each text may refer to another item or to a status value, so read it for what is deprecated).
- Source: https://docs.aws.amazon.com/service-authorization/latest/reference/list_swf.html (Service Authorization Reference, retrieved 2026-12-01 as the Markdown twin https://docs.aws.amazon.com/service-authorization/latest/reference/full.md; CC BY-SA 4.0). IAM actions are the "IAM action" entries of the operation in the section "API operations defined by ..."; "not listed" means the documentation does not map the operation.
- Source: https://github.com/boto/botocore/blob/ba3471b9469e977642d72aea8df476b4dd26b2d1/botocore/data/swf/2012-01-25/service-2.json (botocore 1.44.15: tag object `5fcd9d76a0711fdd02f93b0a402971921fdc2d9d`, commit `ba3471b9469e977642d72aea8df476b4dd26b2d1`; Apache-2.0). boto3 method names are botocore's `xform_name(operation, "_")` for operations present in that file.
- Not published: none for this service. The Service Authorization Reference JSON is used only for a local cross-check (it states no license); it maps no operation that the documentation leaves unmapped.
- Source: https://docs.aws.amazon.com/cli/latest/reference/swf/index.html (AWS CLI v2 command reference 2.42.7, retrieved 2026-12-01). CLI commands are shown only when the reference lists them.

## Related

- [README](README.md)
