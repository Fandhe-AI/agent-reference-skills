---
source: https://docs.aws.amazon.com/service-authorization/latest/reference/list_freetier.html
---

# AWS Free Tier IAM actions, resources and condition keys (`freetier`)

## Signature / Usage

Use `freetier:<Action>` in the `Action` element of an IAM policy. The tables below list the actions, resource types, condition keys and API operations of `freetier` from the Service Authorization Reference.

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

- Source: https://docs.aws.amazon.com/service-authorization/latest/reference/list_freetier.html (Service Authorization Reference, retrieved 2026-12-01 as the Markdown twin https://docs.aws.amazon.com/service-authorization/latest/reference/full.md; CC BY-SA 4.0). All names, descriptions, access levels, ARN formats, condition-key types and the operation-to-action mapping are as written there. "not listed" means the documentation has no value.
- No policy example: none of the searched AWS documentation pages (3 page(s) of the service's own guide, Markdown twins retrieved 2026-12-01 and 2026-12-17, and 655 pages of the IAM User Guide, Markdown twins retrieved 2026-12-01) contains a JSON policy example whose `Action` or `NotAction` names `freetier:`.
- Not published: none. The Service Authorization Reference JSON (used only for a local cross-check, not published) lists nothing for this prefix that the documentation page lacks.

## Related

- [README](README.md)
