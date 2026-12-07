---
source: https://docs.aws.amazon.com/AmazonS3/latest/userguide/s3-tables-storage-lens-s3-tables-schemas.html
---

# Amazon S3 Storage Lens for Tables export column schemas

## Signature / Usage

When you send Amazon S3 Storage Lens for Tables metrics to an AWS-managed S3 table bucket, the metrics are written as Apache Iceberg system tables. This page lists the physical column schema – the field name, data type, and description – for each system table.

Amazon S3 Storage Lens for Tables writes the system tables to the AWS-managed `aws-s3` table bucket in the `s3tablescatalog` catalog (`s3tablescatalog/aws-s3`), under the namespace `s3tables_lens_{{configuration-id}}_exp`. When the configuration ID contains an uppercase letter or a dot, the namespace name is normalized (lowercased, with each dot replaced by an underscore) and a seven-character hash suffix is appended, so the namespace has the form `s3tables_lens_{{configuration-id}}_exp_{{7-hex-hash}}`. For example, a configuration ID of `testConfigId` produces the namespace `s3tables_lens_testconfigid_exp_3321378`.

Amazon S3 Storage Lens for Tables organizes the metrics into the following system tables:
- `storage_metrics` – Free tier storage metrics. Always present.
- `table_properties` – Table ownership and maintenance-configuration properties. Free tier; always present.
- `activity_metrics` – Request and error activity metrics. Advanced tier; present when the activity category is enabled.
- `table_health_metrics` – Advanced storage, partition, and maintenance-outcome metrics. Advanced tier.
- `events` – Managed-maintenance event records for compaction and snapshot operations. Advanced tier.

Every system table begins with the following six base columns: `version_number`, `configuration_id`, `report_time`, `aws_account_id`, `aws_region`, and `storage_class`. In the `storage_metrics`, `table_properties`, `activity_metrics`, and `table_health_metrics` tables, these base columns are followed by the discriminator and identity columns and then the table-specific metric columns. The `events` table instead uses a single `event_type` discriminator and has no `record_type` or `record_value` columns. The columns that follow the base columns are listed in each of the following sections.

