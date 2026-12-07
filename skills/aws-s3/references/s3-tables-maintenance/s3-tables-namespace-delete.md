---
source: https://docs.aws.amazon.com/AmazonS3/latest/userguide/s3-tables-namespace-delete.html
---

# Delete a namespace

## Signature / Usage

Before you delete a table namespace from an Amazon S3 table bucket, you must delete all tables within the namespace, or move them under another namespace. You can delete a namespace by using the Amazon S3 REST API, AWS SDKs, AWS Command Line Interface (AWS CLI), or integrated query engines.

For information about the permissions required to delete a namespace, see [DeleteNamespace](https://docs.aws.amazon.com/AmazonS3/latest/API/API_s3TableBuckets_DeleteNamespace.html) in the *Amazon Simple Storage Service API Reference*.

### Using the AWS CLI

This example shows you how to delete a table namespace by using the AWS CLI. To use this example, replace the `{{user input placeholders}}` with your own information.

```bash
aws s3tables delete-namespace \
    --table-bucket-arn arn:aws:s3tables:{{us-east-1}}:{{111122223333}}:bucket/{{amzn-s3-demo-bucket1}} \
    --namespace {{example_namespace}}
```

## Notes

- Source: https://docs.aws.amazon.com/AmazonS3/latest/userguide/s3-tables-namespace-delete.html (Markdown twin https://docs.aws.amazon.com/AmazonS3/latest/userguide/s3-tables-namespace-delete.md; retrieved 2026-12-02; guide Document history latest entry 2026-11-29)
- The `delete-namespace` example deletes the namespace given in `--namespace` from the table bucket given in `--table-bucket-arn`; keep both targets when adapting it.

## Related

- [s3-tables-maintenance](./README.md)
- [S3 Tables maintenance](./s3-tables-maintenance-overview.md)
- [S3 Tables maintenance job status](./s3-tables-maintenance-status.md)
- [Maintenance for table buckets](./s3-table-buckets-maintenance.md)
- [Maintenance for tables](./s3-tables-maintenance.md)
- [Record expiration for tables](./s3-tables-record-expiration.md)
- [Considerations and limitations for maintenance jobs](./s3-tables-considerations.md)
- [Cost optimization for tables with Intelligent-Tiering](./tables-intelligent-tiering.md)
- [Table namespaces](./s3-tables-namespace.md)
- [Creating a namespace](./s3-tables-namespace-create.md)
