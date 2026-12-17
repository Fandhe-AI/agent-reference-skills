---
source: https://docs.aws.amazon.com/service-authorization/latest/reference/list_dynamodb.html
---

# Amazon DynamoDB IAM actions, resources and condition keys (`dynamodb`)

## Signature / Usage

Use `dynamodb:<Action>` in the `Action` element of an IAM policy. The tables below list the actions, resource types, condition keys and API operations of `dynamodb` from the Service Authorization Reference.

Snippet taken from https://docs.aws.amazon.com/IAM/latest/UserGuide/introduction_access-management.html (lines 23-30 of its Markdown twin https://docs.aws.amazon.com/IAM/latest/UserGuide/introduction_access-management.md, retrieved 2026-12-01, verbatim: a policy example from the IAM User Guide):

```json
{
  "Version":"2012-10-17",
  "Statement": {
    "Effect": "Allow",
    "Action": "dynamodb:*",
    "Resource": "arn:aws:dynamodb:us-east-2:123456789012:table/Books"
  }
}
```

## Options / Props

### Actions

| Action | Description | Access level | Resource types (*required) | Condition keys |
|---|---|---|---|---|
| `dynamodb:BatchGetItem` | Grants permission to return the attributes of one or more items from one or more tables | Read | table\* | `aws:ResourceTag/${TagKey}`, `dynamodb:Attributes`, `dynamodb:LeadingKeys`, `dynamodb:ReturnConsumedCapacity`, `dynamodb:Select` |
| `dynamodb:BatchWriteItem` | Grants permission to put or delete multiple items in one or more tables | Write | table\* | `aws:ResourceTag/${TagKey}`, `dynamodb:Attributes`, `dynamodb:LeadingKeys`, `dynamodb:ReturnConsumedCapacity` |
| `dynamodb:BulkPutItems` | Grants permission to write items into a table as part of a bulk put items operation | Write | table\* | `aws:ResourceTag/${TagKey}` |
| `dynamodb:CancelBulkOperation` | Grants permission to cancel an in-progress bulk operation | Write | bulk-operation\* | not listed |
| `dynamodb:ConditionCheckItem` | Grants permission to the ConditionCheckItem operation checks the existence of a set of attributes for the item with the given primary key | Read | table\* | `aws:ResourceTag/${TagKey}`, `dynamodb:Attributes`, `dynamodb:LeadingKeys`, `dynamodb:ReturnConsumedCapacity`, `dynamodb:ReturnValues` |
| `dynamodb:CreateBackup` | Grants permission to create a backup for an existing table | Write | table\* | `aws:ResourceTag/${TagKey}` |
| `dynamodb:CreateGlobalTable` | Grants permission to create a global table from an existing table | Write | global-table\*, table\* | `aws:ResourceTag/${TagKey}` |
| `dynamodb:CreateTable` | Grants permission to the CreateTable operation adds a new table to your account | Write | table\* | `aws:RequestTag/${TagKey}`, `aws:ResourceTag/${TagKey}`, `aws:TagKeys` |
| `dynamodb:DeleteBackup` | Grants permission to delete an existing backup of a table | Write | backup\* | not listed |
| `dynamodb:DeleteItem` | Grants permission to deletes a single item in a table by primary key | Write | table\* | `aws:ResourceTag/${TagKey}`, `dynamodb:Attributes`, `dynamodb:EnclosingOperation`, `dynamodb:LeadingKeys`, `dynamodb:ReturnConsumedCapacity`, `dynamodb:ReturnValues` |
| `dynamodb:DeleteResourcePolicy` | Grants permission to delete the resource-based policy attached to the resource | Permissions management, Write | stream\*, table\* | `aws:ResourceTag/${TagKey}` |
| `dynamodb:DeleteTable` | Grants permission to the DeleteTable operation which deletes a table and all of its items | Write | table\* | `aws:ResourceTag/${TagKey}` |
| `dynamodb:DescribeBackup` | Grants permission to describe an existing backup of a table | Read | backup\* | not listed |
| `dynamodb:DescribeBulkOperation` | Grants permission to describe an existing bulk operation | Read | bulk-operation\* | not listed |
| `dynamodb:DescribeContinuousBackups` | Grants permission to check the status of the backup restore settings on the specified table | Read | table\* | `aws:ResourceTag/${TagKey}` |
| `dynamodb:DescribeContributorInsights` | Grants permission to describe the contributor insights status and related details for a given table or global secondary index | Read | index, table\* | `aws:ResourceTag/${TagKey}` |
| `dynamodb:DescribeEndpoints` | Grants permission to return the regional endpoint information | Read | not listed | not listed |
| `dynamodb:DescribeExport` | Grants permission to describe an existing Export of a table | Read | export\* | not listed |
| `dynamodb:DescribeGlobalTable` | Grants permission to return information about the specified global table | Read | global-table\* | not listed |
| `dynamodb:DescribeGlobalTableSettings` | Grants permission to return settings information about the specified global table | Read | global-table\* | not listed |
| `dynamodb:DescribeImport` | Grants permission to describe an existing import | Read | import\* | not listed |
| `dynamodb:DescribeKinesisStreamingDestination` | Grants permission to grant permission to describe the status of Kinesis streaming and related details for a given table | Read | table\* | `aws:ResourceTag/${TagKey}` |
| `dynamodb:DescribeLimits` | Grants permission to return the current provisioned-capacity limits for your AWS account in a region, both for the region as a whole and for any one DynamoDB table that you create there | Read | not listed | not listed |
| `dynamodb:DescribeStream` | Grants permission to return information about a stream, including the current status of the stream, its Amazon Resource Name (ARN), the composition of its shards, and its corresponding DynamoDB table | Read | stream\* | `aws:ResourceTag/${TagKey}` |
| `dynamodb:DescribeTable` | Grants permission to return information about the table | Read | table\* | `aws:ResourceTag/${TagKey}` |
| `dynamodb:DescribeTableReplicaAutoScaling` | Grants permission to describe the auto scaling settings across all replicas of the global table | Read | table\* | `aws:ResourceTag/${TagKey}` |
| `dynamodb:DescribeTimeToLive` | Grants permission to give a description of the Time to Live (TTL) status on the specified table | Read | table\* | `aws:ResourceTag/${TagKey}` |
| `dynamodb:DisableKinesisStreamingDestination` | Grants permission to grant permission to stop replication from the DynamoDB table to the Kinesis data stream | Write | table\* | `aws:ResourceTag/${TagKey}` |
| `dynamodb:EnableKinesisStreamingDestination` | Grants permission to grant permission to start table data replication to the specified Kinesis data stream at a timestamp chosen during the enable workflow | Write | table\* | `aws:ResourceTag/${TagKey}` |
| `dynamodb:ExportTableToPointInTime` | Grants permission to initiate an Export of a DynamoDB table to S3 | Write | table\* | `aws:ResourceTag/${TagKey}` |
| `dynamodb:GetItem` | Grants permission to the GetItem operation that returns a set of attributes for the item with the given primary key | Read | table\* | `aws:ResourceTag/${TagKey}`, `dynamodb:Attributes`, `dynamodb:EnclosingOperation`, `dynamodb:LeadingKeys`, `dynamodb:ReturnConsumedCapacity`, `dynamodb:Select` |
| `dynamodb:GetRecords` | Grants permission to retrieve the stream records from a given shard | Read | stream\* | `aws:ResourceTag/${TagKey}` |
| `dynamodb:GetResourcePolicy` | Grants permission to view a resource-based policy for a resource | Read | stream\*, table\* | `aws:ResourceTag/${TagKey}` |
| `dynamodb:GetShardIterator` | Grants permission to return a shard iterator | Read | stream\* | `aws:ResourceTag/${TagKey}` |
| `dynamodb:ImportTable` | Grants permission to initiate an import from S3 to a DynamoDB table | Write | table\* | `aws:ResourceTag/${TagKey}` |
| `dynamodb:ListBackups` | Grants permission to list backups associated with the account and endpoint | List | not listed | not listed |
| `dynamodb:ListBulkOperations` | Grants permission to list bulk operations associated with the account and endpoint | List | not listed | not listed |
| `dynamodb:ListContributorInsights` | Grants permission to list the ContributorInsightsSummary for all tables and global secondary indexes associated with the current account and endpoint | List | not listed | not listed |
| `dynamodb:ListExports` | Grants permission to list exports associated with the account and endpoint | List | table | `aws:ResourceTag/${TagKey}` |
| `dynamodb:ListGlobalTables` | Grants permission to list all global tables that have a replica in the specified region | List | not listed | not listed |
| `dynamodb:ListImports` | Grants permission to list imports associated with the account and endpoint | List | table | `aws:ResourceTag/${TagKey}` |
| `dynamodb:ListStreams` | Grants permission to return an array of stream ARNs associated with the current account and endpoint | Read | not listed | not listed |
| `dynamodb:ListTables` | Grants permission to return an array of table names associated with the current account and endpoint | List | not listed | not listed |
| `dynamodb:ListTagsOfResource` | Grants permission to list all tags on an Amazon DynamoDB resource | Read | stream\*, table\* | `aws:ResourceTag/${TagKey}` |
| `dynamodb:PartiQLDelete` | Grants permission to delete a single item in a table by primary key | Write | table\* | `aws:ResourceTag/${TagKey}`, `dynamodb:Attributes`, `dynamodb:EnclosingOperation`, `dynamodb:LeadingKeys`, `dynamodb:ReturnValues` |
| `dynamodb:PartiQLInsert` | Grants permission to create a new item, if an item with same primary key does not exist in the table | Write | table\* | `aws:ResourceTag/${TagKey}`, `dynamodb:Attributes`, `dynamodb:EnclosingOperation`, `dynamodb:LeadingKeys` |
| `dynamodb:PartiQLSelect` | Grants permission to read a set of attributes for items from a table or index | Read | index, table\* | `aws:ResourceTag/${TagKey}`, `dynamodb:Attributes`, `dynamodb:EnclosingOperation`, `dynamodb:FullTableScan`, `dynamodb:LeadingKeys`, `dynamodb:Select` |
| `dynamodb:PartiQLUpdate` | Grants permission to edit an existing item's attributes | Write | table\* | `aws:ResourceTag/${TagKey}`, `dynamodb:Attributes`, `dynamodb:EnclosingOperation`, `dynamodb:LeadingKeys`, `dynamodb:ReturnValues` |
| `dynamodb:PutItem` | Grants permission to create a new item, or replace an old item with a new item | Write | table\* | `aws:ResourceTag/${TagKey}`, `dynamodb:Attributes`, `dynamodb:EnclosingOperation`, `dynamodb:LeadingKeys`, `dynamodb:ReturnConsumedCapacity`, `dynamodb:ReturnValues` |
| `dynamodb:PutResourcePolicy` | Grants permission to attach a resource-based policy to the resource | Permissions management, Write | stream\*, table\* | `aws:ResourceTag/${TagKey}` |
| `dynamodb:Query` | Grants permission to use the primary key of a table or a secondary index to directly access items from that table or index | Read | index, table\* | `aws:ResourceTag/${TagKey}`, `dynamodb:Attributes`, `dynamodb:LeadingKeys`, `dynamodb:ReturnConsumedCapacity`, `dynamodb:ReturnValues`, `dynamodb:Select` |
| `dynamodb:RestoreTableFromBackup` | Grants permission to create a new table from an existing backup | Write | backup\*, table\* | `aws:ResourceTag/${TagKey}` |
| `dynamodb:RestoreTableToPointInTime` | Grants permission to restore a table to a point in time | Write | table\* | `aws:ResourceTag/${TagKey}` |
| `dynamodb:Scan` | Grants permission to return one or more items and item attributes by accessing every item in a table or a secondary index | Read | index, table\* | `aws:ResourceTag/${TagKey}`, `dynamodb:Attributes`, `dynamodb:ReturnConsumedCapacity`, `dynamodb:ReturnValues`, `dynamodb:Select` |
| `dynamodb:SearchVectors` | Grants permission to perform a vector similarity search on a vector index associated with an Amazon DynamoDB table | Read | index\*, table\* | `aws:ResourceTag/${TagKey}` |
| `dynamodb:StartBulkOperation` | Grants permission to start a bulk operation that writes items from an Amazon S3 source into an existing DynamoDB table | Write | bulk-operation\* | not listed |
| `dynamodb:TagResource` | Grants permission to associate a set of tags with an Amazon DynamoDB resource | Tagging, Write | stream\*, table\* | `aws:RequestTag/${TagKey}`, `aws:ResourceTag/${TagKey}`, `aws:TagKeys` |
| `dynamodb:UntagResource` | Grants permission to remove the association of tags from an Amazon DynamoDB resource | Tagging, Write | stream\*, table\* | `aws:ResourceTag/${TagKey}`, `aws:TagKeys` |
| `dynamodb:UpdateContinuousBackups` | Grants permission to enable or disable continuous backups | Write | table\* | `aws:ResourceTag/${TagKey}` |
| `dynamodb:UpdateContributorInsights` | Grants permission to update the status for contributor insights for a specific table or global secondary index | Write | index, table\* | `aws:ResourceTag/${TagKey}` |
| `dynamodb:UpdateGlobalTable` | Grants permission to add or remove replicas in the specified global table | Write | global-table\*, table\* | `aws:ResourceTag/${TagKey}` |
| `dynamodb:UpdateGlobalTableSettings` | Grants permission to update settings of the specified global table | Write | global-table\*, table\* | `aws:ResourceTag/${TagKey}` |
| `dynamodb:UpdateItem` | Grants permission to edit an existing item's attributes, or adds a new item to the table if it does not already exist | Write | table\* | `aws:ResourceTag/${TagKey}`, `dynamodb:Attributes`, `dynamodb:EnclosingOperation`, `dynamodb:LeadingKeys`, `dynamodb:ReturnConsumedCapacity`, `dynamodb:ReturnValues` |
| `dynamodb:UpdateKinesisStreamingDestination` | Grants permission to update data replication configurations for the specified Kinesis data stream | Write | table\* | `aws:ResourceTag/${TagKey}` |
| `dynamodb:UpdateTable` | Grants permission to modify the provisioned throughput settings, global secondary indexes, or DynamoDB Streams settings for a given table | Write | table\* | `aws:ResourceTag/${TagKey}` |
| `dynamodb:UpdateTableReplicaAutoScaling` | Grants permission to update auto scaling settings on your replica table | Write | table\* | `aws:ResourceTag/${TagKey}` |
| `dynamodb:UpdateTimeToLive` | Grants permission to enable or disable TTL for the specified table | Write | table\* | `aws:ResourceTag/${TagKey}` |
| `dynamodb:AssociateTableReplica` | Grants permission to create multi account global table replica | Write | table\* | `aws:ResourceTag/${TagKey}` |
| `dynamodb:CreateGlobalTableWitness` | Grants permission to add a Witness to a Global Table | Write | table\* | `aws:ResourceTag/${TagKey}` |
| `dynamodb:CreateTableReplica` | Grants permission to add a new replica table | Write | table\* | `aws:ResourceTag/${TagKey}` |
| `dynamodb:DeleteGlobalTableWitness` | Grants permission to remove a Witness from a Global Table | Write | table\* | `aws:ResourceTag/${TagKey}` |
| `dynamodb:DeleteTableReplica` | Grants permission to delete a replica table and all of its items | Write | table\* | `aws:ResourceTag/${TagKey}` |
| `dynamodb:DescribeReservedCapacity` | Grants permission to describe one or more of the Reserved Capacity purchased | Read | not listed | not listed |
| `dynamodb:DescribeReservedCapacityOfferings` | Grants permission to describe Reserved Capacity offerings that are available for purchase | Read | not listed | not listed |
| `dynamodb:DisassociateTableReplica` | Grants permission to disassociate a replica table from a global table while retaining the table and its data | Write | table\* | `aws:ResourceTag/${TagKey}` |
| `dynamodb:GetAbacStatus` | Grants permission to view the status of Attribute Based Access Control for the account | Read | not listed | not listed |
| `dynamodb:InjectError` | Grants permission to start experiments on a Global Table | Write | not listed | `dynamodb:FisActionId`, `dynamodb:FisTargetArns` |
| `dynamodb:PurchaseReservedCapacityOfferings` | Grants permission to purchases reserved capacity for use with your account | Write | not listed | not listed |
| `dynamodb:ReadDataForReplication` | Grants permission to read data from a multi account global table replica | Read | table\* | `aws:ResourceTag/${TagKey}` |
| `dynamodb:ReplicateSettings` | Grants permission to configure settings for a multi account global table replica | Write | table\* | `aws:ResourceTag/${TagKey}` |
| `dynamodb:RestoreTableFromAwsBackup` | Grants permission to create a new table from recovery point on AWS Backup | Write | table\* | `aws:ResourceTag/${TagKey}` |
| `dynamodb:StartAwsBackupJob` | Grants permission to create a backup on AWS Backup with advanced features enabled | Write | table\* | `aws:ResourceTag/${TagKey}` |
| `dynamodb:UpdateAbacStatus` | Grants permission to update the status of Attribute Based Access Control for the account | Permissions management, Write | not listed | not listed |
| `dynamodb:UpdateGlobalTableVersion` | Grants permission to update version of the specified global table | Write | global-table\*, table | `aws:ResourceTag/${TagKey}` |
| `dynamodb:WriteDataForReplication` | Grants permission to write data to a multi account global table replica | Write | table\* | `aws:ResourceTag/${TagKey}` |

