---
source: https://github.com/aws/api-models-aws/blob/5f67801665323ce243c208079783ed895324e99a/models/pricing-plan-manager/service/2025-08-05/pricing-plan-manager-2025-08-05.json
---

# PricingPlanManager data types (pricing-plan-manager)

## Signature / Usage

Structures, unions, enums and errors referenced by the operations of `pricing-plan-manager`.

Snippet taken from https://github.com/aws/api-models-aws/blob/5f67801665323ce243c208079783ed895324e99a/models/pricing-plan-manager/service/2025-08-05/pricing-plan-manager-2025-08-05.json#L1658-L1670 (shape `ThrottlingException`, lines 1658-1670 of the model file, verbatim):

```json
    "com.amazonaws.pricingplanmanager#ThrottlingException": {
      "type": "structure",
      "members": {
        "message": {
          "target": "smithy.api#String"
        }
      },
      "traits": {
        "smithy.api#documentation": "<p>The request rate exceeds the allowed limit. Wait briefly and retry the request.</p>",
        "smithy.api#error": "client",
        "smithy.api#httpError": 429
      }
    },
```

## Options / Props

### AccessDeniedException

- Kind: structure (error, client, HTTP 403)
- You do not have the required permissions to perform this operation. Verify that your IAM policy grants access to this action.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `message` | string | yes |  |  |

### ApprovalMode

- Kind: enum
- Determines whether a subscription requires explicit approval before billing starts.

| Value | Description |
|---|---|
| `MANUAL` |  |
| `IMMEDIATE` |  |

### ConflictException

- Kind: structure (error, client, HTTP 409)
- The request conflicts with the current state of the resource. This typically occurs when the `ETag` value in the `If-Match` header does not match the current version of the subscription. Retrieve the latest version and retry.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `message` | string | yes |  |  |
| `resourceId` | string | yes |  | The identifier of the resource that has a conflicting state. |

### InternalServerException

- Kind: structure (error, server, HTTP 500)
- An unexpected error occurred on the server. Retry the request.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `message` | string | yes |  |  |

### ResourceNotFoundException

- Kind: structure (error, client, HTTP 404)
- The specified subscription was not found. Verify that the ARN is correct and that the subscription belongs to your account.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `message` | string | yes |  |  |
| `resourceId` | string | yes |  | The identifier of the resource that was not found. |

### ScheduledChange

