---
source: https://docs.aws.amazon.com/service-authorization/latest/reference/list_consolidatedbilling.html
---

# AWS Consolidated Billing IAM actions, resources and condition keys (`consolidatedbilling`)

## Signature / Usage

Use `consolidatedbilling:<Action>` in the `Action` element of an IAM policy. The tables below list the actions, resource types, condition keys and API operations of `consolidatedbilling` from the Service Authorization Reference.

## Options / Props

### Actions

| Action | Description | Access level | Resource types (*required) | Condition keys |
|---|---|---|---|---|
| `consolidatedbilling:GetAccountBillingRole` | Grants permission to get account role (Payer, Linked, Regular) | Read | not listed | not listed |
| `consolidatedbilling:ListLinkedAccounts` | Grants permission to get list of member/linked accounts | List | not listed | not listed |

## Notes

- Source: https://docs.aws.amazon.com/service-authorization/latest/reference/list_consolidatedbilling.html (Service Authorization Reference, retrieved 2026-12-23 as the Markdown twin https://docs.aws.amazon.com/service-authorization/latest/reference/full.md; CC BY-SA 4.0). All names, descriptions, access levels, ARN formats, condition-key types and the operation-to-action mapping are as written there. "not listed" means the documentation has no value.
- No policy example: no page of the AWS Billing User Guide, the AWS Cost Management User Guide and the AWS Billing and Cost Management API Reference (all pages searched, retrieved 2026-12-24), and none of the 655 searched pages of the IAM User Guide (retrieved 2026-12-01), contains a JSON policy example whose `Action` or `NotAction` names `consolidatedbilling:`. The AWS Billing User Guide only lists the action names in tables.
- Not published: none. The Service Authorization Reference JSON (used only for a local cross-check, not published) lists nothing for this prefix that the documentation page lacks.

## Related

- [README](README.md)
