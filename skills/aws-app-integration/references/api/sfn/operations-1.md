---
source: https://github.com/aws/api-models-aws/blob/5f67801665323ce243c208079783ed895324e99a/models/sfn/service/2016-11-23/sfn-2016-11-23.json
---

# AWS Step Functions operations (sfn)

## Signature / Usage

Operations of `sfn` (sdkId `SFN`, protocol `awsJson1_0`), from the Smithy model. Nested types link to `shapes-N.md`.

Generated example (not in the official docs): the request line of `CreateActivity`, built from the `awsJson1_0` protocol (`X-Amz-Target: <service>.<operation>`); no values or body.

```http
POST / HTTP/1.1
X-Amz-Target: AWSStepFunctions.CreateActivity
```

## Options / Props

### `CreateActivity`

- Creates an activity. An activity is a task that you write in any programming language and host on any machine that has access to Step Functions. Activities must poll Step Functions using the `GetActivityTask` API action and respond using `SendTask*` API actions. This function lets Step Functions know the existence of your activity and returns an identifier for use in a state machine and when polling from the activity.<br>Note:<br>This operation is eventually consistent. The results are best effort and may not reflect very recent updates and changes.<br>Note:<br>`CreateActivity` is an idempotent API. Subsequent requests won’t create a duplicate resource if it was already created. `CreateActivity`'s idempotency check is based on the activity `name`. If a following request has different `tags` values, Step Functions will ignore these differences and treat it as an idempotent request of the previous. In this case, `tags` will not be updated, even if they are different.
- HTTP: `POST /` with `X-Amz-Target: AWSStepFunctions.CreateActivity`
- CLI: `aws stepfunctions create-activity`
- boto3: `create_activity` (client `stepfunctions`)
- IAM actions: `states:CreateActivity`, `states:TagResource`
- Idempotent

