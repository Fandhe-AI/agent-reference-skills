---
source: https://github.com/aws/api-models-aws/blob/5f67801665323ce243c208079783ed895324e99a/models/pricing-plan-manager/service/2025-08-05/pricing-plan-manager-2025-08-05.json
---

# PricingPlanManager operations (pricing-plan-manager)

## Signature / Usage

Operations of `pricing-plan-manager` (sdkId `Pricing Plan Manager`, protocol `restJson1`), from the Smithy model. Nested types link to `shapes-N.md`.

## Options / Props

### `ApprovePaidSubscription`

- Approves a subscription that is in `PENDING_APPROVAL` status, activating it and starting billing.<br>Note:<br>This operation requires the current `ETag` value for concurrency control. Retrieve it from a previous `GetSubscription` or `ListSubscriptions` response.
- HTTP: `POST /v1/ApprovePaidSubscription`
- CLI: `aws pricing-plan-manager approve-paid-subscription`
- boto3: `approve_paid_subscription` (client `pricing-plan-manager`)
- IAM actions: `pricingplanmanager:ApprovePaidSubscription`

Request (`ApprovePaidSubscriptionInput`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `arn` | string | body | yes | length 1..2048 | The ARN of the subscription to approve. |
| `ifMatch` | string | header `If-Match` | yes |  | The `ETag` value from a previous `GetSubscription` or `ListSubscriptions` response. This ensures you are approving the expected version of the subscription. |
| `clientToken` | string | body | no | length 1..64 | A unique, case-sensitive identifier that you provide to ensure the request is handled only once. |

Response (`ApprovePaidSubscriptionOutput`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `subscription` | [Subscription](shapes-1.md#subscription) | payload |  | The details of the approved subscription. |
| `eTag` | string | header `ETag` |  | The updated entity tag for concurrency control. |

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`ConflictException`](shapes-1.md#conflictexception), [`InternalServerException`](shapes-1.md#internalserverexception), [`ResourceNotFoundException`](shapes-1.md#resourcenotfoundexception), [`ThrottlingException`](shapes-1.md#throttlingexception), [`ValidationException`](shapes-1.md#validationexception)

Example from the model (`smithy.api#examples` of `ApprovePaidSubscription`, lines 337-358 of the model file, verbatim): Approve a pending paid subscription

```json
          {
            "title": "Approve a pending paid subscription",
            "input": {
              "arn": "arn:aws:pricingplanmanager::123456789012:subscription/sub-1234567890",
              "ifMatch": "1"
            },
            "output": {
              "subscription": {
                "arn": "arn:aws:pricingplanmanager::123456789012:subscription/sub-1234567890",
                "planFamily": "CloudFront",
                "planTier": "PRO",
                "status": "SYNC_IN_PROGRESS",
                "resourceArns": [
                  "arn:aws:cloudfront::123456789012:distribution/EDFDVBD6EXAMPLE",
                  "arn:aws:wafv2:us-east-1:123456789012:global/webacl/ExampleWebACL/a1b2c3d4"
                ],
                "createdAt": "2025-01-15T10:30:00Z",
                "updatedAt": "2025-01-15T10:35:00Z"
              },
              "eTag": "2"
            }
          }
```

### `AssociateResourcesToSubscription`

- Adds one or more resources to an existing subscription. The subscription must be in an active state that is not pending other changes.<br>Note:<br>For subscriptions in the CloudFront plan family, the associated resources must include exactly one Amazon CloudFront distribution and one WAF web ACL. You can also include other supported resources, such as Amazon Route 53 hosted zones, and CloudFront KeyValueStores.
- HTTP: `POST /v1/AssociateResourcesToSubscription`
- CLI: `aws pricing-plan-manager associate-resources-to-subscription`
- boto3: `associate_resources_to_subscription` (client `pricing-plan-manager`)
- IAM actions: `pricingplanmanager:AssociateResourcesToSubscription`

Request (`AssociateResourcesToSubscriptionInput`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `arn` | string | body | yes | length 1..2048 | The ARN of the subscription to add resources to. |
| `resourceArns` | list<string> | body | yes | length 1..10 | The ARNs of the resources to add to the subscription. |
| `ifMatch` | string | header `If-Match` | yes |  | The `ETag` value from a previous `GetSubscription` or `ListSubscriptions` response. |
| `clientToken` | string | body | no | length 1..64 | A unique, case-sensitive identifier that you provide to ensure the request is handled only once. |

Response (`AssociateResourcesToSubscriptionOutput`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `subscription` | [Subscription](shapes-1.md#subscription) | payload |  | The details of the subscription with the newly added resources. |
| `eTag` | string | header `ETag` |  | The updated entity tag for concurrency control. |

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`ConflictException`](shapes-1.md#conflictexception), [`InternalServerException`](shapes-1.md#internalserverexception), [`ResourceNotFoundException`](shapes-1.md#resourcenotfoundexception), [`ThrottlingException`](shapes-1.md#throttlingexception), [`ValidationException`](shapes-1.md#validationexception)

Example from the model (`smithy.api#examples` of `AssociateResourcesToSubscription`, lines 451-476 of the model file, verbatim): Associate additional resources to a subscription

```json
          {
            "title": "Associate additional resources to a subscription",
            "input": {
              "arn": "arn:aws:pricingplanmanager::123456789012:subscription/sub-1234567890",
              "resourceArns": [
                "arn:aws:route53:::hostedzone/Z0123456789EXAMPLE"
              ],
              "ifMatch": "1"
            },
            "output": {
              "subscription": {
                "arn": "arn:aws:pricingplanmanager::123456789012:subscription/sub-1234567890",
                "planFamily": "CloudFront",
                "planTier": "PRO",
                "status": "SYNC_IN_PROGRESS",
                "resourceArns": [
                  "arn:aws:cloudfront::123456789012:distribution/EDFDVBD6EXAMPLE",
                  "arn:aws:wafv2:us-east-1:123456789012:global/webacl/ExampleWebACL/a1b2c3d4",
                  "arn:aws:route53:::hostedzone/Z0123456789EXAMPLE"
                ],
                "createdAt": "2025-01-15T10:30:00Z",
                "updatedAt": "2025-01-18T11:00:00Z"
              },
              "eTag": "2"
            }
          }
```

### `CancelSubscription`

- Cancels a flat-rate pricing subscription.<br>Note:<br>For active subscriptions, the cancellation is scheduled to take effect at the end of the current billing period. The subscription remains active until that date. To revert a pending cancellation, use `CancelSubscriptionChange`.<br>For subscriptions in `PENDING_APPROVAL` status, the subscription is deleted immediately without scheduling.
- HTTP: `POST /v1/CancelSubscription`
- CLI: `aws pricing-plan-manager cancel-subscription`
- boto3: `cancel_subscription` (client `pricing-plan-manager`)
- IAM actions: `pricingplanmanager:CancelSubscription`

Request (`CancelSubscriptionInput`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `arn` | string | body | yes | length 1..2048 | The ARN of the subscription to cancel. |
| `ifMatch` | string | header `If-Match` | yes |  | The `ETag` value from a previous `GetSubscription` or `ListSubscriptions` response. |
| `clientToken` | string | body | no | length 1..64 | A unique, case-sensitive identifier that you provide to ensure the request is handled only once. |

Response (`CancelSubscriptionOutput`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `subscription` | [Subscription](shapes-1.md#subscription) | payload |  | The details of the subscription with the pending cancellation. For active subscriptions, a `scheduledChange` of type `CANCELLATION` is included. |
| `eTag` | string | header `ETag` |  | The updated entity tag for concurrency control. |

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`ConflictException`](shapes-1.md#conflictexception), [`InternalServerException`](shapes-1.md#internalserverexception), [`ResourceNotFoundException`](shapes-1.md#resourcenotfoundexception), [`ThrottlingException`](shapes-1.md#throttlingexception), [`ValidationException`](shapes-1.md#validationexception)

Example from the model (`smithy.api#examples` of `CancelSubscription`, lines 576-601 of the model file, verbatim): Cancel a subscription

```json
          {
            "title": "Cancel a subscription",
            "input": {
              "arn": "arn:aws:pricingplanmanager::123456789012:subscription/sub-1234567890",
              "ifMatch": "2"
            },
            "output": {
              "subscription": {
                "arn": "arn:aws:pricingplanmanager::123456789012:subscription/sub-1234567890",
                "planFamily": "CloudFront",
                "planTier": "BUSINESS",
                "status": "ACTIVE",
                "scheduledChange": {
                  "changeType": "CANCELLATION",
                  "effectiveDate": "2025-02-01T00:00:00Z"
                },
                "resourceArns": [
                  "arn:aws:cloudfront::123456789012:distribution/EDFDVBD6EXAMPLE",
                  "arn:aws:wafv2:us-east-1:123456789012:global/webacl/ExampleWebACL/a1b2c3d4"
                ],
                "createdAt": "2025-01-15T10:30:00Z",
                "updatedAt": "2025-01-16T12:00:00Z"
              },
              "eTag": "3"
            }
          }
```

### `CancelSubscriptionChange`

- Cancels a pending scheduled change on a subscription, such as a pending downgrade or cancellation. The subscription returns to its state before the change was scheduled.<br>Note:<br>You cannot cancel a scheduled change close to its effective date. If the change is within the processing window, this operation returns an error.
- HTTP: `POST /v1/CancelSubscriptionChange`
- CLI: `aws pricing-plan-manager cancel-subscription-change`
- boto3: `cancel_subscription_change` (client `pricing-plan-manager`)
- IAM actions: `pricingplanmanager:CancelSubscriptionChange`

Request (`CancelSubscriptionChangeInput`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `arn` | string | body | yes | length 1..2048 | The ARN of the subscription whose pending change you want to cancel. |
| `ifMatch` | string | header `If-Match` | yes |  | The `ETag` value from a previous `GetSubscription` or `ListSubscriptions` response. |
| `clientToken` | string | body | no | length 1..64 | A unique, case-sensitive identifier that you provide to ensure the request is handled only once. |

Response (`CancelSubscriptionChangeOutput`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `subscription` | [Subscription](shapes-1.md#subscription) | payload |  | The details of the subscription with the pending change removed. |
| `eTag` | string | header `ETag` |  | The updated entity tag for concurrency control. |

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`ConflictException`](shapes-1.md#conflictexception), [`InternalServerException`](shapes-1.md#internalserverexception), [`ResourceNotFoundException`](shapes-1.md#resourcenotfoundexception), [`ThrottlingException`](shapes-1.md#throttlingexception), [`ValidationException`](shapes-1.md#validationexception)

Example from the model (`smithy.api#examples` of `CancelSubscriptionChange`, lines 640-661 of the model file, verbatim): Cancel a pending subscription change

```json
          {
            "title": "Cancel a pending subscription change",
            "input": {
              "arn": "arn:aws:pricingplanmanager::123456789012:subscription/sub-1234567890",
              "ifMatch": "3"
            },
            "output": {
              "subscription": {
                "arn": "arn:aws:pricingplanmanager::123456789012:subscription/sub-1234567890",
                "planFamily": "CloudFront",
                "planTier": "BUSINESS",
                "status": "ACTIVE",
                "resourceArns": [
                  "arn:aws:cloudfront::123456789012:distribution/EDFDVBD6EXAMPLE",
                  "arn:aws:wafv2:us-east-1:123456789012:global/webacl/ExampleWebACL/a1b2c3d4"
                ],
                "createdAt": "2025-01-15T10:30:00Z",
                "updatedAt": "2025-01-17T09:00:00Z"
              },
              "eTag": "4"
            }
          }
```

### `CreateSubscription`

- Creates a flat-rate pricing subscription for the specified resources.<br>Note:<br>When `approvalMode` is set to `MANUAL`, paid-tier subscriptions are created in `PENDING_APPROVAL` status and require a separate `ApprovePaidSubscription` call before billing starts. Free-tier subscriptions are always activated immediately regardless of approval mode.<br>When `approvalMode` is set to `IMMEDIATE`, the subscription is activated immediately.
- HTTP: `POST /v1/CreateSubscription`
- CLI: `aws pricing-plan-manager create-subscription`
- boto3: `create_subscription` (client `pricing-plan-manager`)
- IAM actions: `pricingplanmanager:ApprovePaidSubscription`, `pricingplanmanager:CreateSubscription`

Request (`CreateSubscriptionInput`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `planFamily` | string | body | yes |  | The pricing plan family to subscribe to, such as `CloudFront`. |
| `planTier` | string | body | yes |  | The tier level for the subscription, such as `FREE`, `PRO`, `BUSINESS`, or `PREMIUM`. |
| `usageLevel` | string | body | no |  | The usage level within the plan tier. Specify `DEFAULT` for the base configuration, or a higher level if your plan tier supports it. |
| `resourceArns` | list<string> | body | yes | length 1..10 | The ARNs of the resources to include in the subscription. Specify one or more supported resources.<br>Note:<br>For subscriptions in the CloudFront plan family, the resources must include exactly one Amazon CloudFront distribution and exactly one WAF web ACL. You can also include other supported resources, such as Amazon Route 53 hosted zones and CloudFront KeyValueStores. |
| `approvalMode` | [ApprovalMode](shapes-1.md#approvalmode) | body | no |  | Determines whether the subscription requires explicit approval before billing starts. Set to `MANUAL` to require a separate `ApprovePaidSubscription` call, or `IMMEDIATE` to activate the subscription right away. For paid tier plans, this defaults to `MANUAL` if not specified. For the `FREE` plan tier, only `IMMEDIATE` is supported, and it is the default. |
| `clientToken` | string | body | no | length 1..64 | A unique, case-sensitive identifier that you provide to ensure that the request is handled only once. If you send the same request with the same client token, the API returns the original response without creating a duplicate subscription. |

Response (`CreateSubscriptionOutput`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `subscription` | [Subscription](shapes-1.md#subscription) | payload |  | The details of the newly created subscription. |
| `eTag` | string | header `ETag` |  | The entity tag for concurrency control. Use this value in the `If-Match` header for subsequent operations on this subscription. |

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`ConflictException`](shapes-1.md#conflictexception), [`InternalServerException`](shapes-1.md#internalserverexception), [`ResourceNotFoundException`](shapes-1.md#resourcenotfoundexception), [`ServiceQuotaExceededException`](shapes-1.md#servicequotaexceededexception), [`ThrottlingException`](shapes-1.md#throttlingexception), [`ValidationException`](shapes-1.md#validationexception)

Example from the model (`smithy.api#examples` of `CreateSubscription`, lines 834-860 of the model file, verbatim): Create a flat-rate pricing subscription (deferred approval)

```json
          {
            "title": "Create a flat-rate pricing subscription (deferred approval)",
            "input": {
              "planFamily": "CloudFront",
              "planTier": "PRO",
              "resourceArns": [
                "arn:aws:cloudfront::123456789012:distribution/EDFDVBD6EXAMPLE",
                "arn:aws:wafv2:us-east-1:123456789012:global/webacl/ExampleWebACL/a1b2c3d4"
              ],
              "approvalMode": "MANUAL"
            },
            "output": {
              "subscription": {
                "arn": "arn:aws:pricingplanmanager::123456789012:subscription/sub-1234567890",
                "planFamily": "CloudFront",
                "planTier": "PRO",
                "status": "PENDING_APPROVAL",
                "resourceArns": [
                  "arn:aws:cloudfront::123456789012:distribution/EDFDVBD6EXAMPLE",
                  "arn:aws:wafv2:us-east-1:123456789012:global/webacl/ExampleWebACL/a1b2c3d4"
                ],
                "createdAt": "2025-01-15T10:30:00Z",
                "updatedAt": "2025-01-15T10:30:00Z"
              },
              "eTag": "1"
            }
          },
```

Example from the model (`smithy.api#examples` of `CreateSubscription`, lines 861-887 of the model file, verbatim): Create a subscription with approval mode

```json
          {
            "title": "Create a subscription with approval mode",
            "input": {
              "planFamily": "CloudFront",
              "planTier": "PRO",
              "resourceArns": [
                "arn:aws:cloudfront::123456789012:distribution/EDFDVBD6EXAMPLE",
                "arn:aws:wafv2:us-east-1:123456789012:global/webacl/ExampleWebACL/a1b2c3d4"
              ],
              "approvalMode": "IMMEDIATE"
            },
            "output": {
              "subscription": {
                "arn": "arn:aws:pricingplanmanager::123456789012:subscription/sub-1234567890",
                "planFamily": "CloudFront",
                "planTier": "PRO",
                "status": "SYNC_IN_PROGRESS",
                "resourceArns": [
                  "arn:aws:cloudfront::123456789012:distribution/EDFDVBD6EXAMPLE",
                  "arn:aws:wafv2:us-east-1:123456789012:global/webacl/ExampleWebACL/a1b2c3d4"
                ],
                "createdAt": "2025-01-15T10:30:00Z",
                "updatedAt": "2025-01-15T10:30:00Z"
              },
              "eTag": "1"
            }
          }
```

### `DisassociateResourcesFromSubscription`

- Removes one or more resources from an existing subscription.<br>Note:<br>For subscriptions in the CloudFront plan family, the associated resources must always include exactly one Amazon CloudFront distribution and exactly one WAF web ACL. You cannot remove these required resources.
- HTTP: `POST /v1/DisassociateResourcesFromSubscription`
- CLI: `aws pricing-plan-manager disassociate-resources-from-subscription`
- boto3: `disassociate_resources_from_subscription` (client `pricing-plan-manager`)
- IAM actions: `pricingplanmanager:DisassociateResourcesFromSubscription`

Request (`DisassociateResourcesFromSubscriptionInput`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `arn` | string | body | yes | length 1..2048 | The ARN of the subscription to remove resources from. |
| `resourceArns` | list<string> | body | yes | length 1..10 | The ARNs of the resources to remove from the subscription. For subscriptions in the CloudFront plan family, you cannot remove the required CloudFront distribution or WAF web ACL. |
| `ifMatch` | string | header `If-Match` | yes |  | The `ETag` value from a previous `GetSubscription` or `ListSubscriptions` response. |
| `clientToken` | string | body | no | length 1..64 | A unique, case-sensitive identifier that you provide to ensure the request is handled only once. |

Response (`DisassociateResourcesFromSubscriptionOutput`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `subscription` | [Subscription](shapes-1.md#subscription) | payload |  | The details of the subscription with the specified resources removed. |
| `eTag` | string | header `ETag` |  | The updated entity tag for concurrency control. |

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`ConflictException`](shapes-1.md#conflictexception), [`InternalServerException`](shapes-1.md#internalserverexception), [`ResourceNotFoundException`](shapes-1.md#resourcenotfoundexception), [`ThrottlingException`](shapes-1.md#throttlingexception), [`ValidationException`](shapes-1.md#validationexception)

Example from the model (`smithy.api#examples` of `DisassociateResourcesFromSubscription`, lines 998-1022 of the model file, verbatim): Remove a resource from a subscription

```json
          {
            "title": "Remove a resource from a subscription",
            "input": {
              "arn": "arn:aws:pricingplanmanager::123456789012:subscription/sub-1234567890",
              "resourceArns": [
                "arn:aws:route53:::hostedzone/Z0123456789EXAMPLE"
              ],
              "ifMatch": "2"
            },
            "output": {
              "subscription": {
                "arn": "arn:aws:pricingplanmanager::123456789012:subscription/sub-1234567890",
                "planFamily": "CloudFront",
                "planTier": "PRO",
                "status": "SYNC_IN_PROGRESS",
                "resourceArns": [
                  "arn:aws:cloudfront::123456789012:distribution/EDFDVBD6EXAMPLE",
                  "arn:aws:wafv2:us-east-1:123456789012:global/webacl/ExampleWebACL/a1b2c3d4"
                ],
                "createdAt": "2025-01-15T10:30:00Z",
                "updatedAt": "2025-01-18T15:00:00Z"
              },
              "eTag": "3"
            }
          }
```

### `GetSubscription`

- Returns the details of a flat-rate pricing subscription, including its current status, associated resources, and any pending scheduled changes.
- HTTP: `POST /v1/GetSubscription`
- CLI: `aws pricing-plan-manager get-subscription`
- boto3: `get_subscription` (client `pricing-plan-manager`)
- IAM actions: `pricingplanmanager:GetSubscription`
- Read-only

Request (`GetSubscriptionInput`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `arn` | string | body | yes | length 1..2048 | The ARN of the subscription to retrieve. |

Response (`GetSubscriptionOutput`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `subscription` | [Subscription](shapes-1.md#subscription) | payload |  | The details of the requested subscription. |
| `eTag` | string | header `ETag` |  | The entity tag for concurrency control. Use this value in the `If-Match` header for subsequent operations on this subscription. |

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`InternalServerException`](shapes-1.md#internalserverexception), [`ResourceNotFoundException`](shapes-1.md#resourcenotfoundexception), [`ThrottlingException`](shapes-1.md#throttlingexception), [`ValidationException`](shapes-1.md#validationexception)

Example from the model (`smithy.api#examples` of `GetSubscription`, lines 1119-1139 of the model file, verbatim): Get subscription details

```json
          {
            "title": "Get subscription details",
            "input": {
              "arn": "arn:aws:pricingplanmanager::123456789012:subscription/sub-1234567890"
            },
            "output": {
              "subscription": {
                "arn": "arn:aws:pricingplanmanager::123456789012:subscription/sub-1234567890",
                "planFamily": "CloudFront",
                "planTier": "PRO",
                "status": "ACTIVE",
                "resourceArns": [
                  "arn:aws:cloudfront::123456789012:distribution/EDFDVBD6EXAMPLE",
                  "arn:aws:wafv2:us-east-1:123456789012:global/webacl/ExampleWebACL/a1b2c3d4"
                ],
                "createdAt": "2025-01-15T10:30:00Z",
                "updatedAt": "2025-01-15T10:30:00Z"
              },
              "eTag": "1"
            }
          }
```

### `ListSubscriptions`

- Returns a summary of all flat-rate pricing subscriptions in the calling account.
- HTTP: `POST /v1/ListSubscriptions`
- CLI: `aws pricing-plan-manager list-subscriptions`
- boto3: `list_subscriptions` (client `pricing-plan-manager`)
- IAM actions: `pricingplanmanager:ListSubscriptions`
- Paginated: inputToken `nextToken`, outputToken `nextToken`, items `subscriptionSummaries`
- Read-only

Request (`ListSubscriptionsInput`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `nextToken` | string | body | no |  | A token from a previous `ListSubscriptions` response. If the response included a `nextToken`, there are more results available. Pass this value to retrieve the next page of results. |

Response (`ListSubscriptionsOutput`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `subscriptionSummaries` | list<[SubscriptionSummary](shapes-1.md#subscriptionsummary)> | body |  | The list of subscription summaries for the calling account. |
| `nextToken` | string | body |  | A token that indicates there are more results available. Pass this value in a subsequent `ListSubscriptions` request to retrieve the next page of results. |

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`InternalServerException`](shapes-1.md#internalserverexception), [`ResourceNotFoundException`](shapes-1.md#resourcenotfoundexception), [`ThrottlingException`](shapes-1.md#throttlingexception), [`ValidationException`](shapes-1.md#validationexception)

Example from the model (`smithy.api#examples` of `ListSubscriptions`, lines 1258-1278 of the model file, verbatim): List all subscriptions

```json
          {
            "title": "List all subscriptions",
            "input": {},
            "output": {
              "subscriptionSummaries": [
                {
                  "arn": "arn:aws:pricingplanmanager::123456789012:subscription/sub-1234567890",
                  "planFamily": "CloudFront",
                  "planTier": "PRO",
                  "status": "ACTIVE",
                  "resourceArns": [
                    "arn:aws:cloudfront::123456789012:distribution/EDFDVBD6EXAMPLE",
                    "arn:aws:wafv2:us-east-1:123456789012:global/webacl/ExampleWebACL/a1b2c3d4"
                  ],
                  "createdAt": "2025-01-15T10:30:00Z",
                  "updatedAt": "2025-01-15T10:30:00Z",
                  "eTag": "1"
                }
              ]
            }
          }
```

### `UpdateSubscription`

- Changes the plan tier of an existing subscription.<br>Note:<br>Upgrades take effect immediately. Downgrades are scheduled and the current tier remains unchanged until the end of the billing cycle (calendar month). You cannot update a subscription while a scheduled change is pending. To make a new change, first cancel the pending change using `CancelSubscriptionChange`.<br>This operation replaces the plan tier value. If you omit the optional `usageLevel` field, it is reset to the default.
- HTTP: `POST /v1/UpdateSubscription`
- CLI: `aws pricing-plan-manager update-subscription`
- boto3: `update_subscription` (client `pricing-plan-manager`)
- IAM actions: `pricingplanmanager:UpdateSubscription`

Request (`UpdateSubscriptionInput`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `arn` | string | body | yes | length 1..2048 | The ARN of the subscription to update. |
| `planTier` | string | body | yes |  | The new tier level for the subscription. |
| `usageLevel` | string | body | no |  | The usage level within the plan tier. Specify `DEFAULT` for the base configuration. If omitted, the usage level is reset to the default. |
| `ifMatch` | string | header `If-Match` | yes |  | The `ETag` value from a previous `GetSubscription` or `ListSubscriptions` response. This ensures you are updating the expected version of the subscription. |
| `clientToken` | string | body | no | length 1..64 | A unique, case-sensitive identifier that you provide to ensure the request is handled only once. |

Response (`UpdateSubscriptionOutput`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `subscription` | [Subscription](shapes-1.md#subscription) | payload |  | The details of the updated subscription. For downgrades, the current tier remains unchanged and a `scheduledChange` indicates the pending change. |
| `eTag` | string | header `ETag` |  | The updated entity tag for concurrency control. |

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`ConflictException`](shapes-1.md#conflictexception), [`InternalServerException`](shapes-1.md#internalserverexception), [`ResourceNotFoundException`](shapes-1.md#resourcenotfoundexception), [`ServiceQuotaExceededException`](shapes-1.md#servicequotaexceededexception), [`ThrottlingException`](shapes-1.md#throttlingexception), [`ValidationException`](shapes-1.md#validationexception)

Example from the model (`smithy.api#examples` of `UpdateSubscription`, lines 1705-1727 of the model file, verbatim): Update a subscription plan tier

```json
          {
            "title": "Update a subscription plan tier",
            "input": {
              "arn": "arn:aws:pricingplanmanager::123456789012:subscription/sub-1234567890",
              "planTier": "BUSINESS",
              "ifMatch": "1"
            },
            "output": {
              "subscription": {
                "arn": "arn:aws:pricingplanmanager::123456789012:subscription/sub-1234567890",
                "planFamily": "CloudFront",
                "planTier": "BUSINESS",
                "status": "SYNC_IN_PROGRESS",
                "resourceArns": [
                  "arn:aws:cloudfront::123456789012:distribution/EDFDVBD6EXAMPLE",
                  "arn:aws:wafv2:us-east-1:123456789012:global/webacl/ExampleWebACL/a1b2c3d4"
                ],
                "createdAt": "2025-01-15T10:30:00Z",
                "updatedAt": "2025-01-16T08:00:00Z"
              },
              "eTag": "2"
            }
          }
```

## Notes

- Source: https://github.com/aws/api-models-aws/blob/5f67801665323ce243c208079783ed895324e99a/models/pricing-plan-manager/service/2025-08-05/pricing-plan-manager-2025-08-05.json (api-models-aws commit `5f67801665323ce243c208079783ed895324e99a`, 2026-11-30). Generated from the Smithy JSON AST; descriptions are the model's `smithy.api#documentation` converted from HTML (paragraphs and list items joined with `<br>`).
- Source: https://docs.aws.amazon.com/service-authorization/latest/reference/list_pricing-plan-manager.html (Service Authorization Reference, retrieved 2026-12-01 as the Markdown twin https://docs.aws.amazon.com/service-authorization/latest/reference/full.md; CC BY-SA 4.0). IAM actions are the "IAM action" entries of the operation in the section "API operations defined by ..."; "not listed" means the documentation does not map the operation.
- Source: https://github.com/boto/botocore/blob/ba3471b9469e977642d72aea8df476b4dd26b2d1/botocore/data/pricing-plan-manager/2025-08-05/service-2.json (botocore 1.44.15: tag object `5fcd9d76a0711fdd02f93b0a402971921fdc2d9d`, commit `ba3471b9469e977642d72aea8df476b4dd26b2d1`; Apache-2.0). boto3 method names are botocore's `xform_name(operation, "_")` for operations present in that file.
- Not published: none for this service. The Service Authorization Reference JSON is used only for a local cross-check (it states no license); it maps no operation that the documentation leaves unmapped.
- Corrected from the official docs: the model documentation of `CreateSubscription` says "When approvalMode is set to IMMEDIATE or is not specified, the subscription is activated immediately."; the `approvalMode` member of the same operation says "For paid tier plans, this defaults to `MANUAL` if not specified." and a paid subscription created with `MANUAL` stays in `PENDING_APPROVAL` until `ApprovePaidSubscription` is called, so an unspecified approval mode does not activate a paid subscription immediately; the AWS Flat-Rate Plans User Guide page Plan Management (https://docs.aws.amazon.com/PricingPlanManager/latest/UserGuide/plan-management.html, retrieved 2026-12-18) also states "Paid plans use a two-phase activation: you first create the plan, then approve it to begin billing." The API Reference page of `CreateSubscription` (https://docs.aws.amazon.com/pricingplanmanager/latest/APIReference/API_CreateSubscription.html, retrieved 2026-12-18) repeats both model texts. Only the words "or is not specified" are removed. The AWS Flat-Rate Plans User Guide (Getting started with the PricingPlanManager API, `--approval-mode` of `create-subscription`) (https://docs.aws.amazon.com/PricingPlanManager/latest/UserGuide/getting-started-pricingplanmanager-api.html, retrieved 2026-12-18) states "Controls whether paid subscriptions require separate approval. Valid values: `IMMEDIATE`, `MANUAL`. Default: `MANUAL`.". The page shows the corrected text "Creates a flat-rate pricing subscription for the specified resources.<br>Note:<br>When `approvalMode` is set to `MANUAL`, paid-tier subscriptions are created in `PENDING_APPROVAL` status and require a separate `ApprovePaidSubscription` call before billing starts. Free-tier subscriptions are always activated immediately regardless of approval mode.<br>When `approvalMode` is set to `IMMEDIATE`, the subscription is activated immediately." instead of the model text.
- Source: https://docs.aws.amazon.com/cli/latest/reference/pricing-plan-manager/index.html (AWS CLI v2 command reference 2.42.7, retrieved 2026-12-01). CLI commands are shown only when the reference lists them.

## Related

- [README](README.md)
