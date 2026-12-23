---
source: https://docs.aws.amazon.com/service-authorization/latest/reference/list_memorydb.html
---

# Amazon MemoryDB IAM actions, resources and condition keys (`memorydb`)

## Signature / Usage

Use `memorydb:<Action>` in the `Action` element of an IAM policy. The tables below list the actions, resource types, condition keys and API operations of `memorydb` from the Service Authorization Reference.

Snippet taken from https://docs.aws.amazon.com/memorydb/latest/devguide/iam.identitybasedpolicies.html (lines 127-138 of its Markdown twin https://docs.aws.amazon.com/memorydb/latest/devguide/iam.identitybasedpolicies.md, retrieved 2026-12-24, verbatim: a policy example from the service's own documentation):

```json
{
   "Version":"2012-10-17",
   "Statement":[{
      "Sid": "MemDBUnrestricted",
      "Effect":"Allow",
      "Action": [
          "memorydb:Describe*",
          "memorydb:List*"],
      "Resource":"*"
      }
   ]
}
```

## Options / Props

### Actions

| Action | Description | Access level | Resource types (*required) | Condition keys |
|---|---|---|---|---|
| `memorydb:BatchUpdateCluster` | Grants permissions to apply service updates | Write | cluster\* | `aws:ResourceTag/${TagKey}` |
| `memorydb:Connect` | Allows an IAM user or role to connect as a specified MemoryDB user to a node in a cluster | Write | cluster\*, user\* | `aws:ResourceTag/${TagKey}` |
| `memorydb:CopySnapshot` | Grants permissions to make a copy of an existing snapshot | Write | snapshot\* | `aws:RequestTag/${TagKey}`, `aws:ResourceTag/${TagKey}`, `aws:TagKeys` |
| `memorydb:CreateAcl` | Grants permissions to create a new access control list | Write | user\* | `aws:RequestTag/${TagKey}`, `aws:ResourceTag/${TagKey}`, `aws:TagKeys` |
| `memorydb:CreateCluster` | Grants permissions to create a cluster | Write | acl\*, multiregioncluster, parametergroup\*, snapshot, subnetgroup\* | `aws:RequestTag/${TagKey}`, `aws:ResourceTag/${TagKey}`, `aws:TagKeys`, `memorydb:TLSEnabled` |
| `memorydb:CreateMultiRegionCluster` | Grants permissions to create a Multi-Region cluster | Write | multiregionparametergroup\* | `aws:RequestTag/${TagKey}`, `aws:ResourceTag/${TagKey}`, `aws:TagKeys`, `memorydb:TLSEnabled` |
| `memorydb:CreateParameterGroup` | Grants permissions to create a new parameter group | Write | not listed | `aws:RequestTag/${TagKey}`, `aws:TagKeys` |
| `memorydb:CreateSnapshot` | Grants permissions to create a backup of a cluster at the current point in time | Write | cluster\* | `aws:RequestTag/${TagKey}`, `aws:ResourceTag/${TagKey}`, `aws:TagKeys` |
| `memorydb:CreateSubnetGroup` | Grants permissions to create a new subnet group | Write | not listed | `aws:RequestTag/${TagKey}`, `aws:TagKeys` |
| `memorydb:CreateUser` | Grants permissions to create a new user | Write | not listed | `aws:RequestTag/${TagKey}`, `aws:TagKeys`, `memorydb:UserAuthenticationMode` |
| `memorydb:DeleteAcl` | Grants permissions to delete an access control list | Write | acl\* | `aws:ResourceTag/${TagKey}` |
| `memorydb:DeleteCluster` | Grants permissions to delete a previously provisioned cluster | Write | cluster\*, multiregioncluster, snapshot | `aws:ResourceTag/${TagKey}`, `memorydb:TLSEnabled` |
| `memorydb:DeleteMultiRegionCluster` | Grants permissions to delete a Multi-Region cluster | Write | multiregioncluster\* | `aws:ResourceTag/${TagKey}`, `memorydb:TLSEnabled` |
| `memorydb:DeleteParameterGroup` | Grants permissions to delete a parameter group | Write | parametergroup\* | `aws:ResourceTag/${TagKey}` |
| `memorydb:DeleteSnapshot` | Grants permissions to delete a snapshot | Write | snapshot\* | `aws:ResourceTag/${TagKey}` |
| `memorydb:DeleteSubnetGroup` | Grants permissions to delete a subnet group | Write | subnetgroup\* | `aws:ResourceTag/${TagKey}` |
| `memorydb:DeleteUser` | Grants permissions to delete a user | Write | user\* | `aws:ResourceTag/${TagKey}` |
| `memorydb:DescribeAcls` | Grants permissions to retrieve information about access control lists | Read | acl\* | `aws:ResourceTag/${TagKey}` |
| `memorydb:DescribeClusters` | Grants permissions to retrieve information about all provisioned clusters if no cluster identifier is specified, or about a specific cluster if a cluster identifier is supplied | Read | cluster\* | `aws:ResourceTag/${TagKey}` |
| `memorydb:DescribeEngineVersions` | Grants permissions to list of the available engines and their versions | Read | not listed | not listed |
| `memorydb:DescribeEvents` | Grants permissions to retrieve events related to clusters, subnet groups, and parameter groups | Read | not listed | not listed |
| `memorydb:DescribeMultiRegionClusters` | Grants permissions to retrieve information about all Multi-Region clusters if no cluster identifier is specified, or about a specific Multi-Region cluster if a cluster identifier is supplied | Read | multiregioncluster\* | `aws:ResourceTag/${TagKey}`, `memorydb:TLSEnabled` |
| `memorydb:DescribeMultiRegionParameterGroups` | Grants permissions to retrieve information about Multi-Region parameter groups | Read | multiregionparametergroup\* | not listed |
| `memorydb:DescribeMultiRegionParameters` | Grants permissions to retrieve a detailed parameter list for a particular Multi-Region parameter group | Read | multiregionparametergroup\* | not listed |
| `memorydb:DescribeParameterGroups` | Grants permissions to retrieve information about parameter groups | Read | parametergroup\* | `aws:ResourceTag/${TagKey}` |
| `memorydb:DescribeParameters` | Grants permissions to retrieve a detailed parameter list for a particular parameter group | Read | parametergroup\* | `aws:ResourceTag/${TagKey}` |
| `memorydb:DescribeReservedNodes` | Grants permissions to retrieve reserved nodes | Read | reservednode\* | `aws:ResourceTag/${TagKey}` |
| `memorydb:DescribeReservedNodesOfferings` | Grants permissions to retrieve reserved nodes offerings | Read | not listed | not listed |
| `memorydb:DescribeServiceUpdates` | Grants permissions to retrieve details of the service updates | Read | not listed | not listed |
| `memorydb:DescribeSnapshots` | Grants permissions to retrieve information about cluster snapshots | Read | snapshot\* | `aws:ResourceTag/${TagKey}` |
| `memorydb:DescribeSubnetGroups` | Grants permissions to retrieve a list of subnet group | Read | subnetgroup\* | `aws:ResourceTag/${TagKey}` |
| `memorydb:DescribeUsers` | Grants permissions to retrieve information about users | Read | user\* | `aws:ResourceTag/${TagKey}` |
| `memorydb:FailoverShard` | Grants permissions to test automatic failover on a specified shard in a cluster | Write | cluster\* | `aws:ResourceTag/${TagKey}` |
| `memorydb:ListAllowedMultiRegionClusterUpdates` | Grants permissions to list available Multi-Region cluster updates | Read | multiregioncluster\* | `aws:ResourceTag/${TagKey}`, `memorydb:TLSEnabled` |
| `memorydb:ListAllowedNodeTypeUpdates` | Grants permissions to list available node type updates | Read | cluster\* | `aws:ResourceTag/${TagKey}` |
| `memorydb:ListTags` | Grants permissions to list cost allocation tags | Read | acl, cluster, multiregioncluster, parametergroup, snapshot, subnetgroup, user | `aws:ResourceTag/${TagKey}`, `memorydb:TLSEnabled` |
| `memorydb:PurchaseReservedNodesOffering` | Grants permissions to purchase a new reserved node | Write | reservednode\* | `aws:RequestTag/${TagKey}`, `aws:ResourceTag/${TagKey}`, `aws:TagKeys` |
| `memorydb:ResetParameterGroup` | Grants permissions to modify the parameters of a parameter group to the engine or system default value | Write | parametergroup\* | `aws:ResourceTag/${TagKey}` |
| `memorydb:TagResource` | Grants permissions to add up to 10 cost allocation tags to the named resource | Tagging, Write | acl, cluster, multiregioncluster, parametergroup, reservednode, snapshot, subnetgroup, user | `aws:RequestTag/${TagKey}`, `aws:ResourceTag/${TagKey}`, `aws:TagKeys`, `memorydb:TLSEnabled` |
| `memorydb:UntagResource` | Grants permissions to remove the tags identified by the TagKeys list from a resource | Tagging, Write | acl, cluster, multiregioncluster, parametergroup, snapshot, subnetgroup, user | `aws:ResourceTag/${TagKey}`, `aws:TagKeys`, `memorydb:TLSEnabled` |
| `memorydb:UpdateAcl` | Grants permissions to update an access control list | Write | acl\*, user\* | `aws:ResourceTag/${TagKey}` |
| `memorydb:UpdateCluster` | Grants permissions to update the settings for a cluster | Write | acl, cluster\*, parametergroup | `aws:ResourceTag/${TagKey}` |
| `memorydb:UpdateMultiRegionCluster` | Grants permissions to update the settings for a Multi-Region cluster | Write | multiregioncluster\*, multiregionparametergroup | `aws:ResourceTag/${TagKey}`, `memorydb:TLSEnabled` |
| `memorydb:UpdateParameterGroup` | Grants permissions to update parameters in a parameter group | Write | parametergroup\* | `aws:ResourceTag/${TagKey}` |
| `memorydb:UpdateSubnetGroup` | Grants permissions to update a subnet group | Write | subnetgroup\* | `aws:ResourceTag/${TagKey}` |
| `memorydb:UpdateUser` | Grants permissions to update a user | Write | user\* | `aws:ResourceTag/${TagKey}`, `memorydb:UserAuthenticationMode` |
| `memorydb:PauseMultiRegionClusterReplication` | Grants permission to pause replication for a Multi-Region cluster | Write | multiregioncluster\* | `aws:ResourceTag/${TagKey}`, `memorydb:TLSEnabled` |

