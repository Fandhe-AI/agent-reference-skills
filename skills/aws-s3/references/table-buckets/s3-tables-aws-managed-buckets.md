---
source: https://docs.aws.amazon.com/AmazonS3/latest/userguide/s3-tables-aws-managed-buckets.html
---

# Working with AWS managed table buckets

## Signature / Usage

AWS managed table buckets are specialized Amazon S3 table buckets designed to store AWS managed tables, such as [S3 Metadata](https://docs.aws.amazon.com/AmazonS3/latest/userguide/metadata-tables-overview.html) journal and live inventory tables. Unlike customer-managed table buckets that you create and manage directly, AWS managed table buckets are automatically provisioned by AWS when you configure features that require AWS managed tables. When managed tables are created, they belong to a predefined namespace that's based on the name of the source bucket. This predefined namespace can't be modified.

AWS managed table buckets have fixed names that AWS sets, such as `aws-s3` for S3 Metadata tables, `aws-emr` for Amazon EMR system tables, and `aws-catalog` for resource system tables.

AWS managed table buckets also store system tables from other AWS services. For more information, see [Working with system tables](https://docs.aws.amazon.com/AmazonS3/latest/userguide/working-with-system-tables.html).

The following table compares AWS managed table buckets with customer-managed table buckets.

| **Feature** | **AWS managed table buckets** | **Customer-managed table buckets** |
| --- | --- | --- |
| Creation | Automatically created by AWS services | You create these manually |
| Naming | Use fixed names set by AWS, such as aws-s3, aws-emr, or aws-catalog | You define your own names |
| Table creation | Only AWS services can create tables | You can create tables |
| Namespace control | You can't create or delete namespaces (all tables belong to a fixed namespace) | You can create and delete namespaces |
| Access | Read-only access | Full access |
| Encryption | You can change the default encryption (SSE-S3) settings only if you encrypted the initial table with a customer managed AWS Key Management Service (AWS KMS) key | You can set bucket-level default encryption and modify it anytime |
| Maintenance | Managed by AWS services | You can customize automated maintenance at the bucket level |

### Permissions to work with AWS managed table buckets and to query tables

To work with AWS managed table buckets, you need permissions to create AWS managed table buckets and tables and to specify encryption settings for AWS managed tables. You also need permissions to query the tables in your AWS managed table buckets.

The following example policy allows you to create an AWS managed table bucket through an S3 Metadata configuration:

Adapted (not in the official docs): the S3 bucket ARN `arn:aws:s3:::bucket/{{amzn-s3-demo-source-bucket}}` is written `arn:aws:s3:::{{amzn-s3-demo-source-bucket}}`.

```json
{
   "Version":"2012-10-17",
   "Statement":[
      {
         "Sid":"PermissionsToWorkWithMetadataTables",
         "Effect":"Allow",
         "Action":[
             "s3:CreateBucketMetadataTableConfiguration",
             "s3tables:CreateTableBucket",
             "s3tables:CreateNamespace",
             "s3tables:CreateTable",
             "s3tables:GetTable",
             "s3tables:PutTablePolicy",
             "s3tables:PutTableEncryption",
             "kms:DescribeKey"
         ],
         "Resource":[
            "arn:aws:s3:::{{amzn-s3-demo-source-bucket}}",
            "arn:aws:s3tables:{{us-east-1}}:{{111122223333}}:bucket/aws-s3",
            "arn:aws:s3tables:{{us-east-1}}:{{111122223333}}:bucket/aws-s3/table/*",
            "arn:aws:kms:{{us-east-1}}:{{111122223333}}:key/{{01234567-89ab-cdef-0123-456789abcdef}}"
         ]
       }
    ]
}
```

The following example policy allows you to query tables in AWS managed table buckets:

```json
{
   "Version":"2012-10-17",
   "Statement":[
      {
         "Sid":"PermissionsToQueryMetadataTables",
         "Effect":"Allow",
         "Action":[
             "s3tables:GetTable",
             "s3tables:GetTableData",
             "s3tables:GetTableMetadataLocation",
             "kms:Decrypt"
         ],
         "Resource":[
            "arn:aws:s3tables:{{us-east-1}}:{{111122223333}}:bucket/aws-s3",
            "arn:aws:s3tables:{{us-east-1}}:{{111122223333}}:bucket/aws-s3/table/*",
            "arn:aws:kms:{{us-east-1}}:{{111122223333}}:key/{{01234567-89ab-cdef-0123-456789abcdef}}"
         ]
       }
    ]
}
```

### Querying tables in AWS managed table buckets

You can query AWS managed tables in AWS managed table buckets using access methods and engines supported by S3 Tables. The following are some example queries.

### Using standard SQL

The following example shows how to query AWS managed tables using standard SQL syntax:

```sql
SELECT *
FROM "s3tablescatalog/aws-s3"."b_{{{{amzn-s3-demo-source-bucket}}}}"."inventory"
LIMIT 10;
```

The following example shows how to join AWS managed tables with your own tables:

```sql
SELECT *
FROM "s3tablescatalog/aws-s3"."b_{{{{amzn-s3-demo-source-bucket}}}}"."inventory" {{a}}
JOIN "s3tablescatalog/{{amzn-s3-demo-table-bucket}}"."{{my_namespace}}"."{{my_table}}" {{b}}
ON {{a}}.key = {{b}}.key
LIMIT 10;
```

### Using Spark

The following example shows how to query your table with Spark:

Adapted (not in the official docs): the boolean literal `true` in `.show(10, true)` is written `True` for PySpark.

```python
spark.sql("""
    SELECT *
    FROM ice_catalog.inventory {{a}}
    JOIN ice_catalog.{{my_table}} {{b}}
    ON {{a}}.key = {{b}}.key
""").show(10, True)
```

The following example shows how to joining your AWS managed table with another table:

```sql
SELECT *
FROM inventory {{a}}
JOIN my_table {{b}}
ON {{a}}.key = {{b}}.key
LIMIT 10;
```

### Encryption for AWS managed table buckets

By default, AWS managed table buckets are encrypted with server-side encryption using Amazon S3 managed keys (SSE-S3). After your AWS managed table bucket is created, you can use [PutTableBucketEncryption](https://docs.aws.amazon.com/AmazonS3/latest/API/API_s3Buckets_PutTableBucketEncryption.html) to set the bucket's default encryption setting to use server-side encryption with AWS Key Management Service (AWS KMS) keys (SSE-KMS).

During creation of your AWS managed tables, you can choose to encrypt them with SSE-KMS. If you choose to use SSE-KMS, you must provide a customer managed KMS key in the same Region as your AWS managed table bucket. You can set the encryption type for your AWS managed tables only during table creation. After an AWS managed table is created, you can't change its encryption setting.

If you want the AWS managed table bucket and the tables stored in it to use the same KMS key, make sure to use the same KMS key that you used to encrypt your tables to encrypt your table bucket after it's been created. After you've changed the default encryption settings for your table bucket to use SSE-KMS, those encryption settings are used for any future tables that are created in the bucket.

## Notes

- Source: https://docs.aws.amazon.com/AmazonS3/latest/userguide/s3-tables-aws-managed-buckets.html (Markdown twin https://docs.aws.amazon.com/AmazonS3/latest/userguide/s3-tables-aws-managed-buckets.md; retrieved 2026-12-02; guide Document history latest entry 2026-11-29)
- Adapted (not in the official docs): the source writes the source bucket ARN of the first policy as `arn:aws:s3:::bucket/{{amzn-s3-demo-source-bucket}}`; the Service Authorization Reference for Amazon S3 (https://docs.aws.amazon.com/service-authorization/latest/reference/list_s3.html, as recorded in `references/iam-actions/s3-2.md`, retrieved 2026-12-01) gives the general purpose bucket ARN as `arn:${Partition}:s3:::${BucketName}`, so the example uses that form.
- Adapted (not in the official docs): the source writes `.show(10, true)`, which raises a `NameError` in PySpark; the example uses `True`.
- Caution: the first policy example (create an AWS managed table bucket through an S3 Metadata configuration) does not include `s3tables:PutTableBucketPolicy`. The `CreateBucketMetadataConfiguration` operation of the Amazon S3 API model (https://github.com/aws/api-models-aws/blob/5f67801665323ce243c208079783ed895324e99a/models/s3/service/2006-03-01/s3-2006-03-01.json, as recorded in `references/api/s3/operations-1.md`) lists `s3tables:PutTableBucketPolicy` among the permissions that the operation requires. The example is kept as in the source.

## Related

- [table-buckets](./README.md)
- [Tutorial: Getting started with S3 Tables](./s3-tables-getting-started.md)
- [Table buckets](./s3-tables-buckets.md)
- [Amazon S3 table bucket, table, and namespace naming rules](./s3-tables-buckets-naming.md)
- [Creating a table bucket](./s3-tables-buckets-create.md)
- [Deleting a table bucket](./s3-tables-buckets-delete.md)
- [Viewing details about an Amazon S3 table bucket](./s3-tables-buckets-details.md)
- [Managing table bucket policies](./s3-tables-bucket-policy.md)
- [Working with system tables](./working-with-system-tables.md)
- [Use Amazon S3 system tables](./use-amazon-s3-system-tables.md)
- [Amazon S3 system tables schema and example queries](./s3-system-tables-schema.md)
- [Using tags with S3 table buckets](./table-bucket-tagging.md)
- [Creating table buckets with tags](./table-bucket-create-tag.md)
- [Adding a tag to a table bucket](./table-bucket-tag-add.md)
- [Viewing table bucket tags](./table-bucket-tag-view.md)
- [Deleting a tag from a table bucket](./table-bucket-tag-delete.md)
