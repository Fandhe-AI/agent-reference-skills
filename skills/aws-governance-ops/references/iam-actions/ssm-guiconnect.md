---
source: https://docs.aws.amazon.com/service-authorization/latest/reference/list_ssm-guiconnect.html
---

# AWS Systems Manager GUI Connect IAM actions, resources and condition keys (`ssm-guiconnect`)

## Signature / Usage

Use `ssm-guiconnect:<Action>` in the `Action` element of an IAM policy. The tables below list the actions, resource types, condition keys and API operations of `ssm-guiconnect` from the Service Authorization Reference.

## Options / Props

### Actions

| Action | Description | Access level | Resource types (*required) | Condition keys |
|---|---|---|---|---|
| `ssm-guiconnect:DeleteConnectionRecordingPreferences` | Grants permission to remove GUI Connect connection recording preferences | Write | not listed | not listed |
| `ssm-guiconnect:GetConnectionRecordingPreferences` | Grants permission to get GUI Connect connection recording preferences | Read | not listed | not listed |
| `ssm-guiconnect:UpdateConnectionRecordingPreferences` | Grants permission to update GUI Connect connection recording preferences | Write | not listed | not listed |
| `ssm-guiconnect:CancelConnection` | Grants permission to terminate a GUI Connect connection | Write | not listed | not listed |
| `ssm-guiconnect:GetConnection` | Grants permission to get the metadata for a GUI Connect connection | Read | not listed | not listed |
| `ssm-guiconnect:ListConnections` | Grants permission to list the metadata for GUI Connect connections | List | not listed | not listed |
| `ssm-guiconnect:StartConnection` | Grants permission to start a GUI Connect connection | Write | not listed | not listed |

### API operations and the actions they authorize

| Operation | SDK client | IAM actions |
|---|---|---|
| `DeleteConnectionRecordingPreferences` | not listed | `ssm-guiconnect:DeleteConnectionRecordingPreferences` |
| `GetConnectionRecordingPreferences` | not listed | `ssm-guiconnect:GetConnectionRecordingPreferences` |
| `UpdateConnectionRecordingPreferences` | not listed | `ssm-guiconnect:UpdateConnectionRecordingPreferences` |

## Notes

- Source: https://docs.aws.amazon.com/service-authorization/latest/reference/list_ssm-guiconnect.html (Service Authorization Reference, retrieved 2026-12-01 as the Markdown twin https://docs.aws.amazon.com/service-authorization/latest/reference/full.md; CC BY-SA 4.0). All names, descriptions, access levels, ARN formats, condition-key types and the operation-to-action mapping are as written there. "not listed" means the documentation has no value.
- No policy example: none of the searched AWS documentation pages (2 page(s) of the service's own guide and 655 pages of the IAM User Guide, Markdown twins retrieved 2026-12-01) contains a JSON policy example whose `Action` or `NotAction` names `ssm-guiconnect:`.
- Not published: none. The Service Authorization Reference JSON (used only for a local cross-check, not published) lists nothing for this prefix that the documentation page lacks.

## Related

- [README](README.md)
