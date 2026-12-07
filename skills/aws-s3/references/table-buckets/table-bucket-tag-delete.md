---
source: https://docs.aws.amazon.com/AmazonS3/latest/userguide/table-bucket-tag-delete.html
---

# Deleting a tag from a table bucket

## Signature / Usage

You can remove tags from Amazon S3 table buckets. For more information about tagging table buckets, see [Using tags with S3 table buckets](https://docs.aws.amazon.com/AmazonS3/latest/userguide/table-bucket-tagging.html).

> [!NOTE]
> If you delete a tag and later learn that it was being used to track costs or for access control, you can add the tag back to the table bucket.

### Permissions

To delete a tag from a table bucket, you must have the following permission:
- `s3tables:UntagResource`

### Troubleshooting errors

If you encounter an error when attempting to delete a tag from a table bucket, you can do the following:
- Verify that you have the required [Permissions](https://docs.aws.amazon.com/AmazonS3/latest/userguide/table-bucket-tag-delete.html#table-bucket-tag-delete-permissions) to delete a tag from a table bucket.

### Steps

You can delete tags from table buckets by using the Amazon S3 Console, the AWS Command Line Interface (AWS CLI), the Amazon S3 Tables REST API, and the AWS SDKs.

### Using the S3 console

To delete tags from a table bucket using the Amazon S3 console:

1. Sign in to the Amazon S3 console at [https://console.aws.amazon.com/s3/](https://console.aws.amazon.com/s3/).

1. In the left navigation pane, choose **Table buckets**.

1. Choose the table bucket name.

1. Choose the **Properties** tab.

1. Scroll to the **Tags** section and select the checkbox next to the tag or tags that you would like to delete.

1. Choose **Delete**.

1. The **Delete user-defined tags** pop-up appears and asks you to confirm the deletion of the tag or tags you selected.

1. Choose **Delete** to confirm.

### Using the REST API

For information about the Amazon S3 REST API support for deleting tags from a table bucket, see the following section in the *Amazon Simple Storage Service API Reference*:
- [UnTagResource](https://docs.aws.amazon.com/AmazonS3/latest/API/API_s3Buckets_UntagResource.html)

### Using the AWS CLI

To install the AWS CLI, see [Installing the AWS CLI](https://docs.aws.amazon.com/cli/latest/userguide/getting-started-install.html) in the *AWS Command Line Interface User Guide*.

The following CLI example shows you how to delete tags from a table bucket by using the AWS CLI. To use the command replace the {{user input placeholders}} with your own information.

**Request:**

Adapted (not in the official docs): the ARN prefix `arn:aws::s3tables:` is written `arn:aws:s3tables:` and the option `--tags-keys` is written `--tag-keys`.

```bash
aws --region {{us-west-2}} \
s3tables untag-resource \
--resource-arn arn:aws:s3tables:{{us-west-2}}:{{111122223333}}:bucket/{{amzn-s3-demo-table-bucket}} \
--tag-keys '["{{Department}}"]'
```

## Notes

- Source: https://docs.aws.amazon.com/AmazonS3/latest/userguide/table-bucket-tag-delete.html (Markdown twin https://docs.aws.amazon.com/AmazonS3/latest/userguide/table-bucket-tag-delete.md; retrieved 2026-12-02; guide Document history latest entry 2026-11-29)
- Adapted (not in the official docs): the source writes the ARN as `arn:aws::s3tables:...` (two colons after `aws`); the Service Authorization Reference for Amazon S3 Tables (https://docs.aws.amazon.com/service-authorization/latest/reference/list_s3tables.html, as recorded in `references/iam-actions/s3tables.md`, retrieved 2026-12-01) gives the table bucket ARN as `arn:${Partition}:s3tables:${Region}:${Account}:bucket/${TableBucketName}`, so the examples use `arn:aws:s3tables:...`.
- Corrected from the official docs: the source says "--tags-keys"; the `untag-resource` example of the table page of the same guide (https://docs.aws.amazon.com/AmazonS3/latest/userguide/table-tag-delete.html, retrieved 2026-12-02) uses `--tag-keys`, and the S3 Tables API model input of `UntagResource` is `tagKeys` (`references/api/s3tables/operations-2.md`), so the example uses `--tag-keys`.
- Corrected from the official docs: the source says "UnTagResource" in the REST API link text; the S3 Tables API model (`references/api/s3tables/operations-2.md`) names the operation `UntagResource`.
- The `untag-resource` example removes the tags named in `--tag-keys` from the table bucket given in `--resource-arn`; keep the `--resource-arn` and `--tag-keys` targets when adapting it.
- In-page links of the source are written as absolute URLs of this page's source (`https://docs.aws.amazon.com/AmazonS3/latest/userguide/table-bucket-tag-delete.html#<anchor>`); the anchors are the section IDs of the original HTML page, which this page's headings do not have.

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
- [Creating table buckets with tags](./table-bucket-create-tag.md)
- [Adding a tag to a table bucket](./table-bucket-tag-add.md)
- [Viewing table bucket tags](./table-bucket-tag-view.md)
