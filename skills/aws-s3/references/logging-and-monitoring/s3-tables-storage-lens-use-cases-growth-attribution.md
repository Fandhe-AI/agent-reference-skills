---
source: https://docs.aws.amazon.com/AmazonS3/latest/userguide/s3-tables-storage-lens-use-cases-growth-attribution.html
---

# Optimizing table storage costs

## Signature / Usage

When table storage grows unexpectedly, you can use Amazon S3 Storage Lens for Tables to find where the growth is, what kind of files are driving it, and which retention settings you can adjust.

Find the increase  
On the **Overview** tab, use the **Trends** section to track total storage over time. In the **Dashboard snapshot**, use **% change** (day over day, week over week, or month over month) to spot sudden increases.

Narrow it to specific tables  
Use the **Account**, **Region**, **Storage class**, **Bucket**, **Namespace**, and **Tables** tabs, or the Top 10 lists, to narrow the growth to specific table buckets, namespaces, and tables.

Identify the type of storage that is growing  
In the **Table detail** view, compare data, delete, metadata, manifest, and non-current file storage bytes. Growth in non-current file storage bytes means storage is retained for files that the current snapshot no longer references.

Find growing partitions (advanced tier)  
On the **Partitions** tab, the top 100 partitions table shows which partitions hold the most storage, so you can see where growth is concentrated within a table.

Adjust retention settings  
The **Summary** tab shows the table's snapshot expiration settings (minimum snapshots and maximum snapshot age in hours) and its non-current files removal days. If non-current storage is high, consider shortening snapshot retention or the unreferenced file removal window, within your recovery and time travel requirements. For more information, see [Maintenance for tables](https://docs.aws.amazon.com/AmazonS3/latest/userguide/s3-tables-maintenance.html).

> [!NOTE]
> Amazon S3 Storage Lens for Tables metrics are intended for visibility and directional estimates. Use the AWS Cost and Usage Report for billing.

Snippet taken from https://docs.aws.amazon.com/AmazonS3/latest/userguide/s3-tables-storage-lens-s3-tables-querying.html

```sql
SELECT 
    CAST(report_time AS date) AS report_date,
    SUM(storage_bytes) / POWER(1024, 3) AS total_storage_gb
FROM "s3tablescatalog/aws-s3"."s3tables_lens_my_config_exp"."storage_metrics"
WHERE report_time >= current_date - interval '30' day
    AND record_type = 'ACCOUNT'
GROUP BY CAST(report_time AS date)
ORDER BY report_date DESC;
```

## Notes

- Source: https://docs.aws.amazon.com/AmazonS3/latest/userguide/s3-tables-storage-lens-use-cases-growth-attribution.html (Markdown twin https://docs.aws.amazon.com/AmazonS3/latest/userguide/s3-tables-storage-lens-use-cases-growth-attribution.md; retrieved 2026-12-02; guide Document history latest entry 2026-11-29)
- Snippet taken from https://docs.aws.amazon.com/AmazonS3/latest/userguide/s3-tables-storage-lens-s3-tables-querying.html (retrieved 2026-12-02): the source page has no code of its own, so this is the "Analyze storage growth over time" query that applies the same growth analysis to the exported `storage_metrics` table.

## Related

- [logging-and-monitoring](./README.md)
- [Checking table health and maintenance](./s3-tables-storage-lens-use-cases-maintenance.md)
- [Amazon S3 Storage Lens for Tables export column schemas](./s3-tables-storage-lens-s3-tables-schemas.md)
- [Querying S3 Storage Lens data with analytics tools](./s3-tables-storage-lens-s3-tables-querying.md)
- [Amazon S3 Storage Lens for Tables metrics glossary](./s3-tables-storage-lens-metrics-glossary.md)
