---
source: https://docs.aws.amazon.com/service-authorization/latest/reference/list_eks-mcp.html
---

# Amazon EKS MCP Server IAM actions, resources and condition keys (`eks-mcp`)

## Signature / Usage

Use `eks-mcp:<Action>` in the `Action` element of an IAM policy. The tables below list the actions, resource types, condition keys and API operations of `eks-mcp` from the Service Authorization Reference.

## Options / Props

### Actions

| Action | Description | Access level | Resource types (*required) | Condition keys |
|---|---|---|---|---|
| `eks-mcp:CallPrivilegedTool` | Grants permission to call privileged tools in MCP service | Write | not listed | not listed |
| `eks-mcp:CallReadOnlyTool` | Grants permission to call read-only tools in MCP service | Read | not listed | not listed |
| `eks-mcp:InvokeMcp` | Grants permission to use MCP service | Read | not listed | not listed |

## Notes

- Source: https://docs.aws.amazon.com/service-authorization/latest/reference/list_eks-mcp.html (Service Authorization Reference, retrieved 2026-12-01 as the Markdown twin https://docs.aws.amazon.com/service-authorization/latest/reference/full.md; CC BY-SA 4.0). All names, descriptions, access levels, ARN formats, condition-key types and the operation-to-action mapping are as written there. "not listed" means the documentation has no value.
- No policy example: none of the searched AWS documentation pages (1 page(s) of the service's own guide and 655 pages of the IAM User Guide, Markdown twins retrieved 2026-12-01) contains a JSON policy example whose `Action` or `NotAction` names `eks-mcp:`.
- Not published: none. The Service Authorization Reference JSON (used only for a local cross-check, not published) lists nothing for this prefix that the documentation page lacks.

## Related

- [README](README.md)
