---
source: https://github.com/aws/api-models-aws/blob/5f67801665323ce243c208079783ed895324e99a/models/sfn/service/2016-11-23/sfn-2016-11-23.json
---

# AWS Step Functions data types (sfn)

## Signature / Usage

Structures, unions, enums and errors referenced by the operations of `sfn`.

Snippet taken from https://github.com/aws/api-models-aws/blob/5f67801665323ce243c208079783ed895324e99a/models/sfn/service/2016-11-23/sfn-2016-11-23.json#L1134-L1145 (shape `ActivityAlreadyExists`, lines 1134-1145 of the model file, verbatim):

```json
    "com.amazonaws.sfn#ActivityAlreadyExists": {
      "type": "structure",
      "members": {
        "message": {
          "target": "com.amazonaws.sfn#ErrorMessage"
        }
      },
      "traits": {
        "smithy.api#documentation": "<p>Activity already exists. <code>EncryptionConfiguration</code> may not be updated.</p>",
        "smithy.api#error": "client"
      }
    },
```

## Options / Props

### ActivityAlreadyExists

- Kind: structure (error, client)
- Activity already exists. `EncryptionConfiguration` may not be updated.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `message` | string | no |  |  |

### ActivityDoesNotExist

- Kind: structure (error, client)
- The specified activity does not exist.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `message` | string | no |  |  |

### ActivityFailedEventDetails

- Kind: structure
- Contains details about an activity that failed during an execution.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `error` | string | no | length 0..256; sensitive | The error code of the failure. |
| `cause` | string | no | length 0..32768; sensitive | A more detailed explanation of the cause of the failure. |

### ActivityLimitExceeded

- Kind: structure (error, client)
- The maximum number of activities has been reached. Existing activities must be deleted before a new activity can be created.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `message` | string | no |  |  |

### ActivityListItem

- Kind: structure
- Contains details about an activity.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `activityArn` | string | yes | length 1..256 | The Amazon Resource Name (ARN) that identifies the activity. |
| `name` | string | yes | length 1..80 | The name of the activity.<br>A name must not contain:<br>- white space<br>- brackets `< > { } [ ]`<br>- wildcard characters `? *`<br>- special characters `` " # % \ ^ \| ~ ` $ & , ; : / ``<br>- control characters (`U+0000-001F`, `U+007F-009F`, `U+FFFE-FFFF`)<br>- surrogates (`U+D800-DFFF`)<br>- invalid characters (`U+10FFFF`)<br>To enable logging with CloudWatch Logs, the name should only contain 0-9, A-Z, a-z, - and \_. |
| `creationDate` | timestamp | yes |  | The date the activity is created. |

### ActivityScheduleFailedEventDetails

- Kind: structure
- Contains details about an activity schedule failure that occurred during an execution.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `error` | string | no | length 0..256; sensitive | The error code of the failure. |
| `cause` | string | no | length 0..32768; sensitive | A more detailed explanation of the cause of the failure. |

### ActivityScheduledEventDetails

