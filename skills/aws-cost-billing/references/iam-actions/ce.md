---
source: https://docs.aws.amazon.com/service-authorization/latest/reference/list_ce.html
---

# AWS Cost Explorer Service IAM actions, resources and condition keys (`ce`)

## Signature / Usage

Use `ce:<Action>` in the `Action` element of an IAM policy. The tables below list the actions, resource types, condition keys and API operations of `ce` from the Service Authorization Reference.

Snippet taken from https://docs.aws.amazon.com/awsaccountbilling/latest/aboutv2/billing-example-policies.html (lines 856-867 of its Markdown twin https://docs.aws.amazon.com/awsaccountbilling/latest/aboutv2/billing-example-policies.md, retrieved 2026-12-01, verbatim: a policy example from the service's own documentation):

```json
{
  "Version":"2012-10-17",
  "Statement": [
    {
      "Action": [
        "ce:Get*"
      ],
      "Effect": "Allow",
      "Resource": "*"
    }
  ]
}
```

## Options / Props

### Actions

| Action | Description | Access level | Resource types (*required) | Condition keys |
|---|---|---|---|---|
| `ce:CreateAnomalyMonitor` | Grants permission to create a new Anomaly Monitor | Write | not listed | `aws:RequestTag/${TagKey}`, `aws:TagKeys` |
| `ce:CreateAnomalySubscription` | Grants permission to create a new Anomaly Subscription | Write | not listed | `aws:RequestTag/${TagKey}`, `aws:TagKeys` |
| `ce:CreateCostCategoryDefinition` | Grants permission to create a new Cost Category with the requested name and rules | Write | not listed | `aws:RequestTag/${TagKey}`, `aws:TagKeys` |
| `ce:DeleteAnomalyMonitor` | Grants permission to delete an Anomaly Monitor | Write | anomalymonitor\* | `aws:ResourceTag/${TagKey}` |
| `ce:DeleteAnomalySubscription` | Grants permission to delete an Anomaly Subscription | Write | anomalysubscription\* | `aws:ResourceTag/${TagKey}` |
| `ce:DeleteCostCategoryDefinition` | Grants permission to delete a Cost Category | Write | costcategory\* | `aws:ResourceTag/${TagKey}` |
| `ce:DescribeCostCategoryDefinition` | Grants permission to retrieve descriptions such as the name, ARN, rules, definition, and effective dates of a Cost Category | Read | costcategory\* | `aws:ResourceTag/${TagKey}` |
| `ce:GetAnomalies` | Grants permission to retrieve anomalies | Read | anomalymonitor\* | `aws:ResourceTag/${TagKey}` |
| `ce:GetAnomalyMonitors` | Grants permission to query Anomaly Monitors | Read | anomalymonitor\* | `aws:ResourceTag/${TagKey}` |
| `ce:GetAnomalySubscriptions` | Grants permission to query Anomaly Subscriptions | Read | anomalysubscription\* | `aws:ResourceTag/${TagKey}` |
| `ce:GetApproximateUsageRecords` | Grants permission to retrieve approximate usage record count for the chosen resource, level, and hourly granularity preferences, derived from the past month's usage | Read | not listed | not listed |
| `ce:GetCommitmentPurchaseAnalysis` | Grants permission to retrieve the commitment purchase analysis for your account | Read | not listed | not listed |
| `ce:GetCostAndUsage` | Grants permission to retrieve the cost and usage metrics for your account | Read | billingview | `aws:ResourceTag/${TagKey}` |
| `ce:GetCostAndUsageComparisons` | Grants permission to retrieve the cost and usage comparisons for your account | Read | billingview | `aws:ResourceTag/${TagKey}` |
| `ce:GetCostAndUsageWithResources` | Grants permission to retrieve the cost and usage metrics with resources for your account | Read | billingview | `aws:ResourceTag/${TagKey}` |
| `ce:GetCostCategories` | Grants permission to query Cost Catagory names and values for a specified time period | Read | billingview | `aws:ResourceTag/${TagKey}` |
| `ce:GetCostComparisonDrivers` | Grants permission to retrieve the cost drivers for your account | Read | billingview | `aws:ResourceTag/${TagKey}` |
| `ce:GetCostForecast` | Grants permission to retrieve a cost forecast for a forecast time period | Read | billingview | `aws:ResourceTag/${TagKey}` |
| `ce:GetDimensionValues` | Grants permission to retrieve all available filter values for a filter for a period of time | Read | billingview | `aws:ResourceTag/${TagKey}` |
| `ce:GetReservationCoverage` | Grants permission to retrieve the reservation coverage for your account | Read | not listed | not listed |
| `ce:GetReservationPurchaseRecommendation` | Grants permission to retrieve the reservation recommendations for your account | Read | not listed | not listed |
| `ce:GetReservationUtilization` | Grants permission to retrieve the reservation utilization for your account | Read | not listed | not listed |
| `ce:GetRightsizingRecommendation` | Grants permission to retrieve the rightsizing recommendations for your account | Read | not listed | not listed |
| `ce:GetSavingsPlanPurchaseRecommendationDetails` | Grants permission to retrieve the Savings Plan recommendation details for your account | Read | not listed | not listed |
| `ce:GetSavingsPlansCoverage` | Grants permission to retrieve the Savings Plans coverage for your account | Read | not listed | not listed |
| `ce:GetSavingsPlansPurchaseRecommendation` | Grants permission to retrieve the Savings Plans recommendations for your account | Read | not listed | not listed |
| `ce:GetSavingsPlansUtilization` | Grants permission to retrieve the Savings Plans utilization for your account | Read | not listed | not listed |
| `ce:GetSavingsPlansUtilizationDetails` | Grants permission to retrieve the Savings Plans utilization details for your account | Read | not listed | not listed |
| `ce:GetTags` | Grants permission to query tags for a specified time period | Read | billingview | `aws:ResourceTag/${TagKey}` |
| `ce:GetUsageForecast` | Grants permission to retrieve a usage forecast for a forecast time period | Read | billingview | `aws:ResourceTag/${TagKey}` |
| `ce:ListCommitmentPurchaseAnalyses` | Grants permission to retrieve a list of your historical commitment purchase analyses | List | not listed | not listed |
| `ce:ListCostAllocationTagBackfillHistory` | Grants permission to list Cost Allocation Tag backfill history | List | not listed | not listed |
| `ce:ListCostAllocationTags` | Grants permission to list Cost Allocation Tags | List | not listed | not listed |
| `ce:ListCostCategoryDefinitions` | Grants permission to retrieve names, ARN, and effective dates for all Cost Categories | List | not listed | not listed |
| `ce:ListCostCategoryResourceAssociations` | Grants permission to retrieve resource associations of all Cost Categories defined in the account | List | not listed | not listed |
| `ce:ListSavingsPlansPurchaseRecommendationGeneration` | Grants permission to retrieve a list of your historical recommendation generations | List | not listed | not listed |
| `ce:ListTagsForResource` | Grants permission to list tags for a Cost Explorer resource | Read | anomalymonitor, anomalysubscription, costcategory | `aws:ResourceTag/${TagKey}` |
| `ce:ProvideAnomalyFeedback` | Grants permission to provide feedback on detected anomalies | Write | not listed | not listed |
| `ce:StartCommitmentPurchaseAnalysis` | Grants permission to request a commitment purchase analysis | Write | not listed | not listed |
| `ce:StartCostAllocationTagBackfill` | Grants permission to request a Cost Allocation Tag backfill | Write | not listed | not listed |
| `ce:StartSavingsPlansPurchaseRecommendationGeneration` | Grants permission to request a Savings Plans recommendation generation | Write | not listed | not listed |
| `ce:TagResource` | Grants permission to tag a Cost Explorer resource | Tagging, Write | anomalymonitor, anomalysubscription, costcategory | `aws:RequestTag/${TagKey}`, `aws:ResourceTag/${TagKey}`, `aws:TagKeys` |
| `ce:UntagResource` | Grants permission to remove tags from a Cost Explorer resource | Tagging, Write | anomalymonitor, anomalysubscription, costcategory | `aws:ResourceTag/${TagKey}`, `aws:TagKeys` |
| `ce:UpdateAnomalyMonitor` | Grants permission to update an existing Anomaly Monitor | Write | anomalymonitor\* | `aws:ResourceTag/${TagKey}` |
| `ce:UpdateAnomalySubscription` | Grants permission to update an existing Anomaly Subscription | Write | anomalysubscription\* | `aws:ResourceTag/${TagKey}` |
| `ce:UpdateCostAllocationTagsStatus` | Grants permission to update existing Cost Allocation Tags status | Write | not listed | not listed |
| `ce:UpdateCostCategoryDefinition` | Grants permission to update an existing Cost Category | Write | costcategory\* | `aws:ResourceTag/${TagKey}` |
| `ce:CreateNotificationSubscription` | Grants permission to create Reservation expiration alerts | Write | not listed | not listed |
| `ce:CreateReport` | Grants permission to create Cost Explorer Reports | Write | not listed | not listed |
| `ce:DeleteNotificationSubscription` | Grants permission to delete Reservation expiration alerts | Write | not listed | not listed |
| `ce:DeleteReport` | Grants permission to delete Cost Explorer Reports | Write | not listed | not listed |
| `ce:DescribeNotificationSubscription` | Grants permission to view Reservation expiration alerts | Read | not listed | not listed |
| `ce:DescribeReport` | Grants permission to view Cost Explorer Reports page | Read | not listed | not listed |
| `ce:GetConsoleActionSetEnforced` | Grants permission to view whether existing or fine-grained IAM actions are being used to control authorization to Billing, Cost Management, and Account consoles | Read | not listed | not listed |
| `ce:GetPreferences` | Grants permission to view Cost Explorer Preferences page | Read | not listed | not listed |
| `ce:UpdateConsoleActionSetEnforced` | Grants permission to change whether existing or fine-grained IAM actions will be used to control authorization to Billing, Cost Management, and Account consoles | Write | not listed | not listed |
| `ce:UpdateNotificationSubscription` | Grants permission to update Reservation expiration alerts | Write | not listed | not listed |
| `ce:UpdatePreferences` | Grants permission to edit Cost Explorer Preferences page | Write | not listed | not listed |
| `ce:UpdateReport` | Grants permission to update Cost Explorer Reports | Write | not listed | not listed |

