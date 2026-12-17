---
source: https://docs.aws.amazon.com/service-authorization/latest/reference/list_mapcredits.html
---

# AWS Migration Acceleration Program Credits IAM actions, resources and condition keys (`mapcredits`)

## Signature / Usage

Use `mapcredits:<Action>` in the `Action` element of an IAM policy. The tables below list the actions, resource types, condition keys and API operations of `mapcredits` from the Service Authorization Reference.

## Options / Props

### Actions

| Action | Description | Access level | Resource types (*required) | Condition keys |
|---|---|---|---|---|
| `mapcredits:ListAssociatedPrograms` | Grants permission to view the user's associated Migration Acceleration Program agreements | List | agreement\* | not listed |
| `mapcredits:ListQuarterCredits` | Grants permission to view Migration Acceleration Program agreements credits associated with the user's payer account | List | agreement\* | not listed |
| `mapcredits:ListQuarterSpend` | Grants permission to view Migration Acceleration Program agreements eligible spend associated with the user's payer account | List | agreement\* | not listed |

### Resource types

| Resource type | ARN | Condition keys |
|---|---|---|
| `agreement` | `arn:${Partition}:mapcredits:::${Agreement}/${AgreementId}` | not listed |

## Notes

- Source: https://docs.aws.amazon.com/service-authorization/latest/reference/list_mapcredits.html (Service Authorization Reference, retrieved 2026-12-01 as the Markdown twin https://docs.aws.amazon.com/service-authorization/latest/reference/full.md; CC BY-SA 4.0). All names, descriptions, access levels, ARN formats, condition-key types and the operation-to-action mapping are as written there. "not listed" means the documentation has no value.
- No policy example: none of the searched AWS documentation pages (2 page(s) of the service's own guide and 655 pages of the IAM User Guide, Markdown twins retrieved 2026-12-01) contains a JSON policy example whose `Action` or `NotAction` names `mapcredits:`.
- Not published: none. The Service Authorization Reference JSON (used only for a local cross-check, not published) lists nothing for this prefix that the documentation page lacks.

## Related

- [README](README.md)
