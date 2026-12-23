---
source: https://github.com/aws/api-models-aws/blob/b62fee37db08daa9e8155b8217b59c755bf40ea0/models/cost-explorer/service/2017-10-25/cost-explorer-2017-10-25.json
---

# AWS Cost Explorer Service data types (cost-explorer) (part 2/2)

## Signature / Usage

Structures, unions, enums and errors referenced by the operations of `cost-explorer`.

Snippet taken from https://github.com/aws/api-models-aws/blob/b62fee37db08daa9e8155b8217b59c755bf40ea0/models/cost-explorer/service/2017-10-25/cost-explorer-2017-10-25.json#L11627-L11638 (shape `UnresolvableUsageUnitException`, lines 11627-11638 of the model file, verbatim):

```json
    "com.amazonaws.costexplorer#UnresolvableUsageUnitException": {
      "type": "structure",
      "members": {
        "Message": {
          "target": "com.amazonaws.costexplorer#ErrorMessage"
        }
      },
      "traits": {
        "smithy.api#documentation": "<p>Cost Explorer was unable to identify the usage unit. Provide\n                <code>UsageType/UsageTypeGroup</code> filter selections that contain matching units,\n            for example: <code>hours</code>.</p>",
        "smithy.api#error": "client"
      }
    },
```

## Options / Props

### AnalysisSummary

