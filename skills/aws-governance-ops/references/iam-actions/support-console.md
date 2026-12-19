---
source: https://docs.aws.amazon.com/service-authorization/latest/reference/list_support-console.html
---

# AWS Support Console IAM actions, resources and condition keys (`support-console`)

## Signature / Usage

Use `support-console:<Action>` in the `Action` element of an IAM policy. The tables below list the actions, resource types, condition keys and API operations of `support-console` from the Service Authorization Reference.

## Options / Props

### Actions

| Action | Description | Access level | Resource types (*required) | Condition keys |
|---|---|---|---|---|
| `support-console:CheckSubscription` | Grants permission to check whether the account has access to given product | Read | not listed | not listed |
| `support-console:CreateCaseDraft` | Grants permission to create or update case draft for the given case type | Write | not listed | not listed |
| `support-console:CreateContact` | Grants permission to create an authenticated contact for the given contact type | Write | not listed | not listed |
| `support-console:DeleteCaseDraft` | Grants permission to delete a case draft for the given case type | Write | not listed | not listed |
| `support-console:DescribeDynamicHelp` | Grants permission to get dynamic help resources for given service and category | Read | not listed | not listed |
| `support-console:GetAccountGovCloudEnabled` | Grants permission to determines whether the calling account is GovCloud enabled | Read | not listed | not listed |
| `support-console:GetAccountState` | Grants permission to get the state of the calling account | Read | not listed | not listed |
| `support-console:GetBanner` | Grants permission to get the support banner information | Read | not listed | not listed |
| `support-console:GetCaseDraft` | Grants permission to get a case draft for given case type | Read | not listed | not listed |
| `support-console:GetIssueClassificationPredictions` | Grants permission to get classification predictions of an issue | Read | not listed | not listed |
| `support-console:GetIssueTextSummary` | Grants permission to get a generated text summary of an issue | Read | not listed | not listed |
| `support-console:GetQuestionnaire` | Grants permission to get a feedback questionnaire | Read | not listed | not listed |
| `support-console:SaveFeedback` | Grants permission to save questionnaire feedback | Write | not listed | not listed |

## Notes

- Source: https://docs.aws.amazon.com/service-authorization/latest/reference/list_support-console.html (Service Authorization Reference, retrieved 2026-12-01 as the Markdown twin https://docs.aws.amazon.com/service-authorization/latest/reference/full.md; CC BY-SA 4.0). All names, descriptions, access levels, ARN formats, condition-key types and the operation-to-action mapping are as written there. "not listed" means the documentation has no value.
- No policy example: none of the searched AWS documentation pages (1 page(s) of the service's own guide and 655 pages of the IAM User Guide, Markdown twins retrieved 2026-12-01) contains a JSON policy example whose `Action` or `NotAction` names `support-console:`.
- Not published: none. The Service Authorization Reference JSON (used only for a local cross-check, not published) lists nothing for this prefix that the documentation page lacks.

## Related

- [README](README.md)
