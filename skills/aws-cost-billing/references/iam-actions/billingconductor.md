---
source: https://docs.aws.amazon.com/service-authorization/latest/reference/list_billingconductor.html
---

# AWS Billing Conductor IAM actions, resources and condition keys (`billingconductor`)

## Signature / Usage

Use `billingconductor:<Action>` in the `Action` element of an IAM policy. The tables below list the actions, resource types, condition keys and API operations of `billingconductor` from the Service Authorization Reference.

Snippet taken from https://docs.aws.amazon.com/billingconductor/latest/userguide/security_iam_id-based-policy-examples.html (lines 128-147 of its Markdown twin https://docs.aws.amazon.com/billingconductor/latest/userguide/security_iam_id-based-policy-examples.md, retrieved 2026-12-17, verbatim: a policy example from the service's own documentation):

```json
{
    "Version":"2012-10-17",
    "Statement": [
        {
            "Effect": "Allow",
            "Action": "billingconductor:List*",
            "Resource": "*"
        },
        {
            "Effect": "Allow",
            "Action": "organizations:ListAccounts",
            "Resource": "*"
        },
        {
            "Effect": "Allow",
            "Action": "pricing:DescribeServices",
            "Resource": "*"
        }
    ]
}
```

## Options / Props

### Actions

| Action | Description | Access level | Resource types (*required) | Condition keys |
|---|---|---|---|---|
| `billingconductor:AssociateAccounts` | Grants permission to associate between one and 30 accounts to a billing group | Write | billinggroup\* | `aws:ResourceTag/${TagKey}` |
| `billingconductor:AssociatePricingRules` | Grants permission to associate pricing rules | Write | pricingplan\*, pricingrule\* | `aws:ResourceTag/${TagKey}` |
| `billingconductor:BatchAssociateResourcesToCustomLineItem` | Grants permission to batch associate resources to a percentage custom line item | Write | customlineitem\* | `aws:ResourceTag/${TagKey}` |
| `billingconductor:BatchDisassociateResourcesFromCustomLineItem` | Grants permission to batch disassociate resources from a percentage custom line item | Write | customlineitem\* | `aws:ResourceTag/${TagKey}` |
| `billingconductor:CreateBillingGroup` | Grants permission to create a billing group | Write | pricingplan\* | `aws:RequestTag/${TagKey}`, `aws:ResourceTag/${TagKey}`, `aws:TagKeys` |
| `billingconductor:CreateCustomLineItem` | Grants permission to create a custom line item | Write | billinggroup\* | `aws:RequestTag/${TagKey}`, `aws:ResourceTag/${TagKey}`, `aws:TagKeys` |
| `billingconductor:CreatePricingPlan` | Grants permission to create a pricing plan | Write | pricingrule\* | `aws:RequestTag/${TagKey}`, `aws:ResourceTag/${TagKey}`, `aws:TagKeys` |
| `billingconductor:CreatePricingRule` | Grants permission to create a pricing rule | Write | not listed | `aws:RequestTag/${TagKey}`, `aws:TagKeys` |
| `billingconductor:DeleteBillingGroup` | Grants permission to delete a billing group | Write | billinggroup\* | `aws:ResourceTag/${TagKey}` |
| `billingconductor:DeleteCustomLineItem` | Grants permission to delete a custom line item | Write | customlineitem\* | `aws:ResourceTag/${TagKey}` |
| `billingconductor:DeletePricingPlan` | Grants permission to delete a pricing plan | Write | pricingplan\* | `aws:ResourceTag/${TagKey}` |
| `billingconductor:DeletePricingRule` | Grants permission to delete a pricing rule | Write | pricingrule\* | `aws:ResourceTag/${TagKey}` |
| `billingconductor:DisassociateAccounts` | Grants permission to detach between one and 30 accounts from a billing group | Write | billinggroup\* | `aws:ResourceTag/${TagKey}` |
| `billingconductor:DisassociatePricingRules` | Grants permission to disassociate pricing rules | Write | pricingplan\*, pricingrule\* | `aws:ResourceTag/${TagKey}` |
| `billingconductor:GetBillingGroupCostReport` | Grants permission to view the billing group cost report for the specified billing group | Read | billinggroup\* | `aws:ResourceTag/${TagKey}` |
| `billingconductor:GetBillingTransferPreference` | Grants permission to get the billing transfer preference | Read | not listed | not listed |
| `billingconductor:ListAccountAssociations` | Grants permission to list the linked accounts of the payer account for the given billing period while also providing the billing group the linked accounts belong to | List | not listed | not listed |
| `billingconductor:ListBillingGroupCostReports` | Grants permission to view the billing group cost report | Read | not listed | not listed |
| `billingconductor:ListBillingGroups` | Grants permission to view the details of billing groups | Read | not listed | not listed |
| `billingconductor:ListCustomLineItemVersions` | Grants permission to view custom line item versions | Read | customlineitem\* | `aws:ResourceTag/${TagKey}` |
| `billingconductor:ListCustomLineItems` | Grants permission to view custom line item details | Read | not listed | not listed |
| `billingconductor:ListPricingPlans` | Grants permission to view the pricing plans details | Read | not listed | not listed |
| `billingconductor:ListPricingPlansAssociatedWithPricingRule` | Grants permission to list pricing plans associated with a pricing rule | List | pricingrule\* | `aws:ResourceTag/${TagKey}` |
| `billingconductor:ListPricingRules` | Grants permission to view pricing rules details | Read | not listed | not listed |
| `billingconductor:ListPricingRulesAssociatedToPricingPlan` | Grants permission to list pricing rules associated to a pricing plan | List | pricingplan\* | `aws:ResourceTag/${TagKey}` |
| `billingconductor:ListResourcesAssociatedToCustomLineItem` | Grants permission to list resources associated to a percentage custom line item | List | customlineitem\* | `aws:ResourceTag/${TagKey}` |
| `billingconductor:ListTagsForResource` | Grants permission to list tags of a resource | Read | billinggroup, customlineitem, pricingplan, pricingrule | `aws:RequestTag/${TagKey}`, `aws:ResourceTag/${TagKey}`, `aws:TagKeys` |
| `billingconductor:TagResource` | Grants permission to tag a resource | Tagging, Write | billinggroup, customlineitem, pricingplan, pricingrule | `aws:RequestTag/${TagKey}`, `aws:ResourceTag/${TagKey}`, `aws:TagKeys` |
| `billingconductor:UntagResource` | Grants permission to untag a resource | Tagging, Write | billinggroup, customlineitem, pricingplan, pricingrule | `aws:ResourceTag/${TagKey}`, `aws:TagKeys` |
| `billingconductor:UpdateBillingGroup` | Grants permission to update a billing group | Write | billinggroup\* | `aws:ResourceTag/${TagKey}` |
| `billingconductor:UpdateBillingTransferPreference` | Grants permission to update the billing transfer preference | Write | not listed | `billingconductor:PricingPlanArn` |
| `billingconductor:UpdateCustomLineItem` | Grants permission to update a custom line item | Write | customlineitem\* | `aws:ResourceTag/${TagKey}` |
| `billingconductor:UpdatePricingPlan` | Grants permission to update a pricing plan | Write | pricingplan\* | `aws:ResourceTag/${TagKey}` |
| `billingconductor:UpdatePricingRule` | Grants permission to update a pricing rule | Write | pricingrule\* | `aws:ResourceTag/${TagKey}` |

