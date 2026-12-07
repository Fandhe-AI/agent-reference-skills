---
source: https://docs.aws.amazon.com/AmazonS3/latest/userguide/s3-tables-storage-lens.html
---

# Gaining visibility into your S3 Tables storage activity and usage with Amazon S3 Storage Lens for Tables

## Signature / Usage

Amazon S3 Storage Lens for Tables is a cloud-storage analytics feature that you can use to gain visibility into the storage, activity, and maintenance of your S3 Tables. It measures your table buckets and the Apache Iceberg tables inside them, and it refreshes those metrics one time per day.

You can use Amazon S3 Storage Lens for Tables metrics to answer questions about your tables – for example, which tables are growing fastest and hold the most data, how many small files a table accumulates and whether managed compaction is keeping up, which tables are read and written the most, and how storage and activity break down across your table buckets, namespaces, and accounts.

Amazon S3 Storage Lens for Tables provides an interactive dashboard in the Amazon S3 console that you can use to visualize insights and trends and drill down at the account, table bucket, namespace, or table level. You can also send a daily metrics report as CSV or Apache Parquet files to a general purpose bucket that you own, or export the metrics directly to an AWS managed S3 table bucket as Apache Iceberg tables.

> [!NOTE]
> Amazon S3 Storage Lens for Tables reports on your **table buckets**. Amazon S3 Storage Lens (general purpose) reports on your **general purpose buckets** – the standard buckets that hold objects. The two are separate variants of S3 Storage Lens that measure different resources. To gain visibility into your general purpose buckets, see [Monitoring your storage activity and usage with Amazon S3 Storage Lens](https://docs.aws.amazon.com/AmazonS3/latest/userguide/storage_lens.html).

### Amazon S3 Storage Lens for Tables metrics and features

Amazon S3 Storage Lens for Tables provides an interactive default dashboard that is updated one time per day. Amazon S3 preconfigures this dashboard to summarize the insights and trends for your account. To create additional dashboards or an export, and to scope them by table bucket and AWS Region, you create an Amazon S3 Storage Lens for Tables configuration by using the Amazon S3 console, the AWS CLI, or the API. When you create or edit a configuration, you choose your scope and your metrics: the free tier is included, and the advanced tier is opt-in. The advanced tier adds storage, activity, and maintenance metrics.

Amazon S3 Storage Lens for Tables reports each metric category across organization, account, AWS Region, storage class, table bucket, namespace, and table, so that you can move from a single table up to your whole organization. When you turn on the advanced tier, Amazon S3 Storage Lens for Tables also reports finer detail, including per-partition and per-snapshot records, file size distributions, and the percentage of small files. For pricing, see [Amazon S3 pricing](https://aws.amazon.com/s3/pricing).

**Metrics categories**  
Amazon S3 Storage Lens for Tables collects three categories of metrics:
- **Storage** – How much data your tables store. Storage metrics report meterable bytes and file counts, broken down by Iceberg file type (data files, delete files, metadata files, and manifest files), together with the maintenance settings that are in effect for each table.
- **Activity** – How your tables are accessed. Activity metrics report request counts by request type, bytes uploaded and downloaded, error counts by status code, and request latency.
- **Maintenance** – What managed table maintenance did. Maintenance metrics report the outcomes of compaction, orphan (unreferenced) file deletion, and snapshot expiration, including the files each operation removed and any errors it encountered.

For every field in every metric category, see [Amazon S3 Storage Lens for Tables metrics glossary](https://docs.aws.amazon.com/AmazonS3/latest/userguide/s3-tables-storage-lens-metrics-glossary.html).

**Metrics export**

An export is optional – the dashboards work without one. When you turn on an export, Amazon S3 delivers the same daily metrics to you in one or both of the following forms:
- **Report files in a general purpose bucket that you own.** Amazon S3 delivers daily reports as CSV or Apache Parquet files, along with a manifest that lists them, under a prefix that you choose in a bucket that you own. You keep full control of their retention, access, and encryption, and you can query them with tools such as Amazon Athena.
- **Apache Iceberg tables in S3 Tables.** Amazon S3 delivers your metrics as Iceberg tables in an AWS managed table bucket. Because the schema travels with the tables, you can query them with an analytics engine that integrates with S3 Tables without first defining a schema.

For the export formats, the report layout, the Iceberg table names, and query examples, see [Viewing metrics in AWS managed S3 Tables](https://docs.aws.amazon.com/AmazonS3/latest/userguide/s3-tables-storage-lens-s3-tables.html).

**Metrics publishing**

You can publish Amazon S3 Storage Lens for Tables usage and activity metrics to Amazon CloudWatch to create a unified view of your operational health in CloudWatch dashboards. You can also use CloudWatch features, such as alarms and triggered actions, metric math, and anomaly detection, to monitor and take action on Amazon S3 Storage Lens for Tables metrics. To turn on CloudWatch publishing, set `isEnabled` to `true` on the `cloudWatchMetrics` configuration item when you create or update a configuration. For more information, see [Monitor Amazon S3 Storage Lens for Tables metrics in CloudWatch](https://docs.aws.amazon.com/AmazonS3/latest/userguide/s3-tables-storage-lens-view-metrics-cloudwatch.html).

**Availability**  
Amazon S3 Storage Lens for Tables is available in all commercial AWS Regions where S3 Tables is available. For the current list of S3 Tables Regions, see [S3 Tables endpoints](https://docs.aws.amazon.com/general/latest/gr/s3.html) in the *Amazon Web Services General Reference*.

Like Amazon S3 Storage Lens (general purpose), a single Amazon S3 Storage Lens for Tables configuration can report on table buckets in Regions other than its home Region. The home Region is where the configuration is managed and its metrics are stored; the source Region is where the table data resides.

Snippet taken from https://docs.aws.amazon.com/AmazonS3/latest/userguide/s3-tables-storage-lens-creating.html

```
aws s3tables put-storage-lens-configuration --storage-lens-id={{your-configuration-id}} --storage-lens-configuration={{file://./config.json}}
```

### Monitor Amazon S3 Storage Lens for Tables metrics in CloudWatch

You can publish Amazon S3 Storage Lens for Tables metrics to Amazon CloudWatch to create a unified view of your operational health in [CloudWatch dashboards](https://docs.aws.amazon.com/AmazonCloudWatch/latest/monitoring/CloudWatch_Dashboards.html). You can also use CloudWatch features, such as alarms and triggered actions, metric math, and anomaly detection, to monitor and take action on Amazon S3 Storage Lens for Tables metrics. In addition, CloudWatch API operations enable applications, including third-party providers, to access your metrics. For more information about CloudWatch features, see the [Amazon CloudWatch User Guide](https://docs.aws.amazon.com/AmazonCloudWatch/latest/monitoring/cloudwatch_concepts.html).

You can enable the CloudWatch publishing option for new or existing dashboard configurations by using the Amazon S3 console, AWS CLI, and AWS SDKs. Dashboards that use the advanced tier can publish metrics to CloudWatch. For advanced tier pricing, see [Amazon S3 pricing](https://aws.amazon.com/s3/pricing/). No additional CloudWatch metrics publishing charges apply; however, other CloudWatch charges, such as dashboards, alarms, and API calls, do apply. For more information, see [Amazon CloudWatch pricing](https://aws.amazon.com/cloudwatch/pricing/). 

After you enable the CloudWatch publishing option, you can use the following CloudWatch features to monitor and analyze your Amazon S3 Storage Lens for Tables data:
- [Dashboards](https://docs.aws.amazon.com/AmazonS3/latest/userguide/s3-tables-storage-lens-cloudwatch-monitoring-cloudwatch.html#s3-tables-storage-lens-cloudwatch-monitoring-dashboards) – Use CloudWatch dashboards to create customized dashboards. Share your CloudWatch dashboard with people who don't have direct access to your AWS account, across teams, with stakeholders, and with people external to your organizations. 
- [Alarms and triggered actions](https://docs.aws.amazon.com/AmazonS3/latest/userguide/s3-tables-storage-lens-cloudwatch-monitoring-cloudwatch.html#s3-tables-storage-lens-cloudwatch-monitoring-alarms) – Configure alarms that watch metrics and take action when a threshold is breached. 
- [Anomaly detection](https://docs.aws.amazon.com/AmazonS3/latest/userguide/s3-tables-storage-lens-cloudwatch-monitoring-cloudwatch.html#s3-tables-storage-lens-cloudwatch-monitoring-alarms) – Enable anomaly detection to continuously analyze metrics, determine normal baselines, and surface anomalies. You can create an anomaly detection alarm based on the expected value of a metric.
- [Metric math](https://docs.aws.amazon.com/AmazonS3/latest/userguide/s3-tables-storage-lens-cloudwatch-monitoring-cloudwatch.html#s3-tables-storage-lens-cloudwatch-monitoring-metric-math) – You can also use metric math to query multiple metrics and use math expressions to create new time series based on these metrics.

## Notes

- Source: https://docs.aws.amazon.com/AmazonS3/latest/userguide/s3-tables-storage-lens.html (Markdown twin https://docs.aws.amazon.com/AmazonS3/latest/userguide/s3-tables-storage-lens.md; retrieved 2026-12-02; guide Document history latest entry 2026-11-29)
- Source: https://docs.aws.amazon.com/AmazonS3/latest/userguide/s3-tables-storage-lens-view-metrics-cloudwatch.html (Markdown twin https://docs.aws.amazon.com/AmazonS3/latest/userguide/s3-tables-storage-lens-view-metrics-cloudwatch.md; retrieved 2026-12-02; guide Document history latest entry 2026-11-29): merged as "Monitor Amazon S3 Storage Lens for Tables metrics in CloudWatch" (decision 2026-12-02).
- Snippet taken from https://docs.aws.amazon.com/AmazonS3/latest/userguide/s3-tables-storage-lens-creating.html (retrieved 2026-12-02): it creates the Amazon S3 Storage Lens for Tables configuration that this page introduces.

## Related

- [logging-and-monitoring](./README.md)
- [Logging with AWS CloudTrail for S3 Tables](./s3-tables-logging.md)
- [AWS CloudTrail data event log file examples for S3 Tables](./s3-tables-log-files.md)
- [Logging requests for S3 Tables using server access logging](./s3-tables-server-logs.md)
- [Monitoring metrics with Amazon CloudWatch](./s3-tables-cloudwatch-metrics.md)
- [Metrics and dimensions](./s3-tables-metrics-dimensions.md)
- [Accessing CloudWatch metrics](./s3-tables-accessing-cloudwatch-metrics.md)
- [Managing CloudWatch metrics](./s3-tables-managing-cloudwatch-metrics.md)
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
- [Understanding the Amazon S3 Storage Lens for Tables export schemas](./s3-tables-storage-lens-understanding-metrics-export-schema.md)
