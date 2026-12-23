---
source: https://docs.aws.amazon.com/service-authorization/latest/reference/list_networkmanager-chat.html
---

# AWS Network Manager Chat IAM actions, resources and condition keys (`networkmanager-chat`)

## Signature / Usage

Use `networkmanager-chat:<Action>` in the `Action` element of an IAM policy. The tables below list the actions, resource types, condition keys and API operations of `networkmanager-chat` from the Service Authorization Reference.

## Options / Props

### Actions

| Action | Description | Access level | Resource types (*required) | Condition keys |
|---|---|---|---|---|
| `networkmanager-chat:CancelMessageResponse` | Grants permission to cancel a response to a message | Write | not listed | not listed |
| `networkmanager-chat:CreateConversation` | Grants permission to create a conversation | Write | not listed | not listed |
| `networkmanager-chat:DeleteConversation` | Grants permission to delete a conversation | Write | not listed | not listed |
| `networkmanager-chat:ListConversationMessages` | Grants permission to list conversation messages | List | not listed | not listed |
| `networkmanager-chat:ListConversations` | Grants permission to list conversations | List | not listed | not listed |
| `networkmanager-chat:NotifyConversationIsActive` | Grants permission to notify whether there is activity in a conversation | Write | not listed | not listed |
| `networkmanager-chat:SendConversationMessage` | Grants permission to send a conversation message | Write | not listed | not listed |

## Notes

- Source: https://docs.aws.amazon.com/service-authorization/latest/reference/list_networkmanager-chat.html (Service Authorization Reference, retrieved 2026-12-23 as the Markdown twin https://docs.aws.amazon.com/service-authorization/latest/reference/full.md; CC BY-SA 4.0). All names, descriptions, access levels, ARN formats, condition-key types and the operation-to-action mapping are as written there. "not listed" means the documentation has no value.
- No policy example: no page of the Amazon VPC Reachability Analyzer guide, the AWS Global Networks for Transit Gateways User Guide, the AWS Cloud WAN User Guide, the Infrastructure Performance User Guide, the Amazon VPC SSE connect User Guide, the AWS Ops Agent for networking User Guide, the Amazon Q Developer User Guide and the AWS Network Manager API Reference (all pages searched, retrieved 2026-12-24), and none of the 655 searched pages of the IAM User Guide (retrieved 2026-12-01), contains a JSON policy example whose `Action` or `NotAction` names `networkmanager-chat:`.
- Not published: none. The Service Authorization Reference JSON (used only for a local cross-check, not published) lists nothing for this prefix that the documentation page lacks.

## Related

- [README](README.md)
