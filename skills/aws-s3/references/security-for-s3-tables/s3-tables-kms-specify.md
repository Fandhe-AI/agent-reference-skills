---
source: https://docs.aws.amazon.com/AmazonS3/latest/userguide/s3-tables-kms-specify.html
---

# Specifying server-side encryption with AWS KMS keys (SSE-KMS) in table buckets

## Signature / Usage

All Amazon S3 table buckets have encryption configured by default, and all new tables created in an table bucket are automatically encrypted at rest. Server-side encryption with Amazon S3 managed keys (SSE-S3) is the default encryption configuration for every table bucket. If you want to specify a different encryption type, you can use server-side encryption with AWS Key Management Service (AWS KMS) keys (SSE-KMS).

 You can specify SSE-KMS encryption in your `CreateTableBucket` or `CreateTable` requests, or you can set the default encryption configuration in the table bucket in a `PutTableBucketEncryption` request.

> [!IMPORTANT]
> To allow automatic maintenance on SSE-KMS encrypted tables and table buckets you must grant the maintenance.s3tables.amazonaws.com service principal permission to use your KMS key. For more information, see [Permission requirements for S3 Tables SSE-KMS encryption](https://docs.aws.amazon.com/AmazonS3/latest/userguide/s3-tables-kms-permissions.html).

### Specifying encryption for table buckets

You can specify SSE-KMS as the default encryption type when you create a new table bucket, for examples, see [Creating a table bucket](https://docs.aws.amazon.com/AmazonS3/latest/userguide/s3-tables-buckets-create.html). After creating a table bucket, you can specify the use of SSE-KMS as the default encryption setting using REST API operations, AWS SDKs, and the AWS Command Line Interface (AWS CLI).

> [!NOTE]
> When you specify SSE-KMS as the default encryption type, the key you use for encryption must allow access to the S3 Tables maintenance service principal. If the maintenance service principal does not have access, you will be unable to create tables in that table bucket. For more information, see [Granting the S3 Tables maintenance service principal permissions to your KMS key](https://docs.aws.amazon.com/AmazonS3/latest/userguide/s3-tables-kms-permissions.html#tables-kms-maintenance-permissions).

#### Using the AWS CLI

To use the following example AWS CLI command, replace the {{user input placeholders}} with your own information.

Adapted (not in the official docs): removed the stray `;` after the table bucket ARN, which ended the command before `--encryption-configuration`.

```bash
aws s3tables put-table-bucket-encryption \
    --table-bucket-arn arn:aws:s3tables:{{us-east-1}}:{{111122223333}}:bucket/{{amzn-s3-demo-table-bucket}} \
    --encryption-configuration '{
        "sseAlgorithm": "aws:kms",
        "kmsKeyArn": "arn:aws:kms:{{us-east-1}}:{{111122223333}}:key/{{1234abcd-12ab-34cd-56ef-1234567890ab}}"
    }' \
    --region us-east-1
```

You can remove the default encryption setting for a table bucket using the [DeleteTableBucketEncryption](https://docs.aws.amazon.com/AmazonS3/latest/API/API_s3TableBuckets_DeleteTableBucketEncryption.html) API operation. When you remove encryption settings new tables created in the table bucket will use the default SSE-S3 encryption.

### Specifying encryption for tables

You can apply SSE-KMS encryption to a new table when you create it using query engines, REST API operations, AWS SDKs, and the AWS Command Line Interface (AWS CLI). The encryption settings you specify when creating a table take precedence over the default encryption setting of the table bucket.

> [!NOTE]
> When you use SSE-KMS encryption for a table the key you use for encryption must allow the S3 Tables maintenance service principal to access it. If the maintenance service principal does not have access, you will be unable to create the table. For more information, see [Granting the S3 Tables maintenance service principal permissions to your KMS key](https://docs.aws.amazon.com/AmazonS3/latest/userguide/s3-tables-kms-permissions.html#tables-kms-maintenance-permissions).

****Required permissions****

The following permissions are required to create encrypted tables
- `s3tables:CreateTable`
- `s3tables:PutTableEncryption`, and `s3tables:PutTableData` when you specify `--metadata`

### Using the AWS CLI

The following AWS CLI example creates a new table with a basic schema, and encrypts it with a customer managed AWS KMS key. To use the command, replace the {{user input placeholders}} with your own information.

Adapted (not in the official docs): removed the stray `{{` and `}}` around the `--metadata` argument, which would have been passed to the CLI literally.

```bash
aws s3tables create-table \
  --table-bucket-arn "arn:aws:s3tables:{{Region}}:{{ownerAccountId}}:bucket/{{amzn-s3-demo-table-bucket}}" \
  --namespace "mydataset" \
  --name "orders" \
  --format "ICEBERG" \
  --encryption-configuration '{
    "sseAlgorithm": "aws:kms",
    "kmsKeyArn": "arn:aws:kms:{{Region}}:{{111122223333}}:key/{{1234abcd-12ab-34cd-56ef-1234567890ab}}"
  }' \
  --metadata '{
    "iceberg": {
      "schema": {
        "fields": [
          {
            "name": "order_id",
            "type": "string",
            "required": true
          },
          {
            "name": "order_date",
            "type": "timestamp",
            "required": true
          },
          {
            "name": "total_amount",
            "type": "decimal(10,2)",
            "required": true
          }
        ]
      }
    }
  }'
```

## Notes

- Corrected from the official docs: the source says "`s3tables:PutTableEncryption`"; this is the last permission that the source lists as required to create encrypted tables, but the CreateTable API reference in the Amazon S3 Tables API model (https://github.com/aws/api-models-aws/blob/5f67801665323ce243c208079783ed895324e99a/models/s3tables/service/2018-05-10/s3tables-2018-05-10.json, commit `5f67801`, 2026-11-30) states "If you use this operation with the optional `metadata` request parameter you must have the `s3tables:PutTableData` permission", and the `create-table` example below passes `--metadata`.
- Adapted (not in the official docs): removed the stray `;` after the table bucket ARN in the `put-table-bucket-encryption` example and the stray `{{` / `}}` around `--metadata` in the `create-table` example.
- Source: https://docs.aws.amazon.com/AmazonS3/latest/userguide/s3-tables-kms-specify.html (Markdown twin https://docs.aws.amazon.com/AmazonS3/latest/userguide/s3-tables-kms-specify.md; retrieved 2026-12-02; guide Document history latest entry 2026-11-29)

## Related

- [security-for-s3-tables](./README.md)
- [Using server-side encryption with AWS KMS keys (SSE-KMS) in table buckets](./s3-tables-kms-encryption.md)
- [Enforcing and scoping SSE-KMS use for tables and table buckets](./tables-require-kms.md)
- [Permission requirements for S3 Tables SSE-KMS encryption](./s3-tables-kms-permissions.md)
- [Access management for S3 Tables](./s3-tables-setting-up.md)
- [IAM identity-based policies for S3 Tables](./s3-tables-identity-based-policies.md)
- [Resource-based policies for S3 Tables](./s3-tables-resource-based-policies.md)
- [AWS managed policies for S3 Tables](./s3-tables-security-iam-awsmanpol.md)
- [Managing access to a table or database with Lake Formation](./grant-permissions-tables.md)
- [VPC connectivity for S3 Tables](./s3-tables-vpc.md)
