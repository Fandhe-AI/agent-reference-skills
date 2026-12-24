---
source: https://docs.aws.amazon.com/service-authorization/latest/reference/list_network-security-director.html
---

# AWS Shield network security director IAM actions, resources and condition keys (`network-security-director`)

## Signature / Usage

Use `network-security-director:<Action>` in the `Action` element of an IAM policy. The tables below list the actions, resource types, condition keys and API operations of `network-security-director` from the Service Authorization Reference.

## Options / Props

### Actions

| Action | Description | Access level | Resource types (*required) | Condition keys |
|---|---|---|---|---|
| `network-security-director:GetFinding` | Grants permission to get a finding | Read | not listed | not listed |
| `network-security-director:GetResource` | Grants permission to get a resource | Read | not listed | not listed |
| `network-security-director:ListAccountSummaries` | Grants permission to list account summaries for an account | List | not listed | not listed |
| `network-security-director:ListFindings` | Grants permission to list findings | List | not listed | not listed |
| `network-security-director:ListInsights` | Grants permission to list insights about the latest network security scan | List | not listed | not listed |
| `network-security-director:ListRemediations` | Grants permission to list remediations for a finding | List | not listed | not listed |
| `network-security-director:ListResources` | Grants permission to list resources | List | not listed | not listed |
| `network-security-director:UpdateFinding` | Grants permission to update the status of a finding | Write | not listed | not listed |

## Notes

- Source: https://docs.aws.amazon.com/service-authorization/latest/reference/list_network-security-director.html (Service Authorization Reference, retrieved 2026-12-23 as the Markdown twin https://docs.aws.amazon.com/service-authorization/latest/reference/full.md; CC BY-SA 4.0). All names, descriptions, access levels, ARN formats, condition-key types and the operation-to-action mapping are as written there. "not listed" means the documentation has no value.
- No policy example: no page of the AWS WAF, AWS Firewall Manager, and AWS Shield Advanced Developer Guide, the AWS Network Security Manager Developer Guide, the AWS WAFV2 API Reference, the AWS Shield Advanced API Reference and the AWS Network Security Manager API Reference (all pages searched, retrieved 2026-12-24), and none of the 655 searched pages of the IAM User Guide (retrieved 2026-12-01), contains a JSON policy example whose `Action` or `NotAction` names `network-security-director:`.
- Not published: none. The Service Authorization Reference JSON (used only for a local cross-check, not published) lists nothing for this prefix that the documentation page lacks.

## Related

- [README](README.md)
