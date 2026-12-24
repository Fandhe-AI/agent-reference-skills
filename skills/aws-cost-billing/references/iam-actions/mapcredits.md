---
source: https://docs.aws.amazon.com/service-authorization/latest/reference/list_mapcredits.html
---

# AWS Migration Acceleration Program Credits IAM actions, resources and condition keys (`mapcredits`)

## Signature / Usage

Use `mapcredits:<Action>` in the `Action` element of an IAM policy. The tables below list the actions, resource types, condition keys and API operations of `mapcredits` from the Service Authorization Reference.

Snippet taken from https://docs.aws.amazon.com/awsaccountbilling/latest/aboutv2/billing-example-policies.html (lines 1077-1088 of its Markdown twin https://docs.aws.amazon.com/awsaccountbilling/latest/aboutv2/billing-example-policies.md, retrieved 2026-12-01, verbatim: a policy example from the service's own documentation):

```json
{
    "Version":"2012-10-17",
    "Statement": [{
        "Effect": "Allow",
        "Action": [
            "mapcredits:ListQuarterSpend",
            "mapcredits:ListQuarterCredits",
            "mapcredits:ListAssociatedPrograms"
        ],
        "Resource": "*"
    }]
}
```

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

- Source: https://docs.aws.amazon.com/service-authorization/latest/reference/list_mapcredits.html (Service Authorization Reference, retrieved 2026-12-23 as the Markdown twin https://docs.aws.amazon.com/service-authorization/latest/reference/full.md; CC BY-SA 4.0). All names, descriptions, access levels, ARN formats, condition-key types and the operation-to-action mapping are as written there. "not listed" means the documentation has no value.
- Source: https://docs.aws.amazon.com/awsaccountbilling/latest/aboutv2/billing-example-policies.html (retrieved 2026-12-01 as the Markdown twin https://docs.aws.amazon.com/awsaccountbilling/latest/aboutv2/billing-example-policies.md). The policy example in Signature / Usage is copied from this page of the service's own documentation (code in the AWS documentation: MIT-0).
- Not published: none. The Service Authorization Reference JSON (used only for a local cross-check, not published) lists nothing for this prefix that the documentation page lacks.

## Related

- [README](README.md)
