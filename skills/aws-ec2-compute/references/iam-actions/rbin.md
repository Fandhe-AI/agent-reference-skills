---
source: https://docs.aws.amazon.com/service-authorization/latest/reference/list_rbin.html
---

# AWS Recycle Bin IAM actions, resources and condition keys (`rbin`)

## Signature / Usage

Use `rbin:<Action>` in the `Action` element of an IAM policy. The tables below list the actions, resource types, condition keys and API operations of `rbin` from the Service Authorization Reference.

Snippet taken from https://docs.aws.amazon.com/ebs/latest/userguide/recycle-bin-perms.html (lines 105-121 of its Markdown twin https://docs.aws.amazon.com/ebs/latest/userguide/recycle-bin-perms.md, retrieved 2026-12-01, verbatim: a policy example from the service's own documentation):

```json
{
    "Version":"2012-10-17",
    "Statement" : [
        {
            "Effect" : "Allow",
            "Action" :[
                "rbin:CreateRule"
            ],
            "Resource" : "*",
            "Condition" : {
                "StringEquals" : {
                    "rbin:Request/ResourceType" : ["EBS_SNAPSHOT", "EC2_IMAGE"]
                }
            }
        }
    ]
}
```

## Options / Props

### Actions

| Action | Description | Access level | Resource types (*required) | Condition keys |
|---|---|---|---|---|
| `rbin:CreateRule` | Grants permission to create a Recycle Bin retention rule | Write | rule\* | `aws:RequestTag/${TagKey}`, `aws:ResourceTag/${TagKey}`, `aws:TagKeys`, `rbin:Request/ResourceType` |
| `rbin:DeleteRule` | Grants permission to delete a Recycle Bin retention rule | Write | rule\* | `aws:ResourceTag/${TagKey}`, `rbin:Attribute/ResourceType` |
| `rbin:GetRule` | Grants permission to get detailed information about a Recycle Bin retention rule | Read | rule\* | `aws:ResourceTag/${TagKey}`, `rbin:Attribute/ResourceType` |
| `rbin:ListRules` | Grants permission to list the Recycle Bin retention rules in the Region | Read | not listed | `rbin:Request/ResourceType` |
| `rbin:ListTagsForResource` | Grants permission to list the tags associated with a resource | Read | rule\* | `aws:ResourceTag/${TagKey}`, `rbin:Attribute/ResourceType` |
| `rbin:LockRule` | Grants permission to lock an existing Recycle Bin retention rule | Write | rule\* | `aws:ResourceTag/${TagKey}`, `rbin:Attribute/ResourceType` |
| `rbin:TagResource` | Grants permission to add or update tags of a resource | Tagging, Write | rule\* | `aws:RequestTag/${TagKey}`, `aws:ResourceTag/${TagKey}`, `aws:TagKeys`, `rbin:Attribute/ResourceType` |
| `rbin:UnlockRule` | Grants permission to unlock an existing Recycle Bin retention rule | Write | rule\* | `aws:ResourceTag/${TagKey}`, `rbin:Attribute/ResourceType` |
| `rbin:UntagResource` | Grants permission to remove tags associated with a resource | Tagging, Write | rule\* | `aws:ResourceTag/${TagKey}`, `aws:TagKeys`, `rbin:Attribute/ResourceType` |
| `rbin:UpdateRule` | Grants permission to update an existing Recycle Bin retention rule | Write | rule\* | `aws:ResourceTag/${TagKey}`, `rbin:Attribute/ResourceType` |

### Resource types

| Resource type | ARN | Condition keys |
|---|---|---|
| `rule` | `arn:${Partition}:rbin:${Region}:${Account}:rule/${ResourceName}` | `aws:ResourceTag/${TagKey}` |

### Condition keys

| Condition key | Description | Type |
|---|---|---|
| `aws:RequestTag/${TagKey}` | Filters access by a tag's key and value in a request | String |
| `aws:ResourceTag/${TagKey}` | Filters access by the presence of tag key-value pairs in the request | String |
| `aws:TagKeys` | Filters access by the tag keys in a request | ArrayOfString |
| `rbin:Attribute/ResourceType` | Filters access by the resource type of the existing rule | String |
| `rbin:Request/ResourceType` | Filters access by the resource type in a request | String |

### API operations and the actions they authorize

| Operation | SDK client | IAM actions |
|---|---|---|
| `CreateRule` | not listed | `rbin:CreateRule`, `rbin:LockRule`, `rbin:TagResource` |
| `DeleteRule` | not listed | `rbin:DeleteRule` |
| `GetRule` | not listed | `rbin:GetRule` |
| `ListRules` | not listed | `rbin:ListRules` |
| `ListTagsForResource` | not listed | `rbin:ListTagsForResource` |
| `LockRule` | not listed | `rbin:LockRule` |
| `TagResource` | not listed | `rbin:TagResource` |
| `UnlockRule` | not listed | `rbin:UnlockRule` |
| `UntagResource` | not listed | `rbin:UntagResource` |
| `UpdateRule` | not listed | `rbin:UpdateRule` |

## Notes

- Source: https://docs.aws.amazon.com/service-authorization/latest/reference/list_rbin.html (Service Authorization Reference, retrieved 2026-12-01 as the Markdown twin https://docs.aws.amazon.com/service-authorization/latest/reference/full.md; CC BY-SA 4.0). All names, descriptions, access levels, ARN formats, condition-key types and the operation-to-action mapping are as written there. "not listed" means the documentation has no value.
- Source: https://docs.aws.amazon.com/ebs/latest/userguide/recycle-bin-perms.html (retrieved 2026-12-01 as the Markdown twin https://docs.aws.amazon.com/ebs/latest/userguide/recycle-bin-perms.md). The policy example in Signature / Usage is copied from this page of the service's own documentation (code in the AWS documentation: MIT-0).
- Not published: none. The Service Authorization Reference JSON (used only for a local cross-check, not published) lists nothing for this prefix that the documentation page lacks.

## Related

- [README](README.md)
