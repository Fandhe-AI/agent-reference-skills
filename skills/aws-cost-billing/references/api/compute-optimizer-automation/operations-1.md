---
source: https://github.com/aws/api-models-aws/blob/5f67801665323ce243c208079783ed895324e99a/models/compute-optimizer-automation/service/2025-09-22/compute-optimizer-automation-2025-09-22.json
---

# Compute Optimizer Automation operations (compute-optimizer-automation)

## Signature / Usage

Operations of `compute-optimizer-automation` (sdkId `Compute Optimizer Automation`, protocol `awsJson1_0`), from the Smithy model. Nested types link to `shapes-N.md`.

Generated example (not in the official docs): the request line of `AssociateAccounts`, built from the `awsJson1_0` protocol (`X-Amz-Target: <service>.<operation>`); no values or body.

```http
POST / HTTP/1.1
X-Amz-Target: ComputeOptimizerAutomationService.AssociateAccounts
```

## Options / Props

### `AssociateAccounts`

- Associates one or more member accounts with your organization's management account, enabling centralized implementation of optimization actions across those accounts. Once associated, the management account (or a delegated administrator) can apply recommended actions to the member account. When you associate a member account, its organization rule mode is automatically set to "Any allowed," which permits the management account to create Automation rules that automatically apply actions to that account. If the member account has not previously enabled the Automation feature, the association process automatically enables it.<br>Requests that include an account to which an organization enrollment configuration applies are rejected.<br>Note:<br>Only the management account or a delegated administrator can perform this action.
- HTTP: `POST /` with `X-Amz-Target: ComputeOptimizerAutomationService.AssociateAccounts`
- CLI: `aws compute-optimizer-automation associate-accounts`
- boto3: `associate_accounts` (client `compute-optimizer-automation`)
- IAM actions: `aco-automation:AssociateAccounts`
- Idempotent

