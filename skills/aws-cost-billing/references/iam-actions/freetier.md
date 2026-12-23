---
source: https://docs.aws.amazon.com/service-authorization/latest/reference/list_freetier.html
---

# AWS Free Tier IAM actions, resources and condition keys (`freetier`)

## Signature / Usage

Use `freetier:<Action>` in the `Action` element of an IAM policy. The tables below list the actions, resource types, condition keys and API operations of `freetier` from the Service Authorization Reference.

Snippet taken from https://docs.aws.amazon.com/cost-management/latest/userguide/ce-q-security.html (lines 26-124 of its Markdown twin https://docs.aws.amazon.com/cost-management/latest/userguide/ce-q-security.md, retrieved 2026-12-24, verbatim: a policy example from the service's own documentation):

```json
{
    "Version": "2012-10-17",
    "Statement": [
        {
            "Sid": "AllowAmazonQChatAndPassRequest",
            "Effect": "Allow",
            "Action": [
                "q:StartConversation",
                "q:SendMessage",
                "q:GetConversation",
                "q:ListConversations",
                "q:UpdateConversation",
                "q:DeleteConversation",
                "q:PassRequest"
            ],
            "Resource": "*"
       },
        {
            "Sid": "AllowCostExplorerAccess",
            "Effect": "Allow",
            "Action": [
                "ce:GetCostAndUsage",
                "ce:GetCostAndUsageWithResources",
                "ce:GetCostForecast",
                "ce:GetUsageForecast",
                "ce:GetTags",
                "ce:GetCostCategories",
                "ce:GetDimensionValues",
                "ce:GetSavingsPlansUtilization",
                "ce:GetSavingsPlansCoverage",
                "ce:GetSavingsPlansUtilizationDetails",
                "ce:GetReservationUtilization",
                "ce:GetReservationCoverage",
                "ce:GetSavingsPlansPurchaseRecommendation",
                "ce:GetReservationPurchaseRecommendation",
                "ce:GetRightsizingRecommendation",
                "ce:GetAnomalies",
               "ce:GetCostAndUsageComparisons",
               "ce:GetCostComparisonDrivers"
            ],
            "Resource": "*"
       },
        {
            "Sid": "AllowCostOptimizationHubAccess",
            "Effect": "Allow",
            "Action": [
                "cost-optimization-hub:GetRecommendation",
                "cost-optimization-hub:ListRecommendations",
                "cost-optimization-hub:ListRecommendationSummaries"
            ],
            "Resource": "*"
       },
        {
            "Sid": "AllowComputeOptimizerAccess",
            "Effect": "Allow",
            "Action": [
                "compute-optimizer:GetAutoScalingGroupRecommendations",
                "compute-optimizer:GetEBSVolumeRecommendations",
                "compute-optimizer:GetEC2InstanceRecommendations",
                "compute-optimizer:GetECSServiceRecommendations",
                "compute-optimizer:GetRDSDatabaseRecommendations",
                "compute-optimizer:GetLambdaFunctionRecommendations",
                "compute-optimizer:GetIdleRecommendations",
                "compute-optimizer:GetLicenseRecommendations",
                "compute-optimizer:GetEffectiveRecommendationPreferences"
            ],
            "Resource": "*"
       },
        {
            "Sid": "AllowBudgetsAccess",
            "Effect": "Allow",
            "Action": [
                "budgets:ViewBudget"
            ],
            "Resource": "*"
       },
        {
            "Sid": "AllowFreeTierAccess",
            "Effect": "Allow",
            "Action": [
                "freetier:GetFreeTierUsage",
                "freetier:GetAccountPlanState",
                "freetier:ListAccountActivities",
               "freetier:GetAccountActivity"
            ],
            "Resource": "*"
       },
        {
            "Sid": "AllowPricingAccess",
            "Effect": "Allow",
            "Action": [
                "pricing:GetProducts",
                "pricing:GetAttributeValues",
                "pricing:DescribeServices"
            ],
            "Resource": "*"
       }
    ]
}
```

## Options / Props

### Actions

| Action | Description | Access level | Resource types (*required) | Condition keys |
|---|---|---|---|---|
| `freetier:GetAccountActivity` | Grants permission to get a specific activity record | Read | not listed | not listed |
| `freetier:GetAccountPlanState` | Grants permission to get all of the information related to the state of the account plan related to Free Tier | Read | not listed | not listed |
| `freetier:GetFreeTierUsage` | Grants permission to get free tier usage limits and MTD usage status | Read | not listed | not listed |
| `freetier:ListAccountActivities` | Grants permission to list available activities | List | not listed | not listed |
| `freetier:UpgradeAccountPlan` | Grants permission to trigger an upgrade of account plan | Write | not listed | not listed |
| `freetier:GetFreeTierAlertPreference` | Grants permission to get free tier alert preference (email address) | Read | not listed | not listed |
| `freetier:PutFreeTierAlertPreference` | Grants permission to set free tier alert preference (email address) | Write | not listed | not listed |

### API operations and the actions they authorize

| Operation | SDK client | IAM actions |
|---|---|---|
| `GetAccountActivity` | not listed | `freetier:GetAccountActivity` |
| `GetAccountPlanState` | not listed | `freetier:GetAccountPlanState` |
| `GetFreeTierUsage` | not listed | `freetier:GetFreeTierUsage`, `aws-portal:ViewBilling` |
| `ListAccountActivities` | not listed | `freetier:ListAccountActivities` |
| `UpgradeAccountPlan` | not listed | `freetier:UpgradeAccountPlan` |

## Notes

- Source: https://docs.aws.amazon.com/service-authorization/latest/reference/list_freetier.html (Service Authorization Reference, retrieved 2026-12-23 as the Markdown twin https://docs.aws.amazon.com/service-authorization/latest/reference/full.md; CC BY-SA 4.0). All names, descriptions, access levels, ARN formats, condition-key types and the operation-to-action mapping are as written there. "not listed" means the documentation has no value.
- Source: https://docs.aws.amazon.com/cost-management/latest/userguide/ce-q-security.html (retrieved 2026-12-24 as the Markdown twin https://docs.aws.amazon.com/cost-management/latest/userguide/ce-q-security.md). The policy example in Signature / Usage is copied from this page of the service's own documentation (code in the AWS documentation: MIT-0).
- Not published: none. The Service Authorization Reference JSON (used only for a local cross-check, not published) lists nothing for this prefix that the documentation page lacks.

## Related

- [README](README.md)
