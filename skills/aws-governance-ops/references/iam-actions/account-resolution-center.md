---
source: https://docs.aws.amazon.com/service-authorization/latest/reference/list_account-resolution-center.html
---

# AWS Account Resolution Center IAM actions, resources and condition keys (`account-resolution-center`)

## Signature / Usage

Use `account-resolution-center:<Action>` in the `Action` element of an IAM policy. The tables below list the actions, resource types, condition keys and API operations of `account-resolution-center` from the Service Authorization Reference.

## Options / Props

### Actions

| Action | Description | Access level | Resource types (*required) | Condition keys |
|---|---|---|---|---|
| `account-resolution-center:BatchUpdateResourceDecision` | Grants permission to choose whether to keep or delete resources identified for review | Write | not listed | not listed |
| `account-resolution-center:CreateCase` | Grants permission to create a support case to request a review | Write | not listed | not listed |
| `account-resolution-center:GetAction` | Grants permission to get the details and steps of a required action | Read | not listed | not listed |
| `account-resolution-center:GetResourceDeletion` | Grants permission to get the progress and results of a resource deletion | Read | not listed | not listed |
| `account-resolution-center:GetResourceDiscovery` | Grants permission to get the progress and counts of a resource discovery | Read | not listed | not listed |
| `account-resolution-center:ListActions` | Grants permission to list the actions required to resolve restrictions on an account | List | not listed | not listed |
| `account-resolution-center:ListAffectedResources` | Grants permission to list the resources that deleting the resources marked for deletion would also delete, such as the resources in a CloudFormation stack or the instances in an Auto Scaling group | List | not listed | not listed |
| `account-resolution-center:ListCases` | Grants permission to list the account resolution support cases for an account | List | not listed | not listed |
| `account-resolution-center:ListDocuments` | Grants permission to list the documents submitted for account resolution | List | not listed | not listed |
| `account-resolution-center:ListResources` | Grants permission to list the resources identified for review in an account | List | not listed | not listed |
| `account-resolution-center:StartAccountResolution` | Grants permission to start resolving a required action | Write | not listed | not listed |
| `account-resolution-center:StartResourceDeletion` | Grants permission to start deleting the resources chosen for deletion | Write | not listed | not listed |
| `account-resolution-center:StartResourceDiscovery` | Grants permission to start identifying resources in an account that need review | Write | not listed | not listed |
| `account-resolution-center:UpdateResolution` | Grants permission to verify a step of a required action that is completed outside the account resolution flow | Write | not listed | not listed |

## Notes

- Source: https://docs.aws.amazon.com/service-authorization/latest/reference/list_account-resolution-center.html (Service Authorization Reference, retrieved 2026-12-23 as the Markdown twin https://docs.aws.amazon.com/service-authorization/latest/reference/full.md; CC BY-SA 4.0). All names, descriptions, access levels, ARN formats, condition-key types and the operation-to-action mapping are as written there. "not listed" means the documentation has no value.
- No policy example: no page of the AWS Support User Guide, the AWS Management Console Getting Started Guide and the AWS Account Management User Guide (all pages searched, retrieved 2026-12-24), and none of the 655 searched pages of the IAM User Guide (retrieved 2026-12-01), contains a JSON policy example whose `Action` or `NotAction` names `account-resolution-center:`.
- Not published: none. The Service Authorization Reference JSON (used only for a local cross-check, not published) lists nothing for this prefix that the documentation page lacks.

## Related

- [README](README.md)
