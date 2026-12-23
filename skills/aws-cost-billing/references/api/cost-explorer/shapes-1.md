---
source: https://github.com/aws/api-models-aws/blob/b62fee37db08daa9e8155b8217b59c755bf40ea0/models/cost-explorer/service/2017-10-25/cost-explorer-2017-10-25.json
---

# AWS Cost Explorer Service data types (cost-explorer) (part 1/2)

## Signature / Usage

Structures, unions, enums and errors referenced by the operations of `cost-explorer`.

Snippet taken from https://github.com/aws/api-models-aws/blob/b62fee37db08daa9e8155b8217b59c755bf40ea0/models/cost-explorer/service/2017-10-25/cost-explorer-2017-10-25.json#L3224-L3234 (shape `CostCategorySplitChargeRuleParameterType`, lines 3224-3234 of the model file, verbatim):

```json
    "com.amazonaws.costexplorer#CostCategorySplitChargeRuleParameterType": {
      "type": "enum",
      "members": {
        "ALLOCATION_PERCENTAGES": {
          "target": "smithy.api#Unit",
          "traits": {
            "smithy.api#enumValue": "ALLOCATION_PERCENTAGES"
          }
        }
      }
    },
```

## Options / Props

### AccountScope

- Kind: enum

| Value | Description |
|---|---|
| `PAYER` |  |
| `LINKED` |  |

### AnalysisDetails

