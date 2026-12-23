---
source: https://docs.aws.amazon.com/service-authorization/latest/reference/list_docdb-elastic.html
---

# Amazon DocumentDB Elastic Clusters IAM actions, resources and condition keys (`docdb-elastic`)

## Signature / Usage

Use `docdb-elastic:<Action>` in the `Action` element of an IAM policy. The tables below list the actions, resource types, condition keys and API operations of `docdb-elastic` from the Service Authorization Reference.

Snippet taken from https://docs.aws.amazon.com/documentdb/latest/devguide/docdb-managed-policies.html (lines 461-485 of its Markdown twin https://docs.aws.amazon.com/documentdb/latest/devguide/docdb-managed-policies.md, retrieved 2026-12-24, verbatim: a policy example from the service's own documentation):

```json
{
   "Version":"2012-10-17",
   "Statement": [
      {
         "Effect": "Allow",
         "Action": [
            "docdb-elastic:ListClusters",
            "docdb-elastic:GetCluster",
            "docdb-elastic:ListClusterSnapshots",
            "docdb-elastic:GetClusterSnapshot",
            "docdb-elastic:ListTagsForResource"
         ],
         "Resource": "*"
      },
      {
         "Effect": "Allow",
         "Action": [
            "cloudwatch:GetMetricData",
            "cloudwatch:ListMetrics",
            "cloudwatch:GetMetricStatistics"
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
| `docdb-elastic:ApplyPendingMaintenanceAction` | Grants permission to apply pending maintenance actions on Amazon DocDB-Elastic cluster | Write | cluster\* | `aws:ResourceTag/${TagKey}` |
| `docdb-elastic:CopyClusterSnapshot` | Grants permission to copy a new Amazon DocDB-Elastic cluster snapshot | Write | cluster-snapshot\* | `aws:RequestTag/${TagKey}`, `aws:ResourceTag/${TagKey}`, `aws:TagKeys` |
| `docdb-elastic:CreateCluster` | Grants permission to create a new Amazon DocDB-Elastic cluster | Write | not listed | `aws:RequestTag/${TagKey}`, `aws:TagKeys` |
| `docdb-elastic:CreateClusterSnapshot` | Grants permission to create a new Amazon DocDB-Elastic cluster snapshot | Write | cluster\*, cluster-snapshot\* | `aws:RequestTag/${TagKey}`, `aws:ResourceTag/${TagKey}`, `aws:TagKeys` |
| `docdb-elastic:DeleteCluster` | Grants permission to delete a cluster | Write | cluster\* | `aws:ResourceTag/${TagKey}` |
| `docdb-elastic:DeleteClusterSnapshot` | Grants permission to delete a cluster snapshot | Write | cluster-snapshot\* | `aws:ResourceTag/${TagKey}` |
| `docdb-elastic:GetCluster` | Grants permission to view details about a cluster | Read | cluster\* | `aws:ResourceTag/${TagKey}` |
| `docdb-elastic:GetClusterSnapshot` | Grants permission to view details about a cluster snapshot | Read | cluster-snapshot\* | `aws:ResourceTag/${TagKey}` |
| `docdb-elastic:GetPendingMaintenanceAction` | Grants permission to view details about pending maintenance actions on Amazon DocDB-Elastic cluster | Read | cluster\* | `aws:ResourceTag/${TagKey}` |
| `docdb-elastic:ListClusterSnapshots` | Grants permission to list the cluster snapshots in your account | List | not listed | not listed |
| `docdb-elastic:ListClusters` | Grants permission to list the clusters in your account | List | not listed | not listed |
| `docdb-elastic:ListPendingMaintenanceActions` | Grants permission to list details about pending maintenance actions on any Amazon DocDB-Elastic cluster | List | not listed | `aws:ResourceTag/${TagKey}` |
| `docdb-elastic:ListTagsForResource` | Grants permission to lists tag for an DocumentDB Elastic resource | List | cluster, cluster-snapshot | `aws:ResourceTag/${TagKey}` |
| `docdb-elastic:RestoreClusterFromSnapshot` | Grants permission to restore cluster from a Amazon DocDB-Elastic cluster snapshot | Write | cluster\*, cluster-snapshot\* | `aws:RequestTag/${TagKey}`, `aws:ResourceTag/${TagKey}`, `aws:TagKeys` |
| `docdb-elastic:StartCluster` | Grants permission to start a stopped Amazon DocDB-Elastic cluster | Write | cluster\* | `aws:ResourceTag/${TagKey}` |
| `docdb-elastic:StopCluster` | Grants permission to stop an existing Amazon DocDB-Elastic cluster | Write | cluster\* | `aws:ResourceTag/${TagKey}` |
| `docdb-elastic:TagResource` | Grants permission to tag an DocumentDB Elastic resource | Tagging, Write | cluster, cluster-snapshot | `aws:RequestTag/${TagKey}`, `aws:ResourceTag/${TagKey}`, `aws:TagKeys` |
| `docdb-elastic:UntagResource` | Grants permission to untag a DocumentDB Elastic resource | Tagging, Write | cluster, cluster-snapshot | `aws:ResourceTag/${TagKey}`, `aws:TagKeys` |
| `docdb-elastic:UpdateCluster` | Grants permission to modify a cluster | Write | cluster\* | `aws:ResourceTag/${TagKey}` |

### Resource types

| Resource type | ARN | Condition keys |
|---|---|---|
| `cluster` | `arn:${Partition}:docdb-elastic:${Region}:${Account}:cluster/${ResourceId}` | `aws:ResourceTag/${TagKey}` |
| `cluster-snapshot` | `arn:${Partition}:docdb-elastic:${Region}:${Account}:cluster-snapshot/${ResourceId}` | `aws:ResourceTag/${TagKey}` |

### Condition keys

| Condition key | Description | Type |
|---|---|---|
| `aws:RequestTag/${TagKey}` | Filters access by the set of tag key-value pairs in the request | String |
| `aws:ResourceTag/${TagKey}` | Filters access by the set of tag key-value pairs attached to the resource | String |
| `aws:TagKeys` | Filters access by the set of tag keys in the request | ArrayOfString |

### API operations and the actions they authorize

| Operation | SDK client | IAM actions |
|---|---|---|
| `ApplyPendingMaintenanceAction` | not listed | `docdb-elastic:ApplyPendingMaintenanceAction` |
| `CopyClusterSnapshot` | not listed | `docdb-elastic:CopyClusterSnapshot`, `docdb-elastic:CreateClusterSnapshot`, `docdb-elastic:TagResource` |
| `CreateCluster` | not listed | `docdb-elastic:CreateCluster`, `docdb-elastic:TagResource` |
| `CreateClusterSnapshot` | not listed | `docdb-elastic:CreateClusterSnapshot`, `docdb-elastic:TagResource` |
| `DeleteCluster` | not listed | `docdb-elastic:DeleteCluster` |
| `DeleteClusterSnapshot` | not listed | `docdb-elastic:DeleteClusterSnapshot` |
| `GetCluster` | not listed | `docdb-elastic:GetCluster` |
| `GetClusterSnapshot` | not listed | `docdb-elastic:GetClusterSnapshot` |
| `GetPendingMaintenanceAction` | not listed | `docdb-elastic:GetPendingMaintenanceAction` |
| `ListClusterSnapshots` | not listed | `docdb-elastic:ListClusterSnapshots` |
| `ListClusters` | not listed | `docdb-elastic:ListClusters` |
| `ListPendingMaintenanceActions` | not listed | `docdb-elastic:ListPendingMaintenanceActions` |
| `ListTagsForResource` | not listed | `docdb-elastic:ListTagsForResource` |
| `RestoreClusterFromSnapshot` | not listed | `docdb-elastic:CreateCluster`, `docdb-elastic:RestoreClusterFromSnapshot`, `docdb-elastic:TagResource` |
| `StartCluster` | not listed | `docdb-elastic:StartCluster` |
| `StopCluster` | not listed | `docdb-elastic:StopCluster` |
| `TagResource` | not listed | `docdb-elastic:TagResource` |
| `UntagResource` | not listed | `docdb-elastic:UntagResource` |
| `UpdateCluster` | not listed | `docdb-elastic:UpdateCluster` |

## Notes

- Source: https://docs.aws.amazon.com/service-authorization/latest/reference/list_docdb-elastic.html (Service Authorization Reference, retrieved 2026-12-23 as the Markdown twin https://docs.aws.amazon.com/service-authorization/latest/reference/full.md; CC BY-SA 4.0). All names, descriptions, access levels, ARN formats, condition-key types and the operation-to-action mapping are as written there. "not listed" means the documentation has no value.
- Source: https://docs.aws.amazon.com/documentdb/latest/devguide/docdb-managed-policies.html (retrieved 2026-12-24 as the Markdown twin https://docs.aws.amazon.com/documentdb/latest/devguide/docdb-managed-policies.md). The policy example in Signature / Usage is copied from this page of the service's own documentation (code in the AWS documentation: MIT-0).
- Not published: none. The Service Authorization Reference JSON (used only for a local cross-check, not published) lists nothing for this prefix that the documentation page lacks.

## Related

- [README](README.md)