Request (`AssociateAccountsRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `accountIds` | list<string> | yes |  | The IDs of the member accounts to associate. You can specify up to 50 account IDs. |
| `clientToken` | string | no | pattern `^[a-zA-Z0-9_-]{1,64}$` | A unique identifier to ensure idempotency of the request. Valid for 30 minutes after creation. |

Response (`AssociateAccountsResponse`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `accountIds` | list<string> |  | The IDs of the member accounts that were successfully associated. |
| `errors` | list<string> |  | Any errors that occurred during the association process. |

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`ForbiddenException`](shapes-1.md#forbiddenexception), [`IdempotencyTokenInUseException`](shapes-1.md#idempotencytokeninuseexception), [`IdempotentParameterMismatchException`](shapes-1.md#idempotentparametermismatchexception), [`InternalServerException`](shapes-1.md#internalserverexception), [`InvalidParameterValueException`](shapes-1.md#invalidparametervalueexception), [`NotManagementAccountException`](shapes-1.md#notmanagementaccountexception), [`OptInRequiredException`](shapes-1.md#optinrequiredexception), [`ServiceUnavailableException`](shapes-1.md#serviceunavailableexception), [`ThrottlingException`](shapes-1.md#throttlingexception)

### `CreateAutomationRule`

- Creates a new automation rule to apply recommended actions to resources based on specified criteria.
- HTTP: `POST /` with `X-Amz-Target: ComputeOptimizerAutomationService.CreateAutomationRule`
- CLI: `aws compute-optimizer-automation create-automation-rule`
- boto3: `create_automation_rule` (client `compute-optimizer-automation`)
- IAM actions: `aco-automation:CreateAutomationRule`, `aco-automation:TagResource`
- Idempotent

Request (`CreateAutomationRuleRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `name` | string | yes | length 0..128; pattern `^[a-zA-Z0-9_-]*$` | The name of the automation rule. |
| `description` | string | no | length 0..1024; pattern `^[a-zA-Z0-9_\-\s@\.]*$` | A description of the automation rule. |
| `ruleType` | [RuleType](shapes-1.md#ruletype) | yes |  | The type of rule.<br>Note:<br>Only the management account or a delegated administrator can set the ruleType to be OrganizationRule. |
| `organizationConfiguration` | [OrganizationConfiguration](shapes-1.md#organizationconfiguration) | no |  | Configuration for organization-level rules. Required for OrganizationRule type. |
| `priority` | string | no |  | A string representation of a decimal number between 0 and 1 (having up to 30 digits after the decimal point) that determines the priority of the rule. When multiple rules match the same recommended action, Compute Optimizer assigns the action to the rule with the lowest priority value (highest priority), even if that rule is scheduled to run later than other matching rules. |
| `recommendedActionTypes` | list<[RecommendedActionType](shapes-1.md#recommendedactiontype)> | yes |  | The types of recommended actions this rule will automate. |
| `criteria` | [Criteria](shapes-1.md#criteria) | no |  | A set of conditions that specify which recommended action qualify for implementation. When a rule is active and a recommended action matches these criteria, Compute Optimizer implements the action at the scheduled run time. |
| `schedule` | [Schedule](shapes-1.md#schedule) | yes |  | The schedule for when the rule should run. |
| `status` | [RuleStatus](shapes-1.md#rulestatus) | yes |  | The status of the rule |
| `tags` | list<[Tag](shapes-1.md#tag)> | no | length ..200 | The tags to associate with the rule. |
| `clientToken` | string | no | pattern `^[a-zA-Z0-9_-]{1,64}$` | A unique identifier to ensure idempotency of the request. |

Response (`CreateAutomationRuleResponse`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `ruleArn` | string | pattern `^arn:aws:compute-optimizer::[0-9]{12}:automation-rule/[a-zA-Z0-9_-]+$` | The Amazon Resource Name (ARN) of the created rule. |
| `ruleId` | string | pattern `^[0-9A-Za-z]{16}$` | The unique identifier of the created rule. |
| `name` | string | length 0..128; pattern `^[a-zA-Z0-9_-]*$` | The name of the automation rule. Must be 1-128 characters long and contain only alphanumeric characters, underscores, and hyphens. |
| `description` | string |  | A description of the automation rule. Can be up to 1024 characters long and contain alphanumeric characters, underscores, hyphens, spaces, and certain special characters. |
| `ruleType` | [RuleType](shapes-1.md#ruletype) |  | The type of automation rule. Can be either OrganizationRule for organization-wide rules or AccountRule for account-specific rules. |
| `ruleRevision` | long |  | The revision number of the automation rule. This is incremented each time the rule is updated. |
| `organizationConfiguration` | [OrganizationConfiguration](shapes-1.md#organizationconfiguration) |  | Configuration settings for organization-wide rules, including rule application order and target account IDs. |
| `priority` | string |  | The priority level of the automation rule, used to determine execution order when multiple rules apply to the same resource. |
| `recommendedActionTypes` | list<[RecommendedActionType](shapes-1.md#recommendedactiontype)> |  | List of recommended action types that this rule can execute, such as SnapshotAndDeleteUnattachedEbsVolume or UpgradeEbsVolumeType. |
| `criteria` | [Criteria](shapes-1.md#criteria) |  |  |
| `schedule` | [Schedule](shapes-1.md#schedule) |  | The schedule configuration for when the automation rule should execute, including cron expression, timezone, and execution window. |
| `status` | [RuleStatus](shapes-1.md#rulestatus) |  | The current status of the automation rule. Can be Active or Inactive. |
| `tags` | list<[Tag](shapes-1.md#tag)> | length ..200 | A list of key-value pairs used to categorize and organize the automation rule. Maximum of 200 tags allowed. |
| `createdTimestamp` | timestamp |  | The timestamp when the automation rule was created. |

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`ForbiddenException`](shapes-1.md#forbiddenexception), [`IdempotencyTokenInUseException`](shapes-1.md#idempotencytokeninuseexception), [`IdempotentParameterMismatchException`](shapes-1.md#idempotentparametermismatchexception), [`InternalServerException`](shapes-1.md#internalserverexception), [`InvalidParameterValueException`](shapes-1.md#invalidparametervalueexception), [`OptInRequiredException`](shapes-1.md#optinrequiredexception), [`ResourceNotFoundException`](shapes-1.md#resourcenotfoundexception), [`ServiceQuotaExceededException`](shapes-1.md#servicequotaexceededexception), [`ServiceUnavailableException`](shapes-1.md#serviceunavailableexception), [`ThrottlingException`](shapes-1.md#throttlingexception)

### `DeleteAutomationRule`

- Deletes an existing automation rule.
- HTTP: `POST /` with `X-Amz-Target: ComputeOptimizerAutomationService.DeleteAutomationRule`
- CLI: `aws compute-optimizer-automation delete-automation-rule`
- boto3: `delete_automation_rule` (client `compute-optimizer-automation`)
- IAM actions: `aco-automation:DeleteAutomationRule`
- Idempotent

Request (`DeleteAutomationRuleRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `ruleArn` | string | yes | pattern `^arn:aws:compute-optimizer::[0-9]{12}:automation-rule/[a-zA-Z0-9_-]+$` | The ARN of the rule to delete. |
| `ruleRevision` | long | yes |  | The revision number of the rule to delete. |
| `clientToken` | string | no | pattern `^[a-zA-Z0-9_-]{1,64}$` | A unique identifier to ensure idempotency of the request. |

Response (`DeleteAutomationRuleResponse`):

(no members)

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`ForbiddenException`](shapes-1.md#forbiddenexception), [`IdempotencyTokenInUseException`](shapes-1.md#idempotencytokeninuseexception), [`IdempotentParameterMismatchException`](shapes-1.md#idempotentparametermismatchexception), [`InternalServerException`](shapes-1.md#internalserverexception), [`InvalidParameterValueException`](shapes-1.md#invalidparametervalueexception), [`OptInRequiredException`](shapes-1.md#optinrequiredexception), [`ResourceNotFoundException`](shapes-1.md#resourcenotfoundexception), [`ServiceUnavailableException`](shapes-1.md#serviceunavailableexception), [`ThrottlingException`](shapes-1.md#throttlingexception)

### `DeleteOrganizationEnrollmentConfiguration`

- Deletes the specified configuration types from an organization enrollment configuration. After deletion, Automation stays enabled for affected accounts and earlier account associations aren't restored. Affected accounts inherit the organization rule mode from the closest parent that has an organization enrollment configuration, or get None allowed if no parent has one.<br>Note:<br>Only the management account or a delegated administrator can perform this action.
- HTTP: `POST /` with `X-Amz-Target: ComputeOptimizerAutomationService.DeleteOrganizationEnrollmentConfiguration`
- CLI: `aws compute-optimizer-automation delete-organization-enrollment-configuration`
- boto3: `delete_organization_enrollment_configuration` (client `compute-optimizer-automation`)
- IAM actions: `aco-automation:DeleteOrganizationEnrollmentConfiguration`
- Idempotent

Request (`DeleteOrganizationEnrollmentConfigurationRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `target` | [OrganizationTarget](shapes-1.md#organizationtarget) | yes |  | The account, organizational unit (OU), or organization root whose organization enrollment configuration you want to delete. |
| `configurationTypes` | list<[OrganizationEnrollmentConfigurationType](shapes-1.md#organizationenrollmentconfigurationtype)> | yes | length 1..1 | The organization enrollment configuration types to delete from the target. |
| `clientToken` | string | no | pattern `^[a-zA-Z0-9_-]{1,64}$` | A unique identifier to ensure idempotency of the request. |

Response (`DeleteOrganizationEnrollmentConfigurationResponse`):

(no members)

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`ConflictException`](shapes-1.md#conflictexception), [`ForbiddenException`](shapes-1.md#forbiddenexception), [`IdempotencyTokenInUseException`](shapes-1.md#idempotencytokeninuseexception), [`IdempotentParameterMismatchException`](shapes-1.md#idempotentparametermismatchexception), [`InternalServerException`](shapes-1.md#internalserverexception), [`InvalidParameterValueException`](shapes-1.md#invalidparametervalueexception), [`OptInRequiredException`](shapes-1.md#optinrequiredexception), [`ServiceUnavailableException`](shapes-1.md#serviceunavailableexception), [`ThrottlingException`](shapes-1.md#throttlingexception)

### `DisassociateAccounts`

- Disassociates member accounts from your organization's management account, removing centralized automation capabilities. Once disassociated, organization rules no longer apply to the member account, and the management account (or delegated administrator) can't create automation rules for that account.<br>Requests that include an account to which an organization enrollment configuration applies are rejected.<br>Note:<br>Only the management account or a delegated administrator can perform this action.
- HTTP: `POST /` with `X-Amz-Target: ComputeOptimizerAutomationService.DisassociateAccounts`
- CLI: `aws compute-optimizer-automation disassociate-accounts`
- boto3: `disassociate_accounts` (client `compute-optimizer-automation`)
- IAM actions: `aco-automation:DisassociateAccounts`
- Idempotent

Request (`DisassociateAccountsRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `accountIds` | list<string> | yes |  | The IDs of the member accounts to disassociate. |
| `clientToken` | string | no | pattern `^[a-zA-Z0-9_-]{1,64}$` | A unique identifier to ensure idempotency of the request. |

Response (`DisassociateAccountsResponse`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `accountIds` | list<string> |  | The IDs of the member accounts that were successfully disassociated. |
| `errors` | list<string> |  | Any errors that occurred during the disassociation process. |

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`ForbiddenException`](shapes-1.md#forbiddenexception), [`IdempotencyTokenInUseException`](shapes-1.md#idempotencytokeninuseexception), [`IdempotentParameterMismatchException`](shapes-1.md#idempotentparametermismatchexception), [`InternalServerException`](shapes-1.md#internalserverexception), [`InvalidParameterValueException`](shapes-1.md#invalidparametervalueexception), [`NotManagementAccountException`](shapes-1.md#notmanagementaccountexception), [`OptInRequiredException`](shapes-1.md#optinrequiredexception), [`ServiceUnavailableException`](shapes-1.md#serviceunavailableexception), [`ThrottlingException`](shapes-1.md#throttlingexception)

### `GetAutomationEvent`

- Retrieves details about a specific automation event.
- HTTP: `POST /` with `X-Amz-Target: ComputeOptimizerAutomationService.GetAutomationEvent`
- CLI: `aws compute-optimizer-automation get-automation-event`
- boto3: `get_automation_event` (client `compute-optimizer-automation`)
- IAM actions: `aco-automation:GetAutomationEvent`

Request (`GetAutomationEventRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `eventId` | string | yes | pattern `^[0-9A-Za-z]{16}$` | The ID of the automation event to retrieve. |

Response (`GetAutomationEventResponse`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `eventId` | string | pattern `^[0-9A-Za-z]{16}$` | The ID of the automation event to retrieve. |
| `eventDescription` | string |  | A description of the automation event. |
| `eventType` | [EventType](shapes-1.md#eventtype) |  | The type of automation event. |
| `eventStatus` | [EventStatus](shapes-1.md#eventstatus) |  | The current status of the automation event. |
| `eventStatusReason` | string |  | The reason for the current event status. |
| `resourceArn` | string | pattern `^arn:aws[a-z0-9-]*:[a-z0-9-]+:[a-z0-9-]*:[0-9]{0,12}:[a-zA-Z0-9/_.-]+$` | The Amazon Resource Name (ARN) of the resource affected by the automation event. |
| `resourceId` | string | length 1..100; pattern `^[a-zA-Z0-9_.-]+$` | The ID of the resource affected by the automation event. |
| `recommendedActionId` | string | pattern `^[0-9A-Za-z]{16}$` | The ID of the recommended action associated with this automation event. |
| `accountId` | string | pattern `^[0-9]{12}$` | The Amazon Web Services account ID associated with the automation event. |
| `region` | string |  | The Amazon Web Services Region where the automation event occurred. |
| `ruleId` | string | pattern `^[0-9A-Za-z]{16}$` | The ID of the automation rule that triggered this event. |
| `resourceType` | [ResourceType](shapes-1.md#resourcetype) |  | The type of resource affected by the automation event. |
| `createdTimestamp` | timestamp |  | The timestamp when the automation event was created. |
| `completedTimestamp` | timestamp |  | The timestamp when the automation event completed. |
| `estimatedMonthlySavings` | [EstimatedMonthlySavings](shapes-1.md#estimatedmonthlysavings) |  |  |

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`ForbiddenException`](shapes-1.md#forbiddenexception), [`InternalServerException`](shapes-1.md#internalserverexception), [`InvalidParameterValueException`](shapes-1.md#invalidparametervalueexception), [`OptInRequiredException`](shapes-1.md#optinrequiredexception), [`ResourceNotFoundException`](shapes-1.md#resourcenotfoundexception), [`ServiceUnavailableException`](shapes-1.md#serviceunavailableexception), [`ThrottlingException`](shapes-1.md#throttlingexception)

### `GetAutomationRule`

- Retrieves details about a specific automation rule.
- HTTP: `POST /` with `X-Amz-Target: ComputeOptimizerAutomationService.GetAutomationRule`
- CLI: `aws compute-optimizer-automation get-automation-rule`
- boto3: `get_automation_rule` (client `compute-optimizer-automation`)
- IAM actions: `aco-automation:GetAutomationRule`

Request (`GetAutomationRuleRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `ruleArn` | string | yes | pattern `^arn:aws:compute-optimizer::[0-9]{12}:automation-rule/[a-zA-Z0-9_-]+$` | The ARN of the rule to retrieve. |

Response (`GetAutomationRuleResponse`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `ruleArn` | string | pattern `^arn:aws:compute-optimizer::[0-9]{12}:automation-rule/[a-zA-Z0-9_-]+$` | The Amazon Resource Name (ARN) of the automation rule. |
| `ruleId` | string | pattern `^[0-9A-Za-z]{16}$` | The unique identifier of the automation rule. |
| `name` | string | length 0..128; pattern `^[a-zA-Z0-9_-]*$` | The name of the automation rule. |
| `description` | string |  | A description of the automation rule. |
| `ruleType` | [RuleType](shapes-1.md#ruletype) |  | The type of automation rule. |
| `ruleRevision` | long |  | The revision number of the automation rule. |
| `accountId` | string | pattern `^[0-9]{12}$` | The 12-digit Amazon Web Services account ID that owns this automation rule. |
| `organizationConfiguration` | [OrganizationConfiguration](shapes-1.md#organizationconfiguration) |  |  |
| `priority` | string |  | A string representation of a decimal number between 0 and 1 (having up to 30 digits after the decimal point) that determines the priority of the rule. |
| `recommendedActionTypes` | list<[RecommendedActionType](shapes-1.md#recommendedactiontype)> |  | List of recommended action types that this rule can execute. |
| `criteria` | [Criteria](shapes-1.md#criteria) |  |  |
| `schedule` | [Schedule](shapes-1.md#schedule) |  |  |
| `status` | [RuleStatus](shapes-1.md#rulestatus) |  | The current status of the automation rule (Active or Inactive). |
| `tags` | list<[Tag](shapes-1.md#tag)> | length ..200 | The tags associated with the automation rule. |
| `createdTimestamp` | timestamp |  | The timestamp when the automation rule was created. |
| `lastUpdatedTimestamp` | timestamp |  | The timestamp when the automation rule was last updated. |

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`ForbiddenException`](shapes-1.md#forbiddenexception), [`InternalServerException`](shapes-1.md#internalserverexception), [`InvalidParameterValueException`](shapes-1.md#invalidparametervalueexception), [`OptInRequiredException`](shapes-1.md#optinrequiredexception), [`ResourceNotFoundException`](shapes-1.md#resourcenotfoundexception), [`ServiceUnavailableException`](shapes-1.md#serviceunavailableexception), [`ThrottlingException`](shapes-1.md#throttlingexception)

### `GetEnrollmentConfiguration`

- Retrieves the current enrollment configuration for Compute Optimizer Automation.
- HTTP: `POST /` with `X-Amz-Target: ComputeOptimizerAutomationService.GetEnrollmentConfiguration`
- CLI: `aws compute-optimizer-automation get-enrollment-configuration`
- boto3: `get_enrollment_configuration` (client `compute-optimizer-automation`)
- IAM actions: `aco-automation:GetEnrollmentConfiguration`
- Read-only

Request (`GetEnrollmentConfigurationRequest`):

(no members)

Response (`GetEnrollmentConfigurationResponse`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `status` | [EnrollmentStatus](shapes-1.md#enrollmentstatus) |  | The current enrollment status. |
| `statusReason` | string |  | The reason for the current enrollment status. |
| `organizationRuleMode` | [OrganizationRuleMode](shapes-1.md#organizationrulemode) |  | Specifies whether the management account can create Automation rules that implement optimization actions for this account. |
| `lastUpdatedTimestamp` | timestamp |  | The timestamp of the last update to the enrollment configuration. |
| `organizationEnrollmentConfigurationStatus` | [OrganizationEnrollmentConfigurationStatus](shapes-1.md#organizationenrollmentconfigurationstatus) |  | Specifies whether an organization enrollment configuration on your account, or inherited from a parent OU or the organization root, enables Automation for your member account. Associations made using `AssociateAccounts` don't affect this status. This field is returned for organization member accounts, including delegated administrators. It's omitted for management accounts and accounts that aren't in an organization. |

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`ForbiddenException`](shapes-1.md#forbiddenexception), [`InternalServerException`](shapes-1.md#internalserverexception), [`InvalidParameterValueException`](shapes-1.md#invalidparametervalueexception), [`OptInRequiredException`](shapes-1.md#optinrequiredexception), [`ResourceNotFoundException`](shapes-1.md#resourcenotfoundexception), [`ServiceUnavailableException`](shapes-1.md#serviceunavailableexception), [`ThrottlingException`](shapes-1.md#throttlingexception)

### `ListAccounts`

- Lists the accounts in your organization that are enrolled in Compute Optimizer and whether they have enabled Automation.<br>Note:<br>Only the management account or a delegated administrator can perform this action.
- HTTP: `POST /` with `X-Amz-Target: ComputeOptimizerAutomationService.ListAccounts`
- CLI: `aws compute-optimizer-automation list-accounts`
- boto3: `list_accounts` (client `compute-optimizer-automation`)
- IAM actions: `aco-automation:ListAccounts`
- Paginated: inputToken `nextToken`, outputToken `nextToken`, pageSize `maxResults`, items `accounts`
- Read-only

Request (`ListAccountsRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `maxResults` | integer | no | range 1..1000 | The maximum number of results to return in a single call. |
| `nextToken` | string | no | pattern `^[A-Za-z0-9+/=]+$` | The token for the next page of results. |

Response (`ListAccountsResponse`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `accounts` | list<[AccountInfo](shapes-1.md#accountinfo)> |  | The list of accounts in your organization enrolled in Compute Optimizer |
| `nextToken` | string | pattern `^[A-Za-z0-9+/=]+$` | The token to use to retrieve the next page of results. |

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`ForbiddenException`](shapes-1.md#forbiddenexception), [`InternalServerException`](shapes-1.md#internalserverexception), [`InvalidParameterValueException`](shapes-1.md#invalidparametervalueexception), [`NotManagementAccountException`](shapes-1.md#notmanagementaccountexception), [`OptInRequiredException`](shapes-1.md#optinrequiredexception), [`ServiceUnavailableException`](shapes-1.md#serviceunavailableexception), [`ThrottlingException`](shapes-1.md#throttlingexception)

### `ListAutomationEventSteps`

- Lists the steps for a specific automation event. You can only list steps for events created within the past year.
- HTTP: `POST /` with `X-Amz-Target: ComputeOptimizerAutomationService.ListAutomationEventSteps`
- CLI: `aws compute-optimizer-automation list-automation-event-steps`
- boto3: `list_automation_event_steps` (client `compute-optimizer-automation`)
- IAM actions: `aco-automation:ListAutomationEventSteps`
- Paginated: inputToken `nextToken`, outputToken `nextToken`, pageSize `maxResults`, items `automationEventSteps`

Request (`ListAutomationEventStepsRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `eventId` | string | yes | pattern `^[0-9A-Za-z]{16}$` | The ID of the automation event. |
| `maxResults` | integer | no | range 1..100 | The maximum number of automation event steps to return in a single response. If you don't specify a value, the default is 100. |
| `nextToken` | string | no | pattern `^[A-Za-z0-9+/=]+$` | A token used for pagination to retrieve the next set of results when the response is truncated. |

Response (`ListAutomationEventStepsResponse`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `automationEventSteps` | list<[AutomationEventStep](shapes-1.md#automationeventstep)> |  | The list of steps for the specified automation event. |
| `nextToken` | string | pattern `^[A-Za-z0-9+/=]+$` | A token used for pagination. If present, indicates there are more results available and can be used in subsequent requests. |

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`ForbiddenException`](shapes-1.md#forbiddenexception), [`InternalServerException`](shapes-1.md#internalserverexception), [`InvalidParameterValueException`](shapes-1.md#invalidparametervalueexception), [`OptInRequiredException`](shapes-1.md#optinrequiredexception), [`ResourceNotFoundException`](shapes-1.md#resourcenotfoundexception), [`ServiceUnavailableException`](shapes-1.md#serviceunavailableexception), [`ThrottlingException`](shapes-1.md#throttlingexception)

### `ListAutomationEventSummaries`

- Provides a summary of automation events based on specified filters. Only events created within the past year will be included in the summary.
- HTTP: `POST /` with `X-Amz-Target: ComputeOptimizerAutomationService.ListAutomationEventSummaries`
- CLI: `aws compute-optimizer-automation list-automation-event-summaries`
- boto3: `list_automation_event_summaries` (client `compute-optimizer-automation`)
- IAM actions: `aco-automation:ListAutomationEventSummaries`
- Paginated: inputToken `nextToken`, outputToken `nextToken`, pageSize `maxResults`, items `automationEventSummaries`

Request (`ListAutomationEventSummariesRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `filters` | list<[AutomationEventFilter](shapes-1.md#automationeventfilter)> | no |  | The filters to apply to the list of automation event summaries. |
| `organizationalUnitIds` | list<string> | no | length 1..50 | The organizational unit (OU) or organization root IDs to use to filter the results. The response includes event summaries for accounts in the specified OUs and their child OUs. Only the management account or a delegated administrator can specify this parameter. |
| `startDateInclusive` | string | no |  | The start date for filtering automation event summaries, inclusive. Events created on or after this date will be included. |
| `endDateExclusive` | string | no |  | The end date for filtering automation event summaries, exclusive. Events created before this date will be included. |
| `maxResults` | integer | no | range 1..100 | The maximum number of automation event summaries to return in a single response. If you don't specify a value, the default is 100. |
| `nextToken` | string | no | pattern `^[A-Za-z0-9+/=]+$` | A token used for pagination to retrieve the next set of results when the response is truncated. |

Response (`ListAutomationEventSummariesResponse`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `automationEventSummaries` | list<[AutomationEventSummary](shapes-1.md#automationeventsummary)> |  | The list of automation event summaries that match the specified criteria. |
| `nextToken` | string | pattern `^[A-Za-z0-9+/=]+$` | A token used for pagination. If present, indicates there are more results available and can be used in subsequent requests. |

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`ForbiddenException`](shapes-1.md#forbiddenexception), [`InternalServerException`](shapes-1.md#internalserverexception), [`InvalidParameterValueException`](shapes-1.md#invalidparametervalueexception), [`OptInRequiredException`](shapes-1.md#optinrequiredexception), [`ServiceUnavailableException`](shapes-1.md#serviceunavailableexception), [`ThrottlingException`](shapes-1.md#throttlingexception)

### `ListAutomationEvents`

- Lists automation events based on specified filters. You can retrieve events that were created within the past year.
- HTTP: `POST /` with `X-Amz-Target: ComputeOptimizerAutomationService.ListAutomationEvents`
- CLI: `aws compute-optimizer-automation list-automation-events`
- boto3: `list_automation_events` (client `compute-optimizer-automation`)
- IAM actions: `aco-automation:ListAutomationEvents`
- Paginated: inputToken `nextToken`, outputToken `nextToken`, pageSize `maxResults`, items `automationEvents`

Request (`ListAutomationEventsRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `filters` | list<[AutomationEventFilter](shapes-1.md#automationeventfilter)> | no |  | The filters to apply to the list of automation events. |
| `organizationalUnitIds` | list<string> | no | length 1..50 | The organizational unit (OU) or organization root IDs to use to filter the results. The response includes events for accounts in the specified OUs and their child OUs. Only the management account or a delegated administrator can specify this parameter. |
| `startTimeInclusive` | timestamp | no |  | The start of the time range to query for events. |
| `endTimeExclusive` | timestamp | no |  | The end of the time range to query for events. |
| `maxResults` | integer | no | range 1..100 | The maximum number of automation events to return in a single response. If you don't specify a value, the default is 100. |
| `nextToken` | string | no | pattern `^[A-Za-z0-9+/=]+$` | The token for the next page of results. |

Response (`ListAutomationEventsResponse`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `automationEvents` | list<[AutomationEvent](shapes-1.md#automationevent)> |  | The list of automation events that match the specified criteria. |
| `nextToken` | string | pattern `^[A-Za-z0-9+/=]+$` | The token to use to retrieve the next page of results. |

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`ForbiddenException`](shapes-1.md#forbiddenexception), [`InternalServerException`](shapes-1.md#internalserverexception), [`InvalidParameterValueException`](shapes-1.md#invalidparametervalueexception), [`OptInRequiredException`](shapes-1.md#optinrequiredexception), [`ServiceUnavailableException`](shapes-1.md#serviceunavailableexception), [`ThrottlingException`](shapes-1.md#throttlingexception)

### `ListAutomationRulePreview`

- Returns a preview of the recommended actions that match your Automation rule's configuration and criteria.
- HTTP: `POST /` with `X-Amz-Target: ComputeOptimizerAutomationService.ListAutomationRulePreview`
- CLI: `aws compute-optimizer-automation list-automation-rule-preview`
- boto3: `list_automation_rule_preview` (client `compute-optimizer-automation`)
- IAM actions: `aco-automation:ListAutomationRulePreview`, `ec2:DescribeVolumes`
- Paginated: inputToken `nextToken`, outputToken `nextToken`, pageSize `maxResults`, items `previewResults`
- Read-only

Request (`ListAutomationRulePreviewRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `ruleType` | [RuleType](shapes-1.md#ruletype) | yes |  | The type of rule.<br>Note:<br>Only the management account or a delegated administrator can set the ruleType to be OrganizationRule. |
| `organizationScope` | [OrganizationScope](shapes-1.md#organizationscope) | no |  | The organizational scope for the rule preview. This parameter is required when `ruleType` is `OrganizationRule`. Don't specify it when `ruleType` is `AccountRule`. |
| `recommendedActionTypes` | list<[RecommendedActionType](shapes-1.md#recommendedactiontype)> | yes |  | The types of recommended actions to include in the preview. |
| `criteria` | [Criteria](shapes-1.md#criteria) | no |  | A set of conditions that specify which recommended action qualify for implementation. When a rule is active and a recommended action matches these criteria, Compute Optimizer implements the action at the scheduled run time. |
| `maxResults` | integer | no | range 1..100 | The maximum number of automation rule preview results to return in a single response. If you don't specify a value, the default is 100. |
| `nextToken` | string | no | pattern `^[A-Za-z0-9+/=]+$` | A token used for pagination to retrieve the next set of results when the response is truncated. |

Response (`ListAutomationRulePreviewResponse`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `previewResults` | list<[PreviewResult](shapes-1.md#previewresult)> |  | The list of actions that would be taken based on the specified criteria. |
| `nextToken` | string | pattern `^[A-Za-z0-9+/=]+$` | A token used for pagination. If present, indicates there are more results available and can be used in subsequent requests. |

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`ForbiddenException`](shapes-1.md#forbiddenexception), [`InternalServerException`](shapes-1.md#internalserverexception), [`InvalidParameterValueException`](shapes-1.md#invalidparametervalueexception), [`OptInRequiredException`](shapes-1.md#optinrequiredexception), [`ServiceUnavailableException`](shapes-1.md#serviceunavailableexception), [`ThrottlingException`](shapes-1.md#throttlingexception)

### `ListAutomationRulePreviewSummaries`

- Returns a summary of the recommended actions that match your rule preview configuration and criteria.
- HTTP: `POST /` with `X-Amz-Target: ComputeOptimizerAutomationService.ListAutomationRulePreviewSummaries`
- CLI: `aws compute-optimizer-automation list-automation-rule-preview-summaries`
- boto3: `list_automation_rule_preview_summaries` (client `compute-optimizer-automation`)
- IAM actions: `aco-automation:ListAutomationRulePreviewSummaries`
- Paginated: inputToken `nextToken`, outputToken `nextToken`, pageSize `maxResults`, items `previewResultSummaries`
- Read-only

Request (`ListAutomationRulePreviewSummariesRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `ruleType` | [RuleType](shapes-1.md#ruletype) | yes |  | The type of rule. |
| `organizationScope` | [OrganizationScope](shapes-1.md#organizationscope) | no |  | The organizational scope for the rule preview. This parameter is required when `ruleType` is `OrganizationRule`. Don't specify it when `ruleType` is `AccountRule`. |
| `recommendedActionTypes` | list<[RecommendedActionType](shapes-1.md#recommendedactiontype)> | yes |  | The types of recommended actions to include in the preview. |
| `criteria` | [Criteria](shapes-1.md#criteria) | no |  |  |
| `maxResults` | integer | no | range 1..100 | The maximum number of automation rule preview summaries to return in a single response. If you don't specify a value, the default is 100. |
| `nextToken` | string | no | pattern `^[A-Za-z0-9+/=]+$` | A token used for pagination to retrieve the next set of results when the response is truncated. |

Response (`ListAutomationRulePreviewSummariesResponse`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `previewResultSummaries` | list<[PreviewResultSummary](shapes-1.md#previewresultsummary)> |  | The list of automation rule preview summaries that match the specified criteria. |
| `nextToken` | string | pattern `^[A-Za-z0-9+/=]+$` | A token used for pagination. If present, indicates there are more results available and can be used in subsequent requests. |

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`ForbiddenException`](shapes-1.md#forbiddenexception), [`InternalServerException`](shapes-1.md#internalserverexception), [`InvalidParameterValueException`](shapes-1.md#invalidparametervalueexception), [`OptInRequiredException`](shapes-1.md#optinrequiredexception), [`ServiceUnavailableException`](shapes-1.md#serviceunavailableexception), [`ThrottlingException`](shapes-1.md#throttlingexception)

### `ListAutomationRules`

- Lists the automation rules that match specified filters.
- HTTP: `POST /` with `X-Amz-Target: ComputeOptimizerAutomationService.ListAutomationRules`
- CLI: `aws compute-optimizer-automation list-automation-rules`
- boto3: `list_automation_rules` (client `compute-optimizer-automation`)
- IAM actions: `aco-automation:ListAutomationRules`
- Paginated: inputToken `nextToken`, outputToken `nextToken`, pageSize `maxResults`, items `automationRules`

Request (`ListAutomationRulesRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `filters` | list<[Filter](shapes-1.md#filter)> | no |  | The filters to apply to the list of automation rules. |
| `maxResults` | integer | no | range 1..100 | The maximum number of automation rules to return in a single response. If you don't specify a value, the default is 100. |
| `nextToken` | string | no | pattern `^[A-Za-z0-9+/=]+$` | A token used for pagination to retrieve the next set of results when the response is truncated. |

Response (`ListAutomationRulesResponse`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `automationRules` | list<[AutomationRule](shapes-1.md#automationrule)> |  | The list of automation rules that match the specified criteria. |
| `nextToken` | string | pattern `^[A-Za-z0-9+/=]+$` | A token used for pagination. If present, indicates there are more results available and can be used in subsequent requests. |

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`ForbiddenException`](shapes-1.md#forbiddenexception), [`InternalServerException`](shapes-1.md#internalserverexception), [`InvalidParameterValueException`](shapes-1.md#invalidparametervalueexception), [`OptInRequiredException`](shapes-1.md#optinrequiredexception), [`ServiceUnavailableException`](shapes-1.md#serviceunavailableexception), [`ThrottlingException`](shapes-1.md#throttlingexception)

### `ListOrganizationEnrollmentConfigurations`

- Lists the organization enrollment configurations that are stored directly on accounts, organizational units (OUs), and the organization root.<br>Note:<br>Only the management account or a delegated administrator can perform this action.
- HTTP: `POST /` with `X-Amz-Target: ComputeOptimizerAutomationService.ListOrganizationEnrollmentConfigurations`
- CLI: `aws compute-optimizer-automation list-organization-enrollment-configurations`
- boto3: `list_organization_enrollment_configurations` (client `compute-optimizer-automation`)
- IAM actions: `aco-automation:ListOrganizationEnrollmentConfigurations`
- Paginated: inputToken `nextToken`, outputToken `nextToken`, pageSize `maxResults`, items `organizationEnrollmentConfigurations`
- Read-only

Request (`ListOrganizationEnrollmentConfigurationsRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `targetType` | [OrganizationTargetType](shapes-1.md#organizationtargettype) | no |  | The target type to use to filter the results. If you specify `OrganizationalUnit`, the results also include configurations stored on the organization root. If you don't specify a target type, the operation returns configurations for every target type. |
| `maxResults` | integer | no | range 1..1000 | The maximum number of organization enrollment configurations to return in a single response. If you don't specify a value, the default is 1,000. |
| `nextToken` | string | no | pattern `^[A-Za-z0-9+/=]+$` | The token to use to retrieve the next page of results. |

Response (`ListOrganizationEnrollmentConfigurationsResponse`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `organizationEnrollmentConfigurations` | list<[OrganizationEnrollmentConfiguration](shapes-1.md#organizationenrollmentconfiguration)> |  | The organization enrollment configurations stored on each target in this page of results. |
| `nextToken` | string | pattern `^[A-Za-z0-9+/=]+$` | The token to use to retrieve the next page of results. |

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`ForbiddenException`](shapes-1.md#forbiddenexception), [`InternalServerException`](shapes-1.md#internalserverexception), [`InvalidParameterValueException`](shapes-1.md#invalidparametervalueexception), [`OptInRequiredException`](shapes-1.md#optinrequiredexception), [`ServiceUnavailableException`](shapes-1.md#serviceunavailableexception), [`ThrottlingException`](shapes-1.md#throttlingexception)

### `ListOrganizationalUnits`

- Lists the organization root and organizational units (OUs), including whether an applicable organization enrollment configuration enables Automation for member accounts and the effective organization rule mode for each root or OU.<br>Note:<br>Only the management account or a delegated administrator can perform this action.
- HTTP: `POST /` with `X-Amz-Target: ComputeOptimizerAutomationService.ListOrganizationalUnits`
- CLI: `aws compute-optimizer-automation list-organizational-units`
- boto3: `list_organizational_units` (client `compute-optimizer-automation`)
- IAM actions: `aco-automation:ListOrganizationalUnits`
- Paginated: inputToken `nextToken`, outputToken `nextToken`, pageSize `maxResults`, items `organizationalUnits`
- Read-only

Request (`ListOrganizationalUnitsRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `organizationalUnitIds` | list<string> | no | length 1..50 | The organizational unit (OU) or organization root IDs to return. If you don't specify this parameter, the operation returns the organization root and every OU. |
| `maxResults` | integer | no | range 1..1000 | The maximum number of organizational units to return in a single response. If you don't specify a value, the default is 1,000. |
| `nextToken` | string | no | pattern `^[A-Za-z0-9+/=]+$` | The token to use to retrieve the next page of results. |

Response (`ListOrganizationalUnitsResponse`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `organizationalUnits` | list<[OrganizationalUnitInfo](shapes-1.md#organizationalunitinfo)> |  | The organizational units and organization root returned in this page of results, including the organization rule mode that applies to each. |
| `nextToken` | string | pattern `^[A-Za-z0-9+/=]+$` | The token to use to retrieve the next page of results. |

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`ForbiddenException`](shapes-1.md#forbiddenexception), [`InternalServerException`](shapes-1.md#internalserverexception), [`InvalidParameterValueException`](shapes-1.md#invalidparametervalueexception), [`OptInRequiredException`](shapes-1.md#optinrequiredexception), [`ServiceUnavailableException`](shapes-1.md#serviceunavailableexception), [`ThrottlingException`](shapes-1.md#throttlingexception)

### `ListRecommendedActionSummaries`

- Provides a summary of recommended actions based on specified filters.<br>Note:<br>Management accounts and delegated administrators can retrieve recommended action summaries for member accounts that are associated using `AssociateAccounts` or have an applicable organization enrollment configuration with `organizationRuleMode` set to `AnyAllowed`.
- HTTP: `POST /` with `X-Amz-Target: ComputeOptimizerAutomationService.ListRecommendedActionSummaries`
- CLI: `aws compute-optimizer-automation list-recommended-action-summaries`
- boto3: `list_recommended_action_summaries` (client `compute-optimizer-automation`)
- IAM actions: `aco-automation:ListRecommendedActionSummaries`
- Paginated: inputToken `nextToken`, outputToken `nextToken`, pageSize `maxResults`, items `recommendedActionSummaries`

Request (`ListRecommendedActionSummariesRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `filters` | list<[RecommendedActionFilter](shapes-1.md#recommendedactionfilter)> | no |  | A list of filters to apply when retrieving recommended action summaries. Filters can be based on resource type, action type, account ID, and other criteria. |
| `organizationalUnitIds` | list<string> | no | length 1..50 | The organizational unit (OU) or organization root IDs to use to filter the results. The response includes recommended action summaries for accounts in the specified OUs and their child OUs. Only the management account or a delegated administrator can specify this parameter. |
| `maxResults` | integer | no | range 1..100 | The maximum number of recommended action summaries to return in a single response. If you don't specify a value, the default is 100. |
| `nextToken` | string | no | pattern `^[A-Za-z0-9+/=]+$` | A token used for pagination to retrieve the next set of results when the response is truncated. |

Response (`ListRecommendedActionSummariesResponse`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `recommendedActionSummaries` | list<[RecommendedActionSummary](shapes-1.md#recommendedactionsummary)> |  | The summary of recommended actions that match the specified criteria. |
| `nextToken` | string | pattern `^[A-Za-z0-9+/=]+$` | A token used for pagination. If present, indicates there are more results available and can be used in subsequent requests. |

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`ForbiddenException`](shapes-1.md#forbiddenexception), [`InternalServerException`](shapes-1.md#internalserverexception), [`InvalidParameterValueException`](shapes-1.md#invalidparametervalueexception), [`OptInRequiredException`](shapes-1.md#optinrequiredexception), [`ServiceUnavailableException`](shapes-1.md#serviceunavailableexception), [`ThrottlingException`](shapes-1.md#throttlingexception)

### `ListRecommendedActions`

- Lists the recommended actions that match the specified filters.<br>Note:<br>Management accounts and delegated administrators can retrieve recommended actions for member accounts that are associated using `AssociateAccounts` or have an applicable organization enrollment configuration with `organizationRuleMode` set to `AnyAllowed`.
- HTTP: `POST /` with `X-Amz-Target: ComputeOptimizerAutomationService.ListRecommendedActions`
- CLI: `aws compute-optimizer-automation list-recommended-actions`
- boto3: `list_recommended_actions` (client `compute-optimizer-automation`)
- IAM actions: `aco-automation:ListRecommendedActions`, `ec2:DescribeVolumes`
- Paginated: inputToken `nextToken`, outputToken `nextToken`, pageSize `maxResults`, items `recommendedActions`

Request (`ListRecommendedActionsRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `filters` | list<[RecommendedActionFilter](shapes-1.md#recommendedactionfilter)> | no |  | The filters to apply to the list of recommended actions. |
| `organizationalUnitIds` | list<string> | no | length 1..50 | The organizational unit (OU) or organization root IDs to use to filter the results. The response includes recommended actions for accounts in the specified OUs and their child OUs. Only the management account or a delegated administrator can specify this parameter. |
| `maxResults` | integer | no | range 1..100 | The maximum number of recommended actions to return in a single response. If you don't specify a value, the default is 100. |
| `nextToken` | string | no | pattern `^[A-Za-z0-9+/=]+$` | A token used for pagination to retrieve the next set of results when the response is truncated. |

Response (`ListRecommendedActionsResponse`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `recommendedActions` | list<[RecommendedAction](shapes-1.md#recommendedaction)> |  | The list of recommended actions that match the specified criteria. |
| `nextToken` | string | pattern `^[A-Za-z0-9+/=]+$` | A token used for pagination. If present, indicates there are more results available and can be used in subsequent requests. |

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`ForbiddenException`](shapes-1.md#forbiddenexception), [`InternalServerException`](shapes-1.md#internalserverexception), [`InvalidParameterValueException`](shapes-1.md#invalidparametervalueexception), [`OptInRequiredException`](shapes-1.md#optinrequiredexception), [`ServiceUnavailableException`](shapes-1.md#serviceunavailableexception), [`ThrottlingException`](shapes-1.md#throttlingexception)

### `ListTagsForResource`

- Lists the tags for a specified resource.
- HTTP: `POST /` with `X-Amz-Target: ComputeOptimizerAutomationService.ListTagsForResource`
- CLI: `aws compute-optimizer-automation list-tags-for-resource`
- boto3: `list_tags_for_resource` (client `compute-optimizer-automation`)
- IAM actions: `aco-automation:ListTagsForResource`
- Read-only

Request (`ListTagsForResourceRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `resourceArn` | string | yes | pattern `^arn:aws:compute-optimizer::[0-9]{12}:automation-rule/[a-zA-Z0-9_-]+$` | The ARN of the resource to list tags for. |

Response (`ListTagsForResourceResponse`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `tags` | list<[Tag](shapes-1.md#tag)> | length ..200 | The list of tags associated with the specified resource. |

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`ForbiddenException`](shapes-1.md#forbiddenexception), [`InternalServerException`](shapes-1.md#internalserverexception), [`InvalidParameterValueException`](shapes-1.md#invalidparametervalueexception), [`OptInRequiredException`](shapes-1.md#optinrequiredexception), [`ResourceNotFoundException`](shapes-1.md#resourcenotfoundexception), [`ServiceUnavailableException`](shapes-1.md#serviceunavailableexception), [`ThrottlingException`](shapes-1.md#throttlingexception)

### `PutOrganizationEnrollmentConfiguration`

- Creates or updates an organization enrollment configuration. The organization enrollment configuration sets the organization rule mode on the specified account, organizational unit (OU), or organization root and enables Automation for affected member accounts that have opted in to Compute Optimizer, including accounts that join later. Changes on an OU or the organization root can take up to 5 minutes. Organization enrollment configurations take precedence over settings made by `AssociateAccounts` and `DisassociateAccounts`. You must specify at least one configuration in the request.<br>Note:<br>Only the management account or a delegated administrator can perform this action.<br>Organization enrollment configurations can't be created for the management account.
- HTTP: `POST /` with `X-Amz-Target: ComputeOptimizerAutomationService.PutOrganizationEnrollmentConfiguration`
- CLI: `aws compute-optimizer-automation put-organization-enrollment-configuration`
- boto3: `put_organization_enrollment_configuration` (client `compute-optimizer-automation`)
- IAM actions: `aco-automation:PutOrganizationEnrollmentConfiguration`
- Idempotent

Request (`PutOrganizationEnrollmentConfigurationRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `target` | [OrganizationTarget](shapes-1.md#organizationtarget) | yes |  | The account, organizational unit (OU), or organization root on which to create or update the organization enrollment configuration. You can't specify the management account. |
| `organizationRuleMode` | [OrganizationRuleMode](shapes-1.md#organizationrulemode) | no |  | The organization rule mode to set on the target. An organization enrollment configuration with either `AnyAllowed` or `NoneAllowed` enables Automation for affected member accounts. `AnyAllowed` permits organization rules to apply to those accounts, while `NoneAllowed` doesn't. |
| `clientToken` | string | no | pattern `^[a-zA-Z0-9_-]{1,64}$` | A unique identifier to ensure idempotency of the request. |

Response (`PutOrganizationEnrollmentConfigurationResponse`):

(no members)

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`ConflictException`](shapes-1.md#conflictexception), [`ForbiddenException`](shapes-1.md#forbiddenexception), [`IdempotencyTokenInUseException`](shapes-1.md#idempotencytokeninuseexception), [`IdempotentParameterMismatchException`](shapes-1.md#idempotentparametermismatchexception), [`InternalServerException`](shapes-1.md#internalserverexception), [`InvalidParameterValueException`](shapes-1.md#invalidparametervalueexception), [`OptInRequiredException`](shapes-1.md#optinrequiredexception), [`ServiceUnavailableException`](shapes-1.md#serviceunavailableexception), [`ThrottlingException`](shapes-1.md#throttlingexception)

### `RollbackAutomationEvent`

- Initiates a rollback for a completed automation event.<br>Note:<br>Management accounts and delegated administrators can initiate a rollback for events belonging to member accounts that are associated using `AssociateAccounts` or have an applicable organization enrollment configuration with `organizationRuleMode` set to `AnyAllowed`.
- HTTP: `POST /` with `X-Amz-Target: ComputeOptimizerAutomationService.RollbackAutomationEvent`
- CLI: `aws compute-optimizer-automation rollback-automation-event`
- boto3: `rollback_automation_event` (client `compute-optimizer-automation`)
- IAM actions: `aco-automation:RollbackAutomationEvent`
- Idempotent

Request (`RollbackAutomationEventRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `eventId` | string | yes | pattern `^[0-9A-Za-z]{16}$` | The ID of the automation event to roll back. |
| `clientToken` | string | no | pattern `^[a-zA-Z0-9_-]{1,64}$` | A unique, case-sensitive identifier that you provide to ensure the idempotency of the request. Must be 1-64 characters long and contain only alphanumeric characters, underscores, and hyphens. |

Response (`RollbackAutomationEventResponse`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `eventId` | string | pattern `^[0-9A-Za-z]{16}$` | The ID of the automation event being rolled back. |
| `eventStatus` | [EventStatus](shapes-1.md#eventstatus) |  | The current status of the rollback operation. |

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`ForbiddenException`](shapes-1.md#forbiddenexception), [`IdempotencyTokenInUseException`](shapes-1.md#idempotencytokeninuseexception), [`IdempotentParameterMismatchException`](shapes-1.md#idempotentparametermismatchexception), [`InternalServerException`](shapes-1.md#internalserverexception), [`InvalidParameterValueException`](shapes-1.md#invalidparametervalueexception), [`OptInRequiredException`](shapes-1.md#optinrequiredexception), [`ResourceNotFoundException`](shapes-1.md#resourcenotfoundexception), [`ServiceUnavailableException`](shapes-1.md#serviceunavailableexception), [`ThrottlingException`](shapes-1.md#throttlingexception)

### `StartAutomationEvent`

- Initiates a one-time, on-demand automation for the specified recommended action.<br>Note:<br>Management accounts and delegated administrators can initiate recommended actions for member accounts that are associated using `AssociateAccounts` or have an applicable organization enrollment configuration with `organizationRuleMode` set to `AnyAllowed`.
- HTTP: `POST /` with `X-Amz-Target: ComputeOptimizerAutomationService.StartAutomationEvent`
- CLI: `aws compute-optimizer-automation start-automation-event`
- boto3: `start_automation_event` (client `compute-optimizer-automation`)
- IAM actions: `aco-automation:StartAutomationEvent`
- Idempotent

Request (`StartAutomationEventRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `recommendedActionId` | string | yes | pattern `^[0-9A-Za-z]{16}$` | The ID of the recommended action to automate. |
| `clientToken` | string | no | pattern `^[a-zA-Z0-9_-]{1,64}$` | A unique, case-sensitive identifier that you provide to ensure the idempotency of the request. Must be 1-64 characters long and contain only alphanumeric characters, underscores, and hyphens. |

Response (`StartAutomationEventResponse`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `recommendedActionId` | string | pattern `^[0-9A-Za-z]{16}$` | The ID of the recommended action being automated. |
| `eventId` | string | pattern `^[0-9A-Za-z]{16}$` | The ID of the automation event. |
| `eventStatus` | [EventStatus](shapes-1.md#eventstatus) |  | The current status of the automation event. |

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`ForbiddenException`](shapes-1.md#forbiddenexception), [`IdempotencyTokenInUseException`](shapes-1.md#idempotencytokeninuseexception), [`IdempotentParameterMismatchException`](shapes-1.md#idempotentparametermismatchexception), [`InternalServerException`](shapes-1.md#internalserverexception), [`InvalidParameterValueException`](shapes-1.md#invalidparametervalueexception), [`OptInRequiredException`](shapes-1.md#optinrequiredexception), [`ResourceNotFoundException`](shapes-1.md#resourcenotfoundexception), [`ServiceQuotaExceededException`](shapes-1.md#servicequotaexceededexception), [`ServiceUnavailableException`](shapes-1.md#serviceunavailableexception), [`ThrottlingException`](shapes-1.md#throttlingexception)

### `TagResource`

- Adds tags to the specified resource.
- HTTP: `POST /` with `X-Amz-Target: ComputeOptimizerAutomationService.TagResource`
- CLI: `aws compute-optimizer-automation tag-resource`
- boto3: `tag_resource` (client `compute-optimizer-automation`)
- IAM actions: `aco-automation:TagResource`
- Idempotent

Request (`TagResourceRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `resourceArn` | string | yes | pattern `^arn:aws:compute-optimizer::[0-9]{12}:automation-rule/[a-zA-Z0-9_-]+$` | The ARN of the resource to tag. |
| `ruleRevision` | long | yes |  | The revision number of the automation rule to tag. This ensures you're tagging the correct version of the rule. |
| `tags` | list<[Tag](shapes-1.md#tag)> | yes | length ..200 | The tags to add to the resource. |
| `clientToken` | string | no | pattern `^[a-zA-Z0-9_-]{1,64}$` | A unique, case-sensitive identifier that you provide to ensure the idempotency of the request. Must be 1-64 characters long and contain only alphanumeric characters, underscores, and hyphens. |

Response (`TagResourceResponse`):

(no members)

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`ForbiddenException`](shapes-1.md#forbiddenexception), [`IdempotencyTokenInUseException`](shapes-1.md#idempotencytokeninuseexception), [`IdempotentParameterMismatchException`](shapes-1.md#idempotentparametermismatchexception), [`InternalServerException`](shapes-1.md#internalserverexception), [`InvalidParameterValueException`](shapes-1.md#invalidparametervalueexception), [`OptInRequiredException`](shapes-1.md#optinrequiredexception), [`ResourceNotFoundException`](shapes-1.md#resourcenotfoundexception), [`ServiceUnavailableException`](shapes-1.md#serviceunavailableexception), [`ThrottlingException`](shapes-1.md#throttlingexception)

### `UntagResource`

- Removes tags from the specified resource.
- HTTP: `POST /` with `X-Amz-Target: ComputeOptimizerAutomationService.UntagResource`
- CLI: `aws compute-optimizer-automation untag-resource`
- boto3: `untag_resource` (client `compute-optimizer-automation`)
- IAM actions: `aco-automation:UntagResource`
- Idempotent

Request (`UntagResourceRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `resourceArn` | string | yes | pattern `^arn:aws:compute-optimizer::[0-9]{12}:automation-rule/[a-zA-Z0-9_-]+$` | The ARN of the resource to untag. |
| `ruleRevision` | long | yes |  | The revision number of the automation rule to untag. This ensures you're untagging the correct version of the rule. |
| `tagKeys` | list<string> | yes |  | The keys of the tags to remove from the resource. |
| `clientToken` | string | no | pattern `^[a-zA-Z0-9_-]{1,64}$` | A unique, case-sensitive identifier that you provide to ensure the idempotency of the request. Must be 1-64 characters long and contain only alphanumeric characters, underscores, and hyphens. |

Response (`UntagResourceResponse`):

(no members)

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`ForbiddenException`](shapes-1.md#forbiddenexception), [`IdempotencyTokenInUseException`](shapes-1.md#idempotencytokeninuseexception), [`IdempotentParameterMismatchException`](shapes-1.md#idempotentparametermismatchexception), [`InternalServerException`](shapes-1.md#internalserverexception), [`InvalidParameterValueException`](shapes-1.md#invalidparametervalueexception), [`OptInRequiredException`](shapes-1.md#optinrequiredexception), [`ResourceNotFoundException`](shapes-1.md#resourcenotfoundexception), [`ServiceUnavailableException`](shapes-1.md#serviceunavailableexception), [`ThrottlingException`](shapes-1.md#throttlingexception)

### `UpdateAutomationRule`

- Updates an existing automation rule.
- HTTP: `POST /` with `X-Amz-Target: ComputeOptimizerAutomationService.UpdateAutomationRule`
- CLI: `aws compute-optimizer-automation update-automation-rule`
- boto3: `update_automation_rule` (client `compute-optimizer-automation`)
- IAM actions: `aco-automation:UpdateAutomationRule`
- Idempotent

Request (`UpdateAutomationRuleRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `ruleArn` | string | yes | pattern `^arn:aws:compute-optimizer::[0-9]{12}:automation-rule/[a-zA-Z0-9_-]+$` | The ARN of the rule to update. |
| `ruleRevision` | long | yes |  | The revision number of the rule to update. |
| `name` | string | no | length 0..128; pattern `^[a-zA-Z0-9_-]*$` | The updated name of the automation rule. Must be 1-128 characters long and contain only alphanumeric characters, underscores, and hyphens. |
| `description` | string | no | length 0..1024; pattern `^[a-zA-Z0-9_\-\s@\.]*$` | The updated description of the automation rule. Can be up to 1024 characters long and contain alphanumeric characters, underscores, hyphens, spaces, and certain special characters. |
| `ruleType` | [RuleType](shapes-1.md#ruletype) | no |  | The updated type of automation rule. Can be either OrganizationRule for organization-wide rules or AccountRule for account-specific rules. |
| `organizationConfiguration` | [OrganizationConfiguration](shapes-1.md#organizationconfiguration) | no |  | Updated configuration settings for organization-wide rules, including rule application order and target account IDs. |
| `priority` | string | no |  | The updated priority level of the automation rule, used to determine execution order when multiple rules apply to the same resource. |
| `recommendedActionTypes` | list<[RecommendedActionType](shapes-1.md#recommendedactiontype)> | no |  | Updated list of recommended action types that this rule can execute, such as SnapshotAndDeleteUnattachedEbsVolume or UpgradeEbsVolumeType. |
| `criteria` | [Criteria](shapes-1.md#criteria) | no |  |  |
| `schedule` | [Schedule](shapes-1.md#schedule) | no |  | The updated schedule configuration for when the automation rule should execute, including cron expression, timezone, and execution window. |
| `status` | [RuleStatus](shapes-1.md#rulestatus) | no |  | The updated status of the automation rule. Can be Active or Inactive. |
| `clientToken` | string | no | pattern `^[a-zA-Z0-9_-]{1,64}$` | A unique, case-sensitive identifier that you provide to ensure the idempotency of the request. Must be 1-64 characters long and contain only alphanumeric characters, underscores, and hyphens. |

Response (`UpdateAutomationRuleResponse`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `ruleArn` | string | pattern `^arn:aws:compute-optimizer::[0-9]{12}:automation-rule/[a-zA-Z0-9_-]+$` | The ARN of the updated rule. |
| `ruleRevision` | long |  | The new revision number of the updated rule. |
| `name` | string | length 0..128; pattern `^[a-zA-Z0-9_-]*$` | The updated name of the automation rule. |
| `description` | string |  | The updated description of the automation rule. |
| `ruleType` | [RuleType](shapes-1.md#ruletype) |  | The updated type of automation rule. |
| `organizationConfiguration` | [OrganizationConfiguration](shapes-1.md#organizationconfiguration) |  | The updated organization configuration settings. |
| `priority` | string |  | The updated priority level of the automation rule. |
| `recommendedActionTypes` | list<[RecommendedActionType](shapes-1.md#recommendedactiontype)> |  | The updated list of recommended action types. |
| `criteria` | [Criteria](shapes-1.md#criteria) |  |  |
| `schedule` | [Schedule](shapes-1.md#schedule) |  | The updated schedule configuration. |
| `status` | [RuleStatus](shapes-1.md#rulestatus) |  | The updated status of the automation rule. |
| `createdTimestamp` | timestamp |  | The timestamp when the automation rule was originally created. |
| `lastUpdatedTimestamp` | timestamp |  | The timestamp when the automation rule was last updated. |

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`ForbiddenException`](shapes-1.md#forbiddenexception), [`IdempotencyTokenInUseException`](shapes-1.md#idempotencytokeninuseexception), [`IdempotentParameterMismatchException`](shapes-1.md#idempotentparametermismatchexception), [`InternalServerException`](shapes-1.md#internalserverexception), [`InvalidParameterValueException`](shapes-1.md#invalidparametervalueexception), [`OptInRequiredException`](shapes-1.md#optinrequiredexception), [`ResourceNotFoundException`](shapes-1.md#resourcenotfoundexception), [`ServiceUnavailableException`](shapes-1.md#serviceunavailableexception), [`ThrottlingException`](shapes-1.md#throttlingexception)

### `UpdateEnrollmentConfiguration`

- Updates your account’s Compute Optimizer Automation enrollment configuration.
- HTTP: `POST /` with `X-Amz-Target: ComputeOptimizerAutomationService.UpdateEnrollmentConfiguration`
- CLI: `aws compute-optimizer-automation update-enrollment-configuration`
- boto3: `update_enrollment_configuration` (client `compute-optimizer-automation`)
- IAM actions: `aco-automation:UpdateEnrollmentConfiguration`
- Idempotent

Request (`UpdateEnrollmentConfigurationRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `status` | [EnrollmentStatus](shapes-1.md#enrollmentstatus) | yes |  | The desired enrollment status.<br>- Active - Enables the Automation feature for your account.<br>- Inactive - Disables the Automation feature for your account and stops all of your automation rules. If you opt in again later, all rules will be inactive, and you must enable the rules you want to run. You must wait at least 24 hours after opting out to opt in again.<br>Note:<br>The `Pending` and `Failed` options can't be used to update the enrollment status of an account. They are returned in the response of a request to update the enrollment status of an account.<br>If you are a member account, you can't disable Automation while an organization enrollment configuration applies. If no organization enrollment configuration applies, you also can't disable Automation while your organization rule mode is `AnyAllowed`. Ask your administrator to delete the organization enrollment configuration or disassociate your account, as applicable. |
| `clientToken` | string | no | pattern `^[a-zA-Z0-9_-]{1,64}$` | A unique, case-sensitive identifier that you provide to ensure the idempotency of the request. Must be 1-64 characters long and contain only alphanumeric characters, underscores, and hyphens. |

Response (`UpdateEnrollmentConfigurationResponse`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `status` | [EnrollmentStatus](shapes-1.md#enrollmentstatus) |  | The updated enrollment status. |
| `statusReason` | string |  | The reason for the updated enrollment status. |
| `lastUpdatedTimestamp` | timestamp |  | The timestamp when the enrollment configuration was last updated. |

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`ForbiddenException`](shapes-1.md#forbiddenexception), [`IdempotencyTokenInUseException`](shapes-1.md#idempotencytokeninuseexception), [`IdempotentParameterMismatchException`](shapes-1.md#idempotentparametermismatchexception), [`InternalServerException`](shapes-1.md#internalserverexception), [`InvalidParameterValueException`](shapes-1.md#invalidparametervalueexception), [`NotManagementAccountException`](shapes-1.md#notmanagementaccountexception), [`OptInRequiredException`](shapes-1.md#optinrequiredexception), [`ResourceNotFoundException`](shapes-1.md#resourcenotfoundexception), [`ServiceUnavailableException`](shapes-1.md#serviceunavailableexception), [`ThrottlingException`](shapes-1.md#throttlingexception)

## Notes

- Source: https://github.com/aws/api-models-aws/blob/5f67801665323ce243c208079783ed895324e99a/models/compute-optimizer-automation/service/2025-09-22/compute-optimizer-automation-2025-09-22.json (api-models-aws commit `5f67801665323ce243c208079783ed895324e99a`, 2026-11-30). Generated from the Smithy JSON AST; descriptions are the model's `smithy.api#documentation` converted from HTML (paragraphs and list items joined with `<br>`).
- Source: https://docs.aws.amazon.com/service-authorization/latest/reference/list_compute-optimizer-automation.html (Service Authorization Reference, retrieved 2026-12-01 as the Markdown twin https://docs.aws.amazon.com/service-authorization/latest/reference/full.md; CC BY-SA 4.0). IAM actions are the "IAM action" entries of the operation in the section "API operations defined by ..."; "not listed" means the documentation does not map the operation.
- Source: https://github.com/boto/botocore/blob/ba3471b9469e977642d72aea8df476b4dd26b2d1/botocore/data/compute-optimizer-automation/2025-09-22/service-2.json (botocore 1.44.15: tag object `5fcd9d76a0711fdd02f93b0a402971921fdc2d9d`, commit `ba3471b9469e977642d72aea8df476b4dd26b2d1`; Apache-2.0). boto3 method names are botocore's `xform_name(operation, "_")` for operations present in that file.
- Not published: none for this service. The Service Authorization Reference JSON is used only for a local cross-check (it states no license); it maps no operation that the documentation leaves unmapped.
- Source: https://docs.aws.amazon.com/cli/latest/reference/compute-optimizer-automation/index.html (AWS CLI v2 command reference 2.42.7, retrieved 2026-12-01). CLI commands are shown only when the reference lists them.

## Related

- [README](README.md)
