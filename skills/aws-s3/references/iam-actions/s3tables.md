---
source: https://docs.aws.amazon.com/service-authorization/latest/reference/list_s3tables.html
---

# Amazon S3 Tables IAM actions, resources and condition keys (`s3tables`)

## Signature / Usage

Use `s3tables:<Action>` in the `Action` element of an IAM policy. The tables below list the actions, resource types, condition keys and API operations of `s3tables` from the Service Authorization Reference.

Snippet taken from https://docs.aws.amazon.com/AmazonS3/latest/userguide/s3-tables-server-logs.html (lines 104-117 of its Markdown twin https://docs.aws.amazon.com/AmazonS3/latest/userguide/s3-tables-server-logs.md, retrieved 2026-12-24, verbatim except for the placeholder braces removed as noted below: a policy example from the service's own documentation):

Adapted (not in the official docs): the Markdown twin wraps 3 placeholder values in this policy in double curly braces (`{{...}}`); the braces are removed and only the values are kept.

```json
{
    "Version": "2012-10-17",
    "Statement": [
        {
            "Sid": "ConfigureS3TablesServerAccessLogging",
            "Effect": "Allow",
            "Action": [
                "s3tables:PutTableBucketLogging",
                "s3tables:GetTableBucketLogging"
            ],
            "Resource": "arn:aws:s3tables:us-east-1:111122223333:bucket/amzn-s3-demo-table-bucket"
        }
    ]
}
```

## Options / Props

### Actions

