---
source: https://docs.aws.amazon.com/AmazonS3/latest/userguide/table-tag-delete.html
---

# Deleting a tag from a table

## Signature / Usage

You can remove tags from Amazon S3 tables. For more information about tagging tables, see [Using tags with S3 tables](https://docs.aws.amazon.com/AmazonS3/latest/userguide/table-tagging.html).

> [!NOTE]
> If you delete a tag and later learn that it was being used to track costs or for access control, you can add the tag back to the table. 

### Permissions

To delete a tag from a table, you must have the following permission: 
- `s3tables:UntagResource`

### Troubleshooting errors

If you encounter an error when attempting to delete a tag from a table, you can do the following: 
- Verify that you have the required [Permissions](https://docs.aws.amazon.com/AmazonS3/latest/userguide/table-tag-delete.html#table-tag-delete-permissions) to delete a tag from a table.

### Steps

You can delete tags from tables by using the Amazon S3 console, the AWS Command Line Interface (AWS CLI), the Amazon S3 Tables REST API, and AWS SDKs.

### Using the S3 console

To delete tags from a table using the Amazon S3 console:

1. Sign in to Amazon S3 console at [https://console.aws.amazon.com/s3/](https://console.aws.amazon.com/s3/).

1. In the left navigation pane, choose **Table buckets**.

1. Choose the table bucket name. 

1. Choose the table name. 

1. Choose the **Properties** tab. 

1. Scroll to the **Tags** section and select the checkbox next to the tag or tags that you would like to delete. 

1. Choose **Delete**. 

1. The **Delete user-defined tags** pop-up appears and asks you to confirm the deletion of the tag or tags you selected. 

1. Choose **Delete** to confirm.

### Using the REST API

For information about the Amazon S3 REST API support for deleting tags from a table, see the following section in the *Amazon Simple Storage Service API Reference*:
- [UnTagResource](https://docs.aws.amazon.com/AmazonS3/latest/API/API_s3Buckets_UntagResource.html)

### Using the AWS CLI

To install the AWS CLI, see [Installing the AWS CLI](https://docs.aws.amazon.com/cli/latest/userguide/getting-started-install.html) in the *AWS Command Line Interface User Guide*.

The following CLI example shows you how to delete tags from a table by using the AWS CLI. To use the command replace the {{user input placeholders}} with your own information.

**Request:**

Adapted (not in the official docs): the ARN prefix `arn:aws::s3tables:` is written `arn:aws:s3tables:`.

```bash
aws --region {{us-west-2}} \ 
s3tables untag-resource \
--resource-arn arn:aws:s3tables:{{us-west-2}}:{{111122223333}}:bucket/{{amzn-s3-demo-table-bucket}}/table/{{my_example_table}} \
--tag-keys '["department"]'
```

## Notes

- Source: https://docs.aws.amazon.com/AmazonS3/latest/userguide/table-tag-delete.html (Markdown twin https://docs.aws.amazon.com/AmazonS3/latest/userguide/table-tag-delete.md; retrieved 2026-12-02; guide Document history latest entry 2026-11-29)
- Adapted (not in the official docs): the source writes the ARN as `arn:aws::s3tables:...` (two colons after `aws`); the Service Authorization Reference for Amazon S3 Tables (https://docs.aws.amazon.com/service-authorization/latest/reference/list_s3tables.html, as recorded in `references/iam-actions/s3tables.md`, retrieved 2026-12-01) gives the table ARN as `arn:${Partition}:s3tables:${Region}:${Account}:bucket/${TableBucketName}/table/${TableID}`, so the examples use `arn:aws:s3tables:...`.
- The `untag-resource` example removes the tag keys given in `--tag-keys` from the resource given in `--resource-arn`; keep the `--resource-arn` target when adapting it.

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
- [Creating tables with tags](./table-create-tag.md)
- [Adding a tag to a table](./table-tag-add.md)
- [Viewing table tags](./table-tag-view.md)
