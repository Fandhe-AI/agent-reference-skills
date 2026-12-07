---
source: https://docs.aws.amazon.com/AmazonS3/latest/userguide/s3-tables-buckets-details.html
---

# Viewing details about an Amazon S3 table bucket

## Signature / Usage

You can view the general details of an Amazon S3 table bucket, such as bucket owner and type, in the console or programmatically. You can view default encryption settings, and maintenance settings programmatically by using the S3 Tables REST API, AWS CLI or AWS SDKs.

### Viewing table bucket details

#### Using the AWS CLI

This example shows how to get details about a table bucket by using the AWS CLI. To use this example, replace the {{user input placeholders}} with your own information.

```bash
aws s3tables get-table-bucket --table-bucket-arn arn:aws:s3tables:{{us-east-1}}:{{111122223333}}:bucket/amzn-s3-demo-table-bucket
```

#### Using the S3 console

1. Open the Amazon S3 console at [https://console.aws.amazon.com/s3/](https://console.aws.amazon.com/s3/).

1. In the left navigation pane, choose **Table buckets**.

1. Select your table bucket.

1. Select the **Properties** tab.

### Viewing table bucket encryption settings

For more information about table bucket encryption, see [Using server-side encryption with AWS KMS keys (SSE-KMS) in table buckets](https://docs.aws.amazon.com/AmazonS3/latest/userguide/s3-tables-kms-encryption.html).

#### Using the AWS CLI

This example shows how to get details about encryption settings for a table bucket by using the AWS CLI. To use this example, replace the {{user input placeholders}} with your own information.

```bash
aws s3tables get-table-bucket-encryption --table-bucket-arn arn:aws:s3tables:{{us-east-1}}:{{111122223333}}:bucket/amzn-s3-demo-table-bucket
```

### Viewing table bucket maintenance configurations

For information about maintenance settings, see [Maintenance for table buckets](https://docs.aws.amazon.com/AmazonS3/latest/userguide/s3-table-buckets-maintenance.html)

#### Using the AWS CLI

This example shows how to get details about maintenance configuration settings for a table bucket by using the AWS CLI. To use this example, replace the {{user input placeholders}} with your own information.

```bash
aws s3tables get-table-bucket-maintenance-configuration --table-bucket-arn arn:aws:s3tables:{{us-east-1}}:{{111122223333}}:bucket/amzn-s3-demo-table-bucket
```

## Notes

- Source: https://docs.aws.amazon.com/AmazonS3/latest/userguide/s3-tables-buckets-details.html (Markdown twin https://docs.aws.amazon.com/AmazonS3/latest/userguide/s3-tables-buckets-details.md; retrieved 2026-12-02; guide Document history latest entry 2026-11-29)

## Related

- [table-buckets](./README.md)
- [Tutorial: Getting started with S3 Tables](./s3-tables-getting-started.md)
- [Table buckets](./s3-tables-buckets.md)
- [Amazon S3 table bucket, table, and namespace naming rules](./s3-tables-buckets-naming.md)
- [Creating a table bucket](./s3-tables-buckets-create.md)
- [Deleting a table bucket](./s3-tables-buckets-delete.md)
- [Managing table bucket policies](./s3-tables-bucket-policy.md)
- [Working with AWS managed table buckets](./s3-tables-aws-managed-buckets.md)
- [Working with system tables](./working-with-system-tables.md)
- [Use Amazon S3 system tables](./use-amazon-s3-system-tables.md)
- [Amazon S3 system tables schema and example queries](./s3-system-tables-schema.md)
- [Using tags with S3 table buckets](./table-bucket-tagging.md)
- [Creating table buckets with tags](./table-bucket-create-tag.md)
- [Adding a tag to a table bucket](./table-bucket-tag-add.md)
- [Viewing table bucket tags](./table-bucket-tag-view.md)
- [Deleting a tag from a table bucket](./table-bucket-tag-delete.md)
