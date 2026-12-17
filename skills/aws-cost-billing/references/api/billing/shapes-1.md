---
source: https://github.com/aws/api-models-aws/blob/5f67801665323ce243c208079783ed895324e99a/models/billing/service/2023-09-07/billing-2023-09-07.json
---

# AWS Billing data types (billing)

## Signature / Usage

Structures, unions, enums and errors referenced by the operations of `billing`.

Snippet taken from https://github.com/aws/api-models-aws/blob/5f67801665323ce243c208079783ed895324e99a/models/billing/service/2023-09-07/billing-2023-09-07.json#L1951-L1961 (shape `BillingFeatureFilterName`, lines 1951-1961 of the model file, verbatim):

```json
    "com.amazonaws.billing#BillingFeatureFilterName": {
      "type": "enum",
      "members": {
        "PREFERENCE_KEY": {
          "target": "smithy.api#Unit",
          "traits": {
            "smithy.api#enumValue": "PREFERENCE_KEY"
          }
        }
      }
    },
```

## Options / Props

### AccessDeniedException

- Kind: structure (error, client, HTTP 403)
- You don't have sufficient access to perform this action.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `message` | string | yes | length ..1024 |  |

### ActiveTimeRange

- Kind: structure
- A time range with a start and end time.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `activeAfterInclusive` | timestamp | yes |  | The inclusive time range start date. |
| `activeBeforeInclusive` | timestamp | yes |  | The inclusive time range end date. |

### AdditionalCharge

- Kind: structure
- An additional charge applied to an Enterprise Support contract.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `description` | string | yes |  | A description of the additional charge. |
| `amount` | string | no |  | The charge amount. |
| `chargeType` | string | no |  | The type of additional charge. |

### AdditionalRecipient

- Kind: structure
- A recipient copied as a viewer on the executive approval request, in addition to the approver.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `email` | string | yes | length 3..256; pattern `^[A-Za-z0-9._%+\-]+@[A-Za-z0-9.\-]+\.[A-Za-z]{2,}$`; sensitive | The email address of the recipient. This value is 3–256 characters and must be a valid email address. |

### Amount

- Kind: structure
- A monetary amount with a currency code. Used throughout the Billing API to represent credit balances, allocations, and adjustments.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `currencyCode` | string | yes | pattern `^[A-Z]{3}$` | The ISO 4217 currency code for the amount (for example, `USD`). |
| `currencyAmount` | string | yes | pattern `^[0-9]+(.[0-9]+)$` | The amount as a decimal string (for example, `"743.21"`). Negative values represent credits that reduce a bill. |

### ApplicationType

- Kind: enum

| Value | Description |
|---|---|
| `BEFORE_CROSS_SERVICE_DISCOUNTS` |  |
| `AFTER_DISCOUNTS` |  |

### ApproverDetails

- Kind: structure
- Information about the executive approver who signs off on an investment attestation.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `name` | string | yes | length 1..256; sensitive | The name of the approver as it appears on the contract. This value can be up to 256 characters. |
| `title` | string | yes | length 1..256; sensitive | The title of the approver, such as `Chief Financial Officer`. This value can be up to 256 characters. |
| `email` | string | yes | length 3..256; pattern `^[A-Za-z0-9._%+\-]+@[A-Za-z0-9.\-]+\.[A-Za-z]{2,}$`; sensitive | The email address of the approver. This value is 3–256 characters and must be a valid email address. |

### AssociationStatus

- Kind: enum
- Indicates whether a contract is associated with your account. A value of `ASSOCIATED` indicates that the contract is associated with your account. A value of `NOT_ASSOCIATED` indicates that the contract is not associated with your account.

| Value | Description |
|---|---|
| `ASSOCIATED` |  |
| `NOT_ASSOCIATED` |  |

### AttestationDetails

