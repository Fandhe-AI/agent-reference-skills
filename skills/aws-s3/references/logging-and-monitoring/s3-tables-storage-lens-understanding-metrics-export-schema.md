---
source: https://docs.aws.amazon.com/AmazonS3/latest/userguide/s3-tables-storage-lens-understanding-metrics-export-schema.html
---

# Understanding the Amazon S3 Storage Lens for Tables export schemas

## Signature / Usage

Amazon S3 Storage Lens for Tables delivers two reports per day to your general purpose bucket: a metrics report and a maintenance events report. Each report has its own schema, described in the following sections. The schema differs from Amazon S3 Storage Lens for general purpose buckets: the records are keyed to table buckets, namespaces, and tables, and the `record_type` values reflect the table hierarchy.

### Export schemas for Amazon S3 Tables

When you send metrics exports to an AWS-managed S3 table bucket, Amazon S3 Storage Lens for Tables writes the metrics as Apache Iceberg system tables in the `s3tablescatalog` catalog, in the `aws-s3` table bucket (`s3tablescatalog/aws-s3`), under the namespace `s3tables_lens_{{configuration-id}}_exp`. The metrics are organized into the `storage_metrics`, `table_properties`, `activity_metrics`, `table_health_metrics`, and `events` system tables.

For the full column schema – the column name, data type, and description of each column in every system table – see [Amazon S3 Storage Lens for Tables export column schemas](https://docs.aws.amazon.com/AmazonS3/latest/userguide/s3-tables-storage-lens-s3-tables-schemas.html).

Snippet taken from https://docs.aws.amazon.com/AmazonS3/latest/userguide/s3-tables-storage-lens-whatis-metrics-export-manifest.html

```json
{
   "sourceAccountId": "{{111122223333}}",
   "configId": "{{example-dashboard-configuration-id}}",
   "destinationBucket": "arn:aws:s3:::{{{{amzn-s3-demo-destination-bucket}}}}",
   "reportVersion": "V_1",
   "reportDate": "2025-11-03",
   "reportFormat": "CSV",
   "metricReportSchema": "version_number,configuration_id,report_date,aws_account_number,aws_region,storage_class,int_access_tier,record_type,record_value,table_bucket_name,table_namespace,table_name,metric_name,metric_value",
   "eventReportSchema": "version_number,configuration_id,report_date,aws_account_number,aws_region,storage_class,table_bucket_name,table_namespace,table_name,event_type,event",
   "metricReportFiles": [
        {
            "key": "DestinationPrefix/StorageLensTables/111122223333/example-dashboard-configuration-id/V_1/reports/dt=2025-11-03/metrics/EXAMPLE1234-56ab-78cd-90ef-EXAMPLE11111.csv",
            "size": 1603959,
            "md5Checksum": "2177e775870def72b8d84febe1ad3574"
        }
   ],
   "eventReportFiles": [
        {
            "key": "DestinationPrefix/StorageLensTables/111122223333/example-dashboard-configuration-id/V_1/reports/dt=2025-11-03/events/EXAMPLE1234-56ab-78cd-90ef-EXAMPLE11112.csv",
            "size": 131332,
            "md5Checksum": "4444e775870def72b8d84febe1ad3222"
        }
   ]
}
```

## Options / Props

### Metrics report schema

The metrics report applies to the general, storage, table property, activity, and error metrics. It has the following columns:

| Column name | Type | Description | 
| --- | --- | --- | 
| version\_number | string | The version of the schema. | 
| configuration\_id | string | Amazon S3 Storage Lens for Tables configuration name. | 
| report\_date | string | Date the report refers to. | 
| aws\_account\_number | string | Account ID the entry refers to. | 
| aws\_region | string | Region. | 
| storage\_class | string | Storage class. | 
| int\_access\_tier | string | The S3 Intelligent-Tiering access tier that the row applies to. This value is empty for rows that aren't specific to an Intelligent-Tiering tier. | 
| record\_type | string | Level of aggregation of the data. Values: ACCOUNT, BUCKET, NAMESPACE, TABLE, PARTITION. | 
| record\_value | string | Disambiguator for record types that have more than one record under them. | 
| table\_bucket\_name | string | Table bucket name. | 
| table\_namespace | string | Table namespace. | 
| table\_name | string | Table name. | 
| metric\_name | string | The name of the metric that is being reported. | 
| metric\_value | string | The value of the metric that is being reported. | 

### Maintenance events report schema

The maintenance events report contains compaction and snapshot events, identified by the `event_type` values `COMPACTION` and `SNAPSHOT`. It has the following columns:

| Column name | Type | Description | 
| --- | --- | --- | 
| version\_number | string | The version of the schema. | 
| configuration\_id | string | Amazon S3 Storage Lens for Tables configuration name. | 
| report\_date | string | Date the report refers to. | 
| aws\_account\_number | string | Account ID the entry refers to. | 
| aws\_region | string | Region. | 
| storage\_class | string | Storage class. | 
| table\_bucket\_name | string | Table bucket name. | 
| table\_namespace | string | Table namespace. | 
| table\_name | string | Table name. | 
| event\_type | string | Type of maintenance event. Values: COMPACTION, SNAPSHOT. | 
| event | string | The event details, as a JSON string. | 

## Notes

- Source: https://docs.aws.amazon.com/AmazonS3/latest/userguide/s3-tables-storage-lens-understanding-metrics-export-schema.html (Markdown twin https://docs.aws.amazon.com/AmazonS3/latest/userguide/s3-tables-storage-lens-understanding-metrics-export-schema.md; retrieved 2026-12-02; guide Document history latest entry 2026-11-29)
- Snippet taken from https://docs.aws.amazon.com/AmazonS3/latest/userguide/s3-tables-storage-lens-whatis-metrics-export-manifest.html (retrieved 2026-12-02): its `metricReportSchema` and `eventReportSchema` properties show the columns of the two export reports described on this page.

## Related

- [logging-and-monitoring](./README.md)
- [Logging with AWS CloudTrail for S3 Tables](./s3-tables-logging.md)
- [AWS CloudTrail data event log file examples for S3 Tables](./s3-tables-log-files.md)
- [Logging requests for S3 Tables using server access logging](./s3-tables-server-logs.md)
- [Monitoring metrics with Amazon CloudWatch](./s3-tables-cloudwatch-metrics.md)
- [Metrics and dimensions](./s3-tables-metrics-dimensions.md)
- [Accessing CloudWatch metrics](./s3-tables-accessing-cloudwatch-metrics.md)
- [Managing CloudWatch metrics](./s3-tables-managing-cloudwatch-metrics.md)
- [Gaining visibility into your S3 Tables storage activity and usage with Amazon S3 Storage Lens for Tables](./s3-tables-storage-lens.md)
- [Understanding Amazon S3 Storage Lens for Tables](./s3-tables-storage-lens-understanding.md)
- [Amazon S3 Storage Lens for Tables metrics glossary](./s3-tables-storage-lens-metrics-glossary.md)
- [Setting Amazon S3 Storage Lens for Tables permissions](./s3-tables-storage-lens-permissions.md)
- [Create an Amazon S3 Storage Lens for Tables dashboard](./s3-tables-storage-lens-creating.md)
- [Update an Amazon S3 Storage Lens for Tables dashboard](./s3-tables-storage-lens-editing.md)
- [Disable an Amazon S3 Storage Lens for Tables dashboard](./s3-tables-storage-lens-disabling.md)
- [Delete an Amazon S3 Storage Lens for Tables dashboard](./s3-tables-storage-lens-deleting.md)
- [List Amazon S3 Storage Lens for Tables dashboards](./s3-tables-storage-lens-listing.md)
- [View an Amazon S3 Storage Lens for Tables dashboard configuration details](./s3-tables-storage-lens-viewing.md)
- [Managing AWS resource tags with Amazon S3 Storage Lens for Tables](./s3-tables-storage-lens-manage-tags.md)
- [Add AWS resource tags to a configuration](./s3-tables-storage-lens-add-tags.md)
- [Retrieve AWS resource tags for a configuration](./s3-tables-storage-lens-get-tags.md)
- [Update AWS resource tags for a configuration](./s3-tables-storage-lens-update-tags.md)
- [Delete AWS resource tags from a configuration](./s3-tables-storage-lens-delete-tags.md)
- [Helper files for using Amazon S3 Storage Lens for Tables](./s3-tables-storage-lens-helper-files.md)
- [Viewing S3 Storage Lens for Tables metrics on the dashboards](./s3-tables-storage-lens-view-metrics-dashboard.md)
- [Using an AWS KMS key to encrypt your metrics exports](./s3-tables-storage-lens-encrypt-permissions.md)
- [Destination bucket policy for your metrics exports](./s3-tables-storage-lens-export-bucket-policy.md)
- [What is an Amazon S3 Storage Lens for Tables export manifest?](./s3-tables-storage-lens-whatis-metrics-export-manifest.md)
