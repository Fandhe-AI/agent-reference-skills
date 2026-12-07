---
source: https://docs.aws.amazon.com/AmazonS3/latest/userguide/s3-tables-storage-lens-use-cases-maintenance.html
---

# Checking table health and maintenance

## Signature / Usage

Amazon Athena performs managed maintenance on your tables, including compaction, snapshot management, and unreferenced (orphan) file removal. You can use Amazon S3 Storage Lens for Tables to confirm that maintenance is configured, running, and succeeding.

Check maintenance settings (free tier)  
The **Summary** tab shows whether compaction, snapshot management, unreferenced file removal, and trim are enabled, along with their retention settings.

Track non-current storage  
If non-current file storage bytes keep growing, expired files may not be removed. Check whether snapshot management and unreferenced file removal are running and succeeding.

Compaction (advanced tier)  
On the **Maintenance** tab, use the compaction count for the last 24 hours, the success rate, and the compaction history to confirm that compaction runs regularly and succeeds. The compaction error count and the latest compaction job error status show failures.

Snapshot management (advanced tier)  
The snapshot management metrics show how many data, delete, manifest, manifest list, and statistics files snapshot expiration removed. The snapshot management error count shows failed jobs.

Unreferenced file removal (advanced tier)  
The unreferenced files deleted count shows how many unreferenced files were removed in the last 24 hours. The unreferenced file removal error count shows failed jobs.

Metadata and manifest read errors (advanced tier)  
The metadata file error count and manifest file error count identify tables whose metadata couldn't be read, which can result in missing metrics for those tables.

> [!NOTE]
> The compaction history includes the 100 most recent compaction events in a 24-hour period. Depending on when metrics are collected, an unreferenced file removal or snapshot management job might not appear in a given daily report. When this happens, it appears in the next report.

Snippet taken from https://docs.aws.amazon.com/AmazonS3/latest/userguide/s3-tables-storage-lens-s3-tables-querying.html

```sql
SELECT 
    table_bucket_name,
    table_namespace,
    table_name,
    live_data_file_0kb_to_128kb_count AS small_file_count,
    live_data_file_count,
    ROUND(100.0 * live_data_file_0kb_to_128kb_count 
        / NULLIF(live_data_file_count, 0), 2) AS small_file_percentage
FROM "s3tablescatalog/aws-s3"."s3tables_lens_my_config_exp"."table_health_metrics"
WHERE report_time = (
    SELECT MAX(report_time) 
    FROM "s3tablescatalog/aws-s3"."s3tables_lens_my_config_exp"."table_health_metrics"
)
    AND record_type = 'TABLE'
    AND live_data_file_count > 0
ORDER BY small_file_percentage DESC, small_file_count DESC
LIMIT 20;
```

### Optimizing query performance

Queries on Apache Iceberg tables slow down when a table has many small files, unevenly sized partitions, or a large amount of metadata to plan over. The following advanced tier metrics help you find these conditions and the tables they affect.

Small file accumulation  
Use the live small data file percentage, the data file size distribution, and the average live data file size. A high small file percentage, or a distribution weighted toward the smallest size ranges, means that compaction isn't keeping files near the target size. Confirm that compaction is enabled and that the compaction target file size suits the workload.

Partition skew  
Partition skew is the size of the largest partition divided by the average partition size. A high value means that a few partitions hold most of the data, so queries that scan those partitions do more work. On the **Partitions** tab, the partition small file percentage shows whether individual large partitions are also fragmented.

Metadata bloat  
Use the metadata and manifest file counts and storage bytes, and the total snapshot count. A growing number of manifest files or retained snapshots increases the metadata that query engines read during planning. Snapshot management settings control how many snapshots the table retains.

Delete file accumulation  
Use the delete file count and delete file storage bytes. Accumulated position and equality delete files add merge work at read time. Compaction removes them by rewriting the affected data files.

The dashboard also shows recommendations next to the relevant metrics. For example, when a table's average data file size is below the compaction target, Amazon S3 Storage Lens for Tables recommends confirming that compaction is enabled and that the target file size is set appropriately for the workload.

## Notes

- Source: https://docs.aws.amazon.com/AmazonS3/latest/userguide/s3-tables-storage-lens-use-cases-maintenance.html (Markdown twin https://docs.aws.amazon.com/AmazonS3/latest/userguide/s3-tables-storage-lens-use-cases-maintenance.md; retrieved 2026-12-02; guide Document history latest entry 2026-11-29)
- Source: https://docs.aws.amazon.com/AmazonS3/latest/userguide/s3-tables-storage-lens-use-cases-small-files.html (Markdown twin https://docs.aws.amazon.com/AmazonS3/latest/userguide/s3-tables-storage-lens-use-cases-small-files.md; retrieved 2026-12-02; guide Document history latest entry 2026-11-29): merged as "Optimizing query performance" (decision 2026-12-02).
- Snippet taken from https://docs.aws.amazon.com/AmazonS3/latest/userguide/s3-tables-storage-lens-s3-tables-querying.html (retrieved 2026-12-02): neither source page has code of its own, so this is the "Find tables with small-file fragmentation" query that finds compaction candidates from the exported `table_health_metrics` table.
- Source inconsistency: the source says "Amazon Athena performs managed maintenance on your tables, including compaction, snapshot management, and unreferenced (orphan) file removal"; the S3 Tables maintenance documentation (https://docs.aws.amazon.com/AmazonS3/latest/userguide/s3-tables-maintenance.html, retrieved 2026-12-02) states that "S3 Tables offers maintenance operations to enhance the management and performance of your individual tables. The following options are enabled by default for all tables in table buckets." The two pages name different actors; the text above is kept verbatim.

## Related

- [logging-and-monitoring](./README.md)
- [Optimizing table storage costs](./s3-tables-storage-lens-use-cases-growth-attribution.md)
- [Querying S3 Storage Lens data with analytics tools](./s3-tables-storage-lens-s3-tables-querying.md)
- [Amazon S3 Storage Lens for Tables metrics glossary](./s3-tables-storage-lens-metrics-glossary.md)
