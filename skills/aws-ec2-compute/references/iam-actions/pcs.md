---
source: https://docs.aws.amazon.com/service-authorization/latest/reference/list_pcs.html
---

# AWS Parallel Computing Service IAM actions, resources and condition keys (`pcs`)

## Signature / Usage

Use `pcs:<Action>` in the `Action` element of an IAM policy. The tables below list the actions, resource types, condition keys and API operations of `pcs` from the Service Authorization Reference.

Snippet taken from https://docs.aws.amazon.com/pcs/latest/userguide/security-instance-profiles.html (lines 35-46 of its Markdown twin https://docs.aws.amazon.com/pcs/latest/userguide/security-instance-profiles.md, retrieved 2026-12-24, verbatim: a policy example from the service's own documentation):

```json
{
    "Version":"2012-10-17",
    "Statement": [
        {
            "Action": [
                "pcs:RegisterComputeNodeGroupInstance"
            ],
            "Resource": "*",
            "Effect": "Allow"
        }
    ]
}
```

## Options / Props

### Actions

| Action | Description | Access level | Resource types (*required) | Condition keys |
|---|---|---|---|---|
| `pcs:CreateCluster` | Grants permission to create clusters | Write | not listed | `aws:RequestTag/${TagKey}`, `aws:ResourceTag/${TagKey}`, `aws:TagKeys` |
| `pcs:CreateComputeNodeGroup` | Grants permission to create compute node groups | Write | cluster\* | `aws:RequestTag/${TagKey}`, `aws:ResourceTag/${TagKey}`, `aws:TagKeys` |
| `pcs:CreateQueue` | Grants permission to create queues | Write | cluster\* | `aws:RequestTag/${TagKey}`, `aws:ResourceTag/${TagKey}`, `aws:TagKeys` |
| `pcs:DeleteCluster` | Grants permission to delete clusters | Write | cluster\* | `aws:ResourceTag/${TagKey}` |
| `pcs:DeleteComputeNodeGroup` | Grants permission to delete compute node groups | Write | cluster\*, computenodegroup\* | `aws:ResourceTag/${TagKey}` |
| `pcs:DeleteQueue` | Grants permission to delete queues | Write | cluster\*, queue\* | `aws:ResourceTag/${TagKey}` |
| `pcs:GetCluster` | Grants permission to get cluster properties | Read | cluster\* | `aws:ResourceTag/${TagKey}` |
| `pcs:GetComputeNodeGroup` | Grants permission to get compute node group properties | Read | cluster\*, computenodegroup\* | `aws:ResourceTag/${TagKey}` |
| `pcs:GetQueue` | Grants permission to get queue properties | Read | cluster\*, queue\* | `aws:ResourceTag/${TagKey}` |
| `pcs:ListClusters` | Grants permission to list clusters | List | not listed | not listed |
| `pcs:ListComputeNodeGroups` | Grants permission to list compute node groups | List | cluster\* | `aws:ResourceTag/${TagKey}` |
| `pcs:ListQueues` | Grants permission to list queues | List | cluster\* | `aws:ResourceTag/${TagKey}` |
| `pcs:ListTagsForResource` | Grants permission to list the tags for a resource | Read | not listed | not listed |
| `pcs:RegisterComputeNodeGroupInstance` | Grants permission to register a compute instance in a compute node group | Write | cluster\* | `aws:ResourceTag/${TagKey}` |
| `pcs:TagResource` | Grants permission to tag a resource | Tagging, Write | cluster, computenodegroup, queue | `aws:RequestTag/${TagKey}`, `aws:ResourceTag/${TagKey}`, `aws:TagKeys` |
| `pcs:UntagResource` | Grants permission to untag a resource | Tagging, Write | cluster, computenodegroup, queue | `aws:ResourceTag/${TagKey}`, `aws:TagKeys` |
| `pcs:UpdateCluster` | Grants permission to update cluster properties | Write | cluster\* | `aws:ResourceTag/${TagKey}` |
| `pcs:UpdateComputeNodeGroup` | Grants permission to update compute node group properties | Write | cluster\*, computenodegroup\* | `aws:ResourceTag/${TagKey}` |
| `pcs:UpdateQueue` | Grants permission to update queue properties | Write | cluster\*, queue\* | `aws:ResourceTag/${TagKey}` |
| `pcs:AllowVendedLogDeliveryForResource` | Grants permission to configure vended log delivery for AWS PCS cluster logs | Write | cluster\* | `aws:ResourceTag/${TagKey}` |

