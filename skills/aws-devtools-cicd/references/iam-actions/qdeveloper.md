---
source: https://docs.aws.amazon.com/service-authorization/latest/reference/list_qdeveloper.html
---

# Amazon Q Developer IAM actions, resources and condition keys (`qdeveloper`)

## Signature / Usage

Use `qdeveloper:<Action>` in the `Action` element of an IAM policy. The tables below list the actions, resource types, condition keys and API operations of `qdeveloper` from the Service Authorization Reference.

Snippet taken from https://docs.aws.amazon.com/amazonq/latest/qdeveloper-ug/id-based-policy-examples-users.html (lines 172-186 of its Markdown twin https://docs.aws.amazon.com/amazonq/latest/qdeveloper-ug/id-based-policy-examples-users.md, retrieved 2026-12-17, verbatim: a policy example from the service's own documentation):

```json
{
    "Version":"2012-10-17",
    "Statement": [
        {
            "Effect": "Allow",
            "Action": [
              "qdeveloper:StartAgentSession",
              "qdeveloper:ImportArtifact",
              "qdeveloper:ExportArtifact",
              "qdeveloper:TransformCode"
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
| `qdeveloper:ExportArtifact` | Grants permission to export artifacts from Amazon Q Developer | Write | codeTransformation | `aws:ResourceTag/${TagKey}` |
| `qdeveloper:ImportArtifact` | Grants permission to import artifacts to Amazon Q Developer | Write | codeTransformation | `aws:ResourceTag/${TagKey}` |
| `qdeveloper:StartAgentSession` | Grants permission to start an agent session with Amazon Q Developer | Write | not listed | `aws:RequestTag/${TagKey}`, `aws:TagKeys` |
| `qdeveloper:TransformCode` | Grants permission to transform code with Amazon Q Developer Transform Agent | Write | codeTransformation | `aws:ResourceTag/${TagKey}` |
| `qdeveloper:ListTagsForResource` | Grants permission to list all tags associated with an Amazon Q Developer resource | List | codeTransformation | `aws:ResourceTag/${TagKey}` |
| `qdeveloper:TagResource` | Grants permission to associate tags with an Amazon Q Developer resource | Tagging, Write | codeTransformation | `aws:RequestTag/${TagKey}`, `aws:ResourceTag/${TagKey}`, `aws:TagKeys` |
| `qdeveloper:UntagResource` | Grants permission to remove tags associated with an Amazon Q Developer resource | Tagging, Write | codeTransformation | `aws:ResourceTag/${TagKey}`, `aws:TagKeys` |

### Resource types

| Resource type | ARN | Condition keys |
|---|---|---|
| `codeTransformation` | `arn:${Partition}:qdeveloper:${Region}:${Account}:codeTransformation/${Identifier}` | `aws:ResourceTag/${TagKey}` |

### Condition keys

| Condition key | Description | Type |
|---|---|---|
| `aws:RequestTag/${TagKey}` | Filters access by the tags that are passed in the request | String |
| `aws:ResourceTag/${TagKey}` | Filters access by the tags associated with the Amazon Q Developer resource | String |
| `aws:TagKeys` | Filters access by the tag keys that are passed in the request | ArrayOfString |

## Notes

- Source: https://docs.aws.amazon.com/service-authorization/latest/reference/list_qdeveloper.html (Service Authorization Reference, retrieved 2026-12-23 as the Markdown twin https://docs.aws.amazon.com/service-authorization/latest/reference/full.md; CC BY-SA 4.0). All names, descriptions, access levels, ARN formats, condition-key types and the operation-to-action mapping are as written there. "not listed" means the documentation has no value.
- Source: https://docs.aws.amazon.com/amazonq/latest/qdeveloper-ug/id-based-policy-examples-users.html (retrieved 2026-12-17 as the Markdown twin https://docs.aws.amazon.com/amazonq/latest/qdeveloper-ug/id-based-policy-examples-users.md). The policy example in Signature / Usage is copied from this page of the service's own documentation (code in the AWS documentation: MIT-0).
- Not published: none. The Service Authorization Reference JSON (used only for a local cross-check, not published) lists nothing for this prefix that the documentation page lacks.

## Related

- [README](README.md)
