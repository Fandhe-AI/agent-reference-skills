---
source: https://docs.aws.amazon.com/service-authorization/latest/reference/list_uxc.html
---

# AWS User Experience Customization IAM actions, resources and condition keys (`uxc`)

## Signature / Usage

Use `uxc:<Action>` in the `Action` element of an IAM policy. The tables below list the actions, resource types, condition keys and API operations of `uxc` from the Service Authorization Reference.

Snippet taken from https://docs.aws.amazon.com/awsconsolehelpdocs/latest/gsg/security_iam_id-based-policy-examples.html (lines 30-42 of its Markdown twin https://docs.aws.amazon.com/awsconsolehelpdocs/latest/gsg/security_iam_id-based-policy-examples.md, retrieved 2026-12-01, verbatim: a policy example from the service's own documentation):

```json
{
    "Version": "2012-10-17",
    "Statement": [
        {
            "Effect": "Allow",
            "Action": [
                "uxc:GetAccountCustomizations",
                "uxc:ListServices"
            ],
            "Resource": "*"
        }
    ]
}
```

## Options / Props

### Actions

| Action | Description | Access level | Resource types (*required) | Condition keys |
|---|---|---|---|---|
| `uxc:DeleteAccountColor` | Grants permission to delete account color setting | Write | not listed | not listed |
| `uxc:GetAccountColor` | Grants permission to retrieve account color for given account | Read | not listed | not listed |
| `uxc:GetAccountCustomizations` | Grants permission to retrieve account customizations | Read | not listed | not listed |
| `uxc:ListServices` | Grants permission to list available services | Read | not listed | not listed |
| `uxc:PutAccountColor` | Grants permission to set account color | Write | not listed | not listed |
| `uxc:UpdateAccountCustomizations` | Grants permission to update account customizations | Write | not listed | not listed |

### API operations and the actions they authorize

| Operation | SDK client | IAM actions |
|---|---|---|
| `GetAccountCustomizations` | not listed | `uxc:GetAccountColor`, `uxc:GetAccountCustomizations` |
| `ListServices` | not listed | `uxc:ListServices` |
| `UpdateAccountCustomizations` | not listed | `uxc:DeleteAccountColor`, `uxc:PutAccountColor`, `uxc:UpdateAccountCustomizations` |

## Notes

- Source: https://docs.aws.amazon.com/service-authorization/latest/reference/list_uxc.html (Service Authorization Reference, retrieved 2026-12-01 as the Markdown twin https://docs.aws.amazon.com/service-authorization/latest/reference/full.md; CC BY-SA 4.0). All names, descriptions, access levels, ARN formats, condition-key types and the operation-to-action mapping are as written there. "not listed" means the documentation has no value.
- Source: https://docs.aws.amazon.com/awsconsolehelpdocs/latest/gsg/security_iam_id-based-policy-examples.html (retrieved 2026-12-01 as the Markdown twin https://docs.aws.amazon.com/awsconsolehelpdocs/latest/gsg/security_iam_id-based-policy-examples.md). The policy example in Signature / Usage is copied from this page of the service's own documentation (code in the AWS documentation: MIT-0).
- Not published: none. The Service Authorization Reference JSON (used only for a local cross-check, not published) lists nothing for this prefix that the documentation page lacks.

## Related

- [README](README.md)
