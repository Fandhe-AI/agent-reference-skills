---
source: https://docs.aws.amazon.com/service-authorization/latest/reference/list_dax.html
---

# Amazon DynamoDB Accelerator (DAX) IAM actions, resources and condition keys (`dax`)

## Signature / Usage

Use `dax:<Action>` in the `Action` element of an IAM policy. The tables below list the actions, resource types, condition keys and API operations of `dax` from the Service Authorization Reference.

Snippet taken from https://docs.aws.amazon.com/amazondynamodb/latest/developerguide/DAX.cross-account-access.html (lines 136-155 of its Markdown twin https://docs.aws.amazon.com/amazondynamodb/latest/developerguide/DAX.cross-account-access.md, retrieved 2026-12-24, verbatim except for the placeholder braces removed as noted below: a policy example from the service's own documentation):

Adapted (not in the official docs): the Markdown twin wraps 3 placeholder values in this policy in double curly braces (`{{...}}`); the braces are removed and only the values are kept.

```json
   {
       "Version":"2012-10-17",
       "Statement": [
           {
               "Effect": "Allow",
               "Action": [
                   "dax:GetItem",
                   "dax:BatchGetItem",
                   "dax:Query",
                   "dax:Scan",
                   "dax:PutItem",
                   "dax:UpdateItem",
                   "dax:DeleteItem",
                   "dax:BatchWriteItem",
                   "dax:ConditionCheckItem"
               ],
               "Resource": "arn:aws:dax:us-east-1:111122223333:cache/dax-cluster-name"
           }
       ]
   }
```

## Options / Props

### Actions

| Action | Description | Access level | Resource types (*required) | Condition keys |
|---|---|---|---|---|
| `dax:BatchGetItem` | Grants permission to return the attributes of one or more items from one or more tables | Read | application\* | not listed |
| `dax:BatchWriteItem` | Grants permission to put or delete multiple items in one or more tables | Write | application\* | not listed |
| `dax:ConditionCheckItem` | Grants permission to the ConditionCheckItem operation that checks the existence of a set of attributes for the item with the given primary key | Read | application\* | not listed |
| `dax:CreateCluster` | Grants permission to create a DAX cluster | Write | application\* | not listed |
| `dax:CreateParameterGroup` | Grants permission to create a parameter group | Write | not listed | not listed |
| `dax:CreateSubnetGroup` | Grants permission to create a subnet group | Write | not listed | not listed |
| `dax:DecreaseReplicationFactor` | Grants permission to remove one or more nodes from a DAX cluster | Write | application\* | not listed |
| `dax:DeleteCluster` | Grants permission to delete a previously provisioned DAX cluster | Write | application\* | not listed |
| `dax:DeleteItem` | Grants permission to delete a single item in a table by primary key | Write | application\* | `dax:EnclosingOperation` |
| `dax:DeleteParameterGroup` | Grants permission to delete the specified parameter group | Write | not listed | not listed |
| `dax:DeleteSubnetGroup` | Grants permission to delete a subnet group | Write | not listed | not listed |
| `dax:DescribeClusters` | Grants permission to return information about all provisioned DAX clusters | List | application | not listed |
| `dax:DescribeDefaultParameters` | Grants permission to return the default system parameter information for DAX | List | not listed | not listed |
| `dax:DescribeEvents` | Grants permission to return events related to DAX clusters and parameter groups | List | not listed | not listed |
| `dax:DescribeParameterGroups` | Grants permission to return a list of parameter group descriptions | List | not listed | not listed |
| `dax:DescribeParameters` | Grants permission to return the detailed parameter list for a particular parameter group | Read | not listed | not listed |
| `dax:DescribeSubnetGroups` | Grants permission to return a list of subnet group descriptions | List | not listed | not listed |
| `dax:GetItem` | Grants permission to the GetItem operation that returns a set of attributes for the item with the given primary key | Read | application\* | `dax:EnclosingOperation` |
| `dax:IncreaseReplicationFactor` | Grants permission to add one or more nodes to a DAX cluster | Write | application\* | not listed |
| `dax:ListTags` | Grants permission to return a list all of the tags for a DAX cluster | Read | application\* | not listed |
| `dax:PutItem` | Grants permission to create a new item, or replace an old item with a new item | Write | application\* | `dax:EnclosingOperation` |
| `dax:Query` | Grants permission to use the primary key of a table or a secondary index to directly access items from that table or index | Read | application\* | not listed |
| `dax:RebootNode` | Grants permission to reboot a single node of a DAX cluster | Write | application\* | not listed |
| `dax:Scan` | Grants permission to return one or more items and item attributes by accessing every item in a table or a secondary index | Read | application\* | not listed |
| `dax:TagResource` | Grants permission to associate a set of tags with a DAX resource | Tagging, Write | application\* | not listed |
| `dax:UntagResource` | Grants permission to remove the association of tags from a DAX resource | Tagging, Write | application\* | not listed |
| `dax:UpdateCluster` | Grants permission to modify the settings for a DAX cluster | Write | application\* | not listed |
| `dax:UpdateItem` | Grants permission to edit an existing item's attributes, or adds a new item to the table if it does not already exist | Write | application\* | `dax:EnclosingOperation` |
| `dax:UpdateParameterGroup` | Grants permission to modify the parameters of a parameter group | Write | not listed | not listed |
| `dax:UpdateSubnetGroup` | Grants permission to modify an existing subnet group | Write | not listed | not listed |

