---
source: https://docs.aws.amazon.com/service-authorization/latest/reference/list_ec2messages.html
---

# Amazon Message Delivery Service IAM actions, resources and condition keys (`ec2messages`)

## Signature / Usage

Use `ec2messages:<Action>` in the `Action` element of an IAM policy. The tables below list the actions, resource types, condition keys and API operations of `ec2messages` from the Service Authorization Reference.

## Options / Props

### Actions

| Action | Description | Access level | Resource types (*required) | Condition keys |
|---|---|---|---|---|
| `ec2messages:AcknowledgeMessage` | Grants permission to acknowledge a message, ensuring it will not be delivered again | Write | not listed | not listed |
| `ec2messages:DeleteMessage` | Grants permission to delete a message | Write | not listed | not listed |
| `ec2messages:FailMessage` | Grants permission to fail a message, signifying the message could not be processed successfully, ensuring it cannot be replied to or delivered again | Write | not listed | not listed |
| `ec2messages:GetEndpoint` | Grants permission to route traffic to the correct endpoint based on the given destination for the messages | Read | not listed | not listed |
| `ec2messages:GetMessages` | Grants permission to deliver messages to clients/instances using long polling | Read | not listed | `ec2:SourceInstanceARN`, `ssm:SourceInstanceARN` |
| `ec2messages:SendReply` | Grants permission to send replies from clients/instances to upstream service | Write | not listed | `ec2:SourceInstanceARN`, `ssm:SourceInstanceARN` |

### Condition keys

| Condition key | Description | Type |
|---|---|---|
| `ec2:SourceInstanceARN` | Filters access by the ARN of the instance from which the request originated | ARN |
| `ssm:SourceInstanceARN` | Filters access by verifying the Amazon Resource Name (ARN) of the AWS Systems Manager's managed instance from which the request is made. This key is not present when the request comes from the managed instance authenticated with an IAM role associated with EC2 instance profile | ARN |

## Notes

- Source: https://docs.aws.amazon.com/service-authorization/latest/reference/list_ec2messages.html (Service Authorization Reference, retrieved 2026-12-23 as the Markdown twin https://docs.aws.amazon.com/service-authorization/latest/reference/full.md; CC BY-SA 4.0). All names, descriptions, access levels, ARN formats, condition-key types and the operation-to-action mapping are as written there. "not listed" means the documentation has no value.
- No policy example: no page of the AWS Systems Manager User Guide, the AWS Systems Manager GUI Connect API Reference, the Quick Setup API Reference and the AWS Systems Manager API Reference (all pages searched, retrieved 2026-12-24), and none of the 655 searched pages of the IAM User Guide (retrieved 2026-12-01), contains a JSON policy example whose `Action` or `NotAction` names `ec2messages:`. The Amazon EKS Best Practices Guide, the guide of another service, has an example that names `ec2messages:`: https://docs.aws.amazon.com/eks/latest/best-practices/protecting-the-infrastructure.html (not copied here).
- Not published: none. The Service Authorization Reference JSON (used only for a local cross-check, not published) lists nothing for this prefix that the documentation page lacks.

## Related

- [README](README.md)
