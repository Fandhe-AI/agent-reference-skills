---
source: https://docs.aws.amazon.com/AmazonS3/latest/userguide/s3-tables-considerations.html
---

# Considerations and limitations for maintenance jobs

## Signature / Usage

Amazon S3 offers maintenance operations to enhance the performance of your S3 tables or table buckets. These options are file compaction, snapshot management, and unreferenced file removal. The following are limitations and consideration for these management options.

### Considerations for compaction

The following considerations apply to compaction. For more information about compaction, see [Maintenance for tables](https://docs.aws.amazon.com/AmazonS3/latest/userguide/s3-tables-maintenance.html).
- Compaction is supported on Apache Parquet, Avro, and ORC file types.
- Compaction writes new files in Apache Parquet format by default. To compact files into Avro or ORC formats instead, set the `write.format.default` table property to `avro` or `orc`.
- Compaction doesn’t support data type: `Fixed`.
- Compaction doesn’t support compression types: `brotli`, `lz4`.
- Compaction occurs on an automated schedule. If you want to prevent charges associated with compaction you can manually disable it for a table using the [PutTableMaintenanceConfiguration](https://docs.aws.amazon.com/AmazonS3/latest/API/API_s3Buckets_PutTableMaintenanceConfiguration.html) API operation.

> [!NOTE]
> Apache Iceberg uses an optimistic concurrency model along with conflict detection to arbitrate write transactions. With optimistic concurrency, user and compaction transactions can conflict causing transactions to fail. If conflicts occur, compaction jobs will retry on failure. It is recommended that your pipelines also use retry logic to overcome transactions that fail from conflicting operations.

### Considerations for snapshot management

The following considerations apply to snapshot management. For more information about snapshot management, see [Maintenance for tables](https://docs.aws.amazon.com/AmazonS3/latest/userguide/s3-tables-maintenance.html).
- The oldest snapshot expires when its age exceeds the `maxSnapshotAgeHours` and the total number of snapshots exceeds the value for the minimum number of snapshots to keep `minSnapshotsToKeep`.
- Snapshot management deletes expired snapshot metadata from Apache Iceberg, preventing time travel queries for expired snapshots and optionally deleting associated data files.
- Snapshot management does not support retention values you configure as Iceberg table properties in the `metadata.json` file or through an `ALTER TABLE SET TBLPROPERTIES` SQL command, including branch or tag-based retention. Snapshot management is disabled when you configure a branch or tag-based retention policy, or configure a retention policy on the `metadata.json` file that is longer than the values configured through the `PutTableMaintenanceConfiguration` API. In these cases S3 will not expire or remove snapshots and you will need to manually delete snapshots or remove the properties from your Iceberg table to avoid storage charges.
- Snapshot expiration does not use `unreferencedDays` (a setting for unreferenced file removal) or evaluate an object's creation time. When snapshot expiration removes the last snapshot reference to an object, Amazon S3 immediately marks the object as noncurrent, regardless of its age. Amazon S3 permanently deletes the object after the configured `nonCurrentDays` period.

### Considerations for unreferenced file removal

The following considerations apply to unreferenced file removal. For more information about unreferenced file removal, see [Maintenance for table buckets](https://docs.aws.amazon.com/AmazonS3/latest/userguide/s3-table-buckets-maintenance.html).
- Unreferenced file removal deletes data and metadata files that are no longer referenced by Iceberg metadata if their creation time is before the retention period.
- **Delayed commits** – Workloads such as high-throughput streaming pipelines can create data objects before a commit adds references to those objects in a table snapshot. Configure `unreferencedDays` to be longer than the maximum expected time between object creation and successful commit completion, including processing delays and retries.

  If an object reaches the configured `unreferencedDays` age before its commit completes, Amazon S3 marks the object as noncurrent because no snapshot references it yet. If a later commit then references that object, queries and maintenance operations that read it fail. Amazon S3 permanently deletes the noncurrent object after the configured `nonCurrentDays` period, and the object cannot be recovered.

### S3 table and table buckets maintenance operations limits and related APIs

| Maintenance operation | Property | Configurable at table bucket level? | Configurable at table level? | Default value | Minimum value | Related Iceberg maintenance routine | Controlling S3 Tables API |
| --- | --- | --- | --- | --- | --- | --- | --- |
| Compaction | targetFileSizeMB | No | Yes | 512MB | 64MB | [`rewriteDataFiles`](https://iceberg.apache.org/docs/latest/maintenance/#compact-data-files) | [PutTableMaintenanceConfiguration](https://docs.aws.amazon.com/AmazonS3/latest/API/API_s3Buckets_PutTableMaintenanceConfiguration.html) |
| Snapshot management | minimumSnapshots | No | Yes | 1 | 1 | [`ExpireSnapshots`](https://iceberg.apache.org/docs/latest/maintenance/#expire-snapshots) retainLast | [PutTableMaintenanceConfiguration](https://docs.aws.amazon.com/AmazonS3/latest/API/API_s3Buckets_PutTableMaintenanceConfiguration.html) |
| Snapshot management | maximumSnapshotAge | No | Yes | 120 hours | 1 hour | [`ExpireSnapshots`](https://iceberg.apache.org/docs/latest/maintenance/#expire-snapshots) expireOlderThan | [PutTableMaintenanceConfiguration](https://docs.aws.amazon.com/AmazonS3/latest/API/API_s3Buckets_PutTableMaintenanceConfiguration.html) |
| Unreferenced file removal | unreferencedDays | Yes | No | 3 days | 1 days | [`deleteOrphanFiles`](https://iceberg.apache.org/docs/latest/maintenance/#delete-orphan-files) | [PutTableBucketMaintenanceConfiguration](https://docs.aws.amazon.com/AmazonS3/latest/API/API_s3Buckets_PutTableBucketMaintenanceConfiguration.html) |
| Unreferenced file removal | nonCurrentDays | Yes | No | 10 days | 1 days | N/A | [PutTableBucketMaintenanceConfiguration](https://docs.aws.amazon.com/AmazonS3/latest/API/API_s3Buckets_PutTableBucketMaintenanceConfiguration.html) |

> [!NOTE]
> S3 Tables applies the parquets row-group-default size of 128 MB.

Snippet taken from https://docs.aws.amazon.com/AmazonS3/latest/userguide/s3-tables-maintenance.html

```bash
aws s3tables put-table-maintenance-configuration \
   --table-bucket-arn arn:aws:s3tables:{{us-east-1}}:{{111122223333}}:bucket/amzn-s3-demo-table-bucket \
   --type icebergCompaction \
   --namespace {{mynamespace}} \
   --name {{testtable}} \
   --value='{"status":"disabled","settings":{"icebergCompaction":{"targetFileSizeMB":256}}}'
```

## Notes

- Corrected from the official docs: the source says "Snapshots will be preserved only when both criteria are satisfied: the minimum number of snapshots to keep and the specified retention period."; the `IcebergSnapshotManagementSettings` shape of the Amazon S3 Tables API model (https://github.com/aws/api-models-aws/blob/5f67801665323ce243c208079783ed895324e99a/models/s3tables/service/2018-05-10/s3tables-2018-05-10.json, as recorded in `references/api/s3tables/shapes-1.md`) states "The oldest snapshot expires when its age exceeds the `maxSnapshotAgeHours` and the total number of snapshots exceeds the value for the minimum number of snapshots to keep `minSnapshotsToKeep`.", so the bullet uses that sentence.
- Source inconsistency: this page says snapshot management is disabled when you configure a branch or tag-based retention policy, or a retention policy on the `metadata.json` file that is longer than the values configured through `PutTableMaintenanceConfiguration`; the table maintenance page of the same guide (https://docs.aws.amazon.com/AmazonS3/latest/userguide/s3-tables-maintenance.html, retrieved 2026-12-02) says that if `history.expire.max-snapshot-age-ms` or `history.expire.min-snapshots-to-keep` is set as an Apache Iceberg table property, snapshot management will fail for the entire table regardless of the configured value. The bullet is kept as in the source; see `s3-tables-maintenance.md` for the other statement.
- Source: https://docs.aws.amazon.com/AmazonS3/latest/userguide/s3-tables-considerations.html (Markdown twin https://docs.aws.amazon.com/AmazonS3/latest/userguide/s3-tables-considerations.md; retrieved 2026-12-02; guide Document history latest entry 2026-11-29)
- Snippet taken from https://docs.aws.amazon.com/AmazonS3/latest/userguide/s3-tables-maintenance.html (retrieved 2026-12-02): the source page has no code, so the example that turns compaction off with `PutTableMaintenanceConfiguration` is borrowed from the table maintenance page of this skill.

## Related

- [s3-tables-maintenance](./README.md)
- [S3 Tables maintenance](./s3-tables-maintenance-overview.md)
- [S3 Tables maintenance job status](./s3-tables-maintenance-status.md)
- [Maintenance for table buckets](./s3-table-buckets-maintenance.md)
- [Maintenance for tables](./s3-tables-maintenance.md)
- [Record expiration for tables](./s3-tables-record-expiration.md)
- [Cost optimization for tables with Intelligent-Tiering](./tables-intelligent-tiering.md)
- [Table namespaces](./s3-tables-namespace.md)
- [Creating a namespace](./s3-tables-namespace-create.md)
- [Delete a namespace](./s3-tables-namespace-delete.md)
