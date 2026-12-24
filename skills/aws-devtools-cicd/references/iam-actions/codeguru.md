---
source: https://docs.aws.amazon.com/service-authorization/latest/reference/list_codeguru.html
---

# Amazon CodeGuru IAM actions, resources and condition keys (`codeguru`)

## Signature / Usage

Use `codeguru:<Action>` in the `Action` element of an IAM policy. The tables below list the actions, resource types, condition keys and API operations of `codeguru` from the Service Authorization Reference.

Snippet taken from https://docs.aws.amazon.com/codeguru/latest/profiler-ug/auth-and-access-control-iam-identity-based-access-control.html (lines 163-179 of its Markdown twin https://docs.aws.amazon.com/codeguru/latest/profiler-ug/auth-and-access-control-iam-identity-based-access-control.md, retrieved 2026-12-24, verbatim: a policy example from the service's own documentation):

```json
{
    "Version":"2012-10-17",
    "Statement": [
        {
            "Action": [
                "codeguru-profiler:Get*",
                "codeguru-profiler:Describe*",
                "codeguru-profiler:List*",
                "iam:ListRoles",
                "iam:ListUsers",
                "codeguru:Get*"
            ],
            "Effect": "Allow",
            "Resource": "*"
        }
    ]
}
```

## Options / Props

### Actions

| Action | Description | Access level | Resource types (*required) | Condition keys |
|---|---|---|---|---|
| `codeguru:GetCodeGuruFreeTrialSummary` | Grants permission to get free trial summary for the CodeGuru service which includes expiration date | Read | not listed | not listed |

## Notes

- Source: https://docs.aws.amazon.com/service-authorization/latest/reference/list_codeguru.html (Service Authorization Reference, retrieved 2026-12-23 as the Markdown twin https://docs.aws.amazon.com/service-authorization/latest/reference/full.md; CC BY-SA 4.0). All names, descriptions, access levels, ARN formats, condition-key types and the operation-to-action mapping are as written there. "not listed" means the documentation has no value.
- Source: https://docs.aws.amazon.com/codeguru/latest/profiler-ug/auth-and-access-control-iam-identity-based-access-control.html (retrieved 2026-12-24 as the Markdown twin https://docs.aws.amazon.com/codeguru/latest/profiler-ug/auth-and-access-control-iam-identity-based-access-control.md). The policy example in Signature / Usage is copied from this page of the service's own documentation (code in the AWS documentation: MIT-0).
- Not published: none. The Service Authorization Reference JSON (used only for a local cross-check, not published) lists nothing for this prefix that the documentation page lacks.

## Related

- [README](README.md)