| Action | Description | Access level | Resource types (*required) | Condition keys |
|---|---|---|---|---|
| `s3tables:CompleteTableMigration` | Grants permission to complete a table migration | Write | Table\* | `aws:ResourceTag/${TagKey}`, `s3tables:namespace`, `s3tables:TableBucketTag/${TagKey}`, `s3tables:tableName` |
| `s3tables:CreateNamespace` | Grants permission to create a namespace | Write | TableBucket\* | `aws:ResourceTag/${TagKey}`, `s3tables:TableBucketTag/${TagKey}` |
| `s3tables:CreateTable` | Grants permission to create a table | Write | TableBucket\* | `aws:RequestTag/${TagKey}`, `aws:ResourceTag/${TagKey}`, `aws:TagKeys`, `s3tables:KMSKeyArn`, `s3tables:namespace`, `s3tables:SSEAlgorithm`, `s3tables:TableBucketTag/${TagKey}` |
| `s3tables:CreateTableBucket` | Grants permission to create a table bucket | Write | TableBucket\* | `aws:RequestTag/${TagKey}`, `aws:ResourceTag/${TagKey}`, `aws:TagKeys`, `s3tables:KMSKeyArn`, `s3tables:SSEAlgorithm`, `s3tables:TableBucketTag/${TagKey}` |
| `s3tables:DeleteNamespace` | Grants permission to delete a namespace | Write | TableBucket\* | `aws:ResourceTag/${TagKey}`, `s3tables:namespace`, `s3tables:TableBucketTag/${TagKey}` |
| `s3tables:DeleteStorageLensConfiguration` | Grants permission to delete an Amazon S3 Storage Lens for Tables configuration | Write | StorageLens\* | `aws:ResourceTag/${TagKey}` |
| `s3tables:DeleteTable` | Grants permission to delete a table | Write | Table\* | `aws:ResourceTag/${TagKey}`, `s3tables:namespace`, `s3tables:TableBucketTag/${TagKey}`, `s3tables:tableName` |
| `s3tables:DeleteTableBucket` | Grants permission to delete a table bucket | Write | TableBucket\* | `aws:ResourceTag/${TagKey}`, `s3tables:TableBucketTag/${TagKey}` |
| `s3tables:DeleteTableBucketEncryption` | Grants permission to delete encryption configuration on a table bucket | Write | TableBucket\* | `aws:ResourceTag/${TagKey}`, `s3tables:TableBucketTag/${TagKey}` |
| `s3tables:DeleteTableBucketMetricsConfiguration` | Grants permission to delete a metrics configuration on a table bucket | Write | TableBucket\* | `aws:ResourceTag/${TagKey}`, `s3tables:TableBucketTag/${TagKey}` |
| `s3tables:DeleteTableBucketPolicy` | Grants permission to delete a policy on a table bucket | Permissions management, Write | TableBucket\* | `aws:ResourceTag/${TagKey}`, `s3tables:TableBucketTag/${TagKey}` |
| `s3tables:DeleteTableBucketReplication` | Grants permission to delete table bucket replication configuration on a bucket | Write | TableBucket\* | `aws:ResourceTag/${TagKey}`, `s3tables:TableBucketTag/${TagKey}` |
| `s3tables:DeleteTablePolicy` | Grants permission to delete a policy on a table | Permissions management, Write | Table\* | `aws:ResourceTag/${TagKey}`, `s3tables:namespace`, `s3tables:TableBucketTag/${TagKey}`, `s3tables:tableName` |
| `s3tables:DeleteTableReplication` | Grants permission to delete table replication configuration on a table | Write | Table\* | `aws:ResourceTag/${TagKey}`, `s3tables:namespace`, `s3tables:TableBucketTag/${TagKey}`, `s3tables:tableName` |
| `s3tables:DisassociateTableReplication` | Grants permission to disassociate table replication on a table | Write | Table\* | `aws:ResourceTag/${TagKey}`, `s3tables:namespace`, `s3tables:TableBucketTag/${TagKey}`, `s3tables:tableName` |
| `s3tables:GetChannel` | Grants permission to get the current state of a table's channel | Read | Table\* | `aws:ResourceTag/${TagKey}`, `s3tables:namespace`, `s3tables:TableBucketTag/${TagKey}`, `s3tables:tableName` |
| `s3tables:GetNamespace` | Grants permission to get a namespace | Read | TableBucket\* | `aws:ResourceTag/${TagKey}`, `s3tables:namespace`, `s3tables:TableBucketTag/${TagKey}` |
| `s3tables:GetStorageLensConfiguration` | Grants permission to get an Amazon S3 Storage Lens for Tables configuration | Read | StorageLens\* | `aws:ResourceTag/${TagKey}` |
| `s3tables:GetTable` | Grants permission to retrieve a table | Read | Table\* | `aws:ResourceTag/${TagKey}`, `s3tables:namespace`, `s3tables:TableBucketTag/${TagKey}`, `s3tables:tableName` |
| `s3tables:GetTableBucket` | Grants permission to retrieve a table bucket | Read | TableBucket\* | `aws:ResourceTag/${TagKey}`, `s3tables:TableBucketTag/${TagKey}` |
| `s3tables:GetTableBucketEncryption` | Grants permission to retrieve encryption configuration on a table bucket | Read | TableBucket\* | `aws:ResourceTag/${TagKey}`, `s3tables:TableBucketTag/${TagKey}` |
| `s3tables:GetTableBucketLogging` | Grants permission to retrieve the server access logging configuration for a table bucket | Read | TableBucket\* | `aws:ResourceTag/${TagKey}`, `s3tables:TableBucketTag/${TagKey}` |
| `s3tables:GetTableBucketMaintenanceConfiguration` | Grants permission to retrieve a maintenance configuration on a table bucket | Read | TableBucket\* | `aws:ResourceTag/${TagKey}`, `s3tables:TableBucketTag/${TagKey}` |
| `s3tables:GetTableBucketMetricsConfiguration` | Grants permission to retrieve a metrics configuration on a bucket | Read | TableBucket\* | `aws:ResourceTag/${TagKey}`, `s3tables:TableBucketTag/${TagKey}` |
| `s3tables:GetTableBucketPolicy` | Grants permission to retrieve a policy on a table bucket | Read | TableBucket\* | `aws:ResourceTag/${TagKey}`, `s3tables:TableBucketTag/${TagKey}` |
| `s3tables:GetTableBucketReplication` | Grants permission to retrieve a table bucket replication configuration on a bucket | Read | TableBucket\* | `aws:ResourceTag/${TagKey}`, `s3tables:TableBucketTag/${TagKey}` |
| `s3tables:GetTableBucketStorageClass` | Grants permission to retrieve the storage class configuration for a table bucket | Read | TableBucket\* | `aws:ResourceTag/${TagKey}`, `s3tables:TableBucketTag/${TagKey}` |
| `s3tables:GetTableEncryption` | Grants permission to retrieve encryption configuration on a table | Read | Table\* | `aws:ResourceTag/${TagKey}`, `s3tables:namespace`, `s3tables:TableBucketTag/${TagKey}`, `s3tables:tableName` |
| `s3tables:GetTableMaintenanceConfiguration` | Grants permission to retrieve a maintenance configuration on a table | Read | Table\* | `aws:ResourceTag/${TagKey}`, `s3tables:namespace`, `s3tables:TableBucketTag/${TagKey}`, `s3tables:tableName` |
| `s3tables:GetTableMaintenanceJobStatus` | Grants permission to retrieve the status of maintenance jobs on a table | Read | Table\* | `aws:ResourceTag/${TagKey}`, `s3tables:namespace`, `s3tables:TableBucketTag/${TagKey}`, `s3tables:tableName` |
| `s3tables:GetTableMetadataLocation` | Grants permission to retrieve the metadata location of a table | Read | Table\* | `aws:ResourceTag/${TagKey}`, `s3tables:namespace`, `s3tables:TableBucketTag/${TagKey}`, `s3tables:tableName` |
| `s3tables:GetTableMigration` | Grants permission to get the status and details of a table migration | Read | Table\* | `aws:ResourceTag/${TagKey}`, `s3tables:namespace`, `s3tables:TableBucketTag/${TagKey}`, `s3tables:tableName` |
| `s3tables:GetTablePolicy` | Grants permission to retrieve a policy on a table | Read | Table\* | `aws:ResourceTag/${TagKey}`, `s3tables:namespace`, `s3tables:TableBucketTag/${TagKey}`, `s3tables:tableName` |
| `s3tables:GetTableRecordExpirationConfiguration` | Grants permission to retrieve a table maintenance configuration on a system table | Read | Table\* | `aws:ResourceTag/${TagKey}`, `s3tables:namespace`, `s3tables:TableBucketTag/${TagKey}`, `s3tables:tableName` |
| `s3tables:GetTableRecordExpirationJobStatus` | Grants permission to retrieve the status of table record expiration jobs on a system table | Read | Table\* | `aws:ResourceTag/${TagKey}`, `s3tables:namespace`, `s3tables:TableBucketTag/${TagKey}`, `s3tables:tableName` |
| `s3tables:GetTableReplication` | Grants permission to retrieve a table replication configuration on a table | Read | Table\* | `aws:ResourceTag/${TagKey}`, `s3tables:namespace`, `s3tables:TableBucketTag/${TagKey}`, `s3tables:tableName` |
| `s3tables:GetTableReplicationStatus` | Grants permission to retrieve a table replication status on a table | Read | Table\* | `aws:ResourceTag/${TagKey}`, `s3tables:namespace`, `s3tables:TableBucketTag/${TagKey}`, `s3tables:tableName` |
| `s3tables:GetTableStorageClass` | Grants permission to retrieve the storage class configuration for a specific table | Read | Table\* | `aws:ResourceTag/${TagKey}`, `s3tables:namespace`, `s3tables:TableBucketTag/${TagKey}`, `s3tables:tableName` |
| `s3tables:ListNamespaces` | Grants permission to list namespaces | List | TableBucket\* | `aws:ResourceTag/${TagKey}`, `s3tables:TableBucketTag/${TagKey}` |
| `s3tables:ListStorageLensConfigurations` | Grants permission to list Amazon S3 Storage Lens for Tables configurations | List | not listed | not listed |
| `s3tables:ListTableBuckets` | Grants permission to list table buckets | List | not listed | not listed |
| `s3tables:ListTableMigrations` | Grants permission to list table migrations | List | Table, TableBucket | `aws:ResourceTag/${TagKey}`, `s3tables:namespace`, `s3tables:TableBucketTag/${TagKey}`, `s3tables:tableName` |
| `s3tables:ListTables` | Grants permission to list tables | List | TableBucket\* | `aws:ResourceTag/${TagKey}`, `s3tables:namespace`, `s3tables:TableBucketTag/${TagKey}` |
| `s3tables:ListTagsForResource` | Grants permission to list the tags for an S3 Tables resource | List | StorageLens, Table, TableBucket | `aws:ResourceTag/${TagKey}`, `s3tables:TableBucketTag/${TagKey}`, `s3tables:namespace`, `s3tables:tableName` |
| `s3tables:PutStorageLensConfiguration` | Grants permission to create or update an Amazon S3 Storage Lens for Tables configuration | Write | StorageLens\* | `aws:RequestTag/${TagKey}`, `aws:ResourceTag/${TagKey}`, `aws:TagKeys` |
| `s3tables:PutTableBucketEncryption` | Grants permission to put or overwrite encryption configuration on a table bucket | Write | TableBucket\* | `aws:ResourceTag/${TagKey}`, `s3tables:KMSKeyArn`, `s3tables:SSEAlgorithm`, `s3tables:TableBucketTag/${TagKey}` |
| `s3tables:PutTableBucketLogging` | Grants permission to set, update, or remove the server access logging configuration for a table bucket | Write | TableBucket\* | `aws:ResourceTag/${TagKey}`, `s3tables:TableBucketTag/${TagKey}` |
| `s3tables:PutTableBucketMaintenanceConfiguration` | Grants permission to put a maintenance configuration on a table bucket | Write | TableBucket\* | `aws:ResourceTag/${TagKey}`, `s3tables:TableBucketTag/${TagKey}` |
| `s3tables:PutTableBucketMetricsConfiguration` | Grants permission to create or overwrite a metrics configuration on a table bucket | Write | TableBucket\* | `aws:ResourceTag/${TagKey}`, `s3tables:TableBucketTag/${TagKey}` |
| `s3tables:PutTableBucketPolicy` | Grants permission to create or overwrite a policy on a table bucket | Permissions management, Write | TableBucket\* | `aws:ResourceTag/${TagKey}`, `s3tables:TableBucketTag/${TagKey}` |
| `s3tables:PutTableBucketReplication` | Grants permission to put table bucket replication configuration on a bucket | Write | TableBucket\* | `aws:ResourceTag/${TagKey}`, `s3tables:TableBucketTag/${TagKey}` |
| `s3tables:PutTableBucketStorageClass` | Grants permission to set or update the storage class configuration for a table bucket | Write | TableBucket\* | `aws:ResourceTag/${TagKey}`, `s3tables:StorageClass`, `s3tables:TableBucketTag/${TagKey}` |
| `s3tables:PutTableMaintenanceConfiguration` | Grants permission to put a maintenance configuration on a table | Write | Table\* | `aws:ResourceTag/${TagKey}`, `s3tables:namespace`, `s3tables:TableBucketTag/${TagKey}`, `s3tables:tableName` |
| `s3tables:PutTablePolicy` | Grants permission to create or overwrite a policy on a table | Permissions management, Write | Table\* | `aws:ResourceTag/${TagKey}`, `s3tables:namespace`, `s3tables:TableBucketTag/${TagKey}`, `s3tables:tableName` |
| `s3tables:PutTableRecordExpirationConfiguration` | Grants permission to put a table record expiration configuration on a system table | Write | Table\* | `aws:ResourceTag/${TagKey}`, `s3tables:namespace`, `s3tables:TableBucketTag/${TagKey}`, `s3tables:tableName` |
| `s3tables:PutTableReplication` | Grants permission to put table replication configuration on a table | Write | Table\* | `aws:ResourceTag/${TagKey}`, `s3tables:namespace`, `s3tables:TableBucketTag/${TagKey}`, `s3tables:tableName` |
| `s3tables:RenameTable` | Grants permission to rename a table or move a table across namespaces | Write | Table\* | `aws:ResourceTag/${TagKey}`, `s3tables:namespace`, `s3tables:TableBucketTag/${TagKey}`, `s3tables:tableName` |
| `s3tables:StartTableMigration` | Grants permission to start a migration of a table into a table bucket | Write | TableBucket\* | `aws:RequestTag/${TagKey}`, `aws:ResourceTag/${TagKey}`, `aws:TagKeys`, `s3tables:namespace`, `s3tables:TableBucketTag/${TagKey}` |
| `s3tables:SyncTableMigration` | Grants permission to sync a migrated table with its source | Write | Table\* | `aws:ResourceTag/${TagKey}`, `s3tables:namespace`, `s3tables:TableBucketTag/${TagKey}`, `s3tables:tableName` |
| `s3tables:TagResource` | Grants permission to tag a S3 Tables resource | Tagging, Write | StorageLens, Table, TableBucket | `aws:RequestTag/${TagKey}`, `aws:ResourceTag/${TagKey}`, `aws:TagKeys`, `s3tables:TableBucketTag/${TagKey}`, `s3tables:namespace`, `s3tables:tableName` |
| `s3tables:UntagResource` | Grants permission to untag a S3 Tables resource | Tagging, Write | StorageLens, Table, TableBucket | `aws:ResourceTag/${TagKey}`, `aws:TagKeys`, `s3tables:TableBucketTag/${TagKey}`, `s3tables:namespace`, `s3tables:tableName` |
| `s3tables:UpdateTableMetadataLocation` | Grants permission to update the metadata location of a table | Write | Table\* | `aws:ResourceTag/${TagKey}`, `s3tables:namespace`, `s3tables:TableBucketTag/${TagKey}`, `s3tables:tableName` |
| `s3tables:UpdateTableMigration` | Grants permission to update a table migration | Write | Table\* | `aws:ResourceTag/${TagKey}`, `s3tables:namespace`, `s3tables:TableBucketTag/${TagKey}`, `s3tables:tableName` |
| `s3tables:GetStorageLensDashboard` | Grants permission to get an Amazon S3 Storage Lens for Tables dashboard | Read | StorageLens\* | `aws:ResourceTag/${TagKey}` |
| `s3tables:GetTableData` | Grants permission to read metadata and data objects from a table storage endpoint using S3 APIs | Read | Table\* | `aws:ResourceTag/${TagKey}`, `s3tables:namespace`, `s3tables:TableBucketTag/${TagKey}`, `s3tables:tableName` |
| `s3tables:PutTableData` | Grants permission to write metadata and data objects to a table storage endpoint using S3 APIs | Write | Table\* | `aws:ResourceTag/${TagKey}`, `s3tables:namespace`, `s3tables:TableBucketTag/${TagKey}`, `s3tables:tableName` |
| `s3tables:PutTableEncryption` | Grants permission to put encryption configuration on a table | Write | Table\* | `aws:ResourceTag/${TagKey}`, `s3tables:KMSKeyArn`, `s3tables:namespace`, `s3tables:SSEAlgorithm`, `s3tables:TableBucketTag/${TagKey}`, `s3tables:tableName` |
| `s3tables:PutTableStorageClass` | Grants permission to set or update the storage class configuration for a table | Write | Table\* | `aws:ResourceTag/${TagKey}`, `s3tables:namespace`, `s3tables:StorageClass`, `s3tables:TableBucketTag/${TagKey}`, `s3tables:tableName` |

