---
source: https://docs.aws.amazon.com/AmazonS3/latest/userguide/s3-tables-buckets-create.html
---

# Creating a table bucket

## Signature / Usage

Amazon S3 table buckets are an S3 bucket type that you can use to create and store tables as S3 resources. To start using S3 Tables, you create a table bucket where you store and manage tables. When you create a table bucket, you choose a bucket name and AWS Region. The table bucket name must be unique for your account in the chosen Region. After you create a table bucket, you can't change the bucket name or Region. For information about naming table buckets, see [Amazon S3 table bucket, table, and namespace naming rules](https://docs.aws.amazon.com/AmazonS3/latest/userguide/s3-tables-buckets-naming.html).

Table buckets have the following Amazon Resource Name (ARN) format:

```
arn:aws:s3tables:{{region}}:{{owner-account-id}}:bucket/{{bucket-name}}
```

By default, you can create up to 100 table buckets per Region in an AWS account. To request a quota increase for table buckets or tables, contact [Support](https://console.aws.amazon.com/support/home#/case/create?issueType=service-limit-increase).

When you create a table bucket you can specify the encryption type for that will be used to encrypt the tables you create in that bucket. For more information about bucket encryption options, see [Protecting S3 table data with encryption](https://docs.aws.amazon.com/AmazonS3/latest/userguide/s3-tables-encryption.html).

**Prerequisites for creating table buckets**

To create a table bucket, you must first do the following:
- Make sure that you have AWS Identity and Access Management (IAM) permissions for `s3tables:CreateTableBucket`.

> [!NOTE]
> If you choose SSE-KMS as the default encryption type, you must have permissions for `s3tables:PutTableBucketEncryption`, and have `DescribeKey` permission on the chosen AWS KMS key. Additionally the AWS KMS key you use needs to grant S3 Tables permission to perform automatic table maintenance. For more information, see [Permission requirements for S3 Tables SSE-KMS encryption](https://docs.aws.amazon.com/AmazonS3/latest/userguide/s3-tables-kms-permissions.html).

To create a table bucket, you can use the Amazon S3 console, Amazon S3 REST API, AWS Command Line Interface (AWS CLI), or AWS SDKs.

### Using the S3 console

1. Sign in to the AWS Management Console and open the Amazon S3 console at [https://console.aws.amazon.com/s3/](https://console.aws.amazon.com/s3/).

1. In the navigation bar, choose the name of the currently displayed AWS Region. Next, choose the Region in which you want to create a bucket.

1. In the left navigation pane, choose **Table buckets**.

1. Choose **Create table bucket** to open the **Create table bucket** page.

1. Under **Properties**, enter a name for your table bucket.

   The table bucket name must:
   - Be unique within for your account in the current Region.
   - Be between 3 and 63 characters long
   - Consist only of lowercase letters, numbers, and hyphens (-).
   - Begin and end with a letter or number.

   After you create the bucket, you can't change its name. The AWS account that creates the bucket owns it. For information about naming table buckets, see [Amazon S3 table bucket, table, and namespace naming rules](https://docs.aws.amazon.com/AmazonS3/latest/userguide/s3-tables-buckets-naming.html).

1. If you want to integrate your table buckets with AWS analytics services, make sure **Enable integration** is selected under **Integration with AWS analytics services**.

> [!NOTE]
> When you create your first table bucket by using the console with the **Enable integration** option selected, Amazon S3 attempts to automatically integrate your table bucket with AWS analytics services. This integration allows you to use AWS analytics services to query all tables in the current Region. For more information, see [Integrating Amazon S3 Tables with AWS analytics services](https://docs.aws.amazon.com/AmazonS3/latest/userguide/s3-tables-integrating-aws.html).

1. To configure default encryption, under **Encryption type**, choose one of the following:
   - **Server-side encryption with Amazon S3 managed key (SSE-S3)**
   - **Server-side encryption with AWS Key Management Service key (SSE-KMS)**

   For more information about encryption options for table data, see [Protecting S3 table data with encryption](https://docs.aws.amazon.com/AmazonS3/latest/userguide/s3-tables-encryption.html).

1. Choose **Create bucket**.

### Using the AWS CLI

This example shows how to create a table bucket by using the AWS CLI. To use this example, replace the `{{user input placeholders}}` with your own information.

```bash
aws s3tables create-table-bucket \
    --region {{us-east-2}} \
    --name {{{{amzn-s3-demo-bucket1}}}}
```

By default S3 table buckets use SSE-S3 as their default encryption setting, however, you can use the optional `--encryption-configuration` parameter to specify a different encryption type. The following examples shows how to create a bucket that uses SSE-KMS encryption. For more information on encryption settings for table buckets, see [Protecting S3 table data with encryption](https://docs.aws.amazon.com/AmazonS3/latest/userguide/s3-tables-encryption.html).

Adapted (not in the official docs): the line continuation `\` is added after the `--name` line.

```bash
aws s3tables create-table-bucket \
    --region {{us-east-2}} \
    --name {{{{amzn-s3-demo-bucket1}}}} \
    --encryption-configuration '{
                    "sseAlgorithm": "aws:kms",
                    "kmsKeyArn": "arn:aws:kms:{{Region}}:{{111122223333}}:key/{{1234abcd-12ab-34cd-56ef-1234567890ab}}" }'
```

## Notes

- Source: https://docs.aws.amazon.com/AmazonS3/latest/userguide/s3-tables-buckets-create.html (Markdown twin https://docs.aws.amazon.com/AmazonS3/latest/userguide/s3-tables-buckets-create.md; retrieved 2026-12-02; guide Document history latest entry 2026-11-29)
- Adapted (not in the official docs): the source leaves out the line continuation `\` after the `--name` line of the SSE-KMS example, which would run `--encryption-configuration` as a separate command; the line continuation is added.

## Related

- [table-buckets](./README.md)
- [Tutorial: Getting started with S3 Tables](./s3-tables-getting-started.md)
- [Table buckets](./s3-tables-buckets.md)
- [Amazon S3 table bucket, table, and namespace naming rules](./s3-tables-buckets-naming.md)
- [Deleting a table bucket](./s3-tables-buckets-delete.md)
- [Viewing details about an Amazon S3 table bucket](./s3-tables-buckets-details.md)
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