### Resource types

| Resource type | ARN | Condition keys |
|---|---|---|
| `backup` | `arn:${Partition}:dynamodb:${Region}:${Account}:table/${TableName}/backup/${BackupName}` | not listed |
| `bulk-operation` | `arn:${Partition}:dynamodb:${Region}:${Account}:bulk-operation/${BulkOperationId}` | not listed |
| `export` | `arn:${Partition}:dynamodb:${Region}:${Account}:table/${TableName}/export/${ExportName}` | not listed |
| `global-table` | `arn:${Partition}:dynamodb::${Account}:global-table/${GlobalTableName}` | not listed |
| `import` | `arn:${Partition}:dynamodb:${Region}:${Account}:table/${TableName}/import/${ImportName}` | not listed |
| `index` | `arn:${Partition}:dynamodb:${Region}:${Account}:table/${TableName}/index/${IndexName}` | `aws:ResourceTag/${TagKey}` |
| `stream` | `arn:${Partition}:dynamodb:${Region}:${Account}:table/${TableName}/stream/${StreamLabel}` | `aws:ResourceTag/${TagKey}` |
| `table` | `arn:${Partition}:dynamodb:${Region}:${Account}:table/${TableName}` | `aws:ResourceTag/${TagKey}` |

### Condition keys

| Condition key | Description | Type |
|---|---|---|
| `aws:RequestTag/${TagKey}` | Filters access by the tags that are passed in the request | String |
| `aws:ResourceTag/${TagKey}` | Filters access by the tags associated with the resource | String |
| `aws:TagKeys` | Filters access by the tag keys that are passed in the request | ArrayOfString |
| `dynamodb:Attributes` | Filters access by attribute (field or column) names of the table | ArrayOfString |
| `dynamodb:EnclosingOperation` | Filters access by blocking Transactions APIs calls and allow the non-Transaction APIs calls and vice-versa | String |
| `dynamodb:FirstPartitionKeyValues` | Filters access by the first partition key of the table | ArrayOfString |
| `dynamodb:FisActionId` | Filters access by the ID of an AWS FIS action | String |
| `dynamodb:FisTargetArns` | Filters access by the ARN of an AWS FIS target | ArrayOfARN |
| `dynamodb:FourthPartitionKeyValues` | Filters access by the forth partition key of the table | ArrayOfString |
| `dynamodb:FullTableScan` | Filters access by blocking full table scan | Bool |
| `dynamodb:LeadingKeys` | Filters access by the first partition key of the table | ArrayOfString |
| `dynamodb:ReturnConsumedCapacity` | Filters access by the ReturnConsumedCapacity parameter of a request. Contains either "TOTAL" or "NONE" | String |
| `dynamodb:ReturnValues` | Filters access by the ReturnValues parameter of request. Contains one of the following: "ALL\_OLD", "UPDATED\_OLD","ALL\_NEW","UPDATED\_NEW", or "NONE" | String |
| `dynamodb:SecondPartitionKeyValues` | Filters access by the second partition key of the table | ArrayOfString |
| `dynamodb:Select` | Filters access by the Select parameter of a Query or Scan request | String |
| `dynamodb:ThirdPartitionKeyValues` | Filters access by the third partition key of the table | ArrayOfString |

