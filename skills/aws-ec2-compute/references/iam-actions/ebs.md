---
source: https://docs.aws.amazon.com/service-authorization/latest/reference/list_ebs.html
---

# Amazon Elastic Block Store IAM actions, resources and condition keys (`ebs`)

## Signature / Usage

Use `ebs:<Action>` in the `Action` element of an IAM policy. The tables below list the actions, resource types, condition keys and API operations of `ebs` from the Service Authorization Reference.

Snippet taken from https://docs.aws.amazon.com/ebs/latest/userguide/ebsapi-permissions.html (lines 25-43 of its Markdown twin https://docs.aws.amazon.com/ebs/latest/userguide/ebsapi-permissions.md, retrieved 2026-12-24, verbatim except for the placeholder braces removed as noted below: a policy example from the service's own documentation):

Adapted (not in the official docs): the Markdown twin wraps 2 placeholder values in this policy in double curly braces (`{{...}}`); the braces are removed and only the values are kept.

```json
{
    "Version":"2012-10-17",
    "Statement": [
        {
            "Effect": "Allow",
            "Action": [
                "ebs:ListSnapshotBlocks",
                "ebs:ListChangedBlocks",
                "ebs:GetSnapshotBlock"
            ],
            "Resource": "arn:aws:ec2:*::snapshot/*",
            "Condition": {
                "StringEqualsIgnoreCase": {
                    "aws:ResourceTag/<Key>": "<Value>"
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
| `ebs:CompleteSnapshot` | Grants permission to seal and complete the snapshot after all of the required blocks of data have been written to it | Write | snapshot\* | `aws:RequestTag/${TagKey}`, `aws:ResourceTag/${TagKey}`, `aws:TagKeys`, `ebs:Description`, `ebs:ParentSnapshot`, `ebs:VolumeSize` |
| `ebs:GetSnapshotBlock` | Grants permission to return the data of a block in an Amazon Elastic Block Store (EBS) snapshot | Read | snapshot\* | `aws:RequestTag/${TagKey}`, `aws:ResourceTag/${TagKey}`, `aws:TagKeys`, `ebs:Description`, `ebs:ParentSnapshot`, `ebs:VolumeSize` |
| `ebs:ListChangedBlocks` | Grants permission to list the blocks that are different between two Amazon Elastic Block Store (EBS) snapshots of the same volume/snapshot lineage | Read | snapshot\* | `aws:RequestTag/${TagKey}`, `aws:ResourceTag/${TagKey}`, `aws:TagKeys`, `ebs:Description`, `ebs:ParentSnapshot`, `ebs:VolumeSize` |
| `ebs:ListSnapshotBlocks` | Grants permission to list the blocks in an Amazon Elastic Block Store (EBS) snapshot | Read | snapshot\* | `aws:RequestTag/${TagKey}`, `aws:ResourceTag/${TagKey}`, `aws:TagKeys`, `ebs:Description`, `ebs:ParentSnapshot`, `ebs:VolumeSize` |
| `ebs:PutSnapshotBlock` | Grants permission to write a block of data to a snapshot created by the StartSnapshot operation | Write | snapshot\* | `aws:RequestTag/${TagKey}`, `aws:ResourceTag/${TagKey}`, `aws:TagKeys`, `ebs:Description`, `ebs:ParentSnapshot`, `ebs:VolumeSize` |
| `ebs:StartSnapshot` | Grants permission to create a new EBS snapshot | Write | snapshot | `aws:RequestTag/${TagKey}`, `aws:ResourceTag/${TagKey}`, `aws:TagKeys`, `ebs:Description`, `ebs:ParentSnapshot`, `ebs:VolumeSize` |

### Resource types

| Resource type | ARN | Condition keys |
|---|---|---|
| `snapshot` | `arn:${Partition}:ec2:${Region}::snapshot/${SnapshotId}` | `aws:RequestTag/${TagKey}`, `aws:ResourceTag/${TagKey}`, `aws:TagKeys`, `ebs:Description`, `ebs:ParentSnapshot`, `ebs:VolumeSize` |

### Condition keys

| Condition key | Description | Type |
|---|---|---|
| `aws:RequestTag/${TagKey}` | Filters access by a tag key and value pair that is allowed in the request | String |
| `aws:ResourceTag/${TagKey}` | Filters access by a tag key and value pair of a resource | String |
| `aws:TagKeys` | Filters access by a list of tag keys that are allowed in the request | ArrayOfString |
| `ebs:Description` | Filters access by the description of the snapshot being created | String |
| `ebs:ParentSnapshot` | Filters access by the ARN of the parent snapshot | ARN |
| `ebs:VolumeSize` | Filters access by the size of the volume for the snapshot being created, in GiB | Numeric |

### API operations and the actions they authorize

| Operation | SDK client | IAM actions |
|---|---|---|
| `CompleteSnapshot` | not listed | `ebs:CompleteSnapshot` |
| `GetSnapshotBlock` | not listed | `ebs:GetSnapshotBlock` |
| `ListChangedBlocks` | not listed | `ebs:ListChangedBlocks` |
| `ListSnapshotBlocks` | not listed | `ebs:ListSnapshotBlocks` |
| `PutSnapshotBlock` | not listed | `ebs:PutSnapshotBlock` |
| `StartSnapshot` | not listed | `ebs:StartSnapshot`, `ec2:CreateTags` |

## Notes

- Source: https://docs.aws.amazon.com/service-authorization/latest/reference/list_ebs.html (Service Authorization Reference, retrieved 2026-12-23 as the Markdown twin https://docs.aws.amazon.com/service-authorization/latest/reference/full.md; CC BY-SA 4.0). All names, descriptions, access levels, ARN formats, condition-key types and the operation-to-action mapping are as written there. "not listed" means the documentation has no value.
- Source: https://docs.aws.amazon.com/ebs/latest/userguide/ebsapi-permissions.html (retrieved 2026-12-24 as the Markdown twin https://docs.aws.amazon.com/ebs/latest/userguide/ebsapi-permissions.md). The policy example in Signature / Usage is copied from this page of the service's own documentation with the change described in the next line (code in the AWS documentation: MIT-0).
- Adapted from the official docs: in lines 25-43 the Markdown twin wraps 2 placeholder values of the policy example in double curly braces (for example `{{<Key>}}`); only the braces were removed, leaving the values unchanged.
- Not published: none. The Service Authorization Reference JSON (used only for a local cross-check, not published) lists nothing for this prefix that the documentation page lacks.

## Related

- [README](README.md)
