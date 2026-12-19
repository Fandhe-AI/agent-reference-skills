---
source: https://docs.aws.amazon.com/service-authorization/latest/reference/list_supportplans.html
---

# AWS Support Plans IAM actions, resources and condition keys (`supportplans`)

## Signature / Usage

Use `supportplans:<Action>` in the `Action` element of an IAM policy. The tables below list the actions, resource types, condition keys and API operations of `supportplans` from the Service Authorization Reference.

## Options / Props

### Actions

| Action | Description | Access level | Resource types (*required) | Condition keys |
|---|---|---|---|---|
| `supportplans:AcceptSupportAgreement` | Grants permission to accept a support agreement for this AWS account | Write | not listed | not listed |
| `supportplans:CancelSupportAgreement` | Grants permission to cancel a support agreement for this AWS account | Write | not listed | not listed |
| `supportplans:CreateSupportAgreement` | Grants permission to create a support agreement for this AWS account | Write | not listed | not listed |
| `supportplans:CreateSupportPlanSchedule` | Grants permission to create support plan schedules for this AWS account | Write | not listed | not listed |
| `supportplans:GetSupportAgreement` | Grants permission to view details about a support agreement for this AWS account | Read | not listed | not listed |
| `supportplans:GetSupportPlan` | Grants permission to view details about the current support plan for this AWS account | Read | not listed | not listed |
| `supportplans:GetSupportPlanUpdateStatus` | Grants permission to view details about the status for a request to update a support plan | Read | not listed | not listed |
| `supportplans:ListSupportAgreementRevisions` | Grants permission to list support agreement revisions for this AWS account | List | not listed | not listed |
| `supportplans:ListSupportAgreements` | Grants permission to list support agreements for this AWS account | List | not listed | not listed |
| `supportplans:ListSupportPlanModifiers` | Grants permission to view a list of all support plan modifiers for this account | List | not listed | not listed |
| `supportplans:RejectSupportAgreement` | Grants permission to reject a support agreement for this AWS account | Write | not listed | not listed |
| `supportplans:StartSupportPlanUpdate` | Grants permission to update the support plan for this AWS account | Write | not listed | not listed |
| `supportplans:UpdateSupportAgreement` | Grants permission to update a support agreement for this AWS account | Write | not listed | not listed |

## Notes

- Source: https://docs.aws.amazon.com/service-authorization/latest/reference/list_supportplans.html (Service Authorization Reference, retrieved 2026-12-01 as the Markdown twin https://docs.aws.amazon.com/service-authorization/latest/reference/full.md; CC BY-SA 4.0). All names, descriptions, access levels, ARN formats, condition-key types and the operation-to-action mapping are as written there. "not listed" means the documentation has no value.
- No policy example: none of the searched AWS documentation pages (1 page(s) of the service's own guide and 655 pages of the IAM User Guide, Markdown twins retrieved 2026-12-01) contains a JSON policy example whose `Action` or `NotAction` names `supportplans:`.
- Not published: none. The Service Authorization Reference JSON (used only for a local cross-check, not published) lists nothing for this prefix that the documentation page lacks.

## Related

- [README](README.md)
