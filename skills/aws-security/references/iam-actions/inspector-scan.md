---
source: https://docs.aws.amazon.com/service-authorization/latest/reference/list_inspector-scan.html
---

# Amazon InspectorScan IAM actions, resources and condition keys (`inspector-scan`)

## Signature / Usage

Use `inspector-scan:<Action>` in the `Action` element of an IAM policy. The tables below list the actions, resource types, condition keys and API operations of `inspector-scan` from the Service Authorization Reference.

## Options / Props

### Actions

| Action | Description | Access level | Resource types (*required) | Condition keys |
|---|---|---|---|---|
| `inspector-scan:ScanSbom` | Grants permission to scan the customer provided SBOM and return vulnerabilities detected within | Read | not listed | not listed |

### API operations and the actions they authorize

| Operation | SDK client | IAM actions |
|---|---|---|
| `ScanSbom` | not listed | `inspector-scan:ScanSbom` |

## Notes

- Source: https://docs.aws.amazon.com/service-authorization/latest/reference/list_inspector-scan.html (Service Authorization Reference, retrieved 2026-12-23 as the Markdown twin https://docs.aws.amazon.com/service-authorization/latest/reference/full.md; CC BY-SA 4.0). All names, descriptions, access levels, ARN formats, condition-key types and the operation-to-action mapping are as written there. "not listed" means the documentation has no value.
- No policy example: none of the searched AWS documentation pages (2 page(s) of the service's own guide and 655 pages of the IAM User Guide, Markdown twins retrieved 2026-12-01) contains a JSON policy example whose `Action` or `NotAction` names `inspector-scan:`.
- Not published: none. The Service Authorization Reference JSON (used only for a local cross-check, not published) lists nothing for this prefix that the documentation page lacks.

## Related

- [README](README.md)