### Resource types

| Resource type | ARN | Condition keys |
|---|---|---|
| `StorageLens` | `arn:${Partition}:s3tables:${Region}:${Account}:storage-lens/${StorageLensId}` | `aws:ResourceTag/${TagKey}` |
| `Table` | `arn:${Partition}:s3tables:${Region}:${Account}:bucket/${TableBucketName}/table/${TableID}` | `aws:ResourceTag/${TagKey}`, `s3tables:TableBucketTag/${TagKey}`, `s3tables:namespace`, `s3tables:tableName` |
| `TableBucket` | `arn:${Partition}:s3tables:${Region}:${Account}:bucket/${TableBucketName}` | `aws:ResourceTag/${TagKey}`, `s3tables:TableBucketTag/${TagKey}` |

### Condition keys

| Condition key | Description | Type |
|---|---|---|
| `aws:RequestTag/${TagKey}` | Filters access by the tags that are passed in the request | String |
| `aws:ResourceTag/${TagKey}` | Filters access by the tags associated with the resource | String |
| `aws:TagKeys` | Filters access by the tag keys that are passed in the request | ArrayOfString |
| `s3tables:KMSKeyArn` | Filters access by the AWS KMS key ARN for the key used to encrypt a table | ARN |
| `s3tables:SSEAlgorithm` | Filters access by the server-side encryption algorithm used to encrypt a table | String |
| `s3tables:StorageClass` | Filters access by the storage class that can be set on tables under a table bucket | String |
| `s3tables:TableBucketTag/${TagKey}` | Filters access by the tags associated with the table bucket | String |
| `s3tables:namespace` | Filters access by the namespaces created in the table bucket | String |
| `s3tables:tableName` | Filters access by the name of the tables in the table bucket | String |

