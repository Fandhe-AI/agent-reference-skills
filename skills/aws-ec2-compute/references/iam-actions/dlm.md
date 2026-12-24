---
source: https://docs.aws.amazon.com/service-authorization/latest/reference/list_dlm.html
---

# Amazon Data Lifecycle Manager IAM actions, resources and condition keys (`dlm`)

## Signature / Usage

Use `dlm:<Action>` in the `Action` element of an IAM policy. The tables below list the actions, resource types, condition keys and API operations of `dlm` from the Service Authorization Reference.

Snippet taken from https://docs.aws.amazon.com/ebs/latest/userguide/dlm-prerequisites.html (lines 19-53 of its Markdown twin https://docs.aws.amazon.com/ebs/latest/userguide/dlm-prerequisites.md, retrieved 2026-12-24, verbatim except for the placeholder braces removed as noted below: a policy example from the service's own documentation):

Adapted (not in the official docs): the Markdown twin wraps 4 placeholder values in this policy in double curly braces (`{{...}}`); the braces are removed and only the values are kept.

```json
{
    "Version":"2012-10-17",
    "Statement": [
        {
            "Effect": "Allow",
            "Action": "dlm:*",
            "Resource": "*"
        },
        {
            "Effect": "Allow",
            "Action": "iam:PassRole",
            "Resource": [
                "arn:aws:iam::111122223333:role/AWSDataLifecycleManagerDefaultRole",
                "arn:aws:iam::111122223333:role/AWSDataLifecycleManagerDefaultRoleForAMIManagement",
                "arn:aws:iam::111122223333:role/service-role/AWSDataLifecycleManagerDefaultRole",
                "arn:aws:iam::111122223333:role/service-role/AWSDataLifecycleManagerDefaultRoleForAMIManagement"
            ]
        },
        {
            "Effect": "Allow",
            "Action": "iam:ListRoles",
            "Resource": "*"
        },
        {
            "Effect": "Allow",
            "Action": [
                "ec2:DescribeAvailabilityZones",
                "ec2:DescribeRegions",
                "kms:ListAliases",
                "kms:DescribeKey"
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
| `dlm:CreateLifecyclePolicy` | Grants permission to create a data lifecycle policy to manage the scheduled creation and retention of Amazon EBS snapshots. You may have up to 100 policies | Write | not listed | `aws:RequestTag/${TagKey}`, `aws:TagKeys` |
| `dlm:DeleteLifecyclePolicy` | Grants permission to delete an existing data lifecycle policy. In addition, this action halts the creation and deletion of snapshots that the policy specified. Existing snapshots are not affected | Write | policy\* | `aws:ResourceTag/${TagKey}` |
| `dlm:GetLifecyclePolicies` | Grants permission to returns a list of summary descriptions of data lifecycle policies | List | not listed | not listed |
| `dlm:GetLifecyclePolicy` | Grants permission to return a complete description of a single data lifecycle policy | Read | policy\* | `aws:ResourceTag/${TagKey}` |
| `dlm:ListTagsForResource` | Grants permission to list the tags associated with a resource | Read | policy\* | `aws:ResourceTag/${TagKey}` |
| `dlm:TagResource` | Grants permission to add or update tags of a resource | Tagging, Write | policy\* | `aws:RequestTag/${TagKey}`, `aws:ResourceTag/${TagKey}`, `aws:TagKeys` |
| `dlm:UntagResource` | Grants permission to remove tags associated with a resource | Tagging, Write | policy\* | `aws:ResourceTag/${TagKey}`, `aws:TagKeys` |
| `dlm:UpdateLifecyclePolicy` | Grants permission to update an existing data lifecycle policy | Write | policy\* | `aws:ResourceTag/${TagKey}` |

### Resource types

| Resource type | ARN | Condition keys |
|---|---|---|
| `policy` | `arn:${Partition}:dlm:${Region}:${Account}:policy/${ResourceName}` | `aws:ResourceTag/${TagKey}` |

### Condition keys

| Condition key | Description | Type |
|---|---|---|
| `aws:RequestTag/${TagKey}` | Filters access by the tags that are passed in the request | String |
| `aws:ResourceTag/${TagKey}` | Filters access by the tag key-value pairs attached to the resource | String |
| `aws:TagKeys` | Filters access by the tag keys that are passed in the request | ArrayOfString |

### API operations and the actions they authorize

| Operation | SDK client | IAM actions |
|---|---|---|
| `CreateLifecyclePolicy` | not listed | `dlm:CreateLifecyclePolicy`, `dlm:TagResource`, `iam:PassRole` |
| `DeleteLifecyclePolicy` | not listed | `dlm:DeleteLifecyclePolicy` |
| `GetLifecyclePolicies` | not listed | `dlm:GetLifecyclePolicies` |
| `GetLifecyclePolicy` | not listed | `dlm:GetLifecyclePolicy` |
| `ListTagsForResource` | not listed | `dlm:ListTagsForResource` |
| `TagResource` | not listed | `dlm:TagResource` |
| `UntagResource` | not listed | `dlm:UntagResource` |
| `UpdateLifecyclePolicy` | not listed | `dlm:UpdateLifecyclePolicy`, `iam:PassRole` |

## Notes

- Source: https://docs.aws.amazon.com/service-authorization/latest/reference/list_dlm.html (Service Authorization Reference, retrieved 2026-12-23 as the Markdown twin https://docs.aws.amazon.com/service-authorization/latest/reference/full.md; CC BY-SA 4.0). All names, descriptions, access levels, ARN formats, condition-key types and the operation-to-action mapping are as written there. "not listed" means the documentation has no value.
- Source: https://docs.aws.amazon.com/ebs/latest/userguide/dlm-prerequisites.html (retrieved 2026-12-24 as the Markdown twin https://docs.aws.amazon.com/ebs/latest/userguide/dlm-prerequisites.md). The policy example in Signature / Usage is copied from this page of the service's own documentation with the change described in the next line (code in the AWS documentation: MIT-0).
- Adapted from the official docs: in lines 19-53 the Markdown twin wraps 4 placeholder values of the policy example in double curly braces (for example `{{111122223333}}`); only the braces were removed, leaving the values unchanged.
- Caution about the policy example above (https://docs.aws.amazon.com/ebs/latest/userguide/dlm-prerequisites.html): it allows `dlm:*` on `*`, that is, every action of the service on every resource. List only the actions you need and, for actions that support resource types (see the actions table), narrow `Resource`.
- Not published: none. The Service Authorization Reference JSON (used only for a local cross-check, not published) lists nothing for this prefix that the documentation page lacks.

## Related

- [README](README.md)
