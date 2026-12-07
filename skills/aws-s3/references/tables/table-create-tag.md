---
source: https://docs.aws.amazon.com/AmazonS3/latest/userguide/table-create-tag.html
---

# Creating tables with tags

## Signature / Usage

You can tag Amazon S3 tables when you create them. There is no additional charge for using tags on tables beyond the standard S3 API request rates. For more information, see [Amazon S3 pricing](https://aws.amazon.com/s3/pricing/). For more information about tagging tables, see [Using tags with S3 tables](https://docs.aws.amazon.com/AmazonS3/latest/userguide/table-tagging.html).

### Permissions

To create a table with tags, you must have the following permissions:
- `s3tables:CreateTable`
- `s3tables:TagResource`

### Troubleshooting errors

If you encounter an error when attempting to create a table with tags, you can do the following: 
- Verify that you have the required [Permissions](https://docs.aws.amazon.com/AmazonS3/latest/userguide/table-create-tag.html#table-create-tag-permissions) to create the table and apply a tag to it.
- Check your IAM user policy for any attribute-based access control (ABAC) conditions. Your policy may require you to tag your tables with only specific tag keys and values. For more information about ABAC and example table ABAC policies, see [ABAC for S3 tables](https://docs.aws.amazon.com/AmazonS3/latest/userguide/table-tagging.html#abac-for-tables).

### Steps

You can create a table with tags applied by using the AWS Command Line Interface (AWS CLI), the Amazon S3 Tables REST API, and the AWS SDKs.

### Using the REST API

For information about the Amazon S3 Tables REST API support for creating a table with tags, see the following section in the *Amazon Simple Storage Service API Reference*:
- [CreateTable](https://docs.aws.amazon.com/AmazonS3/latest/API/API_s3Buckets_CreateTable.html)

### Using the AWS CLI

To install the AWS CLI, see [Installing the AWS CLI](https://docs.aws.amazon.com/cli/latest/userguide/getting-started-install.html) in the *AWS Command Line Interface User Guide*.

The following CLI example shows you how to create a table with tags by using the AWS CLI. To use the command replace the {{user input placeholders}} with your own information.

When you create a table you must provide configuration details. For more information, see [Creating an Amazon S3 table](https://docs.aws.amazon.com/AmazonS3/latest/userguide/s3-tables-create.html). You must also name the table with a name that follows the table naming convention. For more information see [Amazon S3 table bucket, table, and namespace naming rules](https://docs.aws.amazon.com/AmazonS3/latest/userguide/s3-tables-buckets-naming.html). 

**Request:**

Adapted (not in the official docs): the development `--endpoint` URL is removed and the missing line-continuation `\` after `--table-bucket-arn` is added.

```bash
aws --region {{us-west-2}} \
s3tables create-table \
--table-bucket-arn arn:aws:s3tables:{{us-west-2}}:{{111122223333}}:bucket/{{amzn-s3-demo-table-bucket}} \
--tags '{"{{Department}}":"{{Engineering}}"}' \
--name {{my_table_abc}} \
--namespace {{my_namesapce_123a}} \
--format ICEBERG
```

## Notes

- Adapted from the official docs: removed the non-public `--endpoint` URL and added the missing `\` line continuation.
- Source: https://docs.aws.amazon.com/AmazonS3/latest/userguide/table-create-tag.html (Markdown twin https://docs.aws.amazon.com/AmazonS3/latest/userguide/table-create-tag.md; retrieved 2026-12-02; guide Document history latest entry 2026-11-29)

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
- [Viewing details about an Amazon S3 table](./s3-tables-table-details.md)
- [Managing table policies](./s3-tables-table-policy.md)
- [Using tags with S3 tables](./table-tagging.md)
- [Adding a tag to a table](./table-tag-add.md)
- [Viewing table tags](./table-tag-view.md)
- [Deleting a tag from a table](./table-tag-delete.md)
