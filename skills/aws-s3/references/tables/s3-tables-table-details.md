---
source: https://docs.aws.amazon.com/AmazonS3/latest/userguide/s3-tables-table-details.html
---

# Viewing details about an Amazon S3 table

## Signature / Usage

You can view the general details of a table in a table bucket, such creation details, format and type, in the console or programmatically. You can view table encryption settings, and maintenance settings programmatically by using the S3 Tables REST API, AWS CLI or AWS SDKs.

### Viewing table details

#### Using the AWS CLI

This example shows how to get details about a table by using the AWS CLI. To use this example, replace the {{user input placeholders}} with your own information.

```bash
aws s3tables get-table --table-bucket-arn arn:aws:s3tables:{{us-east-1}}:{{111122223333}}:bucket/amzn-s3-demo-table-bucket --namespace {{my-namespace}} --name {{my-table}}
```

#### Using the S3 console

1. Open the Amazon S3 console at [https://console.aws.amazon.com/s3/](https://console.aws.amazon.com/s3/).

1. In the left navigation pane, choose **Table buckets**.

1. Select your table bucket, then select your table.

1. Select the **Properties** tab.

1. (Optional) For information about the permission policy attached to the table, select **Permissions**.

### Previewing table data

#### Using the S3 console

You can preview the data in your table directly from the Amazon S3 console using the following procedure.

1. Open the Amazon S3 console at [https://console.aws.amazon.com/s3/](https://console.aws.amazon.com/s3/).

1. In the left navigation pane, choose **Table buckets**.

1. On the **Table buckets** page, choose the bucket that contains the table that you want to query.

1. Select the table you want to preview then, choose **Preview**.

   > [!NOTE]
   > The preview shows the first 10 rows and up to 25 columns of your table. Tables over 50mb cannot be previewed.

### Encryption details

For more information about table bucket encryption, see [Using server-side encryption with AWS KMS keys (SSE-KMS) in table buckets](https://docs.aws.amazon.com/AmazonS3/latest/userguide/s3-tables-kms-encryption.html).

#### Using the AWS CLI

This example shows how to get details about encryption settings for a table by using the AWS CLI. To use this example, replace the {{user input placeholders}} with your own information.

```bash
aws s3tables get-table-encryption --table-bucket-arn arn:aws:s3tables:{{us-east-1}}:{{111122223333}}:bucket/amzn-s3-demo-table-bucket --namespace {{my-namespace}} --name {{my-table}}
```

### Maintenance details

For information about maintenance settings, see [Maintenance for table buckets](https://docs.aws.amazon.com/AmazonS3/latest/userguide/s3-table-buckets-maintenance.html) 

#### Using the AWS CLI

This example shows how to get details about maintenance configuration settings for a table by using the AWS CLI. To use this example, replace the {{user input placeholders}} with your own information.

```bash
aws s3tables get-table-maintenance-configuration --table-bucket-arn arn:aws:s3tables:{{us-east-1}}:{{111122223333}}:bucket/amzn-s3-demo-table-bucket --namespace {{my-namespace}} --name {{my-table}}
```

## Notes

- Source: https://docs.aws.amazon.com/AmazonS3/latest/userguide/s3-tables-table-details.html (Markdown twin https://docs.aws.amazon.com/AmazonS3/latest/userguide/s3-tables-table-details.md; retrieved 2026-12-02; guide Document history latest entry 2026-11-29)

## Related

- [tables](./README.md)
- [Tables in S3 table buckets](./s3-tables-tables.md)
- [Creating an Amazon S3 table](./s3-tables-create.md)
- [Migrating tables to S3 Tables](./s3-tables-migrate.md)
- [How to migrate a table to S3 Tables](./s3-tables-migrate-how-it-works.md)
- [Data type mappings for table migration](./s3-tables-migrate-data-type-mappings.md)
- [Migration reports and statistics](./s3-tables-migrate-reports.md)
- [Setting up table migration](./s3-tables-migrate-setting-up.md)
- [Running a table migration](./s3-tables-migrate-running.md)
- [Deleting an Amazon S3 table](./s3-tables-delete.md)
- [Managing table policies](./s3-tables-table-policy.md)
- [Using tags with S3 tables](./table-tagging.md)
- [Creating tables with tags](./table-create-tag.md)
- [Adding a tag to a table](./table-tag-add.md)
- [Viewing table tags](./table-tag-view.md)
- [Deleting a tag from a table](./table-tag-delete.md)
