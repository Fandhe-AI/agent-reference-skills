---
source: https://docs.aws.amazon.com/AmazonS3/latest/userguide/s3-tables-maintenance-overview.html
---

# S3 Tables maintenance

## Signature / Usage

Amazon S3 automatically performs maintenance to enhance the performance of your tables in S3 table buckets. Maintenance is performed at the table bucket and individual table level and includes the following:

**Table bucket-level maintenance:**
- **Unreferenced file removal** – Cleans up orphaned files to optimize storage usage and costs.

**Table-level maintenance:**
- **File compaction** – Consolidates small files to improve query performance and reduce storage costs.
- **Snapshot management** – Controls table version history and prevents excessive metadata growth.

These options are enabled by default. You can edit or disable these operations through maintenance configuration files.

In addition to these options, you can also enable and configure record expiration settings for tables. With this option, Amazon S3 automatically removes records from a table when the records expire.

Snippet taken from https://docs.aws.amazon.com/AmazonS3/latest/userguide/s3-tables-maintenance.html

```bash
aws s3tables put-table-maintenance-configuration \
   --table-bucket-arn arn:aws:s3tables:{{us-east-1}}:{{111122223333}}:bucket/{{amzn-s3-demo-bucket1}} \
   --type icebergCompaction \
   --namespace {{mynamespace}} \
   --name {{testtable}} \
   --value='{"status":"enabled","settings":{"icebergCompaction":{"targetFileSizeMB":256}}}'
```

## Notes

- Source: https://docs.aws.amazon.com/AmazonS3/latest/userguide/s3-tables-maintenance-overview.html (Markdown twin https://docs.aws.amazon.com/AmazonS3/latest/userguide/s3-tables-maintenance-overview.md; retrieved 2026-12-02; guide Document history latest entry 2026-11-29)
- Snippet taken from https://docs.aws.amazon.com/AmazonS3/latest/userguide/s3-tables-maintenance.html (retrieved 2026-12-02): the source page has no code, so the compaction `put-table-maintenance-configuration` example is borrowed from the table maintenance page of this skill.

## Related

- [s3-tables-maintenance](./README.md)
- [S3 Tables maintenance job status](./s3-tables-maintenance-status.md)
- [Maintenance for table buckets](./s3-table-buckets-maintenance.md)
- [Maintenance for tables](./s3-tables-maintenance.md)
- [Record expiration for tables](./s3-tables-record-expiration.md)
- [Considerations and limitations for maintenance jobs](./s3-tables-considerations.md)
- [Cost optimization for tables with Intelligent-Tiering](./tables-intelligent-tiering.md)
- [Table namespaces](./s3-tables-namespace.md)
- [Creating a namespace](./s3-tables-namespace-create.md)
- [Delete a namespace](./s3-tables-namespace-delete.md)
