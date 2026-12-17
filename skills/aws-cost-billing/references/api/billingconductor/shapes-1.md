---
source: https://github.com/aws/api-models-aws/blob/5f67801665323ce243c208079783ed895324e99a/models/billingconductor/service/2021-07-30/billingconductor-2021-07-30.json
---

# AWSBillingConductor data types (billingconductor)

## Signature / Usage

Structures, unions, enums and errors referenced by the operations of `billingconductor`.

Snippet taken from https://github.com/aws/api-models-aws/blob/5f67801665323ce243c208079783ed895324e99a/models/billingconductor/service/2021-07-30/billingconductor-2021-07-30.json#L3834-L3844 (shape `LineItemFilterValue`, lines 3834-3844 of the model file, verbatim):

```json
    "com.amazonaws.billingconductor#LineItemFilterValue": {
      "type": "enum",
      "members": {
        "SAVINGS_PLAN_NEGATION": {
          "target": "smithy.api#Unit",
          "traits": {
            "smithy.api#enumValue": "SAVINGS_PLAN_NEGATION"
          }
        }
      }
    },
```

## Options / Props

### AccessDeniedException

- Kind: structure (error, client, HTTP 403)
- You do not have sufficient access to perform this action.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Message` | string | yes |  |  |

### AccountAssociationsListElement

- Kind: structure
- A representation of a linked account.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `AccountId` | string | no | pattern `^[0-9]{12}$` | The associating array of account IDs. |
| `BillingGroupArn` | string | no | pattern `^(arn:aws(-cn)?:billingconductor::[0-9]{12}:billinggroup/)?[a-zA-Z0-9]{10,12}$` | The Billing Group Arn that the linked account is associated to. |
| `AccountName` | string | no | sensitive | The Amazon Web Services account name. |
| `AccountEmail` | string | no | sensitive | The Amazon Web Services account email. |

### AccountGrouping

- Kind: structure
- The set of accounts that will be under the billing group. The set of accounts resemble the linked accounts in a consolidated billing family.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `LinkedAccountIds` | list<string> | no | length 0..30; model default `[]` | The account IDs that make up the billing group. Account IDs must be a part of the consolidated billing family, and not associated with another billing group. |
| `AutoAssociate` | boolean | no |  | Specifies if this billing group will automatically associate newly added Amazon Web Services accounts that join your consolidated billing family. |
| `ResponsibilityTransferArn` | string | no | pattern `^arn:[a-z0-9][a-z0-9-.]{0,62}:organizations::\d{12}:transfer/o-[a-z0-9]{10,32}/(billing)/(inbound\|outbound)/rt-[0-9a-z]{8,32}$` | The Amazon Resource Name (ARN) that identifies the transfer relationship owned by the Bill Transfer account (caller account). When specified, the PrimaryAccountId is no longer required. |

### AssociateResourceError

- Kind: structure
- A representation of a resource association error.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Message` | string | no |  | The reason why the resource association failed. |
| `Reason` | [AssociateResourceErrorReason](shapes-1.md#associateresourceerrorreason) | no |  | A static error code that's used to classify the type of failure. |

### AssociateResourceErrorReason

- Kind: enum

| Value | Description |
|---|---|
| `INVALID_ARN` |  |
| `SERVICE_LIMIT_EXCEEDED` |  |
| `ILLEGAL_CUSTOMLINEITEM` |  |
| `INTERNAL_SERVER_EXCEPTION` |  |
| `INVALID_BILLING_PERIOD_RANGE` |  |

### AssociateResourceResponseElement

- Kind: structure
- A resource association result for a percentage custom line item.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Arn` | string | no | pattern `^(arn:aws(-cn)?:billingconductor::[0-9]{12}:(customlineitem\|billinggroup)/)?[a-zA-Z0-9]{10,12}$` | The resource ARN that was associated to the custom line item. |
| `Error` | [AssociateResourceError](shapes-1.md#associateresourceerror) | no |  | An `AssociateResourceError` that will populate if the resource association fails. |

### Attribute

- Kind: structure
- The key-value pair that represents the attribute by which the `BillingGroupCostReportResults` are grouped. For example, if you want a service-level breakdown for Amazon Simple Storage Service (Amazon S3) of the billing group, the attribute will be a key-value pair of `"PRODUCT_NAME"` and `"S3"`.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Key` | string | no |  | The key in a key-value pair that describes the margin summary. |
| `Value` | string | no |  | The value in a key-value pair that describes the margin summary. |

### AutoTransferBillingGroupCreationPreference

- Kind: structure
- The auto billing group creation preference for a billing transfer. When the preference is enabled, Billing Conductor automatically creates an indirect billing transfer billing group, with the specified pricing plan, for each account that transfers its bill to the bill source account of the billing transfer.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Enabled` | boolean | yes |  | Specifies whether Billing Conductor automatically creates billing groups for the billing transfer. The preference is disabled by default. |
| `PricingPlanArn` | string | no | pattern `^(arn:aws(-cn)?:billingconductor::(aws\|[0-9]{12}):pricingplan/)?(BasicPricingPlan\|Passthrough\|[a-zA-Z0-9]{10})$` | The Amazon Resource Name (ARN) of the pricing plan to apply to the automatically created billing groups. This value is required when `Enabled` is `true`, and must be omitted when `Enabled` is `false`. |

### BillingGroupCostReportElement

- Kind: structure
- A summary report of actual Amazon Web Services charges and calculated Amazon Web Services charges, based on the associated pricing plan of a billing group.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Arn` | string | no | pattern `^(arn:aws(-cn)?:billingconductor::[0-9]{12}:billinggroup/)?[a-zA-Z0-9]{10,12}$` | The Amazon Resource Name (ARN) of a billing group. |
| `AWSCost` | string | no |  | The actual Amazon Web Services charges for the billing group. |
| `ProformaCost` | string | no |  | The hypothetical Amazon Web Services charges based on the associated pricing plan of a billing group. |
| `Margin` | string | no |  | The billing group margin. |
| `MarginPercentage` | string | no |  | The percentage of billing group margin. |
| `Currency` | string | no |  | The displayed currency. |

### BillingGroupCostReportResultElement

- Kind: structure
- A paginated call to retrieve a list of summary reports of actual Amazon Web Services charges and the calculated Amazon Web Services charges, broken down by attributes.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Arn` | string | no | pattern `^(arn:aws(-cn)?:billingconductor::[0-9]{12}:billinggroup/)?[a-zA-Z0-9]{10,12}$` | The Amazon Resource Number (ARN) that uniquely identifies the billing group. |
| `AWSCost` | string | no |  | The actual Amazon Web Services charges for the billing group. |
| `ProformaCost` | string | no |  | The hypothetical Amazon Web Services charges based on the associated pricing plan of a billing group. |
| `Margin` | string | no |  | The billing group margin. |
| `MarginPercentage` | string | no |  | The percentage of the billing group margin. |
| `Currency` | string | no |  | The displayed currency. |
| `Attributes` | list<[Attribute](shapes-1.md#attribute)> | no |  | The list of key-value pairs that represent the attributes by which the `BillingGroupCostReportResults` are grouped. For example, if you want the Amazon S3 service-level breakdown of a billing group for November 2023, the attributes list will contain a key-value pair of `"PRODUCT_NAME"` and `"S3"` and a key-value pair of `"BILLING_PERIOD"` and `"Nov 2023"`. |

### BillingGroupListElement

- Kind: structure
- A representation of a billing group.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Name` | string | no | length 1..128; pattern `^[a-zA-Z0-9_\+=\.\-@]+$`; sensitive | The name of the billing group. |
| `Arn` | string | no | pattern `^(arn:aws(-cn)?:billingconductor::[0-9]{12}:billinggroup/)?[a-zA-Z0-9]{10,12}$` | The Amazon Resource Number (ARN) that can be used to uniquely identify the billing group. |
| `Description` | string | no | length 0..1024; sensitive | The description of the billing group. |
| `PrimaryAccountId` | string | no | pattern `^[0-9]{12}$` | The account ID that serves as the main account in a billing group. |
| `ComputationPreference` | [ComputationPreference](shapes-1.md#computationpreference) | no |  |  |
| `Size` | long | no | range 0..; model default `0` | The number of accounts in the particular billing group. |
| `CreationTime` | long | no | model default `0` | The time when the billing group was created. |
| `LastModifiedTime` | long | no | model default `0` | The most recent time when the billing group was modified. |
| `Status` | [BillingGroupStatus](shapes-1.md#billinggroupstatus) | no |  | The billing group status. Only one of the valid values can be used. |
| `StatusReason` | string | no |  | The reason why the billing group is in its current status. |
| `AccountGrouping` | [ListBillingGroupAccountGrouping](shapes-1.md#listbillinggroupaccountgrouping) | no |  | Specifies if the billing group has automatic account association (`AutoAssociate`) enabled. |
| `BillingGroupType` | [BillingGroupType](shapes-1.md#billinggrouptype) | no |  | The type of billing group. |

### BillingGroupStatus

- Kind: enum

| Value | Description |
|---|---|
| `ACTIVE` |  |
| `PRIMARY_ACCOUNT_MISSING` |  |
| `PENDING` |  |

### BillingGroupType

- Kind: enum

| Value | Description |
|---|---|
| `STANDARD` |  |
| `TRANSFER_BILLING` |  |

### BillingPeriodRange

- Kind: structure
- A time range for which the margin summary is effective. The time range can be up to 12 months.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `InclusiveStartBillingPeriod` | string | yes | pattern `^\d{4}-(0?[1-9]\|1[012])$` | The inclusive start billing period that defines a billing period range for the margin summary. |
| `ExclusiveEndBillingPeriod` | string | yes | pattern `^\d{4}-(0?[1-9]\|1[012])$` | The exclusive end billing period that defines a billing period range for the margin summary. For example, if you choose a billing period that starts in October 2023 and ends in December 2023, the margin summary will only include data from October 2023 and November 2023. |

### ComputationPreference

- Kind: structure
- The preferences and settings that will be used to compute the Amazon Web Services charges for a billing group.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `PricingPlanArn` | string | yes | pattern `^arn:aws(-cn)?:billingconductor::(aws\|[0-9]{12}):pricingplan/(BasicPricingPlan\|Passthrough\|[a-zA-Z0-9]{10})$` | The Amazon Resource Name (ARN) of the pricing plan that's used to compute the Amazon Web Services charges for a billing group. |

### ComputationRuleEnum

- Kind: enum
- The display settings of the custom line item

| Value | Description |
|---|---|
| `ITEMIZED` |  |
| `CONSOLIDATED` |  |

### ConflictException

- Kind: structure (error, client, HTTP 409)
- You can cause an inconsistent state by updating or deleting a resource.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Message` | string | yes |  |  |
| `ResourceId` | string | yes |  | Identifier of the resource in use. |
| `ResourceType` | string | yes |  | Type of the resource in use. |
| `Reason` | [ConflictExceptionReason](shapes-1.md#conflictexceptionreason) | no |  | Reason for the inconsistent state. |

### ConflictExceptionReason

- Kind: enum

| Value | Description |
|---|---|
| `RESOURCE_NAME_CONFLICT` |  |
| `PRICING_RULE_IN_PRICING_PLAN_CONFLICT` |  |
| `PRICING_PLAN_ATTACHED_TO_BILLING_GROUP_DELETE_CONFLICT` |  |
| `PRICING_PLAN_REFERENCED_BY_PREFERENCE_DELETE_CONFLICT` |  |
| `PRICING_RULE_ATTACHED_TO_PRICING_PLAN_DELETE_CONFLICT` |  |
| `WRITE_CONFLICT_RETRY` |  |

### CreateFreeTierConfig

- Kind: structure
- The possible Amazon Web Services Free Tier configurations.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Activated` | boolean | yes |  | Activate or deactivate Amazon Web Services Free Tier. |

### CreateTieringInput

- Kind: structure
- The set of tiering configurations for the pricing rule.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `FreeTier` | [CreateFreeTierConfig](shapes-1.md#createfreetierconfig) | no |  | The possible Amazon Web Services Free Tier configurations. |
| `CustomTiers` | list<[CustomTier](shapes-1.md#customtier)> | no | length 1..10 | The set of custom tiers for the pricing rule. |

### CurrencyCode

- Kind: enum

| Value | Description |
|---|---|
| `USD` |  |
| `CNY` |  |

### CustomLineItemBillingPeriodRange

- Kind: structure
- The billing period range in which the custom line item request will be applied.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `InclusiveStartBillingPeriod` | string | yes | pattern `^\d{4}-(0?[1-9]\|1[012])$` | The inclusive start billing period that defines a billing period range where a custom line is applied. |
| `ExclusiveEndBillingPeriod` | string | no | pattern `^\d{4}-(0?[1-9]\|1[012])$` | The inclusive end billing period that defines a billing period range where a custom line is applied. |

### CustomLineItemChargeDetails

- Kind: structure
- The charge details of a custom line item. It should contain only one of `Flat` or `Percentage`.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Flat` | [CustomLineItemFlatChargeDetails](shapes-1.md#customlineitemflatchargedetails) | no |  | A `CustomLineItemFlatChargeDetails` that describes the charge details of a flat custom line item. |
| `Percentage` | [CustomLineItemPercentageChargeDetails](shapes-1.md#customlineitempercentagechargedetails) | no |  | A `CustomLineItemPercentageChargeDetails` that describes the charge details of a percentage custom line item. |
| `Type` | [CustomLineItemType](shapes-1.md#customlineitemtype) | yes |  | The type of the custom line item that indicates whether the charge is a fee or credit. |
| `LineItemFilters` | list<[LineItemFilter](shapes-1.md#lineitemfilter)> | no | length 0..1 | A representation of the line item filter. |

### CustomLineItemFlatChargeDetails

- Kind: structure
- A representation of the charge details that are associated with a flat custom line item.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `ChargeValue` | double | yes | range 0..1000000 | The custom line item's fixed charge value in USD. |

### CustomLineItemListElement

- Kind: structure
- A representation of a custom line item.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Arn` | string | no | pattern `^(arn:aws(-cn)?:billingconductor::[0-9]{12}:customlineitem/)?[a-zA-Z0-9]{10}$` | The Amazon Resource Names (ARNs) for custom line items. |
| `Name` | string | no | length 1..128; pattern `^[a-zA-Z0-9_\+=\.\-@]+$`; sensitive | The custom line item's name. |
| `ChargeDetails` | [ListCustomLineItemChargeDetails](shapes-1.md#listcustomlineitemchargedetails) | no |  | A `ListCustomLineItemChargeDetails` that describes the charge details of a custom line item. |
| `CurrencyCode` | [CurrencyCode](shapes-1.md#currencycode) | no |  | The custom line item's charge value currency. Only one of the valid values can be used. |
| `Description` | string | no | length 1..255; sensitive | The custom line item's description. This is shown on the Bills page in association with the charge value. |
| `ProductCode` | string | no | length 1..29 | The product code that's associated with the custom line item. |
| `BillingGroupArn` | string | no | pattern `^(arn:aws(-cn)?:billingconductor::[0-9]{12}:billinggroup/)?[a-zA-Z0-9]{10,12}$` | The Amazon Resource Name (ARN) that references the billing group where the custom line item applies to. |
| `CreationTime` | long | no | model default `0` | The time created. |
| `LastModifiedTime` | long | no | model default `0` | The most recent time when the custom line item was modified. |
| `AssociationSize` | long | no | range 0..; model default `0` | The number of resources that are associated to the custom line item. |
| `AccountId` | string | no | pattern `^[0-9]{12}$` | The Amazon Web Services account in which this custom line item will be applied to. |
| `ComputationRule` | [ComputationRuleEnum](shapes-1.md#computationruleenum) | no |  | The computation rule that determines how the custom line item charges are computed and reflected in the bill. |
| `PresentationDetails` | [PresentationObject](shapes-1.md#presentationobject) | no |  | Configuration details specifying how the custom line item charges are presented, including which service the charges are shown under. |

### CustomLineItemPercentageChargeDetails

- Kind: structure
- A representation of the charge details that are associated with a percentage custom line item.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `PercentageValue` | double | yes | range 0..10000 | The custom line item's percentage value. This will be multiplied against the combined value of its associated resources to determine its charge value. |
| `AssociatedValues` | list<string> | no | length ..5 | A list of resource ARNs to associate to the percentage custom line item. |

### CustomLineItemRelationship

- Kind: enum

| Value | Description |
|---|---|
| `PARENT` |  |
| `CHILD` |  |

### CustomLineItemType

- Kind: enum

| Value | Description |
|---|---|
| `CREDIT` |  |
| `FEE` |  |

### CustomLineItemVersionListElement

- Kind: structure
- A representation of a custom line item version.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Name` | string | no | length 1..128; pattern `^[a-zA-Z0-9_\+=\.\-@]+$`; sensitive | The name of the custom line item. |
| `ChargeDetails` | [ListCustomLineItemChargeDetails](shapes-1.md#listcustomlineitemchargedetails) | no |  |  |
| `CurrencyCode` | [CurrencyCode](shapes-1.md#currencycode) | no |  | The charge value currency of the custom line item. |
| `Description` | string | no | length 1..255; sensitive | The description of the custom line item. |
| `ProductCode` | string | no | length 1..29 | The product code that’s associated with the custom line item. |
| `BillingGroupArn` | string | no | pattern `^(arn:aws(-cn)?:billingconductor::[0-9]{12}:billinggroup/)?[a-zA-Z0-9]{10,12}$` | The Amazon Resource Name (ARN) of the billing group that the custom line item applies to. |
| `CreationTime` | long | no | model default `0` | The time when the custom line item version was created. |
| `LastModifiedTime` | long | no | model default `0` | The most recent time that the custom line item version was modified. |
| `AssociationSize` | long | no | range 0..; model default `0` | The number of resources that are associated with the custom line item. |
| `StartBillingPeriod` | string | no | pattern `^\d{4}-(0?[1-9]\|1[012])$` | The start billing period of the custom line item version. |
| `EndBillingPeriod` | string | no | pattern `^\d{4}-(0?[1-9]\|1[012])$` | The end billing period of the custom line item version. |
| `Arn` | string | no | pattern `^(arn:aws(-cn)?:billingconductor::[0-9]{12}:customlineitem/)?[a-zA-Z0-9]{10}$` | A list of custom line item Amazon Resource Names (ARNs) to retrieve information. |
| `StartTime` | long | no | model default `0` | The inclusive start time. |
| `AccountId` | string | no | pattern `^[0-9]{12}$` | The Amazon Web Services account in which this custom line item will be applied to. |
| `ComputationRule` | [ComputationRuleEnum](shapes-1.md#computationruleenum) | no |  | The computation rule for a specific version of a custom line item, determining how charges are computed and reflected in the bill. |
| `PresentationDetails` | [PresentationObject](shapes-1.md#presentationobject) | no |  | Presentation configuration for a specific version of a custom line item, specifying how charges are displayed in the bill. |

### CustomTier

- Kind: structure
- A custom tier for the pricing rule. Each custom tier applies a rate to the usage that falls within the tier's range.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `BeginRangeInclusive` | double | yes | range 0.. | The inclusive start of the usage range that this tier applies to. |
| `EndRangeExclusive` | double | no | range 0.. | The exclusive end of the usage range that this tier applies to. If you don't specify a value, this tier applies to all usage that is greater than or equal to `BeginRangeInclusive`. |
| `RateValue` | double | yes | range 0.. | The rate that's applied to the usage that falls within this tier. |

### DisassociateResourceResponseElement

- Kind: structure
- A resource disassociation result for a percentage custom line item.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Arn` | string | no | pattern `^(arn:aws(-cn)?:billingconductor::[0-9]{12}:(customlineitem\|billinggroup)/)?[a-zA-Z0-9]{10,12}$` | The resource ARN that was disassociated from the custom line item. |
| `Error` | [AssociateResourceError](shapes-1.md#associateresourceerror) | no |  | An `AssociateResourceError` that's shown if the resource disassociation fails. |

### FreeTierConfig

- Kind: structure
- The possible Amazon Web Services Free Tier configurations.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Activated` | boolean | yes |  | Activate or deactivate Amazon Web Services Free Tier application. |

### GroupByAttributeName

- Kind: enum

| Value | Description |
|---|---|
| `PRODUCT_NAME` |  |
| `BILLING_PERIOD` |  |

### InternalServerException

- Kind: structure (error, server, HTTP 500)
- An unexpected error occurred while processing a request.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Message` | string | yes |  |  |
| `RetryAfterSeconds` | integer | no | model default `0` | Number of seconds you can retry after the call. |

### LineItemFilter

- Kind: structure
- A representation of the line item filter for your custom line item. You can use line item filters to include or exclude specific resource values from the billing group's total cost. For example, if you create a custom line item and you want to filter out a value, such as Savings Plans discounts, you can update `LineItemFilter` to exclude it.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Attribute` | [LineItemFilterAttributeName](shapes-1.md#lineitemfilterattributename) | yes |  | The attribute of the line item filter. This specifies what attribute that you can filter on. |
| `MatchOption` | [MatchOption](shapes-1.md#matchoption) | yes |  | The match criteria of the line item filter. This parameter specifies whether not to include the resource value from the billing group total cost. |
| `Values` | list<[LineItemFilterValue](shapes-1.md#lineitemfiltervalue)> | no | length 0..1; model default `[]` | The values of the line item filter. This specifies the values to filter on. Currently, you can only exclude Savings Plans discounts. |
| `AttributeValues` | list<string> | no | length 0..1 | The values of the line item filter. This specifies the values to filter on. |

### LineItemFilterAttributeName

- Kind: enum

| Value | Description |
|---|---|
| `LINE_ITEM_TYPE` |  |
| `SERVICE` |  |

### LineItemFilterValue

- Kind: enum

| Value | Description |
|---|---|
| `SAVINGS_PLAN_NEGATION` |  |

### ListAccountAssociationsFilter

- Kind: structure
- The filter on the account ID of the linked account, or any of the following:<br>`MONITORED`: linked accounts that are associated to billing groups.<br>`UNMONITORED`: linked accounts that are not associated to billing groups.<br>`Billing Group Arn`: linked accounts that are associated to the provided Billing Group Arn.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Association` | string | no | pattern `^((arn:aws(-cn)?:billingconductor::[0-9]{12}:billinggroup/)?[a-zA-Z0-9]{10,12}\|MONITORED\|UNMONITORED)$` | `MONITORED`: linked accounts that are associated to billing groups.<br>`UNMONITORED`: linked accounts that are not associated to billing groups.<br>`Billing Group Arn`: linked accounts that are associated to the provided Billing Group Arn. |
| `AccountId` | string | no | pattern `^[0-9]{12}$` | The Amazon Web Services account ID to filter on. |
| `AccountIds` | list<string> | no | length 1..30 | The list of Amazon Web Services IDs to retrieve their associated billing group for a given time range. |

### ListBillingGroupAccountGrouping

- Kind: structure
- Specifies if the billing group has the following features enabled.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `AutoAssociate` | boolean | no |  | Specifies if this billing group will automatically associate newly added Amazon Web Services accounts that join your consolidated billing family. |
| `ResponsibilityTransferArn` | string | no | pattern `^arn:[a-z0-9][a-z0-9-.]{0,62}:organizations::\d{12}:transfer/o-[a-z0-9]{10,32}/(billing)/(inbound\|outbound)/rt-[0-9a-z]{8,32}$` | The Amazon Resource Name (ARN) that identifies the transfer relationship for the billing group. |

### ListBillingGroupCostReportsFilter

- Kind: structure
- The filter used to retrieve specific `BillingGroupCostReportElements`.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `BillingGroupArns` | list<string> | no | length 1..100 | The list of Amazon Resource Names (ARNs) used to filter billing groups to retrieve reports. |

### ListBillingGroupsFilter

- Kind: structure
- The filter that specifies the billing groups and pricing plans to retrieve billing group information.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Arns` | list<string> | no | length 1..100 | The list of billing group Amazon Resource Names (ARNs) to retrieve information. |
| `PricingPlan` | string | no | pattern `^arn:aws(-cn)?:billingconductor::(aws\|[0-9]{12}):pricingplan/(BasicPricingPlan\|Passthrough\|[a-zA-Z0-9]{10})$` | The pricing plan Amazon Resource Names (ARNs) to retrieve information. |
| `Statuses` | list<[BillingGroupStatus](shapes-1.md#billinggroupstatus)> | no | length 1..2 | A list of billing groups to retrieve their current status for a specific time range |
| `AutoAssociate` | boolean | no |  | Specifies if this billing group will automatically associate newly added Amazon Web Services accounts that join your consolidated billing family. |
| `PrimaryAccountIds` | list<string> | no | length 1..100 | A list of primary account IDs to filter the billing groups. |
| `BillingGroupTypes` | list<[BillingGroupType](shapes-1.md#billinggrouptype)> | no | length 1..2 | Filter billing groups by their type. |
| `Names` | list<[StringSearch](shapes-1.md#stringsearch)> | no | length 1..1 | Filter billing groups by their names. |
| `ResponsibilityTransferArns` | list<string> | no | length 1..30 | Filter billing groups by their responsibility transfer ARNs. |

### ListCustomLineItemChargeDetails

- Kind: structure
- A representation of the charge details of a custom line item.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Flat` | [ListCustomLineItemFlatChargeDetails](shapes-1.md#listcustomlineitemflatchargedetails) | no |  | A `ListCustomLineItemFlatChargeDetails` that describes the charge details of a flat custom line item. |
| `Percentage` | [ListCustomLineItemPercentageChargeDetails](shapes-1.md#listcustomlineitempercentagechargedetails) | no |  | A `ListCustomLineItemPercentageChargeDetails` that describes the charge details of a percentage custom line item. |
| `Type` | [CustomLineItemType](shapes-1.md#customlineitemtype) | yes |  | The type of the custom line item that indicates whether the charge is a `fee` or `credit`. |
| `LineItemFilters` | list<[LineItemFilter](shapes-1.md#lineitemfilter)> | no | length 0..1 | A representation of the line item filter. |

### ListCustomLineItemFlatChargeDetails

- Kind: structure
- A representation of the charge details that are associated with a flat custom line item.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `ChargeValue` | double | yes | range 0..1000000 | The custom line item's fixed charge value in USD. |

### ListCustomLineItemPercentageChargeDetails

- Kind: structure
- A representation of the charge details that are associated with a percentage custom line item.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `PercentageValue` | double | yes | range 0..10000 | The custom line item's percentage value. This will be multiplied against the combined value of its associated resources to determine its charge value. |

### ListCustomLineItemVersionsBillingPeriodRangeFilter

- Kind: structure
- A billing period filter that specifies the custom line item versions to retrieve.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `StartBillingPeriod` | string | no | pattern `^\d{4}-(0?[1-9]\|1[012])$` | The inclusive start billing period that defines a billing period range where a custom line item version is applied. |
| `EndBillingPeriod` | string | no | pattern `^\d{4}-(0?[1-9]\|1[012])$` | The exclusive end billing period that defines a billing period range where a custom line item version is applied. |

### ListCustomLineItemVersionsFilter

- Kind: structure
- A filter that specifies the billing period range where the custom line item versions reside.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `BillingPeriodRange` | [ListCustomLineItemVersionsBillingPeriodRangeFilter](shapes-1.md#listcustomlineitemversionsbillingperiodrangefilter) | no |  | The billing period range in which the custom line item version is applied. |

### ListCustomLineItemsFilter

- Kind: structure
- A filter that specifies the custom line items and billing groups to retrieve FFLI information.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Names` | list<string> | no | length 1..100 | A list of custom line items to retrieve information. |
| `BillingGroups` | list<string> | no | length 1..100 | The billing group Amazon Resource Names (ARNs) to retrieve information. |
| `Arns` | list<string> | no | length 1..100 | A list of custom line item ARNs to retrieve information. |
| `AccountIds` | list<string> | no | length 0..30 | The Amazon Web Services accounts in which this custom line item will be applied to. |

### ListPricingPlansFilter

- Kind: structure
- The filter that specifies the Amazon Resource Names (ARNs) of pricing plans, to retrieve pricing plan information.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Arns` | list<string> | no | length 1..100 | A list of pricing plan Amazon Resource Names (ARNs) to retrieve information. |

### ListPricingRulesFilter

- Kind: structure
- The filter that specifies criteria that the pricing rules returned by the `ListPricingRules` API will adhere to.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Arns` | list<string> | no | length 1..100 | A list containing the pricing rule Amazon Resource Names (ARNs) to include in the API response. |

### ListResourcesAssociatedToCustomLineItemFilter

- Kind: structure
- A filter that specifies the type of resource associations that should be retrieved for a custom line item.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Relationship` | [CustomLineItemRelationship](shapes-1.md#customlineitemrelationship) | no |  | The type of relationship between the custom line item and the associated resource. |

### ListResourcesAssociatedToCustomLineItemResponseElement

- Kind: structure
- A representation of a resource association for a custom line item.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Arn` | string | no | pattern `^(arn:aws(-cn)?:billingconductor::[0-9]{12}:(customlineitem\|billinggroup)/)?[a-zA-Z0-9]{10,12}$` | The ARN of the associated resource. |
| `Relationship` | [CustomLineItemRelationship](shapes-1.md#customlineitemrelationship) | no |  | The type of relationship between the custom line item and the associated resource. |
| `EndBillingPeriod` | string | no | pattern `^\d{4}-(0?[1-9]\|1[012])$` | The end billing period of the associated resource. |

### MatchOption

- Kind: enum

| Value | Description |
|---|---|
| `NOT_EQUAL` |  |
| `EQUAL` |  |

### PresentationObject

- Kind: structure
- An object that defines how custom line item charges are presented in the bill, containing specifications for service presentation.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Service` | string | yes | length 1..128; pattern `^[a-zA-Z0-9]+$` | The service under which the custom line item charges will be presented. Must be a string between 1 and 128 characters matching the pattern "`^[a-zA-Z0-9]+$`". |

### PricingPlanListElement

- Kind: structure
- A representation of a pricing plan.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Name` | string | no | length 1..128; pattern `^[a-zA-Z0-9_\+=\.\-@]+$`; sensitive | The name of a pricing plan. |
| `Arn` | string | no | pattern `^(arn:aws(-cn)?:billingconductor::(aws\|[0-9]{12}):pricingplan/)?(BasicPricingPlan\|Passthrough\|[a-zA-Z0-9]{10})$` | The pricing plan Amazon Resource Names (ARN). This can be used to uniquely identify a pricing plan. |
| `Description` | string | no | length 0..1024; sensitive | The pricing plan description. |
| `Size` | long | no | range 1..; model default `0` | The pricing rules count that's currently associated with this pricing plan list element. |
| `CreationTime` | long | no | model default `0` | The time when the pricing plan was created. |
| `LastModifiedTime` | long | no | model default `0` | The most recent time when the pricing plan was modified. |

### PricingRuleListElement

- Kind: structure
- A representation of a pricing rule.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Name` | string | no | length 1..128; pattern `^[a-zA-Z0-9_\+=\.\-@]+$`; sensitive | The name of a pricing rule. |
| `Arn` | string | no | pattern `^(arn:aws(-cn)?:billingconductor::[0-9]{12}:pricingrule/)?[a-zA-Z0-9]{10}$` | The Amazon Resource Name (ARN) used to uniquely identify a pricing rule. |
| `Description` | string | no | length 0..1024; sensitive | The pricing rule description. |
| `Scope` | [PricingRuleScope](shapes-1.md#pricingrulescope) | no |  | The scope of pricing rule that indicates if it is globally applicable, or if it is service-specific. |
| `Type` | [PricingRuleType](shapes-1.md#pricingruletype) | no |  | The type of pricing rule. |
| `ModifierPercentage` | double | no | range 0.. | A percentage modifier applied on the public pricing rates. |
| `Service` | string | no | length 1..128; pattern `^[a-zA-Z0-9]+$` | If the `Scope` attribute is `SERVICE`, this attribute indicates which service the `PricingRule` is applicable for. |
| `AssociatedPricingPlanCount` | long | no | range 0..; model default `0` | The pricing plans count that this pricing rule is associated with. |
| `CreationTime` | long | no | model default `0` | The time when the pricing rule was created. |
| `LastModifiedTime` | long | no | model default `0` | The most recent time when the pricing rule was modified. |
| `BillingEntity` | string | no | pattern `^[a-zA-Z0-9() ]+$` | The seller of services provided by Amazon Web Services, their affiliates, or third-party providers selling services via Amazon Web Services Marketplace. |
| `Tiering` | [Tiering](shapes-1.md#tiering) | no |  | The set of tiering configurations for the pricing rule. |
| `UsageType` | string | no | length 1..256; pattern `^\S+$` | Usage type is the unit that each service uses to measure the usage of a specific type of resource.<br>If the `Scope` attribute is set to `SKU`, this attribute indicates which usage type the `PricingRule` is modifying. For example, `USW2-BoxUsage:m2.2xlarge` describes an`M2 High Memory Double Extra Large` instance in the US West (Oregon) Region. |
| `Operation` | string | no | length 1..256; pattern `^\S+$` | Operation is the specific Amazon Web Services action covered by this line item. This describes the specific usage of the line item.<br>If the `Scope` attribute is set to `SKU`, this attribute indicates which operation the `PricingRule` is modifying. For example, a value of `RunInstances:0202` indicates the operation of running an Amazon EC2 instance. |

### PricingRuleScope

- Kind: enum

| Value | Description |
|---|---|
| `GLOBAL` |  |
| `SERVICE` |  |
| `BILLING_ENTITY` |  |
| `SKU` |  |

### PricingRuleType

- Kind: enum

| Value | Description |
|---|---|
| `MARKUP` |  |
| `DISCOUNT` |  |
| `TIERING` |  |

### ResourceNotFoundException

- Kind: structure (error, client, HTTP 404)
- The request references a resource that doesn't exist.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Message` | string | yes |  |  |
| `ResourceId` | string | yes |  | Resource identifier that was not found. |
| `ResourceType` | string | yes |  | Resource type that was not found. |

### SearchOption

- Kind: enum

| Value | Description |
|---|---|
| `STARTS_WITH` |  |

### ServiceLimitExceededException

- Kind: structure (error, client, HTTP 402)
- The request would cause a service limit to exceed.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Message` | string | yes |  |  |
| `ResourceId` | string | no |  | Identifier of the resource affected. |
| `ResourceType` | string | no |  | Type of the resource affected. |
| `LimitCode` | string | yes |  | The unique code identifier of the service limit that is being exceeded. |
| `ServiceCode` | string | yes |  | The unique code for the service of the limit that is being exceeded. |

### StringSearch

- Kind: structure
- A structure that defines string search parameters.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `SearchOption` | [SearchOption](shapes-1.md#searchoption) | yes |  | The search option to be applied when performing the string search. |
| `SearchValue` | string | yes | length 1..128; pattern `^[a-zA-Z0-9_\+=\.\-@ ]+$` | The value to search for within the specified string field. |

### ThrottlingException

- Kind: structure (error, client, HTTP 429)
- The request was denied due to request throttling.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Message` | string | yes |  |  |
| `RetryAfterSeconds` | integer | no | model default `0` | Number of seconds you can safely retry after the call. |

### Tiering

- Kind: structure
- The set of tiering configurations for the pricing rule.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `FreeTier` | [FreeTierConfig](shapes-1.md#freetierconfig) | no |  | The possible Amazon Web Services Free Tier configurations. |
| `CustomTiers` | list<[CustomTier](shapes-1.md#customtier)> | no | length 1..10 | The set of custom tiers for the pricing rule. |

### UpdateBillingGroupAccountGrouping

- Kind: structure
- Specifies if the billing group has the following features enabled.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `AutoAssociate` | boolean | no |  | Specifies if this billing group will automatically associate newly added Amazon Web Services accounts that join your consolidated billing family. |
| `ResponsibilityTransferArn` | string | no | pattern `^arn:[a-z0-9][a-z0-9-.]{0,62}:organizations::\d{12}:transfer/o-[a-z0-9]{10,32}/(billing)/(inbound\|outbound)/rt-[0-9a-z]{8,32}$` | The Amazon Resource Name (ARN) that identifies the transfer relationship. Note: Modifications to the ResponsibilityTransferArn are not permitted for existing billing groups. |

### UpdateCustomLineItemChargeDetails

- Kind: structure
- A representation of the new charge details of a custom line item. This should contain only one of `Flat` or `Percentage`.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Flat` | [UpdateCustomLineItemFlatChargeDetails](shapes-1.md#updatecustomlineitemflatchargedetails) | no |  | An `UpdateCustomLineItemFlatChargeDetails` that describes the new charge details of a flat custom line item. |
| `Percentage` | [UpdateCustomLineItemPercentageChargeDetails](shapes-1.md#updatecustomlineitempercentagechargedetails) | no |  | An `UpdateCustomLineItemPercentageChargeDetails` that describes the new charge details of a percentage custom line item. |
| `LineItemFilters` | list<[LineItemFilter](shapes-1.md#lineitemfilter)> | no | length 0..1 | A representation of the line item filter. |

### UpdateCustomLineItemFlatChargeDetails

- Kind: structure
- A representation of the new charge details that are associated with a flat custom line item.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `ChargeValue` | double | yes | range 0..1000000 | The custom line item's new fixed charge value in USD. |

### UpdateCustomLineItemPercentageChargeDetails

- Kind: structure
- A representation of the new charge details that are associated with a percentage custom line item.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `PercentageValue` | double | yes | range 0..10000 | The custom line item's new percentage value. This will be multiplied against the combined value of its associated resources to determine its charge value. |

### UpdateFreeTierConfig

- Kind: structure
- The possible Amazon Web Services Free Tier configurations.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Activated` | boolean | yes |  | Activate or deactivate application of Amazon Web Services Free Tier. |

### UpdateTieringInput

- Kind: structure
- The set of tiering configurations for the pricing rule.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `FreeTier` | [UpdateFreeTierConfig](shapes-1.md#updatefreetierconfig) | no |  | The possible Amazon Web Services Free Tier configurations. |
| `CustomTiers` | list<[CustomTier](shapes-1.md#customtier)> | no | length 1..10 | The set of custom tiers for the pricing rule. |

### ValidationException

- Kind: structure (error, client, HTTP 400)
- The input doesn't match with the constraints specified by Amazon Web Services services.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Message` | string | yes |  |  |
| `Reason` | [ValidationExceptionReason](shapes-1.md#validationexceptionreason) | no |  | The reason the request's validation failed. |
| `Fields` | list<[ValidationExceptionField](shapes-1.md#validationexceptionfield)> | no |  | The fields that caused the error, if applicable. |

### ValidationExceptionField

- Kind: structure
- The field's information of a request that resulted in an exception.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Name` | string | yes |  | The field name. |
| `Message` | string | yes |  | The message describing why the field failed validation. |

### ValidationExceptionReason

- Kind: enum

| Value | Description |
|---|---|
| `UNKNOWN_OPERATION` |  |
| `CANNOT_PARSE` |  |
| `FIELD_VALIDATION_FAILED` |  |
| `OTHER` |  |
| `PRIMARY_NOT_ASSOCIATED` |  |
| `PRIMARY_CANNOT_DISASSOCIATE` |  |
| `ACCOUNTS_NOT_ASSOCIATED` |  |
| `ACCOUNTS_ALREADY_ASSOCIATED` |  |
| `ILLEGAL_PRIMARY_ACCOUNT` |  |
| `ILLEGAL_ACCOUNTS` |  |
| `MISMATCHED_BILLINGGROUP_ARN` |  |
| `MISSING_BILLINGGROUP` |  |
| `MISMATCHED_CUSTOMLINEITEM_ARN` |  |
| `ILLEGAL_BILLING_PERIOD` |  |
| `ILLEGAL_BILLING_PERIOD_RANGE` |  |
| `TOO_MANY_ACCOUNTS_IN_REQUEST` |  |
| `DUPLICATE_ACCOUNT` |  |
| `INVALID_BILLING_GROUP_STATUS` |  |
| `MISMATCHED_PRICINGPLAN_ARN` |  |
| `MISSING_PRICINGPLAN` |  |
| `MISMATCHED_PRICINGRULE_ARN` |  |
| `DUPLICATE_PRICINGRULE_ARNS` |  |
| `MISSING_COSTCATEGORY` |  |
| `ILLEGAL_EXPRESSION` |  |
| `ILLEGAL_SCOPE` |  |
| `ILLEGAL_SERVICE` |  |
| `PRICINGRULES_NOT_EXIST` |  |
| `PRICINGRULES_ALREADY_ASSOCIATED` |  |
| `PRICINGRULES_NOT_ASSOCIATED` |  |
| `INVALID_TIME_RANGE` |  |
| `INVALID_BILLINGVIEW_ARN` |  |
| `MISMATCHED_BILLINGVIEW_ARN` |  |
| `ILLEGAL_CUSTOMLINEITEM` |  |
| `MISSING_CUSTOMLINEITEM` |  |
| `ILLEGAL_CUSTOMLINEITEM_UPDATE` |  |
| `TOO_MANY_CUSTOMLINEITEMS_IN_REQUEST` |  |
| `ILLEGAL_CHARGE_DETAILS` |  |
| `ILLEGAL_UPDATE_CHARGE_DETAILS` |  |
| `INVALID_ARN` |  |
| `ILLEGAL_RESOURCE_ARNS` |  |
| `ILLEGAL_CUSTOMLINEITEM_MODIFICATION` |  |
| `MISSING_LINKED_ACCOUNT_IDS` |  |
| `MULTIPLE_LINKED_ACCOUNT_IDS` |  |
| `MISSING_PRICING_PLAN_ARN` |  |
| `MULTIPLE_PRICING_PLAN_ARN` |  |
| `ILLEGAL_CHILD_ASSOCIATE_RESOURCE` |  |
| `CUSTOM_LINE_ITEM_ASSOCIATION_EXISTS` |  |
| `INVALID_BILLING_GROUP` |  |
| `INVALID_BILLING_PERIOD_FOR_OPERATION` |  |
| `ILLEGAL_BILLING_ENTITY` |  |
| `ILLEGAL_MODIFIER_PERCENTAGE` |  |
| `ILLEGAL_TYPE` |  |
| `ILLEGAL_BILLING_GROUP_TYPE` |  |
| `ILLEGAL_BILLING_GROUP_PRICING_PLAN` |  |
| `ILLEGAL_ENDED_BILLINGGROUP` |  |
| `ILLEGAL_TIERING_INPUT` |  |
| `ILLEGAL_OPERATION` |  |
| `ILLEGAL_USAGE_TYPE` |  |
| `INVALID_SKU_COMBO` |  |
| `INVALID_FILTER` |  |
| `TOO_MANY_AUTO_ASSOCIATE_BILLING_GROUPS` |  |
| `CANNOT_DELETE_AUTO_ASSOCIATE_BILLING_GROUP` |  |
| `ILLEGAL_ACCOUNT_ID` |  |
| `BILLING_GROUP_ALREADY_EXIST_IN_CURRENT_BILLING_PERIOD` |  |
| `ILLEGAL_COMPUTATION_RULE` |  |
| `ILLEGAL_LINE_ITEM_FILTER` |  |

## Notes

- Source: https://github.com/aws/api-models-aws/blob/5f67801665323ce243c208079783ed895324e99a/models/billingconductor/service/2021-07-30/billingconductor-2021-07-30.json (api-models-aws commit `5f67801665323ce243c208079783ed895324e99a`, 2026-11-30).

## Related

- [README](README.md)
