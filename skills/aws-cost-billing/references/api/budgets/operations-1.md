---
source: https://github.com/aws/api-models-aws/blob/b62fee37db08daa9e8155b8217b59c755bf40ea0/models/budgets/service/2016-10-20/budgets-2016-10-20.json
---

# AWS Budgets operations (budgets)

## Signature / Usage

Operations of `budgets` (sdkId `Budgets`, protocol `awsJson1_1`), from the Smithy model. Nested types link to `shapes-N.md`.

Generated example (not in the official docs): the request line of `CreateBudget`, built from the `awsJson1_1` protocol (`X-Amz-Target: <service>.<operation>`); no values or body.

```http
POST / HTTP/1.1
X-Amz-Target: AWSBudgetServiceGateway.CreateBudget
```

## Options / Props

### `CreateBudget`

- Creates a budget and, if included, notifications and subscribers.<br>Important:<br>Only one of `BudgetLimit` or `PlannedBudgetLimits` can be present in the syntax at one time. Use the syntax that matches your use case. The Request Syntax section shows the `BudgetLimit` syntax. For `PlannedBudgetLimits`, see the [Examples](https://docs.aws.amazon.com/aws-cost-management/latest/APIReference/API_budgets_CreateBudget.html#API_CreateBudget_Examples) section.<br>Similarly, only one set of filter and metric selections can be present in the syntax at one time. Either `FilterExpression` and `Metrics` or `CostFilters` and `CostTypes`, not both or a different combination. We recommend using `FilterExpression` and `Metrics` as they provide more flexible and powerful filtering capabilities. The Request Syntax section shows the `FilterExpression`/`Metrics` syntax.
- HTTP: `POST /` with `X-Amz-Target: AWSBudgetServiceGateway.CreateBudget`
- CLI: `aws budgets create-budget`
- boto3: `create_budget` (client `budgets`)
- IAM actions: `budgets:ModifyBudget`, `budgets:TagResource`, `aws-portal:ModifyBilling`

Request (`CreateBudgetRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `AccountId` | string | yes | length 12..12; pattern `^\d{12}$` | The `accountId` that is associated with the budget. |
| `Budget` | [Budget](shapes-1.md#budget) | yes |  | The budget object that you want to create. |
| `NotificationsWithSubscribers` | list<[NotificationWithSubscribers](shapes-1.md#notificationwithsubscribers)> | no | length 0..10 | A notification that you want to associate with a budget. A budget can have up to five notifications, and each notification can have one SNS subscriber and up to 10 email subscribers. If you include notifications and subscribers in your `CreateBudget` call, Amazon Web Services creates the notifications and subscribers for you. |
| `ResourceTags` | list<[ResourceTag](shapes-1.md#resourcetag)> | no | length 0..200 | An optional list of tags to associate with the specified budget. Each tag consists of a key and a value, and each key must be unique for the resource. |

Response (`CreateBudgetResponse`):

(no members)

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`BillingViewHealthStatusException`](shapes-1.md#billingviewhealthstatusexception), [`CreationLimitExceededException`](shapes-1.md#creationlimitexceededexception), [`DuplicateRecordException`](shapes-1.md#duplicaterecordexception), [`InternalErrorException`](shapes-1.md#internalerrorexception), [`InvalidParameterException`](shapes-1.md#invalidparameterexception), [`NotFoundException`](shapes-1.md#notfoundexception), [`ServiceQuotaExceededException`](shapes-1.md#servicequotaexceededexception), [`ThrottlingException`](shapes-1.md#throttlingexception)

### `CreateBudgetAction`

- Creates a budget action.
- HTTP: `POST /` with `X-Amz-Target: AWSBudgetServiceGateway.CreateBudgetAction`
- CLI: `aws budgets create-budget-action`
- boto3: `create_budget_action` (client `budgets`)
- IAM actions: `budgets:CreateBudgetAction`, `budgets:TagResource`, `aws-portal:ModifyBilling`, `iam:PassRole`

Request (`CreateBudgetActionRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `AccountId` | string | yes | length 12..12; pattern `^\d{12}$` |  |
| `BudgetName` | string | yes | length 1..100; pattern `^(?![^:\\]*/action/\|(?i).*<script>.*</script>.*)[^:\\]+$` |  |
| `NotificationType` | [NotificationType](shapes-1.md#notificationtype) | yes |  |  |
| `ActionType` | [ActionType](shapes-1.md#actiontype) | yes |  | The type of action. This defines the type of tasks that can be carried out by this action. This field also determines the format for definition. |
| `ActionThreshold` | [ActionThreshold](shapes-1.md#actionthreshold) | yes |  |  |
| `Definition` | [Definition](shapes-1.md#definition) | yes |  |  |
| `ExecutionRoleArn` | string | yes | length 32..618; pattern `^arn:aws(-eusc\|-cn\|-us-gov\|-iso\|-iso-[a-z]{1})?:iam::\d{12}:role(\u002F[\u0021-\u007F]+\u002F\|\u002F)[\w+=,.@-]+$` | The role passed for action execution and reversion. Roles and actions must be in the same account. |
| `ApprovalModel` | [ApprovalModel](shapes-1.md#approvalmodel) | yes |  | This specifies if the action needs manual or automatic approval. |
| `Subscribers` | list<[Subscriber](shapes-1.md#subscriber)> | yes | length 1..11 |  |
| `ResourceTags` | list<[ResourceTag](shapes-1.md#resourcetag)> | no | length 0..200 | An optional list of tags to associate with the specified budget action. Each tag consists of a key and a value, and each key must be unique for the resource. |

Response (`CreateBudgetActionResponse`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `AccountId` | string | length 12..12; pattern `^\d{12}$` |  |
| `BudgetName` | string | length 1..100; pattern `^(?![^:\\]*/action/\|(?i).*<script>.*</script>.*)[^:\\]+$` |  |
| `ActionId` | string | length 36..36; pattern `^[a-fA-F0-9]{8}-[a-fA-F0-9]{4}-[a-fA-F0-9]{4}-[a-fA-F0-9]{4}-[a-fA-F0-9]{12}$` | A system-generated universally unique identifier (UUID) for the action. |

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`CreationLimitExceededException`](shapes-1.md#creationlimitexceededexception), [`DuplicateRecordException`](shapes-1.md#duplicaterecordexception), [`InternalErrorException`](shapes-1.md#internalerrorexception), [`InvalidParameterException`](shapes-1.md#invalidparameterexception), [`NotFoundException`](shapes-1.md#notfoundexception), [`ServiceQuotaExceededException`](shapes-1.md#servicequotaexceededexception), [`ThrottlingException`](shapes-1.md#throttlingexception)

### `CreateNotification`

- Creates a notification. You must create the budget before you create the associated notification.
- HTTP: `POST /` with `X-Amz-Target: AWSBudgetServiceGateway.CreateNotification`
- CLI: `aws budgets create-notification`
- boto3: `create_notification` (client `budgets`)
- IAM actions: `budgets:ModifyBudget`, `aws-portal:ModifyBilling`

Request (`CreateNotificationRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `AccountId` | string | yes | length 12..12; pattern `^\d{12}$` | The `accountId` that is associated with the budget that you want to create a notification for. |
| `BudgetName` | string | yes | length 1..100; pattern `^(?![^:\\]*/action/\|(?i).*<script>.*</script>.*)[^:\\]+$` | The name of the budget that you want Amazon Web Services to notify you about. Budget names must be unique within an account. |
| `Notification` | [Notification](shapes-1.md#notification) | yes |  | The notification that you want to create. |
| `Subscribers` | list<[Subscriber](shapes-1.md#subscriber)> | yes | length 1..11 | A list of subscribers that you want to associate with the notification. Each notification can have one SNS subscriber and up to 10 email subscribers. |

Response (`CreateNotificationResponse`):

(no members)

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`CreationLimitExceededException`](shapes-1.md#creationlimitexceededexception), [`DuplicateRecordException`](shapes-1.md#duplicaterecordexception), [`InternalErrorException`](shapes-1.md#internalerrorexception), [`InvalidParameterException`](shapes-1.md#invalidparameterexception), [`NotFoundException`](shapes-1.md#notfoundexception), [`ThrottlingException`](shapes-1.md#throttlingexception)

### `CreateSubscriber`

- Creates a subscriber. You must create the associated budget and notification before you create the subscriber.
- HTTP: `POST /` with `X-Amz-Target: AWSBudgetServiceGateway.CreateSubscriber`
- CLI: `aws budgets create-subscriber`
- boto3: `create_subscriber` (client `budgets`)
- IAM actions: `budgets:ModifyBudget`, `aws-portal:ModifyBilling`

Request (`CreateSubscriberRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `AccountId` | string | yes | length 12..12; pattern `^\d{12}$` | The `accountId` that is associated with the budget that you want to create a subscriber for. |
| `BudgetName` | string | yes | length 1..100; pattern `^(?![^:\\]*/action/\|(?i).*<script>.*</script>.*)[^:\\]+$` | The name of the budget that you want to subscribe to. Budget names must be unique within an account. |
| `Notification` | [Notification](shapes-1.md#notification) | yes |  | The notification that you want to create a subscriber for. |
| `Subscriber` | [Subscriber](shapes-1.md#subscriber) | yes |  | The subscriber that you want to associate with a budget notification. |

Response (`CreateSubscriberResponse`):

(no members)

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`CreationLimitExceededException`](shapes-1.md#creationlimitexceededexception), [`DuplicateRecordException`](shapes-1.md#duplicaterecordexception), [`InternalErrorException`](shapes-1.md#internalerrorexception), [`InvalidParameterException`](shapes-1.md#invalidparameterexception), [`NotFoundException`](shapes-1.md#notfoundexception), [`ThrottlingException`](shapes-1.md#throttlingexception)

### `DeleteBudget`

- Deletes a budget. You can delete your budget at any time.<br>Important:<br>Deleting a budget also deletes the notifications and subscribers that are associated with that budget.
- HTTP: `POST /` with `X-Amz-Target: AWSBudgetServiceGateway.DeleteBudget`
- CLI: `aws budgets delete-budget`
- boto3: `delete_budget` (client `budgets`)
- IAM actions: `budgets:ModifyBudget`, `aws-portal:ModifyBilling`

Request (`DeleteBudgetRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `AccountId` | string | yes | length 12..12; pattern `^\d{12}$` | The `accountId` that is associated with the budget that you want to delete. |
| `BudgetName` | string | yes | length 1..100; pattern `^(?![^:\\]*/action/\|(?i).*<script>.*</script>.*)[^:\\]+$` | The name of the budget that you want to delete. |

Response (`DeleteBudgetResponse`):

(no members)

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`InternalErrorException`](shapes-1.md#internalerrorexception), [`InvalidParameterException`](shapes-1.md#invalidparameterexception), [`NotFoundException`](shapes-1.md#notfoundexception), [`ThrottlingException`](shapes-1.md#throttlingexception)

### `DeleteBudgetAction`

- Deletes a budget action.
- HTTP: `POST /` with `X-Amz-Target: AWSBudgetServiceGateway.DeleteBudgetAction`
- CLI: `aws budgets delete-budget-action`
- boto3: `delete_budget_action` (client `budgets`)
- IAM actions: `budgets:DeleteBudgetAction`, `aws-portal:ModifyBilling`

Request (`DeleteBudgetActionRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `AccountId` | string | yes | length 12..12; pattern `^\d{12}$` |  |
| `BudgetName` | string | yes | length 1..100; pattern `^(?![^:\\]*/action/\|(?i).*<script>.*</script>.*)[^:\\]+$` |  |
| `ActionId` | string | yes | length 36..36; pattern `^[a-fA-F0-9]{8}-[a-fA-F0-9]{4}-[a-fA-F0-9]{4}-[a-fA-F0-9]{4}-[a-fA-F0-9]{12}$` | A system-generated universally unique identifier (UUID) for the action. |

Response (`DeleteBudgetActionResponse`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `AccountId` | string | length 12..12; pattern `^\d{12}$` |  |
| `BudgetName` | string | length 1..100; pattern `^(?![^:\\]*/action/\|(?i).*<script>.*</script>.*)[^:\\]+$` |  |
| `Action` | [Action](shapes-1.md#action) |  |  |

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`InternalErrorException`](shapes-1.md#internalerrorexception), [`InvalidParameterException`](shapes-1.md#invalidparameterexception), [`NotFoundException`](shapes-1.md#notfoundexception), [`ResourceLockedException`](shapes-1.md#resourcelockedexception), [`ThrottlingException`](shapes-1.md#throttlingexception)

### `DeleteNotification`

- Deletes a notification.<br>Important:<br>Deleting a notification also deletes the subscribers that are associated with the notification.
- HTTP: `POST /` with `X-Amz-Target: AWSBudgetServiceGateway.DeleteNotification`
- CLI: `aws budgets delete-notification`
- boto3: `delete_notification` (client `budgets`)
- IAM actions: `budgets:ModifyBudget`, `aws-portal:ModifyBilling`

Request (`DeleteNotificationRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `AccountId` | string | yes | length 12..12; pattern `^\d{12}$` | The `accountId` that is associated with the budget whose notification you want to delete. |
| `BudgetName` | string | yes | length 1..100; pattern `^(?![^:\\]*/action/\|(?i).*<script>.*</script>.*)[^:\\]+$` | The name of the budget whose notification you want to delete. |
| `Notification` | [Notification](shapes-1.md#notification) | yes |  | The notification that you want to delete. |

Response (`DeleteNotificationResponse`):

(no members)

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`InternalErrorException`](shapes-1.md#internalerrorexception), [`InvalidParameterException`](shapes-1.md#invalidparameterexception), [`NotFoundException`](shapes-1.md#notfoundexception), [`ThrottlingException`](shapes-1.md#throttlingexception)

### `DeleteSubscriber`

- Deletes a subscriber.<br>Important:<br>Deleting the last subscriber to a notification also deletes the notification.
- HTTP: `POST /` with `X-Amz-Target: AWSBudgetServiceGateway.DeleteSubscriber`
- CLI: `aws budgets delete-subscriber`
- boto3: `delete_subscriber` (client `budgets`)
- IAM actions: `budgets:ModifyBudget`, `aws-portal:ModifyBilling`

Request (`DeleteSubscriberRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `AccountId` | string | yes | length 12..12; pattern `^\d{12}$` | The `accountId` that is associated with the budget whose subscriber you want to delete. |
| `BudgetName` | string | yes | length 1..100; pattern `^(?![^:\\]*/action/\|(?i).*<script>.*</script>.*)[^:\\]+$` | The name of the budget whose subscriber you want to delete. |
| `Notification` | [Notification](shapes-1.md#notification) | yes |  | The notification whose subscriber you want to delete. |
| `Subscriber` | [Subscriber](shapes-1.md#subscriber) | yes |  | The subscriber that you want to delete. |

Response (`DeleteSubscriberResponse`):

(no members)

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`InternalErrorException`](shapes-1.md#internalerrorexception), [`InvalidParameterException`](shapes-1.md#invalidparameterexception), [`NotFoundException`](shapes-1.md#notfoundexception), [`ThrottlingException`](shapes-1.md#throttlingexception)

### `DescribeBudget`

- Describes a budget.<br>Important:<br>The Request Syntax section shows the `BudgetLimit` syntax. For `PlannedBudgetLimits`, see the [Examples](https://docs.aws.amazon.com/aws-cost-management/latest/APIReference/API_budgets_DescribeBudget.html#API_DescribeBudget_Examples) section.
- HTTP: `POST /` with `X-Amz-Target: AWSBudgetServiceGateway.DescribeBudget`
- CLI: `aws budgets describe-budget`
- boto3: `describe_budget` (client `budgets`)
- IAM actions: `budgets:ViewBudget`, `aws-portal:ViewBilling`

Request (`DescribeBudgetRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `AccountId` | string | yes | length 12..12; pattern `^\d{12}$` | The `accountId` that is associated with the budget that you want a description of. |
| `BudgetName` | string | yes | length 1..100; pattern `^(?![^:\\]*/action/\|(?i).*<script>.*</script>.*)[^:\\]+$` | The name of the budget that you want a description of. |
| `ShowFilterExpression` | boolean | no |  | Specifies whether the response includes the filter expression associated with the budget. By showing the filter expression, you can see detailed filtering logic applied to the budget, such as Amazon Web Services services or tags that are being tracked. |

Response (`DescribeBudgetResponse`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `Budget` | [Budget](shapes-1.md#budget) |  | The description of the budget. |

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`InternalErrorException`](shapes-1.md#internalerrorexception), [`InvalidParameterException`](shapes-1.md#invalidparameterexception), [`NotFoundException`](shapes-1.md#notfoundexception), [`ThrottlingException`](shapes-1.md#throttlingexception)

### `DescribeBudgetAction`

- Describes a budget action detail.
- HTTP: `POST /` with `X-Amz-Target: AWSBudgetServiceGateway.DescribeBudgetAction`
- CLI: `aws budgets describe-budget-action`
- boto3: `describe_budget_action` (client `budgets`)
- IAM actions: `budgets:DescribeBudgetAction`, `aws-portal:ViewBilling`

Request (`DescribeBudgetActionRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `AccountId` | string | yes | length 12..12; pattern `^\d{12}$` |  |
| `BudgetName` | string | yes | length 1..100; pattern `^(?![^:\\]*/action/\|(?i).*<script>.*</script>.*)[^:\\]+$` |  |
| `ActionId` | string | yes | length 36..36; pattern `^[a-fA-F0-9]{8}-[a-fA-F0-9]{4}-[a-fA-F0-9]{4}-[a-fA-F0-9]{4}-[a-fA-F0-9]{12}$` | A system-generated universally unique identifier (UUID) for the action. |

Response (`DescribeBudgetActionResponse`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `AccountId` | string | length 12..12; pattern `^\d{12}$` |  |
| `BudgetName` | string | length 1..100; pattern `^(?![^:\\]*/action/\|(?i).*<script>.*</script>.*)[^:\\]+$` |  |
| `Action` | [Action](shapes-1.md#action) |  | A budget action resource. |

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`InternalErrorException`](shapes-1.md#internalerrorexception), [`InvalidParameterException`](shapes-1.md#invalidparameterexception), [`NotFoundException`](shapes-1.md#notfoundexception), [`ThrottlingException`](shapes-1.md#throttlingexception)

### `DescribeBudgetActionHistories`

- Describes a budget action history detail.
- HTTP: `POST /` with `X-Amz-Target: AWSBudgetServiceGateway.DescribeBudgetActionHistories`
- CLI: `aws budgets describe-budget-action-histories`
- boto3: `describe_budget_action_histories` (client `budgets`)
- IAM actions: `budgets:DescribeBudgetActionHistories`, `aws-portal:ViewBilling`
- Paginated: inputToken `NextToken`, outputToken `NextToken`, items `ActionHistories`, pageSize `MaxResults`

Request (`DescribeBudgetActionHistoriesRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `AccountId` | string | yes | length 12..12; pattern `^\d{12}$` |  |
| `BudgetName` | string | yes | length 1..100; pattern `^(?![^:\\]*/action/\|(?i).*<script>.*</script>.*)[^:\\]+$` |  |
| `ActionId` | string | yes | length 36..36; pattern `^[a-fA-F0-9]{8}-[a-fA-F0-9]{4}-[a-fA-F0-9]{4}-[a-fA-F0-9]{4}-[a-fA-F0-9]{12}$` | A system-generated universally unique identifier (UUID) for the action. |
| `TimePeriod` | [TimePeriod](shapes-1.md#timeperiod) | no |  |  |
| `MaxResults` | integer | no | range 1..100 |  |
| `NextToken` | string | no | length 0..2147483647; pattern `.*` |  |

Response (`DescribeBudgetActionHistoriesResponse`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `ActionHistories` | list<[ActionHistory](shapes-1.md#actionhistory)> | length 0..100 | The historical record of the budget action resource. |
| `NextToken` | string | length 0..2147483647; pattern `.*` |  |

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`InternalErrorException`](shapes-1.md#internalerrorexception), [`InvalidNextTokenException`](shapes-1.md#invalidnexttokenexception), [`InvalidParameterException`](shapes-1.md#invalidparameterexception), [`NotFoundException`](shapes-1.md#notfoundexception), [`ThrottlingException`](shapes-1.md#throttlingexception)

### `DescribeBudgetActionsForAccount`

- Describes all of the budget actions for an account.
- HTTP: `POST /` with `X-Amz-Target: AWSBudgetServiceGateway.DescribeBudgetActionsForAccount`
- CLI: `aws budgets describe-budget-actions-for-account`
- boto3: `describe_budget_actions_for_account` (client `budgets`)
- IAM actions: `budgets:DescribeBudgetActionsForAccount`, `aws-portal:ViewBilling`
- Paginated: inputToken `NextToken`, outputToken `NextToken`, items `Actions`, pageSize `MaxResults`

Request (`DescribeBudgetActionsForAccountRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `AccountId` | string | yes | length 12..12; pattern `^\d{12}$` |  |
| `MaxResults` | integer | no | range 1..100 |  |
| `NextToken` | string | no | length 0..2147483647; pattern `.*` |  |
| `Metrics` | list<[Metric](shapes-1.md#metric)> | no | length 1..10 | The metrics to filter by. If you specify this parameter, the response includes only the actions for budgets that use one of the specified metrics. |

Response (`DescribeBudgetActionsForAccountResponse`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `Actions` | list<[Action](shapes-1.md#action)> | length 0..100 | A list of the budget action resources information. |
| `NextToken` | string | length 0..2147483647; pattern `.*` |  |

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`InternalErrorException`](shapes-1.md#internalerrorexception), [`InvalidNextTokenException`](shapes-1.md#invalidnexttokenexception), [`InvalidParameterException`](shapes-1.md#invalidparameterexception), [`ThrottlingException`](shapes-1.md#throttlingexception)

### `DescribeBudgetActionsForBudget`

- Describes all of the budget actions for a budget.
- HTTP: `POST /` with `X-Amz-Target: AWSBudgetServiceGateway.DescribeBudgetActionsForBudget`
- CLI: `aws budgets describe-budget-actions-for-budget`
- boto3: `describe_budget_actions_for_budget` (client `budgets`)
- IAM actions: `budgets:DescribeBudgetActionsForBudget`, `aws-portal:ViewBilling`
- Paginated: inputToken `NextToken`, outputToken `NextToken`, items `Actions`, pageSize `MaxResults`

Request (`DescribeBudgetActionsForBudgetRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `AccountId` | string | yes | length 12..12; pattern `^\d{12}$` |  |
| `BudgetName` | string | yes | length 1..100; pattern `^(?![^:\\]*/action/\|(?i).*<script>.*</script>.*)[^:\\]+$` |  |
| `MaxResults` | integer | no | range 1..100 |  |
| `NextToken` | string | no | length 0..2147483647; pattern `.*` |  |

Response (`DescribeBudgetActionsForBudgetResponse`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `Actions` | list<[Action](shapes-1.md#action)> | length 0..100 | A list of the budget action resources information. |
| `NextToken` | string | length 0..2147483647; pattern `.*` |  |

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`InternalErrorException`](shapes-1.md#internalerrorexception), [`InvalidNextTokenException`](shapes-1.md#invalidnexttokenexception), [`InvalidParameterException`](shapes-1.md#invalidparameterexception), [`NotFoundException`](shapes-1.md#notfoundexception), [`ThrottlingException`](shapes-1.md#throttlingexception)

### `DescribeBudgetNotificationsForAccount`

- Lists the budget names and notifications that are associated with an account.
- HTTP: `POST /` with `X-Amz-Target: AWSBudgetServiceGateway.DescribeBudgetNotificationsForAccount`
- CLI: `aws budgets describe-budget-notifications-for-account`
- boto3: `describe_budget_notifications_for_account` (client `budgets`)
- IAM actions: `budgets:ViewBudget`, `aws-portal:ViewBilling`
- Paginated: inputToken `NextToken`, outputToken `NextToken`, items `BudgetNotificationsForAccount`, pageSize `MaxResults`

Request (`DescribeBudgetNotificationsForAccountRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `AccountId` | string | yes | length 12..12; pattern `^\d{12}$` |  |
| `MaxResults` | integer | no | range 1..1000 | An integer that represents how many budgets a paginated response contains. The default is 50. |
| `NextToken` | string | no | length 0..2147483647; pattern `.*` |  |
| `Metrics` | list<[Metric](shapes-1.md#metric)> | no | length 1..10 | The metrics to filter by. If you specify this parameter, the response includes only the notifications for budgets that use one of the specified metrics. |

Response (`DescribeBudgetNotificationsForAccountResponse`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `BudgetNotificationsForAccount` | list<[BudgetNotificationsForAccount](shapes-1.md#budgetnotificationsforaccount)> | length 0..1000 | A list of budget names and associated notifications for an account. |
| `NextToken` | string | length 0..2147483647; pattern `.*` |  |

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`ExpiredNextTokenException`](shapes-1.md#expirednexttokenexception), [`InternalErrorException`](shapes-1.md#internalerrorexception), [`InvalidNextTokenException`](shapes-1.md#invalidnexttokenexception), [`InvalidParameterException`](shapes-1.md#invalidparameterexception), [`NotFoundException`](shapes-1.md#notfoundexception), [`ThrottlingException`](shapes-1.md#throttlingexception)

### `DescribeBudgetPerformanceHistory`

- Describes the history for `DAILY`, `MONTHLY`, and `QUARTERLY` budgets. Budget history isn't available for `ANNUAL` budgets.
- HTTP: `POST /` with `X-Amz-Target: AWSBudgetServiceGateway.DescribeBudgetPerformanceHistory`
- CLI: `aws budgets describe-budget-performance-history`
- boto3: `describe_budget_performance_history` (client `budgets`)
- IAM actions: `budgets:ViewBudget`, `aws-portal:ViewBilling`
- Paginated: inputToken `NextToken`, outputToken `NextToken`, pageSize `MaxResults`

Request (`DescribeBudgetPerformanceHistoryRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `AccountId` | string | yes | length 12..12; pattern `^\d{12}$` |  |
| `BudgetName` | string | yes | length 1..100; pattern `^(?![^:\\]*/action/\|(?i).*<script>.*</script>.*)[^:\\]+$` |  |
| `TimePeriod` | [TimePeriod](shapes-1.md#timeperiod) | no |  | Retrieves how often the budget went into an `ALARM` state for the specified time period. |
| `MaxResults` | integer | no | range 1..100 |  |
| `NextToken` | string | no | length 0..2147483647; pattern `.*` |  |

Response (`DescribeBudgetPerformanceHistoryResponse`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `BudgetPerformanceHistory` | [BudgetPerformanceHistory](shapes-1.md#budgetperformancehistory) |  | The history of how often the budget has gone into an `ALARM` state.<br>For `DAILY` budgets, the history saves the state of the budget for the last 60 days. For `MONTHLY` budgets, the history saves the state of the budget for the current month plus the last 12 months. For `QUARTERLY` budgets, the history saves the state of the budget for the last four quarters. |
| `NextToken` | string | length 0..2147483647; pattern `.*` |  |

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`BillingViewHealthStatusException`](shapes-1.md#billingviewhealthstatusexception), [`ExpiredNextTokenException`](shapes-1.md#expirednexttokenexception), [`InternalErrorException`](shapes-1.md#internalerrorexception), [`InvalidNextTokenException`](shapes-1.md#invalidnexttokenexception), [`InvalidParameterException`](shapes-1.md#invalidparameterexception), [`NotFoundException`](shapes-1.md#notfoundexception), [`ThrottlingException`](shapes-1.md#throttlingexception)

### `DescribeBudgetSpend`

- Describes the spend of a budget for the budget's current period. Use this operation with a budget that uses the `PublicOnDemandCost` or `EstimatedContractedCost` metric.<br>By default, the response has one row for each budget limit. If the budget has `BudgetLimitDimensions`, set `GroupBy` to the budget's `SpendAttributions` key to get one row for each principal instead. Use `FilterExpression` to return only some principals. Rows are sorted by spend, from highest to lowest.<br>Results are paginated. Use the `NextToken` parameter to retrieve additional results.
- HTTP: `POST /` with `X-Amz-Target: AWSBudgetServiceGateway.DescribeBudgetSpend`
- CLI: `aws budgets describe-budget-spend`
- boto3: `describe_budget_spend` (client `budgets`)
- IAM actions: `aws-portal:ViewBilling`
- Paginated: inputToken `NextToken`, outputToken `NextToken`, items `SpendByGroup`, pageSize `MaxResults`

Request (`DescribeBudgetSpendRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `AccountId` | string | yes | length 12..12; pattern `^\d{12}$` | The `accountId` that is associated with the budget. |
| `BudgetName` | string | yes | length 1..100; pattern `^(?![^:\\]*/action/\|(?i).*<script>.*</script>.*)[^:\\]+$` | The name of the budget whose spend you want to describe. |
| `GroupBy` | list<[GroupDefinition](shapes-1.md#groupdefinition)> | no | length 0..2 | How to group the spend. You can specify no entry or one entry. To get one row for each principal, specify one `DIMENSION` entry whose key is the budget's `SpendAttributions` value. If you don't specify `GroupBy`, the response uses the budget's `BudgetLimitDimensions`. |
| `FilterExpression` | [Expression](shapes-1.md#expression) | no |  | The principals to return spend for. Specify one `Dimensions` clause whose key is the budget's `SpendAttributions` value, with the `EQUALS` match option and 1 to 20 principal IDs. If you don't specify `FilterExpression`, Amazon Web Services Budgets returns spend for every principal that has spend in the budget. |
| `MaxResults` | integer | no | range 1..1000 | The maximum number of results to return in one page. Valid range is 1 to 1000. If you don't specify `MaxResults`, the default is 100. |
| `NextToken` | string | no | length 1..4096; pattern `^[A-Za-z0-9+/=_-]+$`; sensitive | The pagination token that you include in your request to indicate the next set of results that you want to retrieve. |

Response (`DescribeBudgetSpendResponse`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `BudgetLimit` | [Spend](shapes-1.md#spend) |  | The budget limit of the budget. |
| `BudgetLimitDimensions` | list<[BudgetLimitDimension](shapes-1.md#budgetlimitdimension)> | length 0..1 | The dimension that the budget limit applies to. With this value and `BudgetLimit`, you can tell whether a row is a principal's own limit or a share of a limit for all principals. |
| `GroupDefinitions` | list<[GroupDefinition](shapes-1.md#groupdefinition)> | length 0..2 | The grouping that the response uses. The `Keys` of each row in `SpendByGroup` follow this order. |
| `SpendByGroup` | list<[SpendGroup](shapes-1.md#spendgroup)> |  | The rows of spend for the current period. |
| `TimePeriod` | [TimePeriod](shapes-1.md#timeperiod) |  | The current period of the budget. |
| `LastUpdatedTime` | timestamp |  | The time when Amazon Web Services Budgets last updated the spend for the current period. |
| `NextToken` | string | length 1..4096; pattern `^[A-Za-z0-9+/=_-]+$`; sensitive | The pagination token in the service response that indicates the next set of results that you can retrieve. |

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`ExpiredNextTokenException`](shapes-1.md#expirednexttokenexception), [`InternalErrorException`](shapes-1.md#internalerrorexception), [`InvalidNextTokenException`](shapes-1.md#invalidnexttokenexception), [`InvalidParameterException`](shapes-1.md#invalidparameterexception), [`NotFoundException`](shapes-1.md#notfoundexception), [`ThrottlingException`](shapes-1.md#throttlingexception)

### `DescribeBudgetSpendForPrincipal`

- Describes one principal's spend in each user-based budget in the account, for each budget's current period. A user-based budget uses the `PublicOnDemandCost` or `EstimatedContractedCost` metric.<br>Results are paginated. Use the `NextToken` parameter to retrieve additional results.
- HTTP: `POST /` with `X-Amz-Target: AWSBudgetServiceGateway.DescribeBudgetSpendForPrincipal`
- CLI: `aws budgets describe-budget-spend-for-principal`
- boto3: `describe_budget_spend_for_principal` (client `budgets`)
- IAM actions: `budgets:ViewBudget`, `aws-portal:ViewBilling`
- Paginated: inputToken `NextToken`, outputToken `NextToken`, items `SpendByBudget`, pageSize `MaxResults`

Request (`DescribeBudgetSpendForPrincipalRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `AccountId` | string | yes | length 12..12; pattern `^\d{12}$` | The `accountId` that is associated with the budgets. |
| `Principal` | [SpendPrincipal](shapes-1.md#spendprincipal) | yes |  | The principal whose spend you want to describe. |
| `MaxResults` | integer | no | range 1..1000 | The maximum number of results to return in one page. Valid range is 1 to 1000. If you don't specify `MaxResults`, the default is 100. |
| `NextToken` | string | no | length 1..4096; pattern `^[A-Za-z0-9+/=_-]+$`; sensitive | The pagination token that you include in your request to indicate the next set of results that you want to retrieve. |

Response (`DescribeBudgetSpendForPrincipalResponse`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `SpendByBudget` | list<[PerBudgetSpendItem](shapes-1.md#perbudgetspenditem)> |  | The principal's spend in each budget. Each item has the budget's own current period. |
| `NextToken` | string | length 1..4096; pattern `^[A-Za-z0-9+/=_-]+$`; sensitive | The pagination token in the service response that indicates the next set of results that you can retrieve. |

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`ExpiredNextTokenException`](shapes-1.md#expirednexttokenexception), [`InternalErrorException`](shapes-1.md#internalerrorexception), [`InvalidNextTokenException`](shapes-1.md#invalidnexttokenexception), [`InvalidParameterException`](shapes-1.md#invalidparameterexception), [`ThrottlingException`](shapes-1.md#throttlingexception)

### `DescribeBudgets`

- Lists the budgets that are associated with an account.<br>Important:<br>The Request Syntax section shows the `BudgetLimit` syntax. For `PlannedBudgetLimits`, see the [Examples](https://docs.aws.amazon.com/aws-cost-management/latest/APIReference/API_budgets_DescribeBudgets.html#API_DescribeBudgets_Examples) section.
- HTTP: `POST /` with `X-Amz-Target: AWSBudgetServiceGateway.DescribeBudgets`
- CLI: `aws budgets describe-budgets`
- boto3: `describe_budgets` (client `budgets`)
- IAM actions: `budgets:ViewBudget`, `aws-portal:ViewBilling`
- Paginated: inputToken `NextToken`, outputToken `NextToken`, items `Budgets`, pageSize `MaxResults`

Request (`DescribeBudgetsRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `AccountId` | string | yes | length 12..12; pattern `^\d{12}$` | The `accountId` that is associated with the budgets that you want to describe. |
| `MaxResults` | integer | no | range 1..1000 | An integer that represents how many budgets a paginated response contains. The default is 100. |
| `NextToken` | string | no | length 0..2147483647; pattern `.*` | The pagination token that you include in your request to indicate the next set of results that you want to retrieve. |
| `ShowFilterExpression` | boolean | no |  | Specifies whether the response includes the filter expression associated with the budgets. By showing the filter expression, you can see detailed filtering logic applied to the budgets, such as Amazon Web Services services or tags that are being tracked. |
| `Metrics` | list<[Metric](shapes-1.md#metric)> | no | length 1..10 | The metrics to filter by. If you specify this parameter, the response includes only budgets that use one of the specified metrics. |

Response (`DescribeBudgetsResponse`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `Budgets` | list<[Budget](shapes-1.md#budget)> |  | A list of budgets. |
| `NextToken` | string | length 0..2147483647; pattern `.*` | The pagination token in the service response that indicates the next set of results that you can retrieve. |

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`ExpiredNextTokenException`](shapes-1.md#expirednexttokenexception), [`InternalErrorException`](shapes-1.md#internalerrorexception), [`InvalidNextTokenException`](shapes-1.md#invalidnexttokenexception), [`InvalidParameterException`](shapes-1.md#invalidparameterexception), [`NotFoundException`](shapes-1.md#notfoundexception), [`ThrottlingException`](shapes-1.md#throttlingexception)

### `DescribeNotificationsForBudget`

- Lists the notifications that are associated with a budget.
- HTTP: `POST /` with `X-Amz-Target: AWSBudgetServiceGateway.DescribeNotificationsForBudget`
- CLI: `aws budgets describe-notifications-for-budget`
- boto3: `describe_notifications_for_budget` (client `budgets`)
- IAM actions: `budgets:ViewBudget`, `aws-portal:ViewBilling`
- Paginated: inputToken `NextToken`, outputToken `NextToken`, items `Notifications`, pageSize `MaxResults`

Request (`DescribeNotificationsForBudgetRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `AccountId` | string | yes | length 12..12; pattern `^\d{12}$` | The `accountId` that is associated with the budget whose notifications you want descriptions of. |
| `BudgetName` | string | yes | length 1..100; pattern `^(?![^:\\]*/action/\|(?i).*<script>.*</script>.*)[^:\\]+$` | The name of the budget whose notifications you want descriptions of. |
| `MaxResults` | integer | no | range 1..100 | An optional integer that represents how many entries a paginated response contains. |
| `NextToken` | string | no | length 0..2147483647; pattern `.*` | The pagination token that you include in your request to indicate the next set of results that you want to retrieve. |

Response (`DescribeNotificationsForBudgetResponse`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `Notifications` | list<[Notification](shapes-1.md#notification)> |  | A list of notifications that are associated with a budget. |
| `NextToken` | string | length 0..2147483647; pattern `.*` | The pagination token in the service response that indicates the next set of results that you can retrieve. |

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`ExpiredNextTokenException`](shapes-1.md#expirednexttokenexception), [`InternalErrorException`](shapes-1.md#internalerrorexception), [`InvalidNextTokenException`](shapes-1.md#invalidnexttokenexception), [`InvalidParameterException`](shapes-1.md#invalidparameterexception), [`NotFoundException`](shapes-1.md#notfoundexception), [`ThrottlingException`](shapes-1.md#throttlingexception)

### `DescribeSubscribersForNotification`

- Lists the subscribers that are associated with a notification.
- HTTP: `POST /` with `X-Amz-Target: AWSBudgetServiceGateway.DescribeSubscribersForNotification`
- CLI: `aws budgets describe-subscribers-for-notification`
- boto3: `describe_subscribers_for_notification` (client `budgets`)
- IAM actions: `budgets:ViewBudget`, `aws-portal:ViewBilling`
- Paginated: inputToken `NextToken`, outputToken `NextToken`, items `Subscribers`, pageSize `MaxResults`

Request (`DescribeSubscribersForNotificationRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `AccountId` | string | yes | length 12..12; pattern `^\d{12}$` | The `accountId` that is associated with the budget whose subscribers you want descriptions of. |
| `BudgetName` | string | yes | length 1..100; pattern `^(?![^:\\]*/action/\|(?i).*<script>.*</script>.*)[^:\\]+$` | The name of the budget whose subscribers you want descriptions of. |
| `Notification` | [Notification](shapes-1.md#notification) | yes |  | The notification whose subscribers you want to list. |
| `MaxResults` | integer | no | range 1..100 | An optional integer that represents how many entries a paginated response contains. |
| `NextToken` | string | no | length 0..2147483647; pattern `.*` | The pagination token that you include in your request to indicate the next set of results that you want to retrieve. |

Response (`DescribeSubscribersForNotificationResponse`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `Subscribers` | list<[Subscriber](shapes-1.md#subscriber)> | length 1..11 | A list of subscribers that are associated with a notification. |
| `NextToken` | string | length 0..2147483647; pattern `.*` | The pagination token in the service response that indicates the next set of results that you can retrieve. |

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`ExpiredNextTokenException`](shapes-1.md#expirednexttokenexception), [`InternalErrorException`](shapes-1.md#internalerrorexception), [`InvalidNextTokenException`](shapes-1.md#invalidnexttokenexception), [`InvalidParameterException`](shapes-1.md#invalidparameterexception), [`NotFoundException`](shapes-1.md#notfoundexception), [`ThrottlingException`](shapes-1.md#throttlingexception)

### `ExecuteBudgetAction`

- Executes a budget action.
- HTTP: `POST /` with `X-Amz-Target: AWSBudgetServiceGateway.ExecuteBudgetAction`
- CLI: `aws budgets execute-budget-action`
- boto3: `execute_budget_action` (client `budgets`)
- IAM actions: `budgets:ExecuteBudgetAction`, `aws-portal:ModifyBilling`

Request (`ExecuteBudgetActionRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `AccountId` | string | yes | length 12..12; pattern `^\d{12}$` |  |
| `BudgetName` | string | yes | length 1..100; pattern `^(?![^:\\]*/action/\|(?i).*<script>.*</script>.*)[^:\\]+$` |  |
| `ActionId` | string | yes | length 36..36; pattern `^[a-fA-F0-9]{8}-[a-fA-F0-9]{4}-[a-fA-F0-9]{4}-[a-fA-F0-9]{4}-[a-fA-F0-9]{12}$` | A system-generated universally unique identifier (UUID) for the action. |
| `ExecutionType` | [ExecutionType](shapes-1.md#executiontype) | yes |  | The type of execution. |

Response (`ExecuteBudgetActionResponse`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `AccountId` | string | length 12..12; pattern `^\d{12}$` |  |
| `BudgetName` | string | length 1..100; pattern `^(?![^:\\]*/action/\|(?i).*<script>.*</script>.*)[^:\\]+$` |  |
| `ActionId` | string | length 36..36; pattern `^[a-fA-F0-9]{8}-[a-fA-F0-9]{4}-[a-fA-F0-9]{4}-[a-fA-F0-9]{4}-[a-fA-F0-9]{12}$` | A system-generated universally unique identifier (UUID) for the action. |
| `ExecutionType` | [ExecutionType](shapes-1.md#executiontype) |  | The type of execution. |

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`InternalErrorException`](shapes-1.md#internalerrorexception), [`InvalidParameterException`](shapes-1.md#invalidparameterexception), [`NotFoundException`](shapes-1.md#notfoundexception), [`ResourceLockedException`](shapes-1.md#resourcelockedexception), [`ThrottlingException`](shapes-1.md#throttlingexception)

### `ListTagsForResource`

- Lists tags associated with a budget or budget action resource.
- HTTP: `POST /` with `X-Amz-Target: AWSBudgetServiceGateway.ListTagsForResource`
- CLI: `aws budgets list-tags-for-resource`
- boto3: `list_tags_for_resource` (client `budgets`)
- IAM actions: `budgets:ListTagsForResource`, `aws-portal:ViewBilling`

Request (`ListTagsForResourceRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `ResourceARN` | string | yes | length 1..1011 | The unique identifier for the resource. |

Response (`ListTagsForResourceResponse`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `ResourceTags` | list<[ResourceTag](shapes-1.md#resourcetag)> | length 0..200 | The tags associated with the resource. |

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`InternalErrorException`](shapes-1.md#internalerrorexception), [`InvalidParameterException`](shapes-1.md#invalidparameterexception), [`NotFoundException`](shapes-1.md#notfoundexception), [`ThrottlingException`](shapes-1.md#throttlingexception)

### `TagResource`

- Creates tags for a budget or budget action resource.
- HTTP: `POST /` with `X-Amz-Target: AWSBudgetServiceGateway.TagResource`
- CLI: `aws budgets tag-resource`
- boto3: `tag_resource` (client `budgets`)
- IAM actions: `budgets:TagResource`, `aws-portal:ModifyBilling`

Request (`TagResourceRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `ResourceARN` | string | yes | length 1..1011 | The unique identifier for the resource. |
| `ResourceTags` | list<[ResourceTag](shapes-1.md#resourcetag)> | yes | length 0..200 | The tags associated with the resource. |

Response (`TagResourceResponse`):

(no members)

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`InternalErrorException`](shapes-1.md#internalerrorexception), [`InvalidParameterException`](shapes-1.md#invalidparameterexception), [`NotFoundException`](shapes-1.md#notfoundexception), [`ServiceQuotaExceededException`](shapes-1.md#servicequotaexceededexception), [`ThrottlingException`](shapes-1.md#throttlingexception)

### `UntagResource`

- Deletes tags associated with a budget or budget action resource.
- HTTP: `POST /` with `X-Amz-Target: AWSBudgetServiceGateway.UntagResource`
- CLI: `aws budgets untag-resource`
- boto3: `untag_resource` (client `budgets`)
- IAM actions: `budgets:UntagResource`, `aws-portal:ModifyBilling`

Request (`UntagResourceRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `ResourceARN` | string | yes | length 1..1011 | The unique identifier for the resource. |
| `ResourceTagKeys` | list<string> | yes | length 0..200 | The key that's associated with the tag. |

Response (`UntagResourceResponse`):

(no members)

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`InternalErrorException`](shapes-1.md#internalerrorexception), [`InvalidParameterException`](shapes-1.md#invalidparameterexception), [`NotFoundException`](shapes-1.md#notfoundexception), [`ThrottlingException`](shapes-1.md#throttlingexception)

### `UpdateBudget`

- Updates a budget. You can change every part of a budget except for the `budgetName` and the `calculatedSpend`. When you modify a budget, the `calculatedSpend` drops to zero until Amazon Web Services has new usage data to use for forecasting.<br>Important:<br>Only one of `BudgetLimit` or `PlannedBudgetLimits` can be present in the syntax at one time. Use the syntax that matches your case. The Request Syntax section shows the `BudgetLimit` syntax. For `PlannedBudgetLimits`, see the [Examples](https://docs.aws.amazon.com/aws-cost-management/latest/APIReference/API_budgets_UpdateBudget.html#API_UpdateBudget_Examples) section.<br>Similarly, only one set of filter and metric selections can be present in the syntax at one time. Either `FilterExpression` and `Metrics` or `CostFilters` and `CostTypes`, not both or a different combination. We recommend using `FilterExpression` and `Metrics` as they provide more flexible and powerful filtering capabilities. The Request Syntax section shows the `FilterExpression`/`Metrics` syntax.
- HTTP: `POST /` with `X-Amz-Target: AWSBudgetServiceGateway.UpdateBudget`
- CLI: `aws budgets update-budget`
- boto3: `update_budget` (client `budgets`)
- IAM actions: `budgets:ModifyBudget`, `aws-portal:ModifyBilling`

Request (`UpdateBudgetRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `AccountId` | string | yes | length 12..12; pattern `^\d{12}$` | The `accountId` that is associated with the budget that you want to update. |
| `NewBudget` | [Budget](shapes-1.md#budget) | yes |  | The budget that you want to update your budget to. |

Response (`UpdateBudgetResponse`):

(no members)

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`BillingViewHealthStatusException`](shapes-1.md#billingviewhealthstatusexception), [`InternalErrorException`](shapes-1.md#internalerrorexception), [`InvalidParameterException`](shapes-1.md#invalidparameterexception), [`NotFoundException`](shapes-1.md#notfoundexception), [`ServiceQuotaExceededException`](shapes-1.md#servicequotaexceededexception), [`ThrottlingException`](shapes-1.md#throttlingexception)

### `UpdateBudgetAction`

- Updates a budget action.
- HTTP: `POST /` with `X-Amz-Target: AWSBudgetServiceGateway.UpdateBudgetAction`
- CLI: `aws budgets update-budget-action`
- boto3: `update_budget_action` (client `budgets`)
- IAM actions: `budgets:UpdateBudgetAction`, `aws-portal:ModifyBilling`, `iam:PassRole`

Request (`UpdateBudgetActionRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `AccountId` | string | yes | length 12..12; pattern `^\d{12}$` |  |
| `BudgetName` | string | yes | length 1..100; pattern `^(?![^:\\]*/action/\|(?i).*<script>.*</script>.*)[^:\\]+$` |  |
| `ActionId` | string | yes | length 36..36; pattern `^[a-fA-F0-9]{8}-[a-fA-F0-9]{4}-[a-fA-F0-9]{4}-[a-fA-F0-9]{4}-[a-fA-F0-9]{12}$` | A system-generated universally unique identifier (UUID) for the action. |
| `NotificationType` | [NotificationType](shapes-1.md#notificationtype) | no |  |  |
| `ActionThreshold` | [ActionThreshold](shapes-1.md#actionthreshold) | no |  |  |
| `Definition` | [Definition](shapes-1.md#definition) | no |  |  |
| `ExecutionRoleArn` | string | no | length 32..618; pattern `^arn:aws(-eusc\|-cn\|-us-gov\|-iso\|-iso-[a-z]{1})?:iam::\d{12}:role(\u002F[\u0021-\u007F]+\u002F\|\u002F)[\w+=,.@-]+$` | The role passed for action execution and reversion. Roles and actions must be in the same account. |
| `ApprovalModel` | [ApprovalModel](shapes-1.md#approvalmodel) | no |  | This specifies if the action needs manual or automatic approval. |
| `Subscribers` | list<[Subscriber](shapes-1.md#subscriber)> | no | length 1..11 |  |

Response (`UpdateBudgetActionResponse`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `AccountId` | string | length 12..12; pattern `^\d{12}$` |  |
| `BudgetName` | string | length 1..100; pattern `^(?![^:\\]*/action/\|(?i).*<script>.*</script>.*)[^:\\]+$` |  |
| `OldAction` | [Action](shapes-1.md#action) |  | The previous action resource information. |
| `NewAction` | [Action](shapes-1.md#action) |  | The updated action resource information. |

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`InternalErrorException`](shapes-1.md#internalerrorexception), [`InvalidParameterException`](shapes-1.md#invalidparameterexception), [`NotFoundException`](shapes-1.md#notfoundexception), [`ResourceLockedException`](shapes-1.md#resourcelockedexception), [`ThrottlingException`](shapes-1.md#throttlingexception)

### `UpdateNotification`

- Updates a notification.
- HTTP: `POST /` with `X-Amz-Target: AWSBudgetServiceGateway.UpdateNotification`
- CLI: `aws budgets update-notification`
- boto3: `update_notification` (client `budgets`)
- IAM actions: `budgets:ModifyBudget`, `aws-portal:ModifyBilling`

Request (`UpdateNotificationRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `AccountId` | string | yes | length 12..12; pattern `^\d{12}$` | The `accountId` that is associated with the budget whose notification you want to update. |
| `BudgetName` | string | yes | length 1..100; pattern `^(?![^:\\]*/action/\|(?i).*<script>.*</script>.*)[^:\\]+$` | The name of the budget whose notification you want to update. |
| `OldNotification` | [Notification](shapes-1.md#notification) | yes |  | The previous notification that is associated with a budget. |
| `NewNotification` | [Notification](shapes-1.md#notification) | yes |  | The updated notification to be associated with a budget. |

Response (`UpdateNotificationResponse`):

(no members)

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`DuplicateRecordException`](shapes-1.md#duplicaterecordexception), [`InternalErrorException`](shapes-1.md#internalerrorexception), [`InvalidParameterException`](shapes-1.md#invalidparameterexception), [`NotFoundException`](shapes-1.md#notfoundexception), [`ThrottlingException`](shapes-1.md#throttlingexception)

### `UpdateSubscriber`

- Updates a subscriber.
- HTTP: `POST /` with `X-Amz-Target: AWSBudgetServiceGateway.UpdateSubscriber`
- CLI: `aws budgets update-subscriber`
- boto3: `update_subscriber` (client `budgets`)
- IAM actions: `budgets:ModifyBudget`, `aws-portal:ModifyBilling`

Request (`UpdateSubscriberRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `AccountId` | string | yes | length 12..12; pattern `^\d{12}$` | The `accountId` that is associated with the budget whose subscriber you want to update. |
| `BudgetName` | string | yes | length 1..100; pattern `^(?![^:\\]*/action/\|(?i).*<script>.*</script>.*)[^:\\]+$` | The name of the budget whose subscriber you want to update. |
| `Notification` | [Notification](shapes-1.md#notification) | yes |  | The notification whose subscriber you want to update. |
| `OldSubscriber` | [Subscriber](shapes-1.md#subscriber) | yes |  | The previous subscriber that is associated with a budget notification. |
| `NewSubscriber` | [Subscriber](shapes-1.md#subscriber) | yes |  | The updated subscriber that is associated with a budget notification. |

Response (`UpdateSubscriberResponse`):

(no members)

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`DuplicateRecordException`](shapes-1.md#duplicaterecordexception), [`InternalErrorException`](shapes-1.md#internalerrorexception), [`InvalidParameterException`](shapes-1.md#invalidparameterexception), [`NotFoundException`](shapes-1.md#notfoundexception), [`ThrottlingException`](shapes-1.md#throttlingexception)

## Notes

- Source: https://github.com/aws/api-models-aws/blob/b62fee37db08daa9e8155b8217b59c755bf40ea0/models/budgets/service/2016-10-20/budgets-2016-10-20.json (api-models-aws commit `b62fee37db08daa9e8155b8217b59c755bf40ea0`, 2026-12-22). Generated from the Smithy JSON AST; descriptions are the model's `smithy.api#documentation` converted from HTML (paragraphs and list items joined with `<br>`).
- Source: https://docs.aws.amazon.com/service-authorization/latest/reference/list_budgets.html (Service Authorization Reference, retrieved 2026-12-23 as the Markdown twin https://docs.aws.amazon.com/service-authorization/latest/reference/full.md; CC BY-SA 4.0). IAM actions are the "IAM action" entries of the operation in the section "API operations defined by ..."; "not listed" means the documentation does not map the operation.
- Source: https://github.com/boto/botocore/blob/a2a57e6d3e9d0e176424a80cb34ec8d8eb2239bd/botocore/data/budgets/2016-10-20/service-2.json (botocore 1.45.7: tag object `e15e6d897a32b07eaad1bc46ad59e1cc2ede079a`, commit `a2a57e6d3e9d0e176424a80cb34ec8d8eb2239bd`; Apache-2.0). boto3 method names are botocore's `xform_name(operation, "_")` for operations present in that file.
- Not published: none for this service. The Service Authorization Reference JSON is used only for a local cross-check (it states no license); it maps no operation that the documentation leaves unmapped.
- Source: https://docs.aws.amazon.com/cli/latest/reference/budgets/index.html (AWS CLI v2 command reference 2.44.7, retrieved 2026-12-23). CLI commands are shown only when the reference lists them.

## Related

- [README](README.md)
