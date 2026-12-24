---
source: https://docs.aws.amazon.com/service-authorization/latest/reference/list_budgets.html
---

# AWS Budget Service IAM actions, resources and condition keys (`budgets`)

## Signature / Usage

Use `budgets:<Action>` in the `Action` element of an IAM policy. The tables below list the actions, resource types, condition keys and API operations of `budgets` from the Service Authorization Reference.

Snippet taken from https://docs.aws.amazon.com/cost-management/latest/userguide/billing-permissions-ref.html (lines 219-234 of its Markdown twin https://docs.aws.amazon.com/cost-management/latest/userguide/billing-permissions-ref.md, retrieved 2026-12-01, verbatim: a policy example from the service's own documentation):

```json
{
  "Version":"2012-10-17",
  "Statement" : [
    {
      "Sid": "AWSBudgetsReadOnlyAccess",
      "Effect" : "Allow",
      "Action" : [
        "aws-portal:ViewBilling",
        "budgets:ViewBudget",
        "budgets:Describe*",
        "budgets:ListTagsForResource"
      ],
      "Resource" : "*"
    }
  ]
}
```

## Options / Props

### Actions

| Action | Description | Access level | Resource types (*required) | Condition keys |
|---|---|---|---|---|
| `budgets:CreateBudgetAction` | Grants permission to configure a response that executes once your budget exceeds a specific budget threshold. Creating a budget action with tags also requires the 'budgets:TagResource' permission | Write | budgetAction\* | `aws:RequestTag/${TagKey}`, `aws:ResourceTag/${TagKey}`, `aws:TagKeys` |
| `budgets:DeleteBudgetAction` | Grants permission to delete an action that is associated with a specific budget | Write | budgetAction\* | `aws:RequestTag/${TagKey}`, `aws:ResourceTag/${TagKey}`, `aws:TagKeys` |
| `budgets:DescribeBudgetAction` | Grants permission to retrieve the details of a specific budget action associated with a budget | Read | budgetAction\* | `aws:RequestTag/${TagKey}`, `aws:ResourceTag/${TagKey}`, `aws:TagKeys` |
| `budgets:DescribeBudgetActionHistories` | Grants permission to retrieve a historical view of the budget actions statuses associated with a particular budget action. These status include statues such as 'Standby', 'Pending' and 'Executed' | Read | budgetAction\* | `aws:RequestTag/${TagKey}`, `aws:ResourceTag/${TagKey}`, `aws:TagKeys` |
| `budgets:DescribeBudgetActionsForAccount` | Grants permission to retrieve the details of all of the budget actions associated with your account | Read | not listed | not listed |
| `budgets:DescribeBudgetActionsForBudget` | Grants permission to retrieve the details of all of the budget actions associated with a budget | Read | budget\* | `aws:RequestTag/${TagKey}`, `aws:ResourceTag/${TagKey}`, `aws:TagKeys` |
| `budgets:ExecuteBudgetAction` | Grants permission to initiate a pending budget action as well as reverse a previously executed budget action | Write | budgetAction\* | `aws:RequestTag/${TagKey}`, `aws:ResourceTag/${TagKey}`, `aws:TagKeys` |
| `budgets:ListTagsForResource` | Grants permission to view resource tags for a budget or budget action | Read | budget, budgetAction | `aws:RequestTag/${TagKey}`, `aws:ResourceTag/${TagKey}`, `aws:TagKeys` |
| `budgets:ModifyBudget` | Grants permission to create and modify budgets, and edit budget details. Creating a budget with tags also requires the 'budgets:TagResource' permission | Write | budget\* | `aws:RequestTag/${TagKey}`, `aws:ResourceTag/${TagKey}`, `aws:TagKeys` |
| `budgets:TagResource` | Grants permission to apply resource tags to a budget or budget action. Also needed to create a budget or budget action with tags | Tagging, Write | budget, budgetAction | `aws:RequestTag/${TagKey}`, `aws:ResourceTag/${TagKey}`, `aws:TagKeys` |
| `budgets:UntagResource` | Grants permission to remove resource tags from a budget or budget action | Tagging, Write | budget, budgetAction | `aws:RequestTag/${TagKey}`, `aws:ResourceTag/${TagKey}`, `aws:TagKeys` |
| `budgets:UpdateBudgetAction` | Grants permission to update the details of a specific budget action associated with a budget | Write | budgetAction\* | `aws:RequestTag/${TagKey}`, `aws:ResourceTag/${TagKey}`, `aws:TagKeys` |
| `budgets:ViewBudget` | Grants permission to view budgets and budget details | Read | budget\* | `aws:RequestTag/${TagKey}`, `aws:ResourceTag/${TagKey}`, `aws:TagKeys` |

### Resource types

| Resource type | ARN | Condition keys |
|---|---|---|
| `budget` | `arn:${Partition}:budgets::${Account}:budget/${BudgetName}` | `aws:RequestTag/${TagKey}`, `aws:ResourceTag/${TagKey}`, `aws:TagKeys` |
| `budgetAction` | `arn:${Partition}:budgets::${Account}:budget/${BudgetName}/action/${ActionId}` | `aws:RequestTag/${TagKey}`, `aws:ResourceTag/${TagKey}`, `aws:TagKeys` |