Request (`CreateActivityInput`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `name` | string | yes | length 1..80 | The name of the activity to create. This name must be unique for your Amazon Web Services account and region.<br>A name must not contain:<br>- white space<br>- brackets `< > { } [ ]`<br>- wildcard characters `? *`<br>- special characters `` " # % \ ^ \| ~ ` $ & , ; : / ``<br>- control characters (`U+0000-001F`, `U+007F-009F`, `U+FFFE-FFFF`)<br>- surrogates (`U+D800-DFFF`)<br>- invalid characters (`U+10FFFF`)<br>To enable logging with CloudWatch Logs, the name should only contain 0-9, A-Z, a-z, - and \_. |
| `tags` | list<[Tag](shapes-1.md#tag)> | no |  | The list of tags to add to a resource.<br>An array of key-value pairs. For more information, see [Using Cost Allocation Tags](https://docs.aws.amazon.com/awsaccountbilling/latest/aboutv2/cost-alloc-tags.html) in the Amazon Web Services Billing and Cost Management User Guide, and [Controlling Access Using IAM Tags](https://docs.aws.amazon.com/IAM/latest/UserGuide/access_iam-tags.html).<br>Tags may only contain Unicode letters, digits, white space, or these symbols: `_ . : / = + - @`. |
| `encryptionConfiguration` | [EncryptionConfiguration](shapes-1.md#encryptionconfiguration) | no |  | Settings to configure server-side encryption. |

Response (`CreateActivityOutput`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `activityArn` | string | length 1..256 | The Amazon Resource Name (ARN) that identifies the created activity. |
| `creationDate` | timestamp |  | The date the activity is created. |

Errors: [`ActivityAlreadyExists`](shapes-1.md#activityalreadyexists), [`ActivityLimitExceeded`](shapes-1.md#activitylimitexceeded), [`InvalidEncryptionConfiguration`](shapes-1.md#invalidencryptionconfiguration), [`InvalidName`](shapes-1.md#invalidname), [`KmsAccessDeniedException`](shapes-1.md#kmsaccessdeniedexception), [`KmsThrottlingException`](shapes-1.md#kmsthrottlingexception), [`TooManyTags`](shapes-1.md#toomanytags)

### `CreateStateMachine`

- Creates a state machine. A state machine consists of a collection of states that can do work (`Task` states), determine to which states to transition next (`Choice` states), stop an execution with an error (`Fail` states), and so on. State machines are specified using a JSON-based, structured language. For more information, see [Amazon States Language](https://docs.aws.amazon.com/step-functions/latest/dg/concepts-amazon-states-language.html) in the Step Functions User Guide.<br>If you set the `publish` parameter of this API action to `true`, it publishes version `1` as the first revision of the state machine.<br>For additional control over security, you can encrypt your data using a customer-managed key for Step Functions state machines. You can configure a symmetric KMS key and data key reuse period when creating or updating a State Machine. The execution history and state machine definition will be encrypted with the key applied to the State Machine.<br>Note:<br>This operation is eventually consistent. The results are best effort and may not reflect very recent updates and changes.<br>Note:<br>`CreateStateMachine` is an idempotent API. Subsequent requests won’t create a duplicate resource if it was already created. `CreateStateMachine`'s idempotency check is based on the state machine `name`, `definition`, `type`, `LoggingConfiguration`, `TracingConfiguration`, and `EncryptionConfiguration` The check is also based on the `publish` and `versionDescription` parameters. If a following request has a different `roleArn` or `tags`, Step Functions will ignore these differences and treat it as an idempotent request of the previous. In this case, `roleArn` and `tags` will not be updated, even if they are different.
- HTTP: `POST /` with `X-Amz-Target: AWSStepFunctions.CreateStateMachine`
- CLI: `aws stepfunctions create-state-machine`
- boto3: `create_state_machine` (client `stepfunctions`)
- IAM actions: `states:CreateStateMachine`, `states:PublishStateMachineVersion`, `states:TagResource`, `iam:PassRole`
- Idempotent

Request (`CreateStateMachineInput`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `name` | string | yes | length 1..80 | The name of the state machine.<br>A name must not contain:<br>- white space<br>- brackets `< > { } [ ]`<br>- wildcard characters `? *`<br>- special characters `` " # % \ ^ \| ~ ` $ & , ; : / ``<br>- control characters (`U+0000-001F`, `U+007F-009F`, `U+FFFE-FFFF`)<br>- surrogates (`U+D800-DFFF`)<br>- invalid characters (`U+10FFFF`)<br>To enable logging with CloudWatch Logs, the name should only contain 0-9, A-Z, a-z, - and \_. |
| `definition` | string | yes | length 1..1048576; sensitive | The Amazon States Language definition of the state machine. See [Amazon States Language](https://docs.aws.amazon.com/step-functions/latest/dg/concepts-amazon-states-language.html). |
| `roleArn` | string | yes | length 1..256 | The Amazon Resource Name (ARN) of the IAM role to use for this state machine. |
| `type` | [StateMachineType](shapes-1.md#statemachinetype) | no |  | Determines whether a Standard or Express state machine is created. The default is `STANDARD`. You cannot update the `type` of a state machine once it has been created. |
| `loggingConfiguration` | [LoggingConfiguration](shapes-1.md#loggingconfiguration) | no |  | Defines what execution history events are logged and where they are logged.<br>Note:<br>By default, the `level` is set to `OFF`. For more information see [Log Levels](https://docs.aws.amazon.com/step-functions/latest/dg/cloudwatch-log-level.html) in the Step Functions User Guide. |
| `tags` | list<[Tag](shapes-1.md#tag)> | no |  | Tags to be added when creating a state machine.<br>An array of key-value pairs. For more information, see [Using Cost Allocation Tags](https://docs.aws.amazon.com/awsaccountbilling/latest/aboutv2/cost-alloc-tags.html) in the Amazon Web Services Billing and Cost Management User Guide, and [Controlling Access Using IAM Tags](https://docs.aws.amazon.com/IAM/latest/UserGuide/access_iam-tags.html).<br>Tags may only contain Unicode letters, digits, white space, or these symbols: `_ . : / = + - @`. |
| `tracingConfiguration` | [TracingConfiguration](shapes-1.md#tracingconfiguration) | no |  | Selects whether X-Ray tracing is enabled. |
| `publish` | boolean | no | model default `false` | Set to `true` to publish the first version of the state machine during creation. The default is `false`. |
| `versionDescription` | string | no | length 0..256; sensitive | Sets description about the state machine version. You can only set the description if the `publish` parameter is set to `true`. Otherwise, if you set `versionDescription`, but `publish` to `false`, this API action throws `ValidationException`. |
| `encryptionConfiguration` | [EncryptionConfiguration](shapes-1.md#encryptionconfiguration) | no |  | Settings to configure server-side encryption. |

Response (`CreateStateMachineOutput`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `stateMachineArn` | string | length 1..256 | The Amazon Resource Name (ARN) that identifies the created state machine. |
| `creationDate` | timestamp |  | The date the state machine is created. |
| `stateMachineVersionArn` | string | length 1..256 | The Amazon Resource Name (ARN) that identifies the created state machine version. If you do not set the `publish` parameter to `true`, this field returns null value. |

Errors: [`ConflictException`](shapes-1.md#conflictexception), [`InvalidArn`](shapes-1.md#invalidarn), [`InvalidDefinition`](shapes-1.md#invaliddefinition), [`InvalidEncryptionConfiguration`](shapes-1.md#invalidencryptionconfiguration), [`InvalidLoggingConfiguration`](shapes-1.md#invalidloggingconfiguration), [`InvalidName`](shapes-1.md#invalidname), [`InvalidTracingConfiguration`](shapes-1.md#invalidtracingconfiguration), [`KmsAccessDeniedException`](shapes-1.md#kmsaccessdeniedexception), [`KmsThrottlingException`](shapes-1.md#kmsthrottlingexception), [`StateMachineAlreadyExists`](shapes-1.md#statemachinealreadyexists), [`StateMachineDeleting`](shapes-1.md#statemachinedeleting), [`StateMachineLimitExceeded`](shapes-1.md#statemachinelimitexceeded), [`StateMachineTypeNotSupported`](shapes-1.md#statemachinetypenotsupported), [`TooManyTags`](shapes-1.md#toomanytags), [`ValidationException`](shapes-1.md#validationexception)

### `CreateStateMachineAlias`

- Creates an [alias](https://docs.aws.amazon.com/step-functions/latest/dg/concepts-state-machine-alias.html) for a state machine that points to one or two [versions](https://docs.aws.amazon.com/step-functions/latest/dg/concepts-state-machine-version.html) of the same state machine. You can set your application to call StartExecution with an alias and update the version the alias uses without changing the client's code.<br>You can also map an alias to split StartExecution requests between two versions of a state machine. To do this, add a second `RoutingConfig` object in the `routingConfiguration` parameter. You must also specify the percentage of execution run requests each version should receive in both `RoutingConfig` objects. Step Functions randomly chooses which version runs a given execution based on the percentage you specify.<br>To create an alias that points to a single version, specify a single `RoutingConfig` object with a `weight` set to 100.<br>You can create up to 100 aliases for each state machine. You must delete unused aliases using the DeleteStateMachineAlias API action.<br>`CreateStateMachineAlias` is an idempotent API. Step Functions bases the idempotency check on the `stateMachineArn`, `description`, `name`, and `routingConfiguration` parameters. Requests that contain the same values for these parameters return a successful idempotent response without creating a duplicate resource.<br>Related operations:<br>- DescribeStateMachineAlias<br>- ListStateMachineAliases<br>- UpdateStateMachineAlias<br>- DeleteStateMachineAlias
- HTTP: `POST /` with `X-Amz-Target: AWSStepFunctions.CreateStateMachineAlias`
- CLI: `aws stepfunctions create-state-machine-alias`
- boto3: `create_state_machine_alias` (client `stepfunctions`)
- IAM actions: `states:CreateStateMachineAlias`

Request (`CreateStateMachineAliasInput`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `description` | string | no | length 0..256; sensitive | A description for the state machine alias. |
| `name` | string | yes | length 1..80; pattern `^(?=.*[a-zA-Z_\-\.])[a-zA-Z0-9_\-\.]+$` | The name of the state machine alias.<br>To avoid conflict with version ARNs, don't use an integer in the name of the alias. |
| `routingConfiguration` | list<[RoutingConfigurationListItem](shapes-1.md#routingconfigurationlistitem)> | yes | length 1..2 | The routing configuration of a state machine alias. The routing configuration shifts execution traffic between two state machine versions. `routingConfiguration` contains an array of `RoutingConfig` objects that specify up to two state machine versions. Step Functions then randomly choses which version to run an execution with based on the weight assigned to each `RoutingConfig`. |

Response (`CreateStateMachineAliasOutput`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `stateMachineAliasArn` | string | length 1..256 | The Amazon Resource Name (ARN) that identifies the created state machine alias. |
| `creationDate` | timestamp |  | The date the state machine alias was created. |

Errors: [`ConflictException`](shapes-1.md#conflictexception), [`InvalidArn`](shapes-1.md#invalidarn), [`InvalidName`](shapes-1.md#invalidname), [`ResourceNotFound`](shapes-1.md#resourcenotfound), [`ServiceQuotaExceededException`](shapes-1.md#servicequotaexceededexception), [`StateMachineDeleting`](shapes-1.md#statemachinedeleting), [`ValidationException`](shapes-1.md#validationexception)

### `DeleteActivity`

- Deletes an activity.
- HTTP: `POST /` with `X-Amz-Target: AWSStepFunctions.DeleteActivity`
- CLI: `aws stepfunctions delete-activity`
- boto3: `delete_activity` (client `stepfunctions`)
- IAM actions: `states:DeleteActivity`

Request (`DeleteActivityInput`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `activityArn` | string | yes | length 1..256 | The Amazon Resource Name (ARN) of the activity to delete. |

Response (`DeleteActivityOutput`):

(no members)

Errors: [`InvalidArn`](shapes-1.md#invalidarn)

### `DeleteStateMachine`

- Deletes a state machine. This is an asynchronous operation. It sets the state machine's status to `DELETING` and begins the deletion process. A state machine is deleted only when all its executions are completed. On the next state transition, the state machine's executions are terminated.<br>A qualified state machine ARN can either refer to a Distributed Map state defined within a state machine, a version ARN, or an alias ARN.<br>The following are some examples of qualified and unqualified state machine ARNs:<br>- The following qualified state machine ARN refers to a Distributed Map state with a label `mapStateLabel` in a state machine named `myStateMachine`.<br>`arn:partition:states:region:account-id:stateMachine:myStateMachine/mapStateLabel`<br>Note:<br>If you provide a qualified state machine ARN that refers to a Distributed Map state, the request fails with `ValidationException`.<br>- The following unqualified state machine ARN refers to a state machine named `myStateMachine`.<br>`arn:partition:states:region:account-id:stateMachine:myStateMachine`<br>This API action also deletes all [versions](https://docs.aws.amazon.com/step-functions/latest/dg/concepts-state-machine-version.html) and [aliases](https://docs.aws.amazon.com/step-functions/latest/dg/concepts-state-machine-alias.html) associated with a state machine.<br>Note:<br>For `EXPRESS` state machines, the deletion happens eventually (usually in less than a minute). Running executions may emit logs after `DeleteStateMachine` API is called.
- HTTP: `POST /` with `X-Amz-Target: AWSStepFunctions.DeleteStateMachine`
- CLI: `aws stepfunctions delete-state-machine`
- boto3: `delete_state_machine` (client `stepfunctions`)
- IAM actions: `states:DeleteStateMachine`

Request (`DeleteStateMachineInput`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `stateMachineArn` | string | yes | length 1..256 | The Amazon Resource Name (ARN) of the state machine to delete. |

Response (`DeleteStateMachineOutput`):

(no members)

Errors: [`InvalidArn`](shapes-1.md#invalidarn), [`ValidationException`](shapes-1.md#validationexception)

### `DeleteStateMachineAlias`

- Deletes a state machine [alias](https://docs.aws.amazon.com/step-functions/latest/dg/concepts-state-machine-alias.html).<br>After you delete a state machine alias, you can't use it to start executions. When you delete a state machine alias, Step Functions doesn't delete the state machine versions that alias references.<br>Related operations:<br>- CreateStateMachineAlias<br>- DescribeStateMachineAlias<br>- ListStateMachineAliases<br>- UpdateStateMachineAlias
- HTTP: `POST /` with `X-Amz-Target: AWSStepFunctions.DeleteStateMachineAlias`
- CLI: `aws stepfunctions delete-state-machine-alias`
- boto3: `delete_state_machine_alias` (client `stepfunctions`)
- IAM actions: `states:DeleteStateMachineAlias`

Request (`DeleteStateMachineAliasInput`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `stateMachineAliasArn` | string | yes | length 1..256 | The Amazon Resource Name (ARN) of the state machine alias to delete. |

Response (`DeleteStateMachineAliasOutput`):

(no members)

Errors: [`ConflictException`](shapes-1.md#conflictexception), [`InvalidArn`](shapes-1.md#invalidarn), [`ResourceNotFound`](shapes-1.md#resourcenotfound), [`ValidationException`](shapes-1.md#validationexception)

### `DeleteStateMachineVersion`

- Deletes a state machine [version](https://docs.aws.amazon.com/step-functions/latest/dg/concepts-state-machine-version.html). After you delete a version, you can't call StartExecution using that version's ARN or use the version with a state machine [alias](https://docs.aws.amazon.com/step-functions/latest/dg/concepts-state-machine-alias.html).<br>Note:<br>Deleting a state machine version won't terminate its in-progress executions.<br>Note:<br>You can't delete a state machine version currently referenced by one or more aliases. Before you delete a version, you must either delete the aliases or update them to point to another state machine version.<br>Related operations:<br>- PublishStateMachineVersion<br>- ListStateMachineVersions
- HTTP: `POST /` with `X-Amz-Target: AWSStepFunctions.DeleteStateMachineVersion`
- CLI: `aws stepfunctions delete-state-machine-version`
- boto3: `delete_state_machine_version` (client `stepfunctions`)
- IAM actions: `states:DeleteStateMachineVersion`

Request (`DeleteStateMachineVersionInput`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `stateMachineVersionArn` | string | yes | length 1..2000 | The Amazon Resource Name (ARN) of the state machine version to delete. |

Response (`DeleteStateMachineVersionOutput`):

(no members)

Errors: [`ConflictException`](shapes-1.md#conflictexception), [`InvalidArn`](shapes-1.md#invalidarn), [`ValidationException`](shapes-1.md#validationexception)

### `DescribeActivity`

- Describes an activity.<br>Note:<br>This operation is eventually consistent. The results are best effort and may not reflect very recent updates and changes.
- HTTP: `POST /` with `X-Amz-Target: AWSStepFunctions.DescribeActivity`
- CLI: `aws stepfunctions describe-activity`
- boto3: `describe_activity` (client `stepfunctions`)
- IAM actions: `states:DescribeActivity`

Request (`DescribeActivityInput`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `activityArn` | string | yes | length 1..256 | The Amazon Resource Name (ARN) of the activity to describe. |

Response (`DescribeActivityOutput`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `activityArn` | string | length 1..256 | The Amazon Resource Name (ARN) that identifies the activity. |
| `name` | string | length 1..80 | The name of the activity.<br>A name must not contain:<br>- white space<br>- brackets `< > { } [ ]`<br>- wildcard characters `? *`<br>- special characters `` " # % \ ^ \| ~ ` $ & , ; : / ``<br>- control characters (`U+0000-001F`, `U+007F-009F`, `U+FFFE-FFFF`)<br>- surrogates (`U+D800-DFFF`)<br>- invalid characters (`U+10FFFF`)<br>To enable logging with CloudWatch Logs, the name should only contain 0-9, A-Z, a-z, - and \_. |
| `creationDate` | timestamp |  | The date the activity is created. |
| `encryptionConfiguration` | [EncryptionConfiguration](shapes-1.md#encryptionconfiguration) |  | Settings for configured server-side encryption. |

Errors: [`ActivityDoesNotExist`](shapes-1.md#activitydoesnotexist), [`InvalidArn`](shapes-1.md#invalidarn)

### `DescribeExecution`

- Provides information about a state machine execution, such as the state machine associated with the execution, the execution input and output, and relevant execution metadata. If you've [redriven](https://docs.aws.amazon.com/step-functions/latest/dg/redrive-executions.html) an execution, you can use this API action to return information about the redrives of that execution. In addition, you can use this API action to return the Map Run Amazon Resource Name (ARN) if the execution was dispatched by a Map Run.<br>If you specify a version or alias ARN when you call the StartExecution API action, `DescribeExecution` returns that ARN.<br>Note:<br>This operation is eventually consistent. The results are best effort and may not reflect very recent updates and changes.<br>Executions of an `EXPRESS` state machine aren't supported by `DescribeExecution` unless a Map Run dispatched them.
- HTTP: `POST /` with `X-Amz-Target: AWSStepFunctions.DescribeExecution`
- CLI: `aws stepfunctions describe-execution`
- boto3: `describe_execution` (client `stepfunctions`)
- IAM actions: `states:DescribeExecution`

Request (`DescribeExecutionInput`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `executionArn` | string | yes | length 1..256 | The Amazon Resource Name (ARN) of the execution to describe. |
| `includedData` | [IncludedData](shapes-1.md#includeddata) | no |  | If your state machine definition is encrypted with a KMS key, callers must have `kms:Decrypt` permission to decrypt the definition. Alternatively, you can call DescribeStateMachine API with `includedData = METADATA_ONLY` to get a successful response without the encrypted definition. |

Response (`DescribeExecutionOutput`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `executionArn` | string | length 1..256 | The Amazon Resource Name (ARN) that identifies the execution. |
| `stateMachineArn` | string | length 1..256 | The Amazon Resource Name (ARN) of the executed stated machine. |
| `name` | string | length 1..80 | The name of the execution.<br>A name must not contain:<br>- white space<br>- brackets `< > { } [ ]`<br>- wildcard characters `? *`<br>- special characters `` " # % \ ^ \| ~ ` $ & , ; : / ``<br>- control characters (`U+0000-001F`, `U+007F-009F`, `U+FFFE-FFFF`)<br>- surrogates (`U+D800-DFFF`)<br>- invalid characters (`U+10FFFF`)<br>To enable logging with CloudWatch Logs, the name should only contain 0-9, A-Z, a-z, - and \_. |
| `status` | [ExecutionStatus](shapes-1.md#executionstatus) |  | The current status of the execution. |
| `startDate` | timestamp |  | The date the execution is started. |
| `stopDate` | timestamp |  | If the execution ended, the date the execution stopped. |
| `input` | string | length 0..262144; sensitive | The string that contains the JSON input data of the execution. Length constraints apply to the payload size, and are expressed as bytes in UTF-8 encoding. |
| `inputDetails` | [CloudWatchEventsExecutionDataDetails](shapes-1.md#cloudwatcheventsexecutiondatadetails) |  |  |
| `output` | string | length 0..262144; sensitive | The JSON output data of the execution. Length constraints apply to the payload size, and are expressed as bytes in UTF-8 encoding.<br>Note:<br>This field is set only if the execution succeeds. If the execution fails, this field is null. |
| `outputDetails` | [CloudWatchEventsExecutionDataDetails](shapes-1.md#cloudwatcheventsexecutiondatadetails) |  |  |
| `traceHeader` | string | length 0..256; pattern `^\p{ASCII}*$` | The X-Ray trace header that was passed to the execution.<br>Note:<br>For X-Ray traces, all Amazon Web Services services use the `X-Amzn-Trace-Id` header from the HTTP request. Using the header is the preferred mechanism to identify a trace. `StartExecution` and `StartSyncExecution` API operations can also use `traceHeader` from the body of the request payload. If both sources are provided, Step Functions will use the header value (preferred) over the value in the request body. |
| `mapRunArn` | string | length 1..2000 | The Amazon Resource Name (ARN) that identifies a Map Run, which dispatched this execution. |
| `error` | string | length 0..256; sensitive | The error string if the state machine execution failed. |
| `cause` | string | length 0..32768; sensitive | The cause string if the state machine execution failed. |
| `stateMachineVersionArn` | string | length 1..256 | The Amazon Resource Name (ARN) of the state machine version associated with the execution. The version ARN is a combination of state machine ARN and the version number separated by a colon (:). For example, `stateMachineARN:1`.<br>If you start an execution from a `StartExecution` request without specifying a state machine version or alias ARN, Step Functions returns a null value. |
| `stateMachineAliasArn` | string | length 1..256 | The Amazon Resource Name (ARN) of the state machine alias associated with the execution. The alias ARN is a combination of state machine ARN and the alias name separated by a colon (:). For example, `stateMachineARN:PROD`.<br>If you start an execution from a `StartExecution` request with a state machine version ARN, this field will be null. |
| `redriveCount` | integer |  | The number of times you've redriven an execution. If you have not yet redriven an execution, the `redriveCount` is 0. This count is only updated if you successfully redrive an execution. |
| `redriveDate` | timestamp |  | The date the execution was last redriven. If you have not yet redriven an execution, the `redriveDate` is null.<br>The `redriveDate` is unavailable if you redrive a Map Run that starts child workflow executions of type `EXPRESS`. |
| `redriveStatus` | [ExecutionRedriveStatus](shapes-1.md#executionredrivestatus) |  | Indicates whether or not an execution can be redriven at a given point in time.<br>- For executions of type `STANDARD`, `redriveStatus` is `NOT_REDRIVABLE` if calling the RedriveExecution API action would return the `ExecutionNotRedrivable` error.<br>- For a Distributed Map that includes child workflows of type `STANDARD`, `redriveStatus` indicates whether or not the Map Run can redrive child workflow executions.<br>- For a Distributed Map that includes child workflows of type `EXPRESS`, `redriveStatus` indicates whether or not the Map Run can redrive child workflow executions.<br>You can redrive failed or timed out `EXPRESS` workflows only if they're a part of a Map Run. When you [redrive](https://docs.aws.amazon.com/step-functions/latest/dg/redrive-map-run.html) the Map Run, these workflows are restarted using the StartExecution API action. |
| `redriveStatusReason` | string | length 0..262144; sensitive | When `redriveStatus` is `NOT_REDRIVABLE`, `redriveStatusReason` specifies the reason why an execution cannot be redriven.<br>- For executions of type `STANDARD`, or for a Distributed Map that includes child workflows of type `STANDARD`, `redriveStatusReason` can include one of the following reasons:<br>- `State machine is in DELETING status`.<br>- `Execution is RUNNING and cannot be redriven`.<br>- `Execution is SUCCEEDED and cannot be redriven`.<br>- `Execution was started before the launch of RedriveExecution`.<br>- `Execution history event limit exceeded`.<br>- `Execution has exceeded the max execution time`.<br>- `Execution redrivable period exceeded`.<br>- For a Distributed Map that includes child workflows of type `EXPRESS`, `redriveStatusReason` is only returned if the child workflows are not redrivable. This happens when the child workflow executions have completed successfully. |

Errors: [`ExecutionDoesNotExist`](shapes-1.md#executiondoesnotexist), [`InvalidArn`](shapes-1.md#invalidarn), [`KmsAccessDeniedException`](shapes-1.md#kmsaccessdeniedexception), [`KmsInvalidStateException`](shapes-1.md#kmsinvalidstateexception), [`KmsThrottlingException`](shapes-1.md#kmsthrottlingexception)

### `DescribeMapRun`

- Provides information about a Map Run's configuration, progress, and results. If you've [redriven](https://docs.aws.amazon.com/step-functions/latest/dg/redrive-map-run.html) a Map Run, this API action also returns information about the redrives of that Map Run. For more information, see [Examining Map Run](https://docs.aws.amazon.com/step-functions/latest/dg/concepts-examine-map-run.html) in the Step Functions Developer Guide.
- HTTP: `POST /` with `X-Amz-Target: AWSStepFunctions.DescribeMapRun`
- CLI: `aws stepfunctions describe-map-run`
- boto3: `describe_map_run` (client `stepfunctions`)
- IAM actions: `states:DescribeMapRun`

Request (`DescribeMapRunInput`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `mapRunArn` | string | yes | length 1..2000 | The Amazon Resource Name (ARN) that identifies a Map Run. |

Response (`DescribeMapRunOutput`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `mapRunArn` | string | length 1..2000 | The Amazon Resource Name (ARN) that identifies a Map Run. |
| `executionArn` | string | length 1..256 | The Amazon Resource Name (ARN) that identifies the execution in which the Map Run was started. |
| `status` | [MapRunStatus](shapes-1.md#maprunstatus) |  | The current status of the Map Run. |
| `startDate` | timestamp |  | The date when the Map Run was started. |
| `stopDate` | timestamp |  | The date when the Map Run was stopped. |
| `maxConcurrency` | integer | range 0..; model default `0` | The maximum number of child workflow executions configured to run in parallel for the Map Run at the same time. |
| `toleratedFailurePercentage` | float | range 0..100; model default `0` | The maximum percentage of failed child workflow executions before the Map Run fails. |
| `toleratedFailureCount` | long | range 0..; model default `0` | The maximum number of failed child workflow executions before the Map Run fails. |
| `itemCounts` | [MapRunItemCounts](shapes-1.md#maprunitemcounts) |  | A JSON object that contains information about the total number of items, and the item count for each processing status, such as `pending` and `failed`. |
| `executionCounts` | [MapRunExecutionCounts](shapes-1.md#maprunexecutioncounts) |  | A JSON object that contains information about the total number of child workflow executions for the Map Run, and the count of child workflow executions for each status, such as `failed` and `succeeded`. |
| `redriveCount` | integer |  | The number of times you've redriven a Map Run. If you have not yet redriven a Map Run, the `redriveCount` is 0. This count is only updated if you successfully redrive a Map Run. |
| `redriveDate` | timestamp |  | The date a Map Run was last redriven. If you have not yet redriven a Map Run, the `redriveDate` is null. |

Errors: [`InvalidArn`](shapes-1.md#invalidarn), [`ResourceNotFound`](shapes-1.md#resourcenotfound)

### `DescribeStateMachine`

- Provides information about a state machine's definition, its IAM role Amazon Resource Name (ARN), and configuration.<br>A qualified state machine ARN can either refer to a Distributed Map state defined within a state machine, a version ARN, or an alias ARN.<br>The following are some examples of qualified and unqualified state machine ARNs:<br>- The following qualified state machine ARN refers to a Distributed Map state with a label `mapStateLabel` in a state machine named `myStateMachine`.<br>`arn:partition:states:region:account-id:stateMachine:myStateMachine/mapStateLabel`<br>Note:<br>If you provide a qualified state machine ARN that refers to a Distributed Map state, the request fails with `ValidationException`.<br>- The following qualified state machine ARN refers to an alias named `PROD`.<br>`arn:<partition>:states:<region>:<account-id>:stateMachine:<myStateMachine:PROD>`<br>Note:<br>If you provide a qualified state machine ARN that refers to a version ARN or an alias ARN, the request starts execution for that version or alias.<br>- The following unqualified state machine ARN refers to a state machine named `myStateMachine`.<br>`arn:<partition>:states:<region>:<account-id>:stateMachine:<myStateMachine>`<br>This API action returns the details for a state machine version if the `stateMachineArn` you specify is a state machine version ARN.<br>Note:<br>This operation is eventually consistent. The results are best effort and may not reflect very recent updates and changes.
- HTTP: `POST /` with `X-Amz-Target: AWSStepFunctions.DescribeStateMachine`
- CLI: `aws stepfunctions describe-state-machine`
- boto3: `describe_state_machine` (client `stepfunctions`)
- IAM actions: `states:DescribeStateMachine`

Request (`DescribeStateMachineInput`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `stateMachineArn` | string | yes | length 1..256 | The Amazon Resource Name (ARN) of the state machine for which you want the information.<br>If you specify a state machine version ARN, this API returns details about that version. The version ARN is a combination of state machine ARN and the version number separated by a colon (:). For example, `stateMachineARN:1`. |
| `includedData` | [IncludedData](shapes-1.md#includeddata) | no |  | If your state machine definition is encrypted with a KMS key, callers must have `kms:Decrypt` permission to decrypt the definition. Alternatively, you can call the API with `includedData = METADATA_ONLY` to get a successful response without the encrypted definition.<br>Note:<br>When calling a labelled ARN for an encrypted state machine, the `includedData = METADATA_ONLY` parameter will not apply because Step Functions needs to decrypt the entire state machine definition to get the Distributed Map state’s definition. In this case, the API caller needs to have `kms:Decrypt` permission. |

Response (`DescribeStateMachineOutput`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `stateMachineArn` | string | length 1..256 | The Amazon Resource Name (ARN) that identifies the state machine.<br>If you specified a state machine version ARN in your request, the API returns the version ARN. The version ARN is a combination of state machine ARN and the version number separated by a colon (:). For example, `stateMachineARN:1`. |
| `name` | string | length 1..80 | The name of the state machine.<br>A name must not contain:<br>- white space<br>- brackets `< > { } [ ]`<br>- wildcard characters `? *`<br>- special characters `` " # % \ ^ \| ~ ` $ & , ; : / ``<br>- control characters (`U+0000-001F`, `U+007F-009F`, `U+FFFE-FFFF`)<br>- surrogates (`U+D800-DFFF`)<br>- invalid characters (`U+10FFFF`)<br>To enable logging with CloudWatch Logs, the name should only contain 0-9, A-Z, a-z, - and \_. |
| `status` | [StateMachineStatus](shapes-1.md#statemachinestatus) |  | The current status of the state machine. |
| `definition` | string | length 1..1048576; sensitive | The Amazon States Language definition of the state machine. See [Amazon States Language](https://docs.aws.amazon.com/step-functions/latest/dg/concepts-amazon-states-language.html).<br>If called with `includedData = METADATA_ONLY`, the returned definition will be `{}`. |
| `roleArn` | string | length 1..256 | The Amazon Resource Name (ARN) of the IAM role used when creating this state machine. (The IAM role maintains security by granting Step Functions access to Amazon Web Services resources.) |
| `type` | [StateMachineType](shapes-1.md#statemachinetype) |  | The `type` of the state machine (`STANDARD` or `EXPRESS`). |
| `creationDate` | timestamp |  | The date the state machine is created.<br>For a state machine version, `creationDate` is the date the version was created. |
| `loggingConfiguration` | [LoggingConfiguration](shapes-1.md#loggingconfiguration) |  |  |
| `tracingConfiguration` | [TracingConfiguration](shapes-1.md#tracingconfiguration) |  | Selects whether X-Ray tracing is enabled. |
| `label` | string |  | A user-defined or an auto-generated string that identifies a `Map` state. This parameter is present only if the `stateMachineArn` specified in input is a qualified state machine ARN. |
| `revisionId` | string |  | The revision identifier for the state machine.<br>Use the `revisionId` parameter to compare between versions of a state machine configuration used for executions without performing a diff of the properties, such as `definition` and `roleArn`. |
| `description` | string | length 0..256; sensitive | The description of the state machine version. |
| `encryptionConfiguration` | [EncryptionConfiguration](shapes-1.md#encryptionconfiguration) |  | Settings to configure server-side encryption. |
| `variableReferences` | map<string, list<string>> | sensitive | A map of state name to a list of variables referenced by that state. States that do not use variable references will not be shown in the response. |

Errors: [`InvalidArn`](shapes-1.md#invalidarn), [`KmsAccessDeniedException`](shapes-1.md#kmsaccessdeniedexception), [`KmsInvalidStateException`](shapes-1.md#kmsinvalidstateexception), [`KmsThrottlingException`](shapes-1.md#kmsthrottlingexception), [`StateMachineDoesNotExist`](shapes-1.md#statemachinedoesnotexist)

### `DescribeStateMachineAlias`

- Returns details about a state machine [alias](https://docs.aws.amazon.com/step-functions/latest/dg/concepts-state-machine-alias.html).<br>Related operations:<br>- CreateStateMachineAlias<br>- ListStateMachineAliases<br>- UpdateStateMachineAlias<br>- DeleteStateMachineAlias
- HTTP: `POST /` with `X-Amz-Target: AWSStepFunctions.DescribeStateMachineAlias`
- CLI: `aws stepfunctions describe-state-machine-alias`
- boto3: `describe_state_machine_alias` (client `stepfunctions`)
- IAM actions: `states:DescribeStateMachineAlias`

Request (`DescribeStateMachineAliasInput`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `stateMachineAliasArn` | string | yes | length 1..256 | The Amazon Resource Name (ARN) of the state machine alias. |

Response (`DescribeStateMachineAliasOutput`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `stateMachineAliasArn` | string | length 1..256 | The Amazon Resource Name (ARN) of the state machine alias. |
| `name` | string | length 1..80 | The name of the state machine alias. |
| `description` | string | length 0..256; sensitive | A description of the alias. |
| `routingConfiguration` | list<[RoutingConfigurationListItem](shapes-1.md#routingconfigurationlistitem)> | length 1..2 | The routing configuration of the alias. |
| `creationDate` | timestamp |  | The date the state machine alias was created. |
| `updateDate` | timestamp |  | The date the state machine alias was last updated.<br>For a newly created state machine, this is the same as the creation date. |

Errors: [`InvalidArn`](shapes-1.md#invalidarn), [`ResourceNotFound`](shapes-1.md#resourcenotfound), [`ValidationException`](shapes-1.md#validationexception)

### `DescribeStateMachineForExecution`

- Provides information about a state machine's definition, its execution role ARN, and configuration. If a Map Run dispatched the execution, this action returns the Map Run Amazon Resource Name (ARN) in the response. The state machine returned is the state machine associated with the Map Run.<br>Note:<br>This operation is eventually consistent. The results are best effort and may not reflect very recent updates and changes.<br>This API action is not supported by `EXPRESS` state machines.
- HTTP: `POST /` with `X-Amz-Target: AWSStepFunctions.DescribeStateMachineForExecution`
- CLI: `aws stepfunctions describe-state-machine-for-execution`
- boto3: `describe_state_machine_for_execution` (client `stepfunctions`)
- IAM actions: `states:DescribeStateMachineForExecution`

Request (`DescribeStateMachineForExecutionInput`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `executionArn` | string | yes | length 1..256 | The Amazon Resource Name (ARN) of the execution you want state machine information for. |
| `includedData` | [IncludedData](shapes-1.md#includeddata) | no |  | If your state machine definition is encrypted with a KMS key, callers must have `kms:Decrypt` permission to decrypt the definition. Alternatively, you can call the API with `includedData = METADATA_ONLY` to get a successful response without the encrypted definition. |

Response (`DescribeStateMachineForExecutionOutput`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `stateMachineArn` | string | length 1..256 | The Amazon Resource Name (ARN) of the state machine associated with the execution. |
| `name` | string | length 1..80 | The name of the state machine associated with the execution. |
| `definition` | string | length 1..1048576; sensitive | The Amazon States Language definition of the state machine. See [Amazon States Language](https://docs.aws.amazon.com/step-functions/latest/dg/concepts-amazon-states-language.html). |
| `roleArn` | string | length 1..256 | The Amazon Resource Name (ARN) of the IAM role of the State Machine for the execution. |
| `updateDate` | timestamp |  | The date and time the state machine associated with an execution was updated. For a newly created state machine, this is the creation date. |
| `loggingConfiguration` | [LoggingConfiguration](shapes-1.md#loggingconfiguration) |  |  |
| `tracingConfiguration` | [TracingConfiguration](shapes-1.md#tracingconfiguration) |  | Selects whether X-Ray tracing is enabled. |
| `mapRunArn` | string | length 1..2000 | The Amazon Resource Name (ARN) of the Map Run that started the child workflow execution. This field is returned only if the `executionArn` is a child workflow execution that was started by a Distributed Map state. |
| `label` | string |  | A user-defined or an auto-generated string that identifies a `Map` state. This field is returned only if the `executionArn` is a child workflow execution that was started by a Distributed Map state. |
| `revisionId` | string |  | The revision identifier for the state machine. The first revision ID when you create the state machine is null.<br>Use the state machine `revisionId` parameter to compare the revision of a state machine with the configuration of the state machine used for executions without performing a diff of the properties, such as `definition` and `roleArn`. |
| `encryptionConfiguration` | [EncryptionConfiguration](shapes-1.md#encryptionconfiguration) |  | Settings to configure server-side encryption. |
| `variableReferences` | map<string, list<string>> | sensitive | A map of state name to a list of variables referenced by that state. States that do not use variable references will not be shown in the response. |

Errors: [`ExecutionDoesNotExist`](shapes-1.md#executiondoesnotexist), [`InvalidArn`](shapes-1.md#invalidarn), [`KmsAccessDeniedException`](shapes-1.md#kmsaccessdeniedexception), [`KmsInvalidStateException`](shapes-1.md#kmsinvalidstateexception), [`KmsThrottlingException`](shapes-1.md#kmsthrottlingexception)

### `GetActivityTask`

- Used by workers to retrieve a task (with the specified activity ARN) which has been scheduled for execution by a running state machine. This initiates a long poll, where the service holds the HTTP connection open and responds as soon as a task becomes available (i.e. an execution of a task of this type is needed.) The maximum time the service holds on to the request before responding is 60 seconds. If no task is available within 60 seconds, the poll returns a `taskToken` with a null string.<br>Important:<br>Workers should set their client side socket timeout to at least 65 seconds (5 seconds higher than the maximum time the service may hold the poll request).<br>Polling with `GetActivityTask` can cause latency in some implementations. See [Avoid Latency When Polling for Activity Tasks](https://docs.aws.amazon.com/step-functions/latest/dg/bp-activity-pollers.html) in the Step Functions Developer Guide.
- HTTP: `POST /` with `X-Amz-Target: AWSStepFunctions.GetActivityTask`
- CLI: `aws stepfunctions get-activity-task`
- boto3: `get_activity_task` (client `stepfunctions`)
- IAM actions: `states:GetActivityTask`

Request (`GetActivityTaskInput`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `activityArn` | string | yes | length 1..256 | The Amazon Resource Name (ARN) of the activity to retrieve tasks from (assigned when you create the task using CreateActivity.) |
| `workerName` | string | no | length 1..80 | You can provide an arbitrary name in order to identify the worker that the task is assigned to. This name is used when it is logged in the execution history. |

Response (`GetActivityTaskOutput`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `taskToken` | string | length 1..2048; sensitive | A token that identifies the scheduled task. This token must be copied and included in subsequent calls to SendTaskHeartbeat, SendTaskSuccess or SendTaskFailure in order to report the progress or completion of the task. |
| `input` | string | length 0..1048576; sensitive | The string that contains the JSON input data for the task. Length constraints apply to the payload size, and are expressed as bytes in UTF-8 encoding. |

Errors: [`ActivityDoesNotExist`](shapes-1.md#activitydoesnotexist), [`ActivityWorkerLimitExceeded`](shapes-1.md#activityworkerlimitexceeded), [`InvalidArn`](shapes-1.md#invalidarn), [`KmsAccessDeniedException`](shapes-1.md#kmsaccessdeniedexception), [`KmsInvalidStateException`](shapes-1.md#kmsinvalidstateexception), [`KmsThrottlingException`](shapes-1.md#kmsthrottlingexception)

### `GetExecutionHistory`

- Returns the history of the specified execution as a list of events. By default, the results are returned in ascending order of the `timeStamp` of the events. Use the `reverseOrder` parameter to get the latest events first.<br>If `nextToken` is returned, there are more results available. The value of `nextToken` is a unique pagination token for each page. Make the call again using the returned token to retrieve the next page. Keep all other arguments unchanged. Each pagination token expires after 24 hours. Using an expired pagination token will return an HTTP 400 InvalidToken error.<br>This API action is not supported by `EXPRESS` state machines.
- HTTP: `POST /` with `X-Amz-Target: AWSStepFunctions.GetExecutionHistory`
- CLI: `aws stepfunctions get-execution-history`
- boto3: `get_execution_history` (client `stepfunctions`)
- IAM actions: `states:GetExecutionHistory`
- Paginated: inputToken `nextToken`, outputToken `nextToken`, items `events`, pageSize `maxResults`

Request (`GetExecutionHistoryInput`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `executionArn` | string | yes | length 1..256 | The Amazon Resource Name (ARN) of the execution. |
| `maxResults` | integer | no | range 0..1000; model default `0` | The maximum number of results that are returned per call. You can use `nextToken` to obtain further pages of results. The default is 100 and the maximum allowed page size is 1000. A value of 0 uses the default.<br>This is only an upper limit. The actual number of results returned per call might be fewer than the specified maximum. |
| `reverseOrder` | boolean | no | model default `false` | Lists events in descending order of their `timeStamp`. |
| `nextToken` | string | no | length 1..1024 | If `nextToken` is returned, there are more results available. The value of `nextToken` is a unique pagination token for each page. Make the call again using the returned token to retrieve the next page. Keep all other arguments unchanged. Each pagination token expires after 24 hours. Using an expired pagination token will return an HTTP 400 InvalidToken error. |
| `includeExecutionData` | boolean | no |  | You can select whether execution data (input or output of a history event) is returned. The default is `true`. |

Response (`GetExecutionHistoryOutput`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `events` | list<[HistoryEvent](shapes-1.md#historyevent)> |  | The list of events that occurred in the execution. |
| `nextToken` | string | length 1..1024 | If `nextToken` is returned, there are more results available. The value of `nextToken` is a unique pagination token for each page. Make the call again using the returned token to retrieve the next page. Keep all other arguments unchanged. Each pagination token expires after 24 hours. Using an expired pagination token will return an HTTP 400 InvalidToken error. |

Errors: [`ExecutionDoesNotExist`](shapes-1.md#executiondoesnotexist), [`InvalidArn`](shapes-1.md#invalidarn), [`InvalidToken`](shapes-1.md#invalidtoken), [`KmsAccessDeniedException`](shapes-1.md#kmsaccessdeniedexception), [`KmsInvalidStateException`](shapes-1.md#kmsinvalidstateexception), [`KmsThrottlingException`](shapes-1.md#kmsthrottlingexception)

### `ListActivities`

- Lists the existing activities.<br>If `nextToken` is returned, there are more results available. The value of `nextToken` is a unique pagination token for each page. Make the call again using the returned token to retrieve the next page. Keep all other arguments unchanged. Each pagination token expires after 24 hours. Using an expired pagination token will return an HTTP 400 InvalidToken error.<br>Note:<br>This operation is eventually consistent. The results are best effort and may not reflect very recent updates and changes.
- HTTP: `POST /` with `X-Amz-Target: AWSStepFunctions.ListActivities`
- CLI: `aws stepfunctions list-activities`
- boto3: `list_activities` (client `stepfunctions`)
- IAM actions: `states:ListActivities`
- Paginated: inputToken `nextToken`, outputToken `nextToken`, items `activities`, pageSize `maxResults`

Request (`ListActivitiesInput`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `maxResults` | integer | no | range 0..1000; model default `0` | The maximum number of results that are returned per call. You can use `nextToken` to obtain further pages of results. The default is 100 and the maximum allowed page size is 1000. A value of 0 uses the default.<br>This is only an upper limit. The actual number of results returned per call might be fewer than the specified maximum. |
| `nextToken` | string | no | length 1..1024 | If `nextToken` is returned, there are more results available. The value of `nextToken` is a unique pagination token for each page. Make the call again using the returned token to retrieve the next page. Keep all other arguments unchanged. Each pagination token expires after 24 hours. Using an expired pagination token will return an HTTP 400 InvalidToken error. |

Response (`ListActivitiesOutput`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `activities` | list<[ActivityListItem](shapes-1.md#activitylistitem)> |  | The list of activities. |
| `nextToken` | string | length 1..1024 | If `nextToken` is returned, there are more results available. The value of `nextToken` is a unique pagination token for each page. Make the call again using the returned token to retrieve the next page. Keep all other arguments unchanged. Each pagination token expires after 24 hours. Using an expired pagination token will return an HTTP 400 InvalidToken error. |

Errors: [`InvalidToken`](shapes-1.md#invalidtoken)

### `ListExecutions`

- Lists all executions of a state machine or a Map Run. You can list all executions related to a state machine by specifying a state machine Amazon Resource Name (ARN), or those related to a Map Run by specifying a Map Run ARN. Using this API action, you can also list all [redriven](https://docs.aws.amazon.com/step-functions/latest/dg/redrive-executions.html) executions.<br>You can also provide a state machine [alias](https://docs.aws.amazon.com/step-functions/latest/dg/concepts-state-machine-alias.html) ARN or [version](https://docs.aws.amazon.com/step-functions/latest/dg/concepts-state-machine-version.html) ARN to list the executions associated with a specific alias or version.<br>Results are sorted by time, with the most recent execution first. Running executions are sorted by their `startDate` or `redriveDate`, and other executions are sorted by their `stopDate`.<br>If `nextToken` is returned, there are more results available. The value of `nextToken` is a unique pagination token for each page. Make the call again using the returned token to retrieve the next page. Keep all other arguments unchanged. Each pagination token expires after 24 hours. Using an expired pagination token will return an HTTP 400 InvalidToken error.<br>Note:<br>This operation is eventually consistent. The results are best effort and may not reflect very recent updates and changes.<br>This API action is not supported by `EXPRESS` state machines. However, you may list `EXPRESS` children started by a map run using the `mapRunArn` parameter.
- HTTP: `POST /` with `X-Amz-Target: AWSStepFunctions.ListExecutions`
- CLI: `aws stepfunctions list-executions`
- boto3: `list_executions` (client `stepfunctions`)
- IAM actions: `states:ListExecutions`
- Paginated: inputToken `nextToken`, outputToken `nextToken`, items `executions`, pageSize `maxResults`

Request (`ListExecutionsInput`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `stateMachineArn` | string | no | length 1..256 | The Amazon Resource Name (ARN) of the state machine whose executions is listed.<br>You can specify either a `mapRunArn` or a `stateMachineArn`, but not both.<br>You can also return a list of executions associated with a specific [alias](https://docs.aws.amazon.com/step-functions/latest/dg/concepts-state-machine-alias.html) or [version](https://docs.aws.amazon.com/step-functions/latest/dg/concepts-state-machine-version.html), by specifying an alias ARN or a version ARN in the `stateMachineArn` parameter. |
| `statusFilter` | [ExecutionStatus](shapes-1.md#executionstatus) | no |  | If specified, only list the executions whose current execution status matches the given filter.<br>If you provide a `PENDING_REDRIVE` statusFilter, you must specify `mapRunArn`. For more information, see [Child workflow execution redrive behaviour](https://docs.aws.amazon.com/step-functions/latest/dg/redrive-map-run.html#redrive-child-workflow-behavior) in the Step Functions Developer Guide.<br>If you provide a stateMachineArn and a `PENDING_REDRIVE` statusFilter, the API returns a validation exception. |
| `maxResults` | integer | no | range 0..1000; model default `0` | The maximum number of results that are returned per call. You can use `nextToken` to obtain further pages of results. The default is 100 and the maximum allowed page size is 1000. A value of 0 uses the default.<br>This is only an upper limit. The actual number of results returned per call might be fewer than the specified maximum. |
| `nextToken` | string | no | length 1..3096 | If `nextToken` is returned, there are more results available. The value of `nextToken` is a unique pagination token for each page. Make the call again using the returned token to retrieve the next page. Keep all other arguments unchanged. Each pagination token expires after 24 hours. Using an expired pagination token will return an HTTP 400 InvalidToken error. |
| `mapRunArn` | string | no | length 1..2000 | The Amazon Resource Name (ARN) of the Map Run that started the child workflow executions. If the `mapRunArn` field is specified, a list of all of the child workflow executions started by a Map Run is returned. For more information, see [Examining Map Run](https://docs.aws.amazon.com/step-functions/latest/dg/concepts-examine-map-run.html) in the Step Functions Developer Guide.<br>You can specify either a `mapRunArn` or a `stateMachineArn`, but not both. |
| `redriveFilter` | [ExecutionRedriveFilter](shapes-1.md#executionredrivefilter) | no |  | Sets a filter to list executions based on whether or not they have been redriven.<br>For a Distributed Map, `redriveFilter` sets a filter to list child workflow executions based on whether or not they have been redriven.<br>If you do not provide a `redriveFilter`, Step Functions returns a list of both redriven and non-redriven executions.<br>If you provide a state machine ARN in `redriveFilter`, the API returns a validation exception. |

Response (`ListExecutionsOutput`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `executions` | list<[ExecutionListItem](shapes-1.md#executionlistitem)> |  | The list of matching executions. |
| `nextToken` | string | length 1..3096 | If `nextToken` is returned, there are more results available. The value of `nextToken` is a unique pagination token for each page. Make the call again using the returned token to retrieve the next page. Keep all other arguments unchanged. Each pagination token expires after 24 hours. Using an expired pagination token will return an HTTP 400 InvalidToken error. |

Errors: [`InvalidArn`](shapes-1.md#invalidarn), [`InvalidToken`](shapes-1.md#invalidtoken), [`ResourceNotFound`](shapes-1.md#resourcenotfound), [`StateMachineDoesNotExist`](shapes-1.md#statemachinedoesnotexist), [`StateMachineTypeNotSupported`](shapes-1.md#statemachinetypenotsupported), [`ValidationException`](shapes-1.md#validationexception)

### `ListMapRuns`

- Lists all Map Runs that were started by a given state machine execution. Use this API action to obtain Map Run ARNs, and then call `DescribeMapRun` to obtain more information, if needed.
- HTTP: `POST /` with `X-Amz-Target: AWSStepFunctions.ListMapRuns`
- CLI: `aws stepfunctions list-map-runs`
- boto3: `list_map_runs` (client `stepfunctions`)
- IAM actions: `states:ListMapRuns`
- Paginated: inputToken `nextToken`, outputToken `nextToken`, items `mapRuns`, pageSize `maxResults`

Request (`ListMapRunsInput`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `executionArn` | string | yes | length 1..256 | The Amazon Resource Name (ARN) of the execution for which the Map Runs must be listed. |
| `maxResults` | integer | no | range 0..1000; model default `0` | The maximum number of results that are returned per call. You can use `nextToken` to obtain further pages of results. The default is 100 and the maximum allowed page size is 1000. A value of 0 uses the default.<br>This is only an upper limit. The actual number of results returned per call might be fewer than the specified maximum. |
| `nextToken` | string | no | length 1..1024 | If `nextToken` is returned, there are more results available. The value of `nextToken` is a unique pagination token for each page. Make the call again using the returned token to retrieve the next page. Keep all other arguments unchanged. Each pagination token expires after 24 hours. Using an expired pagination token will return an HTTP 400 InvalidToken error. |

Response (`ListMapRunsOutput`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `mapRuns` | list<[MapRunListItem](shapes-1.md#maprunlistitem)> |  | An array that lists information related to a Map Run, such as the Amazon Resource Name (ARN) of the Map Run and the ARN of the state machine that started the Map Run. |
| `nextToken` | string | length 1..1024 | If `nextToken` is returned, there are more results available. The value of `nextToken` is a unique pagination token for each page. Make the call again using the returned token to retrieve the next page. Keep all other arguments unchanged. Each pagination token expires after 24 hours. Using an expired pagination token will return an HTTP 400 InvalidToken error. |

Errors: [`ExecutionDoesNotExist`](shapes-1.md#executiondoesnotexist), [`InvalidArn`](shapes-1.md#invalidarn), [`InvalidToken`](shapes-1.md#invalidtoken)

### `ListStateMachineAliases`

- Lists [aliases](https://docs.aws.amazon.com/step-functions/latest/dg/concepts-state-machine-alias.html) for a specified state machine ARN. Results are sorted by time, with the most recently created aliases listed first.<br>To list aliases that reference a state machine [version](https://docs.aws.amazon.com/step-functions/latest/dg/concepts-state-machine-version.html), you can specify the version ARN in the `stateMachineArn` parameter.<br>If `nextToken` is returned, there are more results available. The value of `nextToken` is a unique pagination token for each page. Make the call again using the returned token to retrieve the next page. Keep all other arguments unchanged. Each pagination token expires after 24 hours. Using an expired pagination token will return an HTTP 400 InvalidToken error.<br>Related operations:<br>- CreateStateMachineAlias<br>- DescribeStateMachineAlias<br>- UpdateStateMachineAlias<br>- DeleteStateMachineAlias
- HTTP: `POST /` with `X-Amz-Target: AWSStepFunctions.ListStateMachineAliases`
- CLI: `aws stepfunctions list-state-machine-aliases`
- boto3: `list_state_machine_aliases` (client `stepfunctions`)
- IAM actions: `states:ListStateMachineAliases`

Request (`ListStateMachineAliasesInput`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `stateMachineArn` | string | yes | length 1..256 | The Amazon Resource Name (ARN) of the state machine for which you want to list aliases.<br>If you specify a state machine version ARN, this API returns a list of aliases for that version. |
| `nextToken` | string | no | length 1..1024 | If `nextToken` is returned, there are more results available. The value of `nextToken` is a unique pagination token for each page. Make the call again using the returned token to retrieve the next page. Keep all other arguments unchanged. Each pagination token expires after 24 hours. Using an expired pagination token will return an HTTP 400 InvalidToken error. |
| `maxResults` | integer | no | range 0..1000; model default `0` | The maximum number of results that are returned per call. You can use `nextToken` to obtain further pages of results. The default is 100 and the maximum allowed page size is 1000. A value of 0 uses the default.<br>This is only an upper limit. The actual number of results returned per call might be fewer than the specified maximum. |

Response (`ListStateMachineAliasesOutput`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `stateMachineAliases` | list<[StateMachineAliasListItem](shapes-1.md#statemachinealiaslistitem)> |  | Aliases for the state machine. |
| `nextToken` | string | length 1..1024 | If `nextToken` is returned, there are more results available. The value of `nextToken` is a unique pagination token for each page. Make the call again using the returned token to retrieve the next page. Keep all other arguments unchanged. Each pagination token expires after 24 hours. Using an expired pagination token will return an HTTP 400 InvalidToken error. |

Errors: [`InvalidArn`](shapes-1.md#invalidarn), [`InvalidToken`](shapes-1.md#invalidtoken), [`ResourceNotFound`](shapes-1.md#resourcenotfound), [`StateMachineDeleting`](shapes-1.md#statemachinedeleting), [`StateMachineDoesNotExist`](shapes-1.md#statemachinedoesnotexist)

### `ListStateMachineVersions`

- Lists [versions](https://docs.aws.amazon.com/step-functions/latest/dg/concepts-state-machine-version.html) for the specified state machine Amazon Resource Name (ARN).<br>The results are sorted in descending order of the version creation time.<br>If `nextToken` is returned, there are more results available. The value of `nextToken` is a unique pagination token for each page. Make the call again using the returned token to retrieve the next page. Keep all other arguments unchanged. Each pagination token expires after 24 hours. Using an expired pagination token will return an HTTP 400 InvalidToken error.<br>Related operations:<br>- PublishStateMachineVersion<br>- DeleteStateMachineVersion
- HTTP: `POST /` with `X-Amz-Target: AWSStepFunctions.ListStateMachineVersions`
- CLI: `aws stepfunctions list-state-machine-versions`
- boto3: `list_state_machine_versions` (client `stepfunctions`)
- IAM actions: `states:ListStateMachineVersions`

Request (`ListStateMachineVersionsInput`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `stateMachineArn` | string | yes | length 1..256 | The Amazon Resource Name (ARN) of the state machine. |
| `nextToken` | string | no | length 1..1024 | If `nextToken` is returned, there are more results available. The value of `nextToken` is a unique pagination token for each page. Make the call again using the returned token to retrieve the next page. Keep all other arguments unchanged. Each pagination token expires after 24 hours. Using an expired pagination token will return an HTTP 400 InvalidToken error. |
| `maxResults` | integer | no | range 0..1000; model default `0` | The maximum number of results that are returned per call. You can use `nextToken` to obtain further pages of results. The default is 100 and the maximum allowed page size is 1000. A value of 0 uses the default.<br>This is only an upper limit. The actual number of results returned per call might be fewer than the specified maximum. |

Response (`ListStateMachineVersionsOutput`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `stateMachineVersions` | list<[StateMachineVersionListItem](shapes-1.md#statemachineversionlistitem)> |  | Versions for the state machine. |
| `nextToken` | string | length 1..1024 | If `nextToken` is returned, there are more results available. The value of `nextToken` is a unique pagination token for each page. Make the call again using the returned token to retrieve the next page. Keep all other arguments unchanged. Each pagination token expires after 24 hours. Using an expired pagination token will return an HTTP 400 InvalidToken error. |

Errors: [`InvalidArn`](shapes-1.md#invalidarn), [`InvalidToken`](shapes-1.md#invalidtoken), [`ValidationException`](shapes-1.md#validationexception)

### `ListStateMachines`

- Lists the existing state machines.<br>If `nextToken` is returned, there are more results available. The value of `nextToken` is a unique pagination token for each page. Make the call again using the returned token to retrieve the next page. Keep all other arguments unchanged. Each pagination token expires after 24 hours. Using an expired pagination token will return an HTTP 400 InvalidToken error.<br>Note:<br>This operation is eventually consistent. The results are best effort and may not reflect very recent updates and changes.
- HTTP: `POST /` with `X-Amz-Target: AWSStepFunctions.ListStateMachines`
- CLI: `aws stepfunctions list-state-machines`
- boto3: `list_state_machines` (client `stepfunctions`)
- IAM actions: `states:ListStateMachines`
- Paginated: inputToken `nextToken`, outputToken `nextToken`, items `stateMachines`, pageSize `maxResults`

Request (`ListStateMachinesInput`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `maxResults` | integer | no | range 0..1000; model default `0` | The maximum number of results that are returned per call. You can use `nextToken` to obtain further pages of results. The default is 100 and the maximum allowed page size is 1000. A value of 0 uses the default.<br>This is only an upper limit. The actual number of results returned per call might be fewer than the specified maximum. |
| `nextToken` | string | no | length 1..1024 | If `nextToken` is returned, there are more results available. The value of `nextToken` is a unique pagination token for each page. Make the call again using the returned token to retrieve the next page. Keep all other arguments unchanged. Each pagination token expires after 24 hours. Using an expired pagination token will return an HTTP 400 InvalidToken error. |

Response (`ListStateMachinesOutput`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `stateMachines` | list<[StateMachineListItem](shapes-1.md#statemachinelistitem)> |  |  |
| `nextToken` | string | length 1..1024 | If `nextToken` is returned, there are more results available. The value of `nextToken` is a unique pagination token for each page. Make the call again using the returned token to retrieve the next page. Keep all other arguments unchanged. Each pagination token expires after 24 hours. Using an expired pagination token will return an HTTP 400 InvalidToken error. |

Errors: [`InvalidToken`](shapes-1.md#invalidtoken)

### `ListTagsForResource`

- List tags for a given resource.<br>Tags may only contain Unicode letters, digits, white space, or these symbols: `_ . : / = + - @`.
- HTTP: `POST /` with `X-Amz-Target: AWSStepFunctions.ListTagsForResource`
- CLI: `aws stepfunctions list-tags-for-resource`
- boto3: `list_tags_for_resource` (client `stepfunctions`)
- IAM actions: `states:ListTagsForResource`

Request (`ListTagsForResourceInput`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `resourceArn` | string | yes | length 1..256 | The Amazon Resource Name (ARN) for the Step Functions state machine or activity. |

Response (`ListTagsForResourceOutput`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `tags` | list<[Tag](shapes-1.md#tag)> |  | An array of tags associated with the resource. |

Errors: [`InvalidArn`](shapes-1.md#invalidarn), [`ResourceNotFound`](shapes-1.md#resourcenotfound)

### `PublishStateMachineVersion`

- Creates a [version](https://docs.aws.amazon.com/step-functions/latest/dg/concepts-state-machine-version.html) from the current revision of a state machine. Use versions to create immutable snapshots of your state machine. You can start executions from versions either directly or with an alias. To create an alias, use CreateStateMachineAlias.<br>You can publish up to 1000 versions for each state machine. You must manually delete unused versions using the DeleteStateMachineVersion API action.<br>`PublishStateMachineVersion` is an idempotent API. It doesn't create a duplicate state machine version if it already exists for the current revision. Step Functions bases `PublishStateMachineVersion`'s idempotency check on the `stateMachineArn`, `name`, and `revisionId` parameters. Requests with the same parameters return a successful idempotent response. If you don't specify a `revisionId`, Step Functions checks for a previously published version of the state machine's current revision.<br>Related operations:<br>- DeleteStateMachineVersion<br>- ListStateMachineVersions
- HTTP: `POST /` with `X-Amz-Target: AWSStepFunctions.PublishStateMachineVersion`
- CLI: `aws stepfunctions publish-state-machine-version`
- boto3: `publish_state_machine_version` (client `stepfunctions`)
- IAM actions: `states:PublishStateMachineVersion`
- Idempotent

Request (`PublishStateMachineVersionInput`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `stateMachineArn` | string | yes | length 1..256 | The Amazon Resource Name (ARN) of the state machine. |
| `revisionId` | string | no |  | Only publish the state machine version if the current state machine's revision ID matches the specified ID.<br>Use this option to avoid publishing a version if the state machine changed since you last updated it. If the specified revision ID doesn't match the state machine's current revision ID, the API returns `ConflictException`.<br>Note:<br>To specify an initial revision ID for a state machine with no revision ID assigned, specify the string `INITIAL` for the `revisionId` parameter. For example, you can specify a `revisionID` of `INITIAL` when you create a state machine using the CreateStateMachine API action. |
| `description` | string | no | length 0..256; sensitive | An optional description of the state machine version. |

Response (`PublishStateMachineVersionOutput`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `creationDate` | timestamp |  | The date the version was created. |
| `stateMachineVersionArn` | string | length 1..256 | The Amazon Resource Name (ARN) (ARN) that identifies the state machine version. |

Errors: [`ConflictException`](shapes-1.md#conflictexception), [`InvalidArn`](shapes-1.md#invalidarn), [`ServiceQuotaExceededException`](shapes-1.md#servicequotaexceededexception), [`StateMachineDeleting`](shapes-1.md#statemachinedeleting), [`StateMachineDoesNotExist`](shapes-1.md#statemachinedoesnotexist), [`ValidationException`](shapes-1.md#validationexception)

### `RedriveExecution`

- Restarts unsuccessful executions of Standard workflows that didn't complete successfully in the last 14 days. These include failed, aborted, or timed out executions. When you [redrive](https://docs.aws.amazon.com/step-functions/latest/dg/redrive-executions.html) an execution, it continues the failed execution from the unsuccessful step and uses the same input. Step Functions preserves the results and execution history of the successful steps, and doesn't rerun these steps when you redrive an execution. Redriven executions use the same state machine definition and execution ARN as the original execution attempt.<br>For workflows that include an [Inline Map](https://docs.aws.amazon.com/step-functions/latest/dg/amazon-states-language-map-state.html) or [Parallel](https://docs.aws.amazon.com/step-functions/latest/dg/amazon-states-language-parallel-state.html) state, `RedriveExecution` API action reschedules and redrives only the iterations and branches that failed or aborted.<br>To redrive a workflow that includes a Distributed Map state whose Map Run failed, you must redrive the [parent workflow](https://docs.aws.amazon.com/step-functions/latest/dg/use-dist-map-orchestrate-large-scale-parallel-workloads.html#dist-map-orchestrate-parallel-workloads-key-terms). The parent workflow redrives all the unsuccessful states, including a failed Map Run. If a Map Run was not started in the original execution attempt, the redriven parent workflow starts the Map Run.<br>Note:<br>This API action is not supported by `EXPRESS` state machines.<br>However, you can restart the unsuccessful executions of Express child workflows in a Distributed Map by redriving its Map Run. When you redrive a Map Run, the Express child workflows are rerun using the StartExecution API action. For more information, see [Redriving Map Runs](https://docs.aws.amazon.com/step-functions/latest/dg/redrive-map-run.html).<br>You can redrive executions if your original execution meets the following conditions:<br>- The execution status isn't `SUCCEEDED`.<br>- Your workflow execution has not exceeded the redrivable period of 14 days. Redrivable period refers to the time during which you can redrive a given execution. This period starts from the day a state machine completes its execution.<br>- The workflow execution has not exceeded the maximum open time of one year. For more information about state machine quotas, see [Quotas related to state machine executions](https://docs.aws.amazon.com/step-functions/latest/dg/limits-overview.html#service-limits-state-machine-executions).<br>- The execution event history count is less than 24,999. Redriven executions append their event history to the existing event history. Make sure your workflow execution contains less than 24,999 events to accommodate the `ExecutionRedriven` history event and at least one other history event.
- HTTP: `POST /` with `X-Amz-Target: AWSStepFunctions.RedriveExecution`
- CLI: `aws stepfunctions redrive-execution`
- boto3: `redrive_execution` (client `stepfunctions`)
- IAM actions: `states:RedriveExecution`
- Idempotent

Request (`RedriveExecutionInput`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `executionArn` | string | yes | length 1..256 | The Amazon Resource Name (ARN) of the execution to be redriven. |
| `clientToken` | string | no | length 1..64; pattern `^[!-~]+$` | A unique, case-sensitive identifier that you provide to ensure the idempotency of the request. If you don’t specify a client token, the Amazon Web Services SDK automatically generates a client token and uses it for the request to ensure idempotency. The API will return idempotent responses for the last 10 client tokens used to successfully redrive the execution. These client tokens are valid for up to 15 minutes after they are first used. |

Response (`RedriveExecutionOutput`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `redriveDate` | timestamp |  | The date the execution was last redriven. |

Errors: [`ExecutionDoesNotExist`](shapes-1.md#executiondoesnotexist), [`ExecutionLimitExceeded`](shapes-1.md#executionlimitexceeded), [`ExecutionNotRedrivable`](shapes-1.md#executionnotredrivable), [`InvalidArn`](shapes-1.md#invalidarn), [`ValidationException`](shapes-1.md#validationexception)

### `SendTaskFailure`

- Used by activity workers, Task states using the [callback](https://docs.aws.amazon.com/step-functions/latest/dg/connect-to-resource.html#connect-wait-token) pattern, and optionally Task states using the [job run](https://docs.aws.amazon.com/step-functions/latest/dg/connect-to-resource.html#connect-sync) pattern to report that the task identified by the `taskToken` failed.<br>For an execution with encryption enabled, Step Functions will encrypt the error and cause fields using the KMS key for the execution role.<br>A caller can mark a task as fail without using any KMS permissions in the execution role if the caller provides a null value for both `error` and `cause` fields because no data needs to be encrypted.
- HTTP: `POST /` with `X-Amz-Target: AWSStepFunctions.SendTaskFailure`
- CLI: `aws stepfunctions send-task-failure`
- boto3: `send_task_failure` (client `stepfunctions`)
- IAM actions: `states:SendTaskFailure`

Request (`SendTaskFailureInput`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `taskToken` | string | yes | length 1..2048; sensitive | The token that represents this task. Task tokens are generated by Step Functions when tasks are assigned to a worker, or in the [context object](https://docs.aws.amazon.com/step-functions/latest/dg/input-output-contextobject.html) when a workflow enters a task state. See GetActivityTaskOutput$taskToken. |
| `error` | string | no | length 0..256; sensitive | The error code of the failure. |
| `cause` | string | no | length 0..32768; sensitive | A more detailed explanation of the cause of the failure. |

Response (`SendTaskFailureOutput`):

(no members)

Errors: [`InvalidToken`](shapes-1.md#invalidtoken), [`KmsAccessDeniedException`](shapes-1.md#kmsaccessdeniedexception), [`KmsInvalidStateException`](shapes-1.md#kmsinvalidstateexception), [`KmsThrottlingException`](shapes-1.md#kmsthrottlingexception), [`TaskDoesNotExist`](shapes-1.md#taskdoesnotexist), [`TaskTimedOut`](shapes-1.md#tasktimedout)

### `SendTaskHeartbeat`

- Used by activity workers and Task states using the [callback](https://docs.aws.amazon.com/step-functions/latest/dg/connect-to-resource.html#connect-wait-token) pattern, and optionally Task states using the [job run](https://docs.aws.amazon.com/step-functions/latest/dg/connect-to-resource.html#connect-sync) pattern to report to Step Functions that the task represented by the specified `taskToken` is still making progress. This action resets the `Heartbeat` clock. The `Heartbeat` threshold is specified in the state machine's Amazon States Language definition (`HeartbeatSeconds`). This action does not in itself create an event in the execution history. However, if the task times out, the execution history contains an `ActivityTimedOut` entry for activities, or a `TaskTimedOut` entry for tasks using the [job run](https://docs.aws.amazon.com/step-functions/latest/dg/connect-to-resource.html#connect-sync) or [callback](https://docs.aws.amazon.com/step-functions/latest/dg/connect-to-resource.html#connect-wait-token) pattern.<br>Note:<br>The `Timeout` of a task, defined in the state machine's Amazon States Language definition, is its maximum allowed duration, regardless of the number of SendTaskHeartbeat requests received. Use `HeartbeatSeconds` to configure the timeout interval for heartbeats.
- HTTP: `POST /` with `X-Amz-Target: AWSStepFunctions.SendTaskHeartbeat`
- CLI: `aws stepfunctions send-task-heartbeat`
- boto3: `send_task_heartbeat` (client `stepfunctions`)
- IAM actions: `states:SendTaskHeartbeat`

Request (`SendTaskHeartbeatInput`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `taskToken` | string | yes | length 1..2048; sensitive | The token that represents this task. Task tokens are generated by Step Functions when tasks are assigned to a worker, or in the [context object](https://docs.aws.amazon.com/step-functions/latest/dg/input-output-contextobject.html) when a workflow enters a task state. See GetActivityTaskOutput$taskToken. |

Response (`SendTaskHeartbeatOutput`):

(no members)

Errors: [`InvalidToken`](shapes-1.md#invalidtoken), [`TaskDoesNotExist`](shapes-1.md#taskdoesnotexist), [`TaskTimedOut`](shapes-1.md#tasktimedout)

### `SendTaskSuccess`

- Used by activity workers, Task states using the [callback](https://docs.aws.amazon.com/step-functions/latest/dg/connect-to-resource.html#connect-wait-token) pattern, and optionally Task states using the [job run](https://docs.aws.amazon.com/step-functions/latest/dg/connect-to-resource.html#connect-sync) pattern to report that the task identified by the `taskToken` completed successfully.
- HTTP: `POST /` with `X-Amz-Target: AWSStepFunctions.SendTaskSuccess`
- CLI: `aws stepfunctions send-task-success`
- boto3: `send_task_success` (client `stepfunctions`)
- IAM actions: `states:SendTaskSuccess`

Request (`SendTaskSuccessInput`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `taskToken` | string | yes | length 1..2048; sensitive | The token that represents this task. Task tokens are generated by Step Functions when tasks are assigned to a worker, or in the [context object](https://docs.aws.amazon.com/step-functions/latest/dg/input-output-contextobject.html) when a workflow enters a task state. See GetActivityTaskOutput$taskToken. |
| `output` | string | yes | length 0..262144; sensitive | The JSON output of the task. Length constraints apply to the payload size, and are expressed as bytes in UTF-8 encoding. |

Response (`SendTaskSuccessOutput`):

(no members)

Errors: [`InvalidOutput`](shapes-1.md#invalidoutput), [`InvalidToken`](shapes-1.md#invalidtoken), [`KmsAccessDeniedException`](shapes-1.md#kmsaccessdeniedexception), [`KmsInvalidStateException`](shapes-1.md#kmsinvalidstateexception), [`KmsThrottlingException`](shapes-1.md#kmsthrottlingexception), [`TaskDoesNotExist`](shapes-1.md#taskdoesnotexist), [`TaskTimedOut`](shapes-1.md#tasktimedout)

### `StartExecution`

- Starts a state machine execution.<br>A qualified state machine ARN can either refer to a Distributed Map state defined within a state machine, a version ARN, or an alias ARN.<br>The following are some examples of qualified and unqualified state machine ARNs:<br>- The following qualified state machine ARN refers to a Distributed Map state with a label `mapStateLabel` in a state machine named `myStateMachine`.<br>`arn:partition:states:region:account-id:stateMachine:myStateMachine/mapStateLabel`<br>Note:<br>If you provide a qualified state machine ARN that refers to a Distributed Map state, the request fails with `ValidationException`.<br>- The following qualified state machine ARN refers to an alias named `PROD`.<br>`arn:<partition>:states:<region>:<account-id>:stateMachine:<myStateMachine:PROD>`<br>Note:<br>If you provide a qualified state machine ARN that refers to a version ARN or an alias ARN, the request starts execution for that version or alias.<br>- The following unqualified state machine ARN refers to a state machine named `myStateMachine`.<br>`arn:<partition>:states:<region>:<account-id>:stateMachine:<myStateMachine>`<br>If you start an execution with an unqualified state machine ARN, Step Functions uses the latest revision of the state machine for the execution.<br>To start executions of a state machine [version](https://docs.aws.amazon.com/step-functions/latest/dg/concepts-state-machine-version.html), call `StartExecution` and provide the version ARN or the ARN of an [alias](https://docs.aws.amazon.com/step-functions/latest/dg/concepts-state-machine-alias.html) that points to the version.<br>Note:<br>`StartExecution` is idempotent for `STANDARD` workflows. For a `STANDARD` workflow, if you call `StartExecution` with the same name and input as a running execution, the call succeeds and return the same response as the original request. If the execution is closed or if the input is different, it returns a `400 ExecutionAlreadyExists` error. You can reuse the name 90 days after it closes.<br>`StartExecution` isn't idempotent for `EXPRESS` workflows.
- HTTP: `POST /` with `X-Amz-Target: AWSStepFunctions.StartExecution`
- CLI: `aws stepfunctions start-execution`
- boto3: `start_execution` (client `stepfunctions`)
- IAM actions: `states:DescribeExecution`, `states:StartExecution`
- Idempotent

Request (`StartExecutionInput`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `stateMachineArn` | string | yes | length 1..256 | The Amazon Resource Name (ARN) of the state machine to execute.<br>The `stateMachineArn` parameter accepts one of the following inputs:<br>- An unqualified state machine ARN – Refers to a state machine ARN that isn't qualified with a version or alias ARN. The following is an example of an unqualified state machine ARN.<br>`arn:<partition>:states:<region>:<account-id>:stateMachine:<myStateMachine>`<br>Step Functions doesn't associate state machine executions that you start with an unqualified ARN with a version. This is true even if that version uses the same revision that the execution used.<br>- A state machine version ARN – Refers to a version ARN, which is a combination of state machine ARN and the version number separated by a colon (:). The following is an example of the ARN for version 10.<br>`arn:<partition>:states:<region>:<account-id>:stateMachine:<myStateMachine>:10`<br>Step Functions doesn't associate executions that you start with a version ARN with any aliases that point to that version.<br>- A state machine alias ARN – Refers to an alias ARN, which is a combination of state machine ARN and the alias name separated by a colon (:). The following is an example of the ARN for an alias named `PROD`.<br>`arn:<partition>:states:<region>:<account-id>:stateMachine:<myStateMachine:PROD>`<br>Step Functions associates executions that you start with an alias ARN with that alias and the state machine version used for that execution. |
| `name` | string | no | length 1..80 | Optional name of the execution. For STANDARD workflows, this name must be unique for your Amazon Web Services account, region, and state machine. If a previous execution with the same name exists, you can reuse the name 90 days after it closes. For EXPRESS workflows, execution names can be reused immediately. For more information, see [Limits Related to State Machine Executions](https://docs.aws.amazon.com/step-functions/latest/dg/limits.html#service-limits-state-machine-executions) in the Step Functions Developer Guide.<br>If you don't provide a name for the execution, Step Functions automatically generates a universally unique identifier (UUID) as the execution name.<br>A name must not contain:<br>- white space<br>- brackets `< > { } [ ]`<br>- wildcard characters `? *`<br>- special characters `` " # % \ ^ \| ~ ` $ & , ; : / ``<br>- control characters (`U+0000-001F`, `U+007F-009F`, `U+FFFE-FFFF`)<br>- surrogates (`U+D800-DFFF`)<br>- invalid characters (`U+10FFFF`)<br>To enable logging with CloudWatch Logs, the name should only contain 0-9, A-Z, a-z, - and \_. |
| `input` | string | no | length 0..262144; sensitive | The string that contains the JSON input data for the execution, for example:<br>`"{\"first_name\" : \"Alejandro\"}"`<br>Note:<br>If you don't include any JSON input data, you still must include the two braces, for example: `"{}"`<br>Length constraints apply to the payload size, and are expressed as bytes in UTF-8 encoding. |
| `traceHeader` | string | no | length 0..256; pattern `^\p{ASCII}*$` | Passes the X-Ray trace header. The trace header can also be passed in the request payload.<br>Note:<br>For X-Ray traces, all Amazon Web Services services use the `X-Amzn-Trace-Id` header from the HTTP request. Using the header is the preferred mechanism to identify a trace. `StartExecution` and `StartSyncExecution` API operations can also use `traceHeader` from the body of the request payload. If both sources are provided, Step Functions will use the header value (preferred) over the value in the request body. |

Response (`StartExecutionOutput`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `executionArn` | string | length 1..256 | The Amazon Resource Name (ARN) that identifies the execution. |
| `startDate` | timestamp |  | The date the execution is started. |

Errors: [`ExecutionAlreadyExists`](shapes-1.md#executionalreadyexists), [`ExecutionLimitExceeded`](shapes-1.md#executionlimitexceeded), [`InvalidArn`](shapes-1.md#invalidarn), [`InvalidExecutionInput`](shapes-1.md#invalidexecutioninput), [`InvalidName`](shapes-1.md#invalidname), [`KmsAccessDeniedException`](shapes-1.md#kmsaccessdeniedexception), [`KmsInvalidStateException`](shapes-1.md#kmsinvalidstateexception), [`KmsThrottlingException`](shapes-1.md#kmsthrottlingexception), [`StateMachineDeleting`](shapes-1.md#statemachinedeleting), [`StateMachineDoesNotExist`](shapes-1.md#statemachinedoesnotexist), [`ValidationException`](shapes-1.md#validationexception)

### `StartSyncExecution`

- Starts a Synchronous Express state machine execution. `StartSyncExecution` is not available for `STANDARD` workflows.<br>Note:<br>`StartSyncExecution` will return a `200 OK` response, even if your execution fails, because the status code in the API response doesn't reflect function errors. Error codes are reserved for errors that prevent your execution from running, such as permissions errors, limit errors, or issues with your state machine code and configuration.
- HTTP: `POST /` with `X-Amz-Target: AWSStepFunctions.StartSyncExecution`
- CLI: `aws stepfunctions start-sync-execution`
- boto3: `start_sync_execution` (client `stepfunctions`)
- IAM actions: `states:StartSyncExecution`

Request (`StartSyncExecutionInput`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `stateMachineArn` | string | yes | length 1..256 | The Amazon Resource Name (ARN) of the state machine to execute. |
| `name` | string | no | length 1..80 | The name of the execution. |
| `input` | string | no | length 0..262144; sensitive | The string that contains the JSON input data for the execution, for example:<br>`"{\"first_name\" : \"Alejandro\"}"`<br>Note:<br>If you don't include any JSON input data, you still must include the two braces, for example: `"{}"`<br>Length constraints apply to the payload size, and are expressed as bytes in UTF-8 encoding. |
| `traceHeader` | string | no | length 0..256; pattern `^\p{ASCII}*$` | Passes the X-Ray trace header. The trace header can also be passed in the request payload.<br>Note:<br>For X-Ray traces, all Amazon Web Services services use the `X-Amzn-Trace-Id` header from the HTTP request. Using the header is the preferred mechanism to identify a trace. `StartExecution` and `StartSyncExecution` API operations can also use `traceHeader` from the body of the request payload. If both sources are provided, Step Functions will use the header value (preferred) over the value in the request body. |
| `includedData` | [IncludedData](shapes-1.md#includeddata) | no |  | If your state machine definition is encrypted with a KMS key, callers must have `kms:Decrypt` permission to decrypt the definition. Alternatively, you can call the API with `includedData = METADATA_ONLY` to get a successful response without the encrypted definition. |

Response (`StartSyncExecutionOutput`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `executionArn` | string | length 1..256 | The Amazon Resource Name (ARN) that identifies the execution. |
| `stateMachineArn` | string | length 1..256 | The Amazon Resource Name (ARN) that identifies the state machine. |
| `name` | string | length 1..80 | The name of the execution. |
| `startDate` | timestamp |  | The date the execution is started. |
| `stopDate` | timestamp |  | If the execution has already ended, the date the execution stopped. |
| `status` | [SyncExecutionStatus](shapes-1.md#syncexecutionstatus) |  | The current status of the execution. |
| `error` | string | length 0..256; sensitive | The error code of the failure. |
| `cause` | string | length 0..32768; sensitive | A more detailed explanation of the cause of the failure. |
| `input` | string | length 0..262144; sensitive | The string that contains the JSON input data of the execution. Length constraints apply to the payload size, and are expressed as bytes in UTF-8 encoding. |
| `inputDetails` | [CloudWatchEventsExecutionDataDetails](shapes-1.md#cloudwatcheventsexecutiondatadetails) |  |  |
| `output` | string | length 0..262144; sensitive | The JSON output data of the execution. Length constraints apply to the payload size, and are expressed as bytes in UTF-8 encoding.<br>Note:<br>This field is set only if the execution succeeds. If the execution fails, this field is null. |
| `outputDetails` | [CloudWatchEventsExecutionDataDetails](shapes-1.md#cloudwatcheventsexecutiondatadetails) |  |  |
| `traceHeader` | string | length 0..256; pattern `^\p{ASCII}*$` | The X-Ray trace header that was passed to the execution.<br>Note:<br>For X-Ray traces, all Amazon Web Services services use the `X-Amzn-Trace-Id` header from the HTTP request. Using the header is the preferred mechanism to identify a trace. `StartExecution` and `StartSyncExecution` API operations can also use `traceHeader` from the body of the request payload. If both sources are provided, Step Functions will use the header value (preferred) over the value in the request body. |
| `billingDetails` | [BillingDetails](shapes-1.md#billingdetails) |  | An object that describes workflow billing details, including billed duration and memory use. |

Errors: [`InvalidArn`](shapes-1.md#invalidarn), [`InvalidExecutionInput`](shapes-1.md#invalidexecutioninput), [`InvalidName`](shapes-1.md#invalidname), [`KmsAccessDeniedException`](shapes-1.md#kmsaccessdeniedexception), [`KmsInvalidStateException`](shapes-1.md#kmsinvalidstateexception), [`KmsThrottlingException`](shapes-1.md#kmsthrottlingexception), [`StateMachineDeleting`](shapes-1.md#statemachinedeleting), [`StateMachineDoesNotExist`](shapes-1.md#statemachinedoesnotexist), [`StateMachineTypeNotSupported`](shapes-1.md#statemachinetypenotsupported)

### `StopExecution`

- Stops an execution.<br>This API action is not supported by `EXPRESS` state machines.<br>For an execution with encryption enabled, Step Functions will encrypt the error and cause fields using the KMS key for the execution role.<br>A caller can stop an execution without using any KMS permissions in the execution role if the caller provides a null value for both `error` and `cause` fields because no data needs to be encrypted.
- HTTP: `POST /` with `X-Amz-Target: AWSStepFunctions.StopExecution`
- CLI: `aws stepfunctions stop-execution`
- boto3: `stop_execution` (client `stepfunctions`)
- IAM actions: `states:StopExecution`

Request (`StopExecutionInput`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `executionArn` | string | yes | length 1..256 | The Amazon Resource Name (ARN) of the execution to stop. |
| `error` | string | no | length 0..256; sensitive | The error code of the failure. |
| `cause` | string | no | length 0..32768; sensitive | A more detailed explanation of the cause of the failure. |

Response (`StopExecutionOutput`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `stopDate` | timestamp |  | The date the execution is stopped. |

Errors: [`ExecutionDoesNotExist`](shapes-1.md#executiondoesnotexist), [`InvalidArn`](shapes-1.md#invalidarn), [`KmsAccessDeniedException`](shapes-1.md#kmsaccessdeniedexception), [`KmsInvalidStateException`](shapes-1.md#kmsinvalidstateexception), [`KmsThrottlingException`](shapes-1.md#kmsthrottlingexception), [`ValidationException`](shapes-1.md#validationexception)

### `TagResource`

- Add a tag to a Step Functions resource.<br>An array of key-value pairs. For more information, see [Using Cost Allocation Tags](https://docs.aws.amazon.com/awsaccountbilling/latest/aboutv2/cost-alloc-tags.html) in the Amazon Web Services Billing and Cost Management User Guide, and [Controlling Access Using IAM Tags](https://docs.aws.amazon.com/IAM/latest/UserGuide/access_iam-tags.html).<br>Tags may only contain Unicode letters, digits, white space, or these symbols: `_ . : / = + - @`.
- HTTP: `POST /` with `X-Amz-Target: AWSStepFunctions.TagResource`
- CLI: `aws stepfunctions tag-resource`
- boto3: `tag_resource` (client `stepfunctions`)
- IAM actions: `states:TagResource`

Request (`TagResourceInput`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `resourceArn` | string | yes | length 1..256 | The Amazon Resource Name (ARN) for the Step Functions state machine or activity. |
| `tags` | list<[Tag](shapes-1.md#tag)> | yes |  | The list of tags to add to a resource.<br>Tags may only contain Unicode letters, digits, white space, or these symbols: `_ . : / = + - @`. |

Response (`TagResourceOutput`):

(no members)

Errors: [`InvalidArn`](shapes-1.md#invalidarn), [`ResourceNotFound`](shapes-1.md#resourcenotfound), [`TooManyTags`](shapes-1.md#toomanytags)

### `TestState`

- Accepts the definition of a single state and executes it. You can test a state without creating a state machine or updating an existing state machine. Using this API, you can test the following:<br>- A state's [input and output processing](https://docs.aws.amazon.com/step-functions/latest/dg/test-state-isolation.html#test-state-input-output-dataflow) data flow<br>- An [Amazon Web Services service integration](https://docs.aws.amazon.com/step-functions/latest/dg/connect-to-services.html) request and response<br>- An [HTTP Task](https://docs.aws.amazon.com/step-functions/latest/dg/call-https-apis.html) request and response<br>You can call this API on only one state at a time. The states that you can test include the following:<br>- [All Task types](https://docs.aws.amazon.com/step-functions/latest/dg/amazon-states-language-task-state.html#task-types) except [Activity](https://docs.aws.amazon.com/step-functions/latest/dg/concepts-activities.html)<br>- [Pass](https://docs.aws.amazon.com/step-functions/latest/dg/amazon-states-language-pass-state.html)<br>- [Wait](https://docs.aws.amazon.com/step-functions/latest/dg/amazon-states-language-wait-state.html)<br>- [Choice](https://docs.aws.amazon.com/step-functions/latest/dg/amazon-states-language-choice-state.html)<br>- [Succeed](https://docs.aws.amazon.com/step-functions/latest/dg/amazon-states-language-succeed-state.html)<br>- [Fail](https://docs.aws.amazon.com/step-functions/latest/dg/amazon-states-language-fail-state.html)<br>The `TestState` API assumes an IAM role which must contain the required IAM permissions for the resources your state is accessing. For information about the permissions a state might need, see [IAM permissions to test a state](https://docs.aws.amazon.com/step-functions/latest/dg/test-state-isolation.html#test-state-permissions).<br>The `TestState` API can run for up to five minutes. If the execution of a state exceeds this duration, it fails with the `States.Timeout` error.<br>`TestState` only supports the following when a mock is specified: [Activity tasks](https://docs.aws.amazon.com/step-functions/latest/dg/concepts-activities.html), `.sync` or `.waitForTaskToken` [service integration patterns](https://docs.aws.amazon.com/step-functions/latest/dg/connect-to-resource.html), [Parallel](https://docs.aws.amazon.com/step-functions/latest/dg/amazon-states-language-parallel-state.html), or [Map](https://docs.aws.amazon.com/step-functions/latest/dg/amazon-states-language-map-state.html) states.
- HTTP: `POST /` with `X-Amz-Target: AWSStepFunctions.TestState`
- CLI: `aws stepfunctions test-state`
- boto3: `test_state` (client `stepfunctions`)
- IAM actions: `states:RevealSecrets`, `states:TestState`, `iam:PassRole`

Request (`TestStateInput`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `definition` | string | yes | length 1..1048576; sensitive | The [Amazon States Language](https://docs.aws.amazon.com/step-functions/latest/dg/concepts-amazon-states-language.html) (ASL) definition of the state or state machine. |
| `roleArn` | string | no | length 1..256 | The Amazon Resource Name (ARN) of the execution role with the required IAM permissions for the state. |
| `input` | string | no | length 0..262144; sensitive | A string that contains the JSON input data for the state. |
| `inspectionLevel` | [InspectionLevel](shapes-1.md#inspectionlevel) | no |  | Determines the values to return when a state is tested. You can specify one of the following types:<br>- `INFO`: Shows the final state output. By default, Step Functions sets `inspectionLevel` to `INFO` if you don't specify a level.<br>- `DEBUG`: Shows the final state output along with the input and output data processing result.<br>- `TRACE`: Shows the HTTP request and response for an HTTP Task. This level also shows the final state output along with the input and output data processing result.<br>Each of these levels also provide information about the status of the state execution and the next state to transition to. |
| `revealSecrets` | boolean | no | model default `false` | Specifies whether or not to include secret information in the test result. For HTTP Tasks, a secret includes the data that an EventBridge connection adds to modify the HTTP request headers, query parameters, and body. Step Functions doesn't omit any information included in the state definition or the HTTP response.<br>If you set `revealSecrets` to `true`, you must make sure that the IAM user that calls the `TestState` API has permission for the `states:RevealSecrets` action. For an example of IAM policy that sets the `states:RevealSecrets` permission, see [IAM permissions to test a state](https://docs.aws.amazon.com/step-functions/latest/dg/test-state-isolation.html#test-state-permissions). Without this permission, Step Functions throws an access denied error.<br>By default, `revealSecrets` is set to `false`. |
| `variables` | string | no | length 0..262144; sensitive | JSON object literal that sets variables used in the state under test. Object keys are the variable names and values are the variable values. |
| `stateName` | string | no | length 1..80; sensitive | Denotes the particular state within a state machine definition to be tested. If this field is specified, the `definition` must contain a fully-formed state machine definition. |
| `mock` | [MockInput](shapes-1.md#mockinput) | no |  | Defines a mocked result or error for the state under test.<br>A mock can only be specified for Task, Map, or Parallel states. If it is specified for another state type, an exception will be thrown. |
| `context` | string | no | length 0..262144; sensitive | A JSON string representing a valid Context object for the state under test. This field may only be specified if a mock is specified in the same request. |
| `stateConfiguration` | [TestStateConfiguration](shapes-1.md#teststateconfiguration) | no |  | Contains configurations for the state under test. |

Response (`TestStateOutput`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `output` | string | length 0..262144; sensitive | The JSON output data of the state. Length constraints apply to the payload size, and are expressed as bytes in UTF-8 encoding. |
| `error` | string | length 0..256; sensitive | The error returned when the execution of a state fails. |
| `cause` | string | length 0..32768; sensitive | A detailed explanation of the cause for the error when the execution of a state fails. |
| `inspectionData` | [InspectionData](shapes-1.md#inspectiondata) | sensitive | Returns additional details about the state's execution, including its input and output data processing flow, and HTTP request and response information. The `inspectionLevel` request parameter specifies which details are returned. |
| `nextState` | string | length 1..80 | The name of the next state to transition to. If you haven't defined a next state in your definition or if the execution of the state fails, this field doesn't contain a value. |
| `status` | [TestExecutionStatus](shapes-1.md#testexecutionstatus) |  | The execution status of the state. |

Errors: [`InvalidArn`](shapes-1.md#invalidarn), [`InvalidDefinition`](shapes-1.md#invaliddefinition), [`InvalidExecutionInput`](shapes-1.md#invalidexecutioninput), [`ValidationException`](shapes-1.md#validationexception)

### `UntagResource`

- Remove a tag from a Step Functions resource
- HTTP: `POST /` with `X-Amz-Target: AWSStepFunctions.UntagResource`
- CLI: `aws stepfunctions untag-resource`
- boto3: `untag_resource` (client `stepfunctions`)
- IAM actions: `states:UntagResource`

Request (`UntagResourceInput`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `resourceArn` | string | yes | length 1..256 | The Amazon Resource Name (ARN) for the Step Functions state machine or activity. |
| `tagKeys` | list<string> | yes |  | The list of tags to remove from the resource. |

Response (`UntagResourceOutput`):

(no members)

Errors: [`InvalidArn`](shapes-1.md#invalidarn), [`ResourceNotFound`](shapes-1.md#resourcenotfound)

### `UpdateMapRun`

- Updates an in-progress Map Run's configuration to include changes to the settings that control maximum concurrency and Map Run failure.
- HTTP: `POST /` with `X-Amz-Target: AWSStepFunctions.UpdateMapRun`
- CLI: `aws stepfunctions update-map-run`
- boto3: `update_map_run` (client `stepfunctions`)
- IAM actions: `states:UpdateMapRun`

Request (`UpdateMapRunInput`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `mapRunArn` | string | yes | length 1..2000 | The Amazon Resource Name (ARN) of a Map Run. |
| `maxConcurrency` | integer | no | range 0.. | The maximum number of child workflow executions that can be specified to run in parallel for the Map Run at the same time. |
| `toleratedFailurePercentage` | float | no | range 0..100 | The maximum percentage of failed items before the Map Run fails. |
| `toleratedFailureCount` | long | no | range 0.. | The maximum number of failed items before the Map Run fails. |

Response (`UpdateMapRunOutput`):

(no members)

Errors: [`InvalidArn`](shapes-1.md#invalidarn), [`ResourceNotFound`](shapes-1.md#resourcenotfound), [`ValidationException`](shapes-1.md#validationexception)

### `UpdateStateMachine`

- Updates an existing state machine by modifying its `definition`, `roleArn`, `loggingConfiguration`, or `EncryptionConfiguration`. Running executions will continue to use the previous `definition` and `roleArn`. You must include at least one of `definition` or `roleArn` or you will receive a `MissingRequiredParameter` error.<br>A qualified state machine ARN refers to a Distributed Map state defined within a state machine. For example, the qualified state machine ARN `arn:partition:states:region:account-id:stateMachine:stateMachineName/mapStateLabel` refers to a Distributed Map state with a label `mapStateLabel` in the state machine named `stateMachineName`.<br>A qualified state machine ARN can either refer to a Distributed Map state defined within a state machine, a version ARN, or an alias ARN.<br>The following are some examples of qualified and unqualified state machine ARNs:<br>- The following qualified state machine ARN refers to a Distributed Map state with a label `mapStateLabel` in a state machine named `myStateMachine`.<br>`arn:partition:states:region:account-id:stateMachine:myStateMachine/mapStateLabel`<br>Note:<br>If you provide a qualified state machine ARN that refers to a Distributed Map state, the request fails with `ValidationException`.<br>- The following qualified state machine ARN refers to an alias named `PROD`.<br>`arn:<partition>:states:<region>:<account-id>:stateMachine:<myStateMachine:PROD>`<br>Note:<br>If you provide a qualified state machine ARN that refers to a version ARN or an alias ARN, the request starts execution for that version or alias.<br>- The following unqualified state machine ARN refers to a state machine named `myStateMachine`.<br>`arn:<partition>:states:<region>:<account-id>:stateMachine:<myStateMachine>`<br>After you update your state machine, you can set the `publish` parameter to `true` in the same action to publish a new [version](https://docs.aws.amazon.com/step-functions/latest/dg/concepts-state-machine-version.html). This way, you can opt-in to strict versioning of your state machine.<br>Note:<br>Step Functions assigns monotonically increasing integers for state machine versions, starting at version number 1.<br>Note:<br>All `StartExecution` calls within a few seconds use the updated `definition` and `roleArn`. Executions started immediately after you call `UpdateStateMachine` may use the previous state machine `definition` and `roleArn`.
- HTTP: `POST /` with `X-Amz-Target: AWSStepFunctions.UpdateStateMachine`
- CLI: `aws stepfunctions update-state-machine`
- boto3: `update_state_machine` (client `stepfunctions`)
- IAM actions: `states:PublishStateMachineVersion`, `states:UpdateStateMachine`, `iam:PassRole`
- Idempotent

Request (`UpdateStateMachineInput`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `stateMachineArn` | string | yes | length 1..256 | The Amazon Resource Name (ARN) of the state machine. |
| `definition` | string | no | length 1..1048576; sensitive | The Amazon States Language definition of the state machine. See [Amazon States Language](https://docs.aws.amazon.com/step-functions/latest/dg/concepts-amazon-states-language.html). |
| `roleArn` | string | no | length 1..256 | The Amazon Resource Name (ARN) of the IAM role of the state machine. |
| `loggingConfiguration` | [LoggingConfiguration](shapes-1.md#loggingconfiguration) | no |  | Use the `LoggingConfiguration` data type to set CloudWatch Logs options. |
| `tracingConfiguration` | [TracingConfiguration](shapes-1.md#tracingconfiguration) | no |  | Selects whether X-Ray tracing is enabled. |
| `publish` | boolean | no | model default `false` | Specifies whether the state machine version is published. The default is `false`. To publish a version after updating the state machine, set `publish` to `true`. |
| `versionDescription` | string | no | length 0..256; sensitive | An optional description of the state machine version to publish.<br>You can only specify the `versionDescription` parameter if you've set `publish` to `true`. |
| `encryptionConfiguration` | [EncryptionConfiguration](shapes-1.md#encryptionconfiguration) | no |  | Settings to configure server-side encryption. |

Response (`UpdateStateMachineOutput`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `updateDate` | timestamp |  | The date and time the state machine was updated. |
| `revisionId` | string |  | The revision identifier for the updated state machine. |
| `stateMachineVersionArn` | string | length 1..256 | The Amazon Resource Name (ARN) of the published state machine version.<br>If the `publish` parameter isn't set to `true`, this field returns null. |

Errors: [`ConflictException`](shapes-1.md#conflictexception), [`InvalidArn`](shapes-1.md#invalidarn), [`InvalidDefinition`](shapes-1.md#invaliddefinition), [`InvalidEncryptionConfiguration`](shapes-1.md#invalidencryptionconfiguration), [`InvalidLoggingConfiguration`](shapes-1.md#invalidloggingconfiguration), [`InvalidTracingConfiguration`](shapes-1.md#invalidtracingconfiguration), [`KmsAccessDeniedException`](shapes-1.md#kmsaccessdeniedexception), [`KmsThrottlingException`](shapes-1.md#kmsthrottlingexception), [`MissingRequiredParameter`](shapes-1.md#missingrequiredparameter), [`ServiceQuotaExceededException`](shapes-1.md#servicequotaexceededexception), [`StateMachineDeleting`](shapes-1.md#statemachinedeleting), [`StateMachineDoesNotExist`](shapes-1.md#statemachinedoesnotexist), [`ValidationException`](shapes-1.md#validationexception)

### `UpdateStateMachineAlias`

- Updates the configuration of an existing state machine [alias](https://docs.aws.amazon.com/step-functions/latest/dg/concepts-state-machine-alias.html) by modifying its `description` or `routingConfiguration`.<br>You must specify at least one of the `description` or `routingConfiguration` parameters to update a state machine alias.<br>Note:<br>`UpdateStateMachineAlias` is an idempotent API. Step Functions bases the idempotency check on the `stateMachineAliasArn`, `description`, and `routingConfiguration` parameters. Requests with the same parameters return an idempotent response.<br>Note:<br>This operation is eventually consistent. All StartExecution requests made within a few seconds use the latest alias configuration. Executions started immediately after calling `UpdateStateMachineAlias` may use the previous routing configuration.<br>Related operations:<br>- CreateStateMachineAlias<br>- DescribeStateMachineAlias<br>- ListStateMachineAliases<br>- DeleteStateMachineAlias
- HTTP: `POST /` with `X-Amz-Target: AWSStepFunctions.UpdateStateMachineAlias`
- CLI: `aws stepfunctions update-state-machine-alias`
- boto3: `update_state_machine_alias` (client `stepfunctions`)
- IAM actions: `states:UpdateStateMachineAlias`

Request (`UpdateStateMachineAliasInput`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `stateMachineAliasArn` | string | yes | length 1..256 | The Amazon Resource Name (ARN) of the state machine alias. |
| `description` | string | no | length 0..256; sensitive | A description of the state machine alias. |
| `routingConfiguration` | list<[RoutingConfigurationListItem](shapes-1.md#routingconfigurationlistitem)> | no | length 1..2 | The routing configuration of the state machine alias.<br>An array of `RoutingConfig` objects that specifies up to two state machine versions that the alias starts executions for. |

Response (`UpdateStateMachineAliasOutput`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `updateDate` | timestamp |  | The date and time the state machine alias was updated. |

Errors: [`ConflictException`](shapes-1.md#conflictexception), [`InvalidArn`](shapes-1.md#invalidarn), [`ResourceNotFound`](shapes-1.md#resourcenotfound), [`StateMachineDeleting`](shapes-1.md#statemachinedeleting), [`ValidationException`](shapes-1.md#validationexception)

### `ValidateStateMachineDefinition`

- Validates the syntax of a state machine definition specified in [Amazon States Language](https://docs.aws.amazon.com/step-functions/latest/dg/concepts-amazon-states-language.html) (ASL), a JSON-based, structured language.<br>You can validate that a state machine definition is correct without creating a state machine resource.<br>Suggested uses for `ValidateStateMachineDefinition`:<br>- Integrate automated checks into your code review or Continuous Integration (CI) process to check state machine definitions before starting deployments.<br>- Run validation from a Git pre-commit hook to verify the definition before committing to your source repository.<br>Validation will look for problems in your state machine definition and return a result and a list of diagnostic elements.<br>The result value will be `OK` when your workflow definition can be successfully created or updated. Note the result can be `OK` even when diagnostic warnings are present in the response. The result value will be `FAIL` when the workflow definition contains errors that would prevent you from creating or updating your state machine.<br>The list of [ValidateStateMachineDefinitionDiagnostic](https://docs.aws.amazon.com/step-functions/latest/apireference/API_ValidateStateMachineDefinitionDiagnostic.html) data elements can contain zero or more WARNING and/or ERROR elements.<br>Note:<br>The ValidateStateMachineDefinition API might add new diagnostics in the future, adjust diagnostic codes, or change the message wording. Your automated processes should only rely on the value of the result field value (OK, FAIL). Do not rely on the exact order, count, or wording of diagnostic messages.
- HTTP: `POST /` with `X-Amz-Target: AWSStepFunctions.ValidateStateMachineDefinition`
- CLI: `aws stepfunctions validate-state-machine-definition`
- boto3: `validate_state_machine_definition` (client `stepfunctions`)
- IAM actions: `states:ValidateStateMachineDefinition`

Request (`ValidateStateMachineDefinitionInput`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `definition` | string | yes | length 1..1048576; sensitive | The Amazon States Language definition of the state machine. For more information, see [Amazon States Language](https://docs.aws.amazon.com/step-functions/latest/dg/concepts-amazon-states-language.html) (ASL). |
| `type` | [StateMachineType](shapes-1.md#statemachinetype) | no |  | The target type of state machine for this definition. The default is `STANDARD`. |
| `severity` | [ValidateStateMachineDefinitionSeverity](shapes-1.md#validatestatemachinedefinitionseverity) | no |  | Minimum level of diagnostics to return. `ERROR` returns only `ERROR` diagnostics, whereas `WARNING` returns both `WARNING` and `ERROR` diagnostics. The default is `ERROR`. |
| `maxResults` | integer | no | range 0..100; model default `0` | The maximum number of diagnostics that are returned per call. The default and maximum value is 100. Setting the value to 0 will also use the default of 100.<br>If the number of diagnostics returned in the response exceeds `maxResults`, the value of the `truncated` field in the response will be set to `true`. |

Response (`ValidateStateMachineDefinitionOutput`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `result` | [ValidateStateMachineDefinitionResultCode](shapes-1.md#validatestatemachinedefinitionresultcode) |  | The result value will be `OK` when no syntax errors are found, or `FAIL` if the workflow definition does not pass verification. |
| `diagnostics` | list<[ValidateStateMachineDefinitionDiagnostic](shapes-1.md#validatestatemachinedefinitiondiagnostic)> |  | An array of diagnostic errors and warnings found during validation of the state machine definition. Since warnings do not prevent deploying your workflow definition, the result value could be `OK` even when warning diagnostics are present in the response. |
| `truncated` | boolean |  | The result value will be `true` if the number of diagnostics found in the workflow definition exceeds `maxResults`. When all diagnostics results are returned, the value will be `false`. |

Errors: [`ValidationException`](shapes-1.md#validationexception)

## Notes

- Source: https://github.com/aws/api-models-aws/blob/5f67801665323ce243c208079783ed895324e99a/models/sfn/service/2016-11-23/sfn-2016-11-23.json (api-models-aws commit `5f67801665323ce243c208079783ed895324e99a`, 2026-11-30). Generated from the Smithy JSON AST; descriptions are the model's `smithy.api#documentation` converted from HTML (paragraphs and list items joined with `<br>`).
- Source: https://docs.aws.amazon.com/service-authorization/latest/reference/list_stepfunctions.html (Service Authorization Reference, retrieved 2026-12-01 as the Markdown twin https://docs.aws.amazon.com/service-authorization/latest/reference/full.md; CC BY-SA 4.0). IAM actions are the "IAM action" entries of the operation in the section "API operations defined by ..."; "not listed" means the documentation does not map the operation.
- Source: https://github.com/boto/botocore/blob/ba3471b9469e977642d72aea8df476b4dd26b2d1/botocore/data/stepfunctions/2016-11-23/service-2.json (botocore 1.44.15: tag object `5fcd9d76a0711fdd02f93b0a402971921fdc2d9d`, commit `ba3471b9469e977642d72aea8df476b4dd26b2d1`; Apache-2.0). boto3 method names are botocore's `xform_name(operation, "_")` for operations present in that file.
- Not published: none for this service. The Service Authorization Reference JSON is used only for a local cross-check (it states no license); it maps no operation that the documentation leaves unmapped.
- Source: https://docs.aws.amazon.com/cli/latest/reference/stepfunctions/index.html (AWS CLI v2 command reference 2.42.7, retrieved 2026-12-01). CLI commands are shown only when the reference lists them.

## Related

- [README](README.md)
