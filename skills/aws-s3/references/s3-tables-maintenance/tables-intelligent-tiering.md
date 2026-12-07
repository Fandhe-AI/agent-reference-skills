---
source: https://docs.aws.amazon.com/AmazonS3/latest/userguide/tables-intelligent-tiering.html
---

# Cost optimization for tables with Intelligent-Tiering

## Signature / Usage

You can automatically optimize storage costs for tables by using S3 Intelligent-Tiering. The S3 Tables Intelligent-Tiering storage class automatically moves data to the most cost-effective access tier when access patterns change. When you use S3 Intelligent-Tiering, data accessed less frequently is automatically moved to lower-cost tiers, and moved back to the Frequent Access tier whenever you access it again.

All data is moved between tiers without retrieval fees, performance impact, or changes to availability. Additionally, table maintenance operations such as compaction are optimized based on access patterns, processing only actively accessed data in the Frequent Access tier while reducing maintenance costs on less frequently accessed data in lower-cost tiers.

### S3 Tables Intelligent-Tiering access tiers

When your table is stored in the S3 Intelligent-Tiering storage class, Amazon S3 continuously monitors access patterns and automatically moves table data between access tiers.

Tiering happens at the individual file level, so a single table can have files in different tiers based on access patterns. Table data is automatically moved to one of the following access tiers based on access patterns:
- **Frequent Access**: The default tier for all files. Files in other tiers automatically move back to the Frequent Access tier when accessed.
- **Infrequent Access**: If you do not access a file for 30 consecutive days, it moves to the Infrequent Access tier.
- **Archive Instant Access**: If you do not access a file for 90 consecutive days, it moves to the Archive Instant Access tier.

All tiers provide millisecond latency, high throughput performance, and are designed for 99.9% availability and 99.999999999% durability.

### Auto-tiering behavior with S3 Intelligent-Tiering

