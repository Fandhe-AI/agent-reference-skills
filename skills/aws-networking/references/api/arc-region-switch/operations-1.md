---
source: https://github.com/aws/api-models-aws/blob/5f67801665323ce243c208079783ed895324e99a/models/arc-region-switch/service/2022-07-26/arc-region-switch-2022-07-26.json
---

# ARC - Region switch operations (arc-region-switch)

## Signature / Usage

Operations of `arc-region-switch` (sdkId `ARC Region switch`, protocol `awsJson1_0`), from the Smithy model. Nested types link to `shapes-N.md`.

Generated example (not in the official docs): the request line of `ApprovePlanExecutionStep`, built from the `awsJson1_0` protocol (`X-Amz-Target: <service>.<operation>`); no values or body.

```http
POST / HTTP/1.1
X-Amz-Target: ArcRegionSwitch.ApprovePlanExecutionStep
```

## Options / Props

### `ApprovePlanExecutionStep`

- Approves a step in a plan execution that requires manual approval. When you create a plan, you can include approval steps that require manual intervention before the execution can proceed. This operation allows you to provide that approval.<br>You must specify the plan ARN, execution ID, step name, and approval status. You can also provide an optional comment explaining the approval decision.
- HTTP: `POST /` with `X-Amz-Target: ArcRegionSwitch.ApprovePlanExecutionStep`
- CLI: `aws arc-region-switch approve-plan-execution-step`
- boto3: `approve_plan_execution_step` (client `arc-region-switch`)
- IAM actions: `arc-region-switch:ApprovePlanExecutionStep`

Request (`ApprovePlanExecutionStepRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `planArn` | string | yes | pattern `^arn:aws[a-zA-Z-]*:arc-region-switch::[0-9]{12}:plan/([a-zA-Z0-9](?:[a-zA-Z0-9-]{0,30}[a-zA-Z0-9])?):([a-z0-9]{6})$` | The Amazon Resource Name (ARN) of the plan. |
| `executionId` | string | yes |  | The execution identifier of a plan execution. |
| `stepName` | string | yes |  | The name of a step in a plan execution. |
| `approval` | [Approval](shapes-1.md#approval) | yes |  | The status of approval for a plan execution step. |
| `comment` | string | no | length ..1024 | A comment that you can enter about a plan execution. |

Response (`ApprovePlanExecutionStepResponse`):

(no members)

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`ResourceNotFoundException`](shapes-1.md#resourcenotfoundexception)

### `CancelPlanExecution`

- Cancels an in-progress plan execution. This operation stops the execution of the plan and prevents any further steps from being processed.<br>You must specify the plan ARN and execution ID. You can also provide an optional comment explaining why the execution was canceled.
- HTTP: `POST /` with `X-Amz-Target: ArcRegionSwitch.CancelPlanExecution`
- CLI: `aws arc-region-switch cancel-plan-execution`
- boto3: `cancel_plan_execution` (client `arc-region-switch`)
- IAM actions: `arc-region-switch:CancelPlanExecution`

Request (`CancelPlanExecutionRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `planArn` | string | yes | pattern `^arn:aws[a-zA-Z-]*:arc-region-switch::[0-9]{12}:plan/([a-zA-Z0-9](?:[a-zA-Z0-9-]{0,30}[a-zA-Z0-9])?):([a-z0-9]{6})$` | The Amazon Resource Name (ARN) of the plan. |
| `executionId` | string | yes |  | The execution identifier of a plan execution. |
| `comment` | string | no | length ..1024 | A comment that you can enter about canceling a plan execution step. |

Response (`CancelPlanExecutionResponse`):

(no members)

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`ResourceNotFoundException`](shapes-1.md#resourcenotfoundexception)

### `CreatePlan`

- Creates a new Region switch plan. A plan defines the steps required to shift traffic from one Amazon Web Services Region to another.<br>You must specify a name for the plan, the primary Region, and at least one additional Region. You can also provide a description, execution role, recovery time objective, associated alarms, triggers, and workflows that define the steps to execute during a Region switch.
- HTTP: `POST /` with `X-Amz-Target: ArcRegionSwitch.CreatePlan`
- CLI: `aws arc-region-switch create-plan`
- boto3: `create_plan` (client `arc-region-switch`)
- IAM actions: `arc-region-switch:CreatePlan`, `arc-region-switch:GetPlan`, `arc-region-switch:TagResource`, `iam:PassRole`

Request (`CreatePlanRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `description` | string | no |  | The description of a Region switch plan. |
| `workflows` | list<[Workflow](shapes-1.md#workflow)> | yes |  | An array of workflows included in a Region switch plan. |
| `executionRole` | string | yes | pattern `^arn:aws[a-zA-Z0-9-]*:iam::[0-9]{12}:role/.+$` | An execution role is a way to categorize a Region switch plan. |
| `recoveryTimeObjectiveMinutes` | integer | no | range 1..10080 | Optionally, you can specify an recovery time objective for a Region switch plan, in minutes. |
| `associatedAlarms` | map<string, [AssociatedAlarm](shapes-1.md#associatedalarm)> | no |  | The alarms associated with a Region switch plan. |
| `triggers` | list<[Trigger](shapes-1.md#trigger)> | no |  | The triggers associated with a Region switch plan. |
| `reportConfiguration` | [ReportConfiguration](shapes-1.md#reportconfiguration) | no |  |  |
| `serviceQuotaChecksEnabled` | boolean | no |  | Specifies whether to enable service quota checks for the Region switch plan. |
| `name` | string | yes | length 1..32; pattern `^[a-zA-Z0-9](?:[a-zA-Z0-9-]{0,30}[a-zA-Z0-9])?$` | The name of a Region switch plan. |
| `regions` | list<string> | yes | length 2..2 | An array that specifies the Amazon Web Services Regions for a Region switch plan. Specify two Regions. |
| `recoveryApproach` | [RecoveryApproach](shapes-1.md#recoveryapproach) | yes |  | The recovery approach for a Region switch plan, which can be active/active (activeActive) or active/passive (activePassive). |
| `primaryRegion` | string | no | pattern `^[a-z]{2}-[a-z-]+-\d+$` | The primary Amazon Web Services Region for the application. This is the Region where the application normally runs before any Region switch occurs. |
| `tags` | map<string, string> | no | length 0..200 | The tags to apply to the Region switch plan. |

Response (`CreatePlanResponse`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `plan` | [Plan](shapes-1.md#plan) |  | The details of the created Region switch plan. |

### `DeletePlan`

- Deletes a Region switch plan. You must specify the ARN of the plan to delete.<br>You cannot delete a plan that has an active execution in progress.
- HTTP: `POST /` with `X-Amz-Target: ArcRegionSwitch.DeletePlan`
- CLI: `aws arc-region-switch delete-plan`
- boto3: `delete_plan` (client `arc-region-switch`)
- IAM actions: `arc-region-switch:DeletePlan`
- Idempotent

Request (`DeletePlanRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `arn` | string | yes | pattern `^arn:aws[a-zA-Z-]*:arc-region-switch::[0-9]{12}:plan/([a-zA-Z0-9](?:[a-zA-Z0-9-]{0,30}[a-zA-Z0-9])?):([a-z0-9]{6})$` | The Amazon Resource Name (ARN) of the plan. |

Response (`DeletePlanResponse`):

(no members)

Errors: [`IllegalStateException`](shapes-1.md#illegalstateexception), [`ResourceNotFoundException`](shapes-1.md#resourcenotfoundexception)

### `GetPlan`

- Retrieves detailed information about a Region switch plan. You must specify the ARN of the plan.
- HTTP: `POST /` with `X-Amz-Target: ArcRegionSwitch.GetPlan`
- CLI: `aws arc-region-switch get-plan`
- boto3: `get_plan` (client `arc-region-switch`)
- IAM actions: `arc-region-switch:GetPlan`
- Read-only

Request (`GetPlanRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `arn` | string | yes | pattern `^arn:aws[a-zA-Z-]*:arc-region-switch::[0-9]{12}:plan/([a-zA-Z0-9](?:[a-zA-Z0-9-]{0,30}[a-zA-Z0-9])?):([a-z0-9]{6})$` | The Amazon Resource Name (ARN) of the plan. |

Response (`GetPlanResponse`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `plan` | [Plan](shapes-1.md#plan) |  | The detailed information about the requested Region switch plan. |

Errors: [`ResourceNotFoundException`](shapes-1.md#resourcenotfoundexception)

### `GetPlanEvaluationStatus`

- Retrieves the evaluation status of a Region switch plan. The evaluation status provides information about the last time the plan was evaluated and any warnings or issues detected.
- HTTP: `POST /` with `X-Amz-Target: ArcRegionSwitch.GetPlanEvaluationStatus`
- CLI: `aws arc-region-switch get-plan-evaluation-status`
- boto3: `get_plan_evaluation_status` (client `arc-region-switch`)
- IAM actions: `arc-region-switch:GetPlanEvaluationStatus`
- Paginated: inputToken `nextToken`, outputToken `nextToken`, pageSize `maxResults`, items `warnings`
- Read-only

Request (`GetPlanEvaluationStatusRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `planArn` | string | yes | pattern `^arn:aws[a-zA-Z-]*:arc-region-switch::[0-9]{12}:plan/([a-zA-Z0-9](?:[a-zA-Z0-9-]{0,30}[a-zA-Z0-9])?):([a-z0-9]{6})$` | The Amazon Resource Name (ARN) of the Region switch plan to retrieve evaluation status for. |
| `maxResults` | integer | no | range 1..100 | The number of objects that you want to return with this call. |
| `nextToken` | string | no | length 1..2048 | Specifies that you want to receive the next page of results. Valid only if you received a `nextToken` response in the previous request. If you did, it indicates that more output is available. Set this parameter to the value provided by the previous call's `nextToken` response to request the next page of results. |

Response (`GetPlanEvaluationStatusResponse`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `planArn` | string | pattern `^arn:aws[a-zA-Z-]*:arc-region-switch::[0-9]{12}:plan/([a-zA-Z0-9](?:[a-zA-Z0-9-]{0,30}[a-zA-Z0-9])?):([a-z0-9]{6})$` | The Amazon Resource Name (ARN) of the plan. |
| `lastEvaluationTime` | timestamp |  | The time of the last time that Region switch ran an evaluation of the plan. |
| `lastEvaluatedVersion` | string |  | The version of the last evaluation of the plan. |
| `region` | string | pattern `^[a-z]{2}-[a-z-]+-\d+$` | The Amazon Web Services Region for the plan. |
| `evaluationState` | [EvaluationStatus](shapes-1.md#evaluationstatus) |  | The evaluation state for the plan. |
| `warnings` | list<[ResourceWarning](shapes-1.md#resourcewarning)> |  | The current evaluation warnings for the plan. |
| `nextToken` | string | length 1..2048 | Specifies that you want to receive the next page of results. Valid only if you received a `nextToken` response in the previous request. If you did, it indicates that more output is available. Set this parameter to the value provided by the previous call's `nextToken` response to request the next page of results. |

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`ResourceNotFoundException`](shapes-1.md#resourcenotfoundexception)

### `GetPlanExecution`

- Retrieves detailed information about a specific plan execution. You must specify the plan ARN and execution ID.
- HTTP: `POST /` with `X-Amz-Target: ArcRegionSwitch.GetPlanExecution`
- CLI: `aws arc-region-switch get-plan-execution`
- boto3: `get_plan_execution` (client `arc-region-switch`)
- IAM actions: `arc-region-switch:GetPlanExecution`
- Paginated: inputToken `nextToken`, outputToken `nextToken`, pageSize `maxResults`, items `stepStates`
- Read-only

Request (`GetPlanExecutionRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `planArn` | string | yes | pattern `^arn:aws[a-zA-Z-]*:arc-region-switch::[0-9]{12}:plan/([a-zA-Z0-9](?:[a-zA-Z0-9-]{0,30}[a-zA-Z0-9])?):([a-z0-9]{6})$` | The Amazon Resource Name (ARN) of the plan with the execution to retrieve. |
| `executionId` | string | yes |  | The execution identifier of a plan execution. |
| `maxResults` | integer | no | range 1..100; model default `100` | The number of objects that you want to return with this call. |
| `nextToken` | string | no |  | Specifies that you want to receive the next page of results. Valid only if you received a `nextToken` response in the previous request. If you did, it indicates that more output is available. Set this parameter to the value provided by the previous call's `nextToken` response to request the next page of results. |

Response (`GetPlanExecutionResponse`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `planArn` | string | pattern `^arn:aws[a-zA-Z-]*:arc-region-switch::[0-9]{12}:plan/([a-zA-Z0-9](?:[a-zA-Z0-9-]{0,30}[a-zA-Z0-9])?):([a-z0-9]{6})$` | The Amazon Resource Name (ARN) of the plan. |
| `executionId` | string |  | The execution identifier of a plan execution. |
| `version` | string |  | The version for the plan. |
| `updatedAt` | timestamp |  | The timestamp when the plan execution was last updated. |
| `comment` | string |  | A comment included on the plan execution. |
| `startTime` | timestamp |  | The time (UTC) when the plan execution started. |
| `endTime` | timestamp |  | The time (UTC) when the plan execution ended. |
| `mode` | [ExecutionMode](shapes-1.md#executionmode) |  | The plan execution mode. Valid values are `graceful`, for graceful executions, or `ungraceful`, for ungraceful executions. |
| `executionState` | [ExecutionState](shapes-1.md#executionstate) |  | The plan execution state. Provides the state of a plan execution, for example, In Progress or Paused by Operator. |
| `executionAction` | [ExecutionAction](shapes-1.md#executionaction) |  | The plan execution action. Valid values are `activate`, to activate an Amazon Web Services Region, or `deactivate`, to deactivate a Region. |
| `executionRegion` | string |  | The Amazon Web Services Region for a plan execution. |
| `recoveryExecutionId` | string |  | The unique identifier of the most recent recovery execution. Required when starting a post-recovery execution. |
| `stepStates` | list<[StepState](shapes-1.md#stepstate)> |  | The states of the steps in the plan execution. |
| `plan` | [Plan](shapes-1.md#plan) |  | The details of the Region switch plan. |
| `actualRecoveryTime` | string | pattern `^P(?!$)(\d+Y)?(\d+M)?(\d+D)?(T(?=\d)(\d+H)?(\d+M)?(\d+S)?)?$` | The actual recovery time that Region switch calculates for a plan execution. Actual recovery time includes the time for the plan to run added to the time elapsed until the application health alarms that you've specified are healthy again. |
| `generatedReportDetails` | list<[GeneratedReport](shapes-1.md#generatedreport)> | length 0..1 | Information about the location of a generated report, or the cause of its failure. |
| `nextToken` | string |  | Specifies that you want to receive the next page of results. Valid only if you received a `nextToken` response in the previous request. If you did, it indicates that more output is available. Set this parameter to the value provided by the previous call's `nextToken` response to request the next page of results. |

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`ResourceNotFoundException`](shapes-1.md#resourcenotfoundexception)

### `GetPlanInRegion`

- Retrieves information about a Region switch plan in a specific Amazon Web Services Region. This operation is useful for getting Region-specific information about a plan.
- HTTP: `POST /` with `X-Amz-Target: ArcRegionSwitch.GetPlanInRegion`
- CLI: `aws arc-region-switch get-plan-in-region`
- boto3: `get_plan_in_region` (client `arc-region-switch`)
- IAM actions: `arc-region-switch:GetPlanInRegion`
- Read-only

Request (`GetPlanInRegionRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `arn` | string | yes | pattern `^arn:aws[a-zA-Z-]*:arc-region-switch::[0-9]{12}:plan/([a-zA-Z0-9](?:[a-zA-Z0-9-]{0,30}[a-zA-Z0-9])?):([a-z0-9]{6})$` | The Amazon Resource Name (ARN) of the plan in Region. |

Response (`GetPlanInRegionResponse`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `plan` | [Plan](shapes-1.md#plan) |  | The details of the Region switch plan. |

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`ResourceNotFoundException`](shapes-1.md#resourcenotfoundexception)

### `ListPlanExecutionEvents`

- Lists the events that occurred during a plan execution. These events provide a detailed timeline of the execution process.
- HTTP: `POST /` with `X-Amz-Target: ArcRegionSwitch.ListPlanExecutionEvents`
- CLI: `aws arc-region-switch list-plan-execution-events`
- boto3: `list_plan_execution_events` (client `arc-region-switch`)
- IAM actions: `arc-region-switch:ListPlanExecutionEvents`
- Paginated: inputToken `nextToken`, outputToken `nextToken`, pageSize `maxResults`, items `items`
- Read-only

Request (`ListPlanExecutionEventsRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `planArn` | string | yes | pattern `^arn:aws[a-zA-Z-]*:arc-region-switch::[0-9]{12}:plan/([a-zA-Z0-9](?:[a-zA-Z0-9-]{0,30}[a-zA-Z0-9])?):([a-z0-9]{6})$` | The Amazon Resource Name (ARN) of the plan. |
| `executionId` | string | yes |  | The execution identifier of a plan execution. |
| `maxResults` | integer | no | range 1..100; model default `100` | The number of objects that you want to return with this call. |
| `nextToken` | string | no |  | Specifies that you want to receive the next page of results. Valid only if you received a `nextToken` response in the previous request. If you did, it indicates that more output is available. Set this parameter to the value provided by the previous call's `nextToken` response to request the next page of results. |
| `name` | string | no |  | The name of the plan execution event. |

Response (`ListPlanExecutionEventsResponse`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `items` | list<[ExecutionEvent](shapes-1.md#executionevent)> |  | The items in the plan execution event. |
| `nextToken` | string |  | Specifies that you want to receive the next page of results. Valid only if you received a `nextToken` response in the previous request. If you did, it indicates that more output is available. Set this parameter to the value provided by the previous call's `nextToken` response to request the next page of results. |

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`ResourceNotFoundException`](shapes-1.md#resourcenotfoundexception)

### `ListPlanExecutions`

- Lists the executions of a Region switch plan. This operation returns information about both current and historical executions.
- HTTP: `POST /` with `X-Amz-Target: ArcRegionSwitch.ListPlanExecutions`
- CLI: `aws arc-region-switch list-plan-executions`
- boto3: `list_plan_executions` (client `arc-region-switch`)
- IAM actions: `arc-region-switch:ListPlanExecutions`
- Paginated: inputToken `nextToken`, outputToken `nextToken`, pageSize `maxResults`, items `items`
- Read-only

Request (`ListPlanExecutionsRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `planArn` | string | yes | pattern `^arn:aws[a-zA-Z-]*:arc-region-switch::[0-9]{12}:plan/([a-zA-Z0-9](?:[a-zA-Z0-9-]{0,30}[a-zA-Z0-9])?):([a-z0-9]{6})$` | The ARN for the plan. |
| `maxResults` | integer | no | range 1..100; model default `100` | The number of objects that you want to return with this call. |
| `nextToken` | string | no |  | Specifies that you want to receive the next page of results. Valid only if you received a `nextToken` response in the previous request. If you did, it indicates that more output is available. Set this parameter to the value provided by the previous call's `nextToken` response to request the next page of results. |
| `state` | [ExecutionState](shapes-1.md#executionstate) | no |  | The state of the plan execution. For example, the plan execution might be In Progress. |

Response (`ListPlanExecutionsResponse`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `items` | list<[AbbreviatedExecution](shapes-1.md#abbreviatedexecution)> |  | The items in the plan execution to return. |
| `nextToken` | string |  | Specifies that you want to receive the next page of results. Valid only if you received a `nextToken` response in the previous request. If you did, it indicates that more output is available. Set this parameter to the value provided by the previous call's `nextToken` response to request the next page of results. |

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`ResourceNotFoundException`](shapes-1.md#resourcenotfoundexception)

### `ListPlans`

- Lists all Region switch plans in your Amazon Web Services account.
- HTTP: `POST /` with `X-Amz-Target: ArcRegionSwitch.ListPlans`
- CLI: `aws arc-region-switch list-plans`
- boto3: `list_plans` (client `arc-region-switch`)
- IAM actions: `arc-region-switch:ListPlans`
- Paginated: inputToken `nextToken`, outputToken `nextToken`, pageSize `maxResults`, items `plans`
- Read-only

Request (`ListPlansRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `maxResults` | integer | no | range 1..100 | The number of objects that you want to return with this call. |
| `nextToken` | string | no | length 1..2048 | Specifies that you want to receive the next page of results. Valid only if you received a `nextToken` response in the previous request. If you did, it indicates that more output is available. Set this parameter to the value provided by the previous call's `nextToken` response to request the next page of results. |

Response (`ListPlansResponse`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `plans` | list<[AbbreviatedPlan](shapes-1.md#abbreviatedplan)> |  | The plans that were requested. |
| `nextToken` | string | length 1..2048 | Specifies that you want to receive the next page of results. Valid only if you received a `nextToken` response in the previous request. If you did, it indicates that more output is available. Set this parameter to the value provided by the previous call's `nextToken` response to request the next page of results. |

### `ListPlansInRegion`

- Lists all Region switch plans in your Amazon Web Services account that are available in the current Amazon Web Services Region.
- HTTP: `POST /` with `X-Amz-Target: ArcRegionSwitch.ListPlansInRegion`
- CLI: `aws arc-region-switch list-plans-in-region`
- boto3: `list_plans_in_region` (client `arc-region-switch`)
- IAM actions: `arc-region-switch:ListPlansInRegion`
- Paginated: inputToken `nextToken`, outputToken `nextToken`, pageSize `maxResults`, items `plans`
- Read-only

Request (`ListPlansInRegionRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `maxResults` | integer | no | range 1..100 | The number of objects that you want to return with this call. |
| `nextToken` | string | no | length 1..2048 | Specifies that you want to receive the next page of results. Valid only if you received a `nextToken` response in the previous request. If you did, it indicates that more output is available. Set this parameter to the value provided by the previous call's `nextToken` response to request the next page of results. |

Response (`ListPlansInRegionResponse`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `plans` | list<[AbbreviatedPlan](shapes-1.md#abbreviatedplan)> |  | The plans that were requested. |
| `nextToken` | string | length 1..2048 | Specifies that you want to receive the next page of results. Valid only if you received a `nextToken` response in the previous request. If you did, it indicates that more output is available. Set this parameter to the value provided by the previous call's `nextToken` response to request the next page of results. |

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception)

### `ListRoute53HealthChecks`

- List the Amazon Route 53 health checks.
- HTTP: `POST /` with `X-Amz-Target: ArcRegionSwitch.ListRoute53HealthChecks`
- CLI: `aws arc-region-switch list-route53-health-checks`
- boto3: `list_route53_health_checks` (client `arc-region-switch`)
- IAM actions: `arc-region-switch:ListRoute53HealthChecks`
- Paginated: inputToken `nextToken`, outputToken `nextToken`, pageSize `maxResults`, items `healthChecks`
- Read-only

Request (`ListRoute53HealthChecksRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `arn` | string | yes | pattern `^arn:aws[a-zA-Z-]*:arc-region-switch::[0-9]{12}:plan/([a-zA-Z0-9](?:[a-zA-Z0-9-]{0,30}[a-zA-Z0-9])?):([a-z0-9]{6})$` | The Amazon Resource Name (ARN) of the Amazon Route 53 health check request. |
| `hostedZoneId` | string | no | length 1..32 | The hosted zone ID for the health checks. |
| `recordName` | string | no | length 1..1024 | The record name for the health checks. |
| `maxResults` | integer | no | range 1..100 | The maximum number of results to return in the response. |
| `nextToken` | string | no | length 1..2048 | Specifies that you want to receive the next page of results. Valid only if you received a `nextToken` response in the previous request. If you did, it indicates that more output is available. Set this parameter to the value provided by the previous call's `nextToken` response to request the next page of results. |

Response (`ListRoute53HealthChecksResponse`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `healthChecks` | list<[Route53HealthCheck](shapes-1.md#route53healthcheck)> |  | List of the health checks requested. |
| `nextToken` | string | length 1..2048 | A pagination token. A response may contain no results while still including a `nextToken`. Continue paginating until `nextToken` is null to retrieve all results. |

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`IllegalArgumentException`](shapes-1.md#illegalargumentexception), [`InternalServerException`](shapes-1.md#internalserverexception), [`ResourceNotFoundException`](shapes-1.md#resourcenotfoundexception)

### `ListRoute53HealthChecksInRegion`

- List the Amazon Route 53 health checks in a specific Amazon Web Services Region.
- HTTP: `POST /` with `X-Amz-Target: ArcRegionSwitch.ListRoute53HealthChecksInRegion`
- CLI: `aws arc-region-switch list-route53-health-checks-in-region`
- boto3: `list_route53_health_checks_in_region` (client `arc-region-switch`)
- IAM actions: `arc-region-switch:ListRoute53HealthChecksInRegion`
- Paginated: inputToken `nextToken`, outputToken `nextToken`, pageSize `maxResults`, items `healthChecks`
- Read-only

Request (`ListRoute53HealthChecksInRegionRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `arn` | string | yes | pattern `^arn:aws[a-zA-Z-]*:arc-region-switch::[0-9]{12}:plan/([a-zA-Z0-9](?:[a-zA-Z0-9-]{0,30}[a-zA-Z0-9])?):([a-z0-9]{6})$` | The Amazon Resource Name (ARN) of the Arc Region Switch Plan. |
| `hostedZoneId` | string | no | length 1..32 | The hosted zone ID for the health checks. |
| `recordName` | string | no | length 1..1024 | The record name for the health checks. |
| `maxResults` | integer | no | range 1..100 | The maximum number of results to return in the response. |
| `nextToken` | string | no | length 1..2048 | Specifies that you want to receive the next page of results. Valid only if you received a `nextToken` response in the previous request. If you did, it indicates that more output is available. Set this parameter to the value provided by the previous call's `nextToken` response to request the next page of results. |

Response (`ListRoute53HealthChecksInRegionResponse`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `healthChecks` | list<[Route53HealthCheck](shapes-1.md#route53healthcheck)> |  | List of the health checks requested. |
| `nextToken` | string | length 1..2048 | A pagination token. A response may contain no results while still including a `nextToken`. Continue paginating until `nextToken` is null to retrieve all results. |

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`IllegalArgumentException`](shapes-1.md#illegalargumentexception), [`InternalServerException`](shapes-1.md#internalserverexception), [`ResourceNotFoundException`](shapes-1.md#resourcenotfoundexception)

### `ListServiceQuotaWarnings`

- Lists the service quota warnings for the plans that you can access. Region switch creates a warning when the applied quota value in one Region of a plan is lower than the value required for the matching resource in another Region or account in the plan.<br>Returns the warnings for the plans that you own and for plans that are shared with your account through Resource Access Manager (RAM). To return warnings for specific plans, provide a list of plan Amazon Resource Names (ARNs). Region switch ignores any plan ARN that you can't access. If you don't provide any plan ARNs, Region switch returns the warnings for all of your accessible plans.
- HTTP: `POST /` with `X-Amz-Target: ArcRegionSwitch.ListServiceQuotaWarnings`
- CLI: `aws arc-region-switch list-service-quota-warnings`
- boto3: `list_service_quota_warnings` (client `arc-region-switch`)
- IAM actions: `arc-region-switch:ListServiceQuotaWarnings`
- Paginated: inputToken `nextToken`, outputToken `nextToken`, pageSize `maxResults`, items `serviceQuotaWarningSummaries`
- Read-only

Request (`ListServiceQuotaWarningsRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `planArns` | list<string> | no | length ..100 | The Amazon Resource Names (ARNs) of the plans to return service quota warnings for. You can specify up to 100 plan ARNs. Region switch ignores any plan ARN that you can't access. If you omit this parameter, Region switch returns the warnings for all of your accessible plans. |
| `maxResults` | integer | no | range 1..100 | The maximum number of results to return with this call. Valid values are `1` to `100`. If you don't specify a value, the operation returns up to the maximum number of results. |
| `nextToken` | string | no | length 1..2048 | Specifies that you want to receive the next page of results. Valid only if you received a `nextToken` response in the previous request. If you did, it indicates that more output is available. Set this parameter to the value provided by the previous call's `nextToken` response to request the next page of results. |

Response (`ListServiceQuotaWarningsResponse`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `serviceQuotaWarningSummaries` | list<[ServiceQuotaWarningSummary](shapes-1.md#servicequotawarningsummary)> |  | The service quota warnings for the plans that you can access. |
| `nextToken` | string | length 1..2048 | A pagination token. A response may contain no results while still including a `nextToken`. Continue paginating until `nextToken` is null to retrieve all results. |

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`InternalServerException`](shapes-1.md#internalserverexception)

### `ListTagsForResource`

- Lists the tags attached to a Region switch resource.
- HTTP: `POST /` with `X-Amz-Target: ArcRegionSwitch.ListTagsForResource`
- CLI: `aws arc-region-switch list-tags-for-resource`
- boto3: `list_tags_for_resource` (client `arc-region-switch`)
- IAM actions: `arc-region-switch:ListTagsForResource`
- Read-only

Request (`ListTagsForResourceRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `arn` | string | yes | pattern `^arn:aws[a-zA-Z-]*:arc-region-switch::[0-9]{12}:plan/([a-zA-Z0-9](?:[a-zA-Z0-9-]{0,30}[a-zA-Z0-9])?):([a-z0-9]{6})$` | The Amazon Resource Name (ARN) of the resource. |

Response (`ListTagsForResourceResponse`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `resourceTags` | map<string, string> | length 0..200 | The tags for a resource. |

Errors: [`InternalServerException`](shapes-1.md#internalserverexception), [`ResourceNotFoundException`](shapes-1.md#resourcenotfoundexception)

### `StartPlanExecution`

- Starts the execution of a Region switch plan. You can execute a plan in either `graceful` or `ungraceful` mode.<br>Specifing `ungraceful` mode either changes the behavior of the execution blocks in a workflow or skips specific execution blocks.
- HTTP: `POST /` with `X-Amz-Target: ArcRegionSwitch.StartPlanExecution`
- CLI: `aws arc-region-switch start-plan-execution`
- boto3: `start_plan_execution` (client `arc-region-switch`)
- IAM actions: `arc-region-switch:StartPlanExecution`

Request (`StartPlanExecutionRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `planArn` | string | yes | pattern `^arn:aws[a-zA-Z-]*:arc-region-switch::[0-9]{12}:plan/([a-zA-Z0-9](?:[a-zA-Z0-9-]{0,30}[a-zA-Z0-9])?):([a-z0-9]{6})$` | The Amazon Resource Name (ARN) of the plan to execute. |
| `targetRegion` | string | yes |  | The Amazon Web Services Region to target with this execution. This is the Region that traffic will be shifted to or from, depending on the action. |
| `action` | [ExecutionAction](shapes-1.md#executionaction) | yes |  | The action to perform. Valid values are `activate` (to shift traffic to the target Region) or `deactivate` (to shift traffic away from the target Region). |
| `mode` | [ExecutionMode](shapes-1.md#executionmode) | no | model default `"graceful"` | The plan execution mode. Valid values are `graceful`, for starting the execution in graceful mode, or `ungraceful`, for starting the execution in ungraceful mode. |
| `comment` | string | no | length ..1024 | An optional comment explaining why the plan execution is being started. |
| `latestVersion` | string | no |  | A boolean value indicating whether to use the latest version of the plan. If set to false, you must specify a specific version. |
| `recoveryExecutionId` | string | no | pattern `^[a-z]{2}(-[a-z]+)+-[0-9]+/[0-9a-fA-F]{16}$` | The execution identifier of the recovery execution that ran in the opposite region post-recovery is ran in. Required when starting a post-recovery execution. |
| `clientToken` | string | no | length 1..128; pattern `^[\x21-\x7E]+$` | A unique, case-sensitive identifier to ensure that the operation completes no more than one time. If this token matches a previous request, the service ignores the request and returns the result of the original successful request. If you don't provide a client token, the service automatically generates one. For more information about idempotency, see [Making retries safe with idempotent APIs](https://aws.amazon.com/builders-library/making-retries-safe-with-idempotent-APIs/). |

Response (`StartPlanExecutionResponse`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `executionId` | string |  | The execution identifier of a plan execution. |
| `plan` | string | pattern `^arn:aws[a-zA-Z-]*:arc-region-switch::[0-9]{12}:plan/([a-zA-Z0-9](?:[a-zA-Z0-9-]{0,30}[a-zA-Z0-9])?):([a-z0-9]{6})$` | The details of the Region switch plan. |
| `planVersion` | string |  | The version of the plan, a unique number generated by Region switch. |
| `activateRegion` | string |  | The Amazon Web Services Region to activate. |
| `deactivateRegion` | string |  | The Amazon Web Services Region to deactivate. |

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`ConflictException`](shapes-1.md#conflictexception), [`IllegalArgumentException`](shapes-1.md#illegalargumentexception), [`IllegalStateException`](shapes-1.md#illegalstateexception), [`ResourceNotFoundException`](shapes-1.md#resourcenotfoundexception)

### `TagResource`

- Adds or updates tags for a Region switch resource. You can assign metadata to your resources in the form of tags, which are key-value pairs.
- HTTP: `POST /` with `X-Amz-Target: ArcRegionSwitch.TagResource`
- CLI: `aws arc-region-switch tag-resource`
- boto3: `tag_resource` (client `arc-region-switch`)
- IAM actions: `arc-region-switch:TagResource`

Request (`TagResourceRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `arn` | string | yes | pattern `^arn:aws[a-zA-Z-]*:arc-region-switch::[0-9]{12}:plan/([a-zA-Z0-9](?:[a-zA-Z0-9-]{0,30}[a-zA-Z0-9])?):([a-z0-9]{6})$` | The Amazon Resource Name (ARN) for a tag that you add to a resource. |
| `tags` | map<string, string> | yes | length 0..200 | Tags that you add to a resource. You can add a maximum of 50 tags in Region switch. |

Response (`TagResourceResponse`):

(no members)

Errors: [`InternalServerException`](shapes-1.md#internalserverexception), [`ResourceNotFoundException`](shapes-1.md#resourcenotfoundexception)

### `UntagResource`

- Removes tags from a Region switch resource.
- HTTP: `POST /` with `X-Amz-Target: ArcRegionSwitch.UntagResource`
- CLI: `aws arc-region-switch untag-resource`
- boto3: `untag_resource` (client `arc-region-switch`)
- IAM actions: `arc-region-switch:UntagResource`

Request (`UntagResourceRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `arn` | string | yes | pattern `^arn:aws[a-zA-Z-]*:arc-region-switch::[0-9]{12}:plan/([a-zA-Z0-9](?:[a-zA-Z0-9-]{0,30}[a-zA-Z0-9])?):([a-z0-9]{6})$` | The Amazon Resource Name (ARN) for a tag you remove a resource from. |
| `resourceTagKeys` | list<string> | yes | length 0..200 | Tag keys that you remove from a resource. |

Response (`UntagResourceResponse`):

(no members)

Errors: [`InternalServerException`](shapes-1.md#internalserverexception), [`ResourceNotFoundException`](shapes-1.md#resourcenotfoundexception)

### `UpdatePlan`

- Updates an existing Region switch plan. You can modify the plan's description, workflows, execution role, recovery time objective, associated alarms, and triggers.
- HTTP: `POST /` with `X-Amz-Target: ArcRegionSwitch.UpdatePlan`
- CLI: `aws arc-region-switch update-plan`
- boto3: `update_plan` (client `arc-region-switch`)
- IAM actions: `arc-region-switch:GetPlan`, `arc-region-switch:UpdatePlan`, `iam:PassRole`

Request (`UpdatePlanRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `arn` | string | yes | pattern `^arn:aws[a-zA-Z-]*:arc-region-switch::[0-9]{12}:plan/([a-zA-Z0-9](?:[a-zA-Z0-9-]{0,30}[a-zA-Z0-9])?):([a-z0-9]{6})$` | The Amazon Resource Name (ARN) of the plan. |
| `description` | string | no |  | The updated description for the Region switch plan. |
| `workflows` | list<[Workflow](shapes-1.md#workflow)> | yes |  | The updated workflows for the Region switch plan. |
| `executionRole` | string | yes | pattern `^arn:aws[a-zA-Z0-9-]*:iam::[0-9]{12}:role/.+$` | The updated IAM role ARN that grants Region switch the permissions needed to execute the plan steps. |
| `recoveryTimeObjectiveMinutes` | integer | no | range 1..10080 | The updated target recovery time objective (RTO) in minutes for the plan. |
| `associatedAlarms` | map<string, [AssociatedAlarm](shapes-1.md#associatedalarm)> | no |  | The updated CloudWatch alarms associated with the plan. |
| `triggers` | list<[Trigger](shapes-1.md#trigger)> | no |  | The updated conditions that can automatically trigger the execution of the plan. |
| `reportConfiguration` | [ReportConfiguration](shapes-1.md#reportconfiguration) | no |  | The updated report configuration for the plan. |
| `serviceQuotaChecksEnabled` | boolean | no |  | Specifies whether service quota checks are enabled for the Region switch plan. |

Response (`UpdatePlanResponse`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `plan` | [Plan](shapes-1.md#plan) |  | The details of the updated Region switch plan. |

Errors: [`ResourceNotFoundException`](shapes-1.md#resourcenotfoundexception), [`RetryableConflictException`](shapes-1.md#retryableconflictexception)

### `UpdatePlanExecution`

- Updates an in-progress plan execution. This operation allows you to modify certain aspects of the execution, such as adding a comment or changing the action.
- HTTP: `POST /` with `X-Amz-Target: ArcRegionSwitch.UpdatePlanExecution`
- CLI: `aws arc-region-switch update-plan-execution`
- boto3: `update_plan_execution` (client `arc-region-switch`)
- IAM actions: `arc-region-switch:UpdatePlanExecution`

Request (`UpdatePlanExecutionRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `planArn` | string | yes | pattern `^arn:aws[a-zA-Z-]*:arc-region-switch::[0-9]{12}:plan/([a-zA-Z0-9](?:[a-zA-Z0-9-]{0,30}[a-zA-Z0-9])?):([a-z0-9]{6})$` | The Amazon Resource Name (ARN) of the plan with the execution to update. |
| `executionId` | string | yes |  | The execution identifier of a plan execution. |
| `action` | [UpdatePlanExecutionAction](shapes-1.md#updateplanexecutionaction) | yes |  | The action specified for a plan execution, for example, Switch to Graceful or Pause. |
| `comment` | string | no | length ..1024 | An optional comment about the plan execution. |

Response (`UpdatePlanExecutionResponse`):

(no members)

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`IllegalStateException`](shapes-1.md#illegalstateexception), [`ResourceNotFoundException`](shapes-1.md#resourcenotfoundexception)

### `UpdatePlanExecutionStep`

- Updates a specific step in an in-progress plan execution. This operation allows you to modify the step's comment or action.
- HTTP: `POST /` with `X-Amz-Target: ArcRegionSwitch.UpdatePlanExecutionStep`
- CLI: `aws arc-region-switch update-plan-execution-step`
- boto3: `update_plan_execution_step` (client `arc-region-switch`)
- IAM actions: `arc-region-switch:UpdatePlanExecutionStep`

Request (`UpdatePlanExecutionStepRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `planArn` | string | yes | pattern `^arn:aws[a-zA-Z-]*:arc-region-switch::[0-9]{12}:plan/([a-zA-Z0-9](?:[a-zA-Z0-9-]{0,30}[a-zA-Z0-9])?):([a-z0-9]{6})$` | The Amazon Resource Name (ARN) of the plan containing the execution step to update. |
| `executionId` | string | yes |  | The unique identifier of the plan execution containing the step to update. |
| `comment` | string | yes | length ..1024 | An optional comment about the plan execution. |
| `stepName` | string | yes |  | The name of the execution step to update. |
| `actionToTake` | [UpdatePlanExecutionStepAction](shapes-1.md#updateplanexecutionstepaction) | yes |  | The updated action to take for the step. This can be used to skip or retry a step. |

Response (`UpdatePlanExecutionStepResponse`):

(no members)

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`ResourceNotFoundException`](shapes-1.md#resourcenotfoundexception)

## Notes

- Source: https://github.com/aws/api-models-aws/blob/5f67801665323ce243c208079783ed895324e99a/models/arc-region-switch/service/2022-07-26/arc-region-switch-2022-07-26.json (api-models-aws commit `5f67801665323ce243c208079783ed895324e99a`, 2026-11-30). Generated from the Smithy JSON AST; descriptions are the model's `smithy.api#documentation` converted from HTML (paragraphs and list items joined with `<br>`).
- Source: https://docs.aws.amazon.com/service-authorization/latest/reference/list_arc-region-switch.html (Service Authorization Reference, retrieved 2026-12-01 as the Markdown twin https://docs.aws.amazon.com/service-authorization/latest/reference/full.md; CC BY-SA 4.0). IAM actions are the "IAM action" entries of the operation in the section "API operations defined by ..."; "not listed" means the documentation does not map the operation.
- Source: https://github.com/boto/botocore/blob/ba3471b9469e977642d72aea8df476b4dd26b2d1/botocore/data/arc-region-switch/2022-07-26/service-2.json (botocore 1.44.15: tag object `5fcd9d76a0711fdd02f93b0a402971921fdc2d9d`, commit `ba3471b9469e977642d72aea8df476b4dd26b2d1`; Apache-2.0). boto3 method names are botocore's `xform_name(operation, "_")` for operations present in that file.
- Not published: none for this service. The Service Authorization Reference JSON is used only for a local cross-check (it states no license); it maps no operation that the documentation leaves unmapped.
- 1 official example(s) of the operations on this page are not shown: the secret-pattern gate matched a value that is neither one of the documented AWS example credentials on its allowlist nor a value containing the uppercase placeholder marker `EXAMPLE`.
- Source: https://docs.aws.amazon.com/cli/latest/reference/arc-region-switch/index.html (AWS CLI v2 command reference 2.42.7, retrieved 2026-12-01). CLI commands are shown only when the reference lists them.

## Related

- [README](README.md)