- Kind: structure
- A pending change on a subscription that takes effect at the end of the current billing period, such as a tier downgrade or cancellation.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `changeType` | [ScheduledChangeType](shapes-1.md#scheduledchangetype) | yes |  | The type of pending change. Possible values are `DOWNGRADE` (a tier change to a lower level) and `CANCELLATION` (subscription termination). |
| `effectiveDate` | timestamp | no |  | The date and time when the change takes effect, in ISO 8601 format. This value is populated after the change is confirmed by the billing system. |
| `planTier` | string | no |  | For downgrades, the tier level that the subscription will change to. Not present for cancellations. |
| `usageLevel` | string | no |  | For downgrades, the target usage level after the change takes effect. |

### ScheduledChangeType

- Kind: enum
- The type of pending change on a subscription.<br>Possible values:<br>- `DOWNGRADE` — The subscription tier is being lowered at the end of the billing period.<br>- `CANCELLATION` — The subscription is being terminated at the end of the billing period.

| Value | Description |
|---|---|
| `DOWNGRADE` |  |
| `CANCELLATION` |  |

### ServiceQuotaExceededException

- Kind: structure (error, client, HTTP 402)
- The request would exceed a service limit. You have reached the maximum number of subscriptions allowed for your account.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `message` | string | yes |  |  |

### Status

- Kind: enum
- The status of a flat-rate pricing subscription.<br>Possible values:<br>- `PENDING_APPROVAL` — The subscription was created with manual approval and is waiting for an `ApprovePaidSubscription` call.<br>- `ACTIVE` — The subscription is active and resources are covered by flat-rate pricing.<br>- `SYNC_IN_PROGRESS` — A change is being applied to the subscription. Wait for the operation to complete before making additional changes.<br>- `FAILED` — The subscription encountered an error. Check the `statusReason` field for details.

| Value | Description |
|---|---|
| `PENDING_APPROVAL` |  |
| `ACTIVE` |  |
| `SYNC_IN_PROGRESS` |  |
| `FAILED` |  |

### Subscription

- Kind: structure
- The full details of a flat-rate pricing subscription, including its current configuration, status, and associated resources.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `arn` | string | yes | length 1..2048 | The Amazon Resource Name (ARN) that uniquely identifies this subscription. |
| `planFamily` | string | yes |  | The pricing plan family for the subscription, such as `CloudFront`. |
| `planTier` | string | yes |  | The current tier level of the pricing plan, such as `FREE`, `PRO`, `BUSINESS`, or `PREMIUM`. |
| `usageLevel` | string | no |  | The usage level within the plan tier. When present, indicates a specific capacity configuration beyond the base tier. |
| `scheduledChange` | [ScheduledChange](shapes-1.md#scheduledchange) | no |  | A pending change that will take effect at the end of the current billing period. This field is present only when a downgrade or cancellation is scheduled. |
| `status` | [Status](shapes-1.md#status) | yes |  | The current status of the subscription. For the list of possible values, see the `Status` type. |
| `statusReason` | string | no |  | A human-readable explanation of the current status, present when additional context is available. |
| `resourceArns` | list<string> | yes | length 1..10 | The ARNs of the resources covered by this subscription. |
| `createdAt` | timestamp | yes |  | The date and time when the subscription was created, in ISO 8601 format. |
| `updatedAt` | timestamp | yes |  | The date and time when the subscription was last modified, in ISO 8601 format. |

### SubscriptionSummary

- Kind: structure
- Summary information for a flat-rate pricing subscription, as returned by list operations.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `arn` | string | yes | length 1..2048 | The Amazon Resource Name (ARN) that uniquely identifies this subscription. |
| `planFamily` | string | yes |  | The pricing plan family for the subscription, such as `CloudFront`. |
| `planTier` | string | yes |  | The current tier level of the pricing plan. |
| `usageLevel` | string | no |  | The usage level within the plan tier. |
| `scheduledChange` | [ScheduledChange](shapes-1.md#scheduledchange) | no |  | A pending change that will take effect at the end of the current billing period, if any. |
| `status` | [Status](shapes-1.md#status) | yes |  | The current status of the subscription. |
| `statusReason` | string | no |  | A human-readable explanation of the current status, present when additional context is available. |
| `resourceArns` | list<string> | yes | length 1..10 | The ARNs of the resources covered by this subscription. |
| `createdAt` | timestamp | yes |  | The date and time when the subscription was created, in ISO 8601 format. |
| `updatedAt` | timestamp | yes |  | The date and time when the subscription was last modified, in ISO 8601 format. |
| `eTag` | string | yes |  | The entity tag for concurrency control. Pass this value in the `If-Match` header when making changes to this subscription. |

### ThrottlingException

- Kind: structure (error, client, HTTP 429)
- The request rate exceeds the allowed limit. Wait briefly and retry the request.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `message` | string | no |  |  |

### ValidationException

- Kind: structure (error, client, HTTP 400)
- The request failed a business rule validation. For example, the specified resource might already be associated with another subscription, or the subscription might not be in the required state for this operation.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `message` | string | yes |  |  |
| `resourceId` | string | no |  | The identifier of the resource that failed validation. |

## Notes

- Source: https://github.com/aws/api-models-aws/blob/5f67801665323ce243c208079783ed895324e99a/models/pricing-plan-manager/service/2025-08-05/pricing-plan-manager-2025-08-05.json (api-models-aws commit `5f67801665323ce243c208079783ed895324e99a`, 2026-11-30).

## Related

- [README](README.md)
