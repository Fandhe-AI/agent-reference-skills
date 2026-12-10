---
source: https://docs.aws.amazon.com/AmazonS3/latest/userguide/storage-lens-cloudwatch-metrics-dimensions.html
---

# S3 Storage Lens metrics and dimensions

## Signature / Usage

To send S3 Storage Lens metrics to CloudWatch, you must enable the CloudWatch publishing option within S3 Storage Lens advanced metrics. After advanced metrics are enabled, you can use [CloudWatch dashboards](https://docs.aws.amazon.com/AmazonCloudWatch/latest/monitoring/CloudWatch_Dashboards.html) to monitor S3 Storage Lens metrics alongside other application metrics and create a unified view of your operational health. You can use dimensions to filter your S3 Storage Lens metrics in CloudWatch by organization, account, bucket, storage class, Region, metrics configuration ID, and S3 Intelligent-Tiering access tier.

S3 Storage Lens metrics are published to CloudWatch in the account that owns the S3 Storage Lens configuration. After you enable the CloudWatch publishing option within advanced metrics, you can access account-level and bucket-level metrics by configuration ID, account, bucket (for bucket-level metrics only), Region, and storage class in CloudWatch. Prefix-level metrics are not available in CloudWatch.

> [!NOTE]
> S3 Storage Lens metrics are daily metrics and are published to CloudWatch once per day. When you query S3 Storage Lens metrics in CloudWatch, the period for the query must be 1 day (86400 seconds). After your daily S3 Storage Lens metrics appear in your S3 Storage Lens dashboard in the Amazon S3 console, it can take a few hours for these same metrics to appear in CloudWatch. When you enable the CloudWatch publishing option for S3 Storage Lens metrics for the first time, it can take up to 24 hours for your metrics to publish to CloudWatch.

For more information about S3 Storage Lens metrics and dimensions in CloudWatch, see the following topics.

### Metrics

S3 Storage Lens metrics are available as metrics within CloudWatch. S3 Storage Lens metrics are published to the `AWS/S3/Storage-Lens` namespace. This namespace is only for S3 Storage Lens metrics. Amazon S3 bucket, request, and replication metrics are published to the `AWS/S3` namespace.

S3 Storage Lens metrics are published to CloudWatch in the account that owns the S3 Storage Lens configuration. After you enable the CloudWatch publishing option within advanced metrics, you can access account-level and bucket-level metrics by configuration ID, account, bucket (for bucket-level metrics only), Region, and storage class in CloudWatch. Prefix-level metrics are not available in CloudWatch.

In S3 Storage Lens, metrics are aggregated and stored only in the designated home Region. S3 Storage Lens metrics are also published to CloudWatch in the home Region that you specify in the S3 Storage Lens configuration.

For a complete list of S3 Storage Lens metrics, including a list of those metrics available in CloudWatch, see [Amazon S3 Storage Lens metrics glossary](https://docs.aws.amazon.com/AmazonS3/latest/userguide/storage_lens_metrics_glossary.html).

> [!NOTE]
> The valid statistic for S3 Storage Lens metrics in CloudWatch is Average. For more information about statistics in CloudWatch, see [CloudWatch statistics definitions](https://docs.aws.amazon.com/AmazonCloudWatch/latest/monitoring/Statistics-definitions.html) in the *Amazon CloudWatch User Guide*.

#### Granularity of S3 Storage Lens metrics in CloudWatch

S3 Storage Lens offers metrics at organization, account, bucket, and prefix granularity. S3 Storage Lens publishes organization, account, and bucket-level S3 Storage Lens metrics to CloudWatch. Prefix-level S3 Storage Lens metrics are not available in CloudWatch.

For more information about the granularity of S3 Storage Lens metrics available in CloudWatch, see the following list:
- **Organization** – Metrics aggregated across the member accounts in your organization. S3 Storage Lens publishes metrics for member accounts to CloudWatch in the management account.
  - **Organization and account** – Metrics for the member accounts in your organization.
  - **Organization and bucket** – Metrics for Amazon S3 buckets in the member accounts of your organization.
- **Account** (Non-organization level) – Metrics aggregated across the buckets in your account.
- **Bucket** (Non-organization level) – Metrics for a specific bucket. In CloudWatch, S3 Storage Lens publishes these metrics to the AWS account that created the S3 Storage Lens configuration. S3 Storage Lens publishes these metrics only for non-organization configurations.

Snippet taken from https://docs.aws.amazon.com/AmazonS3/latest/userguide/storage-lens-cloudwatch-monitoring-cloudwatch.html

```
SUM(SEARCH('{AWS/S3/Storage-Lens,aws_account_number,aws_region,configuration_id,metrics_version,record_type,storage_class} MetricName="IncompleteMultipartUploadStorageBytes"', 'Average',86400))
```

## Options / Props

### Dimensions

When S3 Storage Lens sends data to CloudWatch, dimensions are attached to each metric. Dimensions are categories that describe the characteristics of metrics. You can use dimensions to filter the results that CloudWatch returns.

For example, all S3 Storage Lens metrics in CloudWatch have the `configuration_id` dimension. You can use this dimension to differentiate between metrics associated with a specific S3 Storage Lens configuration. The `organization_id` identifies organization-level metrics. For more information about dimensions in CloudWatch, see [Dimensions](https://docs.aws.amazon.com/AmazonCloudWatch/latest/monitoring/cloudwatch_concepts.html#Dimension) in the *CloudWatch User Guide*.

Different dimensions are available for S3 Storage Lens metrics depending on the granularity of the metrics. For example, you can use the `organization_id` dimension to filter organization-level metrics by the AWS Organizations ID. However, you can't use this dimension for bucket and account-level metrics. For more information, see [Filtering metrics using dimensions](https://docs.aws.amazon.com/AmazonS3/latest/userguide/storage-lens-cloudwatch-monitoring-cloudwatch.html#storage-lens-cloudwatch-monitoring-cloudwatch-dimensions).

When the `IntAccessTiers` feature is enabled, per-tier metrics carry an additional `int_access_tier` dimension.

To see which dimensions are available for your S3 Storage Lens configuration, see the following table.

|  **Dimension**  |  **Description**  |  **Bucket**  | **Account** |  **Organization**  |  **Organization and bucket**  |  **Organization and account**  |
| --- | --- | --- | --- | --- | --- | --- |
| configuration\_id | The dashboard name for the S3 Storage Lens configuration reported in the metrics | ![](https://docs.aws.amazon.com/AmazonS3/latest/userguide/images/icon-yes.png)  | ![](https://docs.aws.amazon.com/AmazonS3/latest/userguide/images/icon-yes.png)  | ![](https://docs.aws.amazon.com/AmazonS3/latest/userguide/images/icon-yes.png)  | ![](https://docs.aws.amazon.com/AmazonS3/latest/userguide/images/icon-yes.png)  | ![](https://docs.aws.amazon.com/AmazonS3/latest/userguide/images/icon-yes.png)  |
| metrics\_version | The version of the S3 Storage Lens metrics. The metrics version has a fixed value of `1.0`. | ![](https://docs.aws.amazon.com/AmazonS3/latest/userguide/images/icon-yes.png)  | ![](https://docs.aws.amazon.com/AmazonS3/latest/userguide/images/icon-yes.png)  | ![](https://docs.aws.amazon.com/AmazonS3/latest/userguide/images/icon-yes.png)  | ![](https://docs.aws.amazon.com/AmazonS3/latest/userguide/images/icon-yes.png)  | ![](https://docs.aws.amazon.com/AmazonS3/latest/userguide/images/icon-yes.png)  |
| organization\_id | The AWS Organizations ID for the metrics | ![](https://docs.aws.amazon.com/AmazonS3/latest/userguide/images/icon-no.png)  | ![](https://docs.aws.amazon.com/AmazonS3/latest/userguide/images/icon-no.png)  | ![](https://docs.aws.amazon.com/AmazonS3/latest/userguide/images/icon-yes.png)  | ![](https://docs.aws.amazon.com/AmazonS3/latest/userguide/images/icon-yes.png)  | ![](https://docs.aws.amazon.com/AmazonS3/latest/userguide/images/icon-yes.png)  |
| aws\_account\_number | The AWS account that's associated with the metrics | ![](https://docs.aws.amazon.com/AmazonS3/latest/userguide/images/icon-yes.png)  | ![](https://docs.aws.amazon.com/AmazonS3/latest/userguide/images/icon-yes.png)  | ![](https://docs.aws.amazon.com/AmazonS3/latest/userguide/images/icon-no.png)  | ![](https://docs.aws.amazon.com/AmazonS3/latest/userguide/images/icon-yes.png)  | ![](https://docs.aws.amazon.com/AmazonS3/latest/userguide/images/icon-yes.png)  |
| aws\_region | The AWS Region for the metrics | ![](https://docs.aws.amazon.com/AmazonS3/latest/userguide/images/icon-yes.png)  | ![](https://docs.aws.amazon.com/AmazonS3/latest/userguide/images/icon-yes.png)  | ![](https://docs.aws.amazon.com/AmazonS3/latest/userguide/images/icon-yes.png)  | ![](https://docs.aws.amazon.com/AmazonS3/latest/userguide/images/icon-yes.png)  | ![](https://docs.aws.amazon.com/AmazonS3/latest/userguide/images/icon-yes.png)  |
| bucket\_name | The name of the S3 bucket that's reported in the metrics | ![](https://docs.aws.amazon.com/AmazonS3/latest/userguide/images/icon-yes.png)  | ![](https://docs.aws.amazon.com/AmazonS3/latest/userguide/images/icon-no.png)  | ![](https://docs.aws.amazon.com/AmazonS3/latest/userguide/images/icon-no.png)  | ![](https://docs.aws.amazon.com/AmazonS3/latest/userguide/images/icon-yes.png)  | ![](https://docs.aws.amazon.com/AmazonS3/latest/userguide/images/icon-no.png)  |
| storage\_class | The storage class for the bucket that's reported in the metrics | ![](https://docs.aws.amazon.com/AmazonS3/latest/userguide/images/icon-yes.png)  | ![](https://docs.aws.amazon.com/AmazonS3/latest/userguide/images/icon-yes.png)  | ![](https://docs.aws.amazon.com/AmazonS3/latest/userguide/images/icon-yes.png)  | ![](https://docs.aws.amazon.com/AmazonS3/latest/userguide/images/icon-yes.png)  | ![](https://docs.aws.amazon.com/AmazonS3/latest/userguide/images/icon-yes.png)  |
| int\_access\_tier | The S3 Intelligent-Tiering access tier for a per-tier metric. Present only when the `IntAccessTiers` feature is enabled. | ![](https://docs.aws.amazon.com/AmazonS3/latest/userguide/images/icon-yes.png)  | ![](https://docs.aws.amazon.com/AmazonS3/latest/userguide/images/icon-yes.png)  | ![](https://docs.aws.amazon.com/AmazonS3/latest/userguide/images/icon-yes.png)  | ![](https://docs.aws.amazon.com/AmazonS3/latest/userguide/images/icon-yes.png)  | ![](https://docs.aws.amazon.com/AmazonS3/latest/userguide/images/icon-yes.png)  |
| record\_type | The granularity of the metrics: ORGANIZATION, ACCOUNT, BUCKET | ![](https://docs.aws.amazon.com/AmazonS3/latest/userguide/images/icon-yes.png) BUCKET | ![](https://docs.aws.amazon.com/AmazonS3/latest/userguide/images/icon-yes.png) ACCOUNT | ![](https://docs.aws.amazon.com/AmazonS3/latest/userguide/images/icon-yes.png) BUCKET | ![](https://docs.aws.amazon.com/AmazonS3/latest/userguide/images/icon-yes.png) ACCOUNT | ![](https://docs.aws.amazon.com/AmazonS3/latest/userguide/images/icon-yes.png) ORGANIZATION |

## Notes

- Source inconsistency: in the `record_type` row of the source table, the listed values (ORGANIZATION, ACCOUNT, BUCKET) do not line up with the per-column entries that follow (BUCKET, ACCOUNT, BUCKET, ACCOUNT, ORGANIZATION); the row is kept verbatim and the column mapping should be checked against the CloudWatch metrics your dashboard publishes.
- Source: https://docs.aws.amazon.com/AmazonS3/latest/userguide/storage-lens-cloudwatch-metrics-dimensions.html (Markdown twin https://docs.aws.amazon.com/AmazonS3/latest/userguide/storage-lens-cloudwatch-metrics-dimensions.md; retrieved 2026-12-02; guide Document history latest entry 2026-11-29)
- Snippet taken from https://docs.aws.amazon.com/AmazonS3/latest/userguide/storage-lens-cloudwatch-monitoring-cloudwatch.html (retrieved 2026-12-02): the source page has no code, so the CloudWatch search expression from the page on working with S3 Storage Lens metrics in CloudWatch is borrowed.
- The Dimensions table keeps the source's `icon-yes.png` / `icon-no.png` image cells without alt text; MD045 is disabled for this file for that reason. <!-- markdownlint-disable-file MD045 -->

## Related

- [README](./README.md)
- [Monitoring your storage activity and usage with Amazon S3 Storage Lens](./storage-lens.md)
- [Monitor S3 Storage Lens metrics in CloudWatch](./storage-lens-view-metrics-cloudwatch.md)
- [Enabling CloudWatch publishing for S3 Storage Lens](./storage-lens-cloudwatch-enable-publish-option.md)
- [Working with S3 Storage Lens metrics in CloudWatch](./storage-lens-cloudwatch-monitoring-cloudwatch.md)
