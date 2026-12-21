---
source: https://github.com/aws/api-models-aws/blob/5f67801665323ce243c208079783ed895324e99a/models/swf/service/2012-01-25/swf-2012-01-25.json
---

# Amazon Simple Workflow Service data types (swf) (part 1/2)

## Signature / Usage

Structures, unions, enums and errors referenced by the operations of `swf`.

Snippet taken from https://github.com/aws/api-models-aws/blob/5f67801665323ce243c208079783ed895324e99a/models/swf/service/2012-01-25/swf-2012-01-25.json#L3538-L3548 (shape `LambdaFunctionTimeoutType`, lines 3538-3548 of the model file, verbatim):

```json
    "com.amazonaws.swf#LambdaFunctionTimeoutType": {
      "type": "enum",
      "members": {
        "START_TO_CLOSE": {
          "target": "smithy.api#Unit",
          "traits": {
            "smithy.api#enumValue": "START_TO_CLOSE"
          }
        }
      }
    },
```

## Options / Props

### ActivityTaskCancelRequestedEventAttributes

- Kind: structure
- Provides the details of the `ActivityTaskCancelRequested` event.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `decisionTaskCompletedEventId` | long | yes | model default `0` | The ID of the `DecisionTaskCompleted` event corresponding to the decision task that resulted in the `RequestCancelActivityTask` decision for this cancellation request. This information can be useful for diagnosing problems by tracing back the chain of events leading up to this event. |
| `activityId` | string | yes | length 1..256 | The unique ID of the task. |

### ActivityTaskCanceledEventAttributes

- Kind: structure
- Provides the details of the `ActivityTaskCanceled` event.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `details` | string | no | length 0..32768 | Details of the cancellation. |
| `scheduledEventId` | long | yes | model default `0` | The ID of the `ActivityTaskScheduled` event that was recorded when this activity task was scheduled. This information can be useful for diagnosing problems by tracing back the chain of events leading up to this event. |
| `startedEventId` | long | yes | model default `0` | The ID of the `ActivityTaskStarted` event recorded when this activity task was started. This information can be useful for diagnosing problems by tracing back the chain of events leading up to this event. |
| `latestCancelRequestedEventId` | long | no | model default `0` | If set, contains the ID of the last `ActivityTaskCancelRequested` event recorded for this activity task. This information can be useful for diagnosing problems by tracing back the chain of events leading up to this event. |

### ActivityTaskCompletedEventAttributes

- Kind: structure
- Provides the details of the `ActivityTaskCompleted` event.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `result` | string | no | length 0..32768 | The results of the activity task. |
| `scheduledEventId` | long | yes | model default `0` | The ID of the `ActivityTaskScheduled` event that was recorded when this activity task was scheduled. This information can be useful for diagnosing problems by tracing back the chain of events leading up to this event. |
| `startedEventId` | long | yes | model default `0` | The ID of the `ActivityTaskStarted` event recorded when this activity task was started. This information can be useful for diagnosing problems by tracing back the chain of events leading up to this event. |

### ActivityTaskFailedEventAttributes

- Kind: structure
- Provides the details of the `ActivityTaskFailed` event.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `reason` | string | no | length 0..256 | The reason provided for the failure. |
| `details` | string | no | length 0..32768 | The details of the failure. |
| `scheduledEventId` | long | yes | model default `0` | The ID of the `ActivityTaskScheduled` event that was recorded when this activity task was scheduled. This information can be useful for diagnosing problems by tracing back the chain of events leading up to this event. |
| `startedEventId` | long | yes | model default `0` | The ID of the `ActivityTaskStarted` event recorded when this activity task was started. This information can be useful for diagnosing problems by tracing back the chain of events leading up to this event. |

### ActivityTaskScheduledEventAttributes

