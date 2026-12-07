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

Snippet taken from https://docs.aws.amazon.com/AmazonS3/latest/userguide/s3-tables-namespace-delete.html

```bash
aws s3tables delete-namespace \
    --table-bucket-arn arn:aws:s3tables:{{us-east-1}}:{{111122223333}}:bucket/{{amzn-s3-demo-bucket1}} \
    --namespace {{example_namespace}}
```

## Notes

- Source: https://docs.aws.amazon.com/AmazonS3/latest/userguide/s3-tables-buckets-delete.html (Markdown twin https://docs.aws.amazon.com/AmazonS3/latest/userguide/s3-tables-buckets-delete.md; retrieved 2026-12-02; guide Document history latest entry 2026-11-29)
- Omitted: the source's "Using the AWS CLI" section (its introductory sentence and the `delete-table-bucket` example). The example sends the request with `--region {{us-east-2}}` for a table bucket ARN in `{{us-east-1}}`, and the source does not show which of the two Regions is intended (the table bucket creation page of the same guide creates `{{amzn-s3-demo-bucket1}}` with `--region {{us-east-2}}`), so the example is omitted.
- Snippet taken from https://docs.aws.amazon.com/AmazonS3/latest/userguide/s3-tables-namespace-delete.html (retrieved 2026-12-02): the source page has no other code, so the `delete-namespace` example is borrowed from the namespace deletion page of this skill; the source says that all namespaces and tables in the table bucket must be deleted before the table bucket is deleted. The example deletes the namespace given in `--namespace` from the table bucket given in `--table-bucket-arn`; keep both targets when adapting it.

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
