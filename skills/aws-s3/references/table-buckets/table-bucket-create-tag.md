---
source: https://docs.aws.amazon.com/AmazonS3/latest/userguide/table-bucket-create-tag.html
---

# Creating table buckets with tags

## Signature / Usage

You can tag Amazon S3 table buckets when you create them. There is no additional charge for using tags on table buckets beyond the standard S3 API request rates. For more information, see [Amazon S3 pricing](https://aws.amazon.com/s3/pricing/). For more information about tagging table buckets, see [Using tags with S3 table buckets](https://docs.aws.amazon.com/AmazonS3/latest/userguide/table-bucket-tagging.html).

### Permissions

To create a table bucket with tags, you must have the following permissions:
- `s3tables:CreateTableBucket`
- `s3tables:TagResource`

### Troubleshooting errors

If you encounter an error when attempting to create a table bucket with tags, you can do the following:
- Verify that you have the required [Permissions](https://docs.aws.amazon.com/AmazonS3/latest/userguide/table-bucket-create-tag.html#table-bucket-create-tag-permissions) to create the table bucket and apply a tag to it.
- Check your IAM user policy for any attribute-based access control (ABAC) conditions. Your policy may require you to tag your table buckets with only specific tag keys and values. For more information about ABAC and example table bucket ABAC policies, see [ABAC for S3 table buckets](https://docs.aws.amazon.com/AmazonS3/latest/userguide/table-bucket-tagging.html#abac-for-table-buckets).

### Steps

You can create a table bucket with tags applied by using the Amazon S3 Console, the AWS Command Line Interface (AWS CLI), the Amazon S3 Tables REST API, and the AWS SDKs.

### Using the S3 console

To create a table bucket with tags using the Amazon S3 console:

1. Sign in to the Amazon S3 console at [https://console.aws.amazon.com/s3/](https://console.aws.amazon.com/s3/).

1. In the left navigation pane, choose **Table buckets**.

1. To create a new table bucket, choose **Create table bucket**.

1. Enter a name for the table bucket. For more information, see [Amazon S3 table bucket, table, and namespace naming rules](https://docs.aws.amazon.com/AmazonS3/latest/userguide/s3-tables-buckets-naming.html).

1. On the **Create table bucket** page, there is a **Tags** section.

1. Choose **Add new Tag** to open the Tags editor and enter a tag key-value pair. The tag key is required, but the value is optional.

1. To add another tag, select **Add new Tag** again. You can enter up to 50 tag key-value pairs.

1. Specify the remaining options for your new table bucket. For more information, see [Creating a table bucket](https://docs.aws.amazon.com/AmazonS3/latest/userguide/s3-tables-buckets-create.html).

1. Choose **Create table bucket**.

### Using the REST API

For information about the Amazon S3 Tables REST API support for creating a table bucket with tags, see the following section in the *Amazon Simple Storage Service API Reference*:
- [CreateTableBucket](https://docs.aws.amazon.com/AmazonS3/latest/API/API_s3Buckets_CreateTableBucket.html)

### Using the AWS CLI

To install the AWS CLI, see [Installing the AWS CLI](https://docs.aws.amazon.com/cli/latest/userguide/getting-started-install.html) in the *AWS Command Line Interface User Guide*.

The following CLI example shows you how to create a table bucket with tags by using the AWS CLI. To use the command replace the {{user input placeholders}} with your own information.

When you create a table bucket you must provide configuration details. For more information, see [Creating a table bucket](https://docs.aws.amazon.com/AmazonS3/latest/userguide/s3-tables-buckets-create.html). You must also name the table bucket with a name that follows the table bucket naming convention. For more information see [Amazon S3 table bucket, table, and namespace naming rules](https://docs.aws.amazon.com/AmazonS3/latest/userguide/s3-tables-buckets-naming.html).

**Request:**

```bash
aws --region {{us-west-2}} \
s3tables create-table-bucket \
--tags '{"{{Department}}":"{{Engineering}}"}' \
--name {{amzn-s3-demo-table-bucket}}
```

## Notes

- Source: https://docs.aws.amazon.com/AmazonS3/latest/userguide/table-bucket-create-tag.html (Markdown twin https://docs.aws.amazon.com/AmazonS3/latest/userguide/table-bucket-create-tag.md; retrieved 2026-12-02; guide Document history latest entry 2026-11-29)
- The `create-table-bucket` example creates a table bucket named in `--name` with the tags given in `--tags`.
- In-page links of the source are written as absolute URLs of this page's source (`https://docs.aws.amazon.com/AmazonS3/latest/userguide/table-bucket-create-tag.html#<anchor>`); the anchors are the section IDs of the original HTML page, which this page's headings do not have.

## Related

- [table-buckets](./README.md)
- [Tutorial: Getting started with S3 Tables](./s3-tables-getting-started.md)
- [Table buckets](./s3-tables-buckets.md)
- [Amazon S3 table bucket, table, and namespace naming rules](./s3-tables-buckets-naming.md)
- [Creating a table bucket](./s3-tables-buckets-create.md)
- [Deleting a table bucket](./s3-tables-buckets-delete.md)
- [Viewing details about an Amazon S3 table bucket](./s3-tables-buckets-details.md)
- [Managing table bucket policies](./s3-tables-bucket-policy.md)
- [Working with AWS managed table buckets](./s3-tables-aws-managed-buckets.md)
- [Working with system tables](./working-with-system-tables.md)
- [Use Amazon S3 system tables](./use-amazon-s3-system-tables.md)
- [Amazon S3 system tables schema and example queries](./s3-system-tables-schema.md)
- [Using tags with S3 table buckets](./table-bucket-tagging.md)
- [Adding a tag to a table bucket](./table-bucket-tag-add.md)
- [Viewing table bucket tags](./table-bucket-tag-view.md)
- [Deleting a tag from a table bucket](./table-bucket-tag-delete.md)