- Kind: structure
- Provides the details of the `ActivityTaskScheduled` event.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `activityType` | [ActivityType](shapes-1.md#activitytype) | yes |  | The type of the activity task. |
| `activityId` | string | yes | length 1..256 | The unique ID of the activity task. |
| `input` | string | no | length 0..32768 | The input provided to the activity task. |
| `control` | string | no | length 0..32768 | Data attached to the event that can be used by the decider in subsequent workflow tasks. This data isn't sent to the activity. |
| `scheduleToStartTimeout` | string | no | length 0..8 | The maximum amount of time the activity task can wait to be assigned to a worker. |
| `scheduleToCloseTimeout` | string | no | length 0..8 | The maximum amount of time for this activity task. |
| `startToCloseTimeout` | string | no | length 0..8 | The maximum amount of time a worker may take to process the activity task. |
| `taskList` | [TaskList](shapes-1.md#tasklist) | yes |  | The task list in which the activity task has been scheduled. |
| `taskPriority` | string | no |  | The priority to assign to the scheduled activity task. If set, this overrides any default priority value that was assigned when the activity type was registered.<br>Valid values are integers that range from Java's `Integer.MIN_VALUE` (-2147483648) to `Integer.MAX_VALUE` (2147483647). Higher numbers indicate higher priority.<br>For more information about setting task priority, see [Setting Task Priority](https://docs.aws.amazon.com/amazonswf/latest/developerguide/programming-priority.html) in the Amazon SWF Developer Guide. |
| `decisionTaskCompletedEventId` | long | yes | model default `0` | The ID of the `DecisionTaskCompleted` event corresponding to the decision that resulted in the scheduling of this activity task. This information can be useful for diagnosing problems by tracing back the chain of events leading up to this event. |
| `heartbeatTimeout` | string | no | length 0..8 | The maximum time before which the worker processing this task must report progress by calling RecordActivityTaskHeartbeat. If the timeout is exceeded, the activity task is automatically timed out. If the worker subsequently attempts to record a heartbeat or return a result, it is ignored. |

### ActivityTaskStartedEventAttributes

- Kind: structure
- Provides the details of the `ActivityTaskStarted` event.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `identity` | string | no | length 0..256 | Identity of the worker that was assigned this task. This aids diagnostics when problems arise. The form of this identity is user defined. |
| `scheduledEventId` | long | yes | model default `0` | The ID of the `ActivityTaskScheduled` event that was recorded when this activity task was scheduled. This information can be useful for diagnosing problems by tracing back the chain of events leading up to this event. |

### ActivityTaskTimedOutEventAttributes

- Kind: structure
- Provides the details of the `ActivityTaskTimedOut` event.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `timeoutType` | [ActivityTaskTimeoutType](shapes-1.md#activitytasktimeouttype) | yes |  | The type of the timeout that caused this event. |
| `scheduledEventId` | long | yes | model default `0` | The ID of the `ActivityTaskScheduled` event that was recorded when this activity task was scheduled. This information can be useful for diagnosing problems by tracing back the chain of events leading up to this event. |
| `startedEventId` | long | yes | model default `0` | The ID of the `ActivityTaskStarted` event recorded when this activity task was started. This information can be useful for diagnosing problems by tracing back the chain of events leading up to this event. |
| `details` | string | no | length 0..2048 | Contains the content of the `details` parameter for the last call made by the activity to `RecordActivityTaskHeartbeat`. |

### ActivityTaskTimeoutType

- Kind: enum

| Value | Description |
|---|---|
| `START_TO_CLOSE` |  |
| `SCHEDULE_TO_START` |  |
| `SCHEDULE_TO_CLOSE` |  |
| `HEARTBEAT` |  |

### ActivityType

- Kind: structure
- Represents an activity type.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `name` | string | yes | length 1..256 | The name of this activity.<br>Note:<br>The combination of activity type name and version must be unique within a domain. |
| `version` | string | yes | length 1..64 | The version of this activity.<br>Note:<br>The combination of activity type name and version must be unique with in a domain. |

### ActivityTypeConfiguration

- Kind: structure
- Configuration settings registered with the activity type.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `defaultTaskStartToCloseTimeout` | string | no | length 0..8 | The default maximum duration for tasks of an activity type specified when registering the activity type. You can override this default when scheduling a task through the `ScheduleActivityTask` Decision.<br>The duration is specified in seconds, an integer greater than or equal to `0`. You can use `NONE` to specify unlimited duration. |
| `defaultTaskHeartbeatTimeout` | string | no | length 0..8 | The default maximum time, in seconds, before which a worker processing a task must report progress by calling RecordActivityTaskHeartbeat.<br>You can specify this value only when registering an activity type. The registered default value can be overridden when you schedule a task through the `ScheduleActivityTask` Decision. If the activity worker subsequently attempts to record a heartbeat or returns a result, the activity worker receives an `UnknownResource` fault. In this case, Amazon SWF no longer considers the activity task to be valid; the activity worker should clean up the activity task.<br>The duration is specified in seconds, an integer greater than or equal to `0`. You can use `NONE` to specify unlimited duration. |
| `defaultTaskList` | [TaskList](shapes-1.md#tasklist) | no |  | The default task list specified for this activity type at registration. This default is used if a task list isn't provided when a task is scheduled through the `ScheduleActivityTask` Decision. You can override the default registered task list when scheduling a task through the `ScheduleActivityTask` Decision. |
| `defaultTaskPriority` | string | no |  | The default task priority for tasks of this activity type, specified at registration. If not set, then `0` is used as the default priority. This default can be overridden when scheduling an activity task.<br>Valid values are integers that range from Java's `Integer.MIN_VALUE` (-2147483648) to `Integer.MAX_VALUE` (2147483647). Higher numbers indicate higher priority.<br>For more information about setting task priority, see [Setting Task Priority](https://docs.aws.amazon.com/amazonswf/latest/developerguide/programming-priority.html) in the Amazon SWF Developer Guide. |
| `defaultTaskScheduleToStartTimeout` | string | no | length 0..8 | The default maximum duration, specified when registering the activity type, that a task of an activity type can wait before being assigned to a worker. You can override this default when scheduling a task through the `ScheduleActivityTask` Decision.<br>The duration is specified in seconds, an integer greater than or equal to `0`. You can use `NONE` to specify unlimited duration. |
| `defaultTaskScheduleToCloseTimeout` | string | no | length 0..8 | The default maximum duration, specified when registering the activity type, for tasks of this activity type. You can override this default when scheduling a task through the `ScheduleActivityTask` Decision.<br>The duration is specified in seconds, an integer greater than or equal to `0`. You can use `NONE` to specify unlimited duration. |

### ActivityTypeInfo

- Kind: structure
- Detailed information about an activity type.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `activityType` | [ActivityType](shapes-1.md#activitytype) | yes |  | The ActivityType type structure representing the activity type. |
| `status` | [RegistrationStatus](shapes-1.md#registrationstatus) | yes |  | The current status of the activity type. |
| `description` | string | no | length 0..1024 | The description of the activity type provided in RegisterActivityType. |
| `creationDate` | timestamp | yes |  | The date and time this activity type was created through RegisterActivityType. |
| `deprecationDate` | timestamp | no |  | If DEPRECATED, the date and time DeprecateActivityType was called. |

### CancelTimerDecisionAttributes

- Kind: structure
- Provides the details of the `CancelTimer` decision.<br>Access Control<br>You can use IAM policies to control this decision's access to Amazon SWF resources as follows:<br>- Use a `Resource` element with the domain name to limit the action to only specified domains.<br>- Use an `Action` element to allow or deny permission to call this action.<br>- You cannot use an IAM policy to constrain this action's parameters.<br>If the caller doesn't have sufficient permissions to invoke the action, or the parameter values fall outside the specified constraints, the action fails. The associated event attribute's `cause` parameter is set to `OPERATION_NOT_PERMITTED`. For details and example IAM policies, see [Using IAM to Manage Access to Amazon SWF Workflows](https://docs.aws.amazon.com/amazonswf/latest/developerguide/swf-dev-iam.html) in the Amazon SWF Developer Guide.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `timerId` | string | yes | length 1..256 | The unique ID of the timer to cancel. |

### CancelTimerFailedCause

- Kind: enum

| Value | Description |
|---|---|
| `TIMER_ID_UNKNOWN` |  |
| `OPERATION_NOT_PERMITTED` |  |

### CancelTimerFailedEventAttributes

- Kind: structure
- Provides the details of the `CancelTimerFailed` event.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `timerId` | string | yes | length 1..256 | The timerId provided in the `CancelTimer` decision that failed. |
| `cause` | [CancelTimerFailedCause](shapes-1.md#canceltimerfailedcause) | yes |  | The cause of the failure. This information is generated by the system and can be useful for diagnostic purposes.<br>Note:<br>If `cause` is set to `OPERATION_NOT_PERMITTED`, the decision failed because it lacked sufficient permissions. For details and example IAM policies, see [Using IAM to Manage Access to Amazon SWF Workflows](https://docs.aws.amazon.com/amazonswf/latest/developerguide/swf-dev-iam.html) in the Amazon SWF Developer Guide. |
| `decisionTaskCompletedEventId` | long | yes | model default `0` | The ID of the `DecisionTaskCompleted` event corresponding to the decision task that resulted in the `CancelTimer` decision to cancel this timer. This information can be useful for diagnosing problems by tracing back the chain of events leading up to this event. |

### CancelWorkflowExecutionDecisionAttributes

- Kind: structure
- Provides the details of the `CancelWorkflowExecution` decision.<br>Access Control<br>You can use IAM policies to control this decision's access to Amazon SWF resources as follows:<br>- Use a `Resource` element with the domain name to limit the action to only specified domains.<br>- Use an `Action` element to allow or deny permission to call this action.<br>- You cannot use an IAM policy to constrain this action's parameters.<br>If the caller doesn't have sufficient permissions to invoke the action, or the parameter values fall outside the specified constraints, the action fails. The associated event attribute's `cause` parameter is set to `OPERATION_NOT_PERMITTED`. For details and example IAM policies, see [Using IAM to Manage Access to Amazon SWF Workflows](https://docs.aws.amazon.com/amazonswf/latest/developerguide/swf-dev-iam.html) in the Amazon SWF Developer Guide.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `details` | string | no | length 0..32768 | Details of the cancellation. |

### CancelWorkflowExecutionFailedCause

- Kind: enum

| Value | Description |
|---|---|
| `UNHANDLED_DECISION` |  |
| `OPERATION_NOT_PERMITTED` |  |

### CancelWorkflowExecutionFailedEventAttributes

- Kind: structure
- Provides the details of the `CancelWorkflowExecutionFailed` event.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `cause` | [CancelWorkflowExecutionFailedCause](shapes-1.md#cancelworkflowexecutionfailedcause) | yes |  | The cause of the failure. This information is generated by the system and can be useful for diagnostic purposes.<br>Note:<br>If `cause` is set to `OPERATION_NOT_PERMITTED`, the decision failed because it lacked sufficient permissions. For details and example IAM policies, see [Using IAM to Manage Access to Amazon SWF Workflows](https://docs.aws.amazon.com/amazonswf/latest/developerguide/swf-dev-iam.html) in the Amazon SWF Developer Guide. |
| `decisionTaskCompletedEventId` | long | yes | model default `0` | The ID of the `DecisionTaskCompleted` event corresponding to the decision task that resulted in the `CancelWorkflowExecution` decision for this cancellation request. This information can be useful for diagnosing problems by tracing back the chain of events leading up to this event. |

### ChildPolicy

- Kind: enum

| Value | Description |
|---|---|
| `TERMINATE` |  |
| `REQUEST_CANCEL` |  |
| `ABANDON` |  |

### ChildWorkflowExecutionCanceledEventAttributes

- Kind: structure
- Provide details of the `ChildWorkflowExecutionCanceled` event.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `workflowExecution` | [WorkflowExecution](shapes-1.md#workflowexecution) | yes |  | The child workflow execution that was canceled. |
| `workflowType` | [WorkflowType](shapes-1.md#workflowtype) | yes |  | The type of the child workflow execution. |
| `details` | string | no | length 0..32768 | Details of the cancellation (if provided). |
| `initiatedEventId` | long | yes | model default `0` | The ID of the `StartChildWorkflowExecutionInitiated` event corresponding to the `StartChildWorkflowExecution` Decision to start this child workflow execution. This information can be useful for diagnosing problems by tracing back the chain of events leading up to this event. |
| `startedEventId` | long | yes | model default `0` | The ID of the `ChildWorkflowExecutionStarted` event recorded when this child workflow execution was started. This information can be useful for diagnosing problems by tracing back the chain of events leading up to this event. |

### ChildWorkflowExecutionCompletedEventAttributes

- Kind: structure
- Provides the details of the `ChildWorkflowExecutionCompleted` event.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `workflowExecution` | [WorkflowExecution](shapes-1.md#workflowexecution) | yes |  | The child workflow execution that was completed. |
| `workflowType` | [WorkflowType](shapes-1.md#workflowtype) | yes |  | The type of the child workflow execution. |
| `result` | string | no | length 0..32768 | The result of the child workflow execution. |
| `initiatedEventId` | long | yes | model default `0` | The ID of the `StartChildWorkflowExecutionInitiated` event corresponding to the `StartChildWorkflowExecution` Decision to start this child workflow execution. This information can be useful for diagnosing problems by tracing back the chain of events leading up to this event. |
| `startedEventId` | long | yes | model default `0` | The ID of the `ChildWorkflowExecutionStarted` event recorded when this child workflow execution was started. This information can be useful for diagnosing problems by tracing back the chain of events leading up to this event. |

### ChildWorkflowExecutionFailedEventAttributes

- Kind: structure
- Provides the details of the `ChildWorkflowExecutionFailed` event.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `workflowExecution` | [WorkflowExecution](shapes-1.md#workflowexecution) | yes |  | The child workflow execution that failed. |
| `workflowType` | [WorkflowType](shapes-1.md#workflowtype) | yes |  | The type of the child workflow execution. |
| `reason` | string | no | length 0..256 | The reason for the failure (if provided). |
| `details` | string | no | length 0..32768 | The details of the failure (if provided). |
| `initiatedEventId` | long | yes | model default `0` | The ID of the `StartChildWorkflowExecutionInitiated` event corresponding to the `StartChildWorkflowExecution` Decision to start this child workflow execution. This information can be useful for diagnosing problems by tracing back the chain of events leading up to this event. |
| `startedEventId` | long | yes | model default `0` | The ID of the `ChildWorkflowExecutionStarted` event recorded when this child workflow execution was started. This information can be useful for diagnosing problems by tracing back the chain of events leading up to this event. |

### ChildWorkflowExecutionStartedEventAttributes

- Kind: structure
- Provides the details of the `ChildWorkflowExecutionStarted` event.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `workflowExecution` | [WorkflowExecution](shapes-1.md#workflowexecution) | yes |  | The child workflow execution that was started. |
| `workflowType` | [WorkflowType](shapes-1.md#workflowtype) | yes |  | The type of the child workflow execution. |
| `initiatedEventId` | long | yes | model default `0` | The ID of the `StartChildWorkflowExecutionInitiated` event corresponding to the `StartChildWorkflowExecution` Decision to start this child workflow execution. This information can be useful for diagnosing problems by tracing back the chain of events leading up to this event. |

### ChildWorkflowExecutionTerminatedEventAttributes

- Kind: structure
- Provides the details of the `ChildWorkflowExecutionTerminated` event.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `workflowExecution` | [WorkflowExecution](shapes-1.md#workflowexecution) | yes |  | The child workflow execution that was terminated. |
| `workflowType` | [WorkflowType](shapes-1.md#workflowtype) | yes |  | The type of the child workflow execution. |
| `initiatedEventId` | long | yes | model default `0` | The ID of the `StartChildWorkflowExecutionInitiated` event corresponding to the `StartChildWorkflowExecution` Decision to start this child workflow execution. This information can be useful for diagnosing problems by tracing back the chain of events leading up to this event. |
| `startedEventId` | long | yes | model default `0` | The ID of the `ChildWorkflowExecutionStarted` event recorded when this child workflow execution was started. This information can be useful for diagnosing problems by tracing back the chain of events leading up to this event. |

### ChildWorkflowExecutionTimedOutEventAttributes

- Kind: structure
- Provides the details of the `ChildWorkflowExecutionTimedOut` event.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `workflowExecution` | [WorkflowExecution](shapes-1.md#workflowexecution) | yes |  | The child workflow execution that timed out. |
| `workflowType` | [WorkflowType](shapes-1.md#workflowtype) | yes |  | The type of the child workflow execution. |
| `timeoutType` | [WorkflowExecutionTimeoutType](shapes-1.md#workflowexecutiontimeouttype) | yes |  | The type of the timeout that caused the child workflow execution to time out. |
| `initiatedEventId` | long | yes | model default `0` | The ID of the `StartChildWorkflowExecutionInitiated` event corresponding to the `StartChildWorkflowExecution` Decision to start this child workflow execution. This information can be useful for diagnosing problems by tracing back the chain of events leading up to this event. |
| `startedEventId` | long | yes | model default `0` | The ID of the `ChildWorkflowExecutionStarted` event recorded when this child workflow execution was started. This information can be useful for diagnosing problems by tracing back the chain of events leading up to this event. |

### CloseStatus

- Kind: enum

| Value | Description |
|---|---|
| `COMPLETED` |  |
| `FAILED` |  |
| `CANCELED` |  |
| `TERMINATED` |  |
| `CONTINUED_AS_NEW` |  |
| `TIMED_OUT` |  |

### CloseStatusFilter

- Kind: structure
- Used to filter the closed workflow executions in visibility APIs by their close status.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `status` | [CloseStatus](shapes-1.md#closestatus) | yes |  | The close status that must match the close status of an execution for it to meet the criteria of this filter. |

### CompleteWorkflowExecutionDecisionAttributes

- Kind: structure
- Provides the details of the `CompleteWorkflowExecution` decision.<br>Access Control<br>You can use IAM policies to control this decision's access to Amazon SWF resources as follows:<br>- Use a `Resource` element with the domain name to limit the action to only specified domains.<br>- Use an `Action` element to allow or deny permission to call this action.<br>- You cannot use an IAM policy to constrain this action's parameters.<br>If the caller doesn't have sufficient permissions to invoke the action, or the parameter values fall outside the specified constraints, the action fails. The associated event attribute's `cause` parameter is set to `OPERATION_NOT_PERMITTED`. For details and example IAM policies, see [Using IAM to Manage Access to Amazon SWF Workflows](https://docs.aws.amazon.com/amazonswf/latest/developerguide/swf-dev-iam.html) in the Amazon SWF Developer Guide.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `result` | string | no | length 0..32768 | The result of the workflow execution. The form of the result is implementation defined. |

### CompleteWorkflowExecutionFailedCause

- Kind: enum

| Value | Description |
|---|---|
| `UNHANDLED_DECISION` |  |
| `OPERATION_NOT_PERMITTED` |  |

### CompleteWorkflowExecutionFailedEventAttributes

- Kind: structure
- Provides the details of the `CompleteWorkflowExecutionFailed` event.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `cause` | [CompleteWorkflowExecutionFailedCause](shapes-1.md#completeworkflowexecutionfailedcause) | yes |  | The cause of the failure. This information is generated by the system and can be useful for diagnostic purposes.<br>Note:<br>If `cause` is set to `OPERATION_NOT_PERMITTED`, the decision failed because it lacked sufficient permissions. For details and example IAM policies, see [Using IAM to Manage Access to Amazon SWF Workflows](https://docs.aws.amazon.com/amazonswf/latest/developerguide/swf-dev-iam.html) in the Amazon SWF Developer Guide. |
| `decisionTaskCompletedEventId` | long | yes | model default `0` | The ID of the `DecisionTaskCompleted` event corresponding to the decision task that resulted in the `CompleteWorkflowExecution` decision to complete this execution. This information can be useful for diagnosing problems by tracing back the chain of events leading up to this event. |

### ContinueAsNewWorkflowExecutionDecisionAttributes

- Kind: structure
- Provides the details of the `ContinueAsNewWorkflowExecution` decision.<br>Access Control<br>You can use IAM policies to control this decision's access to Amazon SWF resources as follows:<br>- Use a `Resource` element with the domain name to limit the action to only specified domains.<br>- Use an `Action` element to allow or deny permission to call this action.<br>- Constrain the following parameters by using a `Condition` element with the appropriate keys.<br>- `tag` – A tag used to identify the workflow execution<br>- `taskList` – String constraint. The key is `swf:taskList.name`.<br>- `workflowType.version` – String constraint. The key is `swf:workflowType.version`.<br>If the caller doesn't have sufficient permissions to invoke the action, or the parameter values fall outside the specified constraints, the action fails. The associated event attribute's `cause` parameter is set to `OPERATION_NOT_PERMITTED`. For details and example IAM policies, see [Using IAM to Manage Access to Amazon SWF Workflows](https://docs.aws.amazon.com/amazonswf/latest/developerguide/swf-dev-iam.html) in the Amazon SWF Developer Guide.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `input` | string | no | length 0..32768 | The input provided to the new workflow execution. |
| `executionStartToCloseTimeout` | string | no | length 0..8 | If set, specifies the total duration for this workflow execution. This overrides the `defaultExecutionStartToCloseTimeout` specified when registering the workflow type.<br>The duration is specified in seconds, an integer greater than or equal to `0`. You can use `NONE` to specify unlimited duration.<br>Note:<br>An execution start-to-close timeout for this workflow execution must be specified either as a default for the workflow type or through this field. If neither this field is set nor a default execution start-to-close timeout was specified at registration time then a fault is returned. |
| `taskList` | [TaskList](shapes-1.md#tasklist) | no |  | The task list to use for the decisions of the new (continued) workflow execution. |
| `taskPriority` | string | no |  | The task priority that, if set, specifies the priority for the decision tasks for this workflow execution. This overrides the defaultTaskPriority specified when registering the workflow type. Valid values are integers that range from Java's `Integer.MIN_VALUE` (-2147483648) to `Integer.MAX_VALUE` (2147483647). Higher numbers indicate higher priority.<br>For more information about setting task priority, see [Setting Task Priority](https://docs.aws.amazon.com/amazonswf/latest/developerguide/programming-priority.html) in the Amazon SWF Developer Guide. |
| `taskStartToCloseTimeout` | string | no | length 0..8 | Specifies the maximum duration of decision tasks for the new workflow execution. This parameter overrides the `defaultTaskStartToCloseTimout` specified when registering the workflow type using RegisterWorkflowType.<br>The duration is specified in seconds, an integer greater than or equal to `0`. You can use `NONE` to specify unlimited duration.<br>Note:<br>A task start-to-close timeout for the new workflow execution must be specified either as a default for the workflow type or through this parameter. If neither this parameter is set nor a default task start-to-close timeout was specified at registration time then a fault is returned. |
| `childPolicy` | [ChildPolicy](shapes-1.md#childpolicy) | no |  | If set, specifies the policy to use for the child workflow executions of the new execution if it is terminated by calling the TerminateWorkflowExecution action explicitly or due to an expired timeout. This policy overrides the default child policy specified when registering the workflow type using RegisterWorkflowType.<br>The supported child policies are:<br>- `TERMINATE` – The child executions are terminated.<br>- `REQUEST_CANCEL` – A request to cancel is attempted for each child execution by recording a `WorkflowExecutionCancelRequested` event in its history. It is up to the decider to take appropriate actions when it receives an execution history with this event.<br>- `ABANDON` – No action is taken. The child executions continue to run.<br>Note:<br>A child policy for this workflow execution must be specified either as a default for the workflow type or through this parameter. If neither this parameter is set nor a default child policy was specified at registration time then a fault is returned. |
| `tagList` | list<string> | no | length 0..5 | The list of tags to associate with the new workflow execution. A maximum of 5 tags can be specified. You can list workflow executions with a specific tag by calling ListOpenWorkflowExecutions or ListClosedWorkflowExecutions and specifying a TagFilter. |
| `workflowTypeVersion` | string | no | length 1..64 | The version of the workflow to start. |
| `lambdaRole` | string | no | length 1..1600 | The IAM role to attach to the new (continued) execution. |

### ContinueAsNewWorkflowExecutionFailedCause

- Kind: enum

| Value | Description |
|---|---|
| `UNHANDLED_DECISION` |  |
| `WORKFLOW_TYPE_DEPRECATED` |  |
| `WORKFLOW_TYPE_DOES_NOT_EXIST` |  |
| `DEFAULT_EXECUTION_START_TO_CLOSE_TIMEOUT_UNDEFINED` |  |
| `DEFAULT_TASK_START_TO_CLOSE_TIMEOUT_UNDEFINED` |  |
| `DEFAULT_TASK_LIST_UNDEFINED` |  |
| `DEFAULT_CHILD_POLICY_UNDEFINED` |  |
| `CONTINUE_AS_NEW_WORKFLOW_EXECUTION_RATE_EXCEEDED` |  |
| `OPERATION_NOT_PERMITTED` |  |

### ContinueAsNewWorkflowExecutionFailedEventAttributes

- Kind: structure
- Provides the details of the `ContinueAsNewWorkflowExecutionFailed` event.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `cause` | [ContinueAsNewWorkflowExecutionFailedCause](shapes-1.md#continueasnewworkflowexecutionfailedcause) | yes |  | The cause of the failure. This information is generated by the system and can be useful for diagnostic purposes.<br>Note:<br>If `cause` is set to `OPERATION_NOT_PERMITTED`, the decision failed because it lacked sufficient permissions. For details and example IAM policies, see [Using IAM to Manage Access to Amazon SWF Workflows](https://docs.aws.amazon.com/amazonswf/latest/developerguide/swf-dev-iam.html) in the Amazon SWF Developer Guide. |
| `decisionTaskCompletedEventId` | long | yes | model default `0` | The ID of the `DecisionTaskCompleted` event corresponding to the decision task that resulted in the `ContinueAsNewWorkflowExecution` decision that started this execution. This information can be useful for diagnosing problems by tracing back the chain of events leading up to this event. |

### Decision

- Kind: structure
- Specifies a decision made by the decider. A decision can be one of these types:<br>- `CancelTimer` – Cancels a previously started timer and records a `TimerCanceled` event in the history.<br>- `CancelWorkflowExecution` – Closes the workflow execution and records a `WorkflowExecutionCanceled` event in the history.<br>- `CompleteWorkflowExecution` – Closes the workflow execution and records a `WorkflowExecutionCompleted` event in the history .<br>- `ContinueAsNewWorkflowExecution` – Closes the workflow execution and starts a new workflow execution of the same type using the same workflow ID and a unique run Id. A `WorkflowExecutionContinuedAsNew` event is recorded in the history.<br>- `FailWorkflowExecution` – Closes the workflow execution and records a `WorkflowExecutionFailed` event in the history.<br>- `RecordMarker` – Records a `MarkerRecorded` event in the history. Markers can be used for adding custom information in the history for instance to let deciders know that they don't need to look at the history beyond the marker event.<br>- `RequestCancelActivityTask` – Attempts to cancel a previously scheduled activity task. If the activity task was scheduled but has not been assigned to a worker, then it is canceled. If the activity task was already assigned to a worker, then the worker is informed that cancellation has been requested in the response to RecordActivityTaskHeartbeat.<br>- `RequestCancelExternalWorkflowExecution` – Requests that a request be made to cancel the specified external workflow execution and records a `RequestCancelExternalWorkflowExecutionInitiated` event in the history.<br>- `ScheduleActivityTask` – Schedules an activity task.<br>- `SignalExternalWorkflowExecution` – Requests a signal to be delivered to the specified external workflow execution and records a `SignalExternalWorkflowExecutionInitiated` event in the history.<br>- `StartChildWorkflowExecution` – Requests that a child workflow execution be started and records a `StartChildWorkflowExecutionInitiated` event in the history. The child workflow execution is a separate workflow execution with its own history.<br>- `StartTimer` – Starts a timer for this workflow execution and records a `TimerStarted` event in the history. This timer fires after the specified delay and record a `TimerFired` event.<br>Access Control<br>If you grant permission to use `RespondDecisionTaskCompleted`, you can use IAM policies to express permissions for the list of decisions returned by this action as if they were members of the API. Treating decisions as a pseudo API maintains a uniform conceptual model and helps keep policies readable. For details and example IAM policies, see [Using IAM to Manage Access to Amazon SWF Workflows](https://docs.aws.amazon.com/amazonswf/latest/developerguide/swf-dev-iam.html) in the Amazon SWF Developer Guide.<br>Decision Failure<br>Decisions can fail for several reasons<br>- The ordering of decisions should follow a logical flow. Some decisions might not make sense in the current context of the workflow execution and therefore fails.<br>- A limit on your account was reached.<br>- The decision lacks sufficient permissions.<br>One of the following events might be added to the history to indicate an error. The event attribute's `cause` parameter indicates the cause. If `cause` is set to `OPERATION_NOT_PERMITTED`, the decision failed because it lacked sufficient permissions. For details and example IAM policies, see [Using IAM to Manage Access to Amazon SWF Workflows](https://docs.aws.amazon.com/amazonswf/latest/developerguide/swf-dev-iam.html) in the Amazon SWF Developer Guide.<br>- `ScheduleActivityTaskFailed` – A `ScheduleActivityTask` decision failed. This could happen if the activity type specified in the decision isn't registered, is in a deprecated state, or the decision isn't properly configured.<br>- `RequestCancelActivityTaskFailed` – A `RequestCancelActivityTask` decision failed. This could happen if there is no open activity task with the specified activityId.<br>- `StartTimerFailed` – A `StartTimer` decision failed. This could happen if there is another open timer with the same timerId.<br>- `CancelTimerFailed` – A `CancelTimer` decision failed. This could happen if there is no open timer with the specified timerId.<br>- `StartChildWorkflowExecutionFailed` – A `StartChildWorkflowExecution` decision failed. This could happen if the workflow type specified isn't registered, is deprecated, or the decision isn't properly configured.<br>- `SignalExternalWorkflowExecutionFailed` – A `SignalExternalWorkflowExecution` decision failed. This could happen if the `workflowID` specified in the decision was incorrect.<br>- `RequestCancelExternalWorkflowExecutionFailed` – A `RequestCancelExternalWorkflowExecution` decision failed. This could happen if the `workflowID` specified in the decision was incorrect.<br>- `CancelWorkflowExecutionFailed` – A `CancelWorkflowExecution` decision failed. This could happen if there is an unhandled decision task pending in the workflow execution.<br>- `CompleteWorkflowExecutionFailed` – A `CompleteWorkflowExecution` decision failed. This could happen if there is an unhandled decision task pending in the workflow execution.<br>- `ContinueAsNewWorkflowExecutionFailed` – A `ContinueAsNewWorkflowExecution` decision failed. This could happen if there is an unhandled decision task pending in the workflow execution or the ContinueAsNewWorkflowExecution decision was not configured correctly.<br>- `FailWorkflowExecutionFailed` – A `FailWorkflowExecution` decision failed. This could happen if there is an unhandled decision task pending in the workflow execution.<br>The preceding error events might occur due to an error in the decider logic, which might put the workflow execution in an unstable state The cause field in the event structure for the error event indicates the cause of the error.<br>Note:<br>A workflow execution may be closed by the decider by returning one of the following decisions when completing a decision task: `CompleteWorkflowExecution`, `FailWorkflowExecution`, `CancelWorkflowExecution` and `ContinueAsNewWorkflowExecution`. An `UnhandledDecision` fault is returned if a workflow closing decision is specified and a signal or activity event had been added to the history while the decision task was being performed by the decider. Unlike the above situations which are logic issues, this fault is always possible because of race conditions in a distributed system. The right action here is to call RespondDecisionTaskCompleted without any decisions. This would result in another decision task with these new events included in the history. The decider should handle the new events and may decide to close the workflow execution.<br>How to Code a Decision<br>You code a decision by first setting the decision type field to one of the above decision values, and then set the corresponding attributes field shown below:<br>- `ScheduleActivityTaskDecisionAttributes`<br>- `RequestCancelActivityTaskDecisionAttributes`<br>- `CompleteWorkflowExecutionDecisionAttributes`<br>- `FailWorkflowExecutionDecisionAttributes`<br>- `CancelWorkflowExecutionDecisionAttributes`<br>- `ContinueAsNewWorkflowExecutionDecisionAttributes`<br>- `RecordMarkerDecisionAttributes`<br>- `StartTimerDecisionAttributes`<br>- `CancelTimerDecisionAttributes`<br>- `SignalExternalWorkflowExecutionDecisionAttributes`<br>- `RequestCancelExternalWorkflowExecutionDecisionAttributes`<br>- `StartChildWorkflowExecutionDecisionAttributes`

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `decisionType` | [DecisionType](shapes-1.md#decisiontype) | yes |  | Specifies the type of the decision. |
| `scheduleActivityTaskDecisionAttributes` | [ScheduleActivityTaskDecisionAttributes](shapes-1.md#scheduleactivitytaskdecisionattributes) | no |  | Provides the details of the `ScheduleActivityTask` decision. It isn't set for other decision types. |
| `requestCancelActivityTaskDecisionAttributes` | [RequestCancelActivityTaskDecisionAttributes](shapes-1.md#requestcancelactivitytaskdecisionattributes) | no |  | Provides the details of the `RequestCancelActivityTask` decision. It isn't set for other decision types. |
| `completeWorkflowExecutionDecisionAttributes` | [CompleteWorkflowExecutionDecisionAttributes](shapes-1.md#completeworkflowexecutiondecisionattributes) | no |  | Provides the details of the `CompleteWorkflowExecution` decision. It isn't set for other decision types. |
| `failWorkflowExecutionDecisionAttributes` | [FailWorkflowExecutionDecisionAttributes](shapes-1.md#failworkflowexecutiondecisionattributes) | no |  | Provides the details of the `FailWorkflowExecution` decision. It isn't set for other decision types. |
| `cancelWorkflowExecutionDecisionAttributes` | [CancelWorkflowExecutionDecisionAttributes](shapes-1.md#cancelworkflowexecutiondecisionattributes) | no |  | Provides the details of the `CancelWorkflowExecution` decision. It isn't set for other decision types. |
| `continueAsNewWorkflowExecutionDecisionAttributes` | [ContinueAsNewWorkflowExecutionDecisionAttributes](shapes-1.md#continueasnewworkflowexecutiondecisionattributes) | no |  | Provides the details of the `ContinueAsNewWorkflowExecution` decision. It isn't set for other decision types. |
| `recordMarkerDecisionAttributes` | [RecordMarkerDecisionAttributes](shapes-1.md#recordmarkerdecisionattributes) | no |  | Provides the details of the `RecordMarker` decision. It isn't set for other decision types. |
| `startTimerDecisionAttributes` | [StartTimerDecisionAttributes](shapes-1.md#starttimerdecisionattributes) | no |  | Provides the details of the `StartTimer` decision. It isn't set for other decision types. |
| `cancelTimerDecisionAttributes` | [CancelTimerDecisionAttributes](shapes-1.md#canceltimerdecisionattributes) | no |  | Provides the details of the `CancelTimer` decision. It isn't set for other decision types. |
| `signalExternalWorkflowExecutionDecisionAttributes` | [SignalExternalWorkflowExecutionDecisionAttributes](shapes-1.md#signalexternalworkflowexecutiondecisionattributes) | no |  | Provides the details of the `SignalExternalWorkflowExecution` decision. It isn't set for other decision types. |
| `requestCancelExternalWorkflowExecutionDecisionAttributes` | [RequestCancelExternalWorkflowExecutionDecisionAttributes](shapes-1.md#requestcancelexternalworkflowexecutiondecisionattributes) | no |  | Provides the details of the `RequestCancelExternalWorkflowExecution` decision. It isn't set for other decision types. |
| `startChildWorkflowExecutionDecisionAttributes` | [StartChildWorkflowExecutionDecisionAttributes](shapes-1.md#startchildworkflowexecutiondecisionattributes) | no |  | Provides the details of the `StartChildWorkflowExecution` decision. It isn't set for other decision types. |
| `scheduleLambdaFunctionDecisionAttributes` | [ScheduleLambdaFunctionDecisionAttributes](shapes-1.md#schedulelambdafunctiondecisionattributes) | no |  | Provides the details of the `ScheduleLambdaFunction` decision. It isn't set for other decision types. |

### DecisionTaskCompletedEventAttributes

- Kind: structure
- Provides the details of the `DecisionTaskCompleted` event.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `executionContext` | string | no | length 0..32768 | User defined context for the workflow execution. |
| `scheduledEventId` | long | yes | model default `0` | The ID of the `DecisionTaskScheduled` event that was recorded when this decision task was scheduled. This information can be useful for diagnosing problems by tracing back the chain of events leading up to this event. |
| `startedEventId` | long | yes | model default `0` | The ID of the `DecisionTaskStarted` event recorded when this decision task was started. This information can be useful for diagnosing problems by tracing back the chain of events leading up to this event. |
| `taskList` | [TaskList](shapes-1.md#tasklist) | no |  |  |
| `taskListScheduleToStartTimeout` | string | no | length 0..8 | The maximum amount of time the decision task can wait to be assigned to a worker. |

### DecisionTaskScheduledEventAttributes

- Kind: structure
- Provides details about the `DecisionTaskScheduled` event.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `taskList` | [TaskList](shapes-1.md#tasklist) | yes |  | The name of the task list in which the decision task was scheduled. |
| `taskPriority` | string | no |  | A task priority that, if set, specifies the priority for this decision task. Valid values are integers that range from Java's `Integer.MIN_VALUE` (-2147483648) to `Integer.MAX_VALUE` (2147483647). Higher numbers indicate higher priority.<br>For more information about setting task priority, see [Setting Task Priority](https://docs.aws.amazon.com/amazonswf/latest/developerguide/programming-priority.html) in the Amazon SWF Developer Guide. |
| `startToCloseTimeout` | string | no | length 0..8 | The maximum duration for this decision task. The task is considered timed out if it doesn't completed within this duration.<br>The duration is specified in seconds, an integer greater than or equal to `0`. You can use `NONE` to specify unlimited duration. |
| `scheduleToStartTimeout` | string | no | length 0..8 | The maximum amount of time the decision task can wait to be assigned to a worker. |

### DecisionTaskStartedEventAttributes

- Kind: structure
- Provides the details of the `DecisionTaskStarted` event.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `identity` | string | no | length 0..256 | Identity of the decider making the request. This enables diagnostic tracing when problems arise. The form of this identity is user defined. |
| `scheduledEventId` | long | yes | model default `0` | The ID of the `DecisionTaskScheduled` event that was recorded when this decision task was scheduled. This information can be useful for diagnosing problems by tracing back the chain of events leading up to this event. |

### DecisionTaskTimedOutEventAttributes

- Kind: structure
- Provides the details of the `DecisionTaskTimedOut` event.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `timeoutType` | [DecisionTaskTimeoutType](shapes-1.md#decisiontasktimeouttype) | yes |  | The type of timeout that expired before the decision task could be completed. |
| `scheduledEventId` | long | yes | model default `0` | The ID of the `DecisionTaskScheduled` event that was recorded when this decision task was scheduled. This information can be useful for diagnosing problems by tracing back the chain of events leading up to this event. |
| `startedEventId` | long | yes | model default `0` | The ID of the `DecisionTaskStarted` event recorded when this decision task was started. This information can be useful for diagnosing problems by tracing back the chain of events leading up to this event. |

### DecisionTaskTimeoutType

- Kind: enum

| Value | Description |
|---|---|
| `START_TO_CLOSE` |  |
| `SCHEDULE_TO_START` |  |

### DecisionType

- Kind: enum

| Value | Description |
|---|---|
| `ScheduleActivityTask` |  |
| `RequestCancelActivityTask` |  |
| `CompleteWorkflowExecution` |  |
| `FailWorkflowExecution` |  |
| `CancelWorkflowExecution` |  |
| `ContinueAsNewWorkflowExecution` |  |
| `RecordMarker` |  |
| `StartTimer` |  |
| `CancelTimer` |  |
| `SignalExternalWorkflowExecution` |  |
| `RequestCancelExternalWorkflowExecution` |  |
| `StartChildWorkflowExecution` |  |
| `ScheduleLambdaFunction` |  |

### DefaultUndefinedFault

- Kind: structure (error, client)
- The `StartWorkflowExecution` API action was called without the required parameters set.<br>Some workflow execution parameters, such as the decision `taskList`, must be set to start the execution. However, these parameters might have been set as defaults when the workflow type was registered. In this case, you can omit these parameters from the `StartWorkflowExecution` call and Amazon SWF uses the values defined in the workflow type.<br>Note:<br>If these parameters aren't set and no default parameters were defined in the workflow type, this error is displayed.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `message` | string | no |  |  |

### DomainAlreadyExistsFault

- Kind: structure (error, client)
- Returned if the domain already exists. You may get this fault if you are registering a domain that is either already registered or deprecated, or if you undeprecate a domain that is currently registered.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `message` | string | no |  | A description that may help with diagnosing the cause of the fault. |

### DomainConfiguration

- Kind: structure
- Contains the configuration settings of a domain.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `workflowExecutionRetentionPeriodInDays` | string | yes | length 1..8 | The retention period for workflow executions in this domain. |

### DomainDeprecatedFault

- Kind: structure (error, client)
- Returned when the specified domain has been deprecated.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `message` | string | no |  | A description that may help with diagnosing the cause of the fault. |

### DomainInfo

- Kind: structure
- Contains general information about a domain.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `name` | string | yes | length 1..256 | The name of the domain. This name is unique within the account. |
| `status` | [RegistrationStatus](shapes-1.md#registrationstatus) | yes |  | The status of the domain:<br>- `REGISTERED` – The domain is properly registered and available. You can use this domain for registering types and creating new workflow executions.<br>- `DEPRECATED` – The domain was deprecated using DeprecateDomain, but is still in use. You should not create new workflow executions in this domain. |
| `description` | string | no | length 0..1024 | The description of the domain provided through RegisterDomain. |
| `arn` | string | no | length 1..1600 | The ARN of the domain. |

### EventType

- Kind: enum

| Value | Description |
|---|---|
| `WorkflowExecutionStarted` |  |
| `WorkflowExecutionCancelRequested` |  |
| `WorkflowExecutionCompleted` |  |
| `CompleteWorkflowExecutionFailed` |  |
| `WorkflowExecutionFailed` |  |
| `FailWorkflowExecutionFailed` |  |
| `WorkflowExecutionTimedOut` |  |
| `WorkflowExecutionCanceled` |  |
| `CancelWorkflowExecutionFailed` |  |
| `WorkflowExecutionContinuedAsNew` |  |
| `ContinueAsNewWorkflowExecutionFailed` |  |
| `WorkflowExecutionTerminated` |  |
| `DecisionTaskScheduled` |  |
| `DecisionTaskStarted` |  |
| `DecisionTaskCompleted` |  |
| `DecisionTaskTimedOut` |  |
| `ActivityTaskScheduled` |  |
| `ScheduleActivityTaskFailed` |  |
| `ActivityTaskStarted` |  |
| `ActivityTaskCompleted` |  |
| `ActivityTaskFailed` |  |
| `ActivityTaskTimedOut` |  |
| `ActivityTaskCanceled` |  |
| `ActivityTaskCancelRequested` |  |
| `RequestCancelActivityTaskFailed` |  |
| `WorkflowExecutionSignaled` |  |
| `MarkerRecorded` |  |
| `RecordMarkerFailed` |  |
| `TimerStarted` |  |
| `StartTimerFailed` |  |
| `TimerFired` |  |
| `TimerCanceled` |  |
| `CancelTimerFailed` |  |
| `StartChildWorkflowExecutionInitiated` |  |
| `StartChildWorkflowExecutionFailed` |  |
| `ChildWorkflowExecutionStarted` |  |
| `ChildWorkflowExecutionCompleted` |  |
| `ChildWorkflowExecutionFailed` |  |
| `ChildWorkflowExecutionTimedOut` |  |
| `ChildWorkflowExecutionCanceled` |  |
| `ChildWorkflowExecutionTerminated` |  |
| `SignalExternalWorkflowExecutionInitiated` |  |
| `SignalExternalWorkflowExecutionFailed` |  |
| `ExternalWorkflowExecutionSignaled` |  |
| `RequestCancelExternalWorkflowExecutionInitiated` |  |
| `RequestCancelExternalWorkflowExecutionFailed` |  |
| `ExternalWorkflowExecutionCancelRequested` |  |
| `LambdaFunctionScheduled` |  |
| `LambdaFunctionStarted` |  |
| `LambdaFunctionCompleted` |  |
| `LambdaFunctionFailed` |  |
| `LambdaFunctionTimedOut` |  |
| `ScheduleLambdaFunctionFailed` |  |
| `StartLambdaFunctionFailed` |  |

### ExecutionStatus

- Kind: enum

| Value | Description |
|---|---|
| `OPEN` |  |
| `CLOSED` |  |

### ExecutionTimeFilter

- Kind: structure
- Used to filter the workflow executions in visibility APIs by various time-based rules. Each parameter, if specified, defines a rule that must be satisfied by each returned query result. The parameter values are in the [Unix Time format](https://en.wikipedia.org/wiki/Unix_time). For example: `"oldestDate": 1325376070.`

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `oldestDate` | timestamp | yes |  | Specifies the oldest start or close date and time to return. |
| `latestDate` | timestamp | no |  | Specifies the latest start or close date and time to return. |

### ExternalWorkflowExecutionCancelRequestedEventAttributes

- Kind: structure
- Provides the details of the `ExternalWorkflowExecutionCancelRequested` event.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `workflowExecution` | [WorkflowExecution](shapes-1.md#workflowexecution) | yes |  | The external workflow execution to which the cancellation request was delivered. |
| `initiatedEventId` | long | yes | model default `0` | The ID of the `RequestCancelExternalWorkflowExecutionInitiated` event corresponding to the `RequestCancelExternalWorkflowExecution` decision to cancel this external workflow execution. This information can be useful for diagnosing problems by tracing back the chain of events leading up to this event. |

### ExternalWorkflowExecutionSignaledEventAttributes

- Kind: structure
- Provides the details of the `ExternalWorkflowExecutionSignaled` event.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `workflowExecution` | [WorkflowExecution](shapes-1.md#workflowexecution) | yes |  | The external workflow execution that the signal was delivered to. |
| `initiatedEventId` | long | yes | model default `0` | The ID of the `SignalExternalWorkflowExecutionInitiated` event corresponding to the `SignalExternalWorkflowExecution` decision to request this signal. This information can be useful for diagnosing problems by tracing back the chain of events leading up to this event. |

### FailWorkflowExecutionDecisionAttributes

- Kind: structure
- Provides the details of the `FailWorkflowExecution` decision.<br>Access Control<br>You can use IAM policies to control this decision's access to Amazon SWF resources as follows:<br>- Use a `Resource` element with the domain name to limit the action to only specified domains.<br>- Use an `Action` element to allow or deny permission to call this action.<br>- You cannot use an IAM policy to constrain this action's parameters.<br>If the caller doesn't have sufficient permissions to invoke the action, or the parameter values fall outside the specified constraints, the action fails. The associated event attribute's `cause` parameter is set to `OPERATION_NOT_PERMITTED`. For details and example IAM policies, see [Using IAM to Manage Access to Amazon SWF Workflows](https://docs.aws.amazon.com/amazonswf/latest/developerguide/swf-dev-iam.html) in the Amazon SWF Developer Guide.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `reason` | string | no | length 0..256 | A descriptive reason for the failure that may help in diagnostics. |
| `details` | string | no | length 0..32768 | Details of the failure. |

### FailWorkflowExecutionFailedCause

- Kind: enum

| Value | Description |
|---|---|
| `UNHANDLED_DECISION` |  |
| `OPERATION_NOT_PERMITTED` |  |

### FailWorkflowExecutionFailedEventAttributes

- Kind: structure
- Provides the details of the `FailWorkflowExecutionFailed` event.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `cause` | [FailWorkflowExecutionFailedCause](shapes-1.md#failworkflowexecutionfailedcause) | yes |  | The cause of the failure. This information is generated by the system and can be useful for diagnostic purposes.<br>Note:<br>If `cause` is set to `OPERATION_NOT_PERMITTED`, the decision failed because it lacked sufficient permissions. For details and example IAM policies, see [Using IAM to Manage Access to Amazon SWF Workflows](https://docs.aws.amazon.com/amazonswf/latest/developerguide/swf-dev-iam.html) in the Amazon SWF Developer Guide. |
| `decisionTaskCompletedEventId` | long | yes | model default `0` | The ID of the `DecisionTaskCompleted` event corresponding to the decision task that resulted in the `FailWorkflowExecution` decision to fail this execution. This information can be useful for diagnosing problems by tracing back the chain of events leading up to this event. |

### LambdaFunctionCompletedEventAttributes

- Kind: structure
- Provides the details of the `LambdaFunctionCompleted` event. It isn't set for other event types.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `scheduledEventId` | long | yes | model default `0` | The ID of the `LambdaFunctionScheduled` event that was recorded when this Lambda task was scheduled. To help diagnose issues, use this information to trace back the chain of events leading up to this event. |
| `startedEventId` | long | yes | model default `0` | The ID of the `LambdaFunctionStarted` event recorded when this activity task started. To help diagnose issues, use this information to trace back the chain of events leading up to this event. |
| `result` | string | no | length 0..32768 | The results of the Lambda task. |

### LambdaFunctionFailedEventAttributes

- Kind: structure
- Provides the details of the `LambdaFunctionFailed` event. It isn't set for other event types.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `scheduledEventId` | long | yes | model default `0` | The ID of the `LambdaFunctionScheduled` event that was recorded when this activity task was scheduled. To help diagnose issues, use this information to trace back the chain of events leading up to this event. |
| `startedEventId` | long | yes | model default `0` | The ID of the `LambdaFunctionStarted` event recorded when this activity task started. To help diagnose issues, use this information to trace back the chain of events leading up to this event. |
| `reason` | string | no | length 0..256 | The reason provided for the failure. |
| `details` | string | no | length 0..32768 | The details of the failure. |

### LambdaFunctionScheduledEventAttributes

- Kind: structure
- Provides the details of the `LambdaFunctionScheduled` event. It isn't set for other event types.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `id` | string | yes | length 1..256 | The unique ID of the Lambda task. |
| `name` | string | yes | length 1..64 | The name of the Lambda function. |
| `control` | string | no | length 0..32768 | Data attached to the event that the decider can use in subsequent workflow tasks. This data isn't sent to the Lambda task. |
| `input` | string | no | length 0..32768 | The input provided to the Lambda task. |
| `startToCloseTimeout` | string | no | length 0..8 | The maximum amount of time a worker can take to process the Lambda task. |
| `decisionTaskCompletedEventId` | long | yes | model default `0` | The ID of the `LambdaFunctionCompleted` event corresponding to the decision that resulted in scheduling this activity task. To help diagnose issues, use this information to trace back the chain of events leading up to this event. |

### LambdaFunctionStartedEventAttributes

- Kind: structure
- Provides the details of the `LambdaFunctionStarted` event. It isn't set for other event types.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `scheduledEventId` | long | yes | model default `0` | The ID of the `LambdaFunctionScheduled` event that was recorded when this activity task was scheduled. To help diagnose issues, use this information to trace back the chain of events leading up to this event. |

### LambdaFunctionTimedOutEventAttributes

- Kind: structure
- Provides details of the `LambdaFunctionTimedOut` event.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `scheduledEventId` | long | yes | model default `0` | The ID of the `LambdaFunctionScheduled` event that was recorded when this activity task was scheduled. To help diagnose issues, use this information to trace back the chain of events leading up to this event. |
| `startedEventId` | long | yes | model default `0` | The ID of the `ActivityTaskStarted` event that was recorded when this activity task started. To help diagnose issues, use this information to trace back the chain of events leading up to this event. |
| `timeoutType` | [LambdaFunctionTimeoutType](shapes-1.md#lambdafunctiontimeouttype) | no |  | The type of the timeout that caused this event. |

### LambdaFunctionTimeoutType

- Kind: enum

| Value | Description |
|---|---|
| `START_TO_CLOSE` |  |

### LimitExceededFault

- Kind: structure (error, client)
- Returned by any operation if a system imposed limitation has been reached. To address this fault you should either clean up unused resources or increase the limit by contacting AWS.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `message` | string | no |  | A description that may help with diagnosing the cause of the fault. |

### MarkerRecordedEventAttributes

- Kind: structure
- Provides the details of the `MarkerRecorded` event.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `markerName` | string | yes | length 1..256 | The name of the marker. |
| `details` | string | no | length 0..32768 | The details of the marker. |
| `decisionTaskCompletedEventId` | long | yes | model default `0` | The ID of the `DecisionTaskCompleted` event corresponding to the decision task that resulted in the `RecordMarker` decision that requested this marker. This information can be useful for diagnosing problems by tracing back the chain of events leading up to this event. |

### OperationNotPermittedFault

- Kind: structure (error, client)
- Returned when the caller doesn't have sufficient permissions to invoke the action.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `message` | string | no |  | A description that may help with diagnosing the cause of the fault. |

### RecordMarkerDecisionAttributes

- Kind: structure
- Provides the details of the `RecordMarker` decision.<br>Access Control<br>You can use IAM policies to control this decision's access to Amazon SWF resources as follows:<br>- Use a `Resource` element with the domain name to limit the action to only specified domains.<br>- Use an `Action` element to allow or deny permission to call this action.<br>- You cannot use an IAM policy to constrain this action's parameters.<br>If the caller doesn't have sufficient permissions to invoke the action, or the parameter values fall outside the specified constraints, the action fails. The associated event attribute's `cause` parameter is set to `OPERATION_NOT_PERMITTED`. For details and example IAM policies, see [Using IAM to Manage Access to Amazon SWF Workflows](https://docs.aws.amazon.com/amazonswf/latest/developerguide/swf-dev-iam.html) in the Amazon SWF Developer Guide.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `markerName` | string | yes | length 1..256 | The name of the marker. |
| `details` | string | no | length 0..32768 | The details of the marker. |

### RecordMarkerFailedCause

- Kind: enum

| Value | Description |
|---|---|
| `OPERATION_NOT_PERMITTED` |  |

### RecordMarkerFailedEventAttributes

- Kind: structure
- Provides the details of the `RecordMarkerFailed` event.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `markerName` | string | yes | length 1..256 | The marker's name. |
| `cause` | [RecordMarkerFailedCause](shapes-1.md#recordmarkerfailedcause) | yes |  | The cause of the failure. This information is generated by the system and can be useful for diagnostic purposes.<br>Note:<br>If `cause` is set to `OPERATION_NOT_PERMITTED`, the decision failed because it lacked sufficient permissions. For details and example IAM policies, see [Using IAM to Manage Access to Amazon SWF Workflows](https://docs.aws.amazon.com/amazonswf/latest/developerguide/swf-dev-iam.html) in the Amazon SWF Developer Guide. |
| `decisionTaskCompletedEventId` | long | yes | model default `0` | The ID of the `DecisionTaskCompleted` event corresponding to the decision task that resulted in the `RecordMarkerFailed` decision for this cancellation request. This information can be useful for diagnosing problems by tracing back the chain of events leading up to this event. |

### RegistrationStatus

- Kind: enum

| Value | Description |
|---|---|
| `REGISTERED` |  |
| `DEPRECATED` |  |

### RequestCancelActivityTaskDecisionAttributes

- Kind: structure
- Provides the details of the `RequestCancelActivityTask` decision.<br>Access Control<br>You can use IAM policies to control this decision's access to Amazon SWF resources as follows:<br>- Use a `Resource` element with the domain name to limit the action to only specified domains.<br>- Use an `Action` element to allow or deny permission to call this action.<br>- You cannot use an IAM policy to constrain this action's parameters.<br>If the caller doesn't have sufficient permissions to invoke the action, or the parameter values fall outside the specified constraints, the action fails. The associated event attribute's `cause` parameter is set to `OPERATION_NOT_PERMITTED`. For details and example IAM policies, see [Using IAM to Manage Access to Amazon SWF Workflows](https://docs.aws.amazon.com/amazonswf/latest/developerguide/swf-dev-iam.html) in the Amazon SWF Developer Guide.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `activityId` | string | yes | length 1..256 | The `activityId` of the activity task to be canceled. |

### RequestCancelActivityTaskFailedCause

- Kind: enum

| Value | Description |
|---|---|
| `ACTIVITY_ID_UNKNOWN` |  |
| `OPERATION_NOT_PERMITTED` |  |

### RequestCancelActivityTaskFailedEventAttributes

- Kind: structure
- Provides the details of the `RequestCancelActivityTaskFailed` event.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `activityId` | string | yes | length 1..256 | The activityId provided in the `RequestCancelActivityTask` decision that failed. |
| `cause` | [RequestCancelActivityTaskFailedCause](shapes-1.md#requestcancelactivitytaskfailedcause) | yes |  | The cause of the failure. This information is generated by the system and can be useful for diagnostic purposes.<br>Note:<br>If `cause` is set to `OPERATION_NOT_PERMITTED`, the decision failed because it lacked sufficient permissions. For details and example IAM policies, see [Using IAM to Manage Access to Amazon SWF Workflows](https://docs.aws.amazon.com/amazonswf/latest/developerguide/swf-dev-iam.html) in the Amazon SWF Developer Guide. |
| `decisionTaskCompletedEventId` | long | yes | model default `0` | The ID of the `DecisionTaskCompleted` event corresponding to the decision task that resulted in the `RequestCancelActivityTask` decision for this cancellation request. This information can be useful for diagnosing problems by tracing back the chain of events leading up to this event. |

### RequestCancelExternalWorkflowExecutionDecisionAttributes

- Kind: structure
- Provides the details of the `RequestCancelExternalWorkflowExecution` decision.<br>Access Control<br>You can use IAM policies to control this decision's access to Amazon SWF resources as follows:<br>- Use a `Resource` element with the domain name to limit the action to only specified domains.<br>- Use an `Action` element to allow or deny permission to call this action.<br>- You cannot use an IAM policy to constrain this action's parameters.<br>If the caller doesn't have sufficient permissions to invoke the action, or the parameter values fall outside the specified constraints, the action fails. The associated event attribute's `cause` parameter is set to `OPERATION_NOT_PERMITTED`. For details and example IAM policies, see [Using IAM to Manage Access to Amazon SWF Workflows](https://docs.aws.amazon.com/amazonswf/latest/developerguide/swf-dev-iam.html) in the Amazon SWF Developer Guide.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `workflowId` | string | yes | length 1..256 | The `workflowId` of the external workflow execution to cancel. |
| `runId` | string | no | length 0..64 | The `runId` of the external workflow execution to cancel. |
| `control` | string | no | length 0..32768 | The data attached to the event that can be used by the decider in subsequent workflow tasks. |

### RequestCancelExternalWorkflowExecutionFailedCause

- Kind: enum

| Value | Description |
|---|---|
| `UNKNOWN_EXTERNAL_WORKFLOW_EXECUTION` |  |
| `REQUEST_CANCEL_EXTERNAL_WORKFLOW_EXECUTION_RATE_EXCEEDED` |  |
| `OPERATION_NOT_PERMITTED` |  |

### RequestCancelExternalWorkflowExecutionFailedEventAttributes

- Kind: structure
- Provides the details of the `RequestCancelExternalWorkflowExecutionFailed` event.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `workflowId` | string | yes | length 1..256 | The `workflowId` of the external workflow to which the cancel request was to be delivered. |
| `runId` | string | no | length 0..64 | The `runId` of the external workflow execution. |
| `cause` | [RequestCancelExternalWorkflowExecutionFailedCause](shapes-1.md#requestcancelexternalworkflowexecutionfailedcause) | yes |  | The cause of the failure. This information is generated by the system and can be useful for diagnostic purposes.<br>Note:<br>If `cause` is set to `OPERATION_NOT_PERMITTED`, the decision failed because it lacked sufficient permissions. For details and example IAM policies, see [Using IAM to Manage Access to Amazon SWF Workflows](https://docs.aws.amazon.com/amazonswf/latest/developerguide/swf-dev-iam.html) in the Amazon SWF Developer Guide. |
| `initiatedEventId` | long | yes | model default `0` | The ID of the `RequestCancelExternalWorkflowExecutionInitiated` event corresponding to the `RequestCancelExternalWorkflowExecution` decision to cancel this external workflow execution. This information can be useful for diagnosing problems by tracing back the chain of events leading up to this event. |
| `decisionTaskCompletedEventId` | long | yes | model default `0` | The ID of the `DecisionTaskCompleted` event corresponding to the decision task that resulted in the `RequestCancelExternalWorkflowExecution` decision for this cancellation request. This information can be useful for diagnosing problems by tracing back the chain of events leading up to this event. |
| `control` | string | no | length 0..32768 | The data attached to the event that the decider can use in subsequent workflow tasks. This data isn't sent to the workflow execution. |

### RequestCancelExternalWorkflowExecutionInitiatedEventAttributes

- Kind: structure
- Provides the details of the `RequestCancelExternalWorkflowExecutionInitiated` event.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `workflowId` | string | yes | length 1..256 | The `workflowId` of the external workflow execution to be canceled. |
| `runId` | string | no | length 0..64 | The `runId` of the external workflow execution to be canceled. |
| `decisionTaskCompletedEventId` | long | yes | model default `0` | The ID of the `DecisionTaskCompleted` event corresponding to the decision task that resulted in the `RequestCancelExternalWorkflowExecution` decision for this cancellation request. This information can be useful for diagnosing problems by tracing back the chain of events leading up to this event. |
| `control` | string | no | length 0..32768 | Data attached to the event that can be used by the decider in subsequent workflow tasks. |

### ResourceTag

- Kind: structure
- Tags are key-value pairs that can be associated with Amazon SWF state machines and activities.<br>Tags may only contain unicode letters, digits, whitespace, or these symbols: `_ . : / = + - @`.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `key` | string | yes | length 1..128 | The key of a tag. |
| `value` | string | no | length 0..256 | The value of a tag. |

### ScheduleActivityTaskDecisionAttributes

- Kind: structure
- Provides the details of the `ScheduleActivityTask` decision.<br>Access Control<br>You can use IAM policies to control this decision's access to Amazon SWF resources as follows:<br>- Use a `Resource` element with the domain name to limit the action to only specified domains.<br>- Use an `Action` element to allow or deny permission to call this action.<br>- Constrain the following parameters by using a `Condition` element with the appropriate keys.<br>- `activityType.name` – String constraint. The key is `swf:activityType.name`.<br>- `activityType.version` – String constraint. The key is `swf:activityType.version`.<br>- `taskList` – String constraint. The key is `swf:taskList.name`.<br>If the caller doesn't have sufficient permissions to invoke the action, or the parameter values fall outside the specified constraints, the action fails. The associated event attribute's `cause` parameter is set to `OPERATION_NOT_PERMITTED`. For details and example IAM policies, see [Using IAM to Manage Access to Amazon SWF Workflows](https://docs.aws.amazon.com/amazonswf/latest/developerguide/swf-dev-iam.html) in the Amazon SWF Developer Guide.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `activityType` | [ActivityType](shapes-1.md#activitytype) | yes |  | The type of the activity task to schedule. |
| `activityId` | string | yes | length 1..256 | The `activityId` of the activity task.<br>The specified string must not contain a `:` (colon), `/` (slash), `\|` (vertical bar), or any control characters (`\u0000-\u001f` \| `\u007f-\u009f`). Also, it must not be the literal string `arn`. |
| `control` | string | no | length 0..32768 | Data attached to the event that can be used by the decider in subsequent workflow tasks. This data isn't sent to the activity. |
| `input` | string | no | length 0..32768 | The input provided to the activity task. |
| `scheduleToCloseTimeout` | string | no | length 0..8 | The maximum duration for this activity task.<br>The duration is specified in seconds, an integer greater than or equal to `0`. You can use `NONE` to specify unlimited duration.<br>Note:<br>A schedule-to-close timeout for this activity task must be specified either as a default for the activity type or through this field. If neither this field is set nor a default schedule-to-close timeout was specified at registration time then a fault is returned. |
| `taskList` | [TaskList](shapes-1.md#tasklist) | no |  | If set, specifies the name of the task list in which to schedule the activity task. If not specified, the `defaultTaskList` registered with the activity type is used.<br>Note:<br>A task list for this activity task must be specified either as a default for the activity type or through this field. If neither this field is set nor a default task list was specified at registration time then a fault is returned.<br>The specified string must not contain a `:` (colon), `/` (slash), `\|` (vertical bar), or any control characters (`\u0000-\u001f` \| `\u007f-\u009f`). Also, it must not be the literal string `arn`. |
| `taskPriority` | string | no |  | If set, specifies the priority with which the activity task is to be assigned to a worker. This overrides the defaultTaskPriority specified when registering the activity type using RegisterActivityType. Valid values are integers that range from Java's `Integer.MIN_VALUE` (-2147483648) to `Integer.MAX_VALUE` (2147483647). Higher numbers indicate higher priority.<br>For more information about setting task priority, see [Setting Task Priority](https://docs.aws.amazon.com/amazonswf/latest/developerguide/programming-priority.html) in the Amazon SWF Developer Guide. |
| `scheduleToStartTimeout` | string | no | length 0..8 | If set, specifies the maximum duration the activity task can wait to be assigned to a worker. This overrides the default schedule-to-start timeout specified when registering the activity type using RegisterActivityType.<br>The duration is specified in seconds, an integer greater than or equal to `0`. You can use `NONE` to specify unlimited duration.<br>Note:<br>A schedule-to-start timeout for this activity task must be specified either as a default for the activity type or through this field. If neither this field is set nor a default schedule-to-start timeout was specified at registration time then a fault is returned. |
| `startToCloseTimeout` | string | no | length 0..8 | If set, specifies the maximum duration a worker may take to process this activity task. This overrides the default start-to-close timeout specified when registering the activity type using RegisterActivityType.<br>The duration is specified in seconds, an integer greater than or equal to `0`. You can use `NONE` to specify unlimited duration.<br>Note:<br>A start-to-close timeout for this activity task must be specified either as a default for the activity type or through this field. If neither this field is set nor a default start-to-close timeout was specified at registration time then a fault is returned. |
| `heartbeatTimeout` | string | no | length 0..8 | If set, specifies the maximum time before which a worker processing a task of this type must report progress by calling RecordActivityTaskHeartbeat. If the timeout is exceeded, the activity task is automatically timed out. If the worker subsequently attempts to record a heartbeat or returns a result, it is ignored. This overrides the default heartbeat timeout specified when registering the activity type using RegisterActivityType.<br>The duration is specified in seconds, an integer greater than or equal to `0`. You can use `NONE` to specify unlimited duration. |

### ScheduleActivityTaskFailedCause

- Kind: enum

| Value | Description |
|---|---|
| `ACTIVITY_TYPE_DEPRECATED` |  |
| `ACTIVITY_TYPE_DOES_NOT_EXIST` |  |
| `ACTIVITY_ID_ALREADY_IN_USE` |  |
| `OPEN_ACTIVITIES_LIMIT_EXCEEDED` |  |
| `ACTIVITY_CREATION_RATE_EXCEEDED` |  |
| `DEFAULT_SCHEDULE_TO_CLOSE_TIMEOUT_UNDEFINED` |  |
| `DEFAULT_TASK_LIST_UNDEFINED` |  |
| `DEFAULT_SCHEDULE_TO_START_TIMEOUT_UNDEFINED` |  |
| `DEFAULT_START_TO_CLOSE_TIMEOUT_UNDEFINED` |  |
| `DEFAULT_HEARTBEAT_TIMEOUT_UNDEFINED` |  |
| `OPERATION_NOT_PERMITTED` |  |

### ScheduleActivityTaskFailedEventAttributes

- Kind: structure
- Provides the details of the `ScheduleActivityTaskFailed` event.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `activityType` | [ActivityType](shapes-1.md#activitytype) | yes |  | The activity type provided in the `ScheduleActivityTask` decision that failed. |
| `activityId` | string | yes | length 1..256 | The activityId provided in the `ScheduleActivityTask` decision that failed. |
| `cause` | [ScheduleActivityTaskFailedCause](shapes-1.md#scheduleactivitytaskfailedcause) | yes |  | The cause of the failure. This information is generated by the system and can be useful for diagnostic purposes.<br>Note:<br>If `cause` is set to `OPERATION_NOT_PERMITTED`, the decision failed because it lacked sufficient permissions. For details and example IAM policies, see [Using IAM to Manage Access to Amazon SWF Workflows](https://docs.aws.amazon.com/amazonswf/latest/developerguide/swf-dev-iam.html) in the Amazon SWF Developer Guide. |
| `decisionTaskCompletedEventId` | long | yes | model default `0` | The ID of the `DecisionTaskCompleted` event corresponding to the decision that resulted in the scheduling of this activity task. This information can be useful for diagnosing problems by tracing back the chain of events leading up to this event. |

### ScheduleLambdaFunctionDecisionAttributes

- Kind: structure
- Decision attributes specified in `scheduleLambdaFunctionDecisionAttributes` within the list of decisions `decisions` passed to RespondDecisionTaskCompleted.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `id` | string | yes | length 1..256 | A string that identifies the Lambda function execution in the event history. |
| `name` | string | yes | length 1..64 | The name, or ARN, of the Lambda function to schedule. |
| `control` | string | no | length 0..32768 | The data attached to the event that the decider can use in subsequent workflow tasks. This data isn't sent to the Lambda task. |
| `input` | string | no | length 0..32768 | The optional input data to be supplied to the Lambda function. |
| `startToCloseTimeout` | string | no | length 0..8 | The timeout value, in seconds, after which the Lambda function is considered to be failed once it has started. This can be any integer from 1-900 (1s-15m).<br>If no value is supplied, then a default value of 900s is assumed. |

### ScheduleLambdaFunctionFailedCause

- Kind: enum

| Value | Description |
|---|---|
| `ID_ALREADY_IN_USE` |  |
| `OPEN_LAMBDA_FUNCTIONS_LIMIT_EXCEEDED` |  |
| `LAMBDA_FUNCTION_CREATION_RATE_EXCEEDED` |  |
| `LAMBDA_SERVICE_NOT_AVAILABLE_IN_REGION` |  |

### ScheduleLambdaFunctionFailedEventAttributes

- Kind: structure
- Provides the details of the `ScheduleLambdaFunctionFailed` event. It isn't set for other event types.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `id` | string | yes | length 1..256 | The ID provided in the `ScheduleLambdaFunction` decision that failed. |
| `name` | string | yes | length 1..64 | The name of the Lambda function. |
| `cause` | [ScheduleLambdaFunctionFailedCause](shapes-1.md#schedulelambdafunctionfailedcause) | yes |  | The cause of the failure. To help diagnose issues, use this information to trace back the chain of events leading up to this event.<br>Note:<br>If `cause` is set to `OPERATION_NOT_PERMITTED`, the decision failed because it lacked sufficient permissions. For details and example IAM policies, see [Using IAM to Manage Access to Amazon SWF Workflows](https://docs.aws.amazon.com/amazonswf/latest/developerguide/swf-dev-iam.html) in the Amazon SWF Developer Guide. |
| `decisionTaskCompletedEventId` | long | yes | model default `0` | The ID of the `LambdaFunctionCompleted` event corresponding to the decision that resulted in scheduling this Lambda task. To help diagnose issues, use this information to trace back the chain of events leading up to this event. |

### SignalExternalWorkflowExecutionDecisionAttributes

- Kind: structure
- Provides the details of the `SignalExternalWorkflowExecution` decision.<br>Access Control<br>You can use IAM policies to control this decision's access to Amazon SWF resources as follows:<br>- Use a `Resource` element with the domain name to limit the action to only specified domains.<br>- Use an `Action` element to allow or deny permission to call this action.<br>- You cannot use an IAM policy to constrain this action's parameters.<br>If the caller doesn't have sufficient permissions to invoke the action, or the parameter values fall outside the specified constraints, the action fails. The associated event attribute's `cause` parameter is set to `OPERATION_NOT_PERMITTED`. For details and example IAM policies, see [Using IAM to Manage Access to Amazon SWF Workflows](https://docs.aws.amazon.com/amazonswf/latest/developerguide/swf-dev-iam.html) in the Amazon SWF Developer Guide.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `workflowId` | string | yes | length 1..256 | The `workflowId` of the workflow execution to be signaled. |
| `runId` | string | no | length 0..64 | The `runId` of the workflow execution to be signaled. |
| `signalName` | string | yes | length 1..256 | The name of the signal.The target workflow execution uses the signal name and input to process the signal. |
| `input` | string | no | length 0..32768 | The input data to be provided with the signal. The target workflow execution uses the signal name and input data to process the signal. |
| `control` | string | no | length 0..32768 | The data attached to the event that can be used by the decider in subsequent decision tasks. |

### SignalExternalWorkflowExecutionFailedCause

- Kind: enum

| Value | Description |
|---|---|
| `UNKNOWN_EXTERNAL_WORKFLOW_EXECUTION` |  |
| `SIGNAL_EXTERNAL_WORKFLOW_EXECUTION_RATE_EXCEEDED` |  |
| `OPERATION_NOT_PERMITTED` |  |

### SignalExternalWorkflowExecutionFailedEventAttributes

- Kind: structure
- Provides the details of the `SignalExternalWorkflowExecutionFailed` event.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `workflowId` | string | yes | length 1..256 | The `workflowId` of the external workflow execution that the signal was being delivered to. |
| `runId` | string | no | length 0..64 | The `runId` of the external workflow execution that the signal was being delivered to. |
| `cause` | [SignalExternalWorkflowExecutionFailedCause](shapes-1.md#signalexternalworkflowexecutionfailedcause) | yes |  | The cause of the failure. This information is generated by the system and can be useful for diagnostic purposes.<br>Note:<br>If `cause` is set to `OPERATION_NOT_PERMITTED`, the decision failed because it lacked sufficient permissions. For details and example IAM policies, see [Using IAM to Manage Access to Amazon SWF Workflows](https://docs.aws.amazon.com/amazonswf/latest/developerguide/swf-dev-iam.html) in the Amazon SWF Developer Guide. |
| `initiatedEventId` | long | yes | model default `0` | The ID of the `SignalExternalWorkflowExecutionInitiated` event corresponding to the `SignalExternalWorkflowExecution` decision to request this signal. This information can be useful for diagnosing problems by tracing back the chain of events leading up to this event. |
| `decisionTaskCompletedEventId` | long | yes | model default `0` | The ID of the `DecisionTaskCompleted` event corresponding to the decision task that resulted in the `SignalExternalWorkflowExecution` decision for this signal. This information can be useful for diagnosing problems by tracing back the chain of events leading up to this event. |
| `control` | string | no | length 0..32768 | The data attached to the event that the decider can use in subsequent workflow tasks. This data isn't sent to the workflow execution. |

### SignalExternalWorkflowExecutionInitiatedEventAttributes

- Kind: structure
- Provides the details of the `SignalExternalWorkflowExecutionInitiated` event.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `workflowId` | string | yes | length 1..256 | The `workflowId` of the external workflow execution. |
| `runId` | string | no | length 0..64 | The `runId` of the external workflow execution to send the signal to. |
| `signalName` | string | yes | length 1..256 | The name of the signal. |
| `input` | string | no | length 0..32768 | The input provided to the signal. |
| `decisionTaskCompletedEventId` | long | yes | model default `0` | The ID of the `DecisionTaskCompleted` event corresponding to the decision task that resulted in the `SignalExternalWorkflowExecution` decision for this signal. This information can be useful for diagnosing problems by tracing back the chain of events leading up to this event. |
| `control` | string | no | length 0..32768 | Data attached to the event that can be used by the decider in subsequent decision tasks. |

### StartChildWorkflowExecutionDecisionAttributes

- Kind: structure
- Provides the details of the `StartChildWorkflowExecution` decision.<br>Access Control<br>You can use IAM policies to control this decision's access to Amazon SWF resources as follows:<br>- Use a `Resource` element with the domain name to limit the action to only specified domains.<br>- Use an `Action` element to allow or deny permission to call this action.<br>- Constrain the following parameters by using a `Condition` element with the appropriate keys.<br>- `tagList.member.N` – The key is "swf:tagList.N" where N is the tag number from 0 to 4, inclusive.<br>- `taskList` – String constraint. The key is `swf:taskList.name`.<br>- `workflowType.name` – String constraint. The key is `swf:workflowType.name`.<br>- `workflowType.version` – String constraint. The key is `swf:workflowType.version`.<br>If the caller doesn't have sufficient permissions to invoke the action, or the parameter values fall outside the specified constraints, the action fails. The associated event attribute's `cause` parameter is set to `OPERATION_NOT_PERMITTED`. For details and example IAM policies, see [Using IAM to Manage Access to Amazon SWF Workflows](https://docs.aws.amazon.com/amazonswf/latest/developerguide/swf-dev-iam.html) in the Amazon SWF Developer Guide.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `workflowType` | [WorkflowType](shapes-1.md#workflowtype) | yes |  | The type of the workflow execution to be started. |
| `workflowId` | string | yes | length 1..256 | The `workflowId` of the workflow execution.<br>The specified string must not contain a `:` (colon), `/` (slash), `\|` (vertical bar), or any control characters (`\u0000-\u001f` \| `\u007f-\u009f`). Also, it must not be the literal string `arn`. |
| `control` | string | no | length 0..32768 | The data attached to the event that can be used by the decider in subsequent workflow tasks. This data isn't sent to the child workflow execution. |
| `input` | string | no | length 0..32768 | The input to be provided to the workflow execution. |
| `executionStartToCloseTimeout` | string | no | length 0..8 | The total duration for this workflow execution. This overrides the defaultExecutionStartToCloseTimeout specified when registering the workflow type.<br>The duration is specified in seconds, an integer greater than or equal to `0`. You can use `NONE` to specify unlimited duration.<br>Note:<br>An execution start-to-close timeout for this workflow execution must be specified either as a default for the workflow type or through this parameter. If neither this parameter is set nor a default execution start-to-close timeout was specified at registration time then a fault is returned. |
| `taskList` | [TaskList](shapes-1.md#tasklist) | no |  | The name of the task list to be used for decision tasks of the child workflow execution.<br>Note:<br>A task list for this workflow execution must be specified either as a default for the workflow type or through this parameter. If neither this parameter is set nor a default task list was specified at registration time then a fault is returned.<br>The specified string must not start or end with whitespace. It must not contain a `:` (colon), `/` (slash), `\|` (vertical bar), or any control characters (`\u0000-\u001f` \| `\u007f-\u009f`). Also, it must not be the literal string `arn`. |
| `taskPriority` | string | no |  | A task priority that, if set, specifies the priority for a decision task of this workflow execution. This overrides the defaultTaskPriority specified when registering the workflow type. Valid values are integers that range from Java's `Integer.MIN_VALUE` (-2147483648) to `Integer.MAX_VALUE` (2147483647). Higher numbers indicate higher priority.<br>For more information about setting task priority, see [Setting Task Priority](https://docs.aws.amazon.com/amazonswf/latest/developerguide/programming-priority.html) in the Amazon SWF Developer Guide. |
| `taskStartToCloseTimeout` | string | no | length 0..8 | Specifies the maximum duration of decision tasks for this workflow execution. This parameter overrides the `defaultTaskStartToCloseTimout` specified when registering the workflow type using RegisterWorkflowType.<br>The duration is specified in seconds, an integer greater than or equal to `0`. You can use `NONE` to specify unlimited duration.<br>Note:<br>A task start-to-close timeout for this workflow execution must be specified either as a default for the workflow type or through this parameter. If neither this parameter is set nor a default task start-to-close timeout was specified at registration time then a fault is returned. |
| `childPolicy` | [ChildPolicy](shapes-1.md#childpolicy) | no |  | If set, specifies the policy to use for the child workflow executions if the workflow execution being started is terminated by calling the TerminateWorkflowExecution action explicitly or due to an expired timeout. This policy overrides the default child policy specified when registering the workflow type using RegisterWorkflowType.<br>The supported child policies are:<br>- `TERMINATE` – The child executions are terminated.<br>- `REQUEST_CANCEL` – A request to cancel is attempted for each child execution by recording a `WorkflowExecutionCancelRequested` event in its history. It is up to the decider to take appropriate actions when it receives an execution history with this event.<br>- `ABANDON` – No action is taken. The child executions continue to run.<br>Note:<br>A child policy for this workflow execution must be specified either as a default for the workflow type or through this parameter. If neither this parameter is set nor a default child policy was specified at registration time then a fault is returned. |
| `tagList` | list<string> | no | length 0..5 | The list of tags to associate with the child workflow execution. A maximum of 5 tags can be specified. You can list workflow executions with a specific tag by calling ListOpenWorkflowExecutions or ListClosedWorkflowExecutions and specifying a TagFilter. |
| `lambdaRole` | string | no | length 1..1600 | The IAM role attached to the child workflow execution. |

### StartChildWorkflowExecutionFailedCause

- Kind: enum

| Value | Description |
|---|---|
| `WORKFLOW_TYPE_DOES_NOT_EXIST` |  |
| `WORKFLOW_TYPE_DEPRECATED` |  |
| `OPEN_CHILDREN_LIMIT_EXCEEDED` |  |
| `OPEN_WORKFLOWS_LIMIT_EXCEEDED` |  |
| `CHILD_CREATION_RATE_EXCEEDED` |  |
| `WORKFLOW_ALREADY_RUNNING` |  |
| `DEFAULT_EXECUTION_START_TO_CLOSE_TIMEOUT_UNDEFINED` |  |
| `DEFAULT_TASK_LIST_UNDEFINED` |  |
| `DEFAULT_TASK_START_TO_CLOSE_TIMEOUT_UNDEFINED` |  |
| `DEFAULT_CHILD_POLICY_UNDEFINED` |  |
| `OPERATION_NOT_PERMITTED` |  |

### StartChildWorkflowExecutionFailedEventAttributes

- Kind: structure
- Provides the details of the `StartChildWorkflowExecutionFailed` event.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `workflowType` | [WorkflowType](shapes-1.md#workflowtype) | yes |  | The workflow type provided in the `StartChildWorkflowExecution` Decision that failed. |
| `cause` | [StartChildWorkflowExecutionFailedCause](shapes-1.md#startchildworkflowexecutionfailedcause) | yes |  | The cause of the failure. This information is generated by the system and can be useful for diagnostic purposes.<br>Note:<br>When `cause` is set to `OPERATION_NOT_PERMITTED`, the decision fails because it lacks sufficient permissions. For details and example IAM policies, see [Using IAM to Manage Access to Amazon SWF Workflows](https://docs.aws.amazon.com/amazonswf/latest/developerguide/swf-dev-iam.html) in the Amazon SWF Developer Guide. |
| `workflowId` | string | yes | length 1..256 | The `workflowId` of the child workflow execution. |
| `initiatedEventId` | long | yes | model default `0` | When the `cause` is `WORKFLOW_ALREADY_RUNNING`, `initiatedEventId` is the ID of the `StartChildWorkflowExecutionInitiated` event that corresponds to the `StartChildWorkflowExecution` Decision to start the workflow execution. You can use this information to diagnose problems by tracing back the chain of events leading up to this event.<br>When the `cause` isn't `WORKFLOW_ALREADY_RUNNING`, `initiatedEventId` is set to `0` because the `StartChildWorkflowExecutionInitiated` event doesn't exist. |
| `decisionTaskCompletedEventId` | long | yes | model default `0` | The ID of the `DecisionTaskCompleted` event corresponding to the decision task that resulted in the `StartChildWorkflowExecution` Decision to request this child workflow execution. This information can be useful for diagnosing problems by tracing back the chain of events. |
| `control` | string | no | length 0..32768 | The data attached to the event that the decider can use in subsequent workflow tasks. This data isn't sent to the child workflow execution. |

### StartChildWorkflowExecutionInitiatedEventAttributes

- Kind: structure
- Provides the details of the `StartChildWorkflowExecutionInitiated` event.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `workflowId` | string | yes | length 1..256 | The `workflowId` of the child workflow execution. |
| `workflowType` | [WorkflowType](shapes-1.md#workflowtype) | yes |  | The type of the child workflow execution. |
| `control` | string | no | length 0..32768 | Data attached to the event that can be used by the decider in subsequent decision tasks. This data isn't sent to the activity. |
| `input` | string | no | length 0..32768 | The inputs provided to the child workflow execution. |
| `executionStartToCloseTimeout` | string | no | length 0..8 | The maximum duration for the child workflow execution. If the workflow execution isn't closed within this duration, it is timed out and force-terminated.<br>The duration is specified in seconds, an integer greater than or equal to `0`. You can use `NONE` to specify unlimited duration. |
| `taskList` | [TaskList](shapes-1.md#tasklist) | yes |  | The name of the task list used for the decision tasks of the child workflow execution. |
| `taskPriority` | string | no |  | The priority assigned for the decision tasks for this workflow execution. Valid values are integers that range from Java's `Integer.MIN_VALUE` (-2147483648) to `Integer.MAX_VALUE` (2147483647). Higher numbers indicate higher priority.<br>For more information about setting task priority, see [Setting Task Priority](https://docs.aws.amazon.com/amazonswf/latest/developerguide/programming-priority.html) in the Amazon SWF Developer Guide. |
| `decisionTaskCompletedEventId` | long | yes | model default `0` | The ID of the `DecisionTaskCompleted` event corresponding to the decision task that resulted in the `StartChildWorkflowExecution` Decision to request this child workflow execution. This information can be useful for diagnosing problems by tracing back the cause of events. |
| `childPolicy` | [ChildPolicy](shapes-1.md#childpolicy) | yes |  | The policy to use for the child workflow executions if this execution gets terminated by explicitly calling the TerminateWorkflowExecution action or due to an expired timeout.<br>The supported child policies are:<br>- `TERMINATE` – The child executions are terminated.<br>- `REQUEST_CANCEL` – A request to cancel is attempted for each child execution by recording a `WorkflowExecutionCancelRequested` event in its history. It is up to the decider to take appropriate actions when it receives an execution history with this event.<br>- `ABANDON` – No action is taken. The child executions continue to run. |
| `taskStartToCloseTimeout` | string | no | length 0..8 | The maximum duration allowed for the decision tasks for this workflow execution.<br>The duration is specified in seconds, an integer greater than or equal to `0`. You can use `NONE` to specify unlimited duration. |
| `tagList` | list<string> | no | length 0..5 | The list of tags to associated with the child workflow execution. |
| `lambdaRole` | string | no | length 1..1600 | The IAM role to attach to the child workflow execution. |

### StartLambdaFunctionFailedCause

- Kind: enum

| Value | Description |
|---|---|
| `ASSUME_ROLE_FAILED` |  |

### StartLambdaFunctionFailedEventAttributes

- Kind: structure
- Provides the details of the `StartLambdaFunctionFailed` event. It isn't set for other event types.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `scheduledEventId` | long | no | model default `0` | The ID of the `ActivityTaskScheduled` event that was recorded when this activity task was scheduled. To help diagnose issues, use this information to trace back the chain of events leading up to this event. |
| `cause` | [StartLambdaFunctionFailedCause](shapes-1.md#startlambdafunctionfailedcause) | no |  | The cause of the failure. To help diagnose issues, use this information to trace back the chain of events leading up to this event.<br>Note:<br>If `cause` is set to `OPERATION_NOT_PERMITTED`, the decision failed because the IAM role attached to the execution lacked sufficient permissions. For details and example IAM policies, see [Lambda Tasks](https://docs.aws.amazon.com/amazonswf/latest/developerguide/lambda-task.html) in the Amazon SWF Developer Guide. |
| `message` | string | no | length 0..1728 | A description that can help diagnose the cause of the fault. |

### StartTimerDecisionAttributes

- Kind: structure
- Provides the details of the `StartTimer` decision.<br>Access Control<br>You can use IAM policies to control this decision's access to Amazon SWF resources as follows:<br>- Use a `Resource` element with the domain name to limit the action to only specified domains.<br>- Use an `Action` element to allow or deny permission to call this action.<br>- You cannot use an IAM policy to constrain this action's parameters.<br>If the caller doesn't have sufficient permissions to invoke the action, or the parameter values fall outside the specified constraints, the action fails. The associated event attribute's `cause` parameter is set to `OPERATION_NOT_PERMITTED`. For details and example IAM policies, see [Using IAM to Manage Access to Amazon SWF Workflows](https://docs.aws.amazon.com/amazonswf/latest/developerguide/swf-dev-iam.html) in the Amazon SWF Developer Guide.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `timerId` | string | yes | length 1..256 | The unique ID of the timer.<br>The specified string must not contain a `:` (colon), `/` (slash), `\|` (vertical bar), or any control characters (`\u0000-\u001f` \| `\u007f-\u009f`). Also, it must not be the literal string `arn`. |
| `control` | string | no | length 0..32768 | The data attached to the event that can be used by the decider in subsequent workflow tasks. |
| `startToFireTimeout` | string | yes | length 1..8 | The duration to wait before firing the timer.<br>The duration is specified in seconds, an integer greater than or equal to `0`. |

### StartTimerFailedCause

- Kind: enum

| Value | Description |
|---|---|
| `TIMER_ID_ALREADY_IN_USE` |  |
| `OPEN_TIMERS_LIMIT_EXCEEDED` |  |
| `TIMER_CREATION_RATE_EXCEEDED` |  |
| `OPERATION_NOT_PERMITTED` |  |

### StartTimerFailedEventAttributes

- Kind: structure
- Provides the details of the `StartTimerFailed` event.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `timerId` | string | yes | length 1..256 | The timerId provided in the `StartTimer` decision that failed. |
| `cause` | [StartTimerFailedCause](shapes-1.md#starttimerfailedcause) | yes |  | The cause of the failure. This information is generated by the system and can be useful for diagnostic purposes.<br>Note:<br>If `cause` is set to `OPERATION_NOT_PERMITTED`, the decision failed because it lacked sufficient permissions. For details and example IAM policies, see [Using IAM to Manage Access to Amazon SWF Workflows](https://docs.aws.amazon.com/amazonswf/latest/developerguide/swf-dev-iam.html) in the Amazon SWF Developer Guide. |
| `decisionTaskCompletedEventId` | long | yes | model default `0` | The ID of the `DecisionTaskCompleted` event corresponding to the decision task that resulted in the `StartTimer` decision for this activity task. This information can be useful for diagnosing problems by tracing back the chain of events leading up to this event. |

### TagFilter

- Kind: structure
- Used to filter the workflow executions in visibility APIs based on a tag.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `tag` | string | yes | length 0..256 | Specifies the tag that must be associated with the execution for it to meet the filter criteria.<br>Tags may only contain unicode letters, digits, whitespace, or these symbols: `_ . : / = + - @`. |

### TaskList

- Kind: structure
- Represents a task list.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `name` | string | yes | length 1..256 | The name of the task list. |

### TimerCanceledEventAttributes

- Kind: structure
- Provides the details of the `TimerCanceled` event.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `timerId` | string | yes | length 1..256 | The unique ID of the timer that was canceled. |
| `startedEventId` | long | yes | model default `0` | The ID of the `TimerStarted` event that was recorded when this timer was started. This information can be useful for diagnosing problems by tracing back the chain of events leading up to this event. |
| `decisionTaskCompletedEventId` | long | yes | model default `0` | The ID of the `DecisionTaskCompleted` event corresponding to the decision task that resulted in the `CancelTimer` decision to cancel this timer. This information can be useful for diagnosing problems by tracing back the chain of events leading up to this event. |

### TimerFiredEventAttributes

- Kind: structure
- Provides the details of the `TimerFired` event.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `timerId` | string | yes | length 1..256 | The unique ID of the timer that fired. |
| `startedEventId` | long | yes | model default `0` | The ID of the `TimerStarted` event that was recorded when this timer was started. This information can be useful for diagnosing problems by tracing back the chain of events leading up to this event. |

### TimerStartedEventAttributes

- Kind: structure
- Provides the details of the `TimerStarted` event.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `timerId` | string | yes | length 1..256 | The unique ID of the timer that was started. |
| `control` | string | no | length 0..32768 | Data attached to the event that can be used by the decider in subsequent workflow tasks. |
| `startToFireTimeout` | string | yes | length 1..8 | The duration of time after which the timer fires.<br>The duration is specified in seconds, an integer greater than or equal to `0`. |
| `decisionTaskCompletedEventId` | long | yes | model default `0` | The ID of the `DecisionTaskCompleted` event corresponding to the decision task that resulted in the `StartTimer` decision for this activity task. This information can be useful for diagnosing problems by tracing back the chain of events leading up to this event. |

### TooManyTagsFault

- Kind: structure (error, client, HTTP 400)
- You've exceeded the number of tags allowed for a domain.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `message` | string | no |  |  |

### TypeAlreadyExistsFault

- Kind: structure (error, client)
- Returned if the type already exists in the specified domain. You may get this fault if you are registering a type that is either already registered or deprecated, or if you undeprecate a type that is currently registered.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `message` | string | no |  | A description that may help with diagnosing the cause of the fault. |

### TypeDeprecatedFault

- Kind: structure (error, client)
- Returned when the specified activity or workflow type was already deprecated.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `message` | string | no |  | A description that may help with diagnosing the cause of the fault. |

### TypeNotDeprecatedFault

- Kind: structure (error, client)
- Returned when the resource type has not been deprecated.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `message` | string | no |  |  |

### UnknownResourceFault

- Kind: structure (error, client)
- Returned when the named resource cannot be found with in the scope of this operation (region or domain). This could happen if the named resource was never created or is no longer available for this operation.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `message` | string | no |  | A description that may help with diagnosing the cause of the fault. |

### WorkflowExecution

- Kind: structure
- Represents a workflow execution.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `workflowId` | string | yes | length 1..256 | The user defined identifier associated with the workflow execution. |
| `runId` | string | yes | length 1..64 | A system-generated unique identifier for the workflow execution. |

### WorkflowExecutionAlreadyStartedFault

- Kind: structure (error, client)
- Returned by StartWorkflowExecution when an open execution with the same workflowId is already running in the specified domain.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `message` | string | no |  | A description that may help with diagnosing the cause of the fault. |

### WorkflowExecutionCancelRequestedCause

- Kind: enum

| Value | Description |
|---|---|
| `CHILD_POLICY_APPLIED` |  |

### WorkflowExecutionCancelRequestedEventAttributes

- Kind: structure
- Provides the details of the `WorkflowExecutionCancelRequested` event.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `externalWorkflowExecution` | [WorkflowExecution](shapes-1.md#workflowexecution) | no |  | The external workflow execution for which the cancellation was requested. |
| `externalInitiatedEventId` | long | no | model default `0` | The ID of the `RequestCancelExternalWorkflowExecutionInitiated` event corresponding to the `RequestCancelExternalWorkflowExecution` decision to cancel this workflow execution.The source event with this ID can be found in the history of the source workflow execution. This information can be useful for diagnosing problems by tracing back the chain of events leading up to this event. |
| `cause` | [WorkflowExecutionCancelRequestedCause](shapes-1.md#workflowexecutioncancelrequestedcause) | no |  | If set, indicates that the request to cancel the workflow execution was automatically generated, and specifies the cause. This happens if the parent workflow execution times out or is terminated, and the child policy is set to cancel child executions. |

### WorkflowExecutionCanceledEventAttributes

- Kind: structure
- Provides the details of the `WorkflowExecutionCanceled` event.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `details` | string | no | length 0..32768 | The details of the cancellation. |
| `decisionTaskCompletedEventId` | long | yes | model default `0` | The ID of the `DecisionTaskCompleted` event corresponding to the decision task that resulted in the `CancelWorkflowExecution` decision for this cancellation request. This information can be useful for diagnosing problems by tracing back the chain of events leading up to this event. |

### WorkflowExecutionCompletedEventAttributes

- Kind: structure
- Provides the details of the `WorkflowExecutionCompleted` event.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `result` | string | no | length 0..32768 | The result produced by the workflow execution upon successful completion. |
| `decisionTaskCompletedEventId` | long | yes | model default `0` | The ID of the `DecisionTaskCompleted` event corresponding to the decision task that resulted in the `CompleteWorkflowExecution` decision to complete this execution. This information can be useful for diagnosing problems by tracing back the chain of events leading up to this event. |

### WorkflowExecutionConfiguration

- Kind: structure
- The configuration settings for a workflow execution including timeout values, tasklist etc. These configuration settings are determined from the defaults specified when registering the workflow type and those specified when starting the workflow execution.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `taskStartToCloseTimeout` | string | yes | length 1..8 | The maximum duration allowed for decision tasks for this workflow execution.<br>The duration is specified in seconds, an integer greater than or equal to `0`. You can use `NONE` to specify unlimited duration. |
| `executionStartToCloseTimeout` | string | yes | length 1..8 | The total duration for this workflow execution.<br>The duration is specified in seconds, an integer greater than or equal to `0`. You can use `NONE` to specify unlimited duration. |
| `taskList` | [TaskList](shapes-1.md#tasklist) | yes |  | The task list used for the decision tasks generated for this workflow execution. |
| `taskPriority` | string | no |  | The priority assigned to decision tasks for this workflow execution. Valid values are integers that range from Java's `Integer.MIN_VALUE` (-2147483648) to `Integer.MAX_VALUE` (2147483647). Higher numbers indicate higher priority.<br>For more information about setting task priority, see [Setting Task Priority](https://docs.aws.amazon.com/amazonswf/latest/developerguide/programming-priority.html) in the Amazon SWF Developer Guide. |
| `childPolicy` | [ChildPolicy](shapes-1.md#childpolicy) | yes |  | The policy to use for the child workflow executions if this workflow execution is terminated, by calling the TerminateWorkflowExecution action explicitly or due to an expired timeout.<br>The supported child policies are:<br>- `TERMINATE` – The child executions are terminated.<br>- `REQUEST_CANCEL` – A request to cancel is attempted for each child execution by recording a `WorkflowExecutionCancelRequested` event in its history. It is up to the decider to take appropriate actions when it receives an execution history with this event.<br>- `ABANDON` – No action is taken. The child executions continue to run. |
| `lambdaRole` | string | no | length 1..1600 | The IAM role attached to the child workflow execution. |

### WorkflowExecutionContinuedAsNewEventAttributes

- Kind: structure
- Provides the details of the `WorkflowExecutionContinuedAsNew` event.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `input` | string | no | length 0..32768 | The input provided to the new workflow execution. |
| `decisionTaskCompletedEventId` | long | yes | model default `0` | The ID of the `DecisionTaskCompleted` event corresponding to the decision task that resulted in the `ContinueAsNewWorkflowExecution` decision that started this execution. This information can be useful for diagnosing problems by tracing back the chain of events leading up to this event. |
| `newExecutionRunId` | string | yes | length 1..64 | The `runId` of the new workflow execution. |
| `executionStartToCloseTimeout` | string | no | length 0..8 | The total duration allowed for the new workflow execution.<br>The duration is specified in seconds, an integer greater than or equal to `0`. You can use `NONE` to specify unlimited duration. |
| `taskList` | [TaskList](shapes-1.md#tasklist) | yes |  | The task list to use for the decisions of the new (continued) workflow execution. |
| `taskPriority` | string | no |  | The priority of the task to use for the decisions of the new (continued) workflow execution. |
| `taskStartToCloseTimeout` | string | no | length 0..8 | The maximum duration of decision tasks for the new workflow execution.<br>The duration is specified in seconds, an integer greater than or equal to `0`. You can use `NONE` to specify unlimited duration. |
| `childPolicy` | [ChildPolicy](shapes-1.md#childpolicy) | yes |  | The policy to use for the child workflow executions of the new execution if it is terminated by calling the TerminateWorkflowExecution action explicitly or due to an expired timeout.<br>The supported child policies are:<br>- `TERMINATE` – The child executions are terminated.<br>- `REQUEST_CANCEL` – A request to cancel is attempted for each child execution by recording a `WorkflowExecutionCancelRequested` event in its history. It is up to the decider to take appropriate actions when it receives an execution history with this event.<br>- `ABANDON` – No action is taken. The child executions continue to run. |
| `tagList` | list<string> | no | length 0..5 | The list of tags associated with the new workflow execution. |
| `workflowType` | [WorkflowType](shapes-1.md#workflowtype) | yes |  | The workflow type of this execution. |
| `lambdaRole` | string | no | length 1..1600 | The IAM role to attach to the new (continued) workflow execution. |

### WorkflowExecutionFailedEventAttributes

- Kind: structure
- Provides the details of the `WorkflowExecutionFailed` event.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `reason` | string | no | length 0..256 | The descriptive reason provided for the failure. |
| `details` | string | no | length 0..32768 | The details of the failure. |
| `decisionTaskCompletedEventId` | long | yes | model default `0` | The ID of the `DecisionTaskCompleted` event corresponding to the decision task that resulted in the `FailWorkflowExecution` decision to fail this execution. This information can be useful for diagnosing problems by tracing back the chain of events leading up to this event. |

### WorkflowExecutionFilter

- Kind: structure
- Used to filter the workflow executions in visibility APIs by their `workflowId`.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `workflowId` | string | yes | length 1..256 | The workflowId to pass of match the criteria of this filter. |

### WorkflowExecutionInfo

- Kind: structure
- Contains information about a workflow execution.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `execution` | [WorkflowExecution](shapes-1.md#workflowexecution) | yes |  | The workflow execution this information is about. |
| `workflowType` | [WorkflowType](shapes-1.md#workflowtype) | yes |  | The type of the workflow execution. |
| `startTimestamp` | timestamp | yes |  | The time when the execution was started. |
| `closeTimestamp` | timestamp | no |  | The time when the workflow execution was closed. Set only if the execution status is CLOSED. |
| `executionStatus` | [ExecutionStatus](shapes-1.md#executionstatus) | yes |  | The current status of the execution. |
| `closeStatus` | [CloseStatus](shapes-1.md#closestatus) | no |  | If the execution status is closed then this specifies how the execution was closed:<br>- `COMPLETED` – the execution was successfully completed.<br>- `CANCELED` – the execution was canceled.Cancellation allows the implementation to gracefully clean up before the execution is closed.<br>- `TERMINATED` – the execution was force terminated.<br>- `FAILED` – the execution failed to complete.<br>- `TIMED_OUT` – the execution did not complete in the alloted time and was automatically timed out.<br>- `CONTINUED_AS_NEW` – the execution is logically continued. This means the current execution was completed and a new execution was started to carry on the workflow. |
| `parent` | [WorkflowExecution](shapes-1.md#workflowexecution) | no |  | If this workflow execution is a child of another execution then contains the workflow execution that started this execution. |
| `tagList` | list<string> | no | length 0..5 | The list of tags associated with the workflow execution. Tags can be used to identify and list workflow executions of interest through the visibility APIs. A workflow execution can have a maximum of 5 tags. |
| `cancelRequested` | boolean | no | model default `false` | Set to true if a cancellation is requested for this workflow execution. |

### WorkflowExecutionOpenCounts

- Kind: structure
- Contains the counts of open tasks, child workflow executions and timers for a workflow execution.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `openActivityTasks` | integer | yes | range 0..; model default `0` | The count of activity tasks whose status is `OPEN`. |
| `openDecisionTasks` | integer | yes | range 0..1; model default `0` | The count of decision tasks whose status is OPEN. A workflow execution can have at most one open decision task. |
| `openTimers` | integer | yes | range 0..; model default `0` | The count of timers started by this workflow execution that have not fired yet. |
| `openChildWorkflowExecutions` | integer | yes | range 0..; model default `0` | The count of child workflow executions whose status is `OPEN`. |
| `openLambdaFunctions` | integer | no | range 0..; model default `0` | The count of Lambda tasks whose status is `OPEN`. |

### WorkflowExecutionSignaledEventAttributes

- Kind: structure
- Provides the details of the `WorkflowExecutionSignaled` event.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `signalName` | string | yes | length 1..256 | The name of the signal received. The decider can use the signal name and inputs to determine how to the process the signal. |
| `input` | string | no | length 0..32768 | The inputs provided with the signal. The decider can use the signal name and inputs to determine how to process the signal. |
| `externalWorkflowExecution` | [WorkflowExecution](shapes-1.md#workflowexecution) | no |  | The workflow execution that sent the signal. This is set only of the signal was sent by another workflow execution. |
| `externalInitiatedEventId` | long | no | model default `0` | The ID of the `SignalExternalWorkflowExecutionInitiated` event corresponding to the `SignalExternalWorkflow` decision to signal this workflow execution.The source event with this ID can be found in the history of the source workflow execution. This information can be useful for diagnosing problems by tracing back the chain of events leading up to this event. This field is set only if the signal was initiated by another workflow execution. |

### WorkflowExecutionStartedEventAttributes

- Kind: structure
- Provides details of `WorkflowExecutionStarted` event.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `input` | string | no | length 0..32768 | The input provided to the workflow execution. |
| `executionStartToCloseTimeout` | string | no | length 0..8 | The maximum duration for this workflow execution.<br>The duration is specified in seconds, an integer greater than or equal to `0`. You can use `NONE` to specify unlimited duration. |
| `taskStartToCloseTimeout` | string | no | length 0..8 | The maximum duration of decision tasks for this workflow type.<br>The duration is specified in seconds, an integer greater than or equal to `0`. You can use `NONE` to specify unlimited duration. |
| `childPolicy` | [ChildPolicy](shapes-1.md#childpolicy) | yes |  | The policy to use for the child workflow executions if this workflow execution is terminated, by calling the TerminateWorkflowExecution action explicitly or due to an expired timeout.<br>The supported child policies are:<br>- `TERMINATE` – The child executions are terminated.<br>- `REQUEST_CANCEL` – A request to cancel is attempted for each child execution by recording a `WorkflowExecutionCancelRequested` event in its history. It is up to the decider to take appropriate actions when it receives an execution history with this event.<br>- `ABANDON` – No action is taken. The child executions continue to run. |
| `taskList` | [TaskList](shapes-1.md#tasklist) | yes |  | The name of the task list for scheduling the decision tasks for this workflow execution. |
| `taskPriority` | string | no |  | The priority of the decision tasks in the workflow execution. |
| `workflowType` | [WorkflowType](shapes-1.md#workflowtype) | yes |  | The workflow type of this execution. |
| `tagList` | list<string> | no | length 0..5 | The list of tags associated with this workflow execution. An execution can have up to 5 tags. |
| `continuedExecutionRunId` | string | no | length 0..64 | If this workflow execution was started due to a `ContinueAsNewWorkflowExecution` decision, then it contains the `runId` of the previous workflow execution that was closed and continued as this execution. |
| `parentWorkflowExecution` | [WorkflowExecution](shapes-1.md#workflowexecution) | no |  | The source workflow execution that started this workflow execution. The member isn't set if the workflow execution was not started by a workflow. |
| `parentInitiatedEventId` | long | no | model default `0` | The ID of the `StartChildWorkflowExecutionInitiated` event corresponding to the `StartChildWorkflowExecution` Decision to start this workflow execution. The source event with this ID can be found in the history of the source workflow execution. This information can be useful for diagnosing problems by tracing back the chain of events leading up to this event. |
| `lambdaRole` | string | no | length 1..1600 | The IAM role attached to the workflow execution. |

### WorkflowExecutionTerminatedCause

- Kind: enum

| Value | Description |
|---|---|
| `CHILD_POLICY_APPLIED` |  |
| `EVENT_LIMIT_EXCEEDED` |  |
| `OPERATOR_INITIATED` |  |

### WorkflowExecutionTerminatedEventAttributes

- Kind: structure
- Provides the details of the `WorkflowExecutionTerminated` event.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `reason` | string | no | length 0..256 | The reason provided for the termination. |
| `details` | string | no | length 0..32768 | The details provided for the termination. |
| `childPolicy` | [ChildPolicy](shapes-1.md#childpolicy) | yes |  | The policy used for the child workflow executions of this workflow execution.<br>The supported child policies are:<br>- `TERMINATE` – The child executions are terminated.<br>- `REQUEST_CANCEL` – A request to cancel is attempted for each child execution by recording a `WorkflowExecutionCancelRequested` event in its history. It is up to the decider to take appropriate actions when it receives an execution history with this event.<br>- `ABANDON` – No action is taken. The child executions continue to run. |
| `cause` | [WorkflowExecutionTerminatedCause](shapes-1.md#workflowexecutionterminatedcause) | no |  | If set, indicates that the workflow execution was automatically terminated, and specifies the cause. This happens if the parent workflow execution times out or is terminated and the child policy is set to terminate child executions. |

### WorkflowExecutionTimedOutEventAttributes

- Kind: structure
- Provides the details of the `WorkflowExecutionTimedOut` event.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `timeoutType` | [WorkflowExecutionTimeoutType](shapes-1.md#workflowexecutiontimeouttype) | yes |  | The type of timeout that caused this event. |
| `childPolicy` | [ChildPolicy](shapes-1.md#childpolicy) | yes |  | The policy used for the child workflow executions of this workflow execution.<br>The supported child policies are:<br>- `TERMINATE` – The child executions are terminated.<br>- `REQUEST_CANCEL` – A request to cancel is attempted for each child execution by recording a `WorkflowExecutionCancelRequested` event in its history. It is up to the decider to take appropriate actions when it receives an execution history with this event.<br>- `ABANDON` – No action is taken. The child executions continue to run. |

### WorkflowExecutionTimeoutType

- Kind: enum

| Value | Description |
|---|---|
| `START_TO_CLOSE` |  |

### WorkflowType

- Kind: structure
- Represents a workflow type.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `name` | string | yes | length 1..256 | The name of the workflow type.<br>Note:<br>The combination of workflow type name and version must be unique with in a domain. |
| `version` | string | yes | length 1..64 | The version of the workflow type.<br>Note:<br>The combination of workflow type name and version must be unique with in a domain. |

## Notes

- Source: https://github.com/aws/api-models-aws/blob/5f67801665323ce243c208079783ed895324e99a/models/swf/service/2012-01-25/swf-2012-01-25.json (api-models-aws commit `5f67801665323ce243c208079783ed895324e99a`, 2026-11-30).
- Mentions deprecation: the model description of the data type `Decision` says "ScheduleActivityTaskFailed – A ScheduleActivityTask decision failed. This could happen if the activity type specified in the decision isn't registered, is in a deprecated state, or the decision isn't properly configured." and "StartChildWorkflowExecutionFailed – A StartChildWorkflowExecution decision failed. This could happen if the workflow type specified isn't registered, is deprecated, or the decision isn't properly configured." (no `smithy.api#deprecated` trait; the text may refer to another item or to a status value, so read it for what is deprecated).
- Mentions deprecation: the model description of the data type `DomainAlreadyExistsFault` says "Returned if the domain already exists. You may get this fault if you are registering a domain that is either already registered or deprecated, or if you undeprecate a domain that is currently registered." (no `smithy.api#deprecated` trait; the text may refer to another item or to a status value, so read it for what is deprecated).
- Mentions deprecation: members of the data type `DomainInfo`: the model description of `status` says "DEPRECATED – The domain was deprecated using DeprecateDomain, but is still in use. You should not create new workflow executions in this domain." (no `smithy.api#deprecated` trait on these members; each text may refer to another item or to a status value, so read it for what is deprecated).
- Mentions deprecation: the model description of the data type `TypeAlreadyExistsFault` says "Returned if the type already exists in the specified domain. You may get this fault if you are registering a type that is either already registered or deprecated, or if you undeprecate a type that is currently registered." (no `smithy.api#deprecated` trait; the text may refer to another item or to a status value, so read it for what is deprecated).

## Related

- [README](README.md)
