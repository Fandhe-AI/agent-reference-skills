---
source: https://docs.aws.amazon.com/service-authorization/latest/reference/list_agent-discovery.html
---

# AWS Agent Registry Public Search and Discovery IAM actions, resources and condition keys (`agent-discovery`)

## Signature / Usage

Use `agent-discovery:<Action>` in the `Action` element of an IAM policy. The tables below list the actions, resource types, condition keys and API operations of `agent-discovery` from the Service Authorization Reference.

## Options / Props

### Actions

| Action | Description | Access level | Resource types (*required) | Condition keys |
|---|---|---|---|---|
| `agent-discovery:SearchPublicRecords` | Grants permission to search public agent registry records | Read | not listed | not listed |

### API operations and the actions they authorize

| Operation | SDK client | IAM actions |
|---|---|---|
| `SearchPublicRecords` | not listed | `agent-discovery:SearchPublicRecords` |

## Notes

- Source: https://docs.aws.amazon.com/service-authorization/latest/reference/list_agent-discovery.html (Service Authorization Reference, retrieved 2026-12-23 as the Markdown twin https://docs.aws.amazon.com/service-authorization/latest/reference/full.md; CC BY-SA 4.0). All names, descriptions, access levels, ARN formats, condition-key types and the operation-to-action mapping are as written there. "not listed" means the documentation has no value.
- No policy example: no page of the Amazon Bedrock AgentCore Developer Guide and the Agent Registry Public Search API Reference (all pages searched, retrieved 2026-12-24), and none of the 655 searched pages of the IAM User Guide (retrieved 2026-12-01), contains a JSON policy example whose `Action` or `NotAction` names `agent-discovery:`.
- Not published: none. The Service Authorization Reference JSON (used only for a local cross-check, not published) lists nothing for this prefix that the documentation page lacks.

## Related

- [README](README.md)
