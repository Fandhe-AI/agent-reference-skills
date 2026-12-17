---
source: https://github.com/aws/api-models-aws/blob/5f67801665323ce243c208079783ed895324e99a/models/compute-optimizer-automation/service/2025-09-22/compute-optimizer-automation-2025-09-22.json
---

# Compute Optimizer Automation data types (compute-optimizer-automation)

## Signature / Usage

Structures, unions, enums and errors referenced by the operations of `compute-optimizer-automation`.

Snippet taken from https://github.com/aws/api-models-aws/blob/5f67801665323ce243c208079783ed895324e99a/models/compute-optimizer-automation/service/2025-09-22/compute-optimizer-automation-2025-09-22.json#L4219-L4229 (shape `OrganizationEnrollmentConfigurationType`, lines 4219-4229 of the model file, verbatim):

```json
    "com.amazonaws.computeoptimizerautomation#OrganizationEnrollmentConfigurationType": {
      "type": "enum",
      "members": {
        "ORGANIZATION_RULE_MODE": {
          "target": "smithy.api#Unit",
          "traits": {
            "smithy.api#enumValue": "OrganizationRuleMode"
          }
        }
      }
    },
```

## Options / Props

### AccessDeniedException

- Kind: structure (error, client, HTTP 403)
- You do not have sufficient permissions to perform this action.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `message` | string | no |  |  |

### AccountInfo