### Condition keys

| Condition key | Description | Type |
|---|---|---|
| `aws:RequestTag/${TagKey}` | Filters access based on the tags that are passed in the request | String |
| `aws:ResourceTag/${TagKey}` | Filters access based on the tags associated with the resource | String |
| `aws:TagKeys` | Filters access based on the tag keys that are passed in the request | ArrayOfString |

### API operations and the actions they authorize

| Operation | SDK client | IAM actions |
|---|---|---|
| `CreateBudget` | not listed | `budgets:ModifyBudget`, `budgets:TagResource`, `aws-portal:ModifyBilling` |
| `CreateBudgetAction` | not listed | `budgets:CreateBudgetAction`, `budgets:TagResource`, `aws-portal:ModifyBilling`, `iam:PassRole` |
| `CreateNotification` | not listed | `budgets:ModifyBudget`, `aws-portal:ModifyBilling` |
| `CreateSubscriber` | not listed | `budgets:ModifyBudget`, `aws-portal:ModifyBilling` |
| `DeleteBudget` | not listed | `budgets:ModifyBudget`, `aws-portal:ModifyBilling` |
| `DeleteBudgetAction` | not listed | `budgets:DeleteBudgetAction`, `aws-portal:ModifyBilling` |
| `DeleteNotification` | not listed | `budgets:ModifyBudget`, `aws-portal:ModifyBilling` |
| `DeleteSubscriber` | not listed | `budgets:ModifyBudget`, `aws-portal:ModifyBilling` |
| `DescribeBudget` | not listed | `budgets:ViewBudget`, `aws-portal:ViewBilling` |
| `DescribeBudgetAction` | not listed | `budgets:DescribeBudgetAction`, `aws-portal:ViewBilling` |
| `DescribeBudgetActionHistories` | not listed | `budgets:DescribeBudgetActionHistories`, `aws-portal:ViewBilling` |
| `DescribeBudgetActionsForAccount` | not listed | `budgets:DescribeBudgetActionsForAccount`, `aws-portal:ViewBilling` |
| `DescribeBudgetActionsForBudget` | not listed | `budgets:DescribeBudgetActionsForBudget`, `aws-portal:ViewBilling` |
| `DescribeBudgetNotificationsForAccount` | not listed | `budgets:ViewBudget`, `aws-portal:ViewBilling` |
| `DescribeBudgetPerformanceHistory` | not listed | `budgets:ViewBudget`, `aws-portal:ViewBilling` |
| `DescribeBudgetSpend` | not listed | `aws-portal:ViewBilling` |
| `DescribeBudgetSpendForPrincipal` | not listed | `budgets:ViewBudget`, `aws-portal:ViewBilling` |
| `DescribeBudgets` | not listed | `budgets:ViewBudget`, `aws-portal:ViewBilling` |
| `DescribeNotificationsForBudget` | not listed | `budgets:ViewBudget`, `aws-portal:ViewBilling` |
| `DescribeSubscribersForNotification` | not listed | `budgets:ViewBudget`, `aws-portal:ViewBilling` |
| `ExecuteBudgetAction` | not listed | `budgets:ExecuteBudgetAction`, `aws-portal:ModifyBilling` |
| `ListTagsForResource` | not listed | `budgets:ListTagsForResource`, `aws-portal:ViewBilling` |
| `TagResource` | not listed | `budgets:TagResource`, `aws-portal:ModifyBilling` |
| `UntagResource` | not listed | `budgets:UntagResource`, `aws-portal:ModifyBilling` |
| `UpdateBudget` | not listed | `budgets:ModifyBudget`, `aws-portal:ModifyBilling` |
| `UpdateBudgetAction` | not listed | `budgets:UpdateBudgetAction`, `aws-portal:ModifyBilling`, `iam:PassRole` |
| `UpdateNotification` | not listed | `budgets:ModifyBudget`, `aws-portal:ModifyBilling` |
| `UpdateSubscriber` | not listed | `budgets:ModifyBudget`, `aws-portal:ModifyBilling` |

## Notes

- Source: https://docs.aws.amazon.com/service-authorization/latest/reference/list_budgets.html (Service Authorization Reference, retrieved 2026-12-23 as the Markdown twin https://docs.aws.amazon.com/service-authorization/latest/reference/full.md; CC BY-SA 4.0). All names, descriptions, access levels, ARN formats, condition-key types and the operation-to-action mapping are as written there. "not listed" means the documentation has no value.
- Source: https://docs.aws.amazon.com/cost-management/latest/userguide/billing-permissions-ref.html (retrieved 2026-12-01 as the Markdown twin https://docs.aws.amazon.com/cost-management/latest/userguide/billing-permissions-ref.md). The policy example in Signature / Usage is copied from this page of the service's own documentation (code in the AWS documentation: MIT-0).
- Not published: none. The Service Authorization Reference JSON (used only for a local cross-check, not published) lists nothing for this prefix that the documentation page lacks.

## Related

- [README](README.md)