### API operations and the actions they authorize

| Operation | SDK client | IAM actions |
|---|---|---|
| `BatchExecuteStatement` | `dynamodb` | `dynamodb:PartiQLDelete`, `dynamodb:PartiQLInsert`, `dynamodb:PartiQLSelect`, `dynamodb:PartiQLUpdate` |
| `BatchGetItem` | `dynamodb` | `dynamodb:BatchGetItem` |
| `BatchWriteItem` | `dynamodb` | `dynamodb:BatchWriteItem` |
| `CancelBulkOperation` | `dynamodb` | `dynamodb:CancelBulkOperation` |
| `CreateBackup` | `dynamodb` | `dynamodb:CreateBackup` |
| `CreateGlobalTable` | `dynamodb` | `dynamodb:CreateGlobalTable` |
| `CreateTable` | `dynamodb` | `dynamodb:AssociateTableReplica`, `dynamodb:BatchWriteItem`, `dynamodb:CreateTable`, `dynamodb:CreateTableReplica`, `dynamodb:DeleteItem`, `dynamodb:GetItem`, `dynamodb:PutItem`, `dynamodb:PutResourcePolicy`, `dynamodb:Query`, `dynamodb:Scan`, `dynamodb:TagResource`, `dynamodb:UpdateItem` |
| `DeleteBackup` | `dynamodb` | `dynamodb:DeleteBackup` |
| `DeleteItem` | `dynamodb` | `dynamodb:DeleteItem`, `dynamodb:WriteDataForReplication` |
| `DeleteResourcePolicy` | `dynamodb` | `dynamodb:DeleteResourcePolicy` |
| `DeleteTable` | `dynamodb` | `dynamodb:DeleteTable` |
| `DescribeBackup` | `dynamodb` | `dynamodb:DescribeBackup` |
| `DescribeBulkOperation` | `dynamodb` | `dynamodb:DescribeBulkOperation` |
| `DescribeContinuousBackups` | `dynamodb` | `dynamodb:DescribeContinuousBackups` |
| `DescribeContributorInsights` | `dynamodb` | `dynamodb:DescribeContributorInsights` |
| `DescribeEndpoints` | `dynamodb` | `dynamodb:DescribeEndpoints` |
| `DescribeExport` | `dynamodb` | `dynamodb:DescribeExport` |
| `DescribeGlobalTable` | `dynamodb` | `dynamodb:DescribeGlobalTable` |
| `DescribeGlobalTableSettings` | `dynamodb` | `dynamodb:DescribeGlobalTableSettings` |
| `DescribeImport` | `dynamodb` | `dynamodb:DescribeImport` |
| `DescribeKinesisStreamingDestination` | `dynamodb` | `dynamodb:DescribeKinesisStreamingDestination` |
| `DescribeLimits` | `dynamodb` | `dynamodb:DescribeLimits` |
| `DescribeTable` | `dynamodb` | `dynamodb:DescribeTable`, `dynamodb:ReadDataForReplication`, `dynamodb:ReplicateSettings` |
| `DescribeTableReplicaAutoScaling` | `dynamodb` | `dynamodb:DescribeTableReplicaAutoScaling` |
| `DescribeTimeToLive` | `dynamodb` | `dynamodb:DescribeTimeToLive`, `dynamodb:ReadDataForReplication` |
| `DisableKinesisStreamingDestination` | `dynamodb` | `dynamodb:DisableKinesisStreamingDestination` |
| `EnableKinesisStreamingDestination` | `dynamodb` | `dynamodb:EnableKinesisStreamingDestination` |
| `ExecuteStatement` | `dynamodb` | `dynamodb:PartiQLDelete`, `dynamodb:PartiQLInsert`, `dynamodb:PartiQLSelect`, `dynamodb:PartiQLUpdate` |
| `ExecuteTransaction` | `dynamodb` | `dynamodb:PartiQLDelete`, `dynamodb:PartiQLInsert`, `dynamodb:PartiQLSelect`, `dynamodb:PartiQLUpdate` |
| `ExportTableToPointInTime` | `dynamodb` | `dynamodb:ExportTableToPointInTime` |
| `GetItem` | `dynamodb` | `dynamodb:GetItem`, `dynamodb:ReadDataForReplication` |
| `GetResourcePolicy` | `dynamodb` | `dynamodb:GetResourcePolicy` |
| `ImportTable` | `dynamodb` | `dynamodb:ImportTable` |
| `ListBackups` | `dynamodb` | `dynamodb:ListBackups` |
| `ListBulkOperations` | `dynamodb` | `dynamodb:ListBulkOperations` |
| `ListContributorInsights` | `dynamodb` | `dynamodb:ListContributorInsights` |
| `ListExports` | `dynamodb` | `dynamodb:ListExports` |
| `ListGlobalTables` | `dynamodb` | `dynamodb:ListGlobalTables` |
| `ListImports` | `dynamodb` | `dynamodb:ListImports` |
| `ListTables` | `dynamodb` | `dynamodb:ListTables` |
| `ListTagsOfResource` | `dynamodb` | `dynamodb:ListTagsOfResource` |
| `PutItem` | `dynamodb` | `dynamodb:PutItem`, `dynamodb:WriteDataForReplication` |
| `PutResourcePolicy` | `dynamodb` | `dynamodb:PutResourcePolicy` |
| `Query` | `dynamodb` | `dynamodb:Query` |
| `RestoreTableFromBackup` | `dynamodb` | `dynamodb:BatchWriteItem`, `dynamodb:DeleteItem`, `dynamodb:GetItem`, `dynamodb:PutItem`, `dynamodb:Query`, `dynamodb:RestoreTableFromBackup`, `dynamodb:Scan`, `dynamodb:UpdateItem` |
| `RestoreTableToPointInTime` | `dynamodb` | `dynamodb:AssociateTableReplica`, `dynamodb:BatchWriteItem`, `dynamodb:CreateTableReplica`, `dynamodb:DeleteItem`, `dynamodb:GetItem`, `dynamodb:PutItem`, `dynamodb:Query`, `dynamodb:Scan`, `dynamodb:UpdateItem`, `dynamodb:RestoreTableToPointInTime` |
| `Scan` | `dynamodb` | `dynamodb:ReadDataForReplication`, `dynamodb:Scan` |
| `StartBulkPutItems` | `dynamodb` | `dynamodb:BulkPutItems`, `dynamodb:StartBulkOperation` |
| `TagResource` | `dynamodb` | `dynamodb:TagResource` |
| `TransactGetItems` | `dynamodb` | `dynamodb:GetItem` |
| `TransactWriteItems` | `dynamodb` | `dynamodb:ConditionCheckItem`, `dynamodb:DeleteItem`, `dynamodb:PutItem`, `dynamodb:UpdateItem` |
| `UntagResource` | `dynamodb` | `dynamodb:UntagResource` |
| `UpdateContinuousBackups` | `dynamodb` | `dynamodb:UpdateContinuousBackups` |
| `UpdateContributorInsights` | `dynamodb` | `dynamodb:UpdateContributorInsights` |
| `UpdateGlobalTable` | `dynamodb` | `dynamodb:UpdateGlobalTable` |
| `UpdateGlobalTableSettings` | `dynamodb` | `dynamodb:UpdateGlobalTableSettings` |
| `UpdateItem` | `dynamodb` | `dynamodb:UpdateItem` |
| `UpdateKinesisStreamingDestination` | `dynamodb` | `dynamodb:UpdateKinesisStreamingDestination` |
| `UpdateTable` | `dynamodb` | `dynamodb:BatchWriteItem`, `dynamodb:CreateGlobalTableWitness`, `dynamodb:CreateTable`, `dynamodb:CreateTableReplica`, `dynamodb:DeleteGlobalTableWitness`, `dynamodb:DeleteItem`, `dynamodb:GetItem`, `dynamodb:PutItem`, `dynamodb:Query`, `dynamodb:ReplicateSettings`, `dynamodb:Scan`, `dynamodb:TagResource`, `dynamodb:UpdateItem`, `dynamodb:UpdateTable`, `dynamodb:WriteDataForReplication` |
| `UpdateTableReplicaAutoScaling` | `dynamodb` | `dynamodb:UpdateTableReplicaAutoScaling` |
| `UpdateTimeToLive` | `dynamodb` | `dynamodb:ReplicateSettings`, `dynamodb:UpdateTimeToLive`, `dynamodb:WriteDataForReplication` |
| `DescribeStream` | `dynamodbstreams` | `dynamodb:DescribeStream`, `dynamodb:ReadDataForReplication` |
| `GetRecords` | `dynamodbstreams` | `dynamodb:GetRecords`, `dynamodb:ReadDataForReplication` |
| `GetShardIterator` | `dynamodbstreams` | `dynamodb:GetShardIterator`, `dynamodb:ReadDataForReplication` |
| `ListStreams` | `dynamodbstreams` | `dynamodb:ListStreams` |