- Kind: structure
- Contains information about an Amazon Web Services account's enrollment and association status with Compute Optimizer Automation.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `accountId` | string | yes | pattern `^[0-9]{12}$` | The ID of the Amazon Web Services account. |
| `status` | [EnrollmentStatus](shapes-1.md#enrollmentstatus) | yes |  | The enrollment status of the account: Active, Inactive, Pending, or Failed. |
| `organizationRuleMode` | [OrganizationRuleMode](shapes-1.md#organizationrulemode) | yes |  | Specifies whether the management account can create Automation rules that implement optimization actions for this account. |
| `organizationRuleModeSource` | [OrganizationRuleModeSource](shapes-1.md#organizationrulemodesource) | no |  | Information about the source of the account's effective organization rule mode. |
| `statusReason` | string | no |  | The reason for the current Automation enrollment status. |
| `lastUpdatedTimestamp` | timestamp | yes |  | The timestamp when the account's Automation enrollment status was last updated. |

### AutoEnrollMemberAccounts

- Kind: enum

| Value | Description |
|---|---|
| `All` |  |
| `None` |  |

### AutomationEvent

- Kind: structure
- Contains information about an automation event.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `eventId` | string | no | pattern `^[0-9A-Za-z]{16}$` | The unique identifier for the automation event. |
| `eventDescription` | string | no |  | A description of the automation event. |
| `eventType` | [EventType](shapes-1.md#eventtype) | no |  | The type of automation event. |
| `eventStatus` | [EventStatus](shapes-1.md#eventstatus) | no |  | The current status of the automation event. |
| `eventStatusReason` | string | no |  | The reason for the current event status. |
| `resourceArn` | string | no | pattern `^arn:aws[a-z0-9-]*:[a-z0-9-]+:[a-z0-9-]*:[0-9]{0,12}:[a-zA-Z0-9/_.-]+$` | The Amazon Resource Name (ARN) of the resource affected by the automation event. |
| `resourceId` | string | no | length 1..100; pattern `^[a-zA-Z0-9_.-]+$` | The ID of the resource affected by the automation event. |
| `recommendedActionId` | string | no | pattern `^[0-9A-Za-z]{16}$` | The ID of the recommended action associated with this automation event. |
| `accountId` | string | no | pattern `^[0-9]{12}$` | The Amazon Web Services account ID associated with the automation event. |
| `region` | string | no |  | The Amazon Web Services Region where the automation event occurred. |
| `ruleId` | string | no | pattern `^[0-9A-Za-z]{16}$` | The ID of the automation rule that triggered this event. |
| `resourceType` | [ResourceType](shapes-1.md#resourcetype) | no |  | The type of resource affected by the automation event. |
| `createdTimestamp` | timestamp | no |  | The timestamp when the automation event was created. |
| `completedTimestamp` | timestamp | no |  | The timestamp when the automation event completed. |
| `estimatedMonthlySavings` | [EstimatedMonthlySavings](shapes-1.md#estimatedmonthlysavings) | no |  | The estimated monthly cost savings associated with this automation event. |

### AutomationEventFilter

- Kind: structure
- A filter to apply when listing automation events.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `name` | string | yes |  | The name of the filter to apply. |
| `values` | list<string> | yes |  | The values to use for the specified filter. For the `ResourceType`, `EventType`, and `EventStatus` filters, the value that you specify must exactly match the corresponding field of the automation event, including case. For example, specify `Complete`, not `complete`. Wildcards aren't supported. An asterisk (`*`) or a question mark (`?`) in a value matches only that literal character.<br>Valid values for the `EventStatus` filter are `Ready`, `InProgress`, `Complete`, `Failed`, `Cancelled`, `RollbackReady`, `RollbackInProgress`, `RollbackComplete`, and `RollbackFailed`. |

### AutomationEventStep

- Kind: structure
- Contains information about a step in an automation event.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `eventId` | string | no | pattern `^[0-9A-Za-z]{16}$` | The ID of the automation event this step belongs to. |
| `stepId` | string | no | pattern `^[0-9A-Za-z]{16}$` | The unique identifier for this step. |
| `stepType` | [StepType](shapes-1.md#steptype) | no |  | The type of step. |
| `stepStatus` | [StepStatus](shapes-1.md#stepstatus) | no |  | The current status of the step. |
| `resourceId` | string | no | length 1..100; pattern `^[a-zA-Z0-9_.-]+$` | The unique identifier of the resource being acted upon in this step. |
| `startTimestamp` | timestamp | no |  | The timestamp when this automation event step started execution. |
| `completedTimestamp` | timestamp | no |  | The timestamp when this automation event step completed execution. |
| `estimatedMonthlySavings` | [EstimatedMonthlySavings](shapes-1.md#estimatedmonthlysavings) | no |  |  |

### AutomationEventSummary

- Kind: structure
- A summary of automation events grouped by specified dimensions.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `key` | string | no |  | The key identifier for this summary grouping. |
| `dimensions` | list<[SummaryDimension](shapes-1.md#summarydimension)> | no |  | The dimensions used to group this summary, such as event status. |
| `timePeriod` | [TimePeriod](shapes-1.md#timeperiod) | no |  | The time period covered by this summary, with inclusive start time and exclusive end time. |
| `total` | [SummaryTotals](shapes-1.md#summarytotals) | no |  | The aggregated totals for this summary, including event count and estimated savings. |

### AutomationRule

- Kind: structure
- Represents a complete automation rule configuration including criteria, schedule, and execution settings.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `ruleArn` | string | no | pattern `^arn:aws:compute-optimizer::[0-9]{12}:automation-rule/[a-zA-Z0-9_-]+$` | The Amazon Resource Name (ARN) of the automation rule. |
| `ruleId` | string | no | pattern `^[0-9A-Za-z]{16}$` | The unique identifier of the automation rule. |
| `name` | string | no | length 0..128; pattern `^[a-zA-Z0-9_-]*$` | The name of the automation rule. |
| `description` | string | no |  | A description of the automation rule. |
| `ruleType` | [RuleType](shapes-1.md#ruletype) | no |  | The type of automation rule (OrganizationRule or AccountRule). |
| `ruleRevision` | long | no |  | The revision number of the automation rule. |
| `accountId` | string | no | pattern `^[0-9]{12}$` | The 12-digit Amazon Web Services account ID that owns this automation rule. |
| `organizationConfiguration` | [OrganizationConfiguration](shapes-1.md#organizationconfiguration) | no |  | Configuration settings for organization-wide rules. |
| `priority` | string | no |  | A string representation of a decimal number between 0 and 1 (having up to 30 digits after the decimal point) that determines the priority of the rule. When multiple rules match the same recommended action, Compute Optimizer assigns the action to the rule with the lowest priority value (highest priority), even if that rule is scheduled to run later than other matching rules. |
| `recommendedActionTypes` | list<[RecommendedActionType](shapes-1.md#recommendedactiontype)> | no |  | List of recommended action types that this rule can execute. |
| `schedule` | [Schedule](shapes-1.md#schedule) | no |  | The schedule configuration for when the automation rule should execute. |
| `status` | [RuleStatus](shapes-1.md#rulestatus) | no |  | The current status of the automation rule (Active or Inactive). |
| `createdTimestamp` | timestamp | no |  | The timestamp when the automation rule was created. |
| `lastUpdatedTimestamp` | timestamp | no |  | The timestamp when the automation rule was last updated. |

### ComparisonOperator

- Kind: enum

| Value | Description |
|---|---|
| `StringEquals` |  |
| `StringNotEquals` |  |
| `StringEqualsIgnoreCase` |  |
| `StringNotEqualsIgnoreCase` |  |
| `StringLike` |  |
| `StringNotLike` |  |
| `NumericEquals` |  |
| `NumericNotEquals` |  |
| `NumericLessThan` |  |
| `NumericLessThanEquals` |  |
| `NumericGreaterThan` |  |
| `NumericGreaterThanEquals` |  |
| `StringEqualsIfExists` |  |
| `StringNotEqualsIfExists` |  |
| `StringEqualsIgnoreCaseIfExists` |  |
| `StringNotEqualsIgnoreCaseIfExists` |  |
| `StringLikeIfExists` |  |
| `StringNotLikeIfExists` |  |
| `NumericEqualsIfExists` |  |
| `NumericNotEqualsIfExists` |  |
| `NumericLessThanIfExists` |  |
| `NumericLessThanEqualsIfExists` |  |
| `NumericGreaterThanIfExists` |  |
| `NumericGreaterThanEqualsIfExists` |  |

### ConflictException

- Kind: structure (error, client, HTTP 409)
- The request conflicts with a concurrent change to the same resource. Retry the request.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `message` | string | no |  |  |

### Criteria

- Kind: structure
- A set of conditions that specify which recommended action qualify for implementation. When a rule is active and a recommended action matches these criteria, Compute Optimizer implements the action at the scheduled run time. You can specify up to 20 conditions per filter criteria and 20 values per condition.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `region` | list<[StringCriteriaCondition](shapes-1.md#stringcriteriacondition)> | no |  | Filter criteria for Amazon Web Services regions where resources must be located. |
| `resourceArn` | list<[StringCriteriaCondition](shapes-1.md#stringcriteriacondition)> | no |  | Filter criteria for specific resource ARNs to include or exclude. |
| `ebsVolumeType` | list<[StringCriteriaCondition](shapes-1.md#stringcriteriacondition)> | no |  | Filter criteria for EBS volume types, such as gp2, gp3, io1, io2, st1, or sc1. |
| `ebsVolumeSizeInGib` | list<[IntegerCriteriaCondition](shapes-1.md#integercriteriacondition)> | no |  | Filter criteria for EBS volume sizes in gibibytes (GiB). |
| `estimatedMonthlySavings` | list<[DoubleCriteriaCondition](shapes-1.md#doublecriteriacondition)> | no |  | Filter criteria for estimated monthly cost savings from the recommended action. |
| `resourceTag` | list<[ResourceTagsCriteriaCondition](shapes-1.md#resourcetagscriteriacondition)> | no |  | Filter criteria for resource tags, allowing filtering by tag key and value combinations. |
| `lookBackPeriodInDays` | list<[IntegerCriteriaCondition](shapes-1.md#integercriteriacondition)> | no |  | Filter criteria for the lookback period in days used to analyze resource utilization. |
| `restartNeeded` | list<[StringCriteriaCondition](shapes-1.md#stringcriteriacondition)> | no |  | Filter criteria indicating whether the recommended action requires a resource restart. Valid values are `true` and `false`. Values are case-sensitive unless you use an `IgnoreCase` comparison operator. For example, `StringEquals` with the value `False` matches no recommended actions. |

### DoubleCriteriaCondition

- Kind: structure
- Defines a condition for filtering based on double/floating-point numeric values with comparison operators.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `comparison` | [ComparisonOperator](shapes-1.md#comparisonoperator) | no |  | The comparison operator used to evaluate the attribute against the specified values. Only operators that begin with `Numeric` are valid. Any other operator returns an `InvalidParameterValueException`. |
| `values` | list<double> | no |  | The list of double values to compare against using the specified comparison operator. |

### EbsVolume

- Kind: structure
- Represents an Amazon EBS volume with its configuration and snapshot usage information.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `configuration` | [EbsVolumeConfiguration](shapes-1.md#ebsvolumeconfiguration) | no |  | The configuration details of the EBS volume, including type, size, IOPS, and throughput. |

### EbsVolumeConfiguration

- Kind: structure
- Configuration details for an Amazon EBS volume.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `type` | string | no |  | The EBS volume type, such as gp2, gp3, io1, io2, st1, or sc1. |
| `sizeInGib` | integer | no |  | The size of the EBS volume in gibibytes (GiB). |
| `iops` | integer | no |  | The number of I/O operations per second (IOPS) provisioned for the volume. |
| `throughput` | integer | no |  | The throughput in MiB/s provisioned for the volume (applicable to gp3, io1, and io2bx volumes). |

### EnrollmentStatus

- Kind: enum

| Value | Description |
|---|---|
| `Active` |  |
| `Inactive` |  |
| `Pending` |  |
| `Failed` |  |

### EstimatedMonthlySavings

- Kind: structure
- Contains information about estimated monthly cost savings.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `currency` | string | yes |  | The currency of the estimated savings. |
| `beforeDiscountSavings` | double | yes |  | The estimated monthly savings before applying any discounts. |
| `afterDiscountSavings` | double | yes |  | The estimated monthly savings after applying any discounts. |
| `savingsEstimationMode` | [SavingsEstimationMode](shapes-1.md#savingsestimationmode) | yes |  | The mode used to calculate savings, either BeforeDiscount or AfterDiscount. |

### EventStatus

- Kind: enum

| Value | Description |
|---|---|
| `Ready` |  |
| `InProgress` |  |
| `Complete` |  |
| `Failed` |  |
| `Cancelled` |  |
| `RollbackReady` |  |
| `RollbackInProgress` |  |
| `RollbackComplete` |  |
| `RollbackFailed` |  |

### EventType

- Kind: enum
- Event type enumeration

| Value | Description |
|---|---|
| `SnapshotAndDeleteUnattachedEbsVolume` |  |
| `UpgradeEbsVolumeType` |  |

### Filter

- Kind: structure
- A filter used to narrow down results based on specific criteria.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `name` | string | yes |  | The name of the filter field to apply. |
| `values` | list<string> | yes |  | The list of values to filter by for the specified filter field. |

### ForbiddenException

- Kind: structure (error, client, HTTP 403)
- You are not authorized to perform this action.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `message` | string | no |  |  |

### IdempotencyTokenInUseException

- Kind: structure (error, client, HTTP 409)
- The specified client token is already in use.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `message` | string | no |  |  |

### IdempotentParameterMismatchException

- Kind: structure (error, client, HTTP 409)
- Exception thrown when the same client token is used with different parameters, indicating a mismatch in idempotent request parameters.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `message` | string | no |  |  |

### IntegerCriteriaCondition

- Kind: structure
- Defines a condition for filtering based on integer values with comparison operators.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `comparison` | [ComparisonOperator](shapes-1.md#comparisonoperator) | no |  | The comparison operator used to evaluate the attribute against the specified values. Only operators that begin with `Numeric` are valid. Any other operator returns an `InvalidParameterValueException`. |
| `values` | list<integer> | no |  | The list of integer values to compare against using the specified comparison operator. |

### InternalServerException

- Kind: structure (error, server, HTTP 500)
- An internal error occurred while processing the request.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `message` | string | no |  |  |

### InvalidParameterValueException

- Kind: structure (error, client, HTTP 400)
- One or more parameter values are not valid.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `message` | string | no |  |  |

### NotManagementAccountException

- Kind: structure (error, client, HTTP 400)
- The operation can only be performed by an organization's management account or a delegated administrator.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `message` | string | no |  |  |

### OptInRequiredException

- Kind: structure (error, client, HTTP 403)
- The account must be opted in to Compute Optimizer Automation before performing this action.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `message` | string | no |  |  |

### OrganizationConfiguration

- Kind: structure
- Configuration settings that define the scope of an organization-wide automation rule. Each organizational unit (OU) list can contain up to 150 OUs or organization roots, and each account list can contain up to 50 accounts. Each included OU or organization root must have an effective organization rule mode of `AnyAllowed`. Exclusions take precedence over inclusions. An account that is in an included OU and is also excluded is excluded. The rule doesn't apply to the management account when the account is reached through an OU or the organization root.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `ruleApplyOrder` | [RuleApplyOrder](shapes-1.md#ruleapplyorder) | no |  | Specifies when organization rules should be applied relative to account rules. |
| `accountIds` | list<string> | no | length 1..50 | The specific Amazon Web Services account IDs where the organization rule should be applied. You can specify up to 50 account IDs. |
| `organizationalUnitIds` | list<string> | no | length 1..150 | The organizational unit (OU) or organization root IDs to include in the organization rule scope. The rule applies to accounts in the specified OUs and their child OUs. You can specify up to 150 IDs. |
| `excludedOrganizationalUnitIds` | list<string> | no | length 1..150 | The organizational unit (OU) or organization root IDs to exclude from the organization rule scope. The rule doesn't apply to accounts in the specified OUs or their child OUs. You can specify up to 150 IDs. |
| `excludedAccountIds` | list<string> | no | length 1..50 | The Amazon Web Services account IDs to exclude from the organization rule scope. You can specify up to 50 account IDs. An excluded account remains excluded even if it is in an included OU. |

### OrganizationEnrollmentConfiguration

- Kind: structure
- An organization enrollment configuration sets the organization rule mode on an account, organizational unit (OU), or the organization root and enables Automation for affected member accounts that have opted in to Compute Optimizer.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `targetId` | string | yes |  | The ID of the account, organizational unit (OU), or organization root on which the configuration is stored. |
| `targetType` | [OrganizationTargetType](shapes-1.md#organizationtargettype) | yes |  | The type of target on which the configuration is stored. |
| `organizationRuleMode` | [OrganizationRuleMode](shapes-1.md#organizationrulemode) | no |  | The organization rule mode set on the target by the organization enrollment configuration. |

### OrganizationEnrollmentConfigurationStatus

- Kind: enum

| Value | Description |
|---|---|
| `Active` |  |
| `Inactive` |  |

### OrganizationEnrollmentConfigurationType

- Kind: enum

| Value | Description |
|---|---|
| `OrganizationRuleMode` |  |

### OrganizationRuleMode

- Kind: enum

| Value | Description |
|---|---|
| `AnyAllowed` |  |
| `NoneAllowed` |  |

### OrganizationRuleModeSource

- Kind: structure
- Information about the source of an effective organization rule mode.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `sourceType` | [OrganizationRuleModeSourceType](shapes-1.md#organizationrulemodesourcetype) | yes |  | How the effective organization rule mode is supplied.<br>- `Applied` - An organization enrollment configuration is on this organizational unit or account.<br>- `Inherited` - The organization enrollment configuration is on the parent organizational unit or root.<br>- `Direct` - The organization rule mode is set on the account itself, with no organization enrollment configuration applied.<br>- `Default` - No organization enrollment configuration applies, so the organization rule mode is None allowed. |
| `sourceTargetId` | string | no |  | The ID of the account, organizational unit (OU), or organization root that has the organization enrollment configuration. This field is omitted when `sourceType` is `Direct` or `Default`. |

### OrganizationRuleModeSourceType

- Kind: enum

| Value | Description |
|---|---|
| `Applied` |  |
| `Inherited` |  |
| `Direct` |  |
| `Default` |  |

### OrganizationScope

- Kind: structure
- Defines the scope for organization-level rules when previewing matching actions.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `accountIds` | list<string> | no | length 1..50 | List of Amazon Web Services account IDs to include in the organization scope. |
| `organizationalUnitIds` | list<string> | no | length 1..150 | The organizational unit (OU) or organization root IDs to include in the preview scope. The preview includes accounts in the specified OUs and their child OUs. |
| `excludedOrganizationalUnitIds` | list<string> | no | length 1..150 | The organizational unit (OU) or organization root IDs to exclude from the preview scope. The preview doesn't include accounts in the specified OUs or their child OUs. |
| `excludedAccountIds` | list<string> | no | length 1..50 | The Amazon Web Services account IDs to exclude from the preview scope. |

### OrganizationTarget

- Kind: union
- An account, organizational unit (OU), or organization root to which an organization enrollment configuration applies. The management account can't be specified as an account target.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `accountId` | string | no | pattern `^[0-9]{12}$` | The ID of the member account to target. You can't specify the management account. |
| `organizationalUnitId` | string | no | length 1..68; pattern `^(r-[0-9a-z]{4,32}\|ou-[0-9a-z]{4,32}-[a-z0-9]{8,32})$` | The ID of the organizational unit (OU) or organization root to target. |

### OrganizationTargetType

- Kind: enum

| Value | Description |
|---|---|
| `Account` |  |
| `OrganizationalUnit` |  |

### OrganizationalUnitInfo

- Kind: structure
- Information about an organizational unit (OU) or the organization root, including whether an applicable organization enrollment configuration enables Automation for member accounts and the effective organization rule mode.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `organizationalUnitId` | string | yes | length 1..68; pattern `^(r-[0-9a-z]{4,32}\|ou-[0-9a-z]{4,32}-[a-z0-9]{8,32})$` | The ID of the organizational unit (OU) or organization root. |
| `autoEnrollMemberAccounts` | [AutoEnrollMemberAccounts](shapes-1.md#autoenrollmemberaccounts) | yes |  | Whether an applicable organization enrollment configuration enables Automation for eligible member accounts beneath the organizational unit (OU) or organization root.<br>- `All` - An organization enrollment configuration applies and enables Automation for affected member accounts, including accounts that join later. This value applies to configurations with either `AnyAllowed` or `NoneAllowed`.<br>- `None` - No organization enrollment configuration applies, so Automation isn't enabled by an organization enrollment configuration. |
| `organizationRuleMode` | [OrganizationRuleMode](shapes-1.md#organizationrulemode) | yes |  | The effective organization rule mode for the organizational unit or organization root. |
| `organizationRuleModeSource` | [OrganizationRuleModeSource](shapes-1.md#organizationrulemodesource) | yes |  | Information about the source of the effective organization rule mode. |

### PreviewResult

- Kind: structure
- Contains the results of previewing an automation rule against available recommendations.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `recommendedActionId` | string | no | pattern `^[0-9A-Za-z]{16}$` | The ID of the recommended action being previewed. |
| `resourceArn` | string | no | pattern `^arn:aws[a-z0-9-]*:[a-z0-9-]+:[a-z0-9-]*:[0-9]{0,12}:[a-zA-Z0-9/_.-]+$` | The Amazon Resource Name (ARN) of the resource affected by the recommended action. |
| `resourceId` | string | no | length 1..100; pattern `^[a-zA-Z0-9_.-]+$` | The ID of the resource affected by the recommended action. |
| `accountId` | string | no | pattern `^[0-9]{12}$` | The Amazon Web Services account ID associated with the resource. |
| `region` | string | no |  | The Amazon Web Services Region where the resource is located. |
| `resourceType` | [ResourceType](shapes-1.md#resourcetype) | no |  | The type of resource being evaluated. |
| `lookBackPeriodInDays` | integer | no |  | The number of days of historical data used to analyze the resource. |
| `recommendedActionType` | [RecommendedActionType](shapes-1.md#recommendedactiontype) | no |  | The type of recommended action being previewed. |
| `currentResourceSummary` | string | no |  | A summary of the resource's current configuration. |
| `currentResourceDetails` | [ResourceDetails](shapes-1.md#resourcedetails) | no |  |  |
| `recommendedResourceSummary` | string | no |  | A summary of the resource's recommended configuration. |
| `recommendedResourceDetails` | [ResourceDetails](shapes-1.md#resourcedetails) | no |  |  |
| `restartNeeded` | boolean | no |  | Indicates whether implementing the recommended action requires a resource restart. |
| `estimatedMonthlySavings` | [EstimatedMonthlySavings](shapes-1.md#estimatedmonthlysavings) | no |  |  |
| `resourceTags` | list<[Tag](shapes-1.md#tag)> | no | length ..200 | The tags associated with the resource. |

### PreviewResultSummary

- Kind: structure
- Contains a summary of preview results for an automation rule.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `key` | string | yes |  | The key identifier for this preview result summary. |
| `total` | [RulePreviewTotal](shapes-1.md#rulepreviewtotal) | yes |  |  |

### RecommendedAction

- Kind: structure
- Contains information about a recommended action that can be applied to optimize an Amazon Web Services resource.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `recommendedActionId` | string | no | pattern `^[0-9A-Za-z]{16}$` | The unique identifier of the recommended action. |
| `resourceArn` | string | no | pattern `^arn:aws[a-z0-9-]*:[a-z0-9-]+:[a-z0-9-]*:[0-9]{0,12}:[a-zA-Z0-9/_.-]+$` | The Amazon Resource Name (ARN) of the resource that the recommendation applies to. |
| `resourceId` | string | no | length 1..100; pattern `^[a-zA-Z0-9_.-]+$` | The ID of the resource that the recommendation applies to. |
| `accountId` | string | no | pattern `^[0-9]{12}$` | The Amazon Web Services account ID that owns the resource. |
| `region` | string | no |  | The Amazon Web Services Region where the resource is located. |
| `resourceType` | [ResourceType](shapes-1.md#resourcetype) | no |  | The type of resource being evaluated. |
| `lookBackPeriodInDays` | integer | no |  | The number of days of historical data used to generate the recommendation. |
| `recommendedActionType` | [RecommendedActionType](shapes-1.md#recommendedactiontype) | no |  | The type of action being recommended. |
| `currentResourceSummary` | string | no |  | A summary of the resource's current configuration. |
| `currentResourceDetails` | [ResourceDetails](shapes-1.md#resourcedetails) | no |  |  |
| `recommendedResourceSummary` | string | no |  | A summary of the resource's recommended configuration. |
| `recommendedResourceDetails` | [ResourceDetails](shapes-1.md#resourcedetails) | no |  |  |
| `restartNeeded` | boolean | no |  | Indicates whether implementing the recommended action requires a resource restart. |
| `estimatedMonthlySavings` | [EstimatedMonthlySavings](shapes-1.md#estimatedmonthlysavings) | no |  |  |
| `resourceTags` | list<[Tag](shapes-1.md#tag)> | no | length ..200 | The tags associated with the resource. |

### RecommendedActionFilter

- Kind: structure
- A filter used to narrow down recommended action results based on specific criteria. If a filter has more than one value, a recommended action matches the filter when it matches any of the values. If you specify more than one filter, a recommended action must match all of the filters.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `name` | string | yes |  | The name of the filter field to apply. |
| `values` | list<string> | yes |  | The list of values to filter by for the specified filter name. Wildcards aren't supported. An asterisk (`*`) or a question mark (`?`) in a value matches only that literal character. How a value is matched depends on the filter name:<br>ResourceType, RecommendedActionType, ResourceId, and AccountId<br>The value that you specify must exactly match the corresponding field of the recommended action, including case. For example, specify `EbsVolume`, not `ebsvolume`.<br>CurrentResourceDetailsEbsVolumeType<br>Matches when the value appears anywhere in the current resource details of the recommended action, which include the volume type, size, IOPS, and throughput. Matching is case sensitive, and a partial value also matches. For example, `gp` matches both `gp2` and `gp3` volumes, and `100` matches any volume whose size, IOPS, or throughput contains 100. To filter by volume type, specify the complete volume type, such as `gp3` or `io2`.<br>ResourceTagsKey and ResourceTagsValue<br>Matches when the value appears anywhere in the tags of the resource. Both filter names search every tag key and tag value. Matching is case sensitive, and a partial value also matches. For example, a `ResourceTagsKey` value of `test` matches a resource that has a tag value of `test`.<br>LookBackPeriodInDays<br>Matches when the lookback period of the recommended action equals the value. Specify a number of days, such as `14`.<br>RestartNeeded<br>Matches recommended actions based on whether implementing them requires a resource restart. Specify `true` or `false`. |

### RecommendedActionSummary

- Kind: structure
- Summary information about recommended actions, grouped by specific criteria with totals and counts.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `key` | string | yes |  | The grouping key used to categorize the recommended actions in this summary. |
| `total` | [RecommendedActionTotal](shapes-1.md#recommendedactiontotal) | yes |  | Aggregate totals for the recommended actions in this group, including count and estimated savings. |

### RecommendedActionTotal

- Kind: structure
- Aggregate totals for a group of recommended actions, including count and estimated monthly savings.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `recommendedActionCount` | integer | yes |  | The total number of recommended actions in this group. |
| `estimatedMonthlySavings` | [EstimatedMonthlySavings](shapes-1.md#estimatedmonthlysavings) | yes |  |  |

### RecommendedActionType

- Kind: enum
- Recommended action type enumeration

| Value | Description |
|---|---|
| `SnapshotAndDeleteUnattachedEbsVolume` |  |
| `UpgradeEbsVolumeType` |  |

### ResourceDetails

- Kind: union
- Detailed configuration information for a specific Amazon Web Services resource, with type-specific details.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `ebsVolume` | [EbsVolume](shapes-1.md#ebsvolume) | no |  | Detailed configuration information specific to EBS volumes, including volume type, size, IOPS, and throughput settings. |

### ResourceNotFoundException

- Kind: structure (error, client, HTTP 404)
- The specified resource was not found.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `message` | string | no |  |  |

### ResourceTagsCriteriaCondition

- Kind: structure
- Criteria condition for filtering resources based on their tags, including comparison operators and values.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `comparison` | [ComparisonOperator](shapes-1.md#comparisonoperator) | no |  | The comparison operator used to evaluate the attribute against the specified values. Only operators that begin with `String` are valid. Any other operator returns an `InvalidParameterValueException`. |
| `key` | string | no | length 1..512; pattern `^[\w\s\.\-\:\/\=\+\@\*\?]+$` | The tag key to use for comparison when filtering resources. |
| `values` | list<string> | no |  | List of tag values to compare against when filtering resources. |

### ResourceType

- Kind: enum

| Value | Description |
|---|---|
| `EbsVolume` |  |

### RuleApplyOrder

- Kind: enum

| Value | Description |
|---|---|
| `BeforeAccountRules` |  |
| `AfterAccountRules` |  |

### RulePreviewTotal

- Kind: structure
- Aggregate totals for automation rule preview results, including count and estimated savings.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `recommendedActionCount` | integer | yes |  | The total number of recommended actions matching the rule preview configuration. |
| `estimatedMonthlySavings` | [EstimatedMonthlySavings](shapes-1.md#estimatedmonthlysavings) | yes |  |  |

### RuleStatus

- Kind: enum

| Value | Description |
|---|---|
| `Active` |  |
| `Inactive` |  |

### RuleType

- Kind: enum

| Value | Description |
|---|---|
| `OrganizationRule` |  |
| `AccountRule` |  |

### SavingsEstimationMode

- Kind: enum

| Value | Description |
|---|---|
| `BeforeDiscount` |  |
| `AfterDiscount` |  |

### Schedule

- Kind: structure
- Configuration for scheduling when automation rules should execute, including timing and execution windows.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `scheduleExpression` | string | no |  | The expression that defines when the schedule runs. `cron` expression is supported. A `cron` expression consists of six fields separated by white spaces: (`minutes` `hours` `day_of_month` `month` `day_of_week` `year`)<br>Note:<br>You can schedule rules to run at most once per day. Your cron expression must use specific values (not wildcards) for the minutes and hours fields. For example: (`30 12 * * *`) runs daily at 12:30 PM UTC. |
| `scheduleExpressionTimezone` | string | no |  | The timezone to use when interpreting the schedule expression. |
| `executionWindowInMinutes` | integer | no | range 60..1440 | The time window in minutes during which the automation rule can start implementing recommended actions. |

### ServiceQuotaExceededException

- Kind: structure (error, client, HTTP 402)
- The request would exceed service quotas.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `message` | string | no |  |  |

### ServiceUnavailableException

- Kind: structure (error, server, HTTP 503)
- The service is temporarily unavailable.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `message` | string | no |  |  |

### StepStatus

- Kind: enum

| Value | Description |
|---|---|
| `Ready` |  |
| `InProgress` |  |
| `Complete` |  |
| `Failed` |  |

### StepType

- Kind: enum

| Value | Description |
|---|---|
| `CreateEbsSnapshot` |  |
| `DeleteEbsVolume` |  |
| `ModifyEbsVolume` |  |
| `CreateEbsVolume` |  |

### StringCriteriaCondition

- Kind: structure
- Criteria condition for filtering based on string values, including comparison operators and target values.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `comparison` | [ComparisonOperator](shapes-1.md#comparisonoperator) | no |  | The comparison operator used to evaluate the attribute against the specified values. Only operators that begin with `String` are valid. Any other operator returns an `InvalidParameterValueException`. |
| `values` | list<string> | no |  | List of string values to compare against when applying the criteria condition. |

### SummaryDimension

- Kind: structure
- A key-value pair used to categorize and group summary data for analysis and reporting.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `key` | string | yes |  | The dimension key used for categorizing summary data. |
| `value` | string | yes |  | The specific value for this dimension key used in the summary grouping. |

### SummaryTotals

- Kind: structure
- Aggregate totals for automation events, including counts and estimated savings.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `automationEventCount` | integer | no |  | The total number of automation events in this summary group. |
| `estimatedMonthlySavings` | [EstimatedMonthlySavings](shapes-1.md#estimatedmonthlysavings) | no |  |  |

### Tag

- Kind: structure
- A key-value pair used to categorize and organize Amazon Web Services resources and automation rules.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `key` | string | yes | length 1..128; pattern `^[\w\s\.\-\:\/\=\+\@]+$` | The tag key, which can be up to 128 characters long. |
| `value` | string | yes | length ..256; pattern `^[\w\s\.\-\:\/\=\+\@]*$` | The tag value, which can be up to 256 characters long. |

### ThrottlingException

- Kind: structure (error, client, HTTP 429)
- The request was denied due to request throttling.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `message` | string | no |  |  |

### TimePeriod

- Kind: structure
- Defines a time range with inclusive start time and exclusive end time for filtering and analysis.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `startTimeInclusive` | timestamp | no |  | The start time of the period, inclusive. Events at or after this time are included. |
| `endTimeExclusive` | timestamp | no |  | The end time of the period, exclusive. Events before this time are included. |

## Notes

- Source: https://github.com/aws/api-models-aws/blob/5f67801665323ce243c208079783ed895324e99a/models/compute-optimizer-automation/service/2025-09-22/compute-optimizer-automation-2025-09-22.json (api-models-aws commit `5f67801665323ce243c208079783ed895324e99a`, 2026-11-30).

## Related

- [README](README.md)
