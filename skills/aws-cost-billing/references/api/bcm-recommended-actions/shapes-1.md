---
source: https://github.com/aws/api-models-aws/blob/5f67801665323ce243c208079783ed895324e99a/models/bcm-recommended-actions/service/2024-11-14/bcm-recommended-actions-2024-11-14.json
---

# AWS Billing and Cost Management Recommended Actions data types (bcm-recommended-actions)

## Signature / Usage

Structures, unions, enums and errors referenced by the operations of `bcm-recommended-actions`.

Snippet taken from https://github.com/aws/api-models-aws/blob/5f67801665323ce243c208079783ed895324e99a/models/bcm-recommended-actions/service/2024-11-14/bcm-recommended-actions-2024-11-14.json#L979-L992 (shape `RequestFilter`, lines 979-992 of the model file, verbatim):

```json
    "com.amazonaws.bcmrecommendedactions#RequestFilter": {
      "type": "structure",
      "members": {
        "actions": {
          "target": "com.amazonaws.bcmrecommendedactions#ActionFilterList",
          "traits": {
            "smithy.api#documentation": "<p>A list of action filters that define criteria for filtering results. Each filter specifies a key, match option, and corresponding values to filter on.</p>"
          }
        }
      },
      "traits": {
        "smithy.api#documentation": "<p>Enables filtering of results based on specified action criteria. You can define multiple action filters to refine results using combinations of feature type, severity level, and recommendation type.</p>"
      }
    },
```

## Options / Props

### AccessDeniedException

- Kind: structure (error, client, HTTP 403)
- You do not have sufficient access to perform this action.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `message` | string | yes |  |  |

### ActionFilter

- Kind: structure
- Describes a filter that returns a more specific list of recommended actions.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `key` | [FilterName](shapes-1.md#filtername) | yes |  | The category to filter on. Valid values are `FEATURE` for feature type, `SEVERITY` for severity level, and `TYPE` for recommendation type. |
| `matchOption` | [MatchOption](shapes-1.md#matchoption) | yes |  | Specifies how to apply the filter. Use `EQUALS` to include matching results or `NOT_EQUALS` to exclude matching results. |
| `values` | list<string> | yes | length 1.. | One or more values to match against the specified key. |

### ActionType

- Kind: enum

| Value | Description |
|---|---|
| `ADD_ALTERNATE_BILLING_CONTACT` |  |
| `CREATE_ANOMALY_MONITOR` |  |
| `CREATE_BUDGET` |  |
| `ENABLE_COST_OPTIMIZATION_HUB` |  |
| `MIGRATE_TO_GRANULAR_PERMISSIONS` |  |
| `PAYMENTS_DUE` |  |
| `PAYMENTS_PAST_DUE` |  |
| `REVIEW_ANOMALIES` |  |
| `REVIEW_BUDGET_ALERTS` |  |
| `REVIEW_BUDGETS_EXCEEDED` |  |
| `REVIEW_EXPIRING_RI` |  |
| `REVIEW_EXPIRING_SP` |  |
| `REVIEW_FREETIER_USAGE_ALERTS` |  |
| `REVIEW_FREETIER_CREDITS_REMAINING` |  |
| `REVIEW_FREETIER_DAYS_REMAINING` |  |
| `REVIEW_SAVINGS_OPPORTUNITY_RECOMMENDATIONS` |  |
| `UPDATE_EXPIRED_PAYMENT_METHOD` |  |
| `UPDATE_INVALID_PAYMENT_METHOD` |  |
| `UPDATE_TAX_EXEMPTION_CERTIFICATE` |  |
| `UPDATE_TAX_REGISTRATION_NUMBER` |  |

### Feature

- Kind: enum

| Value | Description |
|---|---|
| `ACCOUNT` |  |
| `BUDGETS` |  |
| `COST_ANOMALY_DETECTION` |  |
| `COST_OPTIMIZATION_HUB` |  |
| `FREE_TIER` |  |
| `IAM` |  |
| `PAYMENTS` |  |
| `RESERVATIONS` |  |
| `SAVINGS_PLANS` |  |
| `TAX_SETTINGS` |  |

### FilterName

- Kind: enum

| Value | Description |
|---|---|
| `FEATURE` |  |
| `SEVERITY` |  |
| `TYPE` |  |

### InternalServerException

- Kind: structure (error, server, HTTP 500)
- An unexpected error occurred during the processing of your request.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `message` | string | yes |  |  |

### MatchOption

- Kind: enum

| Value | Description |
|---|---|
| `EQUALS` |  |
| `NOT_EQUALS` |  |

### RecommendedAction

- Kind: structure
- Describes a specific recommended action.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `id` | string | no |  | The ID for the recommended action. |
| `type` | [ActionType](shapes-1.md#actiontype) | no |  | The type of action you can take by adopting the recommended action. |
| `accountId` | string | no | length 12..12; pattern `^[0-9]{12}$` | The account that the recommended action is for. |
| `severity` | [Severity](shapes-1.md#severity) | no |  | The severity associated with the recommended action. |
| `feature` | [Feature](shapes-1.md#feature) | no |  | The feature associated with the recommended action. |
| `context` | map<string, string> | no |  | Context that applies to the recommended action. |
| `nextSteps` | list<string> | no |  | The possible next steps to execute the recommended action. |
| `lastUpdatedTimeStamp` | string | no |  | The time when the recommended action status was last updated. |

### RequestFilter

- Kind: structure
- Enables filtering of results based on specified action criteria. You can define multiple action filters to refine results using combinations of feature type, severity level, and recommendation type.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `actions` | list<[ActionFilter](shapes-1.md#actionfilter)> | no |  | A list of action filters that define criteria for filtering results. Each filter specifies a key, match option, and corresponding values to filter on. |

### Severity

- Kind: enum

| Value | Description |
|---|---|
| `INFO` |  |
| `WARNING` |  |
| `CRITICAL` |  |

### ThrottlingException

- Kind: structure (error, client, HTTP 429)
- The request was denied due to request throttling.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `message` | string | yes |  |  |

### ValidationException

- Kind: structure (error, client, HTTP 400)
- The input fails to satisfy the constraints specified by an Amazon Web Services service.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `message` | string | yes |  |  |
| `reason` | [ValidationExceptionReason](shapes-1.md#validationexceptionreason) | yes |  | Provides a single, overarching explanation for the validation failure. |
| `fieldList` | list<[ValidationExceptionField](shapes-1.md#validationexceptionfield)> | no |  | Lists each problematic field and why it failed validation. |

### ValidationExceptionField

- Kind: structure
- Provides specific details about why a particular field failed validation.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `name` | string | yes |  | Provides the name of the field that failed validation. |
| `message` | string | yes |  | Provides a message explaining why the field failed validation. |

### ValidationExceptionReason

- Kind: enum

| Value | Description |
|---|---|
| `unknownOperation` |  |
| `cannotParse` |  |
| `fieldValidationFailed` |  |
| `other` |  |

## Notes

- Source: https://github.com/aws/api-models-aws/blob/5f67801665323ce243c208079783ed895324e99a/models/bcm-recommended-actions/service/2024-11-14/bcm-recommended-actions-2024-11-14.json (api-models-aws commit `5f67801665323ce243c208079783ed895324e99a`, 2026-11-30).

## Related

- [README](README.md)
