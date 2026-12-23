---
source: https://docs.aws.amazon.com/service-authorization/latest/reference/list_workload-telemetry.html
---

# AWS Workload Telemetry Service IAM actions, resources and condition keys (`workload-telemetry`)

## Signature / Usage

Use `workload-telemetry:<Action>` in the `Action` element of an IAM policy. The tables below list the actions, resource types, condition keys and API operations of `workload-telemetry` from the Service Authorization Reference.

Snippet taken from https://docs.aws.amazon.com/acm/latest/userguide/acm-cert-automation-telemetry.html (lines 292-296 of its Markdown twin https://docs.aws.amazon.com/acm/latest/userguide/acm-cert-automation-telemetry.md, retrieved 2026-12-24, verbatim: a single policy statement, not a complete policy, from the service's own documentation):

```json
{
    "Effect": "Allow",
    "Action": "workload-telemetry:PutCertificateTelemetry",
    "Resource": "*"
}
```

## Options / Props

### Actions

| Action | Description | Access level | Resource types (*required) | Condition keys |
|---|---|---|---|---|
| `workload-telemetry:PutCertificateTelemetry` | Grants permission to put certificate discovery and automation telemetry from the AWS Workload Credentials Provider agent | Write | not listed | not listed |

## Notes

- Source: https://docs.aws.amazon.com/service-authorization/latest/reference/list_workload-telemetry.html (Service Authorization Reference, retrieved 2026-12-23 as the Markdown twin https://docs.aws.amazon.com/service-authorization/latest/reference/full.md; CC BY-SA 4.0). All names, descriptions, access levels, ARN formats, condition-key types and the operation-to-action mapping are as written there. "not listed" means the documentation has no value.
- Source: https://docs.aws.amazon.com/acm/latest/userguide/acm-cert-automation-telemetry.html (retrieved 2026-12-24 as the Markdown twin https://docs.aws.amazon.com/acm/latest/userguide/acm-cert-automation-telemetry.md). The policy example in Signature / Usage (a single policy statement, not a complete policy) is copied from this page of the service's own documentation (code in the AWS documentation: MIT-0).
- No complete policy example: the example above (https://docs.aws.amazon.com/acm/latest/userguide/acm-cert-automation-telemetry.html) is a single statement. No page of the AWS Certificate Manager User Guide and the AWS Certificate Manager API Reference (all pages searched, retrieved 2026-12-24) contains a complete JSON policy example whose `Action` or `NotAction` names `workload-telemetry:`.
- Not published: none. The Service Authorization Reference JSON (used only for a local cross-check, not published) lists nothing for this prefix that the documentation page lacks.

## Related

- [README](README.md)