### Resource types

| Resource type | ARN | Condition keys |
|---|---|---|
| `billinggroup` | `arn:${Partition}:billingconductor::${Account}:billinggroup/${BillingGroupId}` | `aws:ResourceTag/${TagKey}` |
| `customlineitem` | `arn:${Partition}:billingconductor::${Account}:customlineitem/${CustomLineItemId}` | `aws:ResourceTag/${TagKey}` |
| `pricingplan` | `arn:${Partition}:billingconductor::${Account}:pricingplan/${PricingPlanId}` | `aws:ResourceTag/${TagKey}` |
| `pricingrule` | `arn:${Partition}:billingconductor::${Account}:pricingrule/${PricingRuleId}` | `aws:ResourceTag/${TagKey}` |

### Condition keys

| Condition key | Description | Type |
|---|---|---|
| `aws:RequestTag/${TagKey}` | Filters access by the tags that are passed in the request | String |
| `aws:ResourceTag/${TagKey}` | Filters access by the tags associated with the resource | String |
| `aws:TagKeys` | Filters access by the tag keys that are passed in the request | ArrayOfString |
| `billingconductor:PricingPlanArn` | Filters access by the pricing plan ARN specified in the request | ARN |

### API operations and the actions they authorize

| Operation | SDK client | IAM actions |
|---|---|---|
| `AssociateAccounts` | not listed | `billingconductor:AssociateAccounts` |
| `AssociatePricingRules` | not listed | `billingconductor:AssociatePricingRules` |
| `BatchAssociateResourcesToCustomLineItem` | not listed | `billingconductor:BatchAssociateResourcesToCustomLineItem` |
| `BatchDisassociateResourcesFromCustomLineItem` | not listed | `billingconductor:BatchDisassociateResourcesFromCustomLineItem` |
| `CreateBillingGroup` | not listed | `billingconductor:CreateBillingGroup`, `billingconductor:TagResource` |
| `CreateCustomLineItem` | not listed | `billingconductor:CreateCustomLineItem`, `billingconductor:TagResource` |
| `CreatePricingPlan` | not listed | `billingconductor:CreatePricingPlan`, `billingconductor:TagResource` |
| `CreatePricingRule` | not listed | `billingconductor:CreatePricingRule`, `billingconductor:TagResource` |
| `DeleteBillingGroup` | not listed | `billingconductor:DeleteBillingGroup` |
| `DeleteCustomLineItem` | not listed | `billingconductor:DeleteCustomLineItem` |
| `DeletePricingPlan` | not listed | `billingconductor:DeletePricingPlan` |
| `DeletePricingRule` | not listed | `billingconductor:DeletePricingRule` |
| `DisassociateAccounts` | not listed | `billingconductor:DisassociateAccounts` |
| `DisassociatePricingRules` | not listed | `billingconductor:DisassociatePricingRules` |
| `GetBillingGroupCostReport` | not listed | `billingconductor:GetBillingGroupCostReport` |
| `GetBillingTransferPreference` | not listed | `billingconductor:GetBillingTransferPreference` |
| `ListAccountAssociations` | not listed | `billingconductor:ListAccountAssociations`, `organizations:ListAccounts` |
| `ListBillingGroupCostReports` | not listed | `billingconductor:ListBillingGroupCostReports` |
| `ListBillingGroups` | not listed | `billingconductor:ListBillingGroups` |
| `ListCustomLineItemVersions` | not listed | `billingconductor:ListCustomLineItemVersions` |
| `ListCustomLineItems` | not listed | `billingconductor:ListCustomLineItems` |
| `ListPricingPlans` | not listed | `billingconductor:ListPricingPlans` |
| `ListPricingPlansAssociatedWithPricingRule` | not listed | `billingconductor:ListPricingPlansAssociatedWithPricingRule` |
| `ListPricingRules` | not listed | `billingconductor:ListPricingRules` |
| `ListPricingRulesAssociatedToPricingPlan` | not listed | `billingconductor:ListPricingRulesAssociatedToPricingPlan` |
| `ListResourcesAssociatedToCustomLineItem` | not listed | `billingconductor:ListResourcesAssociatedToCustomLineItem` |
| `ListTagsForResource` | not listed | `billingconductor:ListTagsForResource` |
| `TagResource` | not listed | `billingconductor:TagResource` |
| `UntagResource` | not listed | `billingconductor:UntagResource` |
| `UpdateBillingGroup` | not listed | `billingconductor:UpdateBillingGroup` |
| `UpdateBillingTransferPreference` | not listed | `billingconductor:UpdateBillingTransferPreference` |
| `UpdateCustomLineItem` | not listed | `billingconductor:UpdateCustomLineItem` |
| `UpdatePricingPlan` | not listed | `billingconductor:UpdatePricingPlan` |
| `UpdatePricingRule` | not listed | `billingconductor:UpdatePricingRule` |

## Notes

- Source: https://docs.aws.amazon.com/service-authorization/latest/reference/list_billingconductor.html (Service Authorization Reference, retrieved 2026-12-01 as the Markdown twin https://docs.aws.amazon.com/service-authorization/latest/reference/full.md; CC BY-SA 4.0). All names, descriptions, access levels, ARN formats, condition-key types and the operation-to-action mapping are as written there. "not listed" means the documentation has no value.
- Source: https://docs.aws.amazon.com/billingconductor/latest/userguide/security_iam_id-based-policy-examples.html (retrieved 2026-12-17 as the Markdown twin https://docs.aws.amazon.com/billingconductor/latest/userguide/security_iam_id-based-policy-examples.md). The policy example in Signature / Usage is copied from this page of the service's own documentation (code in the AWS documentation: MIT-0).
- Not published: none. The Service Authorization Reference JSON (used only for a local cross-check, not published) lists nothing for this prefix that the documentation page lacks.

## Related

- [README](README.md)