### API operations and the actions they authorize

| Operation | SDK client | IAM actions |
|---|---|---|
| `CompleteTableMigration` | not listed | `s3tables:CompleteTableMigration` |
| `CreateNamespace` | not listed | `s3tables:CreateNamespace` |
| `CreateTable` | not listed | `s3tables:CreateTable`, `s3tables:PutTableEncryption`, `s3tables:PutTableStorageClass`, `s3tables:TagResource` |
| `CreateTableBucket` | not listed | `s3tables:CreateTableBucket`, `s3tables:PutTableBucketEncryption`, `s3tables:PutTableBucketPolicy`, `s3tables:PutTableBucketStorageClass`, `s3tables:TagResource` |
| `DeleteNamespace` | not listed | `s3tables:DeleteNamespace` |
| `DeleteStorageLensConfiguration` | not listed | `s3tables:DeleteStorageLensConfiguration` |
| `DeleteTable` | not listed | `s3tables:DeleteTable` |
| `DeleteTableBucket` | not listed | `s3tables:DeleteTableBucket` |
| `DeleteTableBucketEncryption` | not listed | `s3tables:DeleteTableBucketEncryption` |
| `DeleteTableBucketMetricsConfiguration` | not listed | `s3tables:DeleteTableBucketMetricsConfiguration` |
| `DeleteTableBucketPolicy` | not listed | `s3tables:DeleteTableBucketPolicy` |
| `DeleteTableBucketReplication` | not listed | `s3tables:DeleteTableBucketReplication` |
| `DeleteTablePolicy` | not listed | `s3tables:DeleteTablePolicy` |
| `DeleteTableReplication` | not listed | `s3tables:DeleteTableReplication` |
| `DisassociateTableReplication` | not listed | `s3tables:DisassociateTableReplication` |
| `GetNamespace` | not listed | `s3tables:GetNamespace` |
| `GetStorageLensConfiguration` | not listed | `s3tables:GetStorageLensConfiguration` |
| `GetTable` | not listed | `s3tables:GetTable` |
| `GetTableBucket` | not listed | `s3tables:GetTableBucket` |
| `GetTableBucketEncryption` | not listed | `s3tables:GetTableBucketEncryption` |
| `GetTableBucketLogging` | not listed | `s3tables:GetTableBucketLogging` |
| `GetTableBucketMaintenanceConfiguration` | not listed | `s3tables:GetTableBucketMaintenanceConfiguration` |
| `GetTableBucketMetricsConfiguration` | not listed | `s3tables:GetTableBucketMetricsConfiguration` |
| `GetTableBucketPolicy` | not listed | `s3tables:GetTableBucketPolicy` |
| `GetTableBucketReplication` | not listed | `s3tables:GetTableBucketReplication` |
| `GetTableBucketStorageClass` | not listed | `s3tables:GetTableBucketStorageClass` |
| `GetTableEncryption` | not listed | `s3tables:GetTableEncryption` |
| `GetTableMaintenanceConfiguration` | not listed | `s3tables:GetTableMaintenanceConfiguration` |
| `GetTableMaintenanceJobStatus` | not listed | `s3tables:GetTableMaintenanceJobStatus` |
| `GetTableMetadataLocation` | not listed | `s3tables:GetTableMetadataLocation` |
| `GetTableMigration` | not listed | `s3tables:GetTableMigration` |
| `GetTablePolicy` | not listed | `s3tables:GetTablePolicy` |
| `GetTableRecordExpirationConfiguration` | not listed | `s3tables:GetTableRecordExpirationConfiguration` |
| `GetTableRecordExpirationJobStatus` | not listed | `s3tables:GetTableRecordExpirationJobStatus` |
| `GetTableReplication` | not listed | `s3tables:GetTableReplication` |
| `GetTableReplicationStatus` | not listed | `s3tables:GetTableReplicationStatus` |
| `GetTableStorageClass` | not listed | `s3tables:GetTableStorageClass` |
| `ListNamespaces` | not listed | `s3tables:ListNamespaces` |
| `ListStorageLensConfigurations` | not listed | `s3tables:ListStorageLensConfigurations` |
| `ListTableBuckets` | not listed | `s3tables:ListTableBuckets` |
| `ListTableMigrations` | not listed | `s3tables:ListTableMigrations` |
| `ListTables` | not listed | `s3tables:ListTables` |
| `ListTagsForResource` | not listed | `s3tables:ListTagsForResource` |
| `PutStorageLensConfiguration` | not listed | `s3tables:PutStorageLensConfiguration`, `s3tables:TagResource`, `s3tables:UntagResource` |
| `PutTableBucketEncryption` | not listed | `s3tables:PutTableBucketEncryption` |
| `PutTableBucketLogging` | not listed | `s3tables:PutTableBucketLogging` |
| `PutTableBucketMaintenanceConfiguration` | not listed | `s3tables:PutTableBucketMaintenanceConfiguration` |
| `PutTableBucketMetricsConfiguration` | not listed | `s3tables:PutTableBucketMetricsConfiguration` |
| `PutTableBucketPolicy` | not listed | `s3tables:PutTableBucketPolicy` |
| `PutTableBucketReplication` | not listed | `s3tables:PutTableBucketReplication`, `iam:PassRole` |
| `PutTableBucketStorageClass` | not listed | `s3tables:PutTableBucketStorageClass` |
| `PutTableMaintenanceConfiguration` | not listed | `s3tables:PutTableMaintenanceConfiguration` |
| `PutTablePolicy` | not listed | `s3tables:PutTablePolicy` |
| `PutTableRecordExpirationConfiguration` | not listed | `s3tables:PutTableRecordExpirationConfiguration` |
| `PutTableReplication` | not listed | `s3tables:PutTableReplication`, `iam:PassRole` |
| `RenameTable` | not listed | `s3tables:RenameTable` |
| `StartTableMigration` | not listed | `s3tables:StartTableMigration`, `iam:PassRole` |
| `SyncTableMigration` | not listed | `s3tables:SyncTableMigration`, `iam:PassRole` |
| `TagResource` | not listed | `s3tables:TagResource` |
| `UntagResource` | not listed | `s3tables:UntagResource` |
| `UpdateTableMetadataLocation` | not listed | `s3tables:UpdateTableMetadataLocation` |
| `UpdateTableMigration` | not listed | `s3tables:UpdateTableMigration` |

