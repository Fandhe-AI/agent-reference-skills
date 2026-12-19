---
source: https://docs.aws.amazon.com/service-authorization/latest/reference/list_keyspaces.html
---

# Amazon Keyspaces (for Apache Cassandra) IAM actions, resources and condition keys (`cassandra`)

## Signature / Usage

Use `cassandra:<Action>` in the `Action` element of an IAM policy. The tables below list the actions, resource types, condition keys and API operations of `cassandra` from the Service Authorization Reference.

Snippet taken from https://docs.aws.amazon.com/keyspaces/latest/devguide/security_iam_id-based-policy-examples.html (lines 97-110 of its Markdown twin https://docs.aws.amazon.com/keyspaces/latest/devguide/security_iam_id-based-policy-examples.md, retrieved 2026-12-01, verbatim except for the placeholder braces removed as noted below: a policy example from the service's own documentation):

Adapted (not in the official docs): the Markdown twin wraps 2 placeholder values in this policy in double curly braces (`{{...}}`); the braces are removed and only the values are kept.

```json
{
   "Version":"2012-10-17",
   "Statement":[
      {
         "Effect":"Allow",
         "Action":[
            "cassandra:Select"
         ],
         "Resource":[
            "arn:aws:cassandra:us-east-1:111122223333:/keyspace/system*"
         ]
      }
   ]
}
```

## Options / Props

### Actions

| Action | Description | Access level | Resource types (*required) | Condition keys |
|---|---|---|---|---|
| `cassandra:Alter` | Grants permission to alter a keyspace or table | Write | keyspace, table | `aws:RequestTag/${TagKey}`, `aws:ResourceTag/${TagKey}`, `aws:TagKeys` |
| `cassandra:AlterMultiRegionResource` | Grants permission to alter a multiregion keyspace or table | Write | keyspace, table | `aws:RequestTag/${TagKey}`, `aws:ResourceTag/${TagKey}`, `aws:TagKeys` |
| `cassandra:Create` | Grants permission to create a keyspace or table | Write | keyspace, table | `aws:RequestTag/${TagKey}`, `aws:ResourceTag/${TagKey}`, `aws:TagKeys` |
| `cassandra:CreateMultiRegionResource` | Grants permission to create a multiregion keyspace or table | Write | keyspace, table | `aws:RequestTag/${TagKey}`, `aws:ResourceTag/${TagKey}`, `aws:TagKeys` |
| `cassandra:Drop` | Grants permission to drop a keyspace or table | Write | keyspace, table | `aws:ResourceTag/${TagKey}` |
| `cassandra:DropMultiRegionResource` | Grants permission to drop a multiregion keyspace or table | Write | keyspace, table | `aws:ResourceTag/${TagKey}` |
| `cassandra:GetRecords` | Grants permission to retrieve the CDC stream records from a given shard | Read | stream\* | `aws:ResourceTag/${TagKey}` |
| `cassandra:GetShardIterator` | Grants permission to return a shard iterator | Read | stream\* | `aws:ResourceTag/${TagKey}` |
| `cassandra:GetStream` | Grants permission to return information about a CDC stream, including the composition of its shards | Read | stream\* | `aws:ResourceTag/${TagKey}` |
| `cassandra:ListStreams` | Grants permission to return an array of CDC stream ARNs associated with the current account and endpoint | List | not listed | not listed |
| `cassandra:Modify` | Grants permission to INSERT, UPDATE or DELETE data in a table | Write | table\* | `aws:ResourceTag/${TagKey}` |
| `cassandra:ModifyMultiRegionResource` | Grants permission to INSERT, UPDATE or DELETE data in a multiregion table | Write | table\* | `aws:ResourceTag/${TagKey}` |
| `cassandra:Restore` | Grants permission to restore table from a backup | Write | table\* | `aws:ResourceTag/${TagKey}` |
| `cassandra:RestoreMultiRegionTable` | Grants permission to restore multiregion table from a backup | Write | table\* | `aws:ResourceTag/${TagKey}` |
| `cassandra:Select` | Grants permission to SELECT data from a table | Read | table\* | `aws:ResourceTag/${TagKey}` |
| `cassandra:SelectMultiRegionResource` | Grants permission to SELECT data from a multiregion table | Read | table\* | `aws:ResourceTag/${TagKey}` |
| `cassandra:TagMultiRegionResource` | Grants permission to tag a multiregion keyspace or table | Tagging, Write | keyspace, table | `aws:RequestTag/${TagKey}`, `aws:ResourceTag/${TagKey}`, `aws:TagKeys` |
| `cassandra:TagResource` | Grants permission to tag a keyspace, table, or stream | Tagging, Write | keyspace, stream, table | `aws:RequestTag/${TagKey}`, `aws:ResourceTag/${TagKey}`, `aws:TagKeys` |
| `cassandra:UnTagMultiRegionResource` | Grants permission to untag a multiregion keyspace or table | Tagging, Write | keyspace, table | `aws:ResourceTag/${TagKey}`, `aws:TagKeys` |
| `cassandra:UntagResource` | Grants permission to untag a keyspace, table or stream | Tagging, Write | keyspace, stream, table | `aws:ResourceTag/${TagKey}`, `aws:TagKeys` |
| `cassandra:UpdatePartitioner` | Grants permission to UPDATE the partitioner in a system table | Write | table\* | `aws:ResourceTag/${TagKey}` |

### Resource types

