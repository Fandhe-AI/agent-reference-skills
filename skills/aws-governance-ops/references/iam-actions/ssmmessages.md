---
source: https://docs.aws.amazon.com/service-authorization/latest/reference/list_ssmmessages.html
---

# Amazon Message Gateway Service IAM actions, resources and condition keys (`ssmmessages`)

## Signature / Usage

Use `ssmmessages:<Action>` in the `Action` element of an IAM policy. The tables below list the actions, resource types, condition keys and API operations of `ssmmessages` from the Service Authorization Reference.

Snippet taken from https://docs.aws.amazon.com/systems-manager/latest/userguide/session-manager-working-with-sessions-start.html (lines 225-239 of its Markdown twin https://docs.aws.amazon.com/systems-manager/latest/userguide/session-manager-working-with-sessions-start.md, retrieved 2026-12-24, verbatim: a policy example from the service's own documentation):

```json
{
   "Version":"2012-10-17",
   "Statement": [
       {
       "Effect": "Allow",
       "Action": [
            "ssmmessages:CreateControlChannel",
            "ssmmessages:CreateDataChannel",
            "ssmmessages:OpenControlChannel",
            "ssmmessages:OpenDataChannel"
       ],
      "Resource": "*"
      }
   ]
}
```

## Options / Props

### Actions

| Action | Description | Access level | Resource types (*required) | Condition keys |
|---|---|---|---|---|
| `ssmmessages:CreateControlChannel` | Grants permission to register a control channel for an instance to send control messages to Systems Manager service | Write | not listed | `ec2:SourceInstanceARN`, `ssm:SourceInstanceARN` |
| `ssmmessages:CreateDataChannel` | Grants permission to register a data channel for an instance to send data messages to Systems Manager service | Write | not listed | not listed |
| `ssmmessages:OpenControlChannel` | Grants permission to open a websocket connection for a registered control channel stream from an instance to Systems Manager service | Write | not listed | not listed |
| `ssmmessages:OpenDataChannel` | Grants permission to open a websocket connection for a registered data channel stream from an instance to Systems Manager service | Write | session\* | `ssm:resourceTag/aws:ssmmessages:session-id`, `ssm:resourceTag/aws:ssmmessages:target-id` |

### Resource types

| Resource type | ARN | Condition keys |
|---|---|---|
| `session` | `arn:${Partition}:ssm:${Region}:${Account}:session/${SessionId}` | `ssm:resourceTag/aws:ssmmessages:session-id`, `ssm:resourceTag/aws:ssmmessages:target-id` |

### Condition keys

| Condition key | Description | Type |
|---|---|---|
| `ec2:SourceInstanceARN` | Filters access by the ARN of the instance from which the request originated | ARN |
| `ssm:SourceInstanceARN` | Filters access by verifying the Amazon Resource Name (ARN) of the AWS Systems Manager's managed instance from which the request is made. This key is not present when the request comes from the managed instance authenticated with an IAM role associated with EC2 instance profile | ARN |
| `ssm:resourceTag/aws:ssmmessages:session-id` | Filters access by the user ID of the principal that started the session, as recorded in the AWS-supplied aws:ssmmessages:session-id tag | String |
| `ssm:resourceTag/aws:ssmmessages:target-id` | Filters access by the ID of the managed node that the session connects to, as recorded in the AWS-supplied aws:ssmmessages:target-id tag | String |

## Notes

- Source: https://docs.aws.amazon.com/service-authorization/latest/reference/list_ssmmessages.html (Service Authorization Reference, retrieved 2026-12-23 as the Markdown twin https://docs.aws.amazon.com/service-authorization/latest/reference/full.md; CC BY-SA 4.0). All names, descriptions, access levels, ARN formats, condition-key types and the operation-to-action mapping are as written there. "not listed" means the documentation has no value.
- Source: https://docs.aws.amazon.com/systems-manager/latest/userguide/session-manager-working-with-sessions-start.html (retrieved 2026-12-24 as the Markdown twin https://docs.aws.amazon.com/systems-manager/latest/userguide/session-manager-working-with-sessions-start.md). The policy example in Signature / Usage is copied from this page of the service's own documentation (code in the AWS documentation: MIT-0).
- Not published: none. The Service Authorization Reference JSON (used only for a local cross-check, not published) lists nothing for this prefix that the documentation page lacks.

## Related

- [README](README.md)
