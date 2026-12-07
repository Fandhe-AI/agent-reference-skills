---
source: https://docs.aws.amazon.com/AmazonS3/latest/userguide/s3-tables-storage-lens-whatis-metrics-export-manifest.html
---

# What is an Amazon S3 Storage Lens for Tables export manifest?

## Signature / Usage

Amazon S3 Storage Lens for Tables daily metrics exports in general purpose buckets may be split into multiple files due to the large amount of data aggregated. The manifest file `manifest.json` describes where the metrics export files for that day are located. Whenever a new export is delivered, it's accompanied by a new manifest. Each manifest provides metadata and other basic information about the export.

Unlike Amazon S3 Storage Lens for general purpose buckets, which uses a single metrics report, Amazon S3 Storage Lens for Tables delivers two reports per day: a metrics report and a maintenance events report. The manifest describes both. The manifest information includes the following properties:
- `sourceAccountId` – The account ID of the configuration owner.
- `configId` – A unique identifier for the dashboard.
- `destinationBucket` – The destination bucket Amazon Resource Name (ARN) that the metrics export is placed in.
- `reportVersion` – The version of the export.
- `reportDate` – The date of the report.
- `reportFormat` – The format of the report.
- `metricReportSchema` – The schema of the metrics report.
- `eventReportSchema` – The schema of the maintenance events report.
- `metricReportFiles` – The list of metrics report files in the destination bucket.
- `eventReportFiles` – The list of maintenance events report files in the destination bucket.

Manifest destination path example:

```xml
DestinationPrefix/StorageLensTables/{{111122223333}}/{{example-dashboard-configuration-id}}/V_1/manifests/dt=2025-11-03/manifest.json
```

The following example shows a `manifest.json` file for an Amazon S3 Storage Lens for Tables metrics export:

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

You can configure your metrics export to be generated as part of your dashboard configuration in the Amazon S3 console or by using the AWS CLI and SDKs.

## Notes

- Source: https://docs.aws.amazon.com/AmazonS3/latest/userguide/s3-tables-storage-lens-whatis-metrics-export-manifest.html (Markdown twin https://docs.aws.amazon.com/AmazonS3/latest/userguide/s3-tables-storage-lens-whatis-metrics-export-manifest.md; retrieved 2026-12-02; guide Document history latest entry 2026-11-29)
- The source marks user input placeholders with `{{...}}` (and `{{{{...}}}}` where the value sits inside another placeholder); they are kept verbatim.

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
- [Understanding the Amazon S3 Storage Lens for Tables export schemas](./s3-tables-storage-lens-understanding-metrics-export-schema.md)
