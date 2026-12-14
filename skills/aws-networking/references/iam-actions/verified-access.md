---
source: https://docs.aws.amazon.com/service-authorization/latest/reference/list_verified-access.html
---

# AWS Verified Access IAM actions, resources and condition keys (`verified-access`)

## Signature / Usage

Use `verified-access:<Action>` in the `Action` element of an IAM policy. The tables below list the actions, resource types, condition keys and API operations of `verified-access` from the Service Authorization Reference.

Snippet taken from https://docs.aws.amazon.com/verified-access/latest/ug/security_iam_id-based-policy-examples.html (lines 52-66 of its Markdown twin https://docs.aws.amazon.com/verified-access/latest/ug/security_iam_id-based-policy-examples.md, retrieved 2026-12-01, verbatim: a policy example from the service's own documentation):

```json
{
      "Version":"2012-10-17",
      "Statement": [
        {
            "Effect": "Allow",
            "Action": "ec2:CreateVerifiedAccessInstance",
            "Resource": "arn:aws:ec2:us-east-1:123456789012:verified-access-instance/*"
        },
        {
            "Effect": "Allow",
            "Action": "verified-access:AllowVerifiedAccess",
            "Resource": "*"
        }
    ]
}
```

## Options / Props

### Actions

| Action | Description | Access level | Resource types (*required) | Condition keys |
|---|---|---|---|---|
| `verified-access:AllowVerifiedAccess` | Grants permission to create Verified Access Instance | Write | not listed | not listed |

## Notes

- Source: https://docs.aws.amazon.com/service-authorization/latest/reference/list_verified-access.html (Service Authorization Reference, retrieved 2026-12-01 as the Markdown twin https://docs.aws.amazon.com/service-authorization/latest/reference/full.md; CC BY-SA 4.0). All names, descriptions, access levels, ARN formats, condition-key types and the operation-to-action mapping are as written there. "not listed" means the documentation has no value.
- Source: https://docs.aws.amazon.com/verified-access/latest/ug/security_iam_id-based-policy-examples.html (retrieved 2026-12-01 as the Markdown twin https://docs.aws.amazon.com/verified-access/latest/ug/security_iam_id-based-policy-examples.md). The policy example in Signature / Usage is copied from this page of the service's own documentation (code in the AWS documentation: MIT-0).
- Not published: none. The Service Authorization Reference JSON (used only for a local cross-check, not published) lists nothing for this prefix that the documentation page lacks.

## Related

- [README](README.md)