### Resource types

| Resource type | ARN | Condition keys |
|---|---|---|
| `acl` | `arn:${Partition}:memorydb:${Region}:${Account}:acl/${AclName}` | `aws:ResourceTag/${TagKey}` |
| `cluster` | `arn:${Partition}:memorydb:${Region}:${Account}:cluster/${ClusterName}` | `aws:ResourceTag/${TagKey}` |
| `multiregioncluster` | `arn:${Partition}:memorydb::${Account}:multiregioncluster/${ClusterName}` | `aws:ResourceTag/${TagKey}`, `memorydb:TLSEnabled` |
| `multiregionparametergroup` | `arn:${Partition}:memorydb::${Account}:multiregionparametergroup/${MultiRegionParameterGroupName}` | not listed |
| `parametergroup` | `arn:${Partition}:memorydb:${Region}:${Account}:parametergroup/${ParameterGroupName}` | `aws:ResourceTag/${TagKey}` |
| `reservednode` | `arn:${Partition}:memorydb:${Region}:${Account}:reservednode/${ReservationID}` | `aws:ResourceTag/${TagKey}` |
| `snapshot` | `arn:${Partition}:memorydb:${Region}:${Account}:snapshot/${SnapshotName}` | `aws:ResourceTag/${TagKey}` |
| `subnetgroup` | `arn:${Partition}:memorydb:${Region}:${Account}:subnetgroup/${SubnetGroupName}` | `aws:ResourceTag/${TagKey}` |
| `user` | `arn:${Partition}:memorydb:${Region}:${Account}:user/${UserName}` | `aws:ResourceTag/${TagKey}` |

