---
source: https://docs.aws.amazon.com/service-authorization/latest/reference/list_dsql.html
---

# Amazon Aurora DSQL IAM actions, resources and condition keys (`dsql`)

## Signature / Usage

Use `dsql:<Action>` in the `Action` element of an IAM policy. The tables below list the actions, resource types, condition keys and API operations of `dsql` from the Service Authorization Reference.

Snippet taken from https://docs.aws.amazon.com/aurora-dsql/latest/userguide/security_iam_id-based-policy-examples.html (lines 132-153 of its Markdown twin https://docs.aws.amazon.com/aurora-dsql/latest/userguide/security_iam_id-based-policy-examples.md, retrieved 2026-12-01, verbatim: a policy example from the service's own documentation):

```json
{
    "Version":"2012-10-17",
    "Statement": [
        {
            "Sid": "ListClustersInConsole",
            "Effect": "Allow",
            "Action": "dsql:ListClusters",
            "Resource": "*"
        },
        {
            "Sid": "ViewClusterIfOwner",
            "Effect": "Allow",
            "Action": "dsql:GetCluster",
            "Resource": "arn:aws:dsql:*:*:cluster/*",
            "Condition": {
                "StringEquals": {
                    "aws:ResourceTag/Owner": "${aws:username}"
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
| `dsql:CreateCluster` | Grants permission to create new clusters | Write | Cluster\* | `aws:RequestTag/${TagKey}`, `aws:ResourceTag/${TagKey}`, `aws:TagKeys`, `dsql:WitnessRegion` |
| `dsql:CreateStream` | Grants permission to create a Change Stream for a cluster | Write | Cluster\* | `aws:RequestTag/${TagKey}`, `aws:ResourceTag/${TagKey}`, `aws:TagKeys` |
| `dsql:DbConnect` | Grants permission to connect to the database | Write | Cluster\* | `aws:ResourceTag/${TagKey}` |
| `dsql:DbConnectAdmin` | Grants permission to connect to the database with admin role. Connecting with any other role requires DbConnect permission | Write | Cluster\* | `aws:ResourceTag/${TagKey}` |
| `dsql:DeleteCluster` | Grants permission to delete a cluster and all of its data | Write | Cluster\* | `aws:ResourceTag/${TagKey}` |
| `dsql:DeleteClusterPolicy` | Grants permission to remove the inline resource-based policy attached to a cluster | Write | Cluster\* | `aws:ResourceTag/${TagKey}` |
| `dsql:DeleteStream` | Grants permission to delete a Change Stream | Write | Stream\* | `aws:ResourceTag/${TagKey}` |
| `dsql:GetBackupJob` | Grants permission to get the status of an Aurora DSQL cluster backup job | Read | Cluster\* | `aws:ResourceTag/${TagKey}` |
| `dsql:GetCluster` | Grants permission to get information about a cluster | Read | Cluster\* | `aws:ResourceTag/${TagKey}` |
| `dsql:GetClusterPolicy` | Grants permission to retrieve the inline resource-based policy attached to a cluster | Read | Cluster\* | `aws:ResourceTag/${TagKey}` |
| `dsql:GetRestoreJob` | Grants permission to get the status of an Aurora DSQL cluster restore job | Read | Cluster\* | `aws:ResourceTag/${TagKey}` |
| `dsql:GetStream` | Grants permission to get information about a Change Stream | Read | Stream\* | `aws:ResourceTag/${TagKey}` |
| `dsql:GetVpcEndpointServiceName` | Grants permission to retrieve the VPC endpoint service name for a cluster | Read | Cluster\* | `aws:ResourceTag/${TagKey}` |
| `dsql:ListClusters` | Grants permission to retrieve a list of clusters | List | not listed | not listed |
| `dsql:ListStreams` | Grants permission to retrieve a list of Change Streams for a cluster | List | Cluster\* | `aws:ResourceTag/${TagKey}` |
| `dsql:ListTagsForResource` | Grants permission to list all tags on an Aurora DSQL resource | Read | Cluster, Stream | `aws:ResourceTag/${TagKey}` |
| `dsql:PutClusterPolicy` | Grants permission to attach or update the inline resource-based policy attached to a cluster | Write | Cluster\* | `aws:ResourceTag/${TagKey}` |
| `dsql:StartBackupJob` | Grants permission to start a backup job for an Aurora DSQL cluster | Write | Cluster\* | `aws:ResourceTag/${TagKey}` |
| `dsql:StartRestoreJob` | Grants permission to start a restore job for an Aurora DSQL cluster | Write | Cluster\* | `aws:ResourceTag/${TagKey}` |
| `dsql:StopBackupJob` | Grants permission to stop a backup job for an Aurora DSQL cluster | Write | Cluster\* | `aws:ResourceTag/${TagKey}` |
| `dsql:StopRestoreJob` | Grants permission to stop a restore job for an Aurora DSQL Cluster | Write | Cluster\* | `aws:ResourceTag/${TagKey}` |
| `dsql:TagResource` | Grants permission to add tags to Aurora DSQL resources | Tagging, Write | Cluster, Stream | `aws:RequestTag/${TagKey}`, `aws:ResourceTag/${TagKey}`, `aws:TagKeys` |
| `dsql:UntagResource` | Grants permission to remove tags from Aurora DSQL resources | Tagging, Write | Cluster, Stream | `aws:ResourceTag/${TagKey}`, `aws:TagKeys` |
| `dsql:UpdateCluster` | Grants permission to modify cluster attributes | Write | Cluster\* | `aws:ResourceTag/${TagKey}`, `dsql:WitnessRegion` |
| `dsql:UpdateStream` | Grants permission to modify Change Stream attributes | Write | Stream\* | `aws:ResourceTag/${TagKey}` |
| `dsql:AddPeerCluster` | Grants permission to add a peer cluster to a multi-Region cluster | Write | Cluster\* | `aws:ResourceTag/${TagKey}` |
| `dsql:AllowVendedLogDeliveryForResource` | Grants permission to configure vended log delivery for an Aurora DSQL cluster | Permissions management, Write | Cluster\* | `aws:ResourceTag/${TagKey}` |
| `dsql:CreateClusterFromSource` | Grants permission to create a cluster from a source cluster's data at a specific point in time | Write | Cluster\* | `aws:ResourceTag/${TagKey}` |
| `dsql:InjectError` | Grants permission to inject errors in targeted clusters | Write | not listed | `dsql:FisActionId`, `dsql:FisTargetArns` |
| `dsql:PutMultiRegionProperties` | Grants permission to update multi-Region properties of a cluster | Write | Cluster\* | `aws:ResourceTag/${TagKey}` |
| `dsql:PutWitnessRegion` | Grants permission to configure and update the witness Region of a multi-Region cluster | Write | Cluster\* | `aws:ResourceTag/${TagKey}`, `dsql:WitnessRegion` |
| `dsql:RemovePeerCluster` | Grants permission to remove a peer cluster from a multi-Region cluster | Write | Cluster\* | `aws:ResourceTag/${TagKey}` |
| `dsql:UpdateClusterRecoveryConfiguration` | Grants permission to set the point-in-time recovery period of a cluster | Write | Cluster\* | `aws:ResourceTag/${TagKey}` |

### Resource types

| Resource type | ARN | Condition keys |
|---|---|---|
| `Cluster` | `arn:${Partition}:dsql:${Region}:${Account}:cluster/${Identifier}` | `aws:ResourceTag/${TagKey}` |
| `Stream` | `arn:${Partition}:dsql:${Region}:${Account}:cluster/${ClusterId}/stream/${StreamId}` | `aws:ResourceTag/${TagKey}` |

### Condition keys

| Condition key | Description | Type |
|---|---|---|
| `aws:RequestTag/${TagKey}` | Filters access by a tag key and value pair that is allowed in the request | String |
| `aws:ResourceTag/${TagKey}` | Filters access by the tags associated with the resource | String |
| `aws:TagKeys` | Filters access by a list of tag keys that are allowed in the request | ArrayOfString |
| `dsql:FisActionId` | Filters access by the ID of an AWS FIS action | String |
| `dsql:FisTargetArns` | Filters access by the ARN of an AWS FIS target | ArrayOfARN |
| `dsql:WitnessRegion` | Filters access by the witness region of multi-Region clusters | String |

### API operations and the actions they authorize

| Operation | SDK client | IAM actions |
|---|---|---|
| `CreateCluster` | not listed | `dsql:AddPeerCluster`, `dsql:CreateCluster`, `dsql:CreateClusterFromSource`, `dsql:DeleteClusterPolicy`, `dsql:PutClusterPolicy`, `dsql:PutMultiRegionProperties`, `dsql:PutWitnessRegion`, `dsql:TagResource`, `dsql:UpdateClusterRecoveryConfiguration` |
| `CreateStream` | not listed | `dsql:CreateStream`, `dsql:TagResource`, `iam:PassRole` |
| `DeleteCluster` | not listed | `dsql:DeleteCluster` |
| `DeleteClusterPolicy` | not listed | `dsql:DeleteClusterPolicy` |
| `DeleteStream` | not listed | `dsql:DeleteStream` |
| `GetCluster` | not listed | `dsql:GetCluster` |
| `GetClusterPolicy` | not listed | `dsql:GetClusterPolicy` |
| `GetStream` | not listed | `dsql:GetStream` |
| `GetVpcEndpointServiceName` | not listed | `dsql:GetVpcEndpointServiceName` |
| `ListClusters` | not listed | `dsql:ListClusters` |
| `ListStreams` | not listed | `dsql:ListStreams` |
| `ListTagsForResource` | not listed | `dsql:ListTagsForResource` |
| `PutClusterPolicy` | not listed | `dsql:DeleteClusterPolicy`, `dsql:PutClusterPolicy` |
| `TagResource` | not listed | `dsql:TagResource` |
| `UntagResource` | not listed | `dsql:UntagResource` |
| `UpdateCluster` | not listed | `dsql:AddPeerCluster`, `dsql:GetCluster`, `dsql:PutMultiRegionProperties`, `dsql:PutWitnessRegion`, `dsql:RemovePeerCluster`, `dsql:UpdateCluster`, `dsql:UpdateClusterRecoveryConfiguration` |

## Notes

- Source: https://docs.aws.amazon.com/service-authorization/latest/reference/list_dsql.html (Service Authorization Reference, retrieved 2026-12-23 as the Markdown twin https://docs.aws.amazon.com/service-authorization/latest/reference/full.md; CC BY-SA 4.0). All names, descriptions, access levels, ARN formats, condition-key types and the operation-to-action mapping are as written there. "not listed" means the documentation has no value.
- Source: https://docs.aws.amazon.com/aurora-dsql/latest/userguide/security_iam_id-based-policy-examples.html (retrieved 2026-12-01 as the Markdown twin https://docs.aws.amazon.com/aurora-dsql/latest/userguide/security_iam_id-based-policy-examples.md). The policy example in Signature / Usage is copied from this page of the service's own documentation (code in the AWS documentation: MIT-0).
- Not published: none. The Service Authorization Reference JSON (used only for a local cross-check, not published) lists nothing for this prefix that the documentation page lacks.

## Related

- [README](README.md)