### Resource types

| Resource type | ARN | Condition keys |
|---|---|---|
| `anomalymonitor` | `arn:${Partition}:ce::${Account}:anomalymonitor/${Identifier}` | `aws:ResourceTag/${TagKey}` |
| `anomalysubscription` | `arn:${Partition}:ce::${Account}:anomalysubscription/${Identifier}` | `aws:ResourceTag/${TagKey}` |
| `billingview` | `arn:${Partition}:billing::${Account}:billingview/${ResourceId}` | `aws:ResourceTag/${TagKey}` |
| `costcategory` | `arn:${Partition}:ce::${Account}:costcategory/${Identifier}` | `aws:ResourceTag/${TagKey}` |

### Condition keys

| Condition key | Description | Type |
|---|---|---|
| `aws:RequestTag/${TagKey}` | Filters access by the tags that are passed in the request | String |
| `aws:ResourceTag/${TagKey}` | Filters access by the tags associated with the resource | String |
| `aws:TagKeys` | Filters access by the tag keys that are passed in the request | ArrayOfString |

### API operations and the actions they authorize

| Operation | SDK client | IAM actions |
|---|---|---|
| `CreateAnomalyMonitor` | not listed | `ce:CreateAnomalyMonitor`, `ce:TagResource` |
| `CreateAnomalySubscription` | not listed | `ce:CreateAnomalySubscription`, `ce:TagResource` |
| `CreateCostCategoryDefinition` | not listed | `ce:CreateCostCategoryDefinition`, `ce:TagResource` |
| `DeleteAnomalyMonitor` | not listed | `ce:DeleteAnomalyMonitor` |
| `DeleteAnomalySubscription` | not listed | `ce:DeleteAnomalySubscription` |
| `DeleteCostCategoryDefinition` | not listed | `ce:DeleteCostCategoryDefinition` |
| `DescribeCostCategoryDefinition` | not listed | `ce:DescribeCostCategoryDefinition` |
| `GetAnomalies` | not listed | `ce:GetAnomalies` |
| `GetAnomalyMonitors` | not listed | `ce:GetAnomalyMonitors` |
| `GetAnomalySubscriptions` | not listed | `ce:GetAnomalySubscriptions` |
| `GetApproximateUsageRecords` | not listed | `ce:GetApproximateUsageRecords` |
| `GetCommitmentPurchaseAnalysis` | not listed | `ce:GetCommitmentPurchaseAnalysis` |
| `GetCostAndUsage` | not listed | `ce:GetCostAndUsage`, `aws-portal:ViewBilling` |
| `GetCostAndUsageComparisons` | not listed | `ce:GetCostAndUsageComparisons` |
| `GetCostAndUsageWithResources` | not listed | `ce:GetCostAndUsageWithResources`, `aws-portal:ViewBilling` |
| `GetCostCategories` | not listed | `ce:GetCostCategories`, `aws-portal:ViewBilling` |
| `GetCostComparisonDrivers` | not listed | `ce:GetCostComparisonDrivers` |
| `GetCostForecast` | not listed | `ce:GetCostForecast`, `aws-portal:ViewBilling` |
| `GetDimensionValues` | not listed | `ce:GetDimensionValues`, `aws-portal:ViewBilling` |
| `GetReservationCoverage` | not listed | `ce:GetReservationCoverage`, `aws-portal:ViewBilling` |
| `GetReservationPurchaseRecommendation` | not listed | `ce:GetReservationPurchaseRecommendation`, `aws-portal:ViewBilling` |
| `GetReservationUtilization` | not listed | `ce:GetReservationUtilization`, `aws-portal:ViewBilling` |
| `GetRightsizingRecommendation` | not listed | `ce:GetRightsizingRecommendation`, `aws-portal:ViewBilling` |
| `GetSavingsPlanPurchaseRecommendationDetails` | not listed | `ce:GetSavingsPlanPurchaseRecommendationDetails`, `aws-portal:ViewBilling` |
| `GetSavingsPlansCoverage` | not listed | `ce:GetSavingsPlansCoverage`, `aws-portal:ViewBilling` |
| `GetSavingsPlansPurchaseRecommendation` | not listed | `ce:GetSavingsPlansPurchaseRecommendation`, `aws-portal:ViewBilling` |
| `GetSavingsPlansUtilization` | not listed | `ce:GetSavingsPlansUtilization`, `aws-portal:ViewBilling` |
| `GetSavingsPlansUtilizationDetails` | not listed | `ce:GetSavingsPlansUtilizationDetails`, `aws-portal:ViewBilling` |
| `GetTags` | not listed | `ce:GetTags`, `aws-portal:ViewBilling` |
| `GetUsageForecast` | not listed | `ce:GetUsageForecast`, `aws-portal:ViewBilling` |
| `ListCommitmentPurchaseAnalyses` | not listed | `ce:ListCommitmentPurchaseAnalyses` |
| `ListCostAllocationTagBackfillHistory` | not listed | `ce:ListCostAllocationTagBackfillHistory` |
| `ListCostAllocationTags` | not listed | `ce:ListCostAllocationTags`, `aws-portal:ViewBilling` |
| `ListCostCategoryDefinitions` | not listed | `ce:ListCostCategoryDefinitions` |
| `ListCostCategoryResourceAssociations` | not listed | `ce:ListCostCategoryResourceAssociations` |
| `ListSavingsPlansPurchaseRecommendationGeneration` | not listed | `ce:ListSavingsPlansPurchaseRecommendationGeneration` |
| `ListTagsForResource` | not listed | `ce:ListTagsForResource` |
| `ProvideAnomalyFeedback` | not listed | `ce:ProvideAnomalyFeedback` |
| `StartCommitmentPurchaseAnalysis` | not listed | `ce:StartCommitmentPurchaseAnalysis` |
| `StartCostAllocationTagBackfill` | not listed | `ce:StartCostAllocationTagBackfill` |
| `StartSavingsPlansPurchaseRecommendationGeneration` | not listed | `ce:StartSavingsPlansPurchaseRecommendationGeneration` |
| `TagResource` | not listed | `ce:TagResource` |
| `UntagResource` | not listed | `ce:UntagResource` |
| `UpdateAnomalyMonitor` | not listed | `ce:UpdateAnomalyMonitor` |
| `UpdateAnomalySubscription` | not listed | `ce:UpdateAnomalySubscription` |
| `UpdateCostAllocationTagsStatus` | not listed | `ce:UpdateCostAllocationTagsStatus`, `aws-portal:ModifyBilling` |
| `UpdateCostCategoryDefinition` | not listed | `ce:UpdateCostCategoryDefinition` |

## Notes

- Source: https://docs.aws.amazon.com/service-authorization/latest/reference/list_ce.html (Service Authorization Reference, retrieved 2026-12-23 as the Markdown twin https://docs.aws.amazon.com/service-authorization/latest/reference/full.md; CC BY-SA 4.0). All names, descriptions, access levels, ARN formats, condition-key types and the operation-to-action mapping are as written there. "not listed" means the documentation has no value.
- Source: https://docs.aws.amazon.com/awsaccountbilling/latest/aboutv2/billing-example-policies.html (retrieved 2026-12-01 as the Markdown twin https://docs.aws.amazon.com/awsaccountbilling/latest/aboutv2/billing-example-policies.md). The policy example in Signature / Usage is copied from this page of the service's own documentation (code in the AWS documentation: MIT-0).
- Not published: none. The Service Authorization Reference JSON (used only for a local cross-check, not published) lists nothing for this prefix that the documentation page lacks.

## Related

- [README](README.md)
