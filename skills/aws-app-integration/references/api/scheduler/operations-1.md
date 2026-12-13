---
source: https://github.com/aws/api-models-aws/blob/5f67801665323ce243c208079783ed895324e99a/models/scheduler/service/2021-06-30/scheduler-2021-06-30.json
---

# Amazon EventBridge Scheduler operations (scheduler)

## Signature / Usage

Operations of `scheduler` (sdkId `Scheduler`, protocol `restJson1`), from the Smithy model. Nested types link to `shapes-N.md`.

Generated example (not in the official docs): the request line of `CreateSchedule`, built from the `smithy.api#http` trait; no values or body.

```http
POST /schedules/{Name} HTTP/1.1
```

## Options / Props

### `CreateSchedule`

- Creates the specified schedule.
- HTTP: `POST /schedules/{Name}` (success 200)
- CLI: `aws scheduler create-schedule`
- boto3: `create_schedule` (client `scheduler`)
- IAM actions: `scheduler:CreateSchedule`, `iam:PassRole`
- Idempotent

Request (`CreateScheduleInput`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `Name` | string | uri | yes | length 1..64; pattern `^[0-9a-zA-Z-_.]+$` | The name of the schedule that you are creating. |
| `GroupName` | string | body | no | length 1..64; pattern `^[0-9a-zA-Z-_.]+$` | The name of the schedule group to associate with this schedule. If you omit this, the default schedule group is used. |
| `ScheduleExpression` | string | body | yes | length 1..256 | The expression that defines when the schedule runs. The following formats are supported.<br>- `at` expression - `at(yyyy-mm-ddThh:mm:ss)`<br>- `rate` expression - `rate(value unit)`<br>- `cron` expression - `cron(fields)`<br>You can use `at` expressions to create one-time schedules that invoke a target once, at the time and in the time zone, that you specify. You can use `rate` and `cron` expressions to create recurring schedules. Rate-based schedules are useful when you want to invoke a target at regular intervals, such as every 15 minutes or every five days. Cron-based schedules are useful when you want to invoke a target periodically at a specific time, such as at 8:00 am (UTC+0) every 1st day of the month.<br>A `cron` expression consists of six fields separated by white spaces: `(minutes hours day_of_month month day_of_week year)`.<br>A `rate` expression consists of a value as a positive integer, and a unit with the following options: `minute` \| `minutes` \| `hour` \| `hours` \| `day` \| `days`<br>For more information and examples, see [Schedule types on EventBridge Scheduler](https://docs.aws.amazon.com/scheduler/latest/UserGuide/schedule-types.html) in the EventBridge Scheduler User Guide. |
| `StartDate` | timestamp | body | no |  | The date, in UTC, after which the schedule can begin invoking its target. Depending on the schedule's recurrence expression, invocations might occur on, or after, the `StartDate` you specify. EventBridge Scheduler ignores `StartDate` for one-time schedules. |
| `EndDate` | timestamp | body | no |  | The date, in UTC, before which the schedule can invoke its target. Depending on the schedule's recurrence expression, invocations might stop on, or before, the `EndDate` you specify. EventBridge Scheduler ignores `EndDate` for one-time schedules. |
| `Description` | string | body | no | length 0..512 | The description you specify for the schedule. |
| `ScheduleExpressionTimezone` | string | body | no | length 1..50 | The timezone in which the scheduling expression is evaluated. |
| `State` | string | body | no |  | Specifies whether the schedule is enabled or disabled. |
| `KmsKeyArn` | string | body | no | length 1..2048; pattern `^arn:aws[a-z-]*:kms:[a-z0-9\-]+:\d{12}:(key\|alias)\/[0-9a-zA-Z-_]*$` | The Amazon Resource Name (ARN) for the customer managed KMS key that EventBridge Scheduler will use to encrypt and decrypt your data. |
| `Target` | [Target](shapes-1.md#target) | body | yes |  | The schedule's target. |
| `FlexibleTimeWindow` | [FlexibleTimeWindow](shapes-1.md#flexibletimewindow) | body | yes |  | Allows you to configure a time window during which EventBridge Scheduler invokes the schedule. |
| `ClientToken` | string | body | no | length 1..64; pattern `^[a-zA-Z0-9-_]+$` | Unique, case-sensitive identifier you provide to ensure the idempotency of the request. If you do not specify a client token, EventBridge Scheduler uses a randomly generated token for the request to ensure idempotency. |
| `ActionAfterCompletion` | string | body | no |  | Specifies the action that EventBridge Scheduler applies to the schedule after the schedule completes invoking the target. |

Response (`CreateScheduleOutput`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `ScheduleArn` | string | body | length 1..1224; pattern `^arn:aws[a-z-]*:scheduler:[a-z0-9\-]+:\d{12}:schedule\/[0-9a-zA-Z-_.]+\/[0-9a-zA-Z-_.]+$` | The Amazon Resource Name (ARN) of the schedule. |

Errors: [`ConflictException`](shapes-1.md#conflictexception), [`InternalServerException`](shapes-1.md#internalserverexception), [`ResourceNotFoundException`](shapes-1.md#resourcenotfoundexception), [`ServiceQuotaExceededException`](shapes-1.md#servicequotaexceededexception), [`ThrottlingException`](shapes-1.md#throttlingexception), [`ValidationException`](shapes-1.md#validationexception)

### `CreateScheduleGroup`

- Creates the specified schedule group.
- HTTP: `POST /schedule-groups/{Name}` (success 200)
- CLI: `aws scheduler create-schedule-group`
- boto3: `create_schedule_group` (client `scheduler`)
- IAM actions: `scheduler:CreateScheduleGroup`, `scheduler:TagResource`
- Idempotent

Request (`CreateScheduleGroupInput`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `Name` | string | uri | yes | length 1..64; pattern `^[0-9a-zA-Z-_.]+$` | The name of the schedule group that you are creating. |
| `Tags` | list<[Tag](shapes-1.md#tag)> | body | no | length 0..200 | The list of tags to associate with the schedule group. |
| `ClientToken` | string | body | no | length 1..64; pattern `^[a-zA-Z0-9-_]+$` | Unique, case-sensitive identifier you provide to ensure the idempotency of the request. If you do not specify a client token, EventBridge Scheduler uses a randomly generated token for the request to ensure idempotency. |

Response (`CreateScheduleGroupOutput`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `ScheduleGroupArn` | string | body | length 1..1224; pattern `^arn:aws[a-z-]*:scheduler:[a-z0-9\-]+:\d{12}:schedule-group\/[0-9a-zA-Z-_.]+$` | The Amazon Resource Name (ARN) of the schedule group. |

Errors: [`ConflictException`](shapes-1.md#conflictexception), [`InternalServerException`](shapes-1.md#internalserverexception), [`ServiceQuotaExceededException`](shapes-1.md#servicequotaexceededexception), [`ThrottlingException`](shapes-1.md#throttlingexception), [`ValidationException`](shapes-1.md#validationexception)

### `DeleteSchedule`

- Deletes the specified schedule.
- HTTP: `DELETE /schedules/{Name}` (success 200)
- CLI: `aws scheduler delete-schedule`
- boto3: `delete_schedule` (client `scheduler`)
- IAM actions: `scheduler:DeleteSchedule`
- Idempotent

Request (`DeleteScheduleInput`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `Name` | string | uri | yes | length 1..64; pattern `^[0-9a-zA-Z-_.]+$` | The name of the schedule to delete. |
| `GroupName` | string | query `groupName` | no | length 1..64; pattern `^[0-9a-zA-Z-_.]+$` | The name of the schedule group associated with this schedule. If you omit this, the default schedule group is used. |
| `ClientToken` | string | query `clientToken` | no | length 1..64; pattern `^[a-zA-Z0-9-_]+$` | Unique, case-sensitive identifier you provide to ensure the idempotency of the request. If you do not specify a client token, EventBridge Scheduler uses a randomly generated token for the request to ensure idempotency. |

Response (`DeleteScheduleOutput`):

(no members)

Errors: [`ConflictException`](shapes-1.md#conflictexception), [`InternalServerException`](shapes-1.md#internalserverexception), [`ResourceNotFoundException`](shapes-1.md#resourcenotfoundexception), [`ServiceQuotaExceededException`](shapes-1.md#servicequotaexceededexception), [`ThrottlingException`](shapes-1.md#throttlingexception), [`ValidationException`](shapes-1.md#validationexception)

### `DeleteScheduleGroup`

- Deletes the specified schedule group. Deleting a schedule group results in EventBridge Scheduler deleting all schedules associated with the group. When you delete a group, it remains in a `DELETING` state until all of its associated schedules are deleted. Schedules associated with the group that are set to run while the schedule group is in the process of being deleted might continue to invoke their targets until the schedule group and its associated schedules are deleted.<br>Note:<br>This operation is eventually consistent.
- HTTP: `DELETE /schedule-groups/{Name}` (success 200)
- CLI: `aws scheduler delete-schedule-group`
- boto3: `delete_schedule_group` (client `scheduler`)
- IAM actions: `scheduler:DeleteSchedule`, `scheduler:DeleteScheduleGroup`
- Idempotent

Request (`DeleteScheduleGroupInput`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `Name` | string | uri | yes | length 1..64; pattern `^[0-9a-zA-Z-_.]+$` | The name of the schedule group to delete. |
| `ClientToken` | string | query `clientToken` | no | length 1..64; pattern `^[a-zA-Z0-9-_]+$` | Unique, case-sensitive identifier you provide to ensure the idempotency of the request. If you do not specify a client token, EventBridge Scheduler uses a randomly generated token for the request to ensure idempotency. |

Response (`DeleteScheduleGroupOutput`):

(no members)

Errors: [`ConflictException`](shapes-1.md#conflictexception), [`InternalServerException`](shapes-1.md#internalserverexception), [`ResourceNotFoundException`](shapes-1.md#resourcenotfoundexception), [`ThrottlingException`](shapes-1.md#throttlingexception), [`ValidationException`](shapes-1.md#validationexception)

### `GetSchedule`

- Retrieves the specified schedule.
- HTTP: `GET /schedules/{Name}` (success 200)
- CLI: `aws scheduler get-schedule`
- boto3: `get_schedule` (client `scheduler`)
- IAM actions: `scheduler:GetSchedule`
- Read-only

Request (`GetScheduleInput`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `Name` | string | uri | yes | length 1..64; pattern `^[0-9a-zA-Z-_.]+$` | The name of the schedule to retrieve. |
| `GroupName` | string | query `groupName` | no | length 1..64; pattern `^[0-9a-zA-Z-_.]+$` | The name of the schedule group associated with this schedule. If you omit this, EventBridge Scheduler assumes that the schedule is associated with the default group. |

Response (`GetScheduleOutput`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `Arn` | string | body | length 1..1224; pattern `^arn:aws[a-z-]*:scheduler:[a-z0-9\-]+:\d{12}:schedule\/[0-9a-zA-Z-_.]+\/[0-9a-zA-Z-_.]+$` | The Amazon Resource Name (ARN) of the schedule. |
| `GroupName` | string | body | length 1..64; pattern `^[0-9a-zA-Z-_.]+$` | The name of the schedule group associated with this schedule. |
| `Name` | string | body | length 1..64; pattern `^[0-9a-zA-Z-_.]+$` | The name of the schedule. |
| `ScheduleExpression` | string | body | length 1..256 | The expression that defines when the schedule runs. The following formats are supported.<br>- `at` expression - `at(yyyy-mm-ddThh:mm:ss)`<br>- `rate` expression - `rate(value unit)`<br>- `cron` expression - `cron(fields)`<br>You can use `at` expressions to create one-time schedules that invoke a target once, at the time and in the time zone, that you specify. You can use `rate` and `cron` expressions to create recurring schedules. Rate-based schedules are useful when you want to invoke a target at regular intervals, such as every 15 minutes or every five days. Cron-based schedules are useful when you want to invoke a target periodically at a specific time, such as at 8:00 am (UTC+0) every 1st day of the month.<br>A `cron` expression consists of six fields separated by white spaces: `(minutes hours day_of_month month day_of_week year)`.<br>A `rate` expression consists of a value as a positive integer, and a unit with the following options: `minute` \| `minutes` \| `hour` \| `hours` \| `day` \| `days`<br>For more information and examples, see [Schedule types on EventBridge Scheduler](https://docs.aws.amazon.com/scheduler/latest/UserGuide/schedule-types.html) in the EventBridge Scheduler User Guide. |
| `StartDate` | timestamp | body |  | The date, in UTC, after which the schedule can begin invoking its target. Depending on the schedule's recurrence expression, invocations might occur on, or after, the `StartDate` you specify. EventBridge Scheduler ignores `StartDate` for one-time schedules. |
| `EndDate` | timestamp | body |  | The date, in UTC, before which the schedule can invoke its target. Depending on the schedule's recurrence expression, invocations might stop on, or before, the `EndDate` you specify. EventBridge Scheduler ignores `EndDate` for one-time schedules. |
| `Description` | string | body | length 0..512 | The description of the schedule. |
| `ScheduleExpressionTimezone` | string | body | length 1..50 | The timezone in which the scheduling expression is evaluated. |
| `State` | string | body |  | Specifies whether the schedule is enabled or disabled. |
| `CreationDate` | timestamp | body |  | The time at which the schedule was created. |
| `LastModificationDate` | timestamp | body |  | The time at which the schedule was last modified. |
| `KmsKeyArn` | string | body | length 1..2048; pattern `^arn:aws[a-z-]*:kms:[a-z0-9\-]+:\d{12}:(key\|alias)\/[0-9a-zA-Z-_]*$` | The ARN for a customer managed KMS Key that is be used to encrypt and decrypt your data. |
| `Target` | [Target](shapes-1.md#target) | body |  | The schedule target. |
| `FlexibleTimeWindow` | [FlexibleTimeWindow](shapes-1.md#flexibletimewindow) | body |  | Allows you to configure a time window during which EventBridge Scheduler invokes the schedule. |
| `ActionAfterCompletion` | string | body |  | Indicates the action that EventBridge Scheduler applies to the schedule after the schedule completes invoking the target. |

Errors: [`InternalServerException`](shapes-1.md#internalserverexception), [`ResourceNotFoundException`](shapes-1.md#resourcenotfoundexception), [`ServiceQuotaExceededException`](shapes-1.md#servicequotaexceededexception), [`ThrottlingException`](shapes-1.md#throttlingexception), [`ValidationException`](shapes-1.md#validationexception)

### `GetScheduleGroup`

- Retrieves the specified schedule group.
- HTTP: `GET /schedule-groups/{Name}` (success 200)
- CLI: `aws scheduler get-schedule-group`
- boto3: `get_schedule_group` (client `scheduler`)
- IAM actions: `scheduler:GetScheduleGroup`
- Read-only

Request (`GetScheduleGroupInput`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `Name` | string | uri | yes | length 1..64; pattern `^[0-9a-zA-Z-_.]+$` | The name of the schedule group to retrieve. |

Response (`GetScheduleGroupOutput`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `Arn` | string | body | length 1..1224; pattern `^arn:aws[a-z-]*:scheduler:[a-z0-9\-]+:\d{12}:schedule-group\/[0-9a-zA-Z-_.]+$` | The Amazon Resource Name (ARN) of the schedule group. |
| `Name` | string | body | length 1..64; pattern `^[0-9a-zA-Z-_.]+$` | The name of the schedule group. |
| `State` | string | body |  | Specifies the state of the schedule group. |
| `CreationDate` | timestamp | body |  | The time at which the schedule group was created. |
| `LastModificationDate` | timestamp | body |  | The time at which the schedule group was last modified. |

Errors: [`InternalServerException`](shapes-1.md#internalserverexception), [`ResourceNotFoundException`](shapes-1.md#resourcenotfoundexception), [`ThrottlingException`](shapes-1.md#throttlingexception), [`ValidationException`](shapes-1.md#validationexception)

### `ListScheduleGroups`

- Returns a paginated list of your schedule groups.
- HTTP: `GET /schedule-groups` (success 200)
- CLI: `aws scheduler list-schedule-groups`
- boto3: `list_schedule_groups` (client `scheduler`)
- IAM actions: `scheduler:ListScheduleGroups`
- Paginated: inputToken `NextToken`, outputToken `NextToken`, pageSize `MaxResults`, items `ScheduleGroups`
- Read-only

Request (`ListScheduleGroupsInput`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `NamePrefix` | string | query `NamePrefix` | no | length 1..64; pattern `^[0-9a-zA-Z-_.]+$` | The name prefix that you can use to return a filtered list of your schedule groups. |
| `NextToken` | string | query `NextToken` | no | length 1..2048 | The token returned by a previous call to retrieve the next set of results. |
| `MaxResults` | integer | query `MaxResults` | no | range 1..100 | If specified, limits the number of results returned by this operation. The operation also returns a `NextToken` which you can use in a subsequent operation to retrieve the next set of results. |

Response (`ListScheduleGroupsOutput`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `NextToken` | string | body | length 1..2048 | Indicates whether there are additional results to retrieve. If the value is null, there are no more results. |
| `ScheduleGroups` | list<[ScheduleGroupSummary](shapes-1.md#schedulegroupsummary)> | body |  | The schedule groups that match the specified criteria. |

Errors: [`InternalServerException`](shapes-1.md#internalserverexception), [`ThrottlingException`](shapes-1.md#throttlingexception), [`ValidationException`](shapes-1.md#validationexception)

### `ListSchedules`

- Returns a paginated list of your EventBridge Scheduler schedules.
- HTTP: `GET /schedules` (success 200)
- CLI: `aws scheduler list-schedules`
- boto3: `list_schedules` (client `scheduler`)
- IAM actions: `scheduler:ListSchedules`
- Paginated: inputToken `NextToken`, outputToken `NextToken`, pageSize `MaxResults`, items `Schedules`
- Read-only

Request (`ListSchedulesInput`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `GroupName` | string | query `ScheduleGroup` | no | length 1..64; pattern `^[0-9a-zA-Z-_.]+$` | If specified, only lists the schedules whose associated schedule group matches the given filter. |
| `NamePrefix` | string | query `NamePrefix` | no | length 1..64; pattern `^[0-9a-zA-Z-_.]+$` | Schedule name prefix to return the filtered list of resources. |
| `State` | string | query `State` | no |  | If specified, only lists the schedules whose current state matches the given filter. |
| `NextToken` | string | query `NextToken` | no | length 1..2048 | The token returned by a previous call to retrieve the next set of results. |
| `MaxResults` | integer | query `MaxResults` | no | range 1..100 | If specified, limits the number of results returned by this operation. The operation also returns a `NextToken` which you can use in a subsequent operation to retrieve the next set of results. |

Response (`ListSchedulesOutput`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `NextToken` | string | body | length 1..2048 | Indicates whether there are additional results to retrieve. If the value is null, there are no more results. |
| `Schedules` | list<[ScheduleSummary](shapes-1.md#schedulesummary)> | body |  | The schedules that match the specified criteria. |

Errors: [`InternalServerException`](shapes-1.md#internalserverexception), [`ResourceNotFoundException`](shapes-1.md#resourcenotfoundexception), [`ThrottlingException`](shapes-1.md#throttlingexception), [`ValidationException`](shapes-1.md#validationexception)

### `ListTagsForResource`

- Lists the tags associated with the Scheduler resource.
- HTTP: `GET /tags/{ResourceArn}` (success 200)
- CLI: `aws scheduler list-tags-for-resource`
- boto3: `list_tags_for_resource` (client `scheduler`)
- IAM actions: `scheduler:ListTagsForResource`
- Read-only

Request (`ListTagsForResourceInput`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `ResourceArn` | string | uri | yes | length 1..1011; pattern `^arn:aws[a-z-]*:scheduler:[a-z0-9\-]+:\d{12}:schedule-group\/[0-9a-zA-Z-_.]+$` | The ARN of the EventBridge Scheduler resource for which you want to view tags. |

Response (`ListTagsForResourceOutput`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `Tags` | list<[Tag](shapes-1.md#tag)> | body | length 0..200 | The list of tags associated with the specified resource. |

Errors: [`InternalServerException`](shapes-1.md#internalserverexception), [`ResourceNotFoundException`](shapes-1.md#resourcenotfoundexception), [`ThrottlingException`](shapes-1.md#throttlingexception), [`ValidationException`](shapes-1.md#validationexception)

### `TagResource`

- Assigns one or more tags (key-value pairs) to the specified EventBridge Scheduler resource. You can only assign tags to schedule groups.
- HTTP: `POST /tags/{ResourceArn}` (success 200)
- CLI: `aws scheduler tag-resource`
- boto3: `tag_resource` (client `scheduler`)
- IAM actions: `scheduler:TagResource`

Request (`TagResourceInput`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `ResourceArn` | string | uri | yes | length 1..1011; pattern `^arn:aws[a-z-]*:scheduler:[a-z0-9\-]+:\d{12}:schedule-group\/[0-9a-zA-Z-_.]+$` | The Amazon Resource Name (ARN) of the schedule group that you are adding tags to. |
| `Tags` | list<[Tag](shapes-1.md#tag)> | body | yes | length 0..200 | The list of tags to associate with the schedule group. |

Response (`TagResourceOutput`):

(no members)

Errors: [`ConflictException`](shapes-1.md#conflictexception), [`InternalServerException`](shapes-1.md#internalserverexception), [`ResourceNotFoundException`](shapes-1.md#resourcenotfoundexception), [`ThrottlingException`](shapes-1.md#throttlingexception), [`ValidationException`](shapes-1.md#validationexception)

### `UntagResource`

- Removes one or more tags from the specified EventBridge Scheduler schedule group.
- HTTP: `DELETE /tags/{ResourceArn}` (success 200)
- CLI: `aws scheduler untag-resource`
- boto3: `untag_resource` (client `scheduler`)
- IAM actions: `scheduler:UntagResource`
- Idempotent

Request (`UntagResourceInput`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `ResourceArn` | string | uri | yes | length 1..1011; pattern `^arn:aws[a-z-]*:scheduler:[a-z0-9\-]+:\d{12}:schedule-group\/[0-9a-zA-Z-_.]+$` | The Amazon Resource Name (ARN) of the schedule group from which you are removing tags. |
| `TagKeys` | list<string> | query `TagKeys` | yes | length 0..200 | The list of tag keys to remove from the resource. |

Response (`UntagResourceOutput`):

(no members)

Errors: [`ConflictException`](shapes-1.md#conflictexception), [`InternalServerException`](shapes-1.md#internalserverexception), [`ResourceNotFoundException`](shapes-1.md#resourcenotfoundexception), [`ThrottlingException`](shapes-1.md#throttlingexception), [`ValidationException`](shapes-1.md#validationexception)

### `UpdateSchedule`

- Updates the specified schedule. When you call `UpdateSchedule`, EventBridge Scheduler uses all values, including empty values, specified in the request and overrides the existing schedule. This is by design. This means that if you do not set an optional field in your request, that field will be set to its system-default value after the update.<br>Before calling this operation, we recommend that you call the `GetSchedule` API operation and make a note of all optional parameters for your `UpdateSchedule` call.
- HTTP: `PUT /schedules/{Name}` (success 200)
- CLI: `aws scheduler update-schedule`
- boto3: `update_schedule` (client `scheduler`)
- IAM actions: `scheduler:UpdateSchedule`, `iam:PassRole`
- Idempotent

Request (`UpdateScheduleInput`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `Name` | string | uri | yes | length 1..64; pattern `^[0-9a-zA-Z-_.]+$` | The name of the schedule that you are updating. |
| `GroupName` | string | body | no | length 1..64; pattern `^[0-9a-zA-Z-_.]+$` | The name of the schedule group with which the schedule is associated. You must provide this value in order for EventBridge Scheduler to find the schedule you want to update. If you omit this value, EventBridge Scheduler assumes the group is associated to the default group. |
| `ScheduleExpression` | string | body | yes | length 1..256 | The expression that defines when the schedule runs. The following formats are supported.<br>- `at` expression - `at(yyyy-mm-ddThh:mm:ss)`<br>- `rate` expression - `rate(value unit)`<br>- `cron` expression - `cron(fields)`<br>You can use `at` expressions to create one-time schedules that invoke a target once, at the time and in the time zone, that you specify. You can use `rate` and `cron` expressions to create recurring schedules. Rate-based schedules are useful when you want to invoke a target at regular intervals, such as every 15 minutes or every five days. Cron-based schedules are useful when you want to invoke a target periodically at a specific time, such as at 8:00 am (UTC+0) every 1st day of the month.<br>A `cron` expression consists of six fields separated by white spaces: `(minutes hours day_of_month month day_of_week year)`.<br>A `rate` expression consists of a value as a positive integer, and a unit with the following options: `minute` \| `minutes` \| `hour` \| `hours` \| `day` \| `days`<br>For more information and examples, see [Schedule types on EventBridge Scheduler](https://docs.aws.amazon.com/scheduler/latest/UserGuide/schedule-types.html) in the EventBridge Scheduler User Guide. |
| `StartDate` | timestamp | body | no |  | The date, in UTC, after which the schedule can begin invoking its target. Depending on the schedule's recurrence expression, invocations might occur on, or after, the `StartDate` you specify. EventBridge Scheduler ignores `StartDate` for one-time schedules. |
| `EndDate` | timestamp | body | no |  | The date, in UTC, before which the schedule can invoke its target. Depending on the schedule's recurrence expression, invocations might stop on, or before, the `EndDate` you specify. EventBridge Scheduler ignores `EndDate` for one-time schedules. |
| `Description` | string | body | no | length 0..512 | The description you specify for the schedule. |
| `ScheduleExpressionTimezone` | string | body | no | length 1..50 | The timezone in which the scheduling expression is evaluated. |
| `State` | string | body | no |  | Specifies whether the schedule is enabled or disabled. |
| `KmsKeyArn` | string | body | no | length 1..2048; pattern `^arn:aws[a-z-]*:kms:[a-z0-9\-]+:\d{12}:(key\|alias)\/[0-9a-zA-Z-_]*$` | The ARN for the customer managed KMS key that that you want EventBridge Scheduler to use to encrypt and decrypt your data. |
| `Target` | [Target](shapes-1.md#target) | body | yes |  | The schedule target. You can use this operation to change the target that your schedule invokes. |
| `FlexibleTimeWindow` | [FlexibleTimeWindow](shapes-1.md#flexibletimewindow) | body | yes |  | Allows you to configure a time window during which EventBridge Scheduler invokes the schedule. |
| `ClientToken` | string | body | no | length 1..64; pattern `^[a-zA-Z0-9-_]+$` | Unique, case-sensitive identifier you provide to ensure the idempotency of the request. If you do not specify a client token, EventBridge Scheduler uses a randomly generated token for the request to ensure idempotency. |
| `ActionAfterCompletion` | string | body | no |  | Specifies the action that EventBridge Scheduler applies to the schedule after the schedule completes invoking the target. |

Response (`UpdateScheduleOutput`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `ScheduleArn` | string | body | length 1..1224; pattern `^arn:aws[a-z-]*:scheduler:[a-z0-9\-]+:\d{12}:schedule\/[0-9a-zA-Z-_.]+\/[0-9a-zA-Z-_.]+$` | The Amazon Resource Name (ARN) of the schedule that you updated. |

Errors: [`ConflictException`](shapes-1.md#conflictexception), [`InternalServerException`](shapes-1.md#internalserverexception), [`ResourceNotFoundException`](shapes-1.md#resourcenotfoundexception), [`ServiceQuotaExceededException`](shapes-1.md#servicequotaexceededexception), [`ThrottlingException`](shapes-1.md#throttlingexception), [`ValidationException`](shapes-1.md#validationexception)

## Notes

- Source: https://github.com/aws/api-models-aws/blob/5f67801665323ce243c208079783ed895324e99a/models/scheduler/service/2021-06-30/scheduler-2021-06-30.json (api-models-aws commit `5f67801665323ce243c208079783ed895324e99a`, 2026-11-30). Generated from the Smithy JSON AST; descriptions are the model's `smithy.api#documentation` converted from HTML (paragraphs and list items joined with `<br>`).
- Source: https://docs.aws.amazon.com/service-authorization/latest/reference/list_scheduler.html (Service Authorization Reference, retrieved 2026-12-01 as the Markdown twin https://docs.aws.amazon.com/service-authorization/latest/reference/full.md; CC BY-SA 4.0). IAM actions are the "IAM action" entries of the operation in the section "API operations defined by ..."; "not listed" means the documentation does not map the operation.
- Source: https://github.com/boto/botocore/blob/ba3471b9469e977642d72aea8df476b4dd26b2d1/botocore/data/scheduler/2021-06-30/service-2.json (botocore 1.44.15: tag object `5fcd9d76a0711fdd02f93b0a402971921fdc2d9d`, commit `ba3471b9469e977642d72aea8df476b4dd26b2d1`; Apache-2.0). boto3 method names are botocore's `xform_name(operation, "_")` for operations present in that file.
- Not published: none for this service. The Service Authorization Reference JSON is used only for a local cross-check (it states no license); it maps no operation that the documentation leaves unmapped.
- Source: https://docs.aws.amazon.com/cli/latest/reference/scheduler/index.html (AWS CLI v2 command reference 2.42.7, retrieved 2026-12-01). CLI commands are shown only when the reference lists them.

## Related

- [README](README.md)