- Kind: structure
- Details about the analysis.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `SavingsPlansPurchaseAnalysisDetails` | [SavingsPlansPurchaseAnalysisDetails](shapes-1.md#savingsplanspurchaseanalysisdetails) | no |  | Details about the Savings Plans purchase analysis. |

### AnalysisNotFoundException

- Kind: structure (error, client, HTTP 400)
- The requested analysis can't be found.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Message` | string | no |  |  |

### AnalysisStatus

- Kind: enum

| Value | Description |
|---|---|
| `SUCCEEDED` |  |
| `PROCESSING` |  |
| `FAILED` |  |

### AnalysisType

- Kind: enum

| Value | Description |
|---|---|
| `MAX_SAVINGS` |  |
| `CUSTOM_COMMITMENT` |  |
| `TARGET_AVERAGE_COVERAGE` |  |

### Anomaly

- Kind: structure
- An unusual cost pattern. This consists of the detailed metadata and the current status of the anomaly object.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `AnomalyId` | string | yes | length 0..1024; pattern `^[\S\s]*$` | The unique identifier for the anomaly. |
| `AnomalyStartDate` | string | no | length 0..40; pattern `^(\d{4}-\d{2}-\d{2})(T\d{2}:\d{2}:\d{2}Z)?$` | The first day the anomaly is detected. |
| `AnomalyEndDate` | string | no | length 0..40; pattern `^(\d{4}-\d{2}-\d{2})(T\d{2}:\d{2}:\d{2}Z)?$` | The last day the anomaly is detected. |
| `DimensionValue` | string | no | length 0..1024; pattern `^[\S\s]*$` | The dimension for the anomaly (for example, an Amazon Web Services service in a service monitor). |
| `RootCauses` | list<[RootCause](shapes-1.md#rootcause)> | no |  | The list of identified root causes for the anomaly. |
| `AnomalyScore` | [AnomalyScore](shapes-1.md#anomalyscore) | yes |  | The latest and maximum score for the anomaly. |
| `Impact` | [Impact](shapes-1.md#impact) | yes |  | The dollar impact for the anomaly. |
| `MonitorArn` | string | yes | length 0..1024; pattern `^[\S\s]*$` | The Amazon Resource Name (ARN) for the cost monitor that generated this anomaly. |
| `Feedback` | [AnomalyFeedbackType](shapes-1.md#anomalyfeedbacktype) | no |  | The feedback value. |

### AnomalyDateInterval

- Kind: structure
- The time period for an anomaly.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `StartDate` | string | yes | length 0..40; pattern `^(\d{4}-\d{2}-\d{2})(T\d{2}:\d{2}:\d{2}Z)?$` | The first date an anomaly was observed. |
| `EndDate` | string | no | length 0..40; pattern `^(\d{4}-\d{2}-\d{2})(T\d{2}:\d{2}:\d{2}Z)?$` | The last date an anomaly was observed. |

### AnomalyFeedbackType

- Kind: enum

| Value | Description |
|---|---|
| `YES` |  |
| `NO` |  |
| `PLANNED_ACTIVITY` |  |

### AnomalyScore

- Kind: structure
- Quantifies the anomaly. The higher score means that it's more anomalous.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `MaxScore` | double | yes | model default `0` | The maximum score that's observed during the `AnomalyDateInterval`. |
| `CurrentScore` | double | yes | model default `0` | The last observed score. |

### AnomalySubscriptionFrequency

- Kind: enum

| Value | Description |
|---|---|
| `DAILY` |  |
| `IMMEDIATE` |  |
| `WEEKLY` |  |

### ApproximationDimension

- Kind: enum

| Value | Description |
|---|---|
| `SERVICE` |  |
| `RESOURCE` |  |

### BackfillLimitExceededException

- Kind: structure (error, client, HTTP 400)
- The error that's returned when a backfill request is already in progress or was made less than 24 hours ago. Wait until the current request finishes and 24 hours have passed since your last request, then try again.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Message` | string | no |  |  |

### BillExpirationException

- Kind: structure (error, client)
- The requested report expired. Update the date interval and try again.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Message` | string | no |  |  |

### BillingViewHealthStatusException

- Kind: structure (error, client)
- The billing view status must be `HEALTHY` to perform this action. Try again when the status is `HEALTHY`.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Message` | string | no |  |  |

### ComparisonMetricValue

- Kind: structure
- Contains cost or usage metric values for comparing two time periods. Each value includes amounts for the baseline and comparison time periods, their difference, and the unit of measurement.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `BaselineTimePeriodAmount` | string | no | length 0..1024; pattern `^[\S\s]*$` | The numeric value for the baseline time period measurement. |
| `ComparisonTimePeriodAmount` | string | no | length 0..1024; pattern `^[\S\s]*$` | The numeric value for the comparison time period measurement. |
| `Difference` | string | no | length 0..1024; pattern `^[\S\s]*$` | The calculated difference between `ComparisonTimePeriodAmount` and `BaselineTimePeriodAmount`. |
| `Unit` | string | no | length 0..1024; pattern `^[\S\s]*$` | The unit of measurement applicable to all numeric values in this comparison. |

### Context

- Kind: enum

| Value | Description |
|---|---|
| `COST_AND_USAGE` |  |
| `RESERVATIONS` |  |
| `SAVINGS_PLANS` |  |

### CostAllocationTag

- Kind: structure
- The cost allocation tag structure. This includes detailed metadata for the `CostAllocationTag` object.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `TagKey` | string | yes | length 0..1024; pattern `^[\S\s]*$` | The key for the cost allocation tag. |
| `Type` | [CostAllocationTagType](shapes-1.md#costallocationtagtype) | yes |  | The tag type depends on the key:<br>AWSGenerated<br>The key starts with `aws:`. Amazon Web Services defines and applies these tags to supported Amazon Web Services resources for cost allocation purposes.<br>UserDefined<br>The key doesn't start with `aws:`. |
| `Status` | [CostAllocationTagStatus](shapes-1.md#costallocationtagstatus) | yes |  | The status of a cost allocation tag. |
| `LastUpdatedDate` | string | no | length 20..25; pattern `^\d{4}-\d\d-\d\dT\d\d:\d\d:\d\d(([+-]\d\d:\d\d)\|Z)$` | The tag status last changed on this date. This field is empty if the tag status has never changed. |
| `LastUsedDate` | string | no | length 20..25; pattern `^\d{4}-\d\d-\d\dT\d\d:\d\d:\d\d(([+-]\d\d:\d\d)\|Z)$` | The last month that the tag was used on an Amazon Web Services resource. |

### CostAllocationTagBackfillRequest

- Kind: structure
- The cost allocation tag backfill request structure that contains metadata and details of a certain backfill.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `BackfillFrom` | string | no | length 20..25; pattern `^\d{4}-\d\d-\d\dT\d\d:\d\d:\d\d(([+-]\d\d:\d\d)\|Z)$` | The date the backfill starts from. |
| `RequestedAt` | string | no | length 20..25; pattern `^\d{4}-\d\d-\d\dT\d\d:\d\d:\d\d(([+-]\d\d:\d\d)\|Z)$` | The time when the backfill was requested. |
| `CompletedAt` | string | no | length 20..25; pattern `^\d{4}-\d\d-\d\dT\d\d:\d\d:\d\d(([+-]\d\d:\d\d)\|Z)$` | The backfill completion time. |
| `BackfillStatus` | [CostAllocationTagBackfillStatus](shapes-1.md#costallocationtagbackfillstatus) | no |  | The status of the cost allocation tag backfill request. |
| `LastUpdatedAt` | string | no | length 20..25; pattern `^\d{4}-\d\d-\d\dT\d\d:\d\d:\d\d(([+-]\d\d:\d\d)\|Z)$` | The time when the backfill status was last updated. |

### CostAllocationTagBackfillStatus

- Kind: enum

| Value | Description |
|---|---|
| `SUCCEEDED` |  |
| `PROCESSING` |  |
| `FAILED` |  |

### CostAllocationTagStatus

- Kind: enum

| Value | Description |
|---|---|
| `Active` |  |
| `Inactive` |  |

### CostAllocationTagStatusEntry

- Kind: structure
- The cost allocation tag status. The status of a key can either be active or inactive.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `TagKey` | string | yes | length 0..1024; pattern `^[\S\s]*$` | The key identifies the cost allocation tag. Use the key exactly as `ListCostAllocationTags` returns it. Tag keys are case sensitive, and some tag types have a prefix in the key. |
| `Status` | [CostAllocationTagStatus](shapes-1.md#costallocationtagstatus) | yes |  | The status of a cost allocation tag. |

### CostAllocationTagType

- Kind: enum

| Value | Description |
|---|---|
| `AWSGenerated` |  |
| `UserDefined` |  |

### CostCategoryInheritedValueDimension

- Kind: structure
- When you create or update a cost category, you can define the `CostCategoryRule` rule type as `INHERITED_VALUE`. This rule type adds the flexibility to define a rule that dynamically inherits the cost category value from the dimension value that's defined by `CostCategoryInheritedValueDimension`. For example, suppose that you want to dynamically group costs that are based on the value of a specific tag key. First, choose an inherited value rule type, and then choose the tag dimension and specify the tag key to use.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `DimensionName` | [CostCategoryInheritedValueDimensionName](shapes-1.md#costcategoryinheritedvaluedimensionname) | no |  | The name of the dimension that's used to group costs.<br>If you specify `LINKED_ACCOUNT_NAME`, the cost category value is based on account name. If you specify `TAG`, the cost category value is based on the value of the specified tag key. |
| `DimensionKey` | string | no | length 0..1024; pattern `^[\S\s]*$` | The key to extract cost category values. When `DimensionName` is `TAG`, you must specify `DimensionKey` as the tag key. The tag key can be up to 128 characters. Don't specify `DimensionKey` when `DimensionName` is `LINKED_ACCOUNT_NAME`. |

### CostCategoryInheritedValueDimensionName

- Kind: enum

| Value | Description |
|---|---|
| `LINKED_ACCOUNT_NAME` |  |
| `TAG` |  |

### CostCategoryProcessingStatus

- Kind: structure
- The list of processing statuses for Cost Management products for a specific cost category.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Component` | [CostCategoryStatusComponent](shapes-1.md#costcategorystatuscomponent) | no |  | The Cost Management product name of the applied status. |
| `Status` | [CostCategoryStatus](shapes-1.md#costcategorystatus) | no |  | The process status for a specific cost category. |

### CostCategoryReference

- Kind: structure
- A reference to a cost category containing only enough information to identify the Cost Category.<br>You can use this information to retrieve the full cost category information using `DescribeCostCategoryDefinition`.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `CostCategoryArn` | string | no | length 20..2048; pattern `^arn:aws[-a-z0-9]*:[a-z0-9]+:[-a-z0-9]*:[0-9]{12}:[-a-zA-Z0-9/:_]+$` | The unique identifier for your cost category. |
| `Name` | string | no | length 1..50; pattern `^(?! )[\p{L}\p{N}\p{Z}-_]*(?<! )$` |  |
| `EffectiveStart` | string | no | length 20..25; pattern `^\d{4}-\d\d-\d\dT\d\d:\d\d:\d\d(([+-]\d\d:\d\d)\|Z)$` | The cost category's effective start date. |
| `EffectiveEnd` | string | no | length 20..25; pattern `^\d{4}-\d\d-\d\dT\d\d:\d\d:\d\d(([+-]\d\d:\d\d)\|Z)$` | The cost category's effective end date. |
| `NumberOfRules` | integer | no | range 0..; model default `0` | The number of rules that are associated with a specific cost category. |
| `ProcessingStatus` | list<[CostCategoryProcessingStatus](shapes-1.md#costcategoryprocessingstatus)> | no |  | The list of processing statuses for Cost Management products for a specific cost category. |
| `Values` | list<string> | no |  | A list of unique cost category values in a specific cost category. |
| `DefaultValue` | string | no | length 1..50; pattern `^(?! )[\p{L}\p{N}\p{Z}-_]*(?<! )$` |  |
| `SupportedResourceTypes` | list<string> | no |  | The resource types supported by a specific cost category. The valid values are `billing:rispgroupsharing`, `billing:billingview`, `billing:creditsharing`, `billing:benefitlevelsharing`, and `billing:benefitgroupsharing`. |

### CostCategoryResourceAssociation

- Kind: structure
- A reference to a cost category association that contains information on an associated resource.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `ResourceArn` | string | no | length 20..2048; pattern `^arn:aws[-a-z0-9]*:[a-z0-9]+:[-a-z0-9]*:[0-9]{12}:[-a-zA-Z0-9/:_]+$` | The unique identifier for an associated resource. For benefit level sharing, the ARN is `arn:aws:billing::<accountId>:benefitlevelsharing/<ri\|sp>/<benefitId>/<prioritized\|restricted>` or `arn:aws:billing::<payerAccountId>:benefitlevelsharing/credit/<creditId>`. For a Reserved Instance, `<accountId>` is the management account. For a Savings Plan, it's the account that owns the Savings Plan. For benefit group sharing, the ARN is `arn:aws:billing::<payerAccountId>:benefitgroupsharing/<risp\|credit>/<payerAccountId>`. |
| `CostCategoryName` | string | no | length 1..50; pattern `^(?! )[\p{L}\p{N}\p{Z}-_]*(?<! )$` |  |
| `CostCategoryArn` | string | no | length 20..2048; pattern `^arn:aws[-a-z0-9]*:[a-z0-9]+:[-a-z0-9]*:[0-9]{12}:[-a-zA-Z0-9/:_]+$` | The unique identifier for your cost category. |

### CostCategoryRuleType

- Kind: enum

| Value | Description |
|---|---|
| `REGULAR` |  |
| `INHERITED_VALUE` |  |

### CostCategoryRuleVersion

- Kind: enum
- The rule schema version in this particular cost category.

| Value | Description |
|---|---|
| `CostCategoryExpression.v1` |  |

### CostCategorySplitChargeMethod

- Kind: enum

| Value | Description |
|---|---|
| `FIXED` |  |
| `PROPORTIONAL` |  |
| `EVEN` |  |

### CostCategorySplitChargeRule

- Kind: structure
- Use the split charge rule to split the cost of one cost category value across several other target values.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Source` | string | yes | length 0..1024; pattern `^[\S\s]*$` | The cost category value that you want to split. That value can't be used as a source or a target in other split charge rules. To indicate uncategorized costs, you can use an empty string as the source. |
| `Targets` | list<string> | yes | length 1..500 | The cost category values that you want to split costs across. These values can't be used as a source in other split charge rules. |
| `Method` | [CostCategorySplitChargeMethod](shapes-1.md#costcategorysplitchargemethod) | yes |  | The method that's used to define how to split your source costs across your targets.<br>`Proportional` – Allocates charges across your targets based on the proportional weighted cost of each target.<br>`Fixed` – Allocates charges across your targets based on your defined allocation percentage.<br>`Even` – Allocates costs evenly across all targets. |
| `Parameters` | list<[CostCategorySplitChargeRuleParameter](shapes-1.md#costcategorysplitchargeruleparameter)> | no | length 1..10 | The parameters for a split charge method. This is only required for the `FIXED` method.<br>For the `FIXED` method, specify one `ALLOCATION_PERCENTAGES` parameter with one value for each target, in the same order as `Targets`. Each value must be a positive number, and the values must add up to 100. Use `ALLOCATION_PERCENTAGES` only with the `FIXED` method. |

### CostCategorySplitChargeRuleParameter

- Kind: structure
- The parameters for a split charge method.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Type` | [CostCategorySplitChargeRuleParameterType](shapes-1.md#costcategorysplitchargeruleparametertype) | yes |  | The parameter type. |
| `Values` | list<string> | yes | length 1..500 | The parameter values. For `ALLOCATION_PERCENTAGES`, specify one percentage for each target, in the same order as `Targets`. The percentages must add up to 100. |

### CostCategorySplitChargeRuleParameterType

- Kind: enum

| Value | Description |
|---|---|
| `ALLOCATION_PERCENTAGES` |  |

### CostCategoryStatus

- Kind: enum

| Value | Description |
|---|---|
| `PROCESSING` |  |
| `APPLIED` |  |

### CostCategoryStatusComponent

- Kind: enum

| Value | Description |
|---|---|
| `COST_EXPLORER` |  |

### CostCategoryValues

- Kind: structure
- The Cost Categories values used for filtering the costs.<br>In operations that support `ABSENT`, such as `GetCostAndUsage`, you can filter on resources that aren't mapped to any Cost Categories. Set `MatchOptions` to `ABSENT` and omit `Key` and `Values`. Not all operations support `ABSENT`. For example, `GetReservationCoverage`, `GetSavingsPlansCoverage`, and cost category rules don't.<br>To filter on resources without a given Cost Categories key, set `MatchOptions` to `ABSENT`, specify the `Key`, and omit `Values`.<br>A `Key` without `Values` doesn't apply `ABSENT`. In Cost Explorer operations such as `GetCostAndUsage`, unless `MatchOptions` includes `ABSENT`, you must specify both `Key` and `Values`, or the request fails with a `ValidationException`.<br>If `MatchOptions` includes `ABSENT` and you also specify `Values`, the request fails with a `ValidationException`.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Key` | string | no | length 1..50; pattern `^(?! )[\p{L}\p{N}\p{Z}-_]*(?<! )$` |  |
| `Values` | list<string> | no |  | The specific value of the cost category. |
| `MatchOptions` | list<[MatchOption](shapes-1.md#matchoption)> | no |  | The match options that you can use to filter your results. The supported values depend on the operation. Refer to the documentation for each specific API to see what is supported. For example, `GetCostAndUsage` supports the following values:<br>- `EQUALS` - Matches values exactly.<br>- `ABSENT` - Matches costs that don't have a value for the key.<br>- `CASE_SENSITIVE` - Matches values with case sensitivity.<br>The default values for `MatchOptions` are `EQUALS` and `CASE_SENSITIVE`. |

### CostDriver

- Kind: structure
- Represents factors that contribute to cost variations between the baseline and comparison time periods, including the type of driver, an identifier of the driver, and associated metrics.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Type` | string | no | length 0..1024; pattern `^[\S\s]*$` | The category or classification of the cost driver.<br>Values include: BUNDLED_DISCOUNT, CREDIT, OUT_OF_CYCLE_CHARGE, REFUND, RECURRING_RESERVATION_FEE, RESERVATION_USAGE, RI_VOLUME_DISCOUNT, SAVINGS_PLAN_USAGE, SAVINGS_PLAN_RECURRING_FEE, SUPPORT_FEE, TAX, UPFRONT_RESERVATION_FEE, USAGE_CHANGE, COMMITMENT |
| `Name` | string | no | length 0..1024; pattern `^[\S\s]*$` | The specific identifier of the cost driver. |
| `Metrics` | map<string, [ComparisonMetricValue](shapes-1.md#comparisonmetricvalue)> | no |  | A mapping of metric names to their comparison values, measuring the impact of this cost driver. |

### Coverage

- Kind: structure
- The amount of instance usage that a reservation covered.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `CoverageHours` | [CoverageHours](shapes-1.md#coveragehours) | no |  | The amount of instance usage that the reservation covered, in hours. |
| `CoverageNormalizedUnits` | [CoverageNormalizedUnits](shapes-1.md#coveragenormalizedunits) | no |  | The amount of instance usage that the reservation covered, in normalized units. |
| `CoverageCost` | [CoverageCost](shapes-1.md#coveragecost) | no |  | The cost of the On-Demand Instance usage that reservations didn't cover, at public On-Demand rates. |

### CoverageByTime

- Kind: structure
- Reservation coverage for a specified period, in hours.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `TimePeriod` | [DateInterval](shapes-1.md#dateinterval) | no |  | The period that this coverage was used over. |
| `Groups` | list<[ReservationCoverageGroup](shapes-1.md#reservationcoveragegroup)> | no |  | The groups of instances that the reservation covered. |
| `Total` | [Coverage](shapes-1.md#coverage) | no |  | The total reservation coverage, in hours. |

### CoverageCost

- Kind: structure
- The cost of the On-Demand Instance usage that reservations didn't cover.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `OnDemandCost` | string | no |  | The cost of the On-Demand Instance usage that reservations didn't cover (the usage in `OnDemandHours`), at public On-Demand rates. It doesn't include Spot usage or usage that Savings Plans covered. This isn't your billed cost. It's 0 for usage that has no public On-Demand rate. |

### CoverageHours

- Kind: structure
- How long a running instance either used a reservation or was On-Demand.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `OnDemandHours` | string | no |  | The number of instance running hours that On-Demand Instances covered. |
| `ReservedHours` | string | no |  | The number of instance running hours that reservations covered. |
| `TotalRunningHours` | string | no |  | The total instance usage, in hours. |
| `CoverageHoursPercentage` | string | no |  | The percentage of instance hours that a reservation covered. |

### CoverageNormalizedUnits

- Kind: structure
- The amount of instance usage, in normalized units. You can use normalized units to see your EC2 usage for multiple sizes of instances in a uniform way. For example, suppose that you run an xlarge instance and a 2xlarge instance. If you run both instances for the same amount of time, the 2xlarge instance uses twice as much of your reservation as the xlarge instance, even though both instances show only one instance-hour. When you use normalized units instead of instance-hours, the xlarge instance used 8 normalized units, and the 2xlarge instance used 16 normalized units.<br>For more information, see [Modifying Reserved Instances](https://docs.aws.amazon.com/AWSEC2/latest/UserGuide/ri-modifying.html) in the Amazon Elastic Compute Cloud User Guide for Linux Instances.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `OnDemandNormalizedUnits` | string | no |  | The number of normalized units that are covered by On-Demand Instances instead of a reservation. |
| `ReservedNormalizedUnits` | string | no |  | The number of normalized units that a reservation covers. |
| `TotalRunningNormalizedUnits` | string | no |  | The total number of normalized units that you used. |
| `CoverageNormalizedUnitsPercentage` | string | no |  | The percentage of your used instance normalized units that a reservation covers. |

### DataUnavailableException

- Kind: structure (error, client)
- The requested data is unavailable.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Message` | string | no |  |  |

### DateInterval

- Kind: structure
- The time period of the request.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Start` | string | yes | length 0..40; pattern `^(\d{4}-\d{2}-\d{2})(T\d{2}:\d{2}:\d{2}Z)?$` | The beginning of the time period. The start date is inclusive. For example, if `start` is `2017-01-01`, Amazon Web Services retrieves cost and usage data starting at `2017-01-01` up to the end date. The start date must be equal to or no later than the current date to avoid a validation error. |
| `End` | string | yes | length 0..40; pattern `^(\d{4}-\d{2}-\d{2})(T\d{2}:\d{2}:\d{2}Z)?$` | The end of the time period. The end date is exclusive. For example, if `end` is `2017-05-01`, Amazon Web Services retrieves cost and usage data from the start date up to, but not including, `2017-05-01`. |

### Dimension

- Kind: enum

| Value | Description |
|---|---|
| `AZ` |  |
| `INSTANCE_TYPE` |  |
| `LINKED_ACCOUNT` |  |
| `PAYER_ACCOUNT` |  |
| `LINKED_ACCOUNT_NAME` |  |
| `OPERATION` |  |
| `PURCHASE_TYPE` |  |
| `REGION` |  |
| `SERVICE` |  |
| `SERVICE_CODE` |  |
| `USAGE_TYPE` |  |
| `USAGE_TYPE_GROUP` |  |
| `RECORD_TYPE` |  |
| `OPERATING_SYSTEM` |  |
| `TENANCY` |  |
| `SCOPE` |  |
| `PLATFORM` |  |
| `SUBSCRIPTION_ID` |  |
| `LEGAL_ENTITY_NAME` |  |
| `DEPLOYMENT_OPTION` |  |
| `DATABASE_ENGINE` |  |
| `CACHE_ENGINE` |  |
| `INSTANCE_TYPE_FAMILY` |  |
| `BILLING_ENTITY` |  |
| `RESERVATION_ID` |  |
| `RESOURCE_ID` |  |
| `RIGHTSIZING_TYPE` |  |
| `SAVINGS_PLANS_TYPE` |  |
| `SAVINGS_PLAN_ARN` |  |
| `PAYMENT_OPTION` |  |
| `AGREEMENT_END_DATE_TIME_AFTER` |  |
| `AGREEMENT_END_DATE_TIME_BEFORE` |  |
| `INVOICING_ENTITY` |  |
| `ANOMALY_TOTAL_IMPACT_ABSOLUTE` |  |
| `ANOMALY_TOTAL_IMPACT_PERCENTAGE` |  |
| `PRODUCT_ATTRIBUTE` |  |
| `IDENTITY_CENTER_USER` |  |
| `IAM_PRINCIPAL` |  |
| `IDENTITY_CENTER_GROUP` |  |

### DimensionValues

- Kind: structure
- The metadata that you can use to filter and group your results. You can use `GetDimensionValues` to find specific values.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Key` | [Dimension](shapes-1.md#dimension) | no |  | The names of the metadata types that you can use to filter and group your results. For example, `AZ` returns a list of Availability Zones.<br>Not all dimensions are supported in each API. Refer to the documentation for each specific API to see what is supported.<br>`LINKED_ACCOUNT_NAME` and `SERVICE_CODE` can only be used in [CostCategoryRule](https://docs.aws.amazon.com/aws-cost-management/latest/APIReference/API_CostCategoryRule.html).<br>`ANOMALY_TOTAL_IMPACT_ABSOLUTE` and `ANOMALY_TOTAL_IMPACT_PERCENTAGE` can only be used in [AnomalySubscriptions](https://docs.aws.amazon.com/aws-cost-management/latest/APIReference/API_AnomalySubscription.html).<br>Use `PRODUCT_ATTRIBUTE` only as the `Dimension` in `GetDimensionValues`. To filter or group by product attributes, use the `ProductAttributes` field of `Expression` or the `PRODUCT_ATTRIBUTE` group type. |
| `Values` | list<string> | no |  | The metadata values that you can use to filter and group your results. You can use `GetDimensionValues` to find specific values. |
| `MatchOptions` | list<[MatchOption](shapes-1.md#matchoption)> | no |  | The match options that you can use to filter your results.<br>The supported `MatchOptions` values depend on the operation. Refer to the documentation for each specific API to see what is supported. For example, for `Dimensions` filters, `GetCostAndUsage` supports only `EQUALS` and `CASE_SENSITIVE`. Other match options are supported only by specific operations, such as cost category rules and anomaly subscriptions.<br>The default values for `MatchOptions` are `EQUALS` and `CASE_SENSITIVE`. |

### DimensionValuesWithAttributes

- Kind: structure
- The metadata of a specific type that you can use to filter and group your results. You can use `GetDimensionValues` to find specific values.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Value` | string | no | length 0..1024; pattern `^[\S\s]*$` | The value of a dimension with a specific attribute. |
| `Attributes` | map<string, string> | no |  | The attribute that applies to a specific `Dimension`. |

### DiskResourceUtilization

- Kind: structure
- The field that contains a list of disk (local storage) metrics that are associated with the current instance.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `DiskReadOpsPerSecond` | string | no | length 0..1024; pattern `^[\S\s]*$` | The maximum number of read operations per second. |
| `DiskWriteOpsPerSecond` | string | no | length 0..1024; pattern `^[\S\s]*$` | The maximum number of write operations per second. |
| `DiskReadBytesPerSecond` | string | no | length 0..1024; pattern `^[\S\s]*$` | The maximum read throughput operations per second. |
| `DiskWriteBytesPerSecond` | string | no | length 0..1024; pattern `^[\S\s]*$` | The maximum write throughput operations per second. |

### DynamoDBCapacityDetails

- Kind: structure
- The DynamoDB reservations that Amazon Web Services recommends that you purchase.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `CapacityUnits` | string | no | length 0..1024; pattern `^[\S\s]*$` | The capacity unit of the recommended reservation. |
| `Region` | string | no | length 0..1024; pattern `^[\S\s]*$` | The Amazon Web Services Region of the recommended reservation. |

### EBSResourceUtilization

- Kind: structure
- The EBS field that contains a list of EBS metrics that are associated with the current instance.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `EbsReadOpsPerSecond` | string | no | length 0..1024; pattern `^[\S\s]*$` | The maximum number of read operations per second. |
| `EbsWriteOpsPerSecond` | string | no | length 0..1024; pattern `^[\S\s]*$` | The maximum number of write operations per second. |
| `EbsReadBytesPerSecond` | string | no | length 0..1024; pattern `^[\S\s]*$` | The maximum size of read operations per second |
| `EbsWriteBytesPerSecond` | string | no | length 0..1024; pattern `^[\S\s]*$` | The maximum size of write operations per second. |

### EC2InstanceDetails

- Kind: structure
- Details about the Amazon EC2 reservations that Amazon Web Services recommends that you purchase.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Family` | string | no | length 0..1024; pattern `^[\S\s]*$` | The instance family of the recommended reservation. |
| `InstanceType` | string | no | length 0..1024; pattern `^[\S\s]*$` | The type of instance that Amazon Web Services recommends. |
| `Region` | string | no | length 0..1024; pattern `^[\S\s]*$` | The Amazon Web Services Region of the recommended reservation. |
| `AvailabilityZone` | string | no | length 0..1024; pattern `^[\S\s]*$` | The Availability Zone of the recommended reservation. |
| `Platform` | string | no | length 0..1024; pattern `^[\S\s]*$` | The platform of the recommended reservation. The platform is the specific combination of operating system, license model, and software on an instance. |
| `Tenancy` | string | no | length 0..1024; pattern `^[\S\s]*$` | Determines whether the recommended reservation is dedicated or shared. |
| `CurrentGeneration` | boolean | no | model default `false` | Determines whether the recommendation is for a current-generation instance. |
| `SizeFlexEligible` | boolean | no | model default `false` | Determines whether the recommended reservation is size flexible. |

### EC2ResourceDetails

- Kind: structure
- Details on the Amazon EC2 Resource.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `HourlyOnDemandRate` | string | no | length 0..1024; pattern `^[\S\s]*$` | The hourly public On-Demand rate for the instance type. |
| `InstanceType` | string | no | length 0..1024; pattern `^[\S\s]*$` | The type of Amazon Web Services instance. |
| `Platform` | string | no | length 0..1024; pattern `^[\S\s]*$` | The platform of the Amazon Web Services instance. The platform is the specific combination of operating system, license model, and software on an instance. |
| `Region` | string | no | length 0..1024; pattern `^[\S\s]*$` | The Amazon Web Services Region of the instance. |
| `Sku` | string | no | length 0..1024; pattern `^[\S\s]*$` | The SKU of the product. |
| `Memory` | string | no | length 0..1024; pattern `^[\S\s]*$` | The memory capacity of the Amazon Web Services instance. |
| `NetworkPerformance` | string | no | length 0..1024; pattern `^[\S\s]*$` | The network performance capacity of the Amazon Web Services instance. |
| `Storage` | string | no | length 0..1024; pattern `^[\S\s]*$` | The disk storage of the Amazon Web Services instance. This doesn't include EBS storage. |
| `Vcpu` | string | no | length 0..1024; pattern `^[\S\s]*$` | The number of VCPU cores in the Amazon Web Services instance type. |

### EC2ResourceUtilization

- Kind: structure
- Utilization metrics for the instance.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `MaxCpuUtilizationPercentage` | string | no | length 0..1024; pattern `^[\S\s]*$` | The maximum observed or expected CPU utilization of the instance. |
| `MaxMemoryUtilizationPercentage` | string | no | length 0..1024; pattern `^[\S\s]*$` | The maximum observed or expected memory utilization of the instance. |
| `MaxStorageUtilizationPercentage` | string | no | length 0..1024; pattern `^[\S\s]*$` | The maximum observed or expected storage utilization of the instance. This doesn't include EBS storage. |
| `EBSResourceUtilization` | [EBSResourceUtilization](shapes-1.md#ebsresourceutilization) | no |  | The EBS field that contains a list of EBS metrics that are associated with the current instance. |
| `DiskResourceUtilization` | [DiskResourceUtilization](shapes-1.md#diskresourceutilization) | no |  | The field that contains a list of disk (local storage) metrics that are associated with the current instance. |
| `NetworkResourceUtilization` | [NetworkResourceUtilization](shapes-1.md#networkresourceutilization) | no |  | The network field that contains a list of network metrics that are associated with the current instance. |

### EC2Specification

- Kind: structure
- The Amazon EC2 hardware specifications that you want Amazon Web Services to provide recommendations for.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `OfferingClass` | [OfferingClass](shapes-1.md#offeringclass) | no |  | Indicates whether you want a recommendation for standard or convertible reservations. |

### ESInstanceDetails

- Kind: structure
- Details about the Amazon OpenSearch Service reservations that Amazon Web Services recommends that you purchase.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `InstanceClass` | string | no | length 0..1024; pattern `^[\S\s]*$` | The class of instance that Amazon Web Services recommends. |
| `InstanceSize` | string | no | length 0..1024; pattern `^[\S\s]*$` | The size of instance that Amazon Web Services recommends. |
| `Region` | string | no | length 0..1024; pattern `^[\S\s]*$` | The Amazon Web Services Region of the recommended reservation. |
| `CurrentGeneration` | boolean | no | model default `false` | Determines whether the recommendation is for a current-generation instance. |
| `SizeFlexEligible` | boolean | no | model default `false` | Determines whether the recommended reservation is size flexible. |

### ElastiCacheInstanceDetails

- Kind: structure
- Details about the Amazon ElastiCache reservations that Amazon Web Services recommends that you purchase.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Family` | string | no | length 0..1024; pattern `^[\S\s]*$` | The instance family of the recommended reservation. |
| `NodeType` | string | no | length 0..1024; pattern `^[\S\s]*$` | The type of node that Amazon Web Services recommends. |
| `Region` | string | no | length 0..1024; pattern `^[\S\s]*$` | The Amazon Web Services Region of the recommended reservation. |
| `ProductDescription` | string | no | length 0..1024; pattern `^[\S\s]*$` | The description of the recommended reservation. |
| `CurrentGeneration` | boolean | no | model default `false` | Determines whether the recommendation is for a current generation instance. |
| `SizeFlexEligible` | boolean | no | model default `false` | Determines whether the recommended reservation is size flexible. |

### ErrorCode

- Kind: enum

| Value | Description |
|---|---|
| `NO_USAGE_FOUND` |  |
| `INTERNAL_FAILURE` |  |
| `INVALID_SAVINGS_PLANS_TO_ADD` |  |
| `INVALID_SAVINGS_PLANS_TO_EXCLUDE` |  |
| `INVALID_ACCOUNT_ID` |  |

### FindingReasonCode

- Kind: enum

| Value | Description |
|---|---|
| `CPU_OVER_PROVISIONED` |  |
| `CPU_UNDER_PROVISIONED` |  |
| `MEMORY_OVER_PROVISIONED` |  |
| `MEMORY_UNDER_PROVISIONED` |  |
| `EBS_THROUGHPUT_OVER_PROVISIONED` |  |
| `EBS_THROUGHPUT_UNDER_PROVISIONED` |  |
| `EBS_IOPS_OVER_PROVISIONED` |  |
| `EBS_IOPS_UNDER_PROVISIONED` |  |
| `NETWORK_BANDWIDTH_OVER_PROVISIONED` |  |
| `NETWORK_BANDWIDTH_UNDER_PROVISIONED` |  |
| `NETWORK_PPS_OVER_PROVISIONED` |  |
| `NETWORK_PPS_UNDER_PROVISIONED` |  |
| `DISK_IOPS_OVER_PROVISIONED` |  |
| `DISK_IOPS_UNDER_PROVISIONED` |  |
| `DISK_THROUGHPUT_OVER_PROVISIONED` |  |
| `DISK_THROUGHPUT_UNDER_PROVISIONED` |  |

### ForecastResult

- Kind: structure
- The forecast that's created for your query.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `TimePeriod` | [DateInterval](shapes-1.md#dateinterval) | no |  | The period of time that the forecast covers. |
| `MeanValue` | string | no | length 0..1024; pattern `^[\S\s]*$` | The mean value of the forecast. |
| `PredictionIntervalLowerBound` | string | no | length 0..1024; pattern `^[\S\s]*$` | The lower limit for the prediction interval. |
| `PredictionIntervalUpperBound` | string | no | length 0..1024; pattern `^[\S\s]*$` | The upper limit for the prediction interval. |

### GenerationExistsException

- Kind: structure (error, client, HTTP 400)
- A request to generate a recommendation or analysis is already in progress.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Message` | string | no |  |  |

### GenerationStatus

- Kind: enum

| Value | Description |
|---|---|
| `SUCCEEDED` |  |
| `PROCESSING` |  |
| `FAILED` |  |

### GenerationSummary

- Kind: structure
- The summary of the Savings Plans recommendation generation.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `RecommendationId` | string | no | length 36..36; pattern `^[\S\s]{8}-[\S\s]{4}-[\S\s]{4}-[\S\s]{4}-[\S\s]{12}$` | Indicates the ID for this specific recommendation. |
| `GenerationStatus` | [GenerationStatus](shapes-1.md#generationstatus) | no |  | Indicates whether the recommendation generation succeeded, is processing, or failed. |
| `GenerationStartedTime` | string | no | length 20..25; pattern `^\d{4}-\d\d-\d\dT\d\d:\d\d:\d\d(([+-]\d\d:\d\d)\|Z)$` | Indicates the start time of the recommendation generation. |
| `GenerationCompletionTime` | string | no | length 20..25; pattern `^\d{4}-\d\d-\d\dT\d\d:\d\d:\d\d(([+-]\d\d:\d\d)\|Z)$` | Indicates the completion time of the recommendation generation. |
| `EstimatedCompletionTime` | string | no | length 20..25; pattern `^\d{4}-\d\d-\d\dT\d\d:\d\d:\d\d(([+-]\d\d:\d\d)\|Z)$` | Indicates the estimated time for when the recommendation generation will complete. |

### Granularity

- Kind: enum

| Value | Description |
|---|---|
| `DAILY` |  |
| `MONTHLY` |  |
| `HOURLY` |  |

### Group

- Kind: structure
- One level of grouped data in the results.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Keys` | list<string> | no |  | The keys that are included in this group. |
| `Metrics` | map<string, [MetricValue](shapes-1.md#metricvalue)> | no |  | The metrics that are included in this group. |

### GroupDefinition

- Kind: structure
- Represents a group when you specify a group by criteria or in the response to a query with a specific grouping.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Type` | [GroupDefinitionType](shapes-1.md#groupdefinitiontype) | no |  | The string that represents the type of group. |
| `Key` | string | no | length 0..1024; pattern `^[\S\s]*$` | The string that represents a key for a specified group. |

### GroupDefinitionType

- Kind: enum

| Value | Description |
|---|---|
| `DIMENSION` |  |
| `TAG` |  |
| `COST_CATEGORY` |  |
| `PRODUCT_ATTRIBUTE` |  |

### Impact

- Kind: structure
- The dollar value of the anomaly.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `MaxImpact` | double | yes | model default `0` | The maximum dollar value that's observed for an anomaly. |
| `TotalImpact` | double | no | model default `0` | The cumulative dollar difference between the total actual spend and total expected spend. It is calculated as `TotalActualSpend - TotalExpectedSpend`. |
| `TotalActualSpend` | double | no | range 0.0.. | The cumulative dollar amount that was actually spent during the anomaly. |
| `TotalExpectedSpend` | double | no | range 0.0.. | The cumulative dollar amount that was expected to be spent during the anomaly. It is calculated using advanced machine learning models to determine the typical spending pattern based on historical data for a customer. |
| `TotalImpactPercentage` | double | no | range 0.0.. | The cumulative percentage difference between the total actual spend and total expected spend. It is calculated as `(TotalImpact / TotalExpectedSpend) * 100`. When `TotalExpectedSpend` is zero, this field is omitted. Expected spend can be zero in situations such as when you start to use a service for the first time. |

### InstanceDetails

- Kind: structure
- Details about the reservations that Amazon Web Services recommends that you purchase.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `EC2InstanceDetails` | [EC2InstanceDetails](shapes-1.md#ec2instancedetails) | no |  | The Amazon EC2 reservations that Amazon Web Services recommends that you purchase. |
| `RDSInstanceDetails` | [RDSInstanceDetails](shapes-1.md#rdsinstancedetails) | no |  | The Amazon RDS reservations that Amazon Web Services recommends that you purchase. |
| `RedshiftInstanceDetails` | [RedshiftInstanceDetails](shapes-1.md#redshiftinstancedetails) | no |  | The Amazon Redshift reservations that Amazon Web Services recommends that you purchase. |
| `ElastiCacheInstanceDetails` | [ElastiCacheInstanceDetails](shapes-1.md#elasticacheinstancedetails) | no |  | The ElastiCache reservations that Amazon Web Services recommends that you purchase. |
| `ESInstanceDetails` | [ESInstanceDetails](shapes-1.md#esinstancedetails) | no |  | The Amazon OpenSearch Service reservations that Amazon Web Services recommends that you purchase. |
| `MemoryDBInstanceDetails` | [MemoryDBInstanceDetails](shapes-1.md#memorydbinstancedetails) | no |  | The MemoryDB reservations that Amazon Web Services recommends that you purchase. |

### InvalidNextTokenException

- Kind: structure (error, client)
- The pagination token is invalid. Try again without a pagination token.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Message` | string | no |  |  |

### LimitExceededException

- Kind: structure (error, client)
- You made too many calls in a short period of time. Try again later.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Message` | string | no |  |  |

### LookbackPeriodInDays

- Kind: enum

| Value | Description |
|---|---|
| `SEVEN_DAYS` |  |
| `THIRTY_DAYS` |  |
| `SIXTY_DAYS` |  |

### MatchOption

- Kind: enum

| Value | Description |
|---|---|
| `EQUALS` |  |
| `ABSENT` |  |
| `STARTS_WITH` |  |
| `ENDS_WITH` |  |
| `CONTAINS` |  |
| `CASE_SENSITIVE` |  |
| `CASE_INSENSITIVE` |  |
| `GREATER_THAN_OR_EQUAL` |  |

### MemoryDBInstanceDetails

- Kind: structure
- Details about the MemoryDB reservations that Amazon Web Services recommends that you purchase.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Family` | string | no | length 0..1024; pattern `^[\S\s]*$` | The instance family of the recommended reservation. |
| `NodeType` | string | no | length 0..1024; pattern `^[\S\s]*$` | The node type of the recommended reservation. |
| `Region` | string | no | length 0..1024; pattern `^[\S\s]*$` | The Amazon Web Services Region of the recommended reservation. |
| `CurrentGeneration` | boolean | no | model default `false` | Determines whether the recommendation is for a current generation instance. |
| `SizeFlexEligible` | boolean | no | model default `false` | Determines whether the recommended reservation is size flexible. |

### Metric

- Kind: enum

| Value | Description |
|---|---|
| `BLENDED_COST` |  |
| `UNBLENDED_COST` |  |
| `AMORTIZED_COST` |  |
| `NET_UNBLENDED_COST` |  |
| `NET_AMORTIZED_COST` |  |
| `USAGE_QUANTITY` |  |
| `NORMALIZED_USAGE_AMOUNT` |  |
| `LIST_COST` |  |
| `CONTRACTED_COST` |  |
| `BILLED_COST` |  |
| `PUBLIC_EQUIVALENT_BILLED_COST` |  |
| `PUBLIC_ON_DEMAND_COST` |  |
| `ESTIMATED_CONTRACTED_COST` |  |

### MetricValue

- Kind: structure
- The aggregated value for a metric.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Amount` | string | no |  | The actual number that represents the metric. |
| `Unit` | string | no |  | The unit that the metric is given in. |

### MonitorDimension

- Kind: enum

| Value | Description |
|---|---|
| `SERVICE` |  |
| `LINKED_ACCOUNT` |  |
| `TAG` |  |
| `COST_CATEGORY` |  |

### MonitorType

- Kind: enum

| Value | Description |
|---|---|
| `DIMENSIONAL` |  |
| `CUSTOM` |  |

### NetworkResourceUtilization

- Kind: structure
- The network field that contains a list of network metrics that are associated with the current instance.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `NetworkInBytesPerSecond` | string | no | length 0..1024; pattern `^[\S\s]*$` | The network inbound throughput utilization measured in Bytes per second (Bps). |
| `NetworkOutBytesPerSecond` | string | no | length 0..1024; pattern `^[\S\s]*$` | The network outbound throughput utilization measured in Bytes per second (Bps). |
| `NetworkPacketsInPerSecond` | string | no | length 0..1024; pattern `^[\S\s]*$` | The network inbound packets that are measured in packets per second. |
| `NetworkPacketsOutPerSecond` | string | no | length 0..1024; pattern `^[\S\s]*$` | The network outbound packets that are measured in packets per second. |

### NumericOperator

- Kind: enum

| Value | Description |
|---|---|
| `EQUAL` |  |
| `GREATER_THAN_OR_EQUAL` |  |
| `LESS_THAN_OR_EQUAL` |  |
| `GREATER_THAN` |  |
| `LESS_THAN` |  |
| `BETWEEN` |  |

### OfferingClass

- Kind: enum

| Value | Description |
|---|---|
| `STANDARD` |  |
| `CONVERTIBLE` |  |

### PaymentOption

- Kind: enum

| Value | Description |
|---|---|
| `NO_UPFRONT` |  |
| `PARTIAL_UPFRONT` |  |
| `ALL_UPFRONT` |  |
| `LIGHT_UTILIZATION` |  |
| `MEDIUM_UTILIZATION` |  |
| `HEAVY_UTILIZATION` |  |

### PlatformDifference

- Kind: enum

| Value | Description |
|---|---|
| `HYPERVISOR` |  |
| `NETWORK_INTERFACE` |  |
| `STORAGE_INTERFACE` |  |
| `INSTANCE_STORE_AVAILABILITY` |  |
| `VIRTUALIZATION_TYPE` |  |

### ProductAttributeValues

- Kind: structure
- The product attribute values that you can use to filter the costs of supported services. Currently, Amazon Bedrock is the only supported service.<br>The following product attribute keys are available for each supported service:<br>- Amazon Bedrock<br>- `provider` - The model provider, such as `Anthropic`, `Cohere`, or `OpenAI`.<br>- `model` - The model, such as `Claude Sonnet 5` or `Claude Haiku 4.5`.<br>- `inferenceType` - The type of inference usage, such as `Input tokens` or `Output tokens`.<br>- `feature` - The feature that was used, such as `On-demand Inference` or `Reranker`.<br>The following operations support product attributes: `GetCostAndUsage`, `GetCostAndUsageWithResources`, `GetDimensionValues` (in the `COST_AND_USAGE` context), `GetTags`, and `GetCostCategories`. Cost category rules also support product attributes. For more information, see [CostCategoryRule](https://docs.aws.amazon.com/aws-cost-management/latest/APIReference/API_CostCategoryRule.html).<br>Product attribute data is available for time periods that start on or after September 1, 2026. Requests for earlier time periods that use product attributes fail with a `DataUnavailableException`.<br>The `SERVICE` filter rules for product attributes depend on the operation:<br>- `GetCostAndUsage` and `GetCostAndUsageWithResources` - Optional.<br>- `GetDimensionValues` - Required when the filter includes `ProductAttributes`, for any `Dimension`. Otherwise, optional.<br>- `GetTags` and `GetCostCategories` - Required when the filter includes `ProductAttributes`.<br>A `SERVICE` filter must contain only supported services, or the request fails with a `ValidationException`. Service names are matched exactly. To list them, use `GetDimensionValues` with `Dimension` set to `SERVICE` and the same `TimePeriod`, for example with `SearchString` set to `Bedrock`.<br>The costs of a supported service can appear under multiple service names. When the `SERVICE` filter is optional, omit it so that your results include all of those costs.<br>For example, the following `Expression` filters for the costs of one model: `{ "ProductAttributes": { "Key": "model", "Values": [ "Claude Sonnet 5" ], "MatchOptions": [ "EQUALS" ] } }`

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Key` | string | yes | length 0..1024; pattern `^([a-zA-Z][a-zA-Z0-9]*)?$` | The name of the product attribute, such as `model`. The keys that are available depend on the service. For the keys of each supported service, see [`ProductAttributeValues`](https://docs.aws.amazon.com/aws-cost-management/latest/APIReference/API_ProductAttributeValues.html).<br>Keys are case-sensitive. A key that doesn't exist doesn't return an error: `EQUALS` matches no costs, and `ABSENT` matches all costs of supported services. |
| `Values` | list<string> | no | length 1..6000 | The specific values of the product attribute, such as `Claude Sonnet 5` for the `model` key. Values are matched exactly, including case. To list the values of a key, use `GetDimensionValues` with `Dimension` set to `PRODUCT_ATTRIBUTE` and `DimensionKey` set to the key.<br>To match costs that have no value for the key, set `MatchOptions` to `ABSENT` and omit `Values`. Otherwise, `Values` is required. |
| `MatchOptions` | list<[MatchOption](shapes-1.md#matchoption)> | no |  | The match options that you can use to filter your results. Valid values:<br>- `EQUALS` - Matches the values that you specify.<br>- `ABSENT` - Matches costs that have no value for the key. Omit `Values`.<br>- `CASE_SENSITIVE` - Use only with `EQUALS`. Values are always matched case-sensitively.<br>Default values are `EQUALS` and `CASE_SENSITIVE`. |

### RDSInstanceDetails

- Kind: structure
- Details about the Amazon RDS reservations that Amazon Web Services recommends that you purchase.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Family` | string | no | length 0..1024; pattern `^[\S\s]*$` | The instance family of the recommended reservation. |
| `InstanceType` | string | no | length 0..1024; pattern `^[\S\s]*$` | The type of instance that Amazon Web Services recommends. |
| `Region` | string | no | length 0..1024; pattern `^[\S\s]*$` | The Amazon Web Services Region of the recommended reservation. |
| `DatabaseEngine` | string | no | length 0..1024; pattern `^[\S\s]*$` | The database engine that the recommended reservation supports. |
| `DatabaseEdition` | string | no | length 0..1024; pattern `^[\S\s]*$` | The database edition that the recommended reservation supports. |
| `DeploymentOption` | string | no | length 0..1024; pattern `^[\S\s]*$` | Determines whether the recommendation is for a reservation in a single Availability Zone or a reservation with a backup in a second Availability Zone. |
| `LicenseModel` | string | no | length 0..1024; pattern `^[\S\s]*$` | The license model that the recommended reservation supports. |
| `CurrentGeneration` | boolean | no | model default `false` | Determines whether the recommendation is for a current-generation instance. |
| `SizeFlexEligible` | boolean | no | model default `false` | Determines whether the recommended reservation is size flexible. |
| `DeploymentModel` | string | no | length 0..1024; pattern `^[\S\s]*$` | Determines whether the recommendation is for a reservation for RDS Custom. |

### RecommendationDetailHourlyMetrics

- Kind: structure
- Contains the hourly metrics for the given recommendation over the lookback period.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `StartTime` | string | no | length 20..25; pattern `^\d{4}-\d\d-\d\dT\d\d:\d\d:\d\d(([+-]\d\d:\d\d)\|Z)$` |  |
| `EstimatedOnDemandCost` | string | no | length 0..1024; pattern `^[\S\s]*$` | The remaining On-Demand cost estimated to not be covered by the recommended Savings Plan, over the length of the lookback period. |
| `CurrentCoverage` | string | no | length 0..1024; pattern `^[\S\s]*$` | The current amount of Savings Plans eligible usage that the Savings Plan covered. |
| `EstimatedCoverage` | string | no | length 0..1024; pattern `^[\S\s]*$` | The estimated coverage amount based on the recommended Savings Plan. |
| `EstimatedNewCommitmentUtilization` | string | no | length 0..1024; pattern `^[\S\s]*$` | The estimated utilization for the recommended Savings Plan. |

### RecommendationTarget

- Kind: enum

| Value | Description |
|---|---|
| `SAME_INSTANCE_FAMILY` |  |
| `CROSS_INSTANCE_FAMILY` |  |

### RedshiftInstanceDetails

- Kind: structure
- Details about the Amazon Redshift reservations that Amazon Web Services recommends that you purchase.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Family` | string | no | length 0..1024; pattern `^[\S\s]*$` | The instance family of the recommended reservation. |
| `NodeType` | string | no | length 0..1024; pattern `^[\S\s]*$` | The type of node that Amazon Web Services recommends. |
| `Region` | string | no | length 0..1024; pattern `^[\S\s]*$` | The Amazon Web Services Region of the recommended reservation. |
| `CurrentGeneration` | boolean | no | model default `false` | Determines whether the recommendation is for a current-generation instance. |
| `SizeFlexEligible` | boolean | no | model default `false` | Determines whether the recommended reservation is size flexible. |

### RequestChangedException

- Kind: structure (error, client)
- Your request parameters changed between pages. Try again with the old parameters or without a pagination token.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Message` | string | no |  |  |

### ReservationAggregates

- Kind: structure
- The aggregated numbers for your reservation usage.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `UtilizationPercentage` | string | no |  | The percentage of reservation time that you used. |
| `UtilizationPercentageInUnits` | string | no |  | The percentage of Amazon EC2 reservation time that you used. It's converted to normalized units. Normalized units are available only for Amazon EC2 usage after November 11, 2017. |
| `PurchasedHours` | string | no |  | How many reservation hours that you purchased. |
| `PurchasedUnits` | string | no |  | The number of Amazon EC2 reservation hours that you purchased. It's converted to normalized units. Normalized units are available only for Amazon EC2 usage after November 11, 2017. |
| `TotalActualHours` | string | no |  | The total number of reservation hours that you used. |
| `TotalActualUnits` | string | no |  | The total number of Amazon EC2 reservation hours that you used. It's converted to normalized units. Normalized units are available only for Amazon EC2 usage after November 11, 2017. |
| `UnusedHours` | string | no |  | The number of reservation hours that you didn't use. |
| `UnusedUnits` | string | no |  | The number of Amazon EC2 reservation hours that you didn't use. It's converted to normalized units. Normalized units are available only for Amazon EC2 usage after November 11, 2017. |
| `OnDemandCostOfRIHoursUsed` | string | no |  | How much your reservation costs if charged On-Demand rates. |
| `NetRISavings` | string | no |  | How much you saved due to purchasing and utilizing reservation. Amazon Web Services calculates this by subtracting `TotalAmortizedFee` from `OnDemandCostOfRIHoursUsed`. |
| `TotalPotentialRISavings` | string | no |  | How much you might save if you use your entire reservation. |
| `AmortizedUpfrontFee` | string | no |  | The upfront cost of your reservation. It's amortized over the reservation period. |
| `AmortizedRecurringFee` | string | no |  | The monthly cost of your reservation. It's amortized over the reservation period. |
| `TotalAmortizedFee` | string | no |  | The total cost of your reservation. It's amortized over the reservation period. |
| `RICostForUnusedHours` | string | no |  | The cost of unused hours for your reservation. |
| `RealizedSavings` | string | no |  | The realized savings because of purchasing and using a reservation. |
| `UnrealizedSavings` | string | no |  | The unrealized savings because of purchasing and using a reservation. |

### ReservationCoverageGroup

- Kind: structure
- A group of reservations that share a set of attributes.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Attributes` | map<string, string> | no |  | The attributes for this group of reservations. |
| `Coverage` | [Coverage](shapes-1.md#coverage) | no |  | How much instance usage this group of reservations covered. |

### ReservationPurchaseRecommendationDetail

- Kind: structure
- Details about your recommended reservation purchase.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `AccountId` | string | no | length 0..1024; pattern `^[\S\s]*$` | The account that this Reserved Instance (RI) recommendation is for. |
| `InstanceDetails` | [InstanceDetails](shapes-1.md#instancedetails) | no |  | Details about the reservations that Amazon Web Services recommends that you purchase. |
| `RecommendedNumberOfInstancesToPurchase` | string | no | length 0..1024; pattern `^[\S\s]*$` | The number of instances that Amazon Web Services recommends that you purchase. |
| `RecommendedNormalizedUnitsToPurchase` | string | no | length 0..1024; pattern `^[\S\s]*$` | The number of normalized units that Amazon Web Services recommends that you purchase. |
| `MinimumNumberOfInstancesUsedPerHour` | string | no | length 0..1024; pattern `^[\S\s]*$` | The minimum number of instances that you used in an hour during the historical period. Amazon Web Services uses this to calculate your recommended reservation purchases. |
| `MinimumNormalizedUnitsUsedPerHour` | string | no | length 0..1024; pattern `^[\S\s]*$` | The minimum number of normalized units that you used in an hour during the historical period. Amazon Web Services uses this to calculate your recommended reservation purchases. |
| `MaximumNumberOfInstancesUsedPerHour` | string | no | length 0..1024; pattern `^[\S\s]*$` | The maximum number of instances that you used in an hour during the historical period. Amazon Web Services uses this to calculate your recommended reservation purchases. |
| `MaximumNormalizedUnitsUsedPerHour` | string | no | length 0..1024; pattern `^[\S\s]*$` | The maximum number of normalized units that you used in an hour during the historical period. Amazon Web Services uses this to calculate your recommended reservation purchases. |
| `AverageNumberOfInstancesUsedPerHour` | string | no | length 0..1024; pattern `^[\S\s]*$` | The average number of instances that you used in an hour during the historical period. Amazon Web Services uses this to calculate your recommended reservation purchases. |
| `AverageNormalizedUnitsUsedPerHour` | string | no | length 0..1024; pattern `^[\S\s]*$` | The average number of normalized units that you used in an hour during the historical period. Amazon Web Services uses this to calculate your recommended reservation purchases. |
| `AverageUtilization` | string | no | length 0..1024; pattern `^[\S\s]*$` | The average utilization of your instances. Amazon Web Services uses this to calculate your recommended reservation purchases. |
| `EstimatedBreakEvenInMonths` | string | no | length 0..1024; pattern `^[\S\s]*$` | How long Amazon Web Services estimates that it takes for this instance to start saving you money, in months. |
| `CurrencyCode` | string | no | length 0..1024; pattern `^[\S\s]*$` | The currency code that Amazon Web Services used to calculate the costs for this instance. |
| `EstimatedMonthlySavingsAmount` | string | no | length 0..1024; pattern `^[\S\s]*$` | How much Amazon Web Services estimates that this specific recommendation might save you in a month. |
| `EstimatedMonthlySavingsPercentage` | string | no | length 0..1024; pattern `^[\S\s]*$` | How much Amazon Web Services estimates that this specific recommendation might save you in a month, as a percentage of your overall costs. |
| `EstimatedMonthlyOnDemandCost` | string | no | length 0..1024; pattern `^[\S\s]*$` | How much Amazon Web Services estimates that you spend on On-Demand Instances in a month. |
| `EstimatedReservationCostForLookbackPeriod` | string | no | length 0..1024; pattern `^[\S\s]*$` | How much Amazon Web Services estimates that you might spend for all usage during the specified historical period if you had a reservation. |
| `UpfrontCost` | string | no | length 0..1024; pattern `^[\S\s]*$` | How much purchasing this instance costs you upfront. |
| `RecurringStandardMonthlyCost` | string | no | length 0..1024; pattern `^[\S\s]*$` | How much purchasing this instance costs you on a monthly basis. |
| `ReservedCapacityDetails` | [ReservedCapacityDetails](shapes-1.md#reservedcapacitydetails) | no |  | Details about the reservations that Amazon Web Services recommends that you purchase. |
| `RecommendedNumberOfCapacityUnitsToPurchase` | string | no | length 0..1024; pattern `^[\S\s]*$` | The number of reserved capacity units that Amazon Web Services recommends that you purchase. |
| `MinimumNumberOfCapacityUnitsUsedPerHour` | string | no | length 0..1024; pattern `^[\S\s]*$` | The minimum number of provisioned capacity units that you used in an hour during the historical period. Amazon Web Services uses this to calculate your recommended reservation purchases. |
| `MaximumNumberOfCapacityUnitsUsedPerHour` | string | no | length 0..1024; pattern `^[\S\s]*$` | The maximum number of provisioned capacity units that you used in an hour during the historical period. Amazon Web Services uses this to calculate your recommended reservation purchases. |
| `AverageNumberOfCapacityUnitsUsedPerHour` | string | no | length 0..1024; pattern `^[\S\s]*$` | The average number of provisioned capacity units that you used in an hour during the historical period. Amazon Web Services uses this to calculate your recommended reservation purchases. |

### ReservationPurchaseRecommendationMetadata

- Kind: structure
- Information about a recommendation, such as the timestamp for when Amazon Web Services made a specific recommendation.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `RecommendationId` | string | no | length 0..1024; pattern `^[\S\s]*$` | The ID for the recommendation. |
| `GenerationTimestamp` | string | no | length 0..1024; pattern `^[\S\s]*$` | The timestamp for when Amazon Web Services made the recommendation. |
| `AdditionalMetadata` | string | no | length 0..1024; pattern `^[\S\s]*$` | Additional metadata that might be applicable to the recommendation. |

### ReservationPurchaseRecommendationSummary

- Kind: structure
- A summary about this recommendation, such as the currency code, the amount that Amazon Web Services estimates that you could save, and the total amount of reservation to purchase.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `TotalEstimatedMonthlySavingsAmount` | string | no | length 0..1024; pattern `^[\S\s]*$` | The total amount that Amazon Web Services estimates that this recommendation could save you in a month. |
| `TotalEstimatedMonthlySavingsPercentage` | string | no | length 0..1024; pattern `^[\S\s]*$` | The total amount that Amazon Web Services estimates that this recommendation could save you in a month, as a percentage of your costs. |
| `CurrencyCode` | string | no | length 0..1024; pattern `^[\S\s]*$` | The currency code used for this recommendation. |

### ReservationUtilizationGroup

- Kind: structure
- A group of reservations that share a set of attributes.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Key` | string | no |  | The key for a specific reservation attribute. |
| `Value` | string | no |  | The value of a specific reservation attribute. |
| `Attributes` | map<string, string> | no |  | The attributes for this group of reservations. |
| `Utilization` | [ReservationAggregates](shapes-1.md#reservationaggregates) | no |  | How much you used this group of reservations. |

### ReservedCapacityDetails

- Kind: structure
- Details about the reservations that Amazon Web Services recommends that you purchase.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `DynamoDBCapacityDetails` | [DynamoDBCapacityDetails](shapes-1.md#dynamodbcapacitydetails) | no |  | The DynamoDB reservations that Amazon Web Services recommends that you purchase. |

### ResourceDetails

- Kind: structure
- Details for the resource.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `EC2ResourceDetails` | [EC2ResourceDetails](shapes-1.md#ec2resourcedetails) | no |  | Details for the Amazon EC2 resource. |

### ResourceNotFoundException

- Kind: structure (error, client, HTTP 404)
- The specified ARN in the request doesn't exist.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Message` | string | no |  |  |
| `ResourceName` | string | no | length 20..2048; pattern `^arn:aws[-a-z0-9]*:[a-z0-9]+:[-a-z0-9]*:[0-9]{12}:[-a-zA-Z0-9/:_]+$` |  |

### ResourceTag

- Kind: structure
- The tag structure that contains a tag key and value.<br>Note:<br>Tagging is supported only for the following Cost Explorer resource types: [`AnomalyMonitor`](https://docs.aws.amazon.com/aws-cost-management/latest/APIReference/API_AnomalyMonitor.html), [`AnomalySubscription`](https://docs.aws.amazon.com/aws-cost-management/latest/APIReference/API_AnomalySubscription.html), [`CostCategory`](https://docs.aws.amazon.com/aws-cost-management/latest/APIReference/API_CostCategory.html).

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Key` | string | yes | length 1..128; pattern `^([\p{L}\p{Z}\p{N}_.:/=+\-@]*)$` | The key that's associated with the tag. |
| `Value` | string | yes | length 0..256; pattern `^([\p{L}\p{Z}\p{N}_.:/=+\-@]*)$` | The value that's associated with the tag. |

### ResourceUtilization

- Kind: structure
- Resource utilization of current resource.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `EC2ResourceUtilization` | [EC2ResourceUtilization](shapes-1.md#ec2resourceutilization) | no |  | The utilization of current Amazon EC2 instance. |

### ResultByTime

- Kind: structure
- The result that's associated with a time period.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `TimePeriod` | [DateInterval](shapes-1.md#dateinterval) | no |  | The time period that the result covers. |
| `Total` | map<string, [MetricValue](shapes-1.md#metricvalue)> | no |  | The total amount of cost or usage accrued during the time period. |
| `Groups` | list<[Group](shapes-1.md#group)> | no |  | The groups that this time period includes. |
| `Estimated` | boolean | no | model default `false` | Determines whether the result is estimated. |

### RightsizingRecommendationConfiguration

- Kind: structure
- You can use `RightsizingRecommendationConfiguration` to customize recommendations across two attributes. You can choose to view recommendations for instances within the same instance families or across different instance families. You can also choose to view your estimated savings that are associated with recommendations with consideration of existing Savings Plans or Reserved Instance (RI) benefits, or neither.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `RecommendationTarget` | [RecommendationTarget](shapes-1.md#recommendationtarget) | yes |  | The option to see recommendations within the same instance family or recommendations for instances across other families. The default value is `SAME_INSTANCE_FAMILY`. |
| `BenefitsConsidered` | boolean | yes | model default `false` | The option to consider RI or Savings Plans discount benefits in your savings calculation. The default value is `TRUE`. |

### RightsizingRecommendationMetadata

- Kind: structure
- Metadata for a recommendation set.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `RecommendationId` | string | no | length 0..1024; pattern `^[\S\s]*$` | The ID for the recommendation. |
| `GenerationTimestamp` | string | no | length 0..1024; pattern `^[\S\s]*$` | The timestamp for when Amazon Web Services made the recommendation. |
| `LookbackPeriodInDays` | [LookbackPeriodInDays](shapes-1.md#lookbackperiodindays) | no |  | The number of days of previous usage that Amazon Web Services considers when making the recommendation. |
| `AdditionalMetadata` | string | no | length 0..1024; pattern `^[\S\s]*$` | Additional metadata that might be applicable to the recommendation. |

### RightsizingRecommendationSummary

- Kind: structure
- The summary of rightsizing recommendations

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `TotalRecommendationCount` | string | no | length 0..1024; pattern `^[\S\s]*$` | The total number of instance recommendations. |
| `EstimatedTotalMonthlySavingsAmount` | string | no | length 0..1024; pattern `^[\S\s]*$` | The estimated total savings resulting from modifications, on a monthly basis. |
| `SavingsCurrencyCode` | string | no | length 0..1024; pattern `^[\S\s]*$` | The currency code that Amazon Web Services used to calculate the savings. |
| `SavingsPercentage` | string | no | length 0..1024; pattern `^[\S\s]*$` | The savings percentage based on the recommended modifications. It's relative to the total On-Demand costs that are associated with these instances. |

### RightsizingType

- Kind: enum

| Value | Description |
|---|---|
| `TERMINATE` |  |
| `MODIFY` |  |

### RootCause

- Kind: structure
- The combination of Amazon Web Services service, linked account, linked account name, Region, and usage type where a cost anomaly is observed, along with the dollar and percentage amount of the anomaly impact. The linked account name will only be available when the account name can be identified.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Service` | string | no | length 0..1024; pattern `^[\S\s]*$` | The Amazon Web Services service name that's associated with the cost anomaly. |
| `Region` | string | no | length 0..1024; pattern `^[\S\s]*$` | The Amazon Web Services Region that's associated with the cost anomaly. |
| `LinkedAccount` | string | no | length 0..1024; pattern `^[\S\s]*$` | The member account value that's associated with the cost anomaly. |
| `LinkedAccountName` | string | no | length 0..1024; pattern `^[\S\s]*$` | The member account name value that's associated with the cost anomaly. |
| `UsageType` | string | no | length 0..1024; pattern `^[\S\s]*$` | The `UsageType` value that's associated with the cost anomaly. |
| `Impact` | [RootCauseImpact](shapes-1.md#rootcauseimpact) | no |  | The dollar impact for the root cause. |

### RootCauseImpact

- Kind: structure
- The dollar value of the root cause.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Contribution` | double | yes | model default `0` | The dollar amount that this root cause contributed to the anomaly's TotalImpact. |

### SavingsPlansAmortizedCommitment

- Kind: structure
- The amortized amount of Savings Plans purchased in a specific account during a specific time interval.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `AmortizedRecurringCommitment` | string | no | length 0..1024; pattern `^[\S\s]*$` | The amortized amount of your Savings Plans commitment that was purchased with either a `Partial` or a `NoUpfront`. |
| `AmortizedUpfrontCommitment` | string | no | length 0..1024; pattern `^[\S\s]*$` | The amortized amount of your Savings Plans commitment that was purchased with an `Upfront` or `PartialUpfront` Savings Plans. |
| `TotalAmortizedCommitment` | string | no | length 0..1024; pattern `^[\S\s]*$` | The total amortized amount of your Savings Plans commitment, regardless of your Savings Plans purchase method. |

### SavingsPlansCoverage

- Kind: structure
- The amount of Savings Plans eligible usage that's covered by Savings Plans. All calculations consider the On-Demand equivalent of your Savings Plans usage.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Attributes` | map<string, string> | no |  | The attribute that applies to a specific `Dimension`. |
| `Coverage` | [SavingsPlansCoverageData](shapes-1.md#savingsplanscoveragedata) | no |  | The amount of Savings Plans eligible usage that the Savings Plans covered. |
| `TimePeriod` | [DateInterval](shapes-1.md#dateinterval) | no |  |  |

### SavingsPlansCoverageData

- Kind: structure
- Specific coverage percentage, On-Demand costs, and spend covered by Savings Plans, and total Savings Plans costs for an account.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `SpendCoveredBySavingsPlans` | string | no | length 0..1024; pattern `^[\S\s]*$` | The amount of your Amazon Web Services usage that's covered by a Savings Plans. |
| `OnDemandCost` | string | no | length 0..1024; pattern `^[\S\s]*$` | The cost of your Amazon Web Services usage at the public On-Demand rate. |
| `TotalCost` | string | no | length 0..1024; pattern `^[\S\s]*$` | The total cost of your Amazon Web Services usage, regardless of your purchase option. |
| `CoveragePercentage` | string | no | length 0..1024; pattern `^[\S\s]*$` | The percentage of your existing Savings Plans covered usage, divided by all of your eligible Savings Plans usage in an account (or set of accounts). |

### SavingsPlansDataType

- Kind: enum

| Value | Description |
|---|---|
| `ATTRIBUTES` |  |
| `UTILIZATION` |  |
| `AMORTIZED_COMMITMENT` |  |
| `SAVINGS` |  |

### SavingsPlansDetails

- Kind: structure
- The attribute details on a specific Savings Plan.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Region` | string | no | length 0..1024; pattern `^[\S\s]*$` | A collection of Amazon Web Services resources in a geographic area. Each Amazon Web Services Region is isolated and independent of the other Regions. |
| `InstanceFamily` | string | no | length 0..1024; pattern `^[\S\s]*$` | A group of instance types that Savings Plans applies to. |
| `OfferingId` | string | no | length 0..1024; pattern `^[\S\s]*$` | The unique ID that's used to distinguish Savings Plans from one another. |

### SavingsPlansPurchaseAnalysisDetails

- Kind: structure
- Details about the Savings Plans purchase analysis.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `CurrencyCode` | string | no | length 0..1024; pattern `^[\S\s]*$` | The currency code used for the analysis. |
| `LookbackPeriodInHours` | string | no | length 0..1024; pattern `^[\S\s]*$` | The lookback period in hours that's used to generate the analysis. |
| `CurrentAverageCoverage` | string | no | length 0..1024; pattern `^[\S\s]*$` | The average value of hourly coverage over the lookback period. |
| `CurrentAverageHourlyOnDemandSpend` | string | no | length 0..1024; pattern `^[\S\s]*$` | The average value of hourly On-Demand spend over the lookback period. |
| `CurrentMaximumHourlyOnDemandSpend` | string | no | length 0..1024; pattern `^[\S\s]*$` | The highest value of hourly On-Demand spend over the lookback period. |
| `CurrentMinimumHourlyOnDemandSpend` | string | no | length 0..1024; pattern `^[\S\s]*$` | The lowest value of hourly On-Demand spend over the lookback period. |
| `CurrentOnDemandSpend` | string | no | length 0..1024; pattern `^[\S\s]*$` | The current total On-Demand spend over the lookback period. |
| `ExistingHourlyCommitment` | string | no | length 0..1024; pattern `^[\S\s]*$` | The existing hourly commitment for the Savings Plan type. |
| `HourlyCommitmentToPurchase` | string | no | length 0..1024; pattern `^[\S\s]*$` | The recommended or custom hourly commitment. |
| `EstimatedAverageCoverage` | string | no | length 0..1024; pattern `^[\S\s]*$` | The estimated coverage of the Savings Plan. |
| `EstimatedAverageUtilization` | string | no | length 0..1024; pattern `^[\S\s]*$` | The estimated utilization of the Savings Plan. |
| `EstimatedMonthlySavingsAmount` | string | no | length 0..1024; pattern `^[\S\s]*$` | The estimated monthly savings amount based on the Savings Plan. |
| `EstimatedOnDemandCost` | string | no | length 0..1024; pattern `^[\S\s]*$` | The remaining On-Demand cost estimated to not be covered by the Savings Plan over the length of the lookback period. |
| `EstimatedOnDemandCostWithCurrentCommitment` | string | no | length 0..1024; pattern `^[\S\s]*$` | The estimated On-Demand cost you expect with no additional commitment based on your usage of the selected time period and the Savings Plan you own. |
| `EstimatedROI` | string | no | length 0..1024; pattern `^[\S\s]*$` | The estimated return on investment that's based on the Savings Plan and estimated savings. This is calculated as estimatedSavingsAmount/estimatedSPCost\*100. |
| `EstimatedSavingsAmount` | string | no | length 0..1024; pattern `^[\S\s]*$` | The estimated savings amount that's based on the Savings Plan over the length of the lookback period. |
| `EstimatedSavingsPercentage` | string | no | length 0..1024; pattern `^[\S\s]*$` | The estimated savings percentage relative to the total cost over the cost calculation lookback period. |
| `EstimatedCommitmentCost` | string | no | length 0..1024; pattern `^[\S\s]*$` | The estimated cost of the Savings Plan over the length of the lookback period. |
| `LatestUsageTimestamp` | string | no | length 0..1024; pattern `^[\S\s]*$` | The date and time of the last hour that went into the analysis. |
| `UpfrontCost` | string | no | length 0..1024; pattern `^[\S\s]*$` | The upfront cost of the Savings Plan based on the selected payment option. |
| `AdditionalMetadata` | string | no | length 0..1024; pattern `^[\S\s]*$` | Additional metadata that might be applicable to the commitment. |
| `MetricsOverLookbackPeriod` | list<[RecommendationDetailHourlyMetrics](shapes-1.md#recommendationdetailhourlymetrics)> | no |  | The related hourly cost, coverage, and utilization metrics over the lookback period. |

### SavingsPlansPurchaseRecommendationDetail

- Kind: structure
- Details for your recommended Savings Plans.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `SavingsPlansDetails` | [SavingsPlansDetails](shapes-1.md#savingsplansdetails) | no |  | Details for your recommended Savings Plans. |
| `AccountId` | string | no | length 0..1024; pattern `^[\S\s]*$` | The `AccountID` the recommendation is generated for. |
| `UpfrontCost` | string | no | length 0..1024; pattern `^[\S\s]*$` | The upfront cost of the recommended Savings Plans, based on the selected payment option. |
| `EstimatedROI` | string | no | length 0..1024; pattern `^[\S\s]*$` | The estimated return on investment that's based on the recommended Savings Plans that you purchased. This is calculated as `estimatedSavingsAmount`/ `estimatedSPCost`\*100. |
| `CurrencyCode` | string | no | length 0..1024; pattern `^[\S\s]*$` | The currency code that Amazon Web Services used to generate the recommendations and present potential savings. |
| `EstimatedSPCost` | string | no | length 0..1024; pattern `^[\S\s]*$` | The cost of the recommended Savings Plans over the length of the lookback period. |
| `EstimatedOnDemandCost` | string | no | length 0..1024; pattern `^[\S\s]*$` | The remaining On-Demand cost estimated to not be covered by the recommended Savings Plans, over the length of the lookback period. |
| `EstimatedOnDemandCostWithCurrentCommitment` | string | no | length 0..1024; pattern `^[\S\s]*$` | The estimated On-Demand costs you expect with no additional commitment, based on your usage of the selected time period and the Savings Plans you own. |
| `EstimatedSavingsAmount` | string | no | length 0..1024; pattern `^[\S\s]*$` | The estimated savings amount that's based on the recommended Savings Plans over the length of the lookback period. |
| `EstimatedSavingsPercentage` | string | no | length 0..1024; pattern `^[\S\s]*$` | The estimated savings percentage relative to the total cost of applicable On-Demand usage over the lookback period. |
| `HourlyCommitmentToPurchase` | string | no | length 0..1024; pattern `^[\S\s]*$` | The recommended hourly commitment level for the Savings Plans type and the configuration that's based on the usage during the lookback period. |
| `EstimatedAverageUtilization` | string | no | length 0..1024; pattern `^[\S\s]*$` | The estimated utilization of the recommended Savings Plans. |
| `EstimatedMonthlySavingsAmount` | string | no | length 0..1024; pattern `^[\S\s]*$` | The estimated monthly savings amount based on the recommended Savings Plans. |
| `CurrentMinimumHourlyOnDemandSpend` | string | no | length 0..1024; pattern `^[\S\s]*$` | The lowest value of hourly On-Demand spend over the lookback period of the applicable usage type. |
| `CurrentMaximumHourlyOnDemandSpend` | string | no | length 0..1024; pattern `^[\S\s]*$` | The highest value of hourly On-Demand spend over the lookback period of the applicable usage type. |
| `CurrentAverageHourlyOnDemandSpend` | string | no | length 0..1024; pattern `^[\S\s]*$` | The average value of hourly On-Demand spend over the lookback period of the applicable usage type. |
| `RecommendationDetailId` | string | no | length 36..36; pattern `^[\S\s]{8}-[\S\s]{4}-[\S\s]{4}-[\S\s]{4}-[\S\s]{12}$` | Contains detailed information about a specific Savings Plan recommendation. |

### SavingsPlansPurchaseRecommendationMetadata

- Kind: structure
- Metadata about your Savings Plans Purchase Recommendations.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `RecommendationId` | string | no | length 0..1024; pattern `^[\S\s]*$` | The unique identifier for the recommendation set. |
| `GenerationTimestamp` | string | no | length 0..1024; pattern `^[\S\s]*$` | The timestamp that shows when the recommendations were generated. |
| `AdditionalMetadata` | string | no | length 0..1024; pattern `^[\S\s]*$` | Additional metadata that might be applicable to the recommendation. |

### SavingsPlansPurchaseRecommendationSummary

- Kind: structure
- Summary metrics for your Savings Plans Purchase Recommendations.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `EstimatedROI` | string | no | length 0..1024; pattern `^[\S\s]*$` | The estimated return on investment that's based on the recommended Savings Plans and estimated savings. |
| `CurrencyCode` | string | no | length 0..1024; pattern `^[\S\s]*$` | The currency code that Amazon Web Services used to generate the recommendations and present potential savings. |
| `EstimatedTotalCost` | string | no | length 0..1024; pattern `^[\S\s]*$` | The estimated total cost of the usage after purchasing the recommended Savings Plans. This is a sum of the cost of Savings Plans during this term, and the remaining On-Demand usage. |
| `CurrentOnDemandSpend` | string | no | length 0..1024; pattern `^[\S\s]*$` | The current total on demand spend of the applicable usage types over the lookback period. |
| `EstimatedSavingsAmount` | string | no | length 0..1024; pattern `^[\S\s]*$` | The estimated total savings over the lookback period, based on the purchase of the recommended Savings Plans. |
| `TotalRecommendationCount` | string | no | length 0..1024; pattern `^[\S\s]*$` | The aggregate number of Savings Plans recommendations that exist for your account. |
| `DailyCommitmentToPurchase` | string | no | length 0..1024; pattern `^[\S\s]*$` | The recommended Savings Plans cost on a daily (24 hourly) basis. |
| `HourlyCommitmentToPurchase` | string | no | length 0..1024; pattern `^[\S\s]*$` | The recommended hourly commitment that's based on the recommendation parameters. |
| `EstimatedSavingsPercentage` | string | no | length 0..1024; pattern `^[\S\s]*$` | The estimated savings relative to the total cost of On-Demand usage, over the lookback period. This is calculated as `estimatedSavingsAmount`/ `CurrentOnDemandSpend`\*100. |
| `EstimatedMonthlySavingsAmount` | string | no | length 0..1024; pattern `^[\S\s]*$` | The estimated monthly savings amount that's based on the recommended Savings Plans purchase. |
| `EstimatedOnDemandCostWithCurrentCommitment` | string | no | length 0..1024; pattern `^[\S\s]*$` | The estimated On-Demand costs you expect with no additional commitment. It's based on your usage of the selected time period and the Savings Plans you own. |

### SavingsPlansSavings

- Kind: structure
- The amount of savings that you're accumulating, against the public On-Demand rate of the usage accrued in an account.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `NetSavings` | string | no | length 0..1024; pattern `^[\S\s]*$` | The savings amount that you're accumulating for the usage that's covered by a Savings Plans, when compared to the On-Demand equivalent of the same usage. |
| `OnDemandCostEquivalent` | string | no | length 0..1024; pattern `^[\S\s]*$` | How much the amount that the usage would have cost if it was accrued at the On-Demand rate. |

### SavingsPlansUtilization

- Kind: structure
- The measurement of how well you're using your existing Savings Plans.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `TotalCommitment` | string | no | length 0..1024; pattern `^[\S\s]*$` | The total amount of Savings Plans commitment that's been purchased in an account (or set of accounts). |
| `UsedCommitment` | string | no | length 0..1024; pattern `^[\S\s]*$` | The amount of your Savings Plans commitment that was consumed from Savings Plans eligible usage in a specific period. |
| `UnusedCommitment` | string | no | length 0..1024; pattern `^[\S\s]*$` | The amount of your Savings Plans commitment that wasn't consumed from Savings Plans eligible usage in a specific period. |
| `UtilizationPercentage` | string | no | length 0..1024; pattern `^[\S\s]*$` | The amount of `UsedCommitment` divided by the `TotalCommitment` for your Savings Plans. |

### SavingsPlansUtilizationAggregates

- Kind: structure
- The aggregated utilization metrics for your Savings Plans usage.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Utilization` | [SavingsPlansUtilization](shapes-1.md#savingsplansutilization) | yes |  | A ratio of your effectiveness of using existing Savings Plans to apply to workloads that are Savings Plans eligible. |
| `Savings` | [SavingsPlansSavings](shapes-1.md#savingsplanssavings) | no |  | The amount that's saved by using existing Savings Plans. Savings returns both net savings from Savings Plans and also the `onDemandCostEquivalent` of the Savings Plans when considering the utilization rate. |
| `AmortizedCommitment` | [SavingsPlansAmortizedCommitment](shapes-1.md#savingsplansamortizedcommitment) | no |  | The total amortized commitment for a Savings Plans. This includes the sum of the upfront and recurring Savings Plans fees. |

### SavingsPlansUtilizationByTime

- Kind: structure
- The amount of Savings Plans utilization (in hours).

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `TimePeriod` | [DateInterval](shapes-1.md#dateinterval) | yes |  |  |
| `Utilization` | [SavingsPlansUtilization](shapes-1.md#savingsplansutilization) | yes |  | A ratio of your effectiveness of using existing Savings Plans to apply to workloads that are Savings Plans eligible. |
| `Savings` | [SavingsPlansSavings](shapes-1.md#savingsplanssavings) | no |  | The amount that's saved by using existing Savings Plans. Savings returns both net savings from Savings Plans and also the `onDemandCostEquivalent` of the Savings Plans when considering the utilization rate. |
| `AmortizedCommitment` | [SavingsPlansAmortizedCommitment](shapes-1.md#savingsplansamortizedcommitment) | no |  | The total amortized commitment for a Savings Plans. This includes the sum of the upfront and recurring Savings Plans fees. |

## Notes

- Source: https://github.com/aws/api-models-aws/blob/b62fee37db08daa9e8155b8217b59c755bf40ea0/models/cost-explorer/service/2017-10-25/cost-explorer-2017-10-25.json (api-models-aws commit `b62fee37db08daa9e8155b8217b59c755bf40ea0`, 2026-12-22).

## Related

- [README](README.md)
