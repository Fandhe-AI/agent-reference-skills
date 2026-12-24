---
source: https://docs.aws.amazon.com/service-authorization/latest/reference/list_inspector2-telemetry.html
---

# Amazon Inspector2 Telemetry Channel IAM actions, resources and condition keys (`inspector2-telemetry`)

## Signature / Usage

Use `inspector2-telemetry:<Action>` in the `Action` element of an IAM policy. The tables below list the actions, resource types, condition keys and API operations of `inspector2-telemetry` from the Service Authorization Reference.

Snippet taken from https://docs.aws.amazon.com/inspector/latest/user/inspector-azure-setup-inspector.html (lines 81-90 of its Markdown twin https://docs.aws.amazon.com/inspector/latest/user/inspector-azure-setup-inspector.md, retrieved 2026-12-24, verbatim: a policy example from the service's own documentation):

```json
{
    "Version": "2012-10-17",
    "Statement": [
        {
            "Effect": "Allow",
            "Action": "inspector2-telemetry:*",
            "Resource": "*"
        }
    ]
}
```

## Options / Props

### Actions

| Action | Description | Access level | Resource types (*required) | Condition keys |
|---|---|---|---|---|
| `inspector2-telemetry:NotifyHeartbeat` | Grants permission to notify heartbeat for an active telemetry session | Write | not listed | not listed |
| `inspector2-telemetry:SendTelemetry` | Grants permission to send telemetry for an active telemetry session | Write | not listed | not listed |
| `inspector2-telemetry:SendTelemetryEvent` | Grants permission to send telemetry event for a telemetry session | Write | not listed | not listed |
| `inspector2-telemetry:StartSession` | Grants permission to start a telemetry session | Write | not listed | not listed |
| `inspector2-telemetry:StopSession` | Grants permission to stop a telemetry session | Write | not listed | not listed |

## Notes

- Source: https://docs.aws.amazon.com/service-authorization/latest/reference/list_inspector2-telemetry.html (Service Authorization Reference, retrieved 2026-12-23 as the Markdown twin https://docs.aws.amazon.com/service-authorization/latest/reference/full.md; CC BY-SA 4.0). All names, descriptions, access levels, ARN formats, condition-key types and the operation-to-action mapping are as written there. "not listed" means the documentation has no value.
- Source: https://docs.aws.amazon.com/inspector/latest/user/inspector-azure-setup-inspector.html (retrieved 2026-12-24 as the Markdown twin https://docs.aws.amazon.com/inspector/latest/user/inspector-azure-setup-inspector.md). The policy example in Signature / Usage is copied from this page of the service's own documentation (code in the AWS documentation: MIT-0).
- Caution about the policy example above (https://docs.aws.amazon.com/inspector/latest/user/inspector-azure-setup-inspector.html): it allows `inspector2-telemetry:*` on `*`, that is, every action of the service on every resource. List only the actions you need and, for actions that support resource types (see the actions table), narrow `Resource`.
- Not published: none. The Service Authorization Reference JSON (used only for a local cross-check, not published) lists nothing for this prefix that the documentation page lacks.

## Related

- [README](README.md)
