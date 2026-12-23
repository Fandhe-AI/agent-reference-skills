---
source: https://docs.aws.amazon.com/service-authorization/latest/reference/list_bcm-recommended-actions.html
---

# AWS Billing And Cost Management Recommended Actions IAM actions, resources and condition keys (`bcm-recommended-actions`)

## Signature / Usage

Use `bcm-recommended-actions:<Action>` in the `Action` element of an IAM policy. The tables below list the actions, resource types, condition keys and API operations of `bcm-recommended-actions` from the Service Authorization Reference.

## Options / Props

### Actions

| Action | Description | Access level | Resource types (*required) | Condition keys |
|---|---|---|---|---|
| `bcm-recommended-actions:ListRecommendedActions` | Grants permission to list all recommended actions | List | not listed | not listed |

### API operations and the actions they authorize

| Operation | SDK client | IAM actions |
|---|---|---|
| `ListRecommendedActions` | not listed | `bcm-recommended-actions:ListRecommendedActions` |

## Notes

- Source: https://docs.aws.amazon.com/service-authorization/latest/reference/list_bcm-recommended-actions.html (Service Authorization Reference, retrieved 2026-12-23 as the Markdown twin https://docs.aws.amazon.com/service-authorization/latest/reference/full.md; CC BY-SA 4.0). All names, descriptions, access levels, ARN formats, condition-key types and the operation-to-action mapping are as written there. "not listed" means the documentation has no value.
- No policy example: no page of the AWS Cost Management User Guide, the AWS Billing User Guide and the AWS Billing and Cost Management API Reference (all pages searched, retrieved 2026-12-24), and none of the 655 searched pages of the IAM User Guide (retrieved 2026-12-01), contains a JSON policy example whose `Action` or `NotAction` names `bcm-recommended-actions:`. The AWS Billing User Guide only lists the action names in a table.
- Not published: none. The Service Authorization Reference JSON (used only for a local cross-check, not published) lists nothing for this prefix that the documentation page lacks.

## Related

- [README](README.md)
