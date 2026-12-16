---
source: https://docs.aws.amazon.com/service-authorization/latest/reference/list_inspector2-telemetry.html
---

# Amazon Inspector2 Telemetry Channel IAM actions, resources and condition keys (`inspector2-telemetry`)

## Signature / Usage

Use `inspector2-telemetry:<Action>` in the `Action` element of an IAM policy. The tables below list the actions, resource types, condition keys and API operations of `inspector2-telemetry` from the Service Authorization Reference.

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

- Source: https://docs.aws.amazon.com/service-authorization/latest/reference/list_inspector2-telemetry.html (Service Authorization Reference, retrieved 2026-12-01 as the Markdown twin https://docs.aws.amazon.com/service-authorization/latest/reference/full.md; CC BY-SA 4.0). All names, descriptions, access levels, ARN formats, condition-key types and the operation-to-action mapping are as written there. "not listed" means the documentation has no value.
- No policy example: none of the searched AWS documentation pages (2 page(s) of the service's own guide and 655 pages of the IAM User Guide, Markdown twins retrieved 2026-12-01) contains a JSON policy example whose `Action` or `NotAction` names `inspector2-telemetry:`.
- Not published: none. The Service Authorization Reference JSON (used only for a local cross-check, not published) lists nothing for this prefix that the documentation page lacks.

## Related

- [README](README.md)
