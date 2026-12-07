---
source: https://docs.aws.amazon.com/AmazonS3/latest/userguide/s3-tables-buckets-delete.html
---

# Deleting a table bucket

## Signature / Usage

You can use the Amazon S3 APIs, AWS Command Line Interface, or AWS SDKs to delete a table bucket. Before you delete a table bucket, you must first delete all namespaces and tables within the bucket.

> [!IMPORTANT]
> When you delete a table bucket, you need to know the following:
> Bucket deletion is permanent and can't be undone.
> All data and configurations associated with the bucket are permanently lost.

### Using the AWS CLI

This example shows how to delete a table bucket by using the AWS CLI. To use this example, replace the {{user input placeholders}} with your own information.

Adapted (not in the official docs): `--region` is written `{{us-east-1}}` to match the Region in the ARN (the source has `us-east-2`).

```bash
aws s3tables delete-table-bucket \
    --region {{us-east-1}} \
    --table-bucket-arn arn:aws:s3tables:{{us-east-1}}:{{111122223333}}:bucket/{{amzn-s3-demo-bucket1}}
```

## Notes

- Source: https://docs.aws.amazon.com/AmazonS3/latest/userguide/s3-tables-buckets-delete.html (Markdown twin https://docs.aws.amazon.com/AmazonS3/latest/userguide/s3-tables-buckets-delete.md; retrieved 2026-12-02; guide Document history latest entry 2026-11-29)
- Adapted (not in the official docs): the source example uses `--region {{us-east-2}}` while the ARN in `--table-bucket-arn` names `{{us-east-1}}`; the example uses `{{us-east-1}}` for both.
- The `delete-table-bucket` example deletes the table bucket given in `--table-bucket-arn`; keep the `--table-bucket-arn` and `--region` targets when adapting it.

## Related

- [table-buckets](./README.md)
- [Tutorial: Getting started with S3 Tables](./s3-tables-getting-started.md)
- [Table buckets](./s3-tables-buckets.md)
- [Amazon S3 table bucket, table, and namespace naming rules](./s3-tables-buckets-naming.md)
- [Creating a table bucket](./s3-tables-buckets-create.md)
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