The following actions constitute access that automatically moves files from the Infrequent Access tier or the Archive Instant Access tier back to the Frequent Access tier:
- Any read or write operations on table data or metadata files using `GetObject`, `PutObject`, or `CompleteMultipartUpload` actions
- `LoadTable` or `UpdateTable` actions using [Iceberg REST API Operations](https://docs.aws.amazon.com/AmazonS3/latest/userguide/s3-tables-integrating-open-source.html#endpoint-supported-api)
- S3 Tables replication operations

Other actions don't constitute access that automatically moves files from the Infrequent Access tier or the Archive Instant Access tier back to the Frequent Access tier.

> [!NOTE]
> Files smaller than 128 KB are not eligible for auto-tiering and remain in the Frequent Access tier. Compaction may combine these files into fewer, larger objects and commit them back to your table as a new snapshot. The newly compacted files become eligible for auto-tiering if the new file is 128 KB or larger.

#### Table maintenance behavior

Automatic table maintenance operations performed by Amazon S3, such as snapshot management, unreferenced file removal, and record expiration, continue to run on your tables regardless of tier. Compaction runs only on files in the Frequent Access tier, optimizing performance for frequently accessed data while reducing maintenance costs on data in lower-cost tiers.

Maintenance operations do not affect the access tier of files in your table. Reads performed by maintenance operations do not cause files to change tiers. However, if a maintenance operation, such as compaction or record expiration, writes a new file, that file is created in the Frequent Access tier.

> [!NOTE]
> Because compaction only processes files in the Frequent Access tier, delete operations on data in lower-cost tiers create delete files that are not automatically compacted. These delete files become eligible for compaction when the associated data files are accessed and move back to the Frequent Access tier. For tables that are not frequently accessed, you can manually run compaction using Amazon EMR to compact these delete files with their associated data files. For more information, see [Maintaining tables by using compaction](https://docs.aws.amazon.com/prescriptive-guidance/latest/apache-iceberg-on-aws/best-practices-compaction.html#compaction-emr-glue). You can monitor file growth in your table using Amazon CloudWatch metrics to determine when manual compaction may be beneficial.

### Specifying S3 Intelligent-Tiering as your storage class

By default, all tables are created in the S3 Standard storage class and cannot be moved to S3 Intelligent-Tiering. To use S3 Intelligent-Tiering, you must specify it at table creation. You can also set S3 Intelligent-Tiering as the default storage class for your table bucket to automatically store any new tables created there in the S3 Intelligent-Tiering storage class.

#### Specifying S3 Intelligent-Tiering for table buckets

You can specify S3 Intelligent-Tiering as the default storage class when creating a new table bucket by using the `storageClassConfiguration` request body member of the `CreateTableBucket` operation.

To check the default storage class on an existing table bucket, use the `GetTableBucketStorageClass` operation. To modify the default storage class of an existing table bucket, use the `PutTableBucketStorageClass` operation.

> [!NOTE]
> When you modify the default storage class on a table bucket, that setting applies only to new tables created in that bucket. The storage class for pre-existing tables is not changed.

#### Specifying S3 Intelligent-Tiering for tables

You can specify S3 Intelligent-Tiering as the storage class when creating a new table using the `storageClassConfiguration` request body member of the `CreateTable` operation.

If you do not specify a storage class at table creation, the table is created in the default storage class configured on the table bucket at that time. Once a table is created, you cannot modify its storage class.

To check the default storage class on an existing table bucket, use the `GetTableBucketStorageClass` operation.

### Monitoring storage usage

You can view your storage usage breakdown by access tier in the AWS Cost and Usage Reports for your account. For more information, see [Creating Cost and Usage Reports](https://docs.aws.amazon.com/cur/latest/userguide/creating-cur.html) in the *AWS Data Exports User Guide*.

The following usage types are available in your billing reports:

| Usage Type | Unit | Granularity | Description |
| --- | --- | --- | --- |
| {{region}}-Tables-TimedStorage-INT-FA-ByteHrs | GB-Month | Daily | The number of GB-months that data was stored in the S3 Intelligent-Tiering Frequent Access of S3 Intelligent-Tiering storage |
| {{region}}-Tables-TimedStorage-INT-IA-ByteHrs | GB-Month | Daily | The number of GB-months that data was stored in the S3 Intelligent-Tiering Infrequent Access of S3 Intelligent-Tiering storage |
| {{region}}-Tables-TimedStorage-INT-AIA-ByteHrs | GB-Month | Daily | The number of GB-months that data was stored in the S3 Intelligent-Tiering Archive Instant Access of S3 Intelligent-Tiering storage |
| {{region}}-Tables-Requests-INT-Tier1 | Count | Hourly | The number of PUT, COPY, or POST requests on S3 Tables Intelligent-Tiering objects |
| {{region}}-Tables-Requests-INT-Tier2 | Count | Hourly | The number of GET and all other non-Tier1 requests for S3 Tables Intelligent-Tiering objects |

Snippet taken from https://docs.aws.amazon.com/AmazonS3/latest/userguide/s3-tables-buckets-create.html

```bash
aws s3tables create-table-bucket \
    --region {{us-east-2}} \
    --name {{{{amzn-s3-demo-bucket1}}}}
```

## Notes

- Corrected from the official docs: the source says "`storage-class-configuration` header with"; the `CreateTableBucket` and `CreateTable` operations of the Amazon S3 Tables API model (https://github.com/aws/api-models-aws/blob/5f67801665323ce243c208079783ed895324e99a/models/s3tables/service/2018-05-10/s3tables-2018-05-10.json, as recorded in `references/api/s3tables/operations-1.md`) list `storageClassConfiguration` as a request body member (`In`: body), not an HTTP header, so the body says "`storageClassConfiguration` request body member of".
- Source: https://docs.aws.amazon.com/AmazonS3/latest/userguide/tables-intelligent-tiering.html (Markdown twin https://docs.aws.amazon.com/AmazonS3/latest/userguide/tables-intelligent-tiering.md; retrieved 2026-12-02; guide Document history latest entry 2026-11-29)
- Snippet taken from https://docs.aws.amazon.com/AmazonS3/latest/userguide/s3-tables-buckets-create.html (retrieved 2026-12-02): the source page has no code, so a `create-table-bucket` example is borrowed from the table bucket creation page of this skill, the call that the storage class setting of a new table bucket belongs to.

## Related

- [s3-tables-maintenance](./README.md)
- [S3 Tables maintenance](./s3-tables-maintenance-overview.md)
- [S3 Tables maintenance job status](./s3-tables-maintenance-status.md)
- [Maintenance for table buckets](./s3-table-buckets-maintenance.md)
- [Maintenance for tables](./s3-tables-maintenance.md)
- [Record expiration for tables](./s3-tables-record-expiration.md)
- [Considerations and limitations for maintenance jobs](./s3-tables-considerations.md)
- [Table namespaces](./s3-tables-namespace.md)
- [Creating a namespace](./s3-tables-namespace-create.md)
- [Delete a namespace](./s3-tables-namespace-delete.md)