### Resource types

| Resource type | ARN | Condition keys |
|---|---|---|
| `application` | `arn:${Partition}:dax:${Region}:${Account}:cache/${ClusterName}` | not listed |

### Condition keys

| Condition key | Description | Type |
|---|---|---|
| `dax:EnclosingOperation` | Used to block Transactions APIs calls and allow the non-Transaction APIs calls and vice-versa | String |

### API operations and the actions they authorize

| Operation | SDK client | IAM actions |
|---|---|---|
| `CreateCluster` | not listed | `dax:CreateCluster`, `dax:TagResource`, `iam:PassRole` |
| `CreateParameterGroup` | not listed | `dax:CreateParameterGroup` |
| `CreateSubnetGroup` | not listed | `dax:CreateSubnetGroup` |
| `DecreaseReplicationFactor` | not listed | `dax:DecreaseReplicationFactor` |
| `DeleteCluster` | not listed | `dax:DeleteCluster` |
| `DeleteParameterGroup` | not listed | `dax:DeleteParameterGroup` |
| `DeleteSubnetGroup` | not listed | `dax:DeleteSubnetGroup` |
| `DescribeClusters` | not listed | `dax:DescribeClusters` |
| `DescribeDefaultParameters` | not listed | `dax:DescribeDefaultParameters` |
| `DescribeEvents` | not listed | `dax:DescribeEvents` |
| `DescribeParameterGroups` | not listed | `dax:DescribeParameterGroups` |
| `DescribeParameters` | not listed | `dax:DescribeParameters` |
| `DescribeSubnetGroups` | not listed | `dax:DescribeSubnetGroups` |
| `IncreaseReplicationFactor` | not listed | `dax:IncreaseReplicationFactor` |
| `ListTags` | not listed | `dax:ListTags` |
| `RebootNode` | not listed | `dax:RebootNode` |
| `TagResource` | not listed | `dax:TagResource` |
| `UntagResource` | not listed | `dax:UntagResource` |
| `UpdateCluster` | not listed | `dax:UpdateCluster` |
| `UpdateParameterGroup` | not listed | `dax:UpdateParameterGroup` |
| `UpdateSubnetGroup` | not listed | `dax:UpdateSubnetGroup` |

## Notes

- Source: https://docs.aws.amazon.com/service-authorization/latest/reference/list_dax.html (Service Authorization Reference, retrieved 2026-12-23 as the Markdown twin https://docs.aws.amazon.com/service-authorization/latest/reference/full.md; CC BY-SA 4.0). All names, descriptions, access levels, ARN formats, condition-key types and the operation-to-action mapping are as written there. "not listed" means the documentation has no value.
- Source: https://docs.aws.amazon.com/amazondynamodb/latest/developerguide/DAX.cross-account-access.html (retrieved 2026-12-24 as the Markdown twin https://docs.aws.amazon.com/amazondynamodb/latest/developerguide/DAX.cross-account-access.md). The policy example in Signature / Usage is copied from this page of the service's own documentation with the change described in the next line (code in the AWS documentation: MIT-0).
- Adapted from the official docs: in lines 136-155 the Markdown twin wraps 3 placeholder values of the policy example in double curly braces (for example `{{us-east-1}}`); only the braces were removed, leaving the values unchanged.
- Not published: none. The Service Authorization Reference JSON (used only for a local cross-check, not published) lists nothing for this prefix that the documentation page lacks.

## Related

- [README](README.md)
