---
source: https://github.com/aws/api-models-aws/blob/5f67801665323ce243c208079783ed895324e99a/models/billingconductor/service/2021-07-30/billingconductor-2021-07-30.json
---

# AWSBillingConductor operations (billingconductor)

## Signature / Usage

Operations of `billingconductor` (sdkId `billingconductor`, protocol `restJson1`), from the Smithy model. Nested types link to `shapes-N.md`.

Generated example (not in the official docs): the request line of `AssociateAccounts`, built from the `smithy.api#http` trait; no values or body.

```http
POST /associate-accounts HTTP/1.1
```

## Options / Props

### `AssociateAccounts`

- Connects an array of account IDs in a consolidated billing family to a predefined billing group. The account IDs must be a part of the consolidated billing family during the current month, and not already associated with another billing group. The maximum number of accounts that can be associated in one call is 30.
- HTTP: `POST /associate-accounts` (success 200)
- CLI: `aws billingconductor associate-accounts`
- boto3: `associate_accounts` (client `billingconductor`)
- IAM actions: `billingconductor:AssociateAccounts`
- Idempotent

Request (`AssociateAccountsInput`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `Arn` | string | body | yes | pattern `^(arn:aws(-cn)?:billingconductor::[0-9]{12}:billinggroup/)?[a-zA-Z0-9]{10,12}$` | The Amazon Resource Name (ARN) of the billing group that associates the array of account IDs. |
| `AccountIds` | list<string> | body | yes | length 0..30 | The associating array of account IDs. |

Response (`AssociateAccountsOutput`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `Arn` | string | body | pattern `^(arn:aws(-cn)?:billingconductor::[0-9]{12}:billinggroup/)?[a-zA-Z0-9]{10,12}$` | The Amazon Resource Name (ARN) of the billing group that associates the array of account IDs. |

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`ConflictException`](shapes-1.md#conflictexception), [`InternalServerException`](shapes-1.md#internalserverexception), [`ResourceNotFoundException`](shapes-1.md#resourcenotfoundexception), [`ServiceLimitExceededException`](shapes-1.md#servicelimitexceededexception), [`ThrottlingException`](shapes-1.md#throttlingexception), [`ValidationException`](shapes-1.md#validationexception)

### `AssociatePricingRules`

- Connects an array of `PricingRuleArns` to a defined `PricingPlan`. The maximum number `PricingRuleArn` that can be associated in one call is 30.
- HTTP: `PUT /associate-pricing-rules` (success 200)
- CLI: `aws billingconductor associate-pricing-rules`
- boto3: `associate_pricing_rules` (client `billingconductor`)
- IAM actions: `billingconductor:AssociatePricingRules`
- Idempotent

Request (`AssociatePricingRulesInput`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `Arn` | string | body | yes | pattern `^(arn:aws(-cn)?:billingconductor::(aws\|[0-9]{12}):pricingplan/)?(BasicPricingPlan\|Passthrough\|[a-zA-Z0-9]{10})$` | The `PricingPlanArn` that the `PricingRuleArns` are associated with. |
| `PricingRuleArns` | list<string> | body | yes | length 1..30 | The `PricingRuleArns` that are associated with the Pricing Plan. |

Response (`AssociatePricingRulesOutput`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `Arn` | string | body | pattern `^(arn:aws(-cn)?:billingconductor::(aws\|[0-9]{12}):pricingplan/)?(BasicPricingPlan\|Passthrough\|[a-zA-Z0-9]{10})$` | The `PricingPlanArn` that the `PricingRuleArns` are associated with. |

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`ConflictException`](shapes-1.md#conflictexception), [`InternalServerException`](shapes-1.md#internalserverexception), [`ResourceNotFoundException`](shapes-1.md#resourcenotfoundexception), [`ServiceLimitExceededException`](shapes-1.md#servicelimitexceededexception), [`ThrottlingException`](shapes-1.md#throttlingexception), [`ValidationException`](shapes-1.md#validationexception)

### `BatchAssociateResourcesToCustomLineItem`

- Associates a batch of resources to a percentage custom line item.
- HTTP: `PUT /batch-associate-resources-to-custom-line-item` (success 200)
- CLI: `aws billingconductor batch-associate-resources-to-custom-line-item`
- boto3: `batch_associate_resources_to_custom_line_item` (client `billingconductor`)
- IAM actions: `billingconductor:BatchAssociateResourcesToCustomLineItem`
- Idempotent

Request (`BatchAssociateResourcesToCustomLineItemInput`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `TargetArn` | string | body | yes | pattern `^(arn:aws(-cn)?:billingconductor::[0-9]{12}:customlineitem/)?[a-zA-Z0-9]{10}$` | A percentage custom line item ARN to associate the resources to. |
| `ResourceArns` | list<string> | body | yes | length 1..30 | A list containing the ARNs of the resources to be associated. |
| `BillingPeriodRange` | [CustomLineItemBillingPeriodRange](shapes-1.md#customlineitembillingperiodrange) | body | no |  |  |

Response (`BatchAssociateResourcesToCustomLineItemOutput`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `SuccessfullyAssociatedResources` | list<[AssociateResourceResponseElement](shapes-1.md#associateresourceresponseelement)> | body |  | A list of `AssociateResourceResponseElement` for each resource that's been associated to a percentage custom line item successfully. |
| `FailedAssociatedResources` | list<[AssociateResourceResponseElement](shapes-1.md#associateresourceresponseelement)> | body |  | A list of `AssociateResourceResponseElement` for each resource that failed association to a percentage custom line item. |

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`ConflictException`](shapes-1.md#conflictexception), [`InternalServerException`](shapes-1.md#internalserverexception), [`ResourceNotFoundException`](shapes-1.md#resourcenotfoundexception), [`ServiceLimitExceededException`](shapes-1.md#servicelimitexceededexception), [`ThrottlingException`](shapes-1.md#throttlingexception), [`ValidationException`](shapes-1.md#validationexception)

### `BatchDisassociateResourcesFromCustomLineItem`

- Disassociates a batch of resources from a percentage custom line item.
- HTTP: `PUT /batch-disassociate-resources-from-custom-line-item` (success 200)
- CLI: `aws billingconductor batch-disassociate-resources-from-custom-line-item`
- boto3: `batch_disassociate_resources_from_custom_line_item` (client `billingconductor`)
- IAM actions: `billingconductor:BatchDisassociateResourcesFromCustomLineItem`
- Idempotent

Request (`BatchDisassociateResourcesFromCustomLineItemInput`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `TargetArn` | string | body | yes | pattern `^(arn:aws(-cn)?:billingconductor::[0-9]{12}:customlineitem/)?[a-zA-Z0-9]{10}$` | A percentage custom line item ARN to disassociate the resources from. |
| `ResourceArns` | list<string> | body | yes | length 1..30 | A list containing the ARNs of resources to be disassociated. |
| `BillingPeriodRange` | [CustomLineItemBillingPeriodRange](shapes-1.md#customlineitembillingperiodrange) | body | no |  |  |

Response (`BatchDisassociateResourcesFromCustomLineItemOutput`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `SuccessfullyDisassociatedResources` | list<[DisassociateResourceResponseElement](shapes-1.md#disassociateresourceresponseelement)> | body |  | A list of `DisassociateResourceResponseElement` for each resource that's been disassociated from a percentage custom line item successfully. |
| `FailedDisassociatedResources` | list<[DisassociateResourceResponseElement](shapes-1.md#disassociateresourceresponseelement)> | body |  | A list of `DisassociateResourceResponseElement` for each resource that failed disassociation from a percentage custom line item. |

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`ConflictException`](shapes-1.md#conflictexception), [`InternalServerException`](shapes-1.md#internalserverexception), [`ResourceNotFoundException`](shapes-1.md#resourcenotfoundexception), [`ThrottlingException`](shapes-1.md#throttlingexception), [`ValidationException`](shapes-1.md#validationexception)

### `CreateBillingGroup`

- Creates a billing group that resembles a consolidated billing family that Amazon Web Services charges, based off of the predefined pricing plan computation.
- HTTP: `POST /create-billing-group` (success 200)
- CLI: `aws billingconductor create-billing-group`
- boto3: `create_billing_group` (client `billingconductor`)
- IAM actions: `billingconductor:CreateBillingGroup`, `billingconductor:TagResource`
- Idempotent

Request (`CreateBillingGroupInput`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `ClientToken` | string | header `X-Amzn-Client-Token` | no | length 1..64; pattern `^[a-zA-Z0-9-]+$` | A unique, case-sensitive identifier that you specify to ensure idempotency of the request. Idempotency ensures that an API request completes no more than one time. With an idempotent request, if the original request completes successfully, any subsequent retries complete successfully without performing any further actions. |
| `Name` | string | body | yes | length 1..128; pattern `^[a-zA-Z0-9_\+=\.\-@]+$`; sensitive | The billing group name. The names must be unique. |
| `AccountGrouping` | [AccountGrouping](shapes-1.md#accountgrouping) | body | yes |  | The set of accounts that will be under the billing group. The set of accounts resemble the linked accounts in a consolidated billing family. |
| `ComputationPreference` | [ComputationPreference](shapes-1.md#computationpreference) | body | yes |  | The preferences and settings that will be used to compute the Amazon Web Services charges for a billing group. |
| `PrimaryAccountId` | string | body | no | pattern `^[0-9]{12}$` | The account ID that serves as the main account in a billing group. |
| `Description` | string | body | no | length 0..1024; sensitive | The description of the billing group. |
| `Tags` | map<string, string> | body | no | length 1..200 | A map that contains tag keys and tag values that are attached to a billing group. This feature isn't available during the beta. |

Response (`CreateBillingGroupOutput`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `Arn` | string | body | pattern `^(arn:aws(-cn)?:billingconductor::[0-9]{12}:billinggroup/)?[a-zA-Z0-9]{10,12}$` | The Amazon Resource Name (ARN) of the created billing group. |

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`ConflictException`](shapes-1.md#conflictexception), [`InternalServerException`](shapes-1.md#internalserverexception), [`ServiceLimitExceededException`](shapes-1.md#servicelimitexceededexception), [`ThrottlingException`](shapes-1.md#throttlingexception), [`ValidationException`](shapes-1.md#validationexception)

### `CreateCustomLineItem`

- Creates a custom line item that can be used to create a one-time fixed charge that can be applied to a single billing group for the current or previous billing period. The one-time fixed charge is either a fee or discount.
- HTTP: `POST /create-custom-line-item` (success 200)
- CLI: `aws billingconductor create-custom-line-item`
- boto3: `create_custom_line_item` (client `billingconductor`)
- IAM actions: `billingconductor:CreateCustomLineItem`, `billingconductor:TagResource`

Request (`CreateCustomLineItemInput`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `ClientToken` | string | header `X-Amzn-Client-Token` | no | length 1..64; pattern `^[a-zA-Z0-9-]+$` | A unique, case-sensitive identifier that you specify to ensure idempotency of the request. Idempotency ensures that an API request completes no more than one time. With an idempotent request, if the original request completes successfully, any subsequent retries complete successfully without performing any further actions. |
| `Name` | string | body | yes | length 1..128; pattern `^[a-zA-Z0-9_\+=\.\-@]+$`; sensitive | The name of the custom line item. |
| `Description` | string | body | yes | length 1..255; sensitive | The description of the custom line item. This is shown on the Bills page in association with the charge value. |
| `BillingGroupArn` | string | body | yes | pattern `^(arn:aws(-cn)?:billingconductor::[0-9]{12}:billinggroup/)?[a-zA-Z0-9]{10,12}$` | The Amazon Resource Name (ARN) that references the billing group where the custom line item applies to. |
| `BillingPeriodRange` | [CustomLineItemBillingPeriodRange](shapes-1.md#customlineitembillingperiodrange) | body | no |  | A time range for which the custom line item is effective. |
| `Tags` | map<string, string> | body | no | length 1..200 | A map that contains tag keys and tag values that are attached to a custom line item. |
| `ChargeDetails` | [CustomLineItemChargeDetails](shapes-1.md#customlineitemchargedetails) | body | yes |  | A `CustomLineItemChargeDetails` that describes the charge details for a custom line item. |
| `AccountId` | string | body | no | pattern `^[0-9]{12}$` | The Amazon Web Services account in which this custom line item will be applied to. |
| `ComputationRule` | [ComputationRuleEnum](shapes-1.md#computationruleenum) | body | no |  | Specifies how the custom line item charges are computed. |
| `PresentationDetails` | [PresentationObject](shapes-1.md#presentationobject) | body | no |  | Details controlling how the custom line item charges are presented in the bill. Contains specifications for which service the charges will be shown under. |

Response (`CreateCustomLineItemOutput`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `Arn` | string | body | pattern `^(arn:aws(-cn)?:billingconductor::[0-9]{12}:customlineitem/)?[a-zA-Z0-9]{10}$` | The Amazon Resource Name (ARN) of the created custom line item. |

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`ConflictException`](shapes-1.md#conflictexception), [`InternalServerException`](shapes-1.md#internalserverexception), [`ServiceLimitExceededException`](shapes-1.md#servicelimitexceededexception), [`ThrottlingException`](shapes-1.md#throttlingexception), [`ValidationException`](shapes-1.md#validationexception)

### `CreatePricingPlan`

- Creates a pricing plan that is used for computing Amazon Web Services charges for billing groups.
- HTTP: `POST /create-pricing-plan` (success 200)
- CLI: `aws billingconductor create-pricing-plan`
- boto3: `create_pricing_plan` (client `billingconductor`)
- IAM actions: `billingconductor:CreatePricingPlan`, `billingconductor:TagResource`
- Idempotent

Request (`CreatePricingPlanInput`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `ClientToken` | string | header `X-Amzn-Client-Token` | no | length 1..64; pattern `^[a-zA-Z0-9-]+$` | A unique, case-sensitive identifier that you specify to ensure idempotency of the request. Idempotency ensures that an API request completes no more than one time. With an idempotent request, if the original request completes successfully, any subsequent retries complete successfully without performing any further actions. |
| `Name` | string | body | yes | length 1..128; pattern `^[a-zA-Z0-9_\+=\.\-@]+$`; sensitive | The name of the pricing plan. The names must be unique to each pricing plan. |
| `Description` | string | body | no | length 0..1024; sensitive | The description of the pricing plan. |
| `PricingRuleArns` | list<string> | body | no | length 0..30 | A list of Amazon Resource Names (ARNs) that define the pricing plan parameters. |
| `Tags` | map<string, string> | body | no | length 1..200 | A map that contains tag keys and tag values that are attached to a pricing plan. |

Response (`CreatePricingPlanOutput`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `Arn` | string | body | pattern `^(arn:aws(-cn)?:billingconductor::(aws\|[0-9]{12}):pricingplan/)?(BasicPricingPlan\|Passthrough\|[a-zA-Z0-9]{10})$` | The Amazon Resource Name (ARN) of the created pricing plan. |

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`ConflictException`](shapes-1.md#conflictexception), [`InternalServerException`](shapes-1.md#internalserverexception), [`ResourceNotFoundException`](shapes-1.md#resourcenotfoundexception), [`ServiceLimitExceededException`](shapes-1.md#servicelimitexceededexception), [`ThrottlingException`](shapes-1.md#throttlingexception), [`ValidationException`](shapes-1.md#validationexception)

### `CreatePricingRule`

- Creates a pricing rule can be associated to a pricing plan, or a set of pricing plans.
- HTTP: `POST /create-pricing-rule` (success 200)
- CLI: `aws billingconductor create-pricing-rule`
- boto3: `create_pricing_rule` (client `billingconductor`)
- IAM actions: `billingconductor:CreatePricingRule`, `billingconductor:TagResource`
- Idempotent

Request (`CreatePricingRuleInput`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `ClientToken` | string | header `X-Amzn-Client-Token` | no | length 1..64; pattern `^[a-zA-Z0-9-]+$` | A unique, case-sensitive identifier that you specify to ensure idempotency of the request. Idempotency ensures that an API request completes no more than one time. With an idempotent request, if the original request completes successfully, any subsequent retries complete successfully without performing any further actions. |
| `Name` | string | body | yes | length 1..128; pattern `^[a-zA-Z0-9_\+=\.\-@]+$`; sensitive | The pricing rule name. The names must be unique to each pricing rule. |
| `Description` | string | body | no | length 0..1024; sensitive | The pricing rule description. |
| `Scope` | [PricingRuleScope](shapes-1.md#pricingrulescope) | body | yes |  | The scope of pricing rule that indicates if it's globally applicable, or it's service-specific. |
| `Type` | [PricingRuleType](shapes-1.md#pricingruletype) | body | yes |  | The type of pricing rule. |
| `ModifierPercentage` | double | body | no | range 0.. | A percentage modifier that's applied on the public pricing rates. Your entry will be rounded to the nearest 2 decimal places. |
| `Service` | string | body | no | length 1..128; pattern `^[a-zA-Z0-9]+$` | If the `Scope` attribute is set to `SERVICE` or `SKU`, the attribute indicates which service the `PricingRule` is applicable for. |
| `Tags` | map<string, string> | body | no | length 1..200 | A map that contains tag keys and tag values that are attached to a pricing rule. |
| `BillingEntity` | string | body | no | pattern `^[a-zA-Z0-9() ]+$` | The seller of services provided by Amazon Web Services, their affiliates, or third-party providers selling services via Amazon Web Services Marketplace. |
| `Tiering` | [CreateTieringInput](shapes-1.md#createtieringinput) | body | no |  | The set of tiering configurations for the pricing rule. |
| `UsageType` | string | body | no | length 1..256; pattern `^\S+$` | Usage type is the unit that each service uses to measure the usage of a specific type of resource.<br>If the `Scope` attribute is set to `SKU`, this attribute indicates which usage type the `PricingRule` is modifying. For example, `USW2-BoxUsage:m2.2xlarge` describes an`M2 High Memory Double Extra Large` instance in the US West (Oregon) Region. |
| `Operation` | string | body | no | length 1..256; pattern `^\S+$` | Operation is the specific Amazon Web Services action covered by this line item. This describes the specific usage of the line item.<br>If the `Scope` attribute is set to `SKU`, this attribute indicates which operation the `PricingRule` is modifying. For example, a value of `RunInstances:0202` indicates the operation of running an Amazon EC2 instance. |

Response (`CreatePricingRuleOutput`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `Arn` | string | body | pattern `^(arn:aws(-cn)?:billingconductor::[0-9]{12}:pricingrule/)?[a-zA-Z0-9]{10}$` | The Amazon Resource Name (ARN) of the created pricing rule. |

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`ConflictException`](shapes-1.md#conflictexception), [`InternalServerException`](shapes-1.md#internalserverexception), [`ServiceLimitExceededException`](shapes-1.md#servicelimitexceededexception), [`ThrottlingException`](shapes-1.md#throttlingexception), [`ValidationException`](shapes-1.md#validationexception)

### `DeleteBillingGroup`

- Deletes a billing group.
- HTTP: `POST /delete-billing-group` (success 200)
- CLI: `aws billingconductor delete-billing-group`
- boto3: `delete_billing_group` (client `billingconductor`)
- IAM actions: `billingconductor:DeleteBillingGroup`
- Idempotent

Request (`DeleteBillingGroupInput`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `Arn` | string | body | yes | pattern `^(arn:aws(-cn)?:billingconductor::[0-9]{12}:billinggroup/)?[a-zA-Z0-9]{10,12}$` | The Amazon Resource Name (ARN) of the billing group that you're deleting. |

Response (`DeleteBillingGroupOutput`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `Arn` | string | body | pattern `^(arn:aws(-cn)?:billingconductor::[0-9]{12}:billinggroup/)?[a-zA-Z0-9]{10,12}$` | The Amazon Resource Name (ARN) of the deleted billing group. |

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`InternalServerException`](shapes-1.md#internalserverexception), [`ThrottlingException`](shapes-1.md#throttlingexception), [`ValidationException`](shapes-1.md#validationexception)

### `DeleteCustomLineItem`

- Deletes the custom line item identified by the given ARN in the current, or previous billing period.
- HTTP: `POST /delete-custom-line-item` (success 200)
- CLI: `aws billingconductor delete-custom-line-item`
- boto3: `delete_custom_line_item` (client `billingconductor`)
- IAM actions: `billingconductor:DeleteCustomLineItem`
- Idempotent

Request (`DeleteCustomLineItemInput`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `Arn` | string | body | yes | pattern `^(arn:aws(-cn)?:billingconductor::[0-9]{12}:customlineitem/)?[a-zA-Z0-9]{10}$` | The ARN of the custom line item to be deleted. |
| `BillingPeriodRange` | [CustomLineItemBillingPeriodRange](shapes-1.md#customlineitembillingperiodrange) | body | no |  |  |

Response (`DeleteCustomLineItemOutput`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `Arn` | string | body | pattern `^(arn:aws(-cn)?:billingconductor::[0-9]{12}:customlineitem/)?[a-zA-Z0-9]{10}$` | The ARN of the deleted custom line item. |

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`ConflictException`](shapes-1.md#conflictexception), [`InternalServerException`](shapes-1.md#internalserverexception), [`ThrottlingException`](shapes-1.md#throttlingexception), [`ValidationException`](shapes-1.md#validationexception)

### `DeletePricingPlan`

- Deletes a pricing plan. The pricing plan must not be associated with any billing groups to delete successfully.
- HTTP: `POST /delete-pricing-plan` (success 200)
- CLI: `aws billingconductor delete-pricing-plan`
- boto3: `delete_pricing_plan` (client `billingconductor`)
- IAM actions: `billingconductor:DeletePricingPlan`
- Idempotent

Request (`DeletePricingPlanInput`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `Arn` | string | body | yes | pattern `^(arn:aws(-cn)?:billingconductor::(aws\|[0-9]{12}):pricingplan/)?(BasicPricingPlan\|Passthrough\|[a-zA-Z0-9]{10})$` | The Amazon Resource Name (ARN) of the pricing plan that you're deleting. |

Response (`DeletePricingPlanOutput`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `Arn` | string | body | pattern `^(arn:aws(-cn)?:billingconductor::(aws\|[0-9]{12}):pricingplan/)?(BasicPricingPlan\|Passthrough\|[a-zA-Z0-9]{10})$` | The Amazon Resource Name (ARN) of the deleted pricing plan. |

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`ConflictException`](shapes-1.md#conflictexception), [`InternalServerException`](shapes-1.md#internalserverexception), [`ThrottlingException`](shapes-1.md#throttlingexception), [`ValidationException`](shapes-1.md#validationexception)

### `DeletePricingRule`

- Deletes the pricing rule that's identified by the input Amazon Resource Name (ARN).
- HTTP: `POST /delete-pricing-rule` (success 200)
- CLI: `aws billingconductor delete-pricing-rule`
- boto3: `delete_pricing_rule` (client `billingconductor`)
- IAM actions: `billingconductor:DeletePricingRule`
- Idempotent

Request (`DeletePricingRuleInput`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `Arn` | string | body | yes | pattern `^(arn:aws(-cn)?:billingconductor::[0-9]{12}:pricingrule/)?[a-zA-Z0-9]{10}$` | The Amazon Resource Name (ARN) of the pricing rule that you are deleting. |

Response (`DeletePricingRuleOutput`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `Arn` | string | body | pattern `^(arn:aws(-cn)?:billingconductor::[0-9]{12}:pricingrule/)?[a-zA-Z0-9]{10}$` | The Amazon Resource Name (ARN) of the deleted pricing rule. |

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`ConflictException`](shapes-1.md#conflictexception), [`InternalServerException`](shapes-1.md#internalserverexception), [`ThrottlingException`](shapes-1.md#throttlingexception), [`ValidationException`](shapes-1.md#validationexception)

### `DisassociateAccounts`

- Removes the specified list of account IDs from the given billing group.
- HTTP: `POST /disassociate-accounts` (success 200)
- CLI: `aws billingconductor disassociate-accounts`
- boto3: `disassociate_accounts` (client `billingconductor`)
- IAM actions: `billingconductor:DisassociateAccounts`
- Idempotent

Request (`DisassociateAccountsInput`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `Arn` | string | body | yes | pattern `^(arn:aws(-cn)?:billingconductor::[0-9]{12}:billinggroup/)?[a-zA-Z0-9]{10,12}$` | The Amazon Resource Name (ARN) of the billing group that the array of account IDs will disassociate from. |
| `AccountIds` | list<string> | body | yes | length 0..30 | The array of account IDs to disassociate. |

Response (`DisassociateAccountsOutput`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `Arn` | string | body | pattern `^(arn:aws(-cn)?:billingconductor::[0-9]{12}:billinggroup/)?[a-zA-Z0-9]{10,12}$` | The Amazon Resource Name (ARN) of the billing group that the array of account IDs is disassociated from. |

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`ConflictException`](shapes-1.md#conflictexception), [`InternalServerException`](shapes-1.md#internalserverexception), [`ResourceNotFoundException`](shapes-1.md#resourcenotfoundexception), [`ThrottlingException`](shapes-1.md#throttlingexception), [`ValidationException`](shapes-1.md#validationexception)

### `DisassociatePricingRules`

- Disassociates a list of pricing rules from a pricing plan.
- HTTP: `PUT /disassociate-pricing-rules` (success 200)
- CLI: `aws billingconductor disassociate-pricing-rules`
- boto3: `disassociate_pricing_rules` (client `billingconductor`)
- IAM actions: `billingconductor:DisassociatePricingRules`
- Idempotent

Request (`DisassociatePricingRulesInput`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `Arn` | string | body | yes | pattern `^(arn:aws(-cn)?:billingconductor::(aws\|[0-9]{12}):pricingplan/)?(BasicPricingPlan\|Passthrough\|[a-zA-Z0-9]{10})$` | The pricing plan Amazon Resource Name (ARN) to disassociate pricing rules from. |
| `PricingRuleArns` | list<string> | body | yes | length 1..30 | A list containing the Amazon Resource Name (ARN) of the pricing rules that will be disassociated. |

Response (`DisassociatePricingRulesOutput`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `Arn` | string | body | pattern `^(arn:aws(-cn)?:billingconductor::(aws\|[0-9]{12}):pricingplan/)?(BasicPricingPlan\|Passthrough\|[a-zA-Z0-9]{10})$` | The Amazon Resource Name (ARN) of the pricing plan that the pricing rules successfully disassociated from. |

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`ConflictException`](shapes-1.md#conflictexception), [`InternalServerException`](shapes-1.md#internalserverexception), [`ResourceNotFoundException`](shapes-1.md#resourcenotfoundexception), [`ThrottlingException`](shapes-1.md#throttlingexception), [`ValidationException`](shapes-1.md#validationexception)

### `GetBillingGroupCostReport`

- Retrieves the margin summary report, which includes the Amazon Web Services cost and charged amount (pro forma cost) by Amazon Web Services service for a specific billing group.
- HTTP: `POST /get-billing-group-cost-report` (success 200)
- CLI: `aws billingconductor get-billing-group-cost-report`
- boto3: `get_billing_group_cost_report` (client `billingconductor`)
- IAM actions: `billingconductor:GetBillingGroupCostReport`
- Paginated: inputToken `NextToken`, outputToken `NextToken`, pageSize `MaxResults`, items `BillingGroupCostReportResults`
- Read-only

Request (`GetBillingGroupCostReportInput`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `Arn` | string | body | yes | pattern `^(arn:aws(-cn)?:billingconductor::[0-9]{12}:billinggroup/)?[a-zA-Z0-9]{10,12}$` | The Amazon Resource Number (ARN) that uniquely identifies the billing group. |
| `BillingPeriodRange` | [BillingPeriodRange](shapes-1.md#billingperiodrange) | body | no |  | A time range for which the margin summary is effective. You can specify up to 12 months. |
| `GroupBy` | list<[GroupByAttributeName](shapes-1.md#groupbyattributename)> | body | no |  | A list of strings that specify the attributes that are used to break down costs in the margin summary reports for the billing group. For example, you can view your costs by the Amazon Web Services service name or the billing period. |
| `MaxResults` | integer | body | no | range 200..300 | The maximum number of margin summary reports to retrieve. |
| `NextToken` | string | body | no |  | The pagination token used on subsequent calls to get reports. |

Response (`GetBillingGroupCostReportOutput`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `BillingGroupCostReportResults` | list<[BillingGroupCostReportResultElement](shapes-1.md#billinggroupcostreportresultelement)> | body |  | The list of margin summary reports. |
| `NextToken` | string | body |  | The pagination token used on subsequent calls to get reports. |

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`InternalServerException`](shapes-1.md#internalserverexception), [`ResourceNotFoundException`](shapes-1.md#resourcenotfoundexception), [`ThrottlingException`](shapes-1.md#throttlingexception), [`ValidationException`](shapes-1.md#validationexception)

### `GetBillingTransferPreference`

- Retrieves the auto billing group creation preference for a billing transfer.
- HTTP: `POST /get-billing-transfer-preference` (success 200)
- CLI: `aws billingconductor get-billing-transfer-preference`
- boto3: `get_billing_transfer_preference` (client `billingconductor`)
- IAM actions: `billingconductor:GetBillingTransferPreference`
- Read-only

Request (`GetBillingTransferPreferenceInput`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `ResponsibilityTransferArn` | string | body | yes | pattern `^arn:[a-z0-9][a-z0-9-.]{0,62}:organizations::\d{12}:transfer/o-[a-z0-9]{10,32}/(billing)/(inbound\|outbound)/rt-[0-9a-z]{8,32}$` | The Amazon Resource Name (ARN) of the billing transfer whose preference you want to retrieve. |

Response (`GetBillingTransferPreferenceOutput`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `ResponsibilityTransferArn` | string | body | pattern `^arn:[a-z0-9][a-z0-9-.]{0,62}:organizations::\d{12}:transfer/o-[a-z0-9]{10,32}/(billing)/(inbound\|outbound)/rt-[0-9a-z]{8,32}$` | The Amazon Resource Name (ARN) of the billing transfer that the preference applies to. |
| `AutoBillingTransferBillingGroupCreation` | [AutoTransferBillingGroupCreationPreference](shapes-1.md#autotransferbillinggroupcreationpreference) | body |  | The auto billing group creation preference for the billing transfer. |
| `LastModifiedTime` | long | body |  | The most recent time when the preference was modified. This value is empty if the preference has never been set for the billing transfer. |

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`InternalServerException`](shapes-1.md#internalserverexception), [`ResourceNotFoundException`](shapes-1.md#resourcenotfoundexception), [`ThrottlingException`](shapes-1.md#throttlingexception), [`ValidationException`](shapes-1.md#validationexception)

### `ListAccountAssociations`

- This is a paginated call to list linked accounts that are linked to the payer account for the specified time period. If no information is provided, the current billing period is used. The response will optionally include the billing group that's associated with the linked account.
- HTTP: `POST /list-account-associations` (success 200)
- CLI: `aws billingconductor list-account-associations`
- boto3: `list_account_associations` (client `billingconductor`)
- IAM actions: `billingconductor:ListAccountAssociations`, `organizations:ListAccounts`
- Paginated: inputToken `NextToken`, outputToken `NextToken`, items `LinkedAccounts`
- Read-only

Request (`ListAccountAssociationsInput`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `BillingPeriod` | string | body | no | pattern `^\d{4}-(0?[1-9]\|1[012])$` | The preferred billing period to get account associations. |
| `Filters` | [ListAccountAssociationsFilter](shapes-1.md#listaccountassociationsfilter) | body | no |  | The filter on the account ID of the linked account, or any of the following:<br>`MONITORED`: linked accounts that are associated to billing groups.<br>`UNMONITORED`: linked accounts that aren't associated to billing groups.<br>`Billing Group Arn`: linked accounts that are associated to the provided billing group Arn. |
| `NextToken` | string | body | no |  | The pagination token that's used on subsequent calls to retrieve accounts. |

Response (`ListAccountAssociationsOutput`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `LinkedAccounts` | list<[AccountAssociationsListElement](shapes-1.md#accountassociationslistelement)> | body |  | The list of linked accounts in the payer account. |
| `NextToken` | string | body |  | The pagination token that's used on subsequent calls to get accounts. |

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`InternalServerException`](shapes-1.md#internalserverexception), [`ResourceNotFoundException`](shapes-1.md#resourcenotfoundexception), [`ThrottlingException`](shapes-1.md#throttlingexception), [`ValidationException`](shapes-1.md#validationexception)

### `ListBillingGroupCostReports`

- A paginated call to retrieve a summary report of actual Amazon Web Services charges and the calculated Amazon Web Services charges based on the associated pricing plan of a billing group.
- HTTP: `POST /list-billing-group-cost-reports` (success 200)
- CLI: `aws billingconductor list-billing-group-cost-reports`
- boto3: `list_billing_group_cost_reports` (client `billingconductor`)
- IAM actions: `billingconductor:ListBillingGroupCostReports`
- Paginated: inputToken `NextToken`, outputToken `NextToken`, pageSize `MaxResults`, items `BillingGroupCostReports`
- Read-only

Request (`ListBillingGroupCostReportsInput`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `BillingPeriod` | string | body | no | pattern `^\d{4}-(0?[1-9]\|1[012])$` | The preferred billing period for your report. |
| `MaxResults` | integer | body | no | range 1..100 | The maximum number of reports to retrieve. |
| `NextToken` | string | body | no |  | The pagination token that's used on subsequent calls to get reports. |
| `Filters` | [ListBillingGroupCostReportsFilter](shapes-1.md#listbillinggroupcostreportsfilter) | body | no |  | A `ListBillingGroupCostReportsFilter` to specify billing groups to retrieve reports from. |

Response (`ListBillingGroupCostReportsOutput`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `BillingGroupCostReports` | list<[BillingGroupCostReportElement](shapes-1.md#billinggroupcostreportelement)> | body |  | A list of `BillingGroupCostReportElement` retrieved. |
| `NextToken` | string | body |  | The pagination token that's used on subsequent calls to get reports. |

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`InternalServerException`](shapes-1.md#internalserverexception), [`ResourceNotFoundException`](shapes-1.md#resourcenotfoundexception), [`ThrottlingException`](shapes-1.md#throttlingexception), [`ValidationException`](shapes-1.md#validationexception)

### `ListBillingGroups`

- A paginated call to retrieve a list of billing groups for the given billing period. If you don't provide a billing group, the current billing period is used.
- HTTP: `POST /list-billing-groups` (success 200)
- CLI: `aws billingconductor list-billing-groups`
- boto3: `list_billing_groups` (client `billingconductor`)
- IAM actions: `billingconductor:ListBillingGroups`
- Paginated: inputToken `NextToken`, outputToken `NextToken`, pageSize `MaxResults`, items `BillingGroups`
- Read-only

Request (`ListBillingGroupsInput`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `BillingPeriod` | string | body | no | pattern `^\d{4}-(0?[1-9]\|1[012])$` | The preferred billing period to get billing groups. |
| `MaxResults` | integer | body | no | range 1..100 | The maximum number of billing groups to retrieve. |
| `NextToken` | string | body | no |  | The pagination token that's used on subsequent calls to get billing groups. |
| `Filters` | [ListBillingGroupsFilter](shapes-1.md#listbillinggroupsfilter) | body | no |  | A `ListBillingGroupsFilter` that specifies the billing group and pricing plan to retrieve billing group information. |

Response (`ListBillingGroupsOutput`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `BillingGroups` | list<[BillingGroupListElement](shapes-1.md#billinggrouplistelement)> | body |  | A list of `BillingGroupListElement` retrieved. |
| `NextToken` | string | body |  | The pagination token that's used on subsequent calls to get billing groups. |

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`InternalServerException`](shapes-1.md#internalserverexception), [`ResourceNotFoundException`](shapes-1.md#resourcenotfoundexception), [`ThrottlingException`](shapes-1.md#throttlingexception), [`ValidationException`](shapes-1.md#validationexception)

### `ListCustomLineItemVersions`

- A paginated call to get a list of all custom line item versions.
- HTTP: `POST /list-custom-line-item-versions` (success 200)
- CLI: `aws billingconductor list-custom-line-item-versions`
- boto3: `list_custom_line_item_versions` (client `billingconductor`)
- IAM actions: `billingconductor:ListCustomLineItemVersions`
- Paginated: inputToken `NextToken`, outputToken `NextToken`, pageSize `MaxResults`, items `CustomLineItemVersions`
- Read-only

Request (`ListCustomLineItemVersionsInput`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `Arn` | string | body | yes | pattern `^(arn:aws(-cn)?:billingconductor::[0-9]{12}:customlineitem/)?[a-zA-Z0-9]{10}$` | The Amazon Resource Name (ARN) for the custom line item. |
| `MaxResults` | integer | body | no | range 1..100 | The maximum number of custom line item versions to retrieve. |
| `NextToken` | string | body | no |  | The pagination token that's used on subsequent calls to retrieve custom line item versions. |
| `Filters` | [ListCustomLineItemVersionsFilter](shapes-1.md#listcustomlineitemversionsfilter) | body | no |  | A `ListCustomLineItemVersionsFilter` that specifies the billing period range in which the custom line item versions are applied. |

Response (`ListCustomLineItemVersionsOutput`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `CustomLineItemVersions` | list<[CustomLineItemVersionListElement](shapes-1.md#customlineitemversionlistelement)> | body |  | A list of `CustomLineItemVersionListElements` that are received. |
| `NextToken` | string | body |  | The pagination token that's used on subsequent calls to retrieve custom line item versions. |

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`InternalServerException`](shapes-1.md#internalserverexception), [`ThrottlingException`](shapes-1.md#throttlingexception), [`ValidationException`](shapes-1.md#validationexception)

### `ListCustomLineItems`

- A paginated call to get a list of all custom line items (FFLIs) for the given billing period. If you don't provide a billing period, the current billing period is used.
- HTTP: `POST /list-custom-line-items` (success 200)
- CLI: `aws billingconductor list-custom-line-items`
- boto3: `list_custom_line_items` (client `billingconductor`)
- IAM actions: `billingconductor:ListCustomLineItems`
- Paginated: inputToken `NextToken`, outputToken `NextToken`, pageSize `MaxResults`, items `CustomLineItems`
- Read-only

Request (`ListCustomLineItemsInput`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `BillingPeriod` | string | body | no | pattern `^\d{4}-(0?[1-9]\|1[012])$` | The preferred billing period to get custom line items (FFLIs). |
| `MaxResults` | integer | body | no | range 1..100 | The maximum number of billing groups to retrieve. |
| `NextToken` | string | body | no |  | The pagination token that's used on subsequent calls to get custom line items (FFLIs). |
| `Filters` | [ListCustomLineItemsFilter](shapes-1.md#listcustomlineitemsfilter) | body | no |  | A `ListCustomLineItemsFilter` that specifies the custom line item names and/or billing group Amazon Resource Names (ARNs) to retrieve FFLI information. |

Response (`ListCustomLineItemsOutput`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `CustomLineItems` | list<[CustomLineItemListElement](shapes-1.md#customlineitemlistelement)> | body |  | A list of `FreeFormLineItemListElements` received. |
| `NextToken` | string | body |  | The pagination token that's used on subsequent calls to get custom line items (FFLIs). |

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`InternalServerException`](shapes-1.md#internalserverexception), [`ResourceNotFoundException`](shapes-1.md#resourcenotfoundexception), [`ThrottlingException`](shapes-1.md#throttlingexception), [`ValidationException`](shapes-1.md#validationexception)

### `ListPricingPlans`

- A paginated call to get pricing plans for the given billing period. If you don't provide a billing period, the current billing period is used.
- HTTP: `POST /list-pricing-plans` (success 200)
- CLI: `aws billingconductor list-pricing-plans`
- boto3: `list_pricing_plans` (client `billingconductor`)
- IAM actions: `billingconductor:ListPricingPlans`
- Paginated: inputToken `NextToken`, outputToken `NextToken`, pageSize `MaxResults`, items `PricingPlans`
- Read-only

Request (`ListPricingPlansInput`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `BillingPeriod` | string | body | no | pattern `^\d{4}-(0?[1-9]\|1[012])$` | The preferred billing period to get pricing plan. |
| `Filters` | [ListPricingPlansFilter](shapes-1.md#listpricingplansfilter) | body | no |  | A `ListPricingPlansFilter` that specifies the Amazon Resource Name (ARNs) of pricing plans to retrieve pricing plans information. |
| `MaxResults` | integer | body | no | range 1..100 | The maximum number of pricing plans to retrieve. |
| `NextToken` | string | body | no |  | The pagination token that's used on subsequent call to get pricing plans. |

Response (`ListPricingPlansOutput`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `BillingPeriod` | string | body | pattern `^\d{4}-(0?[1-9]\|1[012])$` | The billing period for which the described pricing plans are applicable. |
| `PricingPlans` | list<[PricingPlanListElement](shapes-1.md#pricingplanlistelement)> | body |  | A list of `PricingPlanListElement` retrieved. |
| `NextToken` | string | body |  | The pagination token that's used on subsequent calls to get pricing plans. |

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`InternalServerException`](shapes-1.md#internalserverexception), [`ThrottlingException`](shapes-1.md#throttlingexception), [`ValidationException`](shapes-1.md#validationexception)

### `ListPricingPlansAssociatedWithPricingRule`

- A list of the pricing plans that are associated with a pricing rule.
- HTTP: `POST /list-pricing-plans-associated-with-pricing-rule` (success 200)
- CLI: `aws billingconductor list-pricing-plans-associated-with-pricing-rule`
- boto3: `list_pricing_plans_associated_with_pricing_rule` (client `billingconductor`)
- IAM actions: `billingconductor:ListPricingPlansAssociatedWithPricingRule`
- Paginated: inputToken `NextToken`, outputToken `NextToken`, pageSize `MaxResults`, items `PricingPlanArns`
- Read-only

Request (`ListPricingPlansAssociatedWithPricingRuleInput`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `BillingPeriod` | string | body | no | pattern `^\d{4}-(0?[1-9]\|1[012])$` | The pricing plan billing period for which associations will be listed. |
| `PricingRuleArn` | string | body | yes | pattern `^(arn:aws(-cn)?:billingconductor::[0-9]{12}:pricingrule/)?[a-zA-Z0-9]{10}$` | The pricing rule Amazon Resource Name (ARN) for which associations will be listed. |
| `MaxResults` | integer | body | no | range 1..100 | The optional maximum number of pricing rule associations to retrieve. |
| `NextToken` | string | body | no |  | The optional pagination token returned by a previous call. |

Response (`ListPricingPlansAssociatedWithPricingRuleOutput`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `BillingPeriod` | string | body | pattern `^\d{4}-(0?[1-9]\|1[012])$` | The pricing plan billing period for which associations will be listed. |
| `PricingRuleArn` | string | body | pattern `^(arn:aws(-cn)?:billingconductor::[0-9]{12}:pricingrule/)?[a-zA-Z0-9]{10}$` | The pricing rule Amazon Resource Name (ARN) for which associations will be listed. |
| `PricingPlanArns` | list<string> | body | length 1..100 | The list containing pricing plans that are associated with the requested pricing rule. |
| `NextToken` | string | body |  | The pagination token to be used on subsequent calls. |

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`InternalServerException`](shapes-1.md#internalserverexception), [`ResourceNotFoundException`](shapes-1.md#resourcenotfoundexception), [`ThrottlingException`](shapes-1.md#throttlingexception), [`ValidationException`](shapes-1.md#validationexception)

### `ListPricingRules`

- Describes a pricing rule that can be associated to a pricing plan, or set of pricing plans.
- HTTP: `POST /list-pricing-rules` (success 200)
- CLI: `aws billingconductor list-pricing-rules`
- boto3: `list_pricing_rules` (client `billingconductor`)
- IAM actions: `billingconductor:ListPricingRules`
- Paginated: inputToken `NextToken`, outputToken `NextToken`, pageSize `MaxResults`, items `PricingRules`
- Read-only

Request (`ListPricingRulesInput`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `BillingPeriod` | string | body | no | pattern `^\d{4}-(0?[1-9]\|1[012])$` | The preferred billing period to get the pricing plan. |
| `Filters` | [ListPricingRulesFilter](shapes-1.md#listpricingrulesfilter) | body | no |  | A `DescribePricingRuleFilter` that specifies the Amazon Resource Name (ARNs) of pricing rules to retrieve pricing rules information. |
| `MaxResults` | integer | body | no | range 1..100 | The maximum number of pricing rules to retrieve. |
| `NextToken` | string | body | no |  | The pagination token that's used on subsequent call to get pricing rules. |

Response (`ListPricingRulesOutput`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `BillingPeriod` | string | body | pattern `^\d{4}-(0?[1-9]\|1[012])$` | The billing period for which the described pricing rules are applicable. |
| `PricingRules` | list<[PricingRuleListElement](shapes-1.md#pricingrulelistelement)> | body |  | A list containing the described pricing rules. |
| `NextToken` | string | body |  | The pagination token that's used on subsequent calls to get pricing rules. |

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`InternalServerException`](shapes-1.md#internalserverexception), [`ThrottlingException`](shapes-1.md#throttlingexception), [`ValidationException`](shapes-1.md#validationexception)

### `ListPricingRulesAssociatedToPricingPlan`

- Lists the pricing rules that are associated with a pricing plan.
- HTTP: `POST /list-pricing-rules-associated-to-pricing-plan` (success 200)
- CLI: `aws billingconductor list-pricing-rules-associated-to-pricing-plan`
- boto3: `list_pricing_rules_associated_to_pricing_plan` (client `billingconductor`)
- IAM actions: `billingconductor:ListPricingRulesAssociatedToPricingPlan`
- Paginated: inputToken `NextToken`, outputToken `NextToken`, pageSize `MaxResults`, items `PricingRuleArns`
- Read-only

Request (`ListPricingRulesAssociatedToPricingPlanInput`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `BillingPeriod` | string | body | no | pattern `^\d{4}-(0?[1-9]\|1[012])$` | The billing period for which the pricing rule associations are to be listed. |
| `PricingPlanArn` | string | body | yes | pattern `^(arn:aws(-cn)?:billingconductor::(aws\|[0-9]{12}):pricingplan/)?(BasicPricingPlan\|Passthrough\|[a-zA-Z0-9]{10})$` | The Amazon Resource Name (ARN) of the pricing plan for which associations are to be listed. |
| `MaxResults` | integer | body | no | range 1..100 | The optional maximum number of pricing rule associations to retrieve. |
| `NextToken` | string | body | no |  | The optional pagination token returned by a previous call. |

Response (`ListPricingRulesAssociatedToPricingPlanOutput`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `BillingPeriod` | string | body | pattern `^\d{4}-(0?[1-9]\|1[012])$` | The billing period for which the pricing rule associations are listed. |
| `PricingPlanArn` | string | body | pattern `^(arn:aws(-cn)?:billingconductor::(aws\|[0-9]{12}):pricingplan/)?(BasicPricingPlan\|Passthrough\|[a-zA-Z0-9]{10})$` | The Amazon Resource Name (ARN) of the pricing plan for which associations are listed. |
| `PricingRuleArns` | list<string> | body | length 1..100 | A list containing pricing rules that are associated with the requested pricing plan. |
| `NextToken` | string | body |  | The pagination token to be used on subsequent calls. |

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`InternalServerException`](shapes-1.md#internalserverexception), [`ResourceNotFoundException`](shapes-1.md#resourcenotfoundexception), [`ThrottlingException`](shapes-1.md#throttlingexception), [`ValidationException`](shapes-1.md#validationexception)

### `ListResourcesAssociatedToCustomLineItem`

- List the resources that are associated to a custom line item.
- HTTP: `POST /list-resources-associated-to-custom-line-item` (success 200)
- CLI: `aws billingconductor list-resources-associated-to-custom-line-item`
- boto3: `list_resources_associated_to_custom_line_item` (client `billingconductor`)
- IAM actions: `billingconductor:ListResourcesAssociatedToCustomLineItem`
- Paginated: inputToken `NextToken`, outputToken `NextToken`, pageSize `MaxResults`, items `AssociatedResources`
- Read-only

Request (`ListResourcesAssociatedToCustomLineItemInput`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `BillingPeriod` | string | body | no | pattern `^\d{4}-(0?[1-9]\|1[012])$` | The billing period for which the resource associations will be listed. |
| `Arn` | string | body | yes | pattern `^(arn:aws(-cn)?:billingconductor::[0-9]{12}:customlineitem/)?[a-zA-Z0-9]{10}$` | The ARN of the custom line item for which the resource associations will be listed. |
| `MaxResults` | integer | body | no | range 1..100 | (Optional) The maximum number of resource associations to be retrieved. |
| `NextToken` | string | body | no |  | (Optional) The pagination token that's returned by a previous request. |
| `Filters` | [ListResourcesAssociatedToCustomLineItemFilter](shapes-1.md#listresourcesassociatedtocustomlineitemfilter) | body | no |  | (Optional) A `ListResourcesAssociatedToCustomLineItemFilter` that can specify the types of resources that should be retrieved. |

Response (`ListResourcesAssociatedToCustomLineItemOutput`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `Arn` | string | body | pattern `^(arn:aws(-cn)?:billingconductor::[0-9]{12}:customlineitem/)?[a-zA-Z0-9]{10}$` | The custom line item ARN for which the resource associations are listed. |
| `AssociatedResources` | list<[ListResourcesAssociatedToCustomLineItemResponseElement](shapes-1.md#listresourcesassociatedtocustomlineitemresponseelement)> | body |  | A list of `ListResourcesAssociatedToCustomLineItemResponseElement` for each resource association retrieved. |
| `NextToken` | string | body |  | The pagination token to be used in subsequent requests to retrieve additional results. |

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`InternalServerException`](shapes-1.md#internalserverexception), [`ResourceNotFoundException`](shapes-1.md#resourcenotfoundexception), [`ThrottlingException`](shapes-1.md#throttlingexception), [`ValidationException`](shapes-1.md#validationexception)

### `ListTagsForResource`

- A list the tags for a resource.
- HTTP: `GET /tags/{ResourceArn}` (success 204)
- CLI: `aws billingconductor list-tags-for-resource`
- boto3: `list_tags_for_resource` (client `billingconductor`)
- IAM actions: `billingconductor:ListTagsForResource`

Request (`ListTagsForResourceRequest`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `ResourceArn` | string | uri | yes | length 0..100; pattern `^arn:aws(-cn)?:billingconductor::[0-9]{12}:billinggroup/?[0-9]{12}$\|^arn:aws(-cn)?:billingconductor::[0-9]{12}:pricingplan/[a-zA-Z0-9]{10}$\|^arn:aws(-cn)?:billingconductor::[0-9]{12}:pricingrule/[a-zA-Z0-9]{10}$\|^(arn:aws(-cn)?:billingconductor::[0-9]{12}:customlineitem/)?[a-zA-Z0-9]{10}$` | The Amazon Resource Name (ARN) that identifies the resource to list the tags. |

Response (`ListTagsForResourceResponse`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `Tags` | map<string, string> | body | length 1..200 | The tags for the resource. |

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`InternalServerException`](shapes-1.md#internalserverexception), [`ResourceNotFoundException`](shapes-1.md#resourcenotfoundexception), [`ThrottlingException`](shapes-1.md#throttlingexception), [`ValidationException`](shapes-1.md#validationexception)

### `TagResource`

- Associates the specified tags to a resource with the specified `resourceArn`. If existing tags on a resource are not specified in the request parameters, they are not changed.
- HTTP: `POST /tags/{ResourceArn}` (success 204)
- CLI: `aws billingconductor tag-resource`
- boto3: `tag_resource` (client `billingconductor`)
- IAM actions: `billingconductor:TagResource`

Request (`TagResourceRequest`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `ResourceArn` | string | uri | yes | length 0..100; pattern `^arn:aws(-cn)?:billingconductor::[0-9]{12}:billinggroup/?[0-9]{12}$\|^arn:aws(-cn)?:billingconductor::[0-9]{12}:pricingplan/[a-zA-Z0-9]{10}$\|^arn:aws(-cn)?:billingconductor::[0-9]{12}:pricingrule/[a-zA-Z0-9]{10}$\|^(arn:aws(-cn)?:billingconductor::[0-9]{12}:customlineitem/)?[a-zA-Z0-9]{10}$` | The Amazon Resource Name (ARN) of the resource to which to add tags. |
| `Tags` | map<string, string> | body | yes | length 1..200 | The tags to add to the resource as a list of key-value pairs. |

Response (`TagResourceResponse`):

(no members)

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`InternalServerException`](shapes-1.md#internalserverexception), [`ResourceNotFoundException`](shapes-1.md#resourcenotfoundexception), [`ThrottlingException`](shapes-1.md#throttlingexception), [`ValidationException`](shapes-1.md#validationexception)

### `UntagResource`

- Deletes specified tags from a resource.
- HTTP: `DELETE /tags/{ResourceArn}` (success 204)
- CLI: `aws billingconductor untag-resource`
- boto3: `untag_resource` (client `billingconductor`)
- IAM actions: `billingconductor:UntagResource`

Request (`UntagResourceRequest`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `ResourceArn` | string | uri | yes | length 0..100; pattern `^arn:aws(-cn)?:billingconductor::[0-9]{12}:billinggroup/?[0-9]{12}$\|^arn:aws(-cn)?:billingconductor::[0-9]{12}:pricingplan/[a-zA-Z0-9]{10}$\|^arn:aws(-cn)?:billingconductor::[0-9]{12}:pricingrule/[a-zA-Z0-9]{10}$\|^(arn:aws(-cn)?:billingconductor::[0-9]{12}:customlineitem/)?[a-zA-Z0-9]{10}$` | The Amazon Resource Name (ARN) of the resource to which to delete tags. |
| `TagKeys` | list<string> | query `tagKeys` | yes | length 1..200 | The tags to delete from the resource as a list of key-value pairs. |

Response (`UntagResourceResponse`):

(no members)

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`InternalServerException`](shapes-1.md#internalserverexception), [`ResourceNotFoundException`](shapes-1.md#resourcenotfoundexception), [`ThrottlingException`](shapes-1.md#throttlingexception), [`ValidationException`](shapes-1.md#validationexception)

### `UpdateBillingGroup`

- This updates an existing billing group.
- HTTP: `POST /update-billing-group` (success 200)
- CLI: `aws billingconductor update-billing-group`
- boto3: `update_billing_group` (client `billingconductor`)
- IAM actions: `billingconductor:UpdateBillingGroup`
- Idempotent

Request (`UpdateBillingGroupInput`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `Arn` | string | body | yes | pattern `^(arn:aws(-cn)?:billingconductor::[0-9]{12}:billinggroup/)?[a-zA-Z0-9]{10,12}$` | The Amazon Resource Name (ARN) of the billing group being updated. |
| `Name` | string | body | no | length 1..128; pattern `^[a-zA-Z0-9_\+=\.\-@]+$`; sensitive | The name of the billing group. The names must be unique to each billing group. |
| `Status` | [BillingGroupStatus](shapes-1.md#billinggroupstatus) | body | no |  | The status of the billing group. Only one of the valid values can be used. |
| `ComputationPreference` | [ComputationPreference](shapes-1.md#computationpreference) | body | no |  | The preferences and settings that will be used to compute the Amazon Web Services charges for a billing group. |
| `Description` | string | body | no | length 0..1024; sensitive | A description of the billing group. |
| `AccountGrouping` | [UpdateBillingGroupAccountGrouping](shapes-1.md#updatebillinggroupaccountgrouping) | body | no |  | Specifies if the billing group has automatic account association (`AutoAssociate`) enabled. |

Response (`UpdateBillingGroupOutput`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `Arn` | string | body | pattern `^(arn:aws(-cn)?:billingconductor::[0-9]{12}:billinggroup/)?[a-zA-Z0-9]{10,12}$` | The Amazon Resource Name (ARN) of the billing group that was updated. |
| `Name` | string | body | length 1..128; pattern `^[a-zA-Z0-9_\+=\.\-@]+$`; sensitive | The name of the billing group. The names must be unique to each billing group. |
| `Description` | string | body | length 0..1024; sensitive | A description of the billing group. |
| `PrimaryAccountId` | string | body | pattern `^[0-9]{12}$` | The account ID that serves as the main account in a billing group. |
| `PricingPlanArn` | string | body | pattern `^(arn:aws(-cn)?:billingconductor::(aws\|[0-9]{12}):pricingplan/)?(BasicPricingPlan\|Passthrough\|[a-zA-Z0-9]{10})$` | The Amazon Resource Name (ARN) of the pricing plan to compute Amazon Web Services charges for the billing group. |
| `Size` | long | body | range 0..; model default `0` | The number of accounts in the particular billing group. |
| `LastModifiedTime` | long | body | model default `0` | The most recent time when the billing group was modified. |
| `Status` | [BillingGroupStatus](shapes-1.md#billinggroupstatus) | body |  | The status of the billing group. Only one of the valid values can be used. |
| `StatusReason` | string | body |  | The reason why the billing group is in its current status. |
| `AccountGrouping` | [UpdateBillingGroupAccountGrouping](shapes-1.md#updatebillinggroupaccountgrouping) | body |  | Specifies if the billing group has automatic account association (`AutoAssociate`) enabled. |

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`ConflictException`](shapes-1.md#conflictexception), [`InternalServerException`](shapes-1.md#internalserverexception), [`ResourceNotFoundException`](shapes-1.md#resourcenotfoundexception), [`ThrottlingException`](shapes-1.md#throttlingexception), [`ValidationException`](shapes-1.md#validationexception)

### `UpdateBillingTransferPreference`

- Sets the auto billing group creation preference for a billing transfer. When the preference is enabled, Billing Conductor automatically creates an indirect billing transfer billing group in your account, with the pricing plan that you specify, for each account that transfers its bill to the bill source account of this billing transfer. The preference applies only to billing groups that are created after you enable it.<br>Enabling the preference requires the `iam:CreateServiceLinkedRole` permission. While a pricing plan is specified in an enabled preference, you can't delete that pricing plan.
- HTTP: `PUT /update-billing-transfer-preference` (success 200)
- CLI: `aws billingconductor update-billing-transfer-preference`
- boto3: `update_billing_transfer_preference` (client `billingconductor`)
- IAM actions: `billingconductor:UpdateBillingTransferPreference`
- Also named in the description (not mapped to this operation by the Service Authorization Reference): `iam:CreateServiceLinkedRole`
- Idempotent

Request (`UpdateBillingTransferPreferenceInput`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `ClientToken` | string | header `X-Amzn-Client-Token` | no | length 1..64; pattern `^[a-zA-Z0-9-]+$` | A unique, case-sensitive identifier that you specify to ensure idempotency of the request. Idempotency ensures that an API request completes no more than one time. With an idempotent request, if the original request completes successfully, any subsequent retries complete successfully without performing any further actions. |
| `ResponsibilityTransferArn` | string | body | yes | pattern `^arn:[a-z0-9][a-z0-9-.]{0,62}:organizations::\d{12}:transfer/o-[a-z0-9]{10,32}/(billing)/(inbound\|outbound)/rt-[0-9a-z]{8,32}$` | The Amazon Resource Name (ARN) of the billing transfer whose preference you want to set. |
| `AutoBillingTransferBillingGroupCreation` | [AutoTransferBillingGroupCreationPreference](shapes-1.md#autotransferbillinggroupcreationpreference) | body | yes |  | The auto billing group creation preference to set for the billing transfer. |

Response (`UpdateBillingTransferPreferenceOutput`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `ResponsibilityTransferArn` | string | body | pattern `^arn:[a-z0-9][a-z0-9-.]{0,62}:organizations::\d{12}:transfer/o-[a-z0-9]{10,32}/(billing)/(inbound\|outbound)/rt-[0-9a-z]{8,32}$` | The Amazon Resource Name (ARN) of the billing transfer that the preference applies to. |
| `AutoBillingTransferBillingGroupCreation` | [AutoTransferBillingGroupCreationPreference](shapes-1.md#autotransferbillinggroupcreationpreference) | body |  | The updated auto billing group creation preference for the billing transfer. |
| `LastModifiedTime` | long | body | model default `0` | The most recent time when the preference was modified. |

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`ConflictException`](shapes-1.md#conflictexception), [`InternalServerException`](shapes-1.md#internalserverexception), [`ResourceNotFoundException`](shapes-1.md#resourcenotfoundexception), [`ThrottlingException`](shapes-1.md#throttlingexception), [`ValidationException`](shapes-1.md#validationexception)

### `UpdateCustomLineItem`

- Update an existing custom line item in the current or previous billing period.
- HTTP: `POST /update-custom-line-item` (success 200)
- CLI: `aws billingconductor update-custom-line-item`
- boto3: `update_custom_line_item` (client `billingconductor`)
- IAM actions: `billingconductor:UpdateCustomLineItem`
- Idempotent

Request (`UpdateCustomLineItemInput`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `Arn` | string | body | yes | pattern `^(arn:aws(-cn)?:billingconductor::[0-9]{12}:customlineitem/)?[a-zA-Z0-9]{10}$` | The ARN of the custom line item to be updated. |
| `Name` | string | body | no | length 1..128; pattern `^[a-zA-Z0-9_\+=\.\-@]+$`; sensitive | The new name for the custom line item. |
| `Description` | string | body | no | length 1..255; sensitive | The new line item description of the custom line item. |
| `ChargeDetails` | [UpdateCustomLineItemChargeDetails](shapes-1.md#updatecustomlineitemchargedetails) | body | no |  | A `ListCustomLineItemChargeDetails` containing the new charge details for the custom line item. |
| `BillingPeriodRange` | [CustomLineItemBillingPeriodRange](shapes-1.md#customlineitembillingperiodrange) | body | no |  |  |

Response (`UpdateCustomLineItemOutput`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `Arn` | string | body | pattern `^(arn:aws(-cn)?:billingconductor::[0-9]{12}:customlineitem/)?[a-zA-Z0-9]{10}$` | The ARN of the successfully updated custom line item. |
| `BillingGroupArn` | string | body | pattern `^arn:aws(-cn)?:billingconductor::[0-9]{12}:billinggroup/[a-zA-Z0-9]{10,12}$` | The ARN of the billing group that the custom line item is applied to. |
| `Name` | string | body | length 1..128; pattern `^[a-zA-Z0-9_\+=\.\-@]+$`; sensitive | The name of the successfully updated custom line item. |
| `Description` | string | body | length 1..255; sensitive | The description of the successfully updated custom line item. |
| `ChargeDetails` | [ListCustomLineItemChargeDetails](shapes-1.md#listcustomlineitemchargedetails) | body |  | A `ListCustomLineItemChargeDetails` containing the charge details of the successfully updated custom line item. |
| `LastModifiedTime` | long | body | model default `0` | The most recent time when the custom line item was modified. |
| `AssociationSize` | long | body | range 0..; model default `0` | The number of resources that are associated to the custom line item. |

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`ConflictException`](shapes-1.md#conflictexception), [`InternalServerException`](shapes-1.md#internalserverexception), [`ResourceNotFoundException`](shapes-1.md#resourcenotfoundexception), [`ThrottlingException`](shapes-1.md#throttlingexception), [`ValidationException`](shapes-1.md#validationexception)

### `UpdatePricingPlan`

- This updates an existing pricing plan.
- HTTP: `PUT /update-pricing-plan` (success 200)
- CLI: `aws billingconductor update-pricing-plan`
- boto3: `update_pricing_plan` (client `billingconductor`)
- IAM actions: `billingconductor:UpdatePricingPlan`
- Idempotent

Request (`UpdatePricingPlanInput`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `Arn` | string | body | yes | pattern `^(arn:aws(-cn)?:billingconductor::(aws\|[0-9]{12}):pricingplan/)?(BasicPricingPlan\|Passthrough\|[a-zA-Z0-9]{10})$` | The Amazon Resource Name (ARN) of the pricing plan that you're updating. |
| `Name` | string | body | no | length 1..128; pattern `^[a-zA-Z0-9_\+=\.\-@]+$`; sensitive | The name of the pricing plan. The name must be unique to each pricing plan. |
| `Description` | string | body | no | length 0..1024; sensitive | The description of the pricing plan. |

Response (`UpdatePricingPlanOutput`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `Arn` | string | body | pattern `^(arn:aws(-cn)?:billingconductor::(aws\|[0-9]{12}):pricingplan/)?(BasicPricingPlan\|Passthrough\|[a-zA-Z0-9]{10})$` | The Amazon Resource Name (ARN) of the updated pricing plan. |
| `Name` | string | body | length 1..128; pattern `^[a-zA-Z0-9_\+=\.\-@]+$`; sensitive | The name of the pricing plan. The name must be unique to each pricing plan. |
| `Description` | string | body | length 0..1024; sensitive | The new description for the pricing rule. |
| `Size` | long | body | range 1..; model default `0` | The pricing rules count that's currently associated with this pricing plan list. |
| `LastModifiedTime` | long | body | model default `0` | The most recent time when the pricing plan was modified. |

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`ConflictException`](shapes-1.md#conflictexception), [`InternalServerException`](shapes-1.md#internalserverexception), [`ResourceNotFoundException`](shapes-1.md#resourcenotfoundexception), [`ThrottlingException`](shapes-1.md#throttlingexception), [`ValidationException`](shapes-1.md#validationexception)

### `UpdatePricingRule`

- Updates an existing pricing rule.
- HTTP: `PUT /update-pricing-rule` (success 200)
- CLI: `aws billingconductor update-pricing-rule`
- boto3: `update_pricing_rule` (client `billingconductor`)
- IAM actions: `billingconductor:UpdatePricingRule`
- Idempotent

Request (`UpdatePricingRuleInput`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `Arn` | string | body | yes | pattern `^(arn:aws(-cn)?:billingconductor::[0-9]{12}:pricingrule/)?[a-zA-Z0-9]{10}$` | The Amazon Resource Name (ARN) of the pricing rule to update. |
| `Name` | string | body | no | length 1..128; pattern `^[a-zA-Z0-9_\+=\.\-@]+$`; sensitive | The new name of the pricing rule. The name must be unique to each pricing rule. |
| `Description` | string | body | no | length 0..1024; sensitive | The new description for the pricing rule. |
| `Type` | [PricingRuleType](shapes-1.md#pricingruletype) | body | no |  | The new pricing rule type. |
| `ModifierPercentage` | double | body | no | range 0.. | The new modifier to show pricing plan rates as a percentage. Your entry will be rounded to the nearest 2 decimal places. |
| `Tiering` | [UpdateTieringInput](shapes-1.md#updatetieringinput) | body | no |  | The set of tiering configurations for the pricing rule. |

Response (`UpdatePricingRuleOutput`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `Arn` | string | body | pattern `^(arn:aws(-cn)?:billingconductor::[0-9]{12}:pricingrule/)?[a-zA-Z0-9]{10}$` | The Amazon Resource Name (ARN) of the successfully updated pricing rule. |
| `Name` | string | body | length 1..128; pattern `^[a-zA-Z0-9_\+=\.\-@]+$`; sensitive | The new name of the pricing rule. The name must be unique to each pricing rule. |
| `Description` | string | body | length 0..1024; sensitive | The new description for the pricing rule. |
| `Scope` | [PricingRuleScope](shapes-1.md#pricingrulescope) | body |  | The scope of pricing rule that indicates if it's globally applicable, or it's service-specific. |
| `Type` | [PricingRuleType](shapes-1.md#pricingruletype) | body |  | The new pricing rule type. |
| `ModifierPercentage` | double | body | range 0.. | The new modifier to show pricing plan rates as a percentage. |
| `Service` | string | body | length 1..128; pattern `^[a-zA-Z0-9]+$` | If the `Scope` attribute is set to `SERVICE`, the attribute indicates which service the `PricingRule` is applicable for. |
| `AssociatedPricingPlanCount` | long | body | range 0..; model default `0` | The pricing plans count that this pricing rule is associated with. |
| `LastModifiedTime` | long | body | model default `0` | The most recent time the pricing rule was modified. |
| `BillingEntity` | string | body | pattern `^[a-zA-Z0-9() ]+$` | The seller of services provided by Amazon Web Services, their affiliates, or third-party providers selling services via Amazon Web Services Marketplace. |
| `Tiering` | [UpdateTieringInput](shapes-1.md#updatetieringinput) | body |  | The set of tiering configurations for the pricing rule. |
| `UsageType` | string | body | length 1..256; pattern `^\S+$` | Usage type is the unit that each service uses to measure the usage of a specific type of resource.<br>If the `Scope` attribute is set to `SKU`, this attribute indicates which usage type the `PricingRule` is modifying. For example, `USW2-BoxUsage:m2.2xlarge` describes an `M2 High Memory Double Extra Large` instance in the US West (Oregon) Region. |
| `Operation` | string | body | length 1..256; pattern `^\S+$` | Operation refers to the specific Amazon Web Services covered by this line item. This describes the specific usage of the line item.<br>If the `Scope` attribute is set to `SKU`, this attribute indicates which operation the `PricingRule` is modifying. For example, a value of `RunInstances:0202` indicates the operation of running an Amazon EC2 instance. |

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`ConflictException`](shapes-1.md#conflictexception), [`InternalServerException`](shapes-1.md#internalserverexception), [`ResourceNotFoundException`](shapes-1.md#resourcenotfoundexception), [`ThrottlingException`](shapes-1.md#throttlingexception), [`ValidationException`](shapes-1.md#validationexception)

## Notes

- Source: https://github.com/aws/api-models-aws/blob/5f67801665323ce243c208079783ed895324e99a/models/billingconductor/service/2021-07-30/billingconductor-2021-07-30.json (api-models-aws commit `5f67801665323ce243c208079783ed895324e99a`, 2026-11-30). Generated from the Smithy JSON AST; descriptions are the model's `smithy.api#documentation` converted from HTML (paragraphs and list items joined with `<br>`).
- Source: https://docs.aws.amazon.com/service-authorization/latest/reference/list_billingconductor.html (Service Authorization Reference, retrieved 2026-12-01 as the Markdown twin https://docs.aws.amazon.com/service-authorization/latest/reference/full.md; CC BY-SA 4.0). IAM actions are the "IAM action" entries of the operation in the section "API operations defined by ..."; "not listed" means the documentation does not map the operation. "Also named in the description" lists permissions that the operation's own description names but the reference does not map to it.
- Source: https://github.com/boto/botocore/blob/ba3471b9469e977642d72aea8df476b4dd26b2d1/botocore/data/billingconductor/2021-07-30/service-2.json (botocore 1.44.15: tag object `5fcd9d76a0711fdd02f93b0a402971921fdc2d9d`, commit `ba3471b9469e977642d72aea8df476b4dd26b2d1`; Apache-2.0). boto3 method names are botocore's `xform_name(operation, "_")` for operations present in that file.
- Not published: none for this service. The Service Authorization Reference JSON is used only for a local cross-check (it states no license); it maps no operation that the documentation leaves unmapped.
- Source: https://docs.aws.amazon.com/cli/latest/reference/billingconductor/index.html (AWS CLI v2 command reference 2.42.7, retrieved 2026-12-01). CLI commands are shown only when the reference lists them.

## Related

- [README](README.md)