### Resource types

| Resource type | ARN | Condition keys |
|---|---|---|
| `cluster` | `arn:${Partition}:pcs:${Region}:${Account}:cluster/${ClusterIdentifier}` | `aws:ResourceTag/${TagKey}` |
| `computenodegroup` | `arn:${Partition}:pcs:${Region}:${Account}:cluster/${ClusterIdentifier}/computenodegroup/${ComputeNodeGroupIdentifier}` | `aws:ResourceTag/${TagKey}` |
| `queue` | `arn:${Partition}:pcs:${Region}:${Account}:cluster/${ClusterIdentifier}/queue/${QueueIdentifier}` | `aws:ResourceTag/${TagKey}` |

### Condition keys

| Condition key | Description | Type |
|---|---|---|
| `aws:RequestTag/${TagKey}` | Filters access by the tags that are passed in the request | String |
| `aws:ResourceTag/${TagKey}` | Filters access by the tags associated with the resource | String |
| `aws:TagKeys` | Filters access by the tag keys that are passed in the request | ArrayOfString |

### API operations and the actions they authorize

| Operation | SDK client | IAM actions |
|---|---|---|
| `CreateCluster` | not listed | `pcs:CreateCluster`, `pcs:TagResource` |
| `CreateComputeNodeGroup` | not listed | `pcs:CreateComputeNodeGroup`, `pcs:TagResource`, `iam:PassRole` |
| `CreateQueue` | not listed | `pcs:CreateQueue`, `pcs:TagResource` |
| `DeleteCluster` | not listed | `pcs:DeleteCluster` |
| `DeleteComputeNodeGroup` | not listed | `pcs:DeleteComputeNodeGroup` |
| `DeleteQueue` | not listed | `pcs:DeleteQueue` |
| `GetCluster` | not listed | `pcs:GetCluster` |
| `GetComputeNodeGroup` | not listed | `pcs:GetComputeNodeGroup` |
| `GetQueue` | not listed | `pcs:GetQueue` |
| `ListClusters` | not listed | `pcs:ListClusters` |
| `ListComputeNodeGroups` | not listed | `pcs:ListComputeNodeGroups` |
| `ListQueues` | not listed | `pcs:ListQueues` |
| `ListTagsForResource` | not listed | `pcs:ListTagsForResource` |
| `RegisterComputeNodeGroupInstance` | not listed | `pcs:RegisterComputeNodeGroupInstance` |
| `TagResource` | not listed | `pcs:TagResource` |
| `UntagResource` | not listed | `pcs:UntagResource` |
| `UpdateCluster` | not listed | `pcs:UpdateCluster` |
| `UpdateComputeNodeGroup` | not listed | `pcs:UpdateComputeNodeGroup`, `iam:PassRole` |
| `UpdateQueue` | not listed | `pcs:UpdateQueue` |

## Notes

- Source: https://docs.aws.amazon.com/service-authorization/latest/reference/list_pcs.html (Service Authorization Reference, retrieved 2026-12-23 as the Markdown twin https://docs.aws.amazon.com/service-authorization/latest/reference/full.md; CC BY-SA 4.0). All names, descriptions, access levels, ARN formats, condition-key types and the operation-to-action mapping are as written there. "not listed" means the documentation has no value.
- Source: https://docs.aws.amazon.com/pcs/latest/userguide/security-instance-profiles.html (retrieved 2026-12-24 as the Markdown twin https://docs.aws.amazon.com/pcs/latest/userguide/security-instance-profiles.md). The policy example in Signature / Usage is copied from this page of the service's own documentation (code in the AWS documentation: MIT-0).
- Not published: none. The Service Authorization Reference JSON (used only for a local cross-check, not published) lists nothing for this prefix that the documentation page lacks.

## Related

- [README](README.md)