## Notes

- Source: https://docs.aws.amazon.com/service-authorization/latest/reference/list_dynamodb.html (Service Authorization Reference, retrieved 2026-12-01 as the Markdown twin https://docs.aws.amazon.com/service-authorization/latest/reference/full.md; CC BY-SA 4.0). All names, descriptions, access levels, ARN formats, condition-key types and the operation-to-action mapping are as written there, except the rows of "API operations and the actions they authorize" named under "Added from the actions table" below. "not listed" means the documentation has no value.
- Source: https://docs.aws.amazon.com/IAM/latest/UserGuide/introduction_access-management.html (retrieved 2026-12-01 as the Markdown twin https://docs.aws.amazon.com/IAM/latest/UserGuide/introduction_access-management.md). The policy example in Signature / Usage is copied from this page of the IAM User Guide (code in the AWS documentation: MIT-0).
- Not published: none. The Service Authorization Reference JSON (used only for a local cross-check, not published) lists nothing for this prefix that the documentation page lacks.
- Added from the actions table: the "API operations defined by" entry of the reference does not list the following actions for these rows, but their own entries in the actions table link to the operation's API Reference page, so they are added to the row (the same mapping as the API reference pages generated from the service models). `RestoreTableToPointInTime` (SDK client `dynamodb`): `dynamodb:RestoreTableToPointInTime` (linked to https://docs.aws.amazon.com/amazondynamodb/latest/APIReference/API_RestoreTableToPointInTime.html).
- Not added from the actions table: the actions table links the following actions to the operation's API Reference page, but they are not permissions for this API, so the rows do not show them (the same mapping as the API reference pages generated from the service models). `BatchGetItem` (SDK client `dynamodb`): `dax:BatchGetItem` (linked to https://docs.aws.amazon.com/amazondynamodb/latest/APIReference/API_BatchGetItem.html) | `BatchWriteItem` (SDK client `dynamodb`): `dax:BatchWriteItem` (linked to https://docs.aws.amazon.com/amazondynamodb/latest/APIReference/API_BatchWriteItem.html) | `DeleteItem` (SDK client `dynamodb`): `dax:DeleteItem` (linked to https://docs.aws.amazon.com/amazondynamodb/latest/APIReference/API_DeleteItem.html) | `GetItem` (SDK client `dynamodb`): `dax:GetItem` (linked to https://docs.aws.amazon.com/amazondynamodb/latest/APIReference/API_GetItem.html) | `PutItem` (SDK client `dynamodb`): `dax:PutItem` (linked to https://docs.aws.amazon.com/amazondynamodb/latest/APIReference/API_PutItem.html) | `Query` (SDK client `dynamodb`): `dax:Query` (linked to https://docs.aws.amazon.com/amazondynamodb/latest/APIReference/API_Query.html) | `Scan` (SDK client `dynamodb`): `dax:Scan` (linked to https://docs.aws.amazon.com/amazondynamodb/latest/APIReference/API_Scan.html) | `UpdateItem` (SDK client `dynamodb`): `dax:UpdateItem` (linked to https://docs.aws.amazon.com/amazondynamodb/latest/APIReference/API_UpdateItem.html). The Amazon DynamoDB Developer Guide (DAX access control) (https://docs.aws.amazon.com/amazondynamodb/latest/developerguide/DAX.access-control.html, retrieved 2026-12-17) states "However, DAX and DynamoDB have separate access control mechanisms."; the `dax:` actions authorize requests to a DAX cluster made through the DAX client, not calls to the DynamoDB endpoint, and are listed with the DAX operations (`references/api/dax/` and `references/iam-actions/dax.md`).
- API operations without an entry: the "API operations defined by" section of the reference has 65 entries for this prefix (the rows of "API operations and the actions they authorize"). For 1 further operation of the service API, the actions table links a same-named action to the operation's API Reference page; the section has no entry for them, so they have no row here. The API reference pages generated from the service models show those actions on the operation's `IAM actions` line.

## Related

- [README](README.md)