| Resource type | ARN | Condition keys |
|---|---|---|
| `keyspace` | `arn:${Partition}:cassandra:${Region}:${Account}:/keyspace/${KeyspaceName}/` | `aws:ResourceTag/${TagKey}` |
| `stream` | `arn:${Partition}:cassandra:${Region}:${Account}:/keyspace/${KeyspaceName}/table/${TableName}/stream/${StreamLabel}` | `aws:ResourceTag/${TagKey}` |
| `table` | `arn:${Partition}:cassandra:${Region}:${Account}:/keyspace/${KeyspaceName}/table/${TableName}` | `aws:ResourceTag/${TagKey}` |

### Condition keys

| Condition key | Description | Type |
|---|---|---|
| `aws:RequestTag/${TagKey}` | Filters actions based on the presence of tag key-value pairs in the request | String |
| `aws:ResourceTag/${TagKey}` | Filters actions based on tag key-value pairs attached to the resource | String |
| `aws:TagKeys` | Filters actions based on the presence of tag keys in the request | ArrayOfString |

### API operations and the actions they authorize

| Operation | SDK client | IAM actions |
|---|---|---|
| `CreateKeyspace` | `keyspaces` | `cassandra:Create`, `cassandra:CreateMultiRegionResource`, `cassandra:TagResource` |
| `CreateTable` | `keyspaces` | `cassandra:Create`, `cassandra:CreateMultiRegionResource`, `cassandra:TagResource` |
| `CreateType` | `keyspaces` | `cassandra:Create`, `cassandra:CreateMultiRegionResource` |
| `DeleteKeyspace` | `keyspaces` | `cassandra:Drop`, `cassandra:DropMultiRegionResource` |
| `DeleteTable` | `keyspaces` | `cassandra:Drop`, `cassandra:DropMultiRegionResource` |
| `DeleteType` | `keyspaces` | `cassandra:Drop`, `cassandra:DropMultiRegionResource` |
| `GetKeyspace` | `keyspaces` | `cassandra:Select` |
| `GetTable` | `keyspaces` | `cassandra:Select` |
| `GetTableAutoScalingSettings` | `keyspaces` | `cassandra:Select`, `cassandra:SelectMultiRegionResource`, `application-autoscaling:DescribeScalableTargets`, `application-autoscaling:DescribeScalingPolicies` |
| `GetType` | `keyspaces` | `cassandra:Select` |
| `ListKeyspaces` | `keyspaces` | `cassandra:Select` |
| `ListTables` | `keyspaces` | `cassandra:Select` |
| `ListTypes` | `keyspaces` | `cassandra:Select` |
| `RestoreTable` | `keyspaces` | `cassandra:Restore`, `cassandra:RestoreMultiRegionTable`, `cassandra:Select` |
| `TagResource` | `keyspaces` | `cassandra:Alter`, `cassandra:AlterMultiRegionResource`, `cassandra:TagMultiRegionResource`, `cassandra:TagResource` |
| `UntagResource` | `keyspaces` | `cassandra:Alter`, `cassandra:AlterMultiRegionResource`, `cassandra:UnTagMultiRegionResource`, `cassandra:UntagResource` |
| `UpdateKeyspace` | `keyspaces` | `cassandra:Alter`, `cassandra:AlterMultiRegionResource`, `cassandra:Create`, `cassandra:CreateMultiRegionResource`, `cassandra:Modify`, `cassandra:ModifyMultiRegionResource`, `cassandra:Select`, `cassandra:SelectMultiRegionResource`, `cassandra:TagMultiRegionResource`, `cassandra:TagResource`, `application-autoscaling:DescribeScalableTargets`, `application-autoscaling:DescribeScalingPolicies`, `application-autoscaling:PutScalingPolicy`, `application-autoscaling:RegisterScalableTarget` |
| `UpdateTable` | `keyspaces` | `cassandra:Alter`, `cassandra:AlterMultiRegionResource` |
| `GetRecords` | `keyspacesstreams` | `cassandra:GetRecords` |
| `GetShardIterator` | `keyspacesstreams` | `cassandra:GetShardIterator` |
| `GetStream` | `keyspacesstreams` | `cassandra:GetStream` |
| `ListStreams` | `keyspacesstreams` | `cassandra:ListStreams` |

## Notes

- Source: https://docs.aws.amazon.com/service-authorization/latest/reference/list_keyspaces.html (Service Authorization Reference, retrieved 2026-12-01 as the Markdown twin https://docs.aws.amazon.com/service-authorization/latest/reference/full.md; CC BY-SA 4.0). All names, descriptions, access levels, ARN formats, condition-key types and the operation-to-action mapping are as written there. "not listed" means the documentation has no value.
- Source: https://docs.aws.amazon.com/keyspaces/latest/devguide/security_iam_id-based-policy-examples.html (retrieved 2026-12-01 as the Markdown twin https://docs.aws.amazon.com/keyspaces/latest/devguide/security_iam_id-based-policy-examples.md). The policy example in Signature / Usage is copied from this page of the service's own documentation with the change described in the next line (code in the AWS documentation: MIT-0).
- Adapted from the official docs: in lines 97-110 the Markdown twin wraps 2 placeholder values of the policy example in double curly braces (for example `{{us-east-1}}`); only the braces were removed, leaving the values unchanged.
- Not published: none. The Service Authorization Reference JSON (used only for a local cross-check, not published) lists nothing for this prefix that the documentation page lacks.

## Related

- [README](README.md)
