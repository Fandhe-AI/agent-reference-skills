---
source: https://docs.aws.amazon.com/service-authorization/latest/reference/list_savingsplans.html
---

# AWS Savings Plans IAM actions, resources and condition keys (`savingsplans`)

## Signature / Usage

Use `savingsplans:<Action>` in the `Action` element of an IAM policy. The tables below list the actions, resource types, condition keys and API operations of `savingsplans` from the Service Authorization Reference.

Snippet taken from https://docs.aws.amazon.com/savingsplans/latest/userguide/identity-access-management.html (lines 61-61 of its Markdown twin https://docs.aws.amazon.com/savingsplans/latest/userguide/identity-access-management.md, retrieved 2026-12-01, verbatim: a fragment, only the `Action` element of a policy and not a complete policy, from the service's own documentation):

```text
"Action": "savingsplans:Describe*"
```

## Options / Props

### Actions

| Action | Description | Access level | Resource types (*required) | Condition keys |
|---|---|---|---|---|
| `savingsplans:CreateSavingsPlan` | Grants permission to create a savings plan | Write | not listed | `aws:RequestTag/${TagKey}`, `aws:TagKeys` |
| `savingsplans:DeleteQueuedSavingsPlan` | Grants permission to delete the queued savings plan associated with customers account | Write | savingsplan\* | `aws:ResourceTag/${TagKey}` |
| `savingsplans:DescribeSavingsPlanRates` | Grants permission to describe the rates associated with customers savings plan | Read | savingsplan\* | `aws:ResourceTag/${TagKey}` |
| `savingsplans:DescribeSavingsPlans` | Grants permission to describe the savings plans associated with customers account | Read | savingsplan\* | `aws:ResourceTag/${TagKey}` |
| `savingsplans:DescribeSavingsPlansOfferingRates` | Grants permission to describe the rates assciated with savings plans offerings | Read | not listed | not listed |
| `savingsplans:DescribeSavingsPlansOfferings` | Grants permission to describe the savings plans offerings that customer is eligible to purchase | Read | not listed | not listed |
| `savingsplans:ListTagsForResource` | Grants permission to list tags for a savings plan | List | savingsplan\* | `aws:ResourceTag/${TagKey}` |
| `savingsplans:ReturnSavingsPlan` | Grants permission to return a savings plan | Write | savingsplan\* | `aws:ResourceTag/${TagKey}` |
| `savingsplans:TagResource` | Grants permission to tag a savings plan | Tagging, Write | savingsplan\* | `aws:RequestTag/${TagKey}`, `aws:ResourceTag/${TagKey}`, `aws:TagKeys` |
| `savingsplans:UntagResource` | Grants permission to untag a savings plan | Tagging, Write | savingsplan\* | `aws:ResourceTag/${TagKey}`, `aws:TagKeys` |

### Resource types

| Resource type | ARN | Condition keys |
|---|---|---|
| `savingsplan` | `arn:${Partition}:savingsplans::${Account}:savingsplan/${ResourceId}` | `aws:ResourceTag/${TagKey}` |

### Condition keys

| Condition key | Description | Type |
|---|---|---|
| `aws:RequestTag/${TagKey}` | Filters access by the allowed set of values for each of the tags | String |
| `aws:ResourceTag/${TagKey}` | Filters access by tag-value associated with the resource | String |
| `aws:TagKeys` | Filters access by the presence of mandatory tags in the request | ArrayOfString |

### API operations and the actions they authorize

| Operation | SDK client | IAM actions |
|---|---|---|
| `CreateSavingsPlan` | not listed | `savingsplans:CreateSavingsPlan`, `savingsplans:TagResource` |
| `DeleteQueuedSavingsPlan` | not listed | `savingsplans:DeleteQueuedSavingsPlan` |
| `DescribeSavingsPlanRates` | not listed | `savingsplans:DescribeSavingsPlanRates` |
| `DescribeSavingsPlans` | not listed | `savingsplans:DescribeSavingsPlans` |
| `DescribeSavingsPlansOfferingRates` | not listed | `savingsplans:DescribeSavingsPlansOfferingRates` |
| `DescribeSavingsPlansOfferings` | not listed | `savingsplans:DescribeSavingsPlansOfferings` |
| `ListTagsForResource` | not listed | `savingsplans:ListTagsForResource` |
| `ReturnSavingsPlan` | not listed | `savingsplans:ReturnSavingsPlan` |
| `TagResource` | not listed | `savingsplans:TagResource` |
| `UntagResource` | not listed | `savingsplans:UntagResource` |

## Notes

- Source: https://docs.aws.amazon.com/service-authorization/latest/reference/list_savingsplans.html (Service Authorization Reference, retrieved 2026-12-23 as the Markdown twin https://docs.aws.amazon.com/service-authorization/latest/reference/full.md; CC BY-SA 4.0). All names, descriptions, access levels, ARN formats, condition-key types and the operation-to-action mapping are as written there. "not listed" means the documentation has no value.
- Source: https://docs.aws.amazon.com/savingsplans/latest/userguide/identity-access-management.html (retrieved 2026-12-01 as the Markdown twin https://docs.aws.amazon.com/savingsplans/latest/userguide/identity-access-management.md). The policy example in Signature / Usage (a fragment, only the `Action` element of a policy and not a complete policy) is copied from this page of the service's own documentation (code in the AWS documentation: MIT-0).
- No complete policy example: the example above (https://docs.aws.amazon.com/savingsplans/latest/userguide/identity-access-management.html) is only the `Action` element. No page of the Savings Plans User Guide and the Savings Plans API Reference (all pages searched, retrieved 2026-12-24) contains a complete JSON policy example whose `Action` or `NotAction` names `savingsplans:`.
- Not published: none. The Service Authorization Reference JSON (used only for a local cross-check, not published) lists nothing for this prefix that the documentation page lacks.

## Related

- [README](README.md)
