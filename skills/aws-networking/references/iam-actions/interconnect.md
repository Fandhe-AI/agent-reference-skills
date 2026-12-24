---
source: https://docs.aws.amazon.com/service-authorization/latest/reference/list_interconnect.html
---

# AWS Interconnect IAM actions, resources and condition keys (`interconnect`)

## Signature / Usage

Use `interconnect:<Action>` in the `Action` element of an IAM policy. The tables below list the actions, resource types, condition keys and API operations of `interconnect` from the Service Authorization Reference.

Snippet taken from https://docs.aws.amazon.com/interconnect/latest/userguide/security-iam-id-based-policy-examples.html (lines 84-103 of its Markdown twin https://docs.aws.amazon.com/interconnect/latest/userguide/security-iam-id-based-policy-examples.md, retrieved 2026-12-01, verbatim: a policy example from the service's own documentation):

```json
{
    "Version": "2012-10-17",
    "Statement": [
        {
            "Sid": "ListConnectionsInConsole",
            "Effect": "Allow",
            "Action": "interconnect:ListConnections",
            "Resource": "*"
        },
        {
            "Sid": "ViewConnectionIfOwner",
            "Effect": "Allow",
            "Action": "interconnect:GetConnection",
            "Resource": "arn:aws:interconnect:*:*:connection/*",
            "Condition": {
                "StringEquals": {"aws:ResourceTag/Owner": "${aws:username}"}
            }
        }
    ]
}
```

## Options / Props

### Actions

| Action | Description | Access level | Resource types (*required) | Condition keys |
|---|---|---|---|---|
| `interconnect:AcceptConnectionProposal` | Grants permission to accept a connection proposal generated elsewhere | Write | not listed | `aws:RequestTag/${TagKey}`, `aws:TagKeys` |
| `interconnect:CreateConnection` | Grants permission to create a connection | Write | connection\* | `aws:RequestTag/${TagKey}`, `aws:ResourceTag/${TagKey}`, `aws:TagKeys`, `interconnect:RemoteAccount` |
| `interconnect:DeleteConnection` | Grants permission to delete an existing connection | Write | connection\* | `aws:ResourceTag/${TagKey}` |
| `interconnect:DescribeConnectionProposal` | Grants permission to describe a connection proposal | Read | not listed | not listed |
| `interconnect:GetConnection` | Grants permission to describe a connection | Read | connection\* | `aws:ResourceTag/${TagKey}` |
| `interconnect:GetEnvironment` | Grants permission to describe an environment | Read | environment\* | not listed |
| `interconnect:ListAttachPoints` | Grants permission to list available attach points | Read | not listed | not listed |
| `interconnect:ListConnections` | Grants permission to list connections | List | not listed | not listed |
| `interconnect:ListEnvironments` | Grants permission to list available environments | List | not listed | not listed |
| `interconnect:ListTagsForResource` | Grants permission to list tags on a resource | Read | not listed | not listed |
| `interconnect:TagResource` | Grants permission to apply tags to a resource | Tagging, Write | connection\* | `aws:RequestTag/${TagKey}`, `aws:ResourceTag/${TagKey}`, `aws:TagKeys` |
| `interconnect:UntagResource` | Grants permission to remove tags from a resource | Tagging, Write | connection\* | `aws:ResourceTag/${TagKey}`, `aws:TagKeys` |
| `interconnect:UpdateConnection` | Grants permission to update an existing connection | Write | connection\* | `aws:ResourceTag/${TagKey}` |

### Resource types

| Resource type | ARN | Condition keys |
|---|---|---|
| `connection` | `arn:${Partition}:interconnect:${Region}:${Account}:connection/${Id}` | `aws:ResourceTag/${TagKey}` |
| `environment` | `arn:${Partition}:interconnect:${Region}:${Account}:environment/${Id}` | not listed |

### Condition keys

| Condition key | Description | Type |
|---|---|---|
| `aws:RequestTag/${TagKey}` | Filters access by a tag key and value pair that is allowed in the request | String |
| `aws:ResourceTag/${TagKey}` | Filters access by a tag key and value pair of a resource | String |
| `aws:TagKeys` | Filters access by a list of tag keys that are allowed in the request | ArrayOfString |
| `interconnect:RemoteAccount` | Filters access by the remote partner account identifier supplied when creating a connection | String |

### API operations and the actions they authorize

| Operation | SDK client | IAM actions |
|---|---|---|
| `AcceptConnectionProposal` | not listed | `interconnect:AcceptConnectionProposal`, `interconnect:TagResource` |
| `CreateConnection` | not listed | `interconnect:CreateConnection`, `interconnect:TagResource` |
| `DeleteConnection` | not listed | `interconnect:DeleteConnection` |
| `DescribeConnectionProposal` | not listed | `interconnect:DescribeConnectionProposal` |
| `GetConnection` | not listed | `interconnect:GetConnection` |
| `GetEnvironment` | not listed | `interconnect:GetEnvironment` |
| `ListAttachPoints` | not listed | `interconnect:ListAttachPoints` |
| `ListConnections` | not listed | `interconnect:ListConnections` |
| `ListEnvironments` | not listed | `interconnect:ListEnvironments` |
| `ListTagsForResource` | not listed | `interconnect:ListTagsForResource` |
| `TagResource` | not listed | `interconnect:TagResource` |
| `UntagResource` | not listed | `interconnect:UntagResource` |
| `UpdateConnection` | not listed | `interconnect:UpdateConnection` |

## Notes

- Source: https://docs.aws.amazon.com/service-authorization/latest/reference/list_interconnect.html (Service Authorization Reference, retrieved 2026-12-23 as the Markdown twin https://docs.aws.amazon.com/service-authorization/latest/reference/full.md; CC BY-SA 4.0). All names, descriptions, access levels, ARN formats, condition-key types and the operation-to-action mapping are as written there. "not listed" means the documentation has no value.
- Source: https://docs.aws.amazon.com/interconnect/latest/userguide/security-iam-id-based-policy-examples.html (retrieved 2026-12-01 as the Markdown twin https://docs.aws.amazon.com/interconnect/latest/userguide/security-iam-id-based-policy-examples.md). The policy example in Signature / Usage is copied from this page of the service's own documentation (code in the AWS documentation: MIT-0).
- Not published: none. The Service Authorization Reference JSON (used only for a local cross-check, not published) lists nothing for this prefix that the documentation page lacks.

## Related

- [README](README.md)