### Condition keys

| Condition key | Description | Type |
|---|---|---|
| `aws:RequestTag/${TagKey}` | Filters actions based on the tags that are passed in the request | String |
| `aws:ResourceTag/${TagKey}` | Filters actions based on the tags associated with the resource | String |
| `aws:TagKeys` | Filters actions based on the tag keys that are passed in the request | ArrayOfString |
| `memorydb:TLSEnabled` | Filters access by the TLSEnabled parameter present in the request or defaults to true value if parameter is not present | Bool |
| `memorydb:UserAuthenticationMode` | Filters access by the UserAuthenticationMode.Type parameter in the request | String |

### API operations and the actions they authorize

| Operation | SDK client | IAM actions |
|---|---|---|
| `BatchUpdateCluster` | not listed | `memorydb:BatchUpdateCluster` |
| `CopySnapshot` | not listed | `memorydb:CopySnapshot`, `memorydb:TagResource` |
| `CreateACL` | not listed | `memorydb:CreateAcl`, `memorydb:TagResource` |
| `CreateCluster` | not listed | `memorydb:CreateCluster`, `memorydb:TagResource` |
| `CreateMultiRegionCluster` | not listed | `memorydb:CreateMultiRegionCluster`, `memorydb:TagResource` |
| `CreateParameterGroup` | not listed | `memorydb:CreateParameterGroup`, `memorydb:TagResource` |
| `CreateSnapshot` | not listed | `memorydb:CreateSnapshot`, `memorydb:TagResource` |
| `CreateSubnetGroup` | not listed | `memorydb:CreateSubnetGroup`, `memorydb:TagResource` |
| `CreateUser` | not listed | `memorydb:CreateUser`, `memorydb:TagResource` |
| `DeleteACL` | not listed | `memorydb:DeleteAcl` |
| `DeleteCluster` | not listed | `memorydb:CreateSnapshot`, `memorydb:DeleteCluster` |
| `DeleteMultiRegionCluster` | not listed | `memorydb:DeleteMultiRegionCluster` |
| `DeleteParameterGroup` | not listed | `memorydb:DeleteParameterGroup` |
| `DeleteSnapshot` | not listed | `memorydb:DeleteSnapshot` |
| `DeleteSubnetGroup` | not listed | `memorydb:DeleteSubnetGroup` |
| `DeleteUser` | not listed | `memorydb:DeleteUser` |
| `DescribeACLs` | not listed | `memorydb:DescribeAcls` |
| `DescribeClusters` | not listed | `memorydb:DescribeClusters` |
| `DescribeEngineVersions` | not listed | `memorydb:DescribeEngineVersions` |
| `DescribeEvents` | not listed | `memorydb:DescribeEvents` |
| `DescribeMultiRegionClusters` | not listed | `memorydb:DescribeMultiRegionClusters` |
| `DescribeMultiRegionParameterGroups` | not listed | `memorydb:DescribeMultiRegionParameterGroups` |
| `DescribeMultiRegionParameters` | not listed | `memorydb:DescribeMultiRegionParameters` |
| `DescribeParameterGroups` | not listed | `memorydb:DescribeParameterGroups` |
| `DescribeParameters` | not listed | `memorydb:DescribeParameters` |
| `DescribeReservedNodes` | not listed | `memorydb:DescribeReservedNodes` |
| `DescribeReservedNodesOfferings` | not listed | `memorydb:DescribeReservedNodesOfferings` |
| `DescribeServiceUpdates` | not listed | `memorydb:DescribeServiceUpdates` |
| `DescribeSnapshots` | not listed | `memorydb:DescribeSnapshots` |
| `DescribeSubnetGroups` | not listed | `memorydb:DescribeSubnetGroups` |
| `DescribeUsers` | not listed | `memorydb:DescribeUsers` |
| `FailoverShard` | not listed | `memorydb:FailoverShard` |
| `ListAllowedMultiRegionClusterUpdates` | not listed | `memorydb:ListAllowedMultiRegionClusterUpdates` |
| `ListAllowedNodeTypeUpdates` | not listed | `memorydb:ListAllowedNodeTypeUpdates` |
| `ListTags` | not listed | `memorydb:ListTags` |
| `PurchaseReservedNodesOffering` | not listed | `memorydb:PurchaseReservedNodesOffering`, `memorydb:TagResource` |
| `ResetParameterGroup` | not listed | `memorydb:ResetParameterGroup` |
| `TagResource` | not listed | `memorydb:TagResource` |
| `UntagResource` | not listed | `memorydb:UntagResource` |
| `UpdateACL` | not listed | `memorydb:UpdateAcl` |
| `UpdateCluster` | not listed | `memorydb:UpdateCluster` |
| `UpdateMultiRegionCluster` | not listed | `memorydb:UpdateMultiRegionCluster` |
| `UpdateParameterGroup` | not listed | `memorydb:UpdateParameterGroup` |
| `UpdateSubnetGroup` | not listed | `memorydb:UpdateSubnetGroup` |
| `UpdateUser` | not listed | `memorydb:UpdateUser` |

## Notes

- Source: https://docs.aws.amazon.com/service-authorization/latest/reference/list_memorydb.html (Service Authorization Reference, retrieved 2026-12-23 as the Markdown twin https://docs.aws.amazon.com/service-authorization/latest/reference/full.md; CC BY-SA 4.0). All names, descriptions, access levels, ARN formats, condition-key types and the operation-to-action mapping are as written there. "not listed" means the documentation has no value.
- Source: https://docs.aws.amazon.com/memorydb/latest/devguide/iam.identitybasedpolicies.html (retrieved 2026-12-24 as the Markdown twin https://docs.aws.amazon.com/memorydb/latest/devguide/iam.identitybasedpolicies.md). The policy example in Signature / Usage is copied from this page of the service's own documentation (code in the AWS documentation: MIT-0).
- Not published: none. The Service Authorization Reference JSON (used only for a local cross-check, not published) lists nothing for this prefix that the documentation page lacks.

## Related

- [README](README.md)