## Notes

- Source: https://docs.aws.amazon.com/service-authorization/latest/reference/list_s3tables.html (Service Authorization Reference, retrieved 2026-12-23 as the Markdown twin https://docs.aws.amazon.com/service-authorization/latest/reference/full.md; CC BY-SA 4.0). All names, descriptions, access levels, ARN formats, condition-key types and the operation-to-action mapping are as written there. "not listed" means the documentation has no value.
- Source: https://docs.aws.amazon.com/AmazonS3/latest/userguide/s3-tables-server-logs.html (retrieved 2026-12-24 as the Markdown twin https://docs.aws.amazon.com/AmazonS3/latest/userguide/s3-tables-server-logs.md). The policy example in Signature / Usage is copied from this page of the service's own documentation with the change described in the next line (code in the AWS documentation: MIT-0).
- Adapted from the official docs: in lines 104-117 the Markdown twin wraps 3 placeholder values of the policy example in double curly braces (for example `{{us-east-1}}`); only the braces were removed, leaving the values unchanged.
- Not published: none. The Service Authorization Reference JSON (used only for a local cross-check, not published) lists nothing for this prefix that the documentation page lacks.
- API operations without an entry: the "API operations defined by" section of the reference has 62 entries for this prefix (the rows of "API operations and the actions they authorize"). For 1 further operation of the service API, the actions table links a same-named action to the operation's API Reference page; the section has no entry for them, so they have no row here. The API reference pages generated from the service models show those actions on the operation's `IAM actions` line.

## Related

- [README](README.md)