> [!NOTE]
> In the `storage_metrics`, `table_properties`, `activity_metrics`, and `table_health_metrics` tables, the `record_type` and `record_value` columns are discriminator columns that identify the aggregation level of each record, rather than metrics. The `int_access_tier` column, present only in the `storage_metrics` table, identifies the Intelligent-Tiering access tier. The identity columns (`table_bucket_name`, `table_namespace`, `table_name`, and `partition_id`) identify the table bucket, namespace, table, and partition that a record applies to. For the `record_type` values and how granularity affects which identity columns appear in a record, see [Understanding Amazon S3 Storage Lens for Tables](https://docs.aws.amazon.com/AmazonS3/latest/userguide/s3-tables-storage-lens-understanding.html).

Snippet taken from https://docs.aws.amazon.com/AmazonS3/latest/userguide/s3-tables-storage-lens-s3-tables-querying.html

```sql
SELECT 
    table_bucket_name,
    table_namespace,
    table_name,
    storage_bytes / POWER(1024, 3) AS storage_gb,
    table_file_count
FROM "s3tablescatalog/aws-s3"."s3tables_lens_my_config_exp"."storage_metrics"
WHERE report_time = (
    SELECT MAX(report_time) 
    FROM "s3tablescatalog/aws-s3"."s3tables_lens_my_config_exp"."storage_metrics"
)
    AND record_type = 'TABLE'
ORDER BY storage_gb DESC
LIMIT 10
```

## Options / Props

### Storage metrics table schema

The `storage_metrics` system table has the following columns. These are basic storage metrics that are collected for every configuration.

| Column name | Type | Description | 
| --- | --- | --- | 
| int\_access\_tier | string | The Intelligent-Tiering access tier that the record applies to, or null when the source reported no tier. | 
| record\_type | string | The aggregation level of the record. | 
| record\_value | string | A disambiguator for record types that have more than one record under them. | 
| table\_bucket\_name | string | The table bucket name. | 
| table\_namespace | string | The table namespace. | 
| table\_name | string | The table name. | 
| storage\_bytes | DECIMAL(38,0) | Total meterable storage bytes. | 
| table\_file\_count | long | Total number of files. | 
| delete\_file\_count | long | Number of delete files. | 
| delete\_file\_storage\_bytes | DECIMAL(38,0) | Total size in bytes of delete files. | 
| metadata\_file\_count | long | Number of metadata files. | 
| metadata\_file\_storage\_bytes | DECIMAL(38,0) | Total size in bytes of metadata files. | 
| data\_file\_count | long | Number of data files. | 
| data\_file\_storage\_bytes | DECIMAL(38,0) | Total size in bytes of data files. | 
| manifest\_file\_count | long | Number of manifest files. | 
| manifest\_file\_storage\_bytes | DECIMAL(38,0) | Total size in bytes of manifest files. | 
| non\_current\_file\_count | long | Number of non-current files. | 
| non\_current\_file\_storage\_bytes | DECIMAL(38,0) | Total size in bytes of non-current files. | 
| table\_count | long | Number of tables. Reported at the namespace, table bucket, and account aggregation levels. | 
| table\_namespace\_count | long | Number of namespaces. Reported at the table bucket and account aggregation levels. | 
| table\_bucket\_count | long | Number of table buckets. Reported at the account aggregation level. | 

### Table properties table schema

The `table_properties` system table has the following columns. These are table ownership and maintenance-configuration properties.

| Column name | Type | Description | 
| --- | --- | --- | 
| record\_type | string | The aggregation level of the record. | 
| record\_value | string | A disambiguator for record types that have more than one record under them. | 
| table\_owner | string | The table owner. | 
| table\_creation\_date | timestamptz | The date and time that the table was created. | 
| snapshot\_expiration\_min\_snapshots | long | The minimum number of snapshots to retain, from the snapshot expiration configuration. | 
| snapshot\_expiration\_hours | long | The snapshot retention period in hours, from the snapshot expiration configuration. | 
| non\_current\_files\_removal\_days | long | The number of days after which non-current files are removed. | 
| table\_compression\_algorithm | string | The compression algorithm used by the table. | 
| latest\_snapshot\_storage\_bytes | DECIMAL(38,0) | Storage bytes in the latest snapshot. | 
| table\_last\_update | timestamptz | The timestamp of the table's most recent commit, with its snapshot ID. | 
| compaction\_enabled | boolean | Whether compaction is enabled for the table. | 
| unreferenced\_file\_removal\_enabled | boolean | Whether unreferenced (orphan) file removal is enabled for the table. | 
| snapshot\_management\_enabled | boolean | Whether snapshot management (expiry) is enabled for the table. | 
| trim\_enabled | boolean | Whether trim is enabled or disabled for the table. | 
| trim\_expiry\_days | long | The trim expiry policy, in days, for the table. | 

### Activity metrics table schema

The `activity_metrics` system table has the following columns. These are request and error activity metrics. This table is populated only when you opt in to the activity tier.

| Column name | Type | Description | 
| --- | --- | --- | 
| record\_type | string | The aggregation level of the record. | 
| record\_value | string | A disambiguator for record types that have more than one record under them. | 
| table\_bucket\_name | string | The table bucket name. | 
| table\_namespace | string | The table namespace. | 
| table\_name | string | The table name. | 
| all\_request\_count | long | Total number of requests. | 
| get\_request\_count | long | Number of GET requests. | 
| put\_request\_count | long | Number of PUT requests. | 
| head\_request\_count | long | Number of HEAD requests. | 
| post\_request\_count | long | Number of POST requests. | 
| downloaded\_bytes | DECIMAL(38,0) | Total bytes downloaded. | 
| uploaded\_bytes | DECIMAL(38,0) | Total bytes uploaded. | 
| error\_4xx\_count | long | Number of 4xx error responses. | 
| error\_5xx\_count | long | Number of 5xx error responses. | 
| bad\_request\_error\_400\_count | long | Number of HTTP 400 (Bad Request) responses. | 
| forbidden\_error\_403\_count | long | Number of HTTP 403 (Forbidden) responses. | 
| internal\_server\_error\_500\_count | long | Number of HTTP 500 (Internal Server Error) responses. | 
| service\_unavailable\_error\_503\_count | long | Number of HTTP 503 (Service Unavailable) responses. | 
| average\_first\_byte\_latency | long | Average time to first byte. | 
| average\_total\_request\_latency | long | Average total request latency. | 
| update\_table\_metadata\_location\_request\_count | long | The number of UpdateTableMetadataLocation requests for the table. | 
| get\_table\_metadata\_location\_request\_count | long | The number of GetTableMetadataLocation requests for the table. | 

### Table health metrics table schema

The `table_health_metrics` system table has the following columns. These are advanced storage metrics that add live-file, partition, and maintenance-outcome detail. This table is populated only when you opt in to the advanced storage and maintenance tiers.

| Column name | Type | Description | 
| --- | --- | --- | 
| record\_type | string | The aggregation level of the record. | 
| record\_value | string | A disambiguator for record types that have more than one record under them. | 
| table\_bucket\_name | string | The table bucket name. | 
| table\_namespace | string | The table namespace. | 
| table\_name | string | The table name. | 
| partition\_id | string | The partition identifier, for partition-level records. | 
| live\_data\_and\_delete\_storage\_bytes | DECIMAL(38,0) | Total storage bytes for live data and delete files. | 
| live\_data\_and\_delete\_file\_count | long | Total count of live data and delete files. | 
| live\_data\_file\_count | long | Count of live data files. | 
| live\_data\_file\_storage\_bytes | DECIMAL(38,0) | Total size in bytes of live data files. | 
| live\_delete\_file\_count | long | Count of live delete files. | 
| live\_delete\_file\_storage\_bytes | DECIMAL(38,0) | Total size in bytes of live delete files. | 
| live\_metadata\_file\_count | long | Count of live metadata files. | 
| live\_metadata\_file\_storage\_bytes | DECIMAL(38,0) | Total size in bytes of live metadata files. | 
| live\_manifest\_file\_count | long | Count of live manifest files. | 
| live\_manifest\_file\_storage\_bytes | DECIMAL(38,0) | Total size in bytes of live manifest files. | 
| live\_data\_file\_0kb\_to\_128kb\_count | long | Count of live data files greater than 0 KB and up to 128 KB. | 
| live\_data\_file\_128kb\_to\_256kb\_count | long | Count of live data files greater than 128 KB and up to 256 KB. | 
| live\_data\_file\_256kb\_to\_512kb\_count | long | Count of live data files greater than 256 KB and up to 512 KB. | 
| live\_data\_file\_512kb\_to\_1mb\_count | long | Count of live data files greater than 512 KB and up to 1 MB. | 
| live\_data\_file\_1mb\_to\_2mb\_count | long | Count of live data files greater than 1 MB and up to 2 MB. | 
| live\_data\_file\_2mb\_to\_4mb\_count | long | Count of live data files greater than 2 MB and up to 4 MB. | 
| live\_data\_file\_4mb\_to\_8mb\_count | long | Count of live data files greater than 4 MB and up to 8 MB. | 
| live\_data\_file\_8mb\_to\_16mb\_count | long | Count of live data files greater than 8 MB and up to 16 MB. | 
| live\_data\_file\_16mb\_to\_32mb\_count | long | Count of live data files greater than 16 MB and up to 32 MB. | 
| live\_data\_file\_32mb\_to\_64mb\_count | long | Count of live data files greater than 32 MB and up to 64 MB. | 
| live\_data\_file\_64mb\_to\_128mb\_count | long | Count of live data files greater than 64 MB and up to 128 MB. | 
| live\_data\_file\_128mb\_to\_256mb\_count | long | Count of live data files greater than 128 MB and up to 256 MB. | 
| live\_data\_file\_256mb\_to\_512mb\_count | long | Count of live data files greater than 256 MB and up to 512 MB. | 
| live\_data\_file\_512mb\_to\_1gb\_count | long | Count of live data files greater than 512 MB and up to 1 GB. | 
| live\_data\_file\_1gb\_to\_2gb\_count | long | Count of live data files greater than 1 GB and up to 2 GB. | 
| live\_data\_file\_2gb\_to\_4gb\_count | long | Count of live data files greater than 2 GB and up to 4 GB. | 
| live\_data\_file\_larger\_than\_4gb\_count | long | Count of live data files greater than 4 GB. | 
| partition\_count | long | Total number of partitions. | 
| partition\_0kb\_to\_128kb\_count | long | Count of partitions greater than 0 KB and up to 128 KB. | 
| partition\_128kb\_to\_256kb\_count | long | Count of partitions greater than 128 KB and up to 256 KB. | 
| partition\_256kb\_to\_512kb\_count | long | Count of partitions greater than 256 KB and up to 512 KB. | 
| partition\_512kb\_to\_1mb\_count | long | Count of partitions greater than 512 KB and up to 1 MB. | 
| partition\_1mb\_to\_2mb\_count | long | Count of partitions greater than 1 MB and up to 2 MB. | 
| partition\_2mb\_to\_4mb\_count | long | Count of partitions greater than 2 MB and up to 4 MB. | 
| partition\_4mb\_to\_8mb\_count | long | Count of partitions greater than 4 MB and up to 8 MB. | 
| partition\_8mb\_to\_16mb\_count | long | Count of partitions greater than 8 MB and up to 16 MB. | 
| partition\_16mb\_to\_32mb\_count | long | Count of partitions greater than 16 MB and up to 32 MB. | 
| partition\_32mb\_to\_64mb\_count | long | Count of partitions greater than 32 MB and up to 64 MB. | 
| partition\_64mb\_to\_128mb\_count | long | Count of partitions greater than 64 MB and up to 128 MB. | 
| partition\_128mb\_to\_256mb\_count | long | Count of partitions greater than 128 MB and up to 256 MB. | 
| partition\_256mb\_to\_512mb\_count | long | Count of partitions greater than 256 MB and up to 512 MB. | 
| partition\_512mb\_to\_1gb\_count | long | Count of partitions greater than 512 MB and up to 1 GB. | 
| partition\_1gb\_to\_2gb\_count | long | Count of partitions greater than 1 GB and up to 2 GB. | 
| partition\_2gb\_to\_4gb\_count | long | Count of partitions greater than 2 GB and up to 4 GB. | 
| partition\_larger\_than\_4gb\_count | long | Count of partitions greater than 4 GB. | 
| partition\_skew | DECIMAL(38,4) | The partition skew ratio, computed as the largest partition size divided by the average partition size. | 
| partition\_storage\_bytes | DECIMAL(38,0) | Total storage bytes in the partition. | 
| partition\_data\_file\_count | long | Count of data files in the partition. | 
| partition\_delete\_file\_count | long | Count of delete files in the partition. | 
| average\_partition\_data\_file\_size | DECIMAL(38,4) | Average size in bytes of data files in the partition. | 
| partition\_delete\_file\_storage\_bytes | DECIMAL(38,0) | Total size in bytes of delete files in the partition. | 
| partition\_data\_file\_storage\_bytes | DECIMAL(38,0) | Total size in bytes of data files in the partition. | 
| average\_partition\_delete\_file\_size | DECIMAL(38,4) | Average size in bytes of delete files in the partition. | 
| partition\_data\_file\_0kb\_to\_128kb\_count | long | Count of partition data files greater than 0 KB and up to 128 KB. | 
| partition\_data\_file\_128kb\_to\_256kb\_count | long | Count of partition data files greater than 128 KB and up to 256 KB. | 
| partition\_data\_file\_256kb\_to\_512kb\_count | long | Count of partition data files greater than 256 KB and up to 512 KB. | 
| partition\_data\_file\_512kb\_to\_1mb\_count | long | Count of partition data files greater than 512 KB and up to 1 MB. | 
| partition\_data\_file\_1mb\_to\_2mb\_count | long | Count of partition data files greater than 1 MB and up to 2 MB. | 
| partition\_data\_file\_2mb\_to\_4mb\_count | long | Count of partition data files greater than 2 MB and up to 4 MB. | 
| partition\_data\_file\_4mb\_to\_8mb\_count | long | Count of partition data files greater than 4 MB and up to 8 MB. | 
| partition\_data\_file\_8mb\_to\_16mb\_count | long | Count of partition data files greater than 8 MB and up to 16 MB. | 
| partition\_data\_file\_16mb\_to\_32mb\_count | long | Count of partition data files greater than 16 MB and up to 32 MB. | 
| partition\_data\_file\_32mb\_to\_64mb\_count | long | Count of partition data files greater than 32 MB and up to 64 MB. | 
| partition\_data\_file\_64mb\_to\_128mb\_count | long | Count of partition data files greater than 64 MB and up to 128 MB. | 
| partition\_data\_file\_128mb\_to\_256mb\_count | long | Count of partition data files greater than 128 MB and up to 256 MB. | 
| partition\_data\_file\_256mb\_to\_512mb\_count | long | Count of partition data files greater than 256 MB and up to 512 MB. | 
| partition\_data\_file\_512mb\_to\_1gb\_count | long | Count of partition data files greater than 512 MB and up to 1 GB. | 
| partition\_data\_file\_1gb\_to\_2gb\_count | long | Count of partition data files greater than 1 GB and up to 2 GB. | 
| partition\_data\_file\_2gb\_to\_4gb\_count | long | Count of partition data files greater than 2 GB and up to 4 GB. | 
| partition\_data\_file\_larger\_than\_4gb\_count | long | Count of partition data files greater than 4 GB. | 
| snapshot\_count | long | Total number of snapshots. | 
| current\_snapshot\_storage\_bytes | DECIMAL(38,0) | The storage size, in bytes, of the table's current snapshot. | 
| compaction\_count | long | Total number of compaction operations. | 
| unreferenced\_files\_deleted\_count | long | Count of unreferenced (orphan) files deleted. | 
| latest\_unreferenced\_file\_removal\_job\_error\_message | string | The error message from the most recent unreferenced (orphan) file removal job. | 
| snapshot\_management\_job\_deleted\_data\_files\_count | long | Count of data files deleted by snapshot expiry. | 
| snapshot\_management\_job\_deleted\_position\_delete\_files\_count | long | Count of position delete files deleted by snapshot expiry. | 
| snapshot\_management\_job\_deleted\_equality\_delete\_files\_count | long | Count of equality delete files deleted by snapshot expiry. | 
| snapshot\_management\_job\_deleted\_manifest\_file\_count | long | Count of manifest files deleted by snapshot expiry. | 
| snapshot\_management\_job\_deleted\_manifest\_lists\_count | long | Count of manifest lists deleted by snapshot expiry. | 
| snapshot\_management\_job\_deleted\_statistics\_files\_count | long | Count of statistics files deleted by snapshot expiry. | 
| latest\_snapshot\_management\_job\_error\_message | string | The error message from the most recent snapshot management (expiry) job. | 
| metadata\_file\_error\_count | long | Count of metadata file errors. | 
| manifest\_file\_error\_count | long | Count of manifest file errors. | 
| compaction\_error\_count | long | Count of compaction errors. | 
| latest\_compaction\_job\_error\_status | string | The error status of the most recent compaction job. | 
| unreferenced\_file\_removal\_error\_count | long | Count of unreferenced (orphan) file removal job errors. | 
| latest\_unreferenced\_file\_removal\_job\_error\_status | string | The error status of the most recent unreferenced (orphan) file removal job. | 
| snapshot\_management\_error\_count | long | Count of snapshot management (expiry) errors. | 
| latest\_snapshot\_management\_job\_error\_status | string | The error status of the most recent snapshot management (expiry) job. | 

### Events table schema

The `events` system table has the following columns. These are managed-maintenance event records for compaction and snapshot operations. This table is populated only when you opt in to the maintenance tier.

| Column name | Type | Description | 
| --- | --- | --- | 
| event\_type | string | The type of maintenance event. | 
| table\_bucket\_name | string | The table bucket name. | 
| table\_namespace | string | The table namespace. | 
| table\_name | string | The table name. | 
| snapshot\_id | string | The snapshot identifier. | 
| compaction\_timestamp | timestamptz | The date and time of the compaction operation. | 
| compaction\_duration | long | The duration of the compaction operation, in milliseconds. | 
| compaction\_target\_file\_size | long | The target file size in bytes for the compaction operation. | 
| compaction\_data\_files\_added | long | Number of data files added by the compaction operation. | 
| compaction\_data\_files\_removed | long | Number of data files removed by the compaction operation. | 
| compaction\_delete\_files\_removed | long | Number of delete files removed by the compaction operation. | 
| compaction\_objects\_count | long | The total files processed by the compaction operation. | 
| compaction\_bytes\_processed | long | Number of bytes processed by the compaction operation. | 
| compaction\_type | string | The compaction strategy: auto, binpack, sort, or z-order. | 
| compaction\_job\_error\_message | string | The error message from the compaction job. | 
| snapshot\_timestamp | timestamptz | The date and time of the snapshot operation. | 
| snapshot\_operation | string | The snapshot operation. | 
| records\_added\_per\_snapshot | long | Number of records added in the snapshot. | 
| records\_deleted\_per\_snapshot | long | Number of records deleted in the snapshot. | 
| data\_file\_count\_per\_snapshot | long | Number of data files in the snapshot. | 
| delete\_file\_count\_per\_snapshot | long | Number of delete files in the snapshot. | 
| added\_data\_file\_entries\_per\_snapshot | long | Number of data file entries added in the snapshot. | 
| removed\_data\_file\_entries\_per\_snapshot | long | Number of data file entries removed in the snapshot. | 
| added\_delete\_file\_entries\_per\_snapshot | long | Number of delete file entries added in the snapshot. | 
| removed\_delete\_file\_entries\_per\_snapshot | long | Number of delete file entries removed in the snapshot. | 

## Notes

- Source: https://docs.aws.amazon.com/AmazonS3/latest/userguide/s3-tables-storage-lens-s3-tables-schemas.html (Markdown twin https://docs.aws.amazon.com/AmazonS3/latest/userguide/s3-tables-storage-lens-s3-tables-schemas.md; retrieved 2026-12-02; guide Document history latest entry 2026-11-29)
- Snippet taken from https://docs.aws.amazon.com/AmazonS3/latest/userguide/s3-tables-storage-lens-s3-tables-querying.html (retrieved 2026-12-02): the source page has no code of its own, so this is the "Query top storage-consuming tables" query that reads the `storage_metrics` columns listed below.
- The source marks user input placeholders with `{{...}}` (and `{{{{...}}}}` where the value sits inside another placeholder); they are kept verbatim.

## Related

- [logging-and-monitoring](./README.md)
- [Table naming for S3 Storage Lens export to S3 Tables](./s3-tables-storage-lens-s3-tables-naming.md)
- [Querying S3 Storage Lens data with analytics tools](./s3-tables-storage-lens-s3-tables-querying.md)
- [Amazon S3 Storage Lens for Tables metrics glossary](./s3-tables-storage-lens-metrics-glossary.md)
- [Understanding the Amazon S3 Storage Lens for Tables export schemas](./s3-tables-storage-lens-understanding-metrics-export-schema.md)
