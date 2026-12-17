---
source: https://docs.aws.amazon.com/service-authorization/latest/reference/list_cloudtrail-data.html
---

# AWS CloudTrail Data IAM actions, resources and condition keys (`cloudtrail-data`)

## Signature / Usage

Use `cloudtrail-data:<Action>` in the `Action` element of an IAM policy. The tables below list the actions, resource types, condition keys and API operations of `cloudtrail-data` from the Service Authorization Reference.

Snippet taken from https://docs.aws.amazon.com/awscloudtrail/latest/userguide/security_iam_resource-based-policy-examples.html (lines 49-69 of its Markdown twin https://docs.aws.amazon.com/awscloudtrail/latest/userguide/security_iam_resource-based-policy-examples.md, retrieved 2026-12-01, verbatim except for the placeholder braces removed as noted below: a policy example from the service's own documentation):

Adapted (not in the official docs): the Markdown twin wraps 1 placeholder value in this policy in double curly braces (`{{...}}`); the braces are removed and only the values are kept.

```json
{
    "Version":"2012-10-17",
    "Statement":
    [
        {
            "Sid": "ChannelPolicy",
            "Effect": "Allow",
            "Principal":
            {
                "AWS":
                [
                    "arn:aws:iam::111122223333:root",
                    "arn:aws:iam::444455556666:root",
                    "arn:aws:iam::123456789012:root"
                ]
            },
            "Action": "cloudtrail-data:PutAuditEvents",
            "Resource": "arn:aws:cloudtrail:us-east-1:777788889999:channel/EXAMPLE-80b5-40a7-ae65-6e099392355b"
        }
    ]
}
```

## Options / Props

### Actions

| Action | Description | Access level | Resource types (*required) | Condition keys |
|---|---|---|---|---|
| `cloudtrail-data:PutAuditEvents` | Grants permission to ingest your application events into CloudTrail Lake | Write | channel\* | `aws:ResourceTag/${TagKey}` |

### Resource types

| Resource type | ARN | Condition keys |
|---|---|---|
| `channel` | `arn:${Partition}:cloudtrail:${Region}:${Account}:channel/${ChannelId}` | `aws:ResourceTag/${TagKey}` |

### Condition keys

| Condition key | Description | Type |
|---|---|---|
| `aws:RequestTag/${TagKey}` | Filters access by a tag's key and value in a request | String |
| `aws:ResourceTag/${TagKey}` | Filters actions based on the presence of tag key-value pairs in the request | String |
| `aws:TagKeys` | Filters access by the tag keys in a request | ArrayOfString |

### API operations and the actions they authorize

| Operation | SDK client | IAM actions |
|---|---|---|
| `PutAuditEvents` | not listed | `cloudtrail-data:PutAuditEvents` |

## Notes

- Source: https://docs.aws.amazon.com/service-authorization/latest/reference/list_cloudtrail-data.html (Service Authorization Reference, retrieved 2026-12-01 as the Markdown twin https://docs.aws.amazon.com/service-authorization/latest/reference/full.md; CC BY-SA 4.0). All names, descriptions, access levels, ARN formats, condition-key types and the operation-to-action mapping are as written there. "not listed" means the documentation has no value.
- Source: https://docs.aws.amazon.com/awscloudtrail/latest/userguide/security_iam_resource-based-policy-examples.html (retrieved 2026-12-01 as the Markdown twin https://docs.aws.amazon.com/awscloudtrail/latest/userguide/security_iam_resource-based-policy-examples.md). The policy example in Signature / Usage is copied from this page of the service's own documentation with the change described in the next line (code in the AWS documentation: MIT-0).
- Adapted from the official docs: in lines 49-69 the Markdown twin wraps 1 placeholder value of the policy example in double curly braces (for example `{{111122223333}}`); only the braces were removed, leaving the values unchanged.
- Not published: none. The Service Authorization Reference JSON (used only for a local cross-check, not published) lists nothing for this prefix that the documentation page lacks.

## Related

- [README](README.md)
