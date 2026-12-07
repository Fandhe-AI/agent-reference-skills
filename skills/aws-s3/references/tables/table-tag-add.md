---
source: https://docs.aws.amazon.com/AmazonS3/latest/userguide/table-tag-add.html
---

# Adding a tag to a table

## Signature / Usage

You can add tags to Amazon S3 tables and modify these tags. For more information about tagging tables, see [Using tags with S3 tables](https://docs.aws.amazon.com/AmazonS3/latest/userguide/table-tagging.html).

### Permissions

To add a tag to a table, you must have the following permission:
- `s3tables:TagResource`

### Troubleshooting errors

If you encounter an error when attempting to add a tag to a table, you can do the following: 
- Verify that you have the required [Permissions](https://docs.aws.amazon.com/AmazonS3/latest/userguide/table-tag-add.html#table-tag-add-permissions) to add a tag to a table.
- If you attempted to add a tag key that starts with the AWS reserved prefix `aws:`, change the tag key and try again. 
- The tag key is required. Also, make sure that the tag key and the tag value do not exceed the maximum character length and do not contain restricted characters. For more information, see [Tagging for cost allocation or attribute-based access control (ABAC)](https://docs.aws.amazon.com/AmazonS3/latest/userguide/tagging.html).

### Steps

You can add tags to tables by using the Amazon S3 console, the AWS Command Line Interface (AWS CLI), the Amazon S3 Tables REST API, and AWS SDKs.

### Using the S3 console

To add tags to a table using the Amazon S3 console:

1. Sign in to Amazon S3 console at [https://console.aws.amazon.com/s3/](https://console.aws.amazon.com/s3/).

1. In the left navigation pane, choose **Table buckets**.

1. Choose the table bucket name. 

1. Choose the table name. 

1. Choose the **Properties** tab. 

1. Scroll to the **Tags** section and choose **Add new Tag**. 

1. This opens the **Add Tags** page. You can enter up to 50 tag key value pairs. 

1. If you add a new tag with the same key name as an existing tag, the value of the new tag overrides the value of the existing tag.

1. You can also edit the values of existing tags on this page.

1. After you have added the tag(s), choose **Save changes**. 

### Using the REST API

For information about the Amazon S3 REST API support for adding tags to a table, see the following section in the *Amazon Simple Storage Service API Reference*:
- [TagResource](https://docs.aws.amazon.com/AmazonS3/latest/API/API_s3Buckets_TagResource.html)

### Using the AWS CLI

To install the AWS CLI, see [Installing the AWS CLI](https://docs.aws.amazon.com/cli/latest/userguide/getting-started-install.html) in the *AWS Command Line Interface User Guide*.

The following CLI example shows you how to add tags to a table by using the AWS CLI. To use the command replace the {{user input placeholders}} with your own information.

**Request:**

Adapted (not in the official docs): the ARN prefix `arn:aws::s3tables:` is written `arn:aws:s3tables:`.

```bash
aws --region {{us-west-2}} \ 
s3tables tag-resource \
--resource-arn arn:aws:s3tables:{{us-west-2}}:{{111122223333}}:bucket/{{amzn-s3-demo-table-bucket}}/table/{{my_example_table}} \
--tags '{"Department":"engineering"}'
```

## Notes

- Source: https://docs.aws.amazon.com/AmazonS3/latest/userguide/table-tag-add.html (Markdown twin https://docs.aws.amazon.com/AmazonS3/latest/userguide/table-tag-add.md; retrieved 2026-12-02; guide Document history latest entry 2026-11-29)
- Adapted (not in the official docs): the source writes the ARN as `arn:aws::s3tables:...` (two colons after `aws`); the Service Authorization Reference for Amazon S3 Tables (https://docs.aws.amazon.com/service-authorization/latest/reference/list_s3tables.html, as recorded in `references/iam-actions/s3tables.md`, retrieved 2026-12-01) gives the table ARN as `arn:${Partition}:s3tables:${Region}:${Account}:bucket/${TableBucketName}/table/${TableID}`, so the examples use `arn:aws:s3tables:...`.
- The `tag-resource` example adds or overwrites the tags given in `--tags` on the resource given in `--resource-arn`; keep the `--resource-arn` target when adapting it.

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
- [Viewing table tags](./table-tag-view.md)
- [Deleting a tag from a table](./table-tag-delete.md)
