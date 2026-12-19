---
source: https://docs.aws.amazon.com/service-authorization/latest/reference/list_abuse-signal.html
---

# AWS Abuse Signal API IAM actions, resources and condition keys (`abuse`)

## Signature / Usage

Use `abuse:<Action>` in the `Action` element of an IAM policy. The tables below list the actions, resource types, condition keys and API operations of `abuse` from the Service Authorization Reference.

Snippet taken from https://docs.aws.amazon.com/abuse-signal/latest/userguide/security-iam-id-based-policy-examples.html (lines 31-41 of its Markdown twin https://docs.aws.amazon.com/abuse-signal/latest/userguide/security-iam-id-based-policy-examples.md, retrieved 2026-12-01, verbatim: a policy example from the service's own documentation):

```json
{
  "Version": "2012-10-17",
  "Statement": [
    {
      "Sid": "SubmitAbuseReports",
      "Effect": "Allow",
      "Action": "abuse:CreateAbuseReport",
      "Resource": "*"
    }
  ]
}
```

## Options / Props

### Actions

| Action | Description | Access level | Resource types (*required) | Condition keys |
|---|---|---|---|---|
| `abuse:CreateAbuseReport` | Grants permission to submit a new abuse report | Write | not listed | not listed |
| `abuse:GetAbuseReportStatus` | Grants permission to retrieve the status of an abuse report | Read | not listed | not listed |
| `abuse:ListAbuseReportStatuses` | Grants permission to list abuse report statuses | Read | not listed | not listed |

### API operations and the actions they authorize

| Operation | SDK client | IAM actions |
|---|---|---|
| `CreateAbuseReport` | not listed | `abuse:CreateAbuseReport` |
| `GetAbuseReportStatus` | not listed | `abuse:GetAbuseReportStatus` |
| `ListAbuseReportStatuses` | not listed | `abuse:ListAbuseReportStatuses` |

## Notes

- Source: https://docs.aws.amazon.com/service-authorization/latest/reference/list_abuse-signal.html (Service Authorization Reference, retrieved 2026-12-01 as the Markdown twin https://docs.aws.amazon.com/service-authorization/latest/reference/full.md; CC BY-SA 4.0). All names, descriptions, access levels, ARN formats, condition-key types and the operation-to-action mapping are as written there. "not listed" means the documentation has no value.
- Source: https://docs.aws.amazon.com/abuse-signal/latest/userguide/security-iam-id-based-policy-examples.html (retrieved 2026-12-01 as the Markdown twin https://docs.aws.amazon.com/abuse-signal/latest/userguide/security-iam-id-based-policy-examples.md). The policy example in Signature / Usage is copied from this page of the service's own documentation (code in the AWS documentation: MIT-0).
- Not published: none. The Service Authorization Reference JSON (used only for a local cross-check, not published) lists nothing for this prefix that the documentation page lacks.

## Related

- [README](README.md)