- Kind: structure
- Contains details about an activity scheduled during an execution.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `resource` | string | yes | length 1..256 | The Amazon Resource Name (ARN) of the scheduled activity. |
| `input` | string | no | length 0..262144; sensitive | The JSON data input to the activity task. Length constraints apply to the payload size, and are expressed as bytes in UTF-8 encoding. |
| `inputDetails` | [HistoryEventExecutionDataDetails](shapes-1.md#historyeventexecutiondatadetails) | no |  | Contains details about the input for an execution history event. |
| `timeoutInSeconds` | long | no |  | The maximum allowed duration of the activity task. |
| `heartbeatInSeconds` | long | no |  | The maximum allowed duration between two heartbeats for the activity task. |

### ActivityStartedEventDetails

- Kind: structure
- Contains details about the start of an activity during an execution.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `workerName` | string | no | length 0..256 | The name of the worker that the task is assigned to. These names are provided by the workers when calling GetActivityTask. |

### ActivitySucceededEventDetails

- Kind: structure
- Contains details about an activity that successfully terminated during an execution.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `output` | string | no | length 0..262144; sensitive | The JSON data output by the activity task. Length constraints apply to the payload size, and are expressed as bytes in UTF-8 encoding. |
| `outputDetails` | [HistoryEventExecutionDataDetails](shapes-1.md#historyeventexecutiondatadetails) | no |  | Contains details about the output of an execution history event. |

### ActivityTimedOutEventDetails

- Kind: structure
- Contains details about an activity timeout that occurred during an execution.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `error` | string | no | length 0..256; sensitive | The error code of the failure. |
| `cause` | string | no | length 0..32768; sensitive | A more detailed explanation of the cause of the timeout. |

### ActivityWorkerLimitExceeded

- Kind: structure (error, client)
- The maximum number of workers concurrently polling for activity tasks has been reached.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `message` | string | no |  |  |

### AssignedVariablesDetails

- Kind: structure
- Provides details about assigned variables in an execution history event.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `truncated` | boolean | no | model default `false` | Indicates whether assigned variables were truncated in the response. Always `false` for API calls. In CloudWatch logs, the value will be true if the data is truncated due to size limits. |

### BillingDetails

- Kind: structure
- An object that describes workflow billing details.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `billedMemoryUsedInMB` | long | no | range 0..; model default `0` | Billed memory consumption of your workflow, in MB. |
| `billedDurationInMilliseconds` | long | no | range 0..; model default `0` | Billed duration of your workflow, in milliseconds. |

### CloudWatchEventsExecutionDataDetails

- Kind: structure
- Provides details about execution input or output.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `included` | boolean | no | model default `false` | Indicates whether input or output was included in the response. Always `true` for API calls. |

### CloudWatchLogsLogGroup

- Kind: structure
- 

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `logGroupArn` | string | no | length 1..256 | The ARN of the the CloudWatch log group to which you want your logs emitted to. The ARN must end with `:*` |

### ConflictException

- Kind: structure (error, client, HTTP 409)
- Updating or deleting a resource can cause an inconsistent state. This error occurs when there're concurrent requests for DeleteStateMachineVersion, PublishStateMachineVersion, or UpdateStateMachine with the `publish` parameter set to `true`.<br>HTTP Status Code: 409

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `message` | string | no |  |  |

### EncryptionConfiguration

- Kind: structure
- Settings to configure server-side encryption.<br>For additional control over security, you can encrypt your data using a customer-managed key for Step Functions state machines and activities. You can configure a symmetric KMS key and data key reuse period when creating or updating a State Machine, and when creating an Activity. The execution history and state machine definition will be encrypted with the key applied to the State Machine. Activity inputs will be encrypted with the key applied to the Activity.<br>Note:<br>Step Functions automatically enables encryption at rest using Amazon Web Services owned keys at no charge. However, KMS charges apply when using a customer managed key. For more information about pricing, see [Key Management Service pricing](https://aws.amazon.com/kms/pricing/).<br>For more information on KMS, see [What is Key Management Service?](https://docs.aws.amazon.com/kms/latest/developerguide/overview.html)

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `kmsKeyId` | string | no | length 1..2048 | An alias, alias ARN, key ID, or key ARN of a symmetric encryption KMS key to encrypt data. To specify a KMS key in a different Amazon Web Services account, you must use the key ARN or alias ARN. |
| `kmsDataKeyReusePeriodSeconds` | integer | no | range 60..900 | Maximum duration that Step Functions will reuse data keys. When the period expires, Step Functions will call `GenerateDataKey`. Only applies to customer managed keys. |
| `type` | [EncryptionType](shapes-1.md#encryptiontype) | yes |  | Encryption type |

### EncryptionType

- Kind: enum

| Value | Description |
|---|---|
| `AWS_OWNED_KEY` |  |
| `CUSTOMER_MANAGED_KMS_KEY` |  |

### EvaluationFailedEventDetails

- Kind: structure
- Contains details about an evaluation failure that occurred while processing a state, for example, when a JSONata expression throws an error. This event will only be present in state machines that have QueryLanguage set to JSONata, or individual states set to JSONata.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `error` | string | no | length 0..256; sensitive | The error code of the failure. |
| `cause` | string | no | length 0..32768; sensitive | A more detailed explanation of the cause of the failure. |
| `location` | string | no | length 0..256; sensitive | The location of the field in the state in which the evaluation error occurred. |
| `state` | string | yes | length 1..80 | The name of the state in which the evaluation error occurred. |

### ExecutionAbortedEventDetails

- Kind: structure
- Contains details about an abort of an execution.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `error` | string | no | length 0..256; sensitive | The error code of the failure. |
| `cause` | string | no | length 0..32768; sensitive | A more detailed explanation of the cause of the failure. |

### ExecutionAlreadyExists

- Kind: structure (error, client)
- The execution has the same `name` as another execution (but a different `input`).<br>Note:<br>Executions with the same `name` and `input` are considered idempotent.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `message` | string | no |  |  |

### ExecutionDoesNotExist

- Kind: structure (error, client)
- The specified execution does not exist.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `message` | string | no |  |  |

### ExecutionFailedEventDetails

- Kind: structure
- Contains details about an execution failure event.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `error` | string | no | length 0..256; sensitive | The error code of the failure. |
| `cause` | string | no | length 0..32768; sensitive | A more detailed explanation of the cause of the failure. |

### ExecutionLimitExceeded

- Kind: structure (error, client)
- The maximum number of running executions has been reached. Running executions must end or be stopped before a new execution can be started.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `message` | string | no |  |  |

### ExecutionListItem

- Kind: structure
- Contains details about an execution.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `executionArn` | string | yes | length 1..256 | The Amazon Resource Name (ARN) that identifies the execution. |
| `stateMachineArn` | string | yes | length 1..256 | The Amazon Resource Name (ARN) of the state machine that ran the execution. |
| `name` | string | yes | length 1..80 | The name of the execution.<br>A name must not contain:<br>- white space<br>- brackets `< > { } [ ]`<br>- wildcard characters `? *`<br>- special characters `` " # % \ ^ \| ~ ` $ & , ; : / ``<br>- control characters (`U+0000-001F`, `U+007F-009F`, `U+FFFE-FFFF`)<br>- surrogates (`U+D800-DFFF`)<br>- invalid characters (`U+10FFFF`)<br>To enable logging with CloudWatch Logs, the name should only contain 0-9, A-Z, a-z, - and \_. |
| `status` | [ExecutionStatus](shapes-1.md#executionstatus) | yes |  | The current status of the execution. |
| `startDate` | timestamp | yes |  | The date the execution started. |
| `stopDate` | timestamp | no |  | If the execution already ended, the date the execution stopped. |
| `mapRunArn` | string | no | length 1..2000 | The Amazon Resource Name (ARN) of a Map Run. This field is returned only if `mapRunArn` was specified in the `ListExecutions` API action. If `stateMachineArn` was specified in `ListExecutions`, the `mapRunArn` isn't returned. |
| `itemCount` | integer | no | range 0.. | The total number of items processed in a child workflow execution. This field is returned only if `mapRunArn` was specified in the `ListExecutions` API action. If `stateMachineArn` was specified in `ListExecutions`, the `itemCount` field isn't returned. |
| `stateMachineVersionArn` | string | no | length 1..256 | The Amazon Resource Name (ARN) of the state machine version associated with the execution.<br>If the state machine execution was started with an unqualified ARN, it returns null.<br>If the execution was started using a `stateMachineAliasArn`, both the `stateMachineAliasArn` and `stateMachineVersionArn` parameters contain the respective values. |
| `stateMachineAliasArn` | string | no | length 1..256 | The Amazon Resource Name (ARN) of the state machine alias used to start an execution.<br>If the state machine execution was started with an unqualified ARN or a version ARN, it returns null. |
| `redriveCount` | integer | no |  | The number of times you've redriven an execution. If you have not yet redriven an execution, the `redriveCount` is 0. This count is only updated when you successfully redrive an execution. |
| `redriveDate` | timestamp | no |  | The date the execution was last redriven. |

### ExecutionNotRedrivable

- Kind: structure (error, client)
- The execution Amazon Resource Name (ARN) that you specified for `executionArn` cannot be redriven.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `message` | string | no |  |  |

### ExecutionRedriveFilter

- Kind: enum

| Value | Description |
|---|---|
| `REDRIVEN` |  |
| `NOT_REDRIVEN` |  |

### ExecutionRedriveStatus

- Kind: enum

| Value | Description |
|---|---|
| `REDRIVABLE` |  |
| `NOT_REDRIVABLE` |  |
| `REDRIVABLE_BY_MAP_RUN` |  |

### ExecutionRedrivenEventDetails

- Kind: structure
- Contains details about a redriven execution.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `redriveCount` | integer | no |  | The number of times you've redriven an execution. If you have not yet redriven an execution, the `redriveCount` is 0. This count is not updated for redrives that failed to start or are pending to be redriven. |

### ExecutionStartedEventDetails

- Kind: structure
- Contains details about the start of the execution.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `input` | string | no | length 0..262144; sensitive | The JSON data input to the execution. Length constraints apply to the payload size, and are expressed as bytes in UTF-8 encoding. |
| `inputDetails` | [HistoryEventExecutionDataDetails](shapes-1.md#historyeventexecutiondatadetails) | no |  | Contains details about the input for an execution history event. |
| `roleArn` | string | no | length 1..256 | The Amazon Resource Name (ARN) of the IAM role used for executing Lambda tasks. |
| `stateMachineAliasArn` | string | no | length 1..256 | The Amazon Resource Name (ARN) that identifies a state machine alias used for starting the state machine execution. |
| `stateMachineVersionArn` | string | no | length 1..256 | The Amazon Resource Name (ARN) that identifies a state machine version used for starting the state machine execution. |

### ExecutionStatus

- Kind: enum

| Value | Description |
|---|---|
| `RUNNING` |  |
| `SUCCEEDED` |  |
| `FAILED` |  |
| `TIMED_OUT` |  |
| `ABORTED` |  |
| `PENDING_REDRIVE` |  |

### ExecutionSucceededEventDetails

- Kind: structure
- Contains details about the successful termination of the execution.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `output` | string | no | length 0..262144; sensitive | The JSON data output by the execution. Length constraints apply to the payload size, and are expressed as bytes in UTF-8 encoding. |
| `outputDetails` | [HistoryEventExecutionDataDetails](shapes-1.md#historyeventexecutiondatadetails) | no |  | Contains details about the output of an execution history event. |

### ExecutionTimedOutEventDetails

- Kind: structure
- Contains details about the execution timeout that occurred during the execution.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `error` | string | no | length 0..256; sensitive | The error code of the failure. |
| `cause` | string | no | length 0..32768; sensitive | A more detailed explanation of the cause of the timeout. |

### HistoryEvent

- Kind: structure
- Contains details about the events of an execution.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `timestamp` | timestamp | yes |  | The date and time the event occurred, expressed in seconds and fractional milliseconds since the Unix epoch, which is defined as January 1, 1970, at 00:00:00 Coordinated Universal Time (UTC). |
| `type` | [HistoryEventType](shapes-1.md#historyeventtype) | yes |  | The type of the event. |
| `id` | long | yes | model default `0` | The id of the event. Events are numbered sequentially, starting at one. |
| `previousEventId` | long | no | model default `0` | The id of the previous event. |
| `activityFailedEventDetails` | [ActivityFailedEventDetails](shapes-1.md#activityfailedeventdetails) | no |  |  |
| `activityScheduleFailedEventDetails` | [ActivityScheduleFailedEventDetails](shapes-1.md#activityschedulefailedeventdetails) | no |  | Contains details about an activity schedule event that failed during an execution. |
| `activityScheduledEventDetails` | [ActivityScheduledEventDetails](shapes-1.md#activityscheduledeventdetails) | no |  |  |
| `activityStartedEventDetails` | [ActivityStartedEventDetails](shapes-1.md#activitystartedeventdetails) | no |  |  |
| `activitySucceededEventDetails` | [ActivitySucceededEventDetails](shapes-1.md#activitysucceededeventdetails) | no |  |  |
| `activityTimedOutEventDetails` | [ActivityTimedOutEventDetails](shapes-1.md#activitytimedouteventdetails) | no |  |  |
| `taskFailedEventDetails` | [TaskFailedEventDetails](shapes-1.md#taskfailedeventdetails) | no |  | Contains details about the failure of a task. |
| `taskScheduledEventDetails` | [TaskScheduledEventDetails](shapes-1.md#taskscheduledeventdetails) | no |  | Contains details about a task that was scheduled. |
| `taskStartFailedEventDetails` | [TaskStartFailedEventDetails](shapes-1.md#taskstartfailedeventdetails) | no |  | Contains details about a task that failed to start. |
| `taskStartedEventDetails` | [TaskStartedEventDetails](shapes-1.md#taskstartedeventdetails) | no |  | Contains details about a task that was started. |
| `taskSubmitFailedEventDetails` | [TaskSubmitFailedEventDetails](shapes-1.md#tasksubmitfailedeventdetails) | no |  | Contains details about a task that where the submit failed. |
| `taskSubmittedEventDetails` | [TaskSubmittedEventDetails](shapes-1.md#tasksubmittedeventdetails) | no |  | Contains details about a submitted task. |
| `taskSucceededEventDetails` | [TaskSucceededEventDetails](shapes-1.md#tasksucceededeventdetails) | no |  | Contains details about a task that succeeded. |
| `taskTimedOutEventDetails` | [TaskTimedOutEventDetails](shapes-1.md#tasktimedouteventdetails) | no |  | Contains details about a task that timed out. |
| `executionFailedEventDetails` | [ExecutionFailedEventDetails](shapes-1.md#executionfailedeventdetails) | no |  |  |
| `executionStartedEventDetails` | [ExecutionStartedEventDetails](shapes-1.md#executionstartedeventdetails) | no |  |  |
| `executionSucceededEventDetails` | [ExecutionSucceededEventDetails](shapes-1.md#executionsucceededeventdetails) | no |  |  |
| `executionAbortedEventDetails` | [ExecutionAbortedEventDetails](shapes-1.md#executionabortedeventdetails) | no |  |  |
| `executionTimedOutEventDetails` | [ExecutionTimedOutEventDetails](shapes-1.md#executiontimedouteventdetails) | no |  |  |
| `executionRedrivenEventDetails` | [ExecutionRedrivenEventDetails](shapes-1.md#executionredriveneventdetails) | no |  | Contains details about the redrive attempt of an execution. |
| `mapStateStartedEventDetails` | [MapStateStartedEventDetails](shapes-1.md#mapstatestartedeventdetails) | no |  | Contains details about Map state that was started. |
| `mapIterationStartedEventDetails` | [MapIterationEventDetails](shapes-1.md#mapiterationeventdetails) | no |  | Contains details about an iteration of a Map state that was started. |
| `mapIterationSucceededEventDetails` | [MapIterationEventDetails](shapes-1.md#mapiterationeventdetails) | no |  | Contains details about an iteration of a Map state that succeeded. |
| `mapIterationFailedEventDetails` | [MapIterationEventDetails](shapes-1.md#mapiterationeventdetails) | no |  | Contains details about an iteration of a Map state that failed. |
| `mapIterationAbortedEventDetails` | [MapIterationEventDetails](shapes-1.md#mapiterationeventdetails) | no |  | Contains details about an iteration of a Map state that was aborted. |
| `lambdaFunctionFailedEventDetails` | [LambdaFunctionFailedEventDetails](shapes-1.md#lambdafunctionfailedeventdetails) | no |  |  |
| `lambdaFunctionScheduleFailedEventDetails` | [LambdaFunctionScheduleFailedEventDetails](shapes-1.md#lambdafunctionschedulefailedeventdetails) | no |  |  |
| `lambdaFunctionScheduledEventDetails` | [LambdaFunctionScheduledEventDetails](shapes-1.md#lambdafunctionscheduledeventdetails) | no |  |  |
| `lambdaFunctionStartFailedEventDetails` | [LambdaFunctionStartFailedEventDetails](shapes-1.md#lambdafunctionstartfailedeventdetails) | no |  | Contains details about a lambda function that failed to start during an execution. |
| `lambdaFunctionSucceededEventDetails` | [LambdaFunctionSucceededEventDetails](shapes-1.md#lambdafunctionsucceededeventdetails) | no |  | Contains details about a Lambda function that terminated successfully during an execution. |
| `lambdaFunctionTimedOutEventDetails` | [LambdaFunctionTimedOutEventDetails](shapes-1.md#lambdafunctiontimedouteventdetails) | no |  |  |
| `stateEnteredEventDetails` | [StateEnteredEventDetails](shapes-1.md#stateenteredeventdetails) | no |  |  |
| `stateExitedEventDetails` | [StateExitedEventDetails](shapes-1.md#stateexitedeventdetails) | no |  |  |
| `mapRunStartedEventDetails` | [MapRunStartedEventDetails](shapes-1.md#maprunstartedeventdetails) | no |  | Contains details, such as `mapRunArn`, and the start date and time of a Map Run. `mapRunArn` is the Amazon Resource Name (ARN) of the Map Run that was started. |
| `mapRunFailedEventDetails` | [MapRunFailedEventDetails](shapes-1.md#maprunfailedeventdetails) | no |  | Contains error and cause details about a Map Run that failed. |
| `mapRunRedrivenEventDetails` | [MapRunRedrivenEventDetails](shapes-1.md#maprunredriveneventdetails) | no |  | Contains details about the redrive attempt of a Map Run. |
| `evaluationFailedEventDetails` | [EvaluationFailedEventDetails](shapes-1.md#evaluationfailedeventdetails) | no |  | Contains details about an evaluation failure that occurred while processing a state. |

### HistoryEventExecutionDataDetails

- Kind: structure
- Provides details about input or output in an execution history event.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `truncated` | boolean | no | model default `false` | Indicates whether input or output was truncated in the response. Always `false` for API calls. In CloudWatch logs, the value will be true if the data is truncated due to size limits. |

### HistoryEventType

- Kind: enum

| Value | Description |
|---|---|
| `ActivityFailed` |  |
| `ActivityScheduled` |  |
| `ActivityScheduleFailed` |  |
| `ActivityStarted` |  |
| `ActivitySucceeded` |  |
| `ActivityTimedOut` |  |
| `ChoiceStateEntered` |  |
| `ChoiceStateExited` |  |
| `ExecutionAborted` |  |
| `ExecutionFailed` |  |
| `ExecutionStarted` |  |
| `ExecutionSucceeded` |  |
| `ExecutionTimedOut` |  |
| `FailStateEntered` |  |
| `LambdaFunctionFailed` |  |
| `LambdaFunctionScheduled` |  |
| `LambdaFunctionScheduleFailed` |  |
| `LambdaFunctionStarted` |  |
| `LambdaFunctionStartFailed` |  |
| `LambdaFunctionSucceeded` |  |
| `LambdaFunctionTimedOut` |  |
| `MapIterationAborted` |  |
| `MapIterationFailed` |  |
| `MapIterationStarted` |  |
| `MapIterationSucceeded` |  |
| `MapStateAborted` |  |
| `MapStateEntered` |  |
| `MapStateExited` |  |
| `MapStateFailed` |  |
| `MapStateStarted` |  |
| `MapStateSucceeded` |  |
| `ParallelStateAborted` |  |
| `ParallelStateEntered` |  |
| `ParallelStateExited` |  |
| `ParallelStateFailed` |  |
| `ParallelStateStarted` |  |
| `ParallelStateSucceeded` |  |
| `PassStateEntered` |  |
| `PassStateExited` |  |
| `SucceedStateEntered` |  |
| `SucceedStateExited` |  |
| `TaskFailed` |  |
| `TaskScheduled` |  |
| `TaskStarted` |  |
| `TaskStartFailed` |  |
| `TaskStateAborted` |  |
| `TaskStateEntered` |  |
| `TaskStateExited` |  |
| `TaskSubmitFailed` |  |
| `TaskSubmitted` |  |
| `TaskSucceeded` |  |
| `TaskTimedOut` |  |
| `WaitStateAborted` |  |
| `WaitStateEntered` |  |
| `WaitStateExited` |  |
| `MapRunAborted` |  |
| `MapRunFailed` |  |
| `MapRunStarted` |  |
| `MapRunSucceeded` |  |
| `ExecutionRedriven` |  |
| `MapRunRedriven` |  |
| `EvaluationFailed` |  |

### IncludedData

- Kind: enum

| Value | Description |
|---|---|
| `ALL_DATA` |  |
| `METADATA_ONLY` |  |

### InspectionData

- Kind: structure
- Contains additional details about the state's execution, including its input and output data processing flow, and HTTP request and response information.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `input` | string | no | length 0..262144; sensitive | The raw state input. |
| `afterArguments` | string | no | length 0..262144; sensitive | The input after Step Functions applies an Arguments filter. This event will only be present when QueryLanguage for the state machine or individual states is set to JSONata. For more info, see [Transforming data with Step Functions](https://docs.aws.amazon.com/step-functions/latest/dg/data-transform.html). |
| `afterInputPath` | string | no | length 0..262144; sensitive | The input after Step Functions applies the [InputPath](https://docs.aws.amazon.com/step-functions/latest/dg/input-output-inputpath-params.html#input-output-inputpath) filter. Not populated when QueryLanguage is JSONata. |
| `afterParameters` | string | no | length 0..262144; sensitive | The effective input after Step Functions applies the [Parameters](https://docs.aws.amazon.com/step-functions/latest/dg/input-output-inputpath-params.html#input-output-parameters) filter. Not populated when QueryLanguage is JSONata. |
| `result` | string | no | length 0..262144; sensitive | The state's raw result. |
| `afterResultSelector` | string | no | length 0..262144; sensitive | The effective result after Step Functions applies the [ResultSelector](https://docs.aws.amazon.com/step-functions/latest/dg/input-output-inputpath-params.html#input-output-resultselector) filter. Not populated when QueryLanguage is JSONata. |
| `afterResultPath` | string | no | length 0..262144; sensitive | The effective result combined with the raw state input after Step Functions applies the [ResultPath](https://docs.aws.amazon.com/step-functions/latest/dg/input-output-resultpath.html) filter. Not populated when QueryLanguage is JSONata. |
| `request` | [InspectionDataRequest](shapes-1.md#inspectiondatarequest) | no |  | The raw HTTP request that is sent when you test an HTTP Task. |
| `response` | [InspectionDataResponse](shapes-1.md#inspectiondataresponse) | no |  | The raw HTTP response that is returned when you test an HTTP Task. |
| `variables` | string | no | length 0..262144; sensitive | JSON string that contains the set of workflow variables after execution of the state. The set will include variables assigned in the state and variables set up as test state input. |
| `errorDetails` | [InspectionErrorDetails](shapes-1.md#inspectionerrordetails) | no |  | An object containing data about a handled exception in the tested state. |
| `afterItemsPath` | string | no | length 0..262144; sensitive | The effective input after the ItemsPath filter is applied. Not populated when the QueryLanguage is JSONata. |
| `afterItemSelector` | string | no | length 0..262144; sensitive | An array containing the inputs for each Map iteration, transformed by the ItemSelector specified in a Map state. |
| `afterItemBatcher` | string | no | length 0..262144; sensitive | The effective input after the ItemBatcher filter is applied in a Map state. |
| `afterItemsPointer` | string | no | length 0..262144; sensitive | The effective input after the ItemsPointer filter is applied in a Map state. |
| `toleratedFailureCount` | integer | no | range 0..; sensitive | The tolerated failure threshold for a Map state as defined in number of Map state iterations. |
| `toleratedFailurePercentage` | float | no | range 0..100; sensitive | The tolerated failure threshold for a Map state as defined in percentage of Map state iterations. |
| `maxConcurrency` | integer | no | range 0..; sensitive | The max concurrency of the Map state. |

### InspectionDataRequest

- Kind: structure
- Contains additional details about the state's execution, including its input and output data processing flow, and HTTP request information.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `protocol` | string | no |  | The protocol used to make the HTTP request. |
| `method` | string | no |  | The HTTP method used for the HTTP request. |
| `url` | string | no |  | The API endpoint used for the HTTP request. |
| `headers` | string | no |  | The request headers associated with the HTTP request. |
| `body` | string | no |  | The request body for the HTTP request. |

### InspectionDataResponse

- Kind: structure
- Contains additional details about the state's execution, including its input and output data processing flow, and HTTP response information. The `inspectionLevel` request parameter specifies which details are returned.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `protocol` | string | no |  | The protocol used to return the HTTP response. |
| `statusCode` | string | no |  | The HTTP response status code for the HTTP response. |
| `statusMessage` | string | no |  | The message associated with the HTTP status code. |
| `headers` | string | no |  | The response headers associated with the HTTP response. |
| `body` | string | no |  | The HTTP response returned. |

### InspectionErrorDetails

- Kind: structure
- An object containing data about a handled exception in the tested state.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `catchIndex` | integer | no | range 0..; sensitive | The array index of the Catch which handled the exception. |
| `retryIndex` | integer | no | range 0..; sensitive | The array index of the Retry which handled the exception. |
| `retryBackoffIntervalSeconds` | integer | no | range 0..; sensitive | The duration in seconds of the backoff for a retry on a failed state invocation. |

### InspectionLevel

- Kind: enum

| Value | Description |
|---|---|
| `INFO` |  |
| `DEBUG` |  |
| `TRACE` |  |

### InvalidArn

- Kind: structure (error, client)
- The provided Amazon Resource Name (ARN) is not valid.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `message` | string | no |  |  |

### InvalidDefinition

- Kind: structure (error, client)
- The provided Amazon States Language definition is not valid.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `message` | string | no |  |  |

### InvalidEncryptionConfiguration

- Kind: structure (error, client)
- Received when `encryptionConfiguration` is specified but various conditions exist which make the configuration invalid. For example, if `type` is set to `CUSTOMER_MANAGED_KMS_KEY`, but `kmsKeyId` is null, or `kmsDataKeyReusePeriodSeconds` is not between 60 and 900, or the KMS key is not symmetric or inactive.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `message` | string | no |  |  |

### InvalidExecutionInput

- Kind: structure (error, client)
- The provided JSON input data is not valid.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `message` | string | no |  |  |

### InvalidLoggingConfiguration

- Kind: structure (error, client)
- Configuration is not valid.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `message` | string | no |  |  |

### InvalidName

- Kind: structure (error, client)
- The provided name is not valid.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `message` | string | no |  |  |

### InvalidOutput

- Kind: structure (error, client)
- The provided JSON output data is not valid.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `message` | string | no |  |  |

### InvalidToken

- Kind: structure (error, client)
- The provided token is not valid.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `message` | string | no |  |  |

### InvalidTracingConfiguration

- Kind: structure (error, client)
- Your `tracingConfiguration` key does not match, or `enabled` has not been set to `true` or `false`.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `message` | string | no |  |  |

### KmsAccessDeniedException

- Kind: structure (error, client)
- Either your KMS key policy or API caller does not have the required permissions.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `message` | string | no |  |  |

### KmsInvalidStateException

- Kind: structure (error, client)
- The KMS key is not in valid state, for example: Disabled or Deleted.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `kmsKeyState` | [KmsKeyState](shapes-1.md#kmskeystate) | no |  | Current status of the KMS; key. For example: `DISABLED`, `PENDING_DELETION`, `PENDING_IMPORT`, `UNAVAILABLE`, `CREATING`. |
| `message` | string | no |  |  |

### KmsKeyState

- Kind: enum

| Value | Description |
|---|---|
| `DISABLED` |  |
| `PENDING_DELETION` |  |
| `PENDING_IMPORT` |  |
| `UNAVAILABLE` |  |
| `CREATING` |  |

### KmsThrottlingException

- Kind: structure (error, client)
- Received when KMS returns `ThrottlingException` for a KMS call that Step Functions makes on behalf of the caller.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `message` | string | no |  |  |

### LambdaFunctionFailedEventDetails

- Kind: structure
- Contains details about a Lambda function that failed during an execution.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `error` | string | no | length 0..256; sensitive | The error code of the failure. |
| `cause` | string | no | length 0..32768; sensitive | A more detailed explanation of the cause of the failure. |

### LambdaFunctionScheduleFailedEventDetails

- Kind: structure
- Contains details about a failed Lambda function schedule event that occurred during an execution.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `error` | string | no | length 0..256; sensitive | The error code of the failure. |
| `cause` | string | no | length 0..32768; sensitive | A more detailed explanation of the cause of the failure. |

### LambdaFunctionScheduledEventDetails

- Kind: structure
- Contains details about a Lambda function scheduled during an execution.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `resource` | string | yes | length 1..256 | The Amazon Resource Name (ARN) of the scheduled Lambda function. |
| `input` | string | no | length 0..262144; sensitive | The JSON data input to the Lambda function. Length constraints apply to the payload size, and are expressed as bytes in UTF-8 encoding. |
| `inputDetails` | [HistoryEventExecutionDataDetails](shapes-1.md#historyeventexecutiondatadetails) | no |  | Contains details about input for an execution history event. |
| `timeoutInSeconds` | long | no |  | The maximum allowed duration of the Lambda function. |
| `taskCredentials` | [TaskCredentials](shapes-1.md#taskcredentials) | no |  | The credentials that Step Functions uses for the task. |

### LambdaFunctionStartFailedEventDetails

- Kind: structure
- Contains details about a lambda function that failed to start during an execution.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `error` | string | no | length 0..256; sensitive | The error code of the failure. |
| `cause` | string | no | length 0..32768; sensitive | A more detailed explanation of the cause of the failure. |

### LambdaFunctionSucceededEventDetails

- Kind: structure
- Contains details about a Lambda function that successfully terminated during an execution.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `output` | string | no | length 0..262144; sensitive | The JSON data output by the Lambda function. Length constraints apply to the payload size, and are expressed as bytes in UTF-8 encoding. |
| `outputDetails` | [HistoryEventExecutionDataDetails](shapes-1.md#historyeventexecutiondatadetails) | no |  | Contains details about the output of an execution history event. |

### LambdaFunctionTimedOutEventDetails

- Kind: structure
- Contains details about a Lambda function timeout that occurred during an execution.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `error` | string | no | length 0..256; sensitive | The error code of the failure. |
| `cause` | string | no | length 0..32768; sensitive | A more detailed explanation of the cause of the timeout. |

### LogDestination

- Kind: structure
- 

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `cloudWatchLogsLogGroup` | [CloudWatchLogsLogGroup](shapes-1.md#cloudwatchlogsloggroup) | no |  | An object describing a CloudWatch log group. For more information, see [AWS::Logs::LogGroup](https://docs.aws.amazon.com/AWSCloudFormation/latest/UserGuide/aws-resource-logs-loggroup.html) in the CloudFormation User Guide. |

### LogLevel

- Kind: enum

| Value | Description |
|---|---|
| `ALL` |  |
| `ERROR` |  |
| `FATAL` |  |
| `OFF` |  |

### LoggingConfiguration

- Kind: structure
- The `LoggingConfiguration` data type is used to set CloudWatch Logs options.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `level` | [LogLevel](shapes-1.md#loglevel) | no |  | Defines which category of execution history events are logged. |
| `includeExecutionData` | boolean | no | model default `false` | Determines whether execution data is included in your log. When set to `false`, data is excluded. |
| `destinations` | list<[LogDestination](shapes-1.md#logdestination)> | no |  | An array of objects that describes where your execution history events will be logged. Limited to size 1. Required, if your log level is not set to `OFF`. |

### MapIterationEventDetails

- Kind: structure
- Contains details about an iteration of a Map state.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `name` | string | no | length 1..80 | The name of the iteration’s parent Map state. |
| `index` | integer | no | range 0..; model default `0` | The index of the array belonging to the Map state iteration. |

### MapRunExecutionCounts

- Kind: structure
- Contains details about all of the child workflow executions started by a Map Run.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `pending` | long | yes | range 0..; model default `0` | The total number of child workflow executions that were started by a Map Run, but haven't started executing yet. |
| `running` | long | yes | range 0..; model default `0` | The total number of child workflow executions that were started by a Map Run and are currently in-progress. |
| `succeeded` | long | yes | range 0..; model default `0` | The total number of child workflow executions that were started by a Map Run and have completed successfully. |
| `failed` | long | yes | range 0..; model default `0` | The total number of child workflow executions that were started by a Map Run, but have failed. |
| `timedOut` | long | yes | range 0..; model default `0` | The total number of child workflow executions that were started by a Map Run and have timed out. |
| `aborted` | long | yes | range 0..; model default `0` | The total number of child workflow executions that were started by a Map Run and were running, but were either stopped by the user or by Step Functions because the Map Run failed. |
| `total` | long | yes | range 0..; model default `0` | The total number of child workflow executions that were started by a Map Run. |
| `resultsWritten` | long | yes | range 0..; model default `0` | Returns the count of child workflow executions whose results were written by `ResultWriter`. For more information, see [ResultWriter](https://docs.aws.amazon.com/step-functions/latest/dg/input-output-resultwriter.html) in the Step Functions Developer Guide. |
| `failuresNotRedrivable` | long | no |  | The number of `FAILED`, `ABORTED`, or `TIMED_OUT` child workflow executions that cannot be redriven because their execution status is terminal. For example, child workflows with an execution status of `FAILED`, `ABORTED`, or `TIMED_OUT` and a `redriveStatus` of `NOT_REDRIVABLE`. |
| `pendingRedrive` | long | no |  | The number of unsuccessful child workflow executions currently waiting to be redriven. The status of these child workflow executions could be `FAILED`, `ABORTED`, or `TIMED_OUT` in the original execution attempt or a previous redrive attempt. |

### MapRunFailedEventDetails

- Kind: structure
- Contains details about a Map Run failure event that occurred during a state machine execution.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `error` | string | no | length 0..256; sensitive | The error code of the Map Run failure. |
| `cause` | string | no | length 0..32768; sensitive | A more detailed explanation of the cause of the failure. |

### MapRunItemCounts

- Kind: structure
- Contains details about items that were processed in all of the child workflow executions that were started by a Map Run.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `pending` | long | yes | range 0..; model default `0` | The total number of items to process in child workflow executions that haven't started running yet. |
| `running` | long | yes | range 0..; model default `0` | The total number of items being processed in child workflow executions that are currently in-progress. |
| `succeeded` | long | yes | range 0..; model default `0` | The total number of items processed in child workflow executions that have completed successfully. |
| `failed` | long | yes | range 0..; model default `0` | The total number of items processed in child workflow executions that have failed. |
| `timedOut` | long | yes | range 0..; model default `0` | The total number of items processed in child workflow executions that have timed out. |
| `aborted` | long | yes | range 0..; model default `0` | The total number of items processed in child workflow executions that were either stopped by the user or by Step Functions, because the Map Run failed. |
| `total` | long | yes | range 0..; model default `0` | The total number of items processed in all the child workflow executions started by a Map Run. |
| `resultsWritten` | long | yes | range 0..; model default `0` | Returns the count of items whose results were written by `ResultWriter`. For more information, see [ResultWriter](https://docs.aws.amazon.com/step-functions/latest/dg/input-output-resultwriter.html) in the Step Functions Developer Guide. |
| `failuresNotRedrivable` | long | no |  | The number of `FAILED`, `ABORTED`, or `TIMED_OUT` items in child workflow executions that cannot be redriven because the execution status of those child workflows is terminal. For example, child workflows with an execution status of `FAILED`, `ABORTED`, or `TIMED_OUT` and a `redriveStatus` of `NOT_REDRIVABLE`. |
| `pendingRedrive` | long | no |  | The number of unsuccessful items in child workflow executions currently waiting to be redriven. |

### MapRunListItem

- Kind: structure
- Contains details about a specific Map Run.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `executionArn` | string | yes | length 1..256 | The `executionArn` of the execution from which the Map Run was started. |
| `mapRunArn` | string | yes | length 1..2000 | The Amazon Resource Name (ARN) of the Map Run. |
| `stateMachineArn` | string | yes | length 1..256 | The Amazon Resource Name (ARN) of the executed state machine. |
| `startDate` | timestamp | yes |  | The date on which the Map Run started. |
| `stopDate` | timestamp | no |  | The date on which the Map Run stopped. |

### MapRunRedrivenEventDetails

- Kind: structure
- Contains details about a Map Run that was redriven.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `mapRunArn` | string | no | length 1..2000 | The Amazon Resource Name (ARN) of a Map Run that was redriven. |
| `redriveCount` | integer | no |  | The number of times the Map Run has been redriven at this point in the execution's history including this event. The redrive count for a redriven Map Run is always greater than 0. |

### MapRunStartedEventDetails

- Kind: structure
- Contains details about a Map Run that was started during a state machine execution.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `mapRunArn` | string | no | length 1..2000 | The Amazon Resource Name (ARN) of a Map Run that was started. |

### MapRunStatus

- Kind: enum

| Value | Description |
|---|---|
| `RUNNING` |  |
| `SUCCEEDED` |  |
| `FAILED` |  |
| `ABORTED` |  |

### MapStateStartedEventDetails

- Kind: structure
- Details about a Map state that was started.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `length` | integer | no | range 0..; model default `0` | The size of the array for Map state iterations. |

### MissingRequiredParameter

- Kind: structure (error, client)
- Request is missing a required parameter. This error occurs if both `definition` and `roleArn` are not specified.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `message` | string | no |  |  |

### MockErrorOutput

- Kind: structure
- A JSON object that contains a mocked error.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `error` | string | no | length 0..256; sensitive | A string denoting the error code of the exception thrown when invoking the tested state. This field is required if `mock.errorOutput` is specified. |
| `cause` | string | no | length 0..32768; sensitive | A string containing the cause of the exception thrown when executing the state's logic. |

### MockInput

- Kind: structure
- A JSON object that contains a mocked `result` or `errorOutput`.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `result` | string | no | length 0..262144; sensitive | A JSON string containing the mocked result of the state invocation. |
| `errorOutput` | [MockErrorOutput](shapes-1.md#mockerroroutput) | no |  | The mocked error output when calling TestState. When specified, the mocked response is returned as a JSON object that contains an `error` and `cause` field. |
| `fieldValidationMode` | [MockResponseValidationMode](shapes-1.md#mockresponsevalidationmode) | no |  | Determines the level of strictness when validating mocked results against their respective API models. Values include:<br>- `STRICT`: All required fields must be present, and all present fields must conform to the API's schema.<br>- `PRESENT`: All present fields must conform to the API's schema.<br>- `NONE`: No validation is performed.<br>If no value is specified, the default value is `STRICT`. |

### MockResponseValidationMode

- Kind: enum

| Value | Description |
|---|---|
| `STRICT` |  |
| `PRESENT` |  |
| `NONE` |  |

### ResourceNotFound

- Kind: structure (error, client, HTTP 404)
- Could not find the referenced resource.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `message` | string | no |  |  |
| `resourceName` | string | no | length 1..256 |  |

### RoutingConfigurationListItem

- Kind: structure
- Contains details about the routing configuration of a state machine alias. In a routing configuration, you define an array of objects that specify up to two state machine versions. You also specify the percentage of traffic to be routed to each version.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `stateMachineVersionArn` | string | yes | length 1..256 | The Amazon Resource Name (ARN) that identifies one or two state machine versions defined in the routing configuration.<br>If you specify the ARN of a second version, it must belong to the same state machine as the first version. |
| `weight` | integer | yes | range 0..100; model default `0` | The percentage of traffic you want to route to a state machine version. The sum of the weights in the routing configuration must be equal to 100. |

### ServiceQuotaExceededException

- Kind: structure (error, client, HTTP 402)
- The request would cause a service quota to be exceeded.<br>HTTP Status Code: 402

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `message` | string | no |  |  |

### StateEnteredEventDetails

- Kind: structure
- Contains details about a state entered during an execution.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `name` | string | yes | length 1..80 | The name of the state. |
| `input` | string | no | length 0..262144; sensitive | The string that contains the JSON input data for the state. Length constraints apply to the payload size, and are expressed as bytes in UTF-8 encoding. |
| `inputDetails` | [HistoryEventExecutionDataDetails](shapes-1.md#historyeventexecutiondatadetails) | no |  | Contains details about the input for an execution history event. |

### StateExitedEventDetails

- Kind: structure
- Contains details about an exit from a state during an execution.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `name` | string | yes | length 1..80 | The name of the state.<br>A name must not contain:<br>- white space<br>- brackets `< > { } [ ]`<br>- wildcard characters `? *`<br>- special characters `` " # % \ ^ \| ~ ` $ & , ; : / ``<br>- control characters (`U+0000-001F`, `U+007F-009F`, `U+FFFE-FFFF`)<br>- surrogates (`U+D800-DFFF`)<br>- invalid characters (`U+10FFFF`)<br>To enable logging with CloudWatch Logs, the name should only contain 0-9, A-Z, a-z, - and \_. |
| `output` | string | no | length 0..262144; sensitive | The JSON output data of the state. Length constraints apply to the payload size, and are expressed as bytes in UTF-8 encoding. |
| `outputDetails` | [HistoryEventExecutionDataDetails](shapes-1.md#historyeventexecutiondatadetails) | no |  | Contains details about the output of an execution history event. |
| `assignedVariables` | map<string, string> | no |  | Map of variable name and value as a serialized JSON representation. |
| `assignedVariablesDetails` | [AssignedVariablesDetails](shapes-1.md#assignedvariablesdetails) | no |  | Provides details about input or output in an execution history event. |

### StateMachineAliasListItem

- Kind: structure
- Contains details about a specific state machine alias.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `stateMachineAliasArn` | string | yes | length 1..2000 | The Amazon Resource Name (ARN) that identifies a state machine alias. The alias ARN is a combination of state machine ARN and the alias name separated by a colon (:). For example, `stateMachineARN:PROD`. |
| `creationDate` | timestamp | yes |  | The creation date of a state machine alias. |

### StateMachineAlreadyExists

- Kind: structure (error, client)
- A state machine with the same name but a different definition or role ARN already exists.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `message` | string | no |  |  |

### StateMachineDeleting

- Kind: structure (error, client)
- The specified state machine is being deleted.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `message` | string | no |  |  |

### StateMachineDoesNotExist

- Kind: structure (error, client)
- The specified state machine does not exist.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `message` | string | no |  |  |

### StateMachineLimitExceeded

- Kind: structure (error, client)
- The maximum number of state machines has been reached. Existing state machines must be deleted before a new state machine can be created.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `message` | string | no |  |  |

### StateMachineListItem

- Kind: structure
- Contains details about the state machine.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `stateMachineArn` | string | yes | length 1..256 | The Amazon Resource Name (ARN) that identifies the state machine. |
| `name` | string | yes | length 1..80 | The name of the state machine.<br>A name must not contain:<br>- white space<br>- brackets `< > { } [ ]`<br>- wildcard characters `? *`<br>- special characters `` " # % \ ^ \| ~ ` $ & , ; : / ``<br>- control characters (`U+0000-001F`, `U+007F-009F`, `U+FFFE-FFFF`)<br>- surrogates (`U+D800-DFFF`)<br>- invalid characters (`U+10FFFF`)<br>To enable logging with CloudWatch Logs, the name should only contain 0-9, A-Z, a-z, - and \_. |
| `type` | [StateMachineType](shapes-1.md#statemachinetype) | yes |  |  |
| `creationDate` | timestamp | yes |  | The date the state machine is created. |

### StateMachineStatus

- Kind: enum

| Value | Description |
|---|---|
| `ACTIVE` |  |
| `DELETING` |  |

### StateMachineType

- Kind: enum

| Value | Description |
|---|---|
| `STANDARD` |  |
| `EXPRESS` |  |

### StateMachineTypeNotSupported

- Kind: structure (error, client)
- State machine type is not supported.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `message` | string | no |  |  |

### StateMachineVersionListItem

- Kind: structure
- Contains details about a specific state machine version.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `stateMachineVersionArn` | string | yes | length 1..2000 | The Amazon Resource Name (ARN) that identifies a state machine version. The version ARN is a combination of state machine ARN and the version number separated by a colon (:). For example, `stateMachineARN:1`. |
| `creationDate` | timestamp | yes |  | The creation date of a state machine version. |

### SyncExecutionStatus

- Kind: enum

| Value | Description |
|---|---|
| `SUCCEEDED` |  |
| `FAILED` |  |
| `TIMED_OUT` |  |

### Tag

- Kind: structure
- Tags are key-value pairs that can be associated with Step Functions state machines and activities.<br>An array of key-value pairs. For more information, see [Using Cost Allocation Tags](https://docs.aws.amazon.com/awsaccountbilling/latest/aboutv2/cost-alloc-tags.html) in the Amazon Web Services Billing and Cost Management User Guide, and [Controlling Access Using IAM Tags](https://docs.aws.amazon.com/IAM/latest/UserGuide/access_iam-tags.html).<br>Tags may only contain Unicode letters, digits, white space, or these symbols: `_ . : / = + - @`.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `key` | string | no | length 1..128 | The key of a tag. |
| `value` | string | no | length 0..256 | The value of a tag. |

### TaskCredentials

- Kind: structure
- Contains details about the credentials that Step Functions uses for a task.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `roleArn` | string | no | length 1..2000 | The ARN of an IAM role that Step Functions assumes for the task. The role can allow cross-account access to resources. |

### TaskDoesNotExist

- Kind: structure (error, client)
- The activity does not exist.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `message` | string | no |  |  |

### TaskFailedEventDetails

- Kind: structure
- Contains details about a task failure event.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `resourceType` | string | yes | length 1..80 | The service name of the resource in a task state. |
| `resource` | string | yes | length 1..80 | The action of the resource called by a task state. |
| `error` | string | no | length 0..256; sensitive | The error code of the failure. |
| `cause` | string | no | length 0..32768; sensitive | A more detailed explanation of the cause of the failure. |

### TaskScheduledEventDetails

- Kind: structure
- Contains details about a task scheduled during an execution.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `resourceType` | string | yes | length 1..80 | The service name of the resource in a task state. |
| `resource` | string | yes | length 1..80 | The action of the resource called by a task state. |
| `region` | string | yes | length 1..80 | The region of the scheduled task |
| `parameters` | string | yes | length 0..262144; sensitive | The JSON data passed to the resource referenced in a task state. Length constraints apply to the payload size, and are expressed as bytes in UTF-8 encoding. |
| `timeoutInSeconds` | long | no |  | The maximum allowed duration of the task. |
| `heartbeatInSeconds` | long | no |  | The maximum allowed duration between two heartbeats for the task. |
| `taskCredentials` | [TaskCredentials](shapes-1.md#taskcredentials) | no |  | The credentials that Step Functions uses for the task. |

### TaskStartFailedEventDetails

- Kind: structure
- Contains details about a task that failed to start during an execution.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `resourceType` | string | yes | length 1..80 | The service name of the resource in a task state. |
| `resource` | string | yes | length 1..80 | The action of the resource called by a task state. |
| `error` | string | no | length 0..256; sensitive | The error code of the failure. |
| `cause` | string | no | length 0..32768; sensitive | A more detailed explanation of the cause of the failure. |

### TaskStartedEventDetails

- Kind: structure
- Contains details about the start of a task during an execution.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `resourceType` | string | yes | length 1..80 | The service name of the resource in a task state. |
| `resource` | string | yes | length 1..80 | The action of the resource called by a task state. |

### TaskSubmitFailedEventDetails

- Kind: structure
- Contains details about a task that failed to submit during an execution.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `resourceType` | string | yes | length 1..80 | The service name of the resource in a task state. |
| `resource` | string | yes | length 1..80 | The action of the resource called by a task state. |
| `error` | string | no | length 0..256; sensitive | The error code of the failure. |
| `cause` | string | no | length 0..32768; sensitive | A more detailed explanation of the cause of the failure. |

### TaskSubmittedEventDetails

- Kind: structure
- Contains details about a task submitted to a resource .

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `resourceType` | string | yes | length 1..80 | The service name of the resource in a task state. |
| `resource` | string | yes | length 1..80 | The action of the resource called by a task state. |
| `output` | string | no | length 0..262144; sensitive | The response from a resource when a task has started. Length constraints apply to the payload size, and are expressed as bytes in UTF-8 encoding. |
| `outputDetails` | [HistoryEventExecutionDataDetails](shapes-1.md#historyeventexecutiondatadetails) | no |  | Contains details about the output of an execution history event. |

### TaskSucceededEventDetails

- Kind: structure
- Contains details about the successful completion of a task state.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `resourceType` | string | yes | length 1..80 | The service name of the resource in a task state. |
| `resource` | string | yes | length 1..80 | The action of the resource called by a task state. |
| `output` | string | no | length 0..262144; sensitive | The full JSON response from a resource when a task has succeeded. This response becomes the output of the related task. Length constraints apply to the payload size, and are expressed as bytes in UTF-8 encoding. |
| `outputDetails` | [HistoryEventExecutionDataDetails](shapes-1.md#historyeventexecutiondatadetails) | no |  | Contains details about the output of an execution history event. |

### TaskTimedOut

- Kind: structure (error, client)
- The task token has either expired or the task associated with the token has already been closed.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `message` | string | no |  |  |

### TaskTimedOutEventDetails

- Kind: structure
- Contains details about a resource timeout that occurred during an execution.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `resourceType` | string | yes | length 1..80 | The service name of the resource in a task state. |
| `resource` | string | yes | length 1..80 | The action of the resource called by a task state. |
| `error` | string | no | length 0..256; sensitive | The error code of the failure. |
| `cause` | string | no | length 0..32768; sensitive | A more detailed explanation of the cause of the failure. |

### TestExecutionStatus

- Kind: enum

| Value | Description |
|---|---|
| `SUCCEEDED` |  |
| `FAILED` |  |
| `RETRIABLE` |  |
| `CAUGHT_ERROR` |  |

### TestStateConfiguration

- Kind: structure
- Contains configurations for the tested state.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `retrierRetryCount` | integer | no | range 0.. | The number of retry attempts that have occurred for the state's Retry that applies to the mocked error. |
| `errorCausedByState` | string | no | length 1..80; sensitive | The name of the state from which an error originates when an error is mocked for a Map or Parallel state. |
| `mapIterationFailureCount` | integer | no | range 0.. | The number of Map state iterations that failed during the Map state invocation. |
| `mapItemReaderData` | string | no | length 0..262144; sensitive | The data read by ItemReader in Distributed Map states as found in its original source. |

### TooManyTags

- Kind: structure (error, client, HTTP 400)
- You've exceeded the number of tags allowed for a resource. See the [Limits Topic](https://docs.aws.amazon.com/step-functions/latest/dg/limits.html) in the Step Functions Developer Guide.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `message` | string | no |  |  |
| `resourceName` | string | no | length 1..256 |  |

### TracingConfiguration

- Kind: structure
- Selects whether or not the state machine's X-Ray tracing is enabled. Default is `false`

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `enabled` | boolean | no | model default `false` | When set to `true`, X-Ray tracing is enabled. |

### ValidateStateMachineDefinitionDiagnostic

- Kind: structure
- Describes potential issues found during state machine validation. Rather than raise an exception, validation will return a list of diagnostic elements containing diagnostic information.<br>Note:<br>The [ValidateStateMachineDefinitionlAPI](https://docs.aws.amazon.com/step-functions/latest/apireference/API_ValidateStateMachineDefinition.html) might add new diagnostics in the future, adjust diagnostic codes, or change the message wording. Your automated processes should only rely on the value of the result field value (OK, FAIL). Do not rely on the exact order, count, or wording of diagnostic messages.<br>List of warning codes<br>NO_DOLLAR<br>No `.$` on a field that appears to be a JSONPath or Intrinsic Function.<br>NO_PATH<br>Field value looks like a path, but field name does not end with 'Path'.<br>PASS_RESULT_IS_STATIC<br>Attempt to use a path in the result of a pass state.<br>List of error codes<br>INVALID_JSON_DESCRIPTION<br>JSON syntax problem found.<br>MISSING_DESCRIPTION<br>Received a null or empty workflow input.<br>SCHEMA_VALIDATION_FAILED<br>Schema validation reported errors.<br>INVALID_RESOURCE<br>The value of a Task-state resource field is invalid.<br>MISSING_END_STATE<br>The workflow does not have a terminal state.<br>DUPLICATE_STATE_NAME<br>The same state name appears more than once.<br>INVALID_STATE_NAME<br>The state name does not follow the naming convention.<br>STATE_MACHINE_NAME_EMPTY<br>The state machine name has not been specified.<br>STATE_MACHINE_NAME_INVALID<br>The state machine name does not follow the naming convention.<br>STATE_MACHINE_NAME_TOO_LONG<br>The state name exceeds the allowed length.<br>STATE_MACHINE_NAME_ALREADY_EXISTS<br>The state name already exists.<br>DUPLICATE_LABEL_NAME<br>A label name appears more than once.<br>INVALID_LABEL_NAME<br>You have provided an invalid label name.<br>MISSING_TRANSITION_TARGET<br>The value of "Next" field doesn't match a known state name.<br>TOO_DEEPLY_NESTED<br>The states are too deeply nested.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `severity` | [ValidateStateMachineDefinitionSeverity](shapes-1.md#validatestatemachinedefinitionseverity) | yes |  | A value of `ERROR` means that you cannot create or update a state machine with this definition.<br>`WARNING` level diagnostics alert you to potential issues, but they will not prevent you from creating or updating your state machine. |
| `code` | string | yes | sensitive | Identifying code for the diagnostic. |
| `message` | string | yes | sensitive | Message describing the diagnostic condition. |
| `location` | string | no | sensitive | Location of the issue in the state machine, if available.<br>For errors specific to a field, the location could be in the format: `/States/<StateName>/<FieldName>`, for example: `/States/FailState/ErrorPath`. |

### ValidateStateMachineDefinitionResultCode

- Kind: enum

| Value | Description |
|---|---|
| `OK` |  |
| `FAIL` |  |

### ValidateStateMachineDefinitionSeverity

- Kind: enum

| Value | Description |
|---|---|
| `ERROR` |  |
| `WARNING` |  |

### ValidationException

- Kind: structure (error, client, HTTP 400)
- The input does not satisfy the constraints specified by an Amazon Web Services service.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `message` | string | no |  |  |
| `reason` | [ValidationExceptionReason](shapes-1.md#validationexceptionreason) | no |  | The input does not satisfy the constraints specified by an Amazon Web Services service. |

### ValidationExceptionReason

- Kind: enum

| Value | Description |
|---|---|
| `API_DOES_NOT_SUPPORT_LABELED_ARNS` |  |
| `MISSING_REQUIRED_PARAMETER` |  |
| `CANNOT_UPDATE_COMPLETED_MAP_RUN` |  |
| `INVALID_ROUTING_CONFIGURATION` |  |

## Notes

- Source: https://github.com/aws/api-models-aws/blob/5f67801665323ce243c208079783ed895324e99a/models/sfn/service/2016-11-23/sfn-2016-11-23.json (api-models-aws commit `5f67801665323ce243c208079783ed895324e99a`, 2026-11-30).

## Related

- [README](README.md)