- Kind: structure
- The details of an investment attestation submission, including the value being attested and how the resulting investment is distributed.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `attestationValue` | [AttestationValue](shapes-1.md#attestationvalue) | yes |  | The value being attested, expressed as either a monetary amount or one or more quantities. Exactly one form is set. |
| `investmentDistributions` | list<[InvestmentDistribution](shapes-1.md#investmentdistribution)> | no | length ..200 | The distribution of the resulting investment across the eligible investment accounts on the contract. If you omit this value, the full investment is allocated to the single eligible investment account on the contract. This value is required when multiple investment accounts are eligible. When you provide this value, the sum of all distributions must equal the resulting monetary investment value (the attested amount, or the value computed from the attested quantities using the investment multipliers). The list contains at most 200 distributions. |

### AttestationQuantity

- Kind: structure
- A quantity-based attestation value, such as a count of workloads migrated.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `attestationVolume` | string | yes | length 1..1000; pattern `^[0-9]+(\.[0-9]+)?$` | The number of units being attested, expressed as a decimal string to preserve precision. The value is digits with an optional decimal point and is 1–1000 characters. |
| `attestationUnit` | string | yes | length 1..1000 | The unit of the attestation, such as `workloads migrated`. This value is 1–1000 characters. |

### AttestationValue

- Kind: union
- The value being attested. This is a union in which exactly one member is set. Set `attestationAmount` to attest a monetary amount directly, or set `attestationQuantities` to attest one or more quantities that are converted to a value using the investment's multipliers.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `attestationAmount` | [Amount](shapes-1.md#amount) | no |  | The value attested as a monetary amount. This form is valid only when the investment has no multiplier. |
| `attestationQuantities` | list<[AttestationQuantity](shapes-1.md#attestationquantity)> | no | length ..50 | The value attested as one or more quantities, each with its own unit. The list contains at most 50 quantities. |

### BillingDomain

- Kind: enum
- The billing domain for a billing view segment. The following values are valid:<br>- `PRO_FORMA` - Data shaped by Billing Conductor that doesn't reflect the final charges owed to Amazon Web Services.<br>- `BILLABLE` - Data that represents the final charges owed to Amazon Web Services.

| Value | Description |
|---|---|
| `BILLABLE` |  |
| `PRO_FORMA` |  |

### BillingFeature

- Kind: enum

| Value | Description |
|---|---|
| `RI_SHARING` |  |
| `RI_SHARING_HISTORY` |  |
| `CREDIT_SHARING` |  |
| `CREDIT_SHARING_HISTORY` |  |
| `CREDIT_LEVEL_SHARING` |  |
| `BILLING_ALERTS` |  |
| `CREDIT_PREFERENCE_OPTIONS` |  |
| `BENEFIT_LEVEL_SHARING` |  |

### BillingFeatureFilter

- Kind: structure
- A filter that narrows the set of preferences returned by `GetBillingPreferences`.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `name` | [BillingFeatureFilterName](shapes-1.md#billingfeaturefiltername) | no |  | The filter name. Currently the only supported value is `PREFERENCE_KEY`. |
| `value` | list<string> | no | length 1..10 | The filter values to match. For `PREFERENCE_KEY`, supply 1 to 10 preference key values to match. |

### BillingFeatureFilterName

- Kind: enum

| Value | Description |
|---|---|
| `PREFERENCE_KEY` |  |

### BillingPeriod

- Kind: structure
- A specific billing period identified by year and month.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `year` | integer | yes | range 2005..2120 | The four-digit year of the billing period. |
| `month` | integer | yes | range 1..12 | The month of the billing period as an integer between 1 and 12. |

### BillingPreferenceForKey

- Kind: structure
- A single key/value entry used to update a billing preference.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `key` | string | yes | length 1..2148; pattern `^[-a-zA-Z0-9_\/\*: ]+$` | The preference key. Format depends on the feature being updated. |
| `value` | [PreferenceValue](shapes-1.md#preferencevalue) | yes |  | The preference value. Valid values: `ENABLED` or `DISABLED`. |

### BillingPreferenceSummary

- Kind: structure
- A single billing preference entry returned by `GetBillingPreferences`.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `feature` | [BillingFeature](shapes-1.md#billingfeature) | yes |  | The feature this preference belongs to. |
| `key` | string | yes | length 1..2148; pattern `^[-a-zA-Z0-9_\/\*: ]+$` | The preference key. Format depends on the feature. |
| `value` | [PreferenceValue](shapes-1.md#preferencevalue) | yes |  | The preference value. Valid values: `ENABLED` or `DISABLED`. |
| `accountName` | string | no | length 1..50 | The display name of the account. Populated together with `accountId`; `null` otherwise. |
| `accountId` | string | no | pattern `^[0-9]{12}$` | The associated Amazon Web Services account ID. Populated for account-list keys; `null` otherwise. |
| `billingPeriod` | [BillingPeriod](shapes-1.md#billingperiod) | no |  | The billing period associated with the preference change. Populated only for the history features `RI_SHARING_HISTORY` and `CREDIT_SHARING_HISTORY`. |

### BillingViewElement

- Kind: structure
- The metadata associated to the billing view.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `arn` | string | no | pattern `^arn:aws[a-z-]*:(billing)::[0-9]{12}:billingview/[a-zA-Z0-9/:_\+=\.\-@]{0,75}[a-zA-Z0-9]$` | The Amazon Resource Name (ARN) that can be used to uniquely identify the billing view. |
| `name` | string | no | length 1..128; pattern `^[ a-zA-Z0-9_\+=\.\-@]+$`; sensitive | The account name of the billing view. |
| `description` | string | no | length 0..1024; pattern `^([ a-zA-Z0-9_\+=\.\-@]+)?$`; sensitive | The description of the billing view. |
| `billingViewType` | [BillingViewType](shapes-1.md#billingviewtype) | no |  | The type of billing view. The following values are valid:<br>- `PRIMARY` - The billing view that contains all cost management data associated with an account.<br>- `CUSTOM` - A billing view that a customer creates from one or more source views.<br>- `BILLING_GROUP` - The billing view for an Billing Conductor billing group.<br>- `BILLING_TRANSFER` - The billing view for the billing data that a bill transfer account is financially responsible for.<br>- `BILLING_TRANSFER_SHOWBACK` - The billing view for billing data configured for showback or chargeback purposes. |
| `ownerAccountId` | string | no | pattern `^[0-9]{12}$` | The account owner of the billing view. |
| `sourceAccountId` | string | no | pattern `^[0-9]{12}$` | The Amazon Web Services account ID that owns the source billing view, if this is a derived billing view. |
| `dataFilterExpression` | [Expression](shapes-1.md#expression) | no |  | See [Expression](https://docs.aws.amazon.com/aws-cost-management/latest/APIReference/API_billing_Expression.html). Billing view only supports `LINKED_ACCOUNT`, `Tags`, and `CostCategories`. |
| `createdAt` | timestamp | no |  | The time when the billing view was created. |
| `updatedAt` | timestamp | no |  | The time when the billing view was last updated. |
| `derivedViewCount` | integer | no |  | The number of billing views that use this billing view as a source. |
| `sourceViewCount` | integer | no |  | The number of source views associated with this billing view. |
| `viewDefinitionLastUpdatedAt` | timestamp | no |  | The timestamp of when the billing view definition was last updated. |
| `healthStatus` | [BillingViewHealthStatus](shapes-1.md#billingviewhealthstatus) | no |  | The current health status of the billing view. |

### BillingViewHealthStatus

- Kind: structure
- Represents the health status of a billing view, including a status code and optional reasons for the status.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `statusCode` | [BillingViewStatus](shapes-1.md#billingviewstatus) | no |  | The current health status code of the billing view. |
| `statusReasons` | list<[BillingViewStatusReason](shapes-1.md#billingviewstatusreason)> | no |  | A list of reasons explaining the current health status, if applicable. |

### BillingViewHealthStatusException

- Kind: structure (error, client, HTTP 400)
- Exception thrown when a billing view's health status prevents an operation from being performed. This may occur if the billing view is in a state other than `HEALTHY`.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `message` | string | yes | length ..1024 |  |

### BillingViewListElement

- Kind: structure
- A representation of a billing view.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `arn` | string | no | pattern `^arn:aws[a-z-]*:(billing)::[0-9]{12}:billingview/[a-zA-Z0-9/:_\+=\.\-@]{0,75}[a-zA-Z0-9]$` | The Amazon Resource Name (ARN) that can be used to uniquely identify the billing view. |
| `name` | string | no | length 1..128; pattern `^[ a-zA-Z0-9_\+=\.\-@]+$`; sensitive | A list of names of the Billing view. |
| `description` | string | no | length 0..1024; pattern `^([ a-zA-Z0-9_\+=\.\-@]+)?$`; sensitive | The description of the billing view. |
| `ownerAccountId` | string | no | pattern `^[0-9]{12}$` | The list of owners of the Billing view. |
| `sourceAccountId` | string | no | pattern `^[0-9]{12}$` | The Amazon Web Services account ID that owns the source billing view, if this is a derived billing view. |
| `billingViewType` | [BillingViewType](shapes-1.md#billingviewtype) | no |  | The type of billing view. The following values are valid:<br>- `PRIMARY` - The billing view that contains all cost management data associated with an account.<br>- `CUSTOM` - A billing view that a customer creates from one or more source views.<br>- `BILLING_GROUP` - The billing view for an Billing Conductor billing group.<br>- `BILLING_TRANSFER` - The billing view for the billing data that a bill transfer account is financially responsible for.<br>- `BILLING_TRANSFER_SHOWBACK` - The billing view for billing data configured for showback or chargeback purposes. |
| `healthStatus` | [BillingViewHealthStatus](shapes-1.md#billingviewhealthstatus) | no |  | The current health status of the billing view. |

### BillingViewSegmentTimeRange

- Kind: structure
- Specifies a time range with an inclusive begin date and an exclusive end date.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `beginDateInclusive` | timestamp | no |  | The inclusive start of the time range. This value can't be in the future. |
| `endDateExclusive` | timestamp | no |  | The exclusive end of the time range. This value must be after `beginDateInclusive`. |

### BillingViewSegmentsListElement

- Kind: structure
- A billing view segment. A segment represents a time range during which the billing domain and account relationships for a billing view remained unchanged.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `domain` | [BillingDomain](shapes-1.md#billingdomain) | no |  | The billing domain for this segment. The following values are valid:<br>- `PRO_FORMA` - Data shaped by Billing Conductor that doesn't reflect the final charges owed to Amazon Web Services.<br>- `BILLABLE` - Data that represents the final charges owed to Amazon Web Services. |
| `timeRange` | [BillingViewSegmentTimeRange](shapes-1.md#billingviewsegmenttimerange) | no |  | The time range during which this segment is effective. |
| `billingTransferAccountId` | string | no | pattern `^[0-9]{12}$` | The billing transfer account ID. The response includes this field only when the caller is a billing transfer source account. The response omits this field for billing group billing views. |
| `managementAccountId` | string | no | pattern `^[0-9]{12}$` | The management account ID of the organization. The response includes this field for organization member accounts. |
| `billingGroupPrimaryAccountId` | string | no | pattern `^[0-9]{12}$` | The billing group primary account ID. The response includes this field for billing group members. Compare this value to your own account ID to determine whether you are the primary account. |

### BillingViewStatus

- Kind: enum

| Value | Description |
|---|---|
| `HEALTHY` |  |
| `UNHEALTHY` |  |
| `CREATING` |  |
| `UPDATING` |  |

### BillingViewStatusReason

- Kind: enum

| Value | Description |
|---|---|
| `SOURCE_VIEW_UNHEALTHY` |  |
| `SOURCE_VIEW_UPDATING` |  |
| `SOURCE_VIEW_ACCESS_DENIED` |  |
| `SOURCE_VIEW_NOT_FOUND` |  |
| `CYCLIC_DEPENDENCY` |  |
| `SOURCE_VIEW_DEPTH_EXCEEDED` |  |
| `AGGREGATE_SOURCE` |  |
| `VIEW_OWNER_NOT_MANAGEMENT_ACCOUNT` |  |

### BillingViewType

- Kind: enum

| Value | Description |
|---|---|
| `PRIMARY` |  |
| `BILLING_GROUP` |  |
| `CUSTOM` |  |
| `BILLING_TRANSFER` |  |
| `BILLING_TRANSFER_SHOWBACK` |  |

### BusinessSupportAccountCharge

- Kind: structure
- Business Support charges for a linked account.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `accountId` | string | yes | pattern `^[0-9]{12}$` | The linked account ID. |
| `supportPlanName` | string | yes |  | The Support plan name for this account. Valid values: `AWSSupportBusiness` (Business Support plan), `AWSSupportDeveloper` (Developer Support plan), `AWSSupportEssential` (Basic Support plan). |
| `totalCharge` | string | yes |  | The total Business Support charge amount for this account in the billing month. |
| `totalUsageBasis` | string | yes |  | The total Support-eligible spend used as the basis for calculating the Business Support charge for this account. |
| `tierCharges` | list<[BusinessSupportTierCharge](shapes-1.md#businesssupporttiercharge)> | no | length ..20 | The tier-level charges that make up the total Business Support charge for this account. Each tier represents a spend range with its own rate. |
| `supportDiscount` | [BusinessSupportDiscount](shapes-1.md#businesssupportdiscount) | no |  | The discount applied to the Business Support charge for this account, if any. This field is absent when no discount applies. |
| `supportEligibleSpendByService` | list<[BusinessSupportServiceSpend](shapes-1.md#businesssupportservicespend)> | no | length ..50 | The Support-eligible spend broken down by contributing service for this account. |

### BusinessSupportDiscount

- Kind: structure
- A discount applied to a Business Support account charge, including the discount amount, percentage, type, and source.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `discountAmount` | string | no |  | The discount amount applied to the Business Support charge. This value is negative, representing a reduction in the charge. |
| `discountPercentage` | string | no |  | The discount percentage applied to the Business Support charge, expressed as a decimal (for example, `0.12` for a 12% discount). |
| `discountType` | string | no |  | The type of discount applied. Valid values: `Distributor_Discount` (a discount applied through a distributor arrangement), `SPP_Discount` (a discount applied through the Solution Provider Program). |
| `discountSource` | string | no |  | The source or program through which the discount was applied. |

### BusinessSupportServiceSpend

- Kind: structure
- A service-level spend entry contributing to Business Support eligible spend.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `contributingService` | string | yes |  | The name of the Amazon Web Services service contributing to the Support-eligible spend. |
| `itemType` | string | yes |  | The type of the line item. Valid values: `Usage`. |
| `description` | string | no |  | A human-readable description of the service spend entry. |
| `chargeAmount` | string | yes |  | The Support-eligible spend amount for this service. |
| `currency` | string | yes |  | The ISO 4217 currency code for the charge amount (for example, `USD`). |

### BusinessSupportSubscriptionContract

- Kind: structure
- A Business Support subscription contract for an account.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `accountId` | string | yes | pattern `^[0-9]{12}$` | The account ID associated with this subscription contract. |
| `planName` | string | yes |  | The name of the Support plan for this subscription contract. Valid values: `AWSSupportBusiness` (Business Support plan), `AWSSupportDeveloper` (Developer Support plan), `AWSSupportEssential` (Basic Support plan). |
| `contractStartDate` | timestamp | yes |  | The start date of the subscription contract. |
| `contractEndDate` | timestamp | yes |  | The end date of the subscription contract. |

### BusinessSupportTierCharge

- Kind: structure
- A tier-level charge within a Business Support pricing plan. Business Support uses tiered pricing where different percentage rates apply to different ranges of Support-eligible spend.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `tierDescription` | string | yes |  | A human-readable description of the pricing tier, including the spend range and percentage rate applied. |
| `tierRate` | string | yes |  | The percentage rate applied to Support-eligible spend within this pricing tier. |
| `usageSlice` | string | yes |  | The amount of Support-eligible spend that falls within this pricing tier. |
| `tierCharge` | string | yes |  | The Business Support charge amount calculated for this pricing tier. |
| `chargePeriodStartDate` | timestamp | no |  | The start date of the charge period for this tier charge. |
| `chargePeriodEndDate` | timestamp | no |  | The end date of the charge period for this tier charge. |

### ChargeAccount

- Kind: structure
- An account that is charged all or a portion of the total Support charge and the percentage of the charge allocated to it.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `accountId` | string | yes | pattern `^[0-9]{12}$` | The account ID. |
| `chargePercentage` | string | yes |  | The percentage of the total Support charge allocated to this account. This is 0.0 when supportAllocationMethod = Proportional. |

### ChildCredit

- Kind: structure
- A new credit that a split created.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `creditId` | string | no | length 1..32; pattern `^[0-9]+$` | The ID of the new credit. A dry run omits this field. |
| `amount` | string | yes | length 1..32; pattern `^[0-9]{1,25}(\.[0-9]{1,6})?$` | The amount of the new credit. |

### ConflictException

- Kind: structure (error, client, HTTP 409)
- The requested operation would cause a conflict with the current state of a service resource associated with the request. Resolve the conflict before retrying this request.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `message` | string | yes | length ..1024 |  |
| `resourceId` | string | yes | length 1..1024 | The identifier for the service resource associated with the request. |
| `resourceType` | string | yes | length 1..1024 | The type of resource associated with the request. |

### ContractAccount

- Kind: structure
- An account that is covered by the Enterprise Support contract.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `accountId` | string | yes | pattern `^[0-9]{12}$` | The account ID. |
| `isGdn` | boolean | yes |  | When true, Support charges are calculated on charges before private discounts. When false, they are calculated after private discounts. |

### ContractDetails

- Kind: union
- The details of a contract returned by `GetContractInformation`. This is a union in which exactly one member is set, corresponding to the contract type. For a private pricing addendum, the `privatePricingAddendum` member is set. Check which member is present to determine the contract type.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `privatePricingAddendum` | [PrivatePricingAddendum](shapes-1.md#privatepricingaddendum) | no |  | The details of a private pricing addendum contract. This member is set when the contract is a private pricing addendum. |

### ContractRestriction

- Kind: enum
- A restriction that limits the self-service actions you can take on a contract. A contract with no restrictions supports all self-service actions.

| Value | Description |
|---|---|
| `ATTESTATION_SELF_SERVICE_BLOCKED` |  |

### ContractSummary

- Kind: structure
- A summary of a private pricing contract visible to your account. `ListContracts` returns these summaries.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `contractArn` | string | yes | length 1..500; pattern `^arn:aws[a-z-]*:billing::[0-9]{12}:contract/[a-zA-Z0-9_\+=\.\@-]{0,70}[a-zA-Z0-9]$` | The Amazon Resource Name (ARN) of the contract. Pass this value to operations such as `GetContractInformation`, `ListContractualInvestmentSummaries`, and `AssociateContract`. |
| `contractTerm` | [Interval](shapes-1.md#interval) | yes |  | The contract term period of the contract, expressed as an interval with an inclusive start date and an inclusive end date. |
| `contractType` | [ContractType](shapes-1.md#contracttype) | no |  | The classification of the contract. Valid values are `Cross-Service`, `Service-Specific`, and `Other`. `Cross-Service` applies across multiple Amazon Web Services services. `Service-Specific` applies to a specific Amazon Web Services service. `Other` applies to other arrangements. |
| `associationStatus` | [AssociationStatus](shapes-1.md#associationstatus) | yes |  | Indicates whether the contract is currently associated with your account. Valid values are `ASSOCIATED` and `NOT_ASSOCIATED`. `ASSOCIATED` means the contract is associated with your account. `NOT_ASSOCIATED` means the contract is not associated with your account. |
| `lastUpdatedAt` | timestamp | no |  | The time when the contract was last associated with your account. |

### ContractType

- Kind: enum
- The classification of a private pricing contract. A value of `Cross-Service` indicates that the contract terms apply across multiple Amazon Web Services services. A value of `Service-Specific` indicates that the contract terms apply to a specific Amazon Web Services service. A value of `Other` indicates that the contract terms apply to other arrangements.

| Value | Description |
|---|---|
| `Cross-Service` |  |
| `Service-Specific` |  |
| `Other` |  |

### CostCategoryValues

- Kind: structure
- The Cost Categories values used for filtering the costs.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `key` | string | yes | length 1..50; pattern `^(?! )[\p{L}\p{N}\p{Z}-_]*(?<! )$` | The unique name of the Cost Category. |
| `values` | list<string> | yes | length 1..200 | The specific value of the Cost Category. |

### CreditAllocationHistoryEntry

- Kind: structure
- A single entry in the credit allocation history, representing how a credit was applied to a specific service during a billing month.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `creditId` | string | yes | length 1..32; pattern `^[0-9]+$` | The identifier of the credit that was applied. |
| `creditAmount` | [Amount](shapes-1.md#amount) | yes |  | The amount of credit applied. Negative values represent credits that reduced the bill. |
| `description` | string | no |  | A human-readable description of the credit allocation. |
| `accountId` | string | yes | pattern `^[0-9]{12}$` | The Amazon Web Services account the credit was applied to. |
| `appliedServiceName` | string | yes |  | The Amazon Web Services service the credit was applied to. |
| `billingMonth` | string | yes | length 1..7 | The billing month of the application in `YYYY-MM` format. |
| `isEstimatedBill` | boolean | yes |  | `true` when the entry was applied to an in-flight bill that has not yet been finalized. |

### CreditData

- Kind: structure
- Detailed information about an Amazon Web Services credit, including its identifier, type, monetary amounts, applicable products, sharing configuration, and current enabled status.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `creditId` | string | yes | length 1..32; pattern `^[0-9]+$` | The unique identifier for the credit. |
| `accountId` | string | yes | pattern `^[0-9]{12}$` | The Amazon Web Services account ID that owns the credit. |
| `creditType` | string | yes |  | The type of credit. Examples: `Promotion`, `Refund`, `TrueUp`. |
| `initialAmount` | [Amount](shapes-1.md#amount) | yes |  | The initial amount of the credit when it was issued. |
| `remainingAmount` | [Amount](shapes-1.md#amount) | yes |  | The unused balance of the credit. |
| `estimatedAmount` | [Amount](shapes-1.md#amount) | no |  | The estimated remaining balance, including in-flight (open) bills that have not yet been finalized. |
| `applicableProductNames` | list<string> | no | length ..1000 | The names of Amazon Web Services services this credit applies to. |
| `description` | string | yes |  | A human-readable description of the credit. |
| `startDate` | timestamp | yes |  | The date the credit becomes valid, as Unix epoch seconds. |
| `endDate` | timestamp | no |  | The date the credit expires, as Unix epoch seconds. |
| `exhaustDate` | timestamp | no |  | The date the credit balance reached zero, as Unix epoch seconds. |
| `applicationType` | [ApplicationType](shapes-1.md#applicationtype) | no |  | When the credit is applied during bill computation. Valid values: `BEFORE_CROSS_SERVICE_DISCOUNTS`, `AFTER_DISCOUNTS`. |
| `shareableAccounts` | list<string> | no |  | The Amazon Web Services account IDs entitled to apply this credit. |
| `accountHasCreditSharingEnabled` | boolean | no |  | Whether the owning account has account-level credit sharing turned on. |
| `creditConsoleVisibility` | string | no |  | The display configuration for the credit in the Amazon Web Services Billing console. |
| `creditSharingType` | [CreditSharingType](shapes-1.md#creditsharingtype) | no |  | The sharing configuration for the credit. Valid values: `DEFAULT`, `DISABLED`, `CUSTOM`, `COST_CATEGORY_RULE`. |
| `costCategoryArn` | string | no |  | The Amazon Resource Name (ARN) of the Cost Category controlling the credit's sharing scope. Present only when `creditSharingType` is `COST_CATEGORY_RULE`. |
| `ruleName` | string | no |  | The rule name within the Cost Category. Present only when `creditSharingType` is `COST_CATEGORY_RULE`. |
| `creditStatus` | [CreditStatus](shapes-1.md#creditstatus) | no |  | Whether the credit participates in billing runs. Valid values: `ENABLED`, `DISABLED`. |
| `purchaseTypeApplications` | list<string> | no | length ..50 | Restricts which purchase types this credit applies to. When `null` or omitted, the credit applies to all purchase types. |

### CreditSharingType

- Kind: enum

| Value | Description |
|---|---|
| `DEFAULT` |  |
| `DISABLED` |  |
| `CUSTOM` |  |
| `COST_CATEGORY_RULE` |  |

### CreditStatus

- Kind: enum

| Value | Description |
|---|---|
| `ENABLED` |  |
| `DISABLED` |  |

### Dimension

- Kind: enum

| Value | Description |
|---|---|
| `LINKED_ACCOUNT` |  |

### DimensionValues

- Kind: structure
- The metadata that you can use to filter and group your results.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `key` | [Dimension](shapes-1.md#dimension) | yes |  | The names of the metadata types that you can use to filter and group your results. |
| `values` | list<string> | yes | length 1..200 | The metadata values that you can use to filter and group your results. |

### EnterpriseSupportTimePeriod

- Kind: structure
- A time period for Enterprise Support billing.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `beginDate` | timestamp | yes |  | The begin date of the time period. |
| `endDate` | timestamp | no |  | The end date of the time period. |

### Expression

- Kind: structure
- See [Expression](https://docs.aws.amazon.com/aws-cost-management/latest/APIReference/API_billing_Expression.html). Billing view only supports `LINKED_ACCOUNT`, `Tags`, and `CostCategories`.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `dimensions` | [DimensionValues](shapes-1.md#dimensionvalues) | no |  | The specific `Dimension` to use for `Expression`. |
| `tags` | [TagValues](shapes-1.md#tagvalues) | no |  | The specific `Tag` to use for `Expression`. |
| `costCategories` | [CostCategoryValues](shapes-1.md#costcategoryvalues) | no |  | The filter that's based on `CostCategory` values. |
| `timeRange` | [TimeRange](shapes-1.md#timerange) | no |  | Specifies a time range filter for the billing view data. |

### InternalServerException

- Kind: structure (error, server, HTTP 500)
- The request processing failed because of an unknown error, exception, or failure.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `message` | string | yes | length ..1024 |  |

### Interval

- Kind: structure
- A time period bounded by an inclusive start date and an inclusive end date.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `startDateInclusive` | timestamp | yes |  | The start date of the interval. This date is included in the interval. |
| `endDateInclusive` | timestamp | yes |  | The end date of the interval. This date is included in the interval. |

### Investment

- Kind: union
- An investment within an investment summary. This is a union in which exactly one member is set. The `milestoneBasedInvestment` member represents a fixed, scheduled investment. The `outcomeBasedInvestment` member represents an attestable investment awarded upon completion of a defined outcome. Check which member is present to determine the investment type.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `milestoneBasedInvestment` | [MilestoneBasedInvestment](shapes-1.md#milestonebasedinvestment) | no |  | An investment with a fixed value that is disbursed on a schedule. This member is set for a milestone-based investment and corresponds to the `MILESTONE_BASED` investment type. |
| `outcomeBasedInvestment` | [OutcomeBasedInvestment](shapes-1.md#outcomebasedinvestment) | no |  | An investment that is awarded upon completion of a defined outcome. This member is set for an outcome-based (attestable) investment and corresponds to the `OUTCOME_BASED` investment type. |

### InvestmentAttestation

- Kind: structure
- A summary of a submitted investment attestation, as returned by `ListContractualInvestmentAttestations`.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `attestationId` | string | yes | length 1..36; pattern `^[a-zA-Z0-9_\-]+$` | The identifier of the attestation. This value is returned by `CreateContractualInvestmentAttestation` and is used to cancel the attestation with `CancelContractualInvestmentAttestation`. This value is 1–36 characters. |
| `investmentName` | string | yes | length 1..400 | The name of the investment summary that contains the attested outcome. This value is 1–400 characters. |
| `outcomeDescription` | string | yes | length 1..2048 | The description of the attested outcome. This value is 1–2048 characters. |
| `investmentSummaryId` | string | yes | length 1..36; pattern `^[a-zA-Z0-9_\-]+$` | The identifier of the investment summary that was attested, as returned by `ListContractualInvestmentSummaries`. |
| `investmentId` | string | yes | length 1..36; pattern `^[a-zA-Z0-9_\-]+$` | The identifier of the investment that was attested, as returned by `ListContractualInvestments`. |
| `attestedAt` | timestamp | yes |  | The date on which the attestation was submitted. |
| `updatedAt` | timestamp | yes |  | The date on which the attestation was last updated. |
| `attestationStatus` | [InvestmentAttestationStatus](shapes-1.md#investmentattestationstatus) | yes |  | The current status of the attestation. Valid values are `PENDING_REVIEW`, `PENDING_C_LEVEL_APPROVAL`, `PENDING_CANCELLATION`, `REJECTED`, `CANCELLED`, and `DISBURSED`. The values `DISBURSED`, `REJECTED`, and `CANCELLED` are terminal. The other values indicate the attestation is still in progress. |
| `investmentDisbursedAt` | timestamp | no |  | The start date on which the investment is disbursed to the investment accounts. This is not the same as the time of disbursement, but reflects the date you submitted with the attestation. |
| `attestedValue` | [Amount](shapes-1.md#amount) | no |  | The monetary value attested. |
| `investmentDistributions` | list<[InvestmentDistribution](shapes-1.md#investmentdistribution)> | no | length ..200 | The distribution of the attested investment across the eligible investment accounts. The list contains at most 200 distributions. |
| `rejectionReasons` | list<string> | no | length ..30 | The reasons the attestation was rejected. This value is present only when `attestationStatus` is `REJECTED`. The list contains at most 30 reasons. |
| `isCancellable` | boolean | no |  | Indicates whether the attestation can be canceled with `CancelContractualInvestmentAttestation`. |

### InvestmentAttestationStatus

- Kind: enum
- The current state of a submitted investment attestation in its lifecycle. Valid values are `PENDING_REVIEW`, `PENDING_C_LEVEL_APPROVAL`, `PENDING_CANCELLATION`, `REJECTED`, `CANCELLED`, and `DISBURSED`. The values `DISBURSED`, `REJECTED`, and `CANCELLED` are terminal. The values `PENDING_REVIEW`, `PENDING_C_LEVEL_APPROVAL`, and `PENDING_CANCELLATION` indicate the attestation is still in progress.

| Value | Description |
|---|---|
| `PENDING_REVIEW` |  |
| `PENDING_C_LEVEL_APPROVAL` |  |
| `PENDING_CANCELLATION` |  |
| `REJECTED` |  |
| `CANCELLED` |  |
| `DISBURSED` |  |

### InvestmentDistribution

- Kind: structure
- An allocation of an investment disbursement to a specific recipient account. The account is the target account that receives the investment, not your account.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `accountId` | string | yes | pattern `^[0-9]{12}$` | The recipient Amazon Web Services account ID that receives this portion of the investment. This must be one of the eligible investment accounts on the contract. |
| `investmentAmount` | [Amount](shapes-1.md#amount) | yes |  | The monetary value allocated to the recipient account. |

### InvestmentMultiplier

- Kind: structure
- A multiplier used to convert attestation input into an investment value.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `value` | string | yes | length 1..1000; pattern `^[0-9]+(\.[0-9]+)?$` | The multiplier value, expressed as a decimal string to preserve precision. The value is digits with an optional decimal point and is 1–1000 characters. The terms of the contract define this value. |
| `investmentAttestationInputUnit` | string | yes | length 1..1000 | The unit of the attestation input that the multiplier applies to, such as `workloads migrated`. This value is 1–1000 characters. The terms of the contract define this value. |
| `multiplierType` | [MultiplierType](shapes-1.md#multipliertype) | yes |  | The type of the multiplier. A value of `PERCENTAGE` applies a percentage of a value. A value of `CURRENCY_AMOUNT` applies a currency amount per unit of attestation input. The terms of the contract define this value. |

### InvestmentRestriction

- Kind: structure
- A restriction that caps the value that can be disbursed for an investment. The cap applies for each attestation window.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `amount` | [Amount](shapes-1.md#amount) | yes |  | The maximum monetary amount allowed under the restriction. |

### InvestmentSummary

- Kind: structure
- Detailed information about an investment summary within a contract or a private pricing addendum.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `investmentSummaryId` | string | yes | length 1..36; pattern `^[a-zA-Z0-9_\-]+$` | The identifier of the investment summary. Pass this value to `ListContractualInvestments` to list the investments within the summary, and to `CreateContractualInvestmentAttestation` to attest an investment. This value is 1–36 characters. |
| `investmentName` | string | yes | length 1..400 | The name of the investment summary, used to reference the investment against a term in the physical contract. This value is 1–400 characters. |
| `investmentType` | [InvestmentType](shapes-1.md#investmenttype) | yes |  | The type of the investment summary. Valid values are `MILESTONE_BASED` and `OUTCOME_BASED`. `OUTCOME_BASED` investments can be attested to, upon completion of outcomes. `MILESTONE_BASED` are automatically triggered by Amazon Web Services, based on the time schedule in the contract. |
| `maxAllowedInvestmentDisbursementValue` | [Amount](shapes-1.md#amount) | no |  | The maximum monetary value that can be disbursed against the investment summary, inclusive of all outcomes combined under the summary. |

### InvestmentType

- Kind: enum
- The type of an investment summary. A value of `MILESTONE_BASED` indicates a fixed investment amount disbursed on a schedule. A value of `OUTCOME_BASED` indicates an investment awarded based on the completion of a defined outcome or milestone.

| Value | Description |
|---|---|
| `MILESTONE_BASED` |  |
| `OUTCOME_BASED` |  |

### LegalEntity

- Kind: structure
- A legal entity on a private pricing contract. It can be found on your contract's signature page.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `legalEntityName` | string | yes | length 1..256; sensitive | The name of the legal entity as it appears on the contract document. This value can be up to 256 characters. |

### LinkedAccountCharge

- Kind: structure
- Enterprise Support charges for a linked account.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `accountId` | string | yes | pattern `^[0-9]{12}$` | The linked account ID. |
| `payerAccountId` | string | yes | pattern `^[0-9]{12}$` | The payer account ID that is authorized to view Enterprise Support data for all accounts in its Support profile. |
| `accountType` | string | no |  | The type of account. |
| `billableSeconds` | long | yes |  | The number of billable seconds in the billing period based on when the account was subscribed to Enterprise Support. |
| `totalSeconds` | long | yes |  | The total number of seconds in the billing period. |
| `totalSupportEligibleSpend` | string | yes |  | The total support-eligible spend for this account. |
| `proratedTotalSupportEligibleSpend` | string | yes |  | The prorated total support-eligible spend based on when the account was subscribed to Enterprise Support. |
| `linkedTimePeriods` | list<[EnterpriseSupportTimePeriod](shapes-1.md#enterprisesupporttimeperiod)> | no | length ..500 | The time periods during which this account was linked. |
| `subscriptionTimePeriods` | list<[EnterpriseSupportTimePeriod](shapes-1.md#enterprisesupporttimeperiod)> | no | length ..500 | The subscription time periods for this account. |
| `totalSupportEligibleReservedInstanceSpend` | string | no |  | The total support-eligible Reserved Instance spend for this account. |
| `totalSupportEligibleSavingsPlanSpend` | string | no |  | The total support-eligible Savings Plan spend for this account. |
| `supportEligibleSpendByService` | list<[ServiceLevelAccountUsage](shapes-1.md#servicelevelaccountusage)> | no | length ..200 | The support-eligible spend broken down by service. |

### MilestoneBasedInvestment

- Kind: structure
- An investment with a fixed value that is disbursed on a schedule. This corresponds to the `MILESTONE_BASED` investment type.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `investmentId` | string | yes | length 1..36; pattern `^[a-zA-Z0-9_\-]+$` | The identifier of the investment, as returned by `ListContractualInvestments`. This value is 1–36 characters. |
| `investmentValue` | [Amount](shapes-1.md#amount) | yes |  | The total value of the investment, including its currency and amount. |
| `investmentDisbursedAt` | timestamp | yes |  | The date on which the investment is disbursed to the investment accounts. |

### MultiplierType

- Kind: enum
- The type of an investment multiplier. A value of `PERCENTAGE` applies a percentage of a value, expressed as a decimal string. A value of `CURRENCY_AMOUNT` applies a currency amount per unit of attestation input.

| Value | Description |
|---|---|
| `PERCENTAGE` |  |
| `CURRENCY_AMOUNT` |  |

### OutcomeBasedInvestment

- Kind: structure
- An investment that is awarded upon completion of a defined outcome. This corresponds to the `OUTCOME_BASED` investment type and is claimed through `CreateContractualInvestmentAttestation`.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `investmentId` | string | yes | length 1..36; pattern `^[a-zA-Z0-9_\-]+$` | The identifier of the investment, as returned by `ListContractualInvestments`. This value is 1–36 characters. |
| `outcomeDescription` | string | yes | length 1..2048 | The description of what must be completed to attest the outcome. This value is 1–2048 characters. |
| `attestationWindow` | [Interval](shapes-1.md#interval) | yes |  | The time window, expressed as an interval with inclusive start and end dates, during which outcomes can be attested to. |
| `investmentRestrictions` | list<[InvestmentRestriction](shapes-1.md#investmentrestriction)> | no | length ..10 | The restrictions that cap the value that can be disbursed for the investment. The list contains at most 10 restrictions. |
| `investmentMultipliers` | list<[InvestmentMultiplier](shapes-1.md#investmentmultiplier)> | no | length ..200 | The multipliers used to compute the investment value from the attestation input. The list contains at most 200 multipliers. Multipliers are derived from the terms of the private pricing contract. |
| `disbursedValue` | [Amount](shapes-1.md#amount) | yes |  | The total value already disbursed against the investment. This value can be distributed among the investment accounts distribution. |

### PreferenceValue

- Kind: enum

| Value | Description |
|---|---|
| `ENABLED` |  |
| `DISABLED` |  |

### PricingPlan

- Kind: structure
- A pricing plan for Enterprise Support billing.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `pricingPlanId` | string | no |  | The unique identifier for the pricing plan. |
| `name` | string | no |  | The name of the pricing plan. |
| `description` | string | no |  | A description of the pricing plan. |
| `startDate` | timestamp | no |  | The start date of the pricing plan. |
| `endDate` | timestamp | no |  | The end date of the pricing plan. |
| `planDiscountPercent` | string | no |  | The discount percentage applied by this pricing plan. |
| `discountAppliesToMinimumCharge` | boolean | no |  | Whether the discount applies to the minimum Support charge. |
| `minimumCharge` | string | no |  | The minimum Support charge amount for this pricing plan. |
| `tiered` | string | no |  | Whether the pricing plan uses tiered pricing. |
| `tiers` | list<[PricingPlanTier](shapes-1.md#pricingplantier)> | yes | length ..20 | The pricing tiers within this plan. |

### PricingPlanTier

- Kind: structure
- A tier within an Enterprise Support pricing plan.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `tierMinimum` | string | yes |  | The minimum spend threshold for this tier. |
| `tierMaximum` | string | no |  | The maximum spend threshold for this tier. |
| `baseCharge` | string | yes |  | The base charge for this tier. |
| `additionalPercentageOfAggregateCharges` | string | yes |  | The additional percentage applied to aggregate charges in this tier. |
| `aggregateChargesAdjustment` | string | yes |  | The adjustment applied to aggregate charges. |
| `incremental` | boolean | yes |  | Whether the tier charges are calculated incrementally. |
| `increment` | string | no |  | The increment amount for incremental tier calculations. |
| `incrementCharge` | string | no |  | The charge per increment. |

### PrivatePricingAddendum

- Kind: structure
- The details of a private pricing addendum contract.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `contractArn` | string | yes | length 1..500; pattern `^arn:aws[a-z-]*:billing::[0-9]{12}:contract/[a-zA-Z0-9_\+=\.\@-]{0,70}[a-zA-Z0-9]$` | The Amazon Resource Name (ARN) of the private pricing addendum. |
| `contractTerm` | [Interval](shapes-1.md#interval) | yes |  | The contract term period of the private pricing addendum, expressed as an interval with an inclusive start date and an inclusive end date. |
| `eligiblePayerAccounts` | list<string> | yes | length ..100 | The payer accounts that are eligible under the private pricing addendum. The list contains at most 100 account IDs. |
| `investmentAccounts` | list<string> | yes | length ..100 | The accounts that are eligible to receive investments under the private pricing addendum. An `InvestmentDistribution` must target one of these accounts. The list contains at most 100 account IDs. |
| `legalEntities` | list<[LegalEntity](shapes-1.md#legalentity)> | yes | length ..10 | The legal entities on the private pricing addendum. The list contains at most 10 legal entities. |
| `contractRestrictions` | list<[ContractRestriction](shapes-1.md#contractrestriction)> | no | length ..10 | The restrictions that limit the self-service actions you can take on the private pricing addendum. An empty or absent value indicates that no restrictions apply. The list contains at most 10 restrictions. |

### ResourceNotFoundException

- Kind: structure (error, client, HTTP 404)
- The specified ARN in the request doesn't exist.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `message` | string | yes | length ..1024 |  |
| `resourceId` | string | yes | length 1..1024 | Value is a list of resource IDs that were not found. |
| `resourceType` | string | yes | length 1..1024 | Value is the type of resource that was not found. |

### ResourceTag

- Kind: structure
- The tag structure that contains a tag key and value.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `key` | string | yes | length 1..128 | The key that's associated with the tag. |
| `value` | string | no | length 0..256 | The value that's associated with the tag. |

### SearchOption

- Kind: enum

| Value | Description |
|---|---|
| `STARTS_WITH` |  |

### ServiceLevelAccountUsage

- Kind: structure
- Service-level usage details by account.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `serviceCode` | string | no |  | The service code for which to return Support-eligible spend data. |
| `totalSupportEligibleSpend` | string | no |  | The total support-eligible spend for the service. |

### ServiceQuotaExceededException

- Kind: structure (error, client, HTTP 402)
- You've reached the limit of resources you can create, or exceeded the size of an individual resource.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `message` | string | yes | length ..1024 |  |
| `resourceId` | string | yes | length 1..1024 | The ID of the resource. |
| `resourceType` | string | yes | length 1..1024 | The type of Amazon Web Services resource. |
| `serviceCode` | string | yes | length 1..1024 | The container for the `serviceCode`. |
| `quotaCode` | string | yes | length 1..1024 | The container for the `quotaCode`. |

### SplitPortion

- Kind: structure
- One new credit to create from a split.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `amount` | string | yes | length 1..32; pattern `^[0-9]{1,25}(\.[0-9]{1,6})?$` | The amount of the new credit, in the currency of the credit that you split. The amount must be at least 100.00 in that currency. For example, if the credit is in USD, the amount must be at least USD $100.00. |
| `description` | string | no | length 1..1024; pattern `^[\x21-\x7E\xA1-\xFF][\x20-\x7E\xA1-\xFF]*$` | The description of the new credit. If you omit it, the new credit gets the original credit's description followed by its position in the request, for example `MAP credit - 1/3`. If you split that credit again, the name extends, for example `MAP credit - 1/3 - 2/2`. A generated name is at most 93 characters. If it would be longer, the name keeps only the beginning of the original description. |

### StringSearch

- Kind: structure
- A structure that defines how to search for string values. You can specify a search option and the value to search for.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `searchOption` | [SearchOption](shapes-1.md#searchoption) | yes |  | The type of search operation to perform on the string value. Determines how the search value is matched against the target field. |
| `searchValue` | string | yes | length 1..128; pattern `^[a-zA-Z0-9_\+=\.\-@ ]+$` | The string value to use in the search operation. This value is compared against the target field using the specified search option. |

### TagValues

- Kind: structure
- The values that are available for a tag.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `key` | string | yes | length 0..1024; pattern `^[\S\s]*$` | The key for the tag. |
| `values` | list<string> | yes | length 1..200 | The specific value of the tag. |

### ThrottlingException

- Kind: structure (error, client, HTTP 429)
- The request was denied due to request throttling.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `message` | string | yes | length ..1024 |  |

### TimeRange

- Kind: structure
- Specifies a time range with inclusive begin and end dates.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `beginDateInclusive` | timestamp | no |  | The inclusive start date of the time range. |
| `endDateInclusive` | timestamp | no |  | The inclusive end date of the time range. |

### ValidationException

- Kind: structure (error, client, HTTP 400)
- The input fails to satisfy the constraints specified by an Amazon Web Services service.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `message` | string | yes | length ..1024 |  |
| `reason` | [ValidationExceptionReason](shapes-1.md#validationexceptionreason) | yes |  | The input fails to satisfy the constraints specified by an Amazon Web Services service. |
| `fieldList` | list<[ValidationExceptionField](shapes-1.md#validationexceptionfield)> | no |  | The input fails to satisfy the constraints specified by an Amazon Web Services service. |

### ValidationExceptionField

- Kind: structure
- The field's information of a request that resulted in an exception.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `name` | string | yes | length ..100 | The name of the field. |
| `message` | string | yes | length ..1024 | The message describing why the field failed validation. |

### ValidationExceptionReason

- Kind: enum

| Value | Description |
|---|---|
| `unknownOperation` |  |
| `cannotParse` |  |
| `fieldValidationFailed` |  |
| `other` |  |

## Notes

- Source: https://github.com/aws/api-models-aws/blob/5f67801665323ce243c208079783ed895324e99a/models/billing/service/2023-09-07/billing-2023-09-07.json (api-models-aws commit `5f67801665323ce243c208079783ed895324e99a`, 2026-11-30).

## Related

- [README](README.md)
