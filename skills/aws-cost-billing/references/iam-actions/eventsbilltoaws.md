---
source: https://docs.aws.amazon.com/service-authorization/latest/reference/list_eventsbilltoaws.html
---

# AWS reInvent event pass amount charge to customer AWS account IAM actions, resources and condition keys (`eventsbilltoaws`)

## Signature / Usage

Use `eventsbilltoaws:<Action>` in the `Action` element of an IAM policy. The tables below list the actions, resource types, condition keys and API operations of `eventsbilltoaws` from the Service Authorization Reference.

## Options / Props

### Actions

| Action | Description | Access level | Resource types (*required) | Condition keys |
|---|---|---|---|---|
| `eventsbilltoaws:approve` | Grants permission to approve or deny the reinvent pass charge to AWS account | Write | not listed | `aws:RequestTag/${TagKey}`, `aws:ResourceTag/${TagKey}`, `aws:TagKeys` |
| `eventsbilltoaws:info` | Grants permission to get the AWS reinvent pass purchase details | Read | not listed | `aws:RequestTag/${TagKey}`, `aws:ResourceTag/${TagKey}`, `aws:TagKeys` |

### Resource types

| Resource type | ARN | Condition keys |
|---|---|---|
| `approve` | `arn:${Partition}:eventsbilltoaws:${Region}:${Account}:${RelativeId}` | `aws:ResourceTag/${TagKey}` |
| `info` | `arn:${Partition}:eventsbilltoaws:${Region}:${Account}:${RelativeId}` | `aws:ResourceTag/${TagKey}` |

### Condition keys

| Condition key | Description | Type |
|---|---|---|
| `aws:RequestTag/${TagKey}` | Filters access by the presence of tag key-value pairs in the request | String |
| `aws:ResourceTag/${TagKey}` | Filters access by tag key-value pairs attached to the resource | String |
| `aws:TagKeys` | Filters access by a key that is present in the request | ArrayOfString |

## Notes

- Source: https://docs.aws.amazon.com/service-authorization/latest/reference/list_eventsbilltoaws.html (Service Authorization Reference, retrieved 2026-12-23 as the Markdown twin https://docs.aws.amazon.com/service-authorization/latest/reference/full.md; CC BY-SA 4.0). All names, descriptions, access levels, ARN formats, condition-key types and the operation-to-action mapping are as written there. "not listed" means the documentation has no value.
- No policy example: no page of the eventsbilltoaws reference, the AWS Events reference, the AWS Events API Developer Guide and the AWS Billing User Guide (all pages searched, retrieved 2026-12-24), and none of the 655 searched pages of the IAM User Guide (retrieved 2026-12-01), contains a JSON policy example whose `Action` or `NotAction` names `eventsbilltoaws:`. The documentation only lists the two actions.
- Not published: none. The Service Authorization Reference JSON (used only for a local cross-check, not published) lists nothing for this prefix that the documentation page lacks.

## Related

- [README](README.md)