- Kind: structure
- A summary of the analysis.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `EstimatedCompletionTime` | string | no | length 20..25; pattern `^\d{4}-\d\d-\d\dT\d\d:\d\d:\d\d(([+-]\d\d:\d\d)\|Z)$` | The estimated time for when the analysis will complete. |
| `AnalysisCompletionTime` | string | no | length 20..25; pattern `^\d{4}-\d\d-\d\dT\d\d:\d\d:\d\d(([+-]\d\d:\d\d)\|Z)$` | The completion time of the analysis. |
| `AnalysisStartedTime` | string | no | length 20..25; pattern `^\d{4}-\d\d-\d\dT\d\d:\d\d:\d\d(([+-]\d\d:\d\d)\|Z)$` | The start time of the analysis. |
| `AnalysisStatus` | [AnalysisStatus](shapes-1.md#analysisstatus) | no |  | The status of the analysis. |
| `ErrorCode` | [ErrorCode](shapes-1.md#errorcode) | no |  | The error code used for the analysis. |
| `AnalysisId` | string | no | length 36..36; pattern `^[\S\s]{8}-[\S\s]{4}-[\S\s]{4}-[\S\s]{4}-[\S\s]{12}$` | The analysis ID that's associated with the commitment purchase analysis. |
| `CommitmentPurchaseAnalysisConfiguration` | [CommitmentPurchaseAnalysisConfiguration](shapes-2.md#commitmentpurchaseanalysisconfiguration) | no |  | The configuration for the commitment purchase analysis. |

### AnomalyMonitor

- Kind: structure
- This object continuously inspects your account's cost data for anomalies. It's based on `MonitorType` and `MonitorSpecification`. The content consists of detailed metadata and the current status of the monitor object.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `MonitorArn` | string | no | length 0..1024; pattern `^[\S\s]*$` | The Amazon Resource Name (ARN) value. |
| `MonitorName` | string | yes | length 0..1024; pattern `^[\S\s]*$` | The name of the monitor. |
| `CreationDate` | string | no | length 0..40; pattern `^(\d{4}-\d{2}-\d{2})(T\d{2}:\d{2}:\d{2}Z)?$` | The date when the monitor was created. |
| `LastUpdatedDate` | string | no | length 0..40; pattern `^(\d{4}-\d{2}-\d{2})(T\d{2}:\d{2}:\d{2}Z)?$` | The date when the monitor was last updated. |
| `LastEvaluatedDate` | string | no | length 0..40; pattern `^(\d{4}-\d{2}-\d{2})(T\d{2}:\d{2}:\d{2}Z)?$` | The date when the monitor last evaluated for anomalies. |
| `MonitorType` | [MonitorType](shapes-1.md#monitortype) | yes |  | The type of the monitor.<br>Set this to `DIMENSIONAL` for an Amazon Web Services managed monitor. Amazon Web Services managed monitors automatically track up to the top 5,000 values by cost within a dimension of your choosing. Each dimension value is evaluated independently. If you start incurring cost in a new value of your chosen dimension, it will automatically be analyzed by an Amazon Web Services managed monitor.<br>Set this to `CUSTOM` for a customer managed monitor. Customer managed monitors let you select specific dimension values that get monitored in aggregate.<br>For more information about monitor types, see [Monitor types](https://docs.aws.amazon.com/cost-management/latest/userguide/getting-started-ad.html#monitor-type-def) in the Billing and Cost Management User Guide. |
| `MonitorDimension` | [MonitorDimension](shapes-1.md#monitordimension) | no |  | For customer managed monitors, do not specify this field.<br>For Amazon Web Services managed monitors, this field controls which cost dimension is automatically analyzed by the monitor. For `TAG` and `COST_CATEGORY` dimensions, you must also specify MonitorSpecification to configure the specific tag or cost category key to analyze. |
| `MonitorSpecification` | [Expression](shapes-2.md#expression) | no |  | An [Expression](https://docs.aws.amazon.com/aws-cost-management/latest/APIReference/API_Expression.html) object used to control what costs the monitor analyzes for anomalies.<br>For Amazon Web Services managed monitors:<br>- If MonitorDimension is `SERVICE` or `LINKED_ACCOUNT`, do not specify this field<br>- If MonitorDimension is `TAG`, set this field to `{ "Tags": { "Key": "your tag key" } }`<br>- If MonitorDimension is `COST_CATEGORY`, set this field to `{ "CostCategories": { "Key": "your cost category key" } }`<br>For customer managed monitors:<br>- To track linked accounts, set this field to `{ "Dimensions": { "Key": "LINKED_ACCOUNT", "Values": [ "your list of up to 10 account IDs" ] } }`<br>- To track cost allocation tags, set this field to `{ "Tags": { "Key": "your tag key", "Values": [ "your list of up to 10 tag values" ] } }`<br>- To track cost categories, set this field to`{ "CostCategories": { "Key": "your cost category key", "Values": [ "your cost category value" ] } }` |
| `DimensionalValueCount` | integer | no | range 0..; model default `0` | The value for evaluated dimensions. |

### AnomalySubscription

- Kind: structure
- An `AnomalySubscription` resource (also referred to as an alert subscription) sends notifications about specific anomalies that meet an alerting criteria defined by you.<br>You can specify the frequency of the alerts and the subscribers to notify.<br>Anomaly subscriptions can be associated with one or more [`AnomalyMonitor`](https://docs.aws.amazon.com/aws-cost-management/latest/APIReference/API_AnomalyMonitor.html) resources, and they only send notifications about anomalies detected by those associated monitors. You can also configure a threshold to further control which anomalies are included in the notifications.<br>Anomalies that don’t exceed the chosen threshold and therefore don’t trigger notifications from an anomaly subscription will still be available on the console and from the [`GetAnomalies`](https://docs.aws.amazon.com/aws-cost-management/latest/APIReference/API_GetAnomalies.html) API.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `SubscriptionArn` | string | no | length 0..1024; pattern `^[\S\s]*$` | The `AnomalySubscription` Amazon Resource Name (ARN). |
| `AccountId` | string | no | length 0..1024; pattern `^[\S\s]*$` | Your unique account identifier. |
| `MonitorArnList` | list<string> | yes |  | A list of cost anomaly monitors. |
| `Subscribers` | list<[Subscriber](shapes-2.md#subscriber)> | yes |  | A list of subscribers to notify. |
| `Threshold` | double | no | range 0.0..; deprecated: Threshold has been deprecated in favor of ThresholdExpression | (deprecated)<br>An absolute dollar value that must be exceeded by the anomaly's total impact (see [Impact](https://docs.aws.amazon.com/aws-cost-management/latest/APIReference/API_Impact.html) for more details) for an anomaly notification to be generated.<br>This field has been deprecated. To specify a threshold, use ThresholdExpression. Continued use of Threshold will be treated as shorthand syntax for a ThresholdExpression.<br>One of Threshold or ThresholdExpression is required for this resource. You cannot specify both. |
| `Frequency` | [AnomalySubscriptionFrequency](shapes-1.md#anomalysubscriptionfrequency) | yes |  | The frequency that anomaly notifications are sent. Notifications are sent either over email (for DAILY and WEEKLY frequencies) or SNS (for IMMEDIATE frequency). For more information, see [Creating an Amazon SNS topic for anomaly notifications](https://docs.aws.amazon.com/cost-management/latest/userguide/ad-SNS.html). |
| `SubscriptionName` | string | yes | length 0..1024; pattern `^[\S\s]*$` | The name for the subscription. |
| `ThresholdExpression` | [Expression](shapes-2.md#expression) | no |  | An [Expression](https://docs.aws.amazon.com/aws-cost-management/latest/APIReference/API_Expression.html) object used to specify the anomalies that you want to generate alerts for. This supports dimensions and nested expressions. The supported dimensions are `ANOMALY_TOTAL_IMPACT_ABSOLUTE` and `ANOMALY_TOTAL_IMPACT_PERCENTAGE`, corresponding to an anomaly’s TotalImpact and TotalImpactPercentage, respectively (see [Impact](https://docs.aws.amazon.com/aws-cost-management/latest/APIReference/API_Impact.html) for more details). The supported nested expression types are `AND` and `OR`. The match option `GREATER_THAN_OR_EQUAL` is required. Values must be numbers between 0 and 10,000,000,000 in string format.<br>One of Threshold or ThresholdExpression is required for this resource. You cannot specify both.<br>The following are examples of valid ThresholdExpressions:<br>- Absolute threshold: `{ "Dimensions": { "Key": "ANOMALY_TOTAL_IMPACT_ABSOLUTE", "MatchOptions": [ "GREATER_THAN_OR_EQUAL" ], "Values": [ "100" ] } }`<br>- Percentage threshold: `{ "Dimensions": { "Key": "ANOMALY_TOTAL_IMPACT_PERCENTAGE", "MatchOptions": [ "GREATER_THAN_OR_EQUAL" ], "Values": [ "100" ] } }`<br>- `AND` two thresholds together: `{ "And": [ { "Dimensions": { "Key": "ANOMALY_TOTAL_IMPACT_ABSOLUTE", "MatchOptions": [ "GREATER_THAN_OR_EQUAL" ], "Values": [ "100" ] } }, { "Dimensions": { "Key": "ANOMALY_TOTAL_IMPACT_PERCENTAGE", "MatchOptions": [ "GREATER_THAN_OR_EQUAL" ], "Values": [ "100" ] } } ] }`<br>- `OR` two thresholds together: `{ "Or": [ { "Dimensions": { "Key": "ANOMALY_TOTAL_IMPACT_ABSOLUTE", "MatchOptions": [ "GREATER_THAN_OR_EQUAL" ], "Values": [ "100" ] } }, { "Dimensions": { "Key": "ANOMALY_TOTAL_IMPACT_PERCENTAGE", "MatchOptions": [ "GREATER_THAN_OR_EQUAL" ], "Values": [ "100" ] } } ] }` |

### CommitmentPurchaseAnalysisConfiguration

- Kind: structure
- The configuration for the commitment purchase analysis.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `SavingsPlansPurchaseAnalysisConfiguration` | [SavingsPlansPurchaseAnalysisConfiguration](shapes-2.md#savingsplanspurchaseanalysisconfiguration) | no |  | The configuration for the Savings Plans purchase analysis. |

### CostAndUsageComparison

- Kind: structure
- Represents a comparison of cost and usage metrics between two time periods.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `CostAndUsageSelector` | [Expression](shapes-2.md#expression) | no |  |  |
| `Metrics` | map<string, [ComparisonMetricValue](shapes-1.md#comparisonmetricvalue)> | no |  | A mapping of metric names to their comparison values. |

### CostCategory

- Kind: structure
- The structure of Cost Categories. This includes detailed metadata and the set of rules for the `CostCategory` object.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `CostCategoryArn` | string | yes | length 20..2048; pattern `^arn:aws[-a-z0-9]*:[a-z0-9]+:[-a-z0-9]*:[0-9]{12}:[-a-zA-Z0-9/:_]+$` | The unique identifier for your cost category. |
| `EffectiveStart` | string | yes | length 20..25; pattern `^\d{4}-\d\d-\d\dT\d\d:\d\d:\d\d(([+-]\d\d:\d\d)\|Z)$` | The effective start date of your cost category. |
| `EffectiveEnd` | string | no | length 20..25; pattern `^\d{4}-\d\d-\d\dT\d\d:\d\d:\d\d(([+-]\d\d:\d\d)\|Z)$` | The effective end date of your cost category. |
| `Name` | string | yes | length 1..50; pattern `^(?! )[\p{L}\p{N}\p{Z}-_]*(?<! )$` |  |
| `RuleVersion` | [CostCategoryRuleVersion](shapes-1.md#costcategoryruleversion) | yes |  |  |
| `Rules` | list<[CostCategoryRule](shapes-2.md#costcategoryrule)> | yes | length 1..500 | The rules are processed in order. If there are multiple rules that match the line item, then the first rule to match is used to determine that cost category value. |
| `SplitChargeRules` | list<[CostCategorySplitChargeRule](shapes-1.md#costcategorysplitchargerule)> | no | length 1..10 | The split charge rules that are used to allocate your charges between your cost category values. |
| `ProcessingStatus` | list<[CostCategoryProcessingStatus](shapes-1.md#costcategoryprocessingstatus)> | no |  | The list of processing statuses for Cost Management products for a specific cost category. |
| `DefaultValue` | string | no | length 1..50; pattern `^(?! )[\p{L}\p{N}\p{Z}-_]*(?<! )$` |  |

### CostCategoryRule

- Kind: structure
- Rules are processed in order. If there are multiple rules that match the line item, then the first rule to match is used to determine that cost category value.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Value` | string | no | length 1..50; pattern `^(?! )[\p{L}\p{N}\p{Z}-_]*(?<! )$` | The cost category value that Amazon Web Services assigns to a cost when the cost matches the `Rule` expression. You must specify `Value` for `REGULAR` rules. Don't specify it for `INHERITED_VALUE` rules. These rules take their value from `InheritedValue`. |
| `Rule` | [Expression](shapes-2.md#expression) | no |  | An [Expression](https://docs.aws.amazon.com/aws-cost-management/latest/APIReference/API_Expression.html) object used to categorize costs. This supports dimensions, tags, cost categories, product attributes, and nested expressions. You must specify `Rule` for `REGULAR` rules. Don't specify it for `INHERITED_VALUE` rules.<br>The supported dimensions are `LINKED_ACCOUNT`, `LINKED_ACCOUNT_NAME`, `SERVICE`, `SERVICE_CODE`, `RECORD_TYPE`, `REGION`, `USAGE_TYPE`, and `BILLING_ENTITY`.<br>`SERVICE` is the service name that Amazon Web Services Cost Explorer shows, such as `EC2 - Other`. `SERVICE_CODE` is the product code as shown in the Amazon Web Services Cost and Usage Report, such as `AmazonEC2`. They are separate dimensions.<br>Tags, cost categories, product attributes, and the `LINKED_ACCOUNT_NAME`, `SERVICE`, and `USAGE_TYPE` dimensions support the `CONTAINS`, `STARTS_WITH`, and `ENDS_WITH` match options. Only tags support the `ABSENT` match option.<br>For the product attribute keys and how product attribute conditions match, see [Product attributes](https://docs.aws.amazon.com/awsaccountbilling/latest/aboutv2/manage-cost-categories.html#cost-categories-product-attributes) in the Billing and Cost Management User Guide.<br>For more information about supported dimensions and operations, see [Supported dimensions](https://docs.aws.amazon.com/awsaccountbilling/latest/aboutv2/manage-cost-categories.html#cost-categories-dimensions) and [Supported operations](https://docs.aws.amazon.com/awsaccountbilling/latest/aboutv2/manage-cost-categories.html#cost-categories-ops) in the Billing and Cost Management User Guide.<br>`RECORD_TYPE` is a dimension used for Cost Explorer APIs, and is also supported for cost category expressions. This dimension uses different terms, depending on whether you're using the console or API/JSON editor. For a detailed comparison, see [Term Comparisons](https://docs.aws.amazon.com/awsaccountbilling/latest/aboutv2/manage-cost-categories.html#cost-categories-terms) in the Billing and Cost Management User Guide. |
| `InheritedValue` | [CostCategoryInheritedValueDimension](shapes-1.md#costcategoryinheritedvaluedimension) | no |  | The value the line item is categorized as if the line item contains the matched dimension. |
| `Type` | [CostCategoryRuleType](shapes-1.md#costcategoryruletype) | no |  | You can define the `CostCategoryRule` rule type as either `REGULAR` or `INHERITED_VALUE`. The `INHERITED_VALUE` rule type adds the flexibility to define a rule that dynamically inherits the cost category value. This value is from the dimension value that's defined by `CostCategoryInheritedValueDimension`. For example, suppose that you want to costs to be dynamically grouped based on the value of a specific tag key. First, choose an inherited value rule type, and then choose the tag dimension and specify the tag key to use. |

### CostComparisonDriver

- Kind: structure
- Represents a collection of cost drivers and their associated metrics for cost comparison analysis.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `CostSelector` | [Expression](shapes-2.md#expression) | no |  |  |
| `Metrics` | map<string, [ComparisonMetricValue](shapes-1.md#comparisonmetricvalue)> | no |  | A mapping of metric names to their comparison values. |
| `CostDrivers` | list<[CostDriver](shapes-1.md#costdriver)> | no |  | An array of cost drivers, each representing a cost difference between the baseline and comparison time periods. Each entry also includes a metric delta (for example, usage change) that contributed to the cost variance, along with the identifier and type of change. |

### CurrentInstance

- Kind: structure
- Context about the current instance.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `ResourceId` | string | no | length 0..1024; pattern `^[\S\s]*$` | Resource ID of the current instance. |
| `InstanceName` | string | no | length 0..1024; pattern `^[\S\s]*$` | The name that you given an instance. This field shows as blank if you haven't given the instance a name. |
| `Tags` | list<[TagValues](shapes-2.md#tagvalues)> | no |  | Cost allocation resource tags that are applied to the instance. |
| `ResourceDetails` | [ResourceDetails](shapes-1.md#resourcedetails) | no |  | Details about the resource and utilization. |
| `ResourceUtilization` | [ResourceUtilization](shapes-1.md#resourceutilization) | no |  | Utilization information of the current instance during the lookback period. |
| `ReservationCoveredHoursInLookbackPeriod` | string | no | length 0..1024; pattern `^[\S\s]*$` | The number of hours during the lookback period that's covered by reservations. |
| `SavingsPlansCoveredHoursInLookbackPeriod` | string | no | length 0..1024; pattern `^[\S\s]*$` | The number of hours during the lookback period that's covered by Savings Plans. |
| `OnDemandHoursInLookbackPeriod` | string | no | length 0..1024; pattern `^[\S\s]*$` | The number of hours during the lookback period that's billed at On-Demand rates. |
| `TotalRunningHoursInLookbackPeriod` | string | no | length 0..1024; pattern `^[\S\s]*$` | The total number of hours that the instance ran during the lookback period. |
| `MonthlyCost` | string | no | length 0..1024; pattern `^[\S\s]*$` | The current On-Demand cost of operating this instance on a monthly basis. |
| `CurrencyCode` | string | no | length 0..1024; pattern `^[\S\s]*$` | The currency code that Amazon Web Services used to calculate the costs for this instance. |

### Expression

- Kind: structure
- Use `Expression` to filter in various Cost Explorer APIs.<br>Not all `Expression` types are supported in each API. Refer to the documentation for each specific API to see what is supported.<br>There are two patterns:<br>- Simple dimension values.<br>- There are four types of simple dimension values: `CostCategories`, `Tags`, `Dimensions`, and `ProductAttributes`.<br>- Specify the `CostCategories` field to define a filter that acts on Cost Categories.<br>- Specify the `Tags` field to define a filter that acts on Cost Allocation Tags.<br>- Specify the `Dimensions` field to define a filter that acts on the [`DimensionValues`](https://docs.aws.amazon.com/aws-cost-management/latest/APIReference/API_DimensionValues.html).<br>- Specify the `ProductAttributes` field to define a filter that acts on the product attributes of supported services, such as Amazon Bedrock. Only `GetCostAndUsage`, `GetCostAndUsageWithResources`, `GetDimensionValues` (in the `COST_AND_USAGE` context), `GetTags`, `GetCostCategories`, and `CostCategoryRule` support `ProductAttributes`. For the supported services, keys and `SERVICE` filter rules, see [`ProductAttributeValues`](https://docs.aws.amazon.com/aws-cost-management/latest/APIReference/API_ProductAttributeValues.html).<br>- For each filter type, you can set the dimension name and values for the filters that you plan to use.<br>- For example, you can filter for `REGION==us-east-1 OR REGION==us-west-1`. For `GetRightsizingRecommendation`, the Region is a full name (for example, `REGION==US East (N. Virginia)`.<br>- The corresponding `Expression` for this example is as follows: `{ "Dimensions": { "Key": "REGION", "Values": [ "us-east-1", "us-west-1" ] } }`<br>- As shown in the previous example, lists of dimension values are combined with `OR` when applying the filter.<br>- You can also set different match options to further control how the filter behaves. Not all APIs support match options. Refer to the documentation for each specific API to see what is supported.<br>- For example, you can filter for linked account names that start with "a".<br>- The corresponding `Expression` for this example is as follows: `{ "Dimensions": { "Key": "LINKED_ACCOUNT_NAME", "MatchOptions": [ "STARTS_WITH" ], "Values": [ "a" ] } }`<br>- Compound `Expression` types with logical operations.<br>- You can use multiple `Expression` types and the logical operators `AND/OR/NOT` to create a list of one or more `Expression` objects. By doing this, you can filter by more advanced options.<br>- For example, you can filter by `((REGION == us-east-1 OR REGION == us-west-1) OR (TAG.Type == Type1)) AND (USAGE_TYPE != DataTransfer)`.<br>- The corresponding `Expression` for this example is as follows: `{ "And": [ {"Or": [ {"Dimensions": { "Key": "REGION", "Values": [ "us-east-1", "us-west-1" ] }}, {"Tags": { "Key": "TagName", "Values": ["Value1"] } } ]}, {"Not": {"Dimensions": { "Key": "USAGE_TYPE", "Values": ["DataTransfer"] }}} ] }`<br>Note:<br>Because each `Expression` can have only one operator, the service returns an error if more than one is specified. The following example shows an `Expression` object that creates an error: `{ "And": [ ... ], "Dimensions": { "Key": "USAGE_TYPE", "Values": [ "DataTransfer" ] } }`<br>The following is an example of the corresponding error message: `"Expression has more than one roots. Only one root operator is allowed for each expression: And, Or, Not, Dimensions, Tags, CostCategories"`<br>Note:<br>For the `GetRightsizingRecommendation` action, a combination of OR and NOT isn't supported. OR isn't supported between different dimensions, or dimensions and tags. NOT operators aren't supported. Dimensions are also limited to `LINKED_ACCOUNT`, `REGION`, or `RIGHTSIZING_TYPE`.<br>For the `GetReservationPurchaseRecommendation` action, only NOT is supported. AND and OR aren't supported. Dimensions are limited to `LINKED_ACCOUNT`.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Or` | list<[Expression](shapes-2.md#expression)> | no |  | Return results that match either `Dimension` object. |
| `And` | list<[Expression](shapes-2.md#expression)> | no |  | Return results that match both `Dimension` objects. |
| `Not` | [Expression](shapes-2.md#expression) | no |  | Return results that don't match a `Dimension` object. |
| `Dimensions` | [DimensionValues](shapes-1.md#dimensionvalues) | no |  | The specific `Dimension` to use for `Expression`. |
| `Tags` | [TagValues](shapes-2.md#tagvalues) | no |  | The specific `Tag` to use for `Expression`. |
| `CostCategories` | [CostCategoryValues](shapes-1.md#costcategoryvalues) | no |  | The filter that's based on `CostCategory` values. |
| `ProductAttributes` | [ProductAttributeValues](shapes-1.md#productattributevalues) | no |  | The filter that's based on `ProductAttributeValues`. Use it to filter the costs of supported services, such as Amazon Bedrock, by product attributes. The following operations support this filter: `GetCostAndUsage`, `GetCostAndUsageWithResources`, `GetDimensionValues` (in the `COST_AND_USAGE` context), `GetTags`, and `GetCostCategories`. Cost category rules also support product attributes. For more information, see [CostCategoryRule](https://docs.aws.amazon.com/aws-cost-management/latest/APIReference/API_CostCategoryRule.html). For the supported services and keys, see [`ProductAttributeValues`](https://docs.aws.amazon.com/aws-cost-management/latest/APIReference/API_ProductAttributeValues.html). |

### ModifyRecommendationDetail

- Kind: structure
- Details for the modification recommendation.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `TargetInstances` | list<[TargetInstance](shapes-2.md#targetinstance)> | no |  | Determines whether this instance type is the Amazon Web Services default recommendation. |

### RecommendationDetailData

- Kind: structure
- The details and metrics for the given recommendation.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `AccountScope` | [AccountScope](shapes-1.md#accountscope) | no |  | The account scope that you want your recommendations for. Amazon Web Services calculates recommendations including the management account and member accounts if the value is set to PAYER. If the value is LINKED, recommendations are calculated for individual member accounts only. |
| `LookbackPeriodInDays` | [LookbackPeriodInDays](shapes-1.md#lookbackperiodindays) | no |  | How many days of previous usage that Amazon Web Services considers when making this recommendation. |
| `SavingsPlansType` | [SupportedSavingsPlansType](shapes-2.md#supportedsavingsplanstype) | no |  | The requested Savings Plan recommendation type. |
| `TermInYears` | [TermInYears](shapes-2.md#terminyears) | no |  | The term of the commitment in years. |
| `PaymentOption` | [PaymentOption](shapes-1.md#paymentoption) | no |  | The payment option for the commitment (for example, All Upfront or No Upfront). |
| `AccountId` | string | no | length 0..1024; pattern `^[\S\s]*$` | The AccountID that the recommendation is generated for. |
| `CurrencyCode` | string | no | length 0..1024; pattern `^[\S\s]*$` | The currency code that Amazon Web Services used to generate the recommendation and present potential savings. |
| `InstanceFamily` | string | no | length 0..1024; pattern `^[\S\s]*$` | The instance family of the recommended Savings Plan. |
| `Region` | string | no | length 0..1024; pattern `^[\S\s]*$` | The region the recommendation is generated for. |
| `OfferingId` | string | no | length 0..1024; pattern `^[\S\s]*$` | The unique ID that's used to distinguish Savings Plans from one another. |
| `GenerationTimestamp` | string | no | length 20..25; pattern `^\d{4}-\d\d-\d\dT\d\d:\d\d:\d\d(([+-]\d\d:\d\d)\|Z)$` |  |
| `LatestUsageTimestamp` | string | no | length 20..25; pattern `^\d{4}-\d\d-\d\dT\d\d:\d\d:\d\d(([+-]\d\d:\d\d)\|Z)$` |  |
| `CurrentAverageHourlyOnDemandSpend` | string | no | length 0..1024; pattern `^[\S\s]*$` | The average value of hourly On-Demand spend over the lookback period of the applicable usage type. |
| `CurrentMaximumHourlyOnDemandSpend` | string | no | length 0..1024; pattern `^[\S\s]*$` | The highest value of hourly On-Demand spend over the lookback period of the applicable usage type. |
| `CurrentMinimumHourlyOnDemandSpend` | string | no | length 0..1024; pattern `^[\S\s]*$` | The lowest value of hourly On-Demand spend over the lookback period of the applicable usage type. |
| `EstimatedAverageUtilization` | string | no | length 0..1024; pattern `^[\S\s]*$` | The estimated utilization of the recommended Savings Plan. |
| `EstimatedMonthlySavingsAmount` | string | no | length 0..1024; pattern `^[\S\s]*$` | The estimated monthly savings amount based on the recommended Savings Plan. |
| `EstimatedOnDemandCost` | string | no | length 0..1024; pattern `^[\S\s]*$` | The remaining On-Demand cost estimated to not be covered by the recommended Savings Plan, over the length of the lookback period. |
| `EstimatedOnDemandCostWithCurrentCommitment` | string | no | length 0..1024; pattern `^[\S\s]*$` | The estimated On-Demand costs you expect with no additional commitment, based on your usage of the selected time period and the Savings Plan you own. |
| `EstimatedROI` | string | no | length 0..1024; pattern `^[\S\s]*$` | The estimated return on investment that's based on the recommended Savings Plan that you purchased. This is calculated as estimatedSavingsAmount/estimatedSPCost\*100. |
| `EstimatedSPCost` | string | no | length 0..1024; pattern `^[\S\s]*$` | The cost of the recommended Savings Plan over the length of the lookback period. |
| `EstimatedSavingsAmount` | string | no | length 0..1024; pattern `^[\S\s]*$` | The estimated savings amount that's based on the recommended Savings Plan over the length of the lookback period. |
| `EstimatedSavingsPercentage` | string | no | length 0..1024; pattern `^[\S\s]*$` | The estimated savings percentage relative to the total cost of applicable On-Demand usage over the lookback period. |
| `ExistingHourlyCommitment` | string | no | length 0..1024; pattern `^[\S\s]*$` | The existing hourly commitment for the Savings Plan type. |
| `HourlyCommitmentToPurchase` | string | no | length 0..1024; pattern `^[\S\s]*$` | The recommended hourly commitment level for the Savings Plan type and the configuration that's based on the usage during the lookback period. |
| `UpfrontCost` | string | no | length 0..1024; pattern `^[\S\s]*$` | The upfront cost of the recommended Savings Plan, based on the selected payment option. |
| `CurrentAverageCoverage` | string | no | length 0..1024; pattern `^[\S\s]*$` | The average value of hourly coverage over the lookback period. |
| `EstimatedAverageCoverage` | string | no | length 0..1024; pattern `^[\S\s]*$` | The estimated coverage of the recommended Savings Plan. |
| `MetricsOverLookbackPeriod` | list<[RecommendationDetailHourlyMetrics](shapes-1.md#recommendationdetailhourlymetrics)> | no |  | The related hourly cost, coverage, and utilization metrics over the lookback period. |

### ReservationPurchaseRecommendation

- Kind: structure
- A specific reservation that Amazon Web Services recommends for purchase.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `AccountScope` | [AccountScope](shapes-1.md#accountscope) | no |  | The account scope that Amazon Web Services recommends that you purchase this instance for. For example, you can purchase this reservation for an entire organization in Amazon Web Services Organizations. |
| `LookbackPeriodInDays` | [LookbackPeriodInDays](shapes-1.md#lookbackperiodindays) | no |  | How many days of previous usage that Amazon Web Services considers when making this recommendation. |
| `TermInYears` | [TermInYears](shapes-2.md#terminyears) | no |  | The term of the reservation that you want recommendations for, in years. |
| `PaymentOption` | [PaymentOption](shapes-1.md#paymentoption) | no |  | The payment option for the reservation (for example, `AllUpfront` or `NoUpfront`). |
| `ServiceSpecification` | [ServiceSpecification](shapes-2.md#servicespecification) | no |  | Hardware specifications for the service that you want recommendations for. |
| `RecommendationDetails` | list<[ReservationPurchaseRecommendationDetail](shapes-1.md#reservationpurchaserecommendationdetail)> | no |  | Details about the recommended purchases. |
| `RecommendationSummary` | [ReservationPurchaseRecommendationSummary](shapes-1.md#reservationpurchaserecommendationsummary) | no |  | A summary about the recommended purchase. |

### RightsizingRecommendation

- Kind: structure
- Recommendations to rightsize resources.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `AccountId` | string | no | length 0..1024; pattern `^[\S\s]*$` | The account that this recommendation is for. |
| `CurrentInstance` | [CurrentInstance](shapes-2.md#currentinstance) | no |  | Context regarding the current instance. |
| `RightsizingType` | [RightsizingType](shapes-1.md#rightsizingtype) | no |  | A recommendation to either terminate or modify the resource. |
| `ModifyRecommendationDetail` | [ModifyRecommendationDetail](shapes-2.md#modifyrecommendationdetail) | no |  | The details for the modification recommendations. |
| `TerminateRecommendationDetail` | [TerminateRecommendationDetail](shapes-2.md#terminaterecommendationdetail) | no |  | The details for termination recommendations. |
| `FindingReasonCodes` | list<[FindingReasonCode](shapes-1.md#findingreasoncode)> | no |  | The list of possible reasons why the recommendation is generated, such as under- or over-utilization of specific metrics (for example, CPU, Memory, Network). |

### SavingsPlans

- Kind: structure
- The Savings Plans commitment details.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `PaymentOption` | [PaymentOption](shapes-1.md#paymentoption) | no |  | The payment option for the Savings Plans commitment. |
| `SavingsPlansType` | [SupportedSavingsPlansType](shapes-2.md#supportedsavingsplanstype) | no |  | The Savings Plans type. |
| `Region` | string | no | length 0..1024; pattern `^[\S\s]*$` | The Region associated with the Savings Plans commitment. |
| `InstanceFamily` | string | no | length 0..1024; pattern `^[\S\s]*$` | The instance family of the Savings Plans commitment. |
| `TermInYears` | [TermInYears](shapes-2.md#terminyears) | no |  | The term that you want the Savings Plans commitment for. |
| `SavingsPlansCommitment` | double | no | range 0.001..5000 | The Savings Plans commitment. |
| `OfferingId` | string | no | length 0..1024; pattern `^[\S\s]*$` | The unique ID that's used to distinguish Savings Plans commitments from one another. |

### SavingsPlansPurchaseAnalysisConfiguration

- Kind: structure
- The configuration for the Savings Plans purchase analysis.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `AccountScope` | [AccountScope](shapes-1.md#accountscope) | no |  | The account scope that you want your analysis for. |
| `AccountId` | string | no | length 12..12; pattern `^[0-9]{12}$` | The account that the analysis is for. |
| `AnalysisType` | [AnalysisType](shapes-1.md#analysistype) | yes |  | The type of analysis. |
| `SavingsPlansToAdd` | list<[SavingsPlans](shapes-2.md#savingsplans)> | yes | length 1..1 | Savings Plans to include in the analysis. |
| `SavingsPlansToExclude` | list<string> | no | length 0..1000 | Savings Plans to exclude from the analysis. |
| `LookBackTimePeriod` | [DateInterval](shapes-1.md#dateinterval) | yes |  | The time period associated with the analysis. |
| `SavingsPlansTargetCoverage` | integer | no | range 10..100 | Specifies the target Savings Plans coverage as a percentage from `10` to `100`. This field is required when `AnalysisType` is `TARGET_AVERAGE_COVERAGE`. It defines the target average hourly coverage that the recommended Savings Plans commitment should achieve over the lookback period. |

### SavingsPlansPurchaseRecommendation

- Kind: structure
- Contains your request parameters, Savings Plan Recommendations Summary, and Details.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `AccountScope` | [AccountScope](shapes-1.md#accountscope) | no |  | The account scope that you want your recommendations for. Amazon Web Services calculates recommendations that include the management account and member accounts if the value is set to `PAYER`. If the value is `LINKED`, recommendations are calculated for individual member accounts only. |
| `SavingsPlansType` | [SupportedSavingsPlansType](shapes-2.md#supportedsavingsplanstype) | no |  | The requested Savings Plans recommendation type. |
| `TermInYears` | [TermInYears](shapes-2.md#terminyears) | no |  | The Savings Plans recommendation term in years. It's used to generate the recommendation. |
| `PaymentOption` | [PaymentOption](shapes-1.md#paymentoption) | no |  | The payment option that's used to generate the recommendation. |
| `LookbackPeriodInDays` | [LookbackPeriodInDays](shapes-1.md#lookbackperiodindays) | no |  | The lookback period in days that's used to generate the recommendation. |
| `SavingsPlansPurchaseRecommendationDetails` | list<[SavingsPlansPurchaseRecommendationDetail](shapes-1.md#savingsplanspurchaserecommendationdetail)> | no |  | Details for the Savings Plans that we recommend that you purchase to cover existing Savings Plans eligible workloads. |
| `SavingsPlansPurchaseRecommendationSummary` | [SavingsPlansPurchaseRecommendationSummary](shapes-1.md#savingsplanspurchaserecommendationsummary) | no |  | Summary metrics for your Savings Plans Recommendations. |

### SavingsPlansUtilizationDetail

- Kind: structure
- A single daily or monthly Savings Plans utilization rate and details for your account. A management account in an organization have access to member accounts. You can use `GetDimensionValues` to determine the possible dimension values.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `SavingsPlanArn` | string | no |  | The unique Amazon Resource Name (ARN) for a particular Savings Plan. |
| `Attributes` | map<string, string> | no |  | The attribute that applies to a specific `Dimension`. |
| `Utilization` | [SavingsPlansUtilization](shapes-1.md#savingsplansutilization) | no |  | A ratio of your effectiveness of using existing Savings Plans to apply to workloads that are Savings Plans eligible. |
| `Savings` | [SavingsPlansSavings](shapes-1.md#savingsplanssavings) | no |  | The amount saved by using existing Savings Plans. Savings returns both net savings from savings plans and also the `onDemandCostEquivalent` of the Savings Plans when considering the utilization rate. |
| `AmortizedCommitment` | [SavingsPlansAmortizedCommitment](shapes-1.md#savingsplansamortizedcommitment) | no |  | The total amortized commitment for a Savings Plans. Includes the sum of the upfront and recurring Savings Plans fees. |

### ServiceQuotaExceededException

- Kind: structure (error, client, HTTP 402)
- You've reached the limit on the number of resources you can create, or exceeded the size of an individual resource.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Message` | string | no |  |  |

### ServiceSpecification

- Kind: structure
- Hardware specifications for the service that you want recommendations for.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `EC2Specification` | [EC2Specification](shapes-1.md#ec2specification) | no |  | The Amazon EC2 hardware specifications that you want Amazon Web Services to provide recommendations for. |

### SortDefinition

- Kind: structure
- The details for how to sort the data.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Key` | string | yes | length 0..1024; pattern `^[\S\s]*$` | The key that's used to sort the data. |
| `SortOrder` | [SortOrder](shapes-2.md#sortorder) | no |  | The order that's used to sort the data. |

### SortOrder

- Kind: enum

| Value | Description |
|---|---|
| `ASCENDING` |  |
| `DESCENDING` |  |

### Subscriber

- Kind: structure
- The recipient of `AnomalySubscription` notifications.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Address` | string | no | length 6..302; pattern `^(^[a-zA-Z0-9.!#$%&'*+=?^_‘{\|}~-]+@[a-zA-Z0-9_-]+(\.[a-zA-Z0-9_-]+)+$)\|(^arn:(aws[a-zA-Z-]*):sns:[a-zA-Z0-9-]+:[0-9]{12}:[a-zA-Z0-9_-]+(\.fifo)?$)$` | The email address or SNS Amazon Resource Name (ARN). This depends on the `Type`. |
| `Type` | [SubscriberType](shapes-2.md#subscribertype) | no |  | The notification delivery channel. |
| `Status` | [SubscriberStatus](shapes-2.md#subscriberstatus) | no |  | Indicates if the subscriber accepts the notifications. |

### SubscriberStatus

- Kind: enum

| Value | Description |
|---|---|
| `CONFIRMED` |  |
| `DECLINED` |  |

### SubscriberType

- Kind: enum

| Value | Description |
|---|---|
| `EMAIL` |  |
| `SNS` |  |

### SupportedSavingsPlansType

- Kind: enum

| Value | Description |
|---|---|
| `COMPUTE_SP` |  |
| `EC2_INSTANCE_SP` |  |
| `SAGEMAKER_SP` |  |
| `DATABASE_SP` |  |

### TagValues

- Kind: structure
- The values that are available for a tag.<br>In operations that support `ABSENT`, such as `GetCostAndUsage`, you can filter on resources with no tags. Set `MatchOptions` to `ABSENT` and omit `Key` and `Values`. Not all operations support `ABSENT`. For example, `GetReservationCoverage` and `GetSavingsPlansCoverage` don't.<br>To filter on resources without a given tag key, set `MatchOptions` to `ABSENT`, specify the `Key`, and omit `Values`.<br>A `Key` without `Values` doesn't apply `ABSENT`. In Cost Explorer operations such as `GetCostAndUsage`, unless `MatchOptions` includes `ABSENT`, you must specify both `Key` and `Values`, or the request fails with a `ValidationException`.<br>If `MatchOptions` includes `ABSENT` and you also specify `Values`, the request fails with a `ValidationException`.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Key` | string | no | length 0..1024; pattern `^[\S\s]*$` | The key for the tag.<br>Specify user-defined tag keys without the `user:` prefix. For example, use `team`, not `user:team`. Tag keys that Amazon Web Services generates keep their `aws:` prefix. |
| `Values` | list<string> | no |  | The specific value of the tag. |
| `MatchOptions` | list<[MatchOption](shapes-1.md#matchoption)> | no |  | The match options that you can use to filter your results. The supported values depend on the operation. Refer to the documentation for each specific API to see what is supported. For example, `GetCostAndUsage` supports the following values:<br>- `EQUALS` - Matches values exactly.<br>- `ABSENT` - Matches costs that don't have a value for the key.<br>- `CASE_SENSITIVE` - Matches values with case sensitivity.<br>The default values for `MatchOptions` are `EQUALS` and `CASE_SENSITIVE`. |

### TargetInstance

- Kind: structure
- Details on recommended instance.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `EstimatedMonthlyCost` | string | no | length 0..1024; pattern `^[\S\s]*$` | The expected cost to operate this instance type on a monthly basis. |
| `EstimatedMonthlySavings` | string | no | length 0..1024; pattern `^[\S\s]*$` | The estimated savings that result from modification, on a monthly basis. |
| `CurrencyCode` | string | no | length 0..1024; pattern `^[\S\s]*$` | The currency code that Amazon Web Services used to calculate the costs for this instance. |
| `DefaultTargetInstance` | boolean | no | model default `false` | Determines whether this recommendation is the defaulted Amazon Web Services recommendation. |
| `ResourceDetails` | [ResourceDetails](shapes-1.md#resourcedetails) | no |  | Details on the target instance type. |
| `ExpectedResourceUtilization` | [ResourceUtilization](shapes-1.md#resourceutilization) | no |  | The expected utilization metrics for target instance type. |
| `PlatformDifferences` | list<[PlatformDifference](shapes-1.md#platformdifference)> | no |  | Explains the actions that you might need to take to successfully migrate your workloads from the current instance type to the recommended instance type. |

### TermInYears

- Kind: enum

| Value | Description |
|---|---|
| `ONE_YEAR` |  |
| `THREE_YEARS` |  |

### TerminateRecommendationDetail

- Kind: structure
- Details on termination recommendation.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `EstimatedMonthlySavings` | string | no | length 0..1024; pattern `^[\S\s]*$` | The estimated savings that result from modification, on a monthly basis. |
| `CurrencyCode` | string | no | length 0..1024; pattern `^[\S\s]*$` | The currency code that Amazon Web Services used to calculate the costs for this instance. |

### TooManyTagsException

- Kind: structure (error, client, HTTP 400)
- Can occur if you specify a number of tags for a resource greater than the maximum 50 user tags per resource.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Message` | string | no |  |  |
| `ResourceName` | string | no | length 20..2048; pattern `^arn:aws[-a-z0-9]*:[a-z0-9]+:[-a-z0-9]*:[0-9]{12}:[-a-zA-Z0-9/:_]+$` |  |

### TotalImpactFilter

- Kind: structure
- Filters cost anomalies based on the total impact.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `NumericOperator` | [NumericOperator](shapes-1.md#numericoperator) | yes |  | The comparing value that's used in the filter. |
| `StartValue` | double | yes | model default `0` | The lower bound dollar value that's used in the filter. |
| `EndValue` | double | no | model default `0` | The upper bound dollar value that's used in the filter. |

### UnknownMonitorException

- Kind: structure (error, client, HTTP 404)
- The cost anomaly monitor does not exist for the account.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Message` | string | no |  |  |

### UnknownSubscriptionException

- Kind: structure (error, client, HTTP 404)
- The cost anomaly subscription does not exist for the account.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Message` | string | no |  |  |

### UnresolvableUsageUnitException

- Kind: structure (error, client)
- Cost Explorer was unable to identify the usage unit. Provide `UsageType/UsageTypeGroup` filter selections that contain matching units, for example: `hours`.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Message` | string | no |  |  |

### UpdateCostAllocationTagsStatusError

- Kind: structure
- Gives a detailed description of the result of an action. It's on each cost allocation tag entry in the request.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `TagKey` | string | no | length 0..1024; pattern `^[\S\s]*$` | The key for the cost allocation tag. |
| `Code` | string | no | length 0..1024; pattern `^[\S\s]*$` | An error code representing why the action failed on this entry. |
| `Message` | string | no |  | A message explaining why the action failed on this entry. |

### UtilizationByTime

- Kind: structure
- The amount of utilization, in hours.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `TimePeriod` | [DateInterval](shapes-1.md#dateinterval) | no |  | The period of time that this utilization was used for. |
| `Groups` | list<[ReservationUtilizationGroup](shapes-1.md#reservationutilizationgroup)> | no |  | The groups that this utilization result uses. |
| `Total` | [ReservationAggregates](shapes-1.md#reservationaggregates) | no |  | The total number of reservation hours that were used. |

## Notes

- Source: https://github.com/aws/api-models-aws/blob/b62fee37db08daa9e8155b8217b59c755bf40ea0/models/cost-explorer/service/2017-10-25/cost-explorer-2017-10-25.json (api-models-aws commit `b62fee37db08daa9e8155b8217b59c755bf40ea0`, 2026-12-22).
- Deprecated: members of the data type `AnomalySubscription`: `Threshold` is marked deprecated in the Smithy model (`smithy.api#deprecated`, message "Threshold has been deprecated in favor of ThresholdExpression").

## Related

- [README](README.md)
